from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import httpx
import models, schemas, database, calculator, predictor, alerts

# Init Database
models.Base.metadata.create_all(bind=database.engine)
app = FastAPI()

app.add_middleware(
    CORSMiddleware, 
    allow_origins=["*"], 
    allow_credentials=True, 
    allow_methods=["*"], 
    allow_headers=["*"]
)

SYSTEM_SETTINGS = {"threshold": 100, "email": "admin@ecoguard.pro"}

def get_db():
    db = database.SessionLocal()
    try: yield db
    finally: db.close()

API_KEY = "24086118b3788d280e7af50751a5c71a"

@app.post("/login")
async def login(data: dict):
    email = data.get("email")
    password = data.get("password")
    if email and password:
        user_name = email.split('@')[0].capitalize()
        return {"status": "success", "user": {"email": email, "name": user_name}}
    raise HTTPException(status_code=401, detail="Invalid credentials")

@app.get("/fetch/{city}", response_model=schemas.AQIResponse)
async def fetch_and_save_aqi(city: str, db: Session = Depends(get_db)):
    try:
        geo_url = f"http://api.openweathermap.org/geo/1.0/direct?q={city}&limit=1&appid={API_KEY}"
        async with httpx.AsyncClient() as client:
            geo_res = await client.get(geo_url)
            geo_data = geo_res.json()
            if not geo_data: raise HTTPException(status_code=404, detail="City not found")
            lat, lon = geo_data[0]['lat'], geo_data[0]['lon']
            
            aq_url = f"http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={API_KEY}"
            aq_res = await client.get(aq_url)
            pm25 = aq_res.json()['list'][0]['components']['pm2_5']
            
            aqi_val = calculator.calculate_epa_aqi(pm25)
            status_label = calculator.get_aqi_category(aqi_val)
            
            # Management Logic
            if aqi_val > SYSTEM_SETTINGS["threshold"]:
                alerts.send_aqi_alert(city, aqi_val, status_label, SYSTEM_SETTINGS["email"])
            
            new_log = models.AQILog(city=city, aqi_value=aqi_val, pm25=pm25)
            db.add(new_log)
            db.commit()
            db.refresh(new_log)
            
            return {"city": city, "aqi": aqi_val, "pm25": pm25, "status": status_label, "timestamp": new_log.timestamp, "lat": lat, "lon": lon}
    except Exception as e: raise HTTPException(status_code=500, detail=str(e))

@app.get("/history")
def get_history(db: Session = Depends(get_db)):
    return db.query(models.AQILog).order_by(models.AQILog.timestamp.desc()).limit(10).all()

@app.get("/settings")
def get_settings(): return SYSTEM_SETTINGS

@app.post("/settings")
def update_settings(new_settings: dict):
    global SYSTEM_SETTINGS
    SYSTEM_SETTINGS.update(new_settings)
    return {"message": "Settings updated"}