import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Configuration
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "parthakhare7@gmail.com" 
SENDER_PASSWORD = "iqoo@123parth" # Generate this in Google Account security settings

def send_aqi_alert(city, aqi_value, status, recipient_email):
    """Sends an automated email alert for poor air quality."""
    subject = f"⚠️ AQI ALERT: High Pollution in {city}"
    body = f"High pollution detected!\nCity: {city}\nAQI: {aqi_value}\nStatus: {status}\n\nRecommendation: Please stay indoors."

    msg = MIMEMultipart()
    msg['From'] = SENDER_EMAIL
    msg['To'] = recipient_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)
        server.quit()
        print(f"Alert sent successfully to {recipient_email}")
    except Exception as e:
        print(f"Failed to send email: {e}")