def get_aqi_category(aqi):
    if aqi <= 50: return "Good"
    if aqi <= 100: return "Moderate"
    if aqi <= 150: return "Unhealthy for Sensitive Groups"
    if aqi <= 200: return "Unhealthy"
    return "Hazardous"

def calculate_epa_aqi(concentration):
    bp = [
        (0.0, 12.0, 0, 50), (12.1, 35.4, 51, 100),
        (35.5, 55.4, 101, 150), (55.5, 150.4, 151, 200),
        (150.5, 250.4, 201, 300), (250.5, 500.4, 301, 500)
    ]
    for low, high, i_low, i_high in bp:
        if low <= concentration <= high:
            return round(((i_high - i_low) / (high - low)) * (concentration - low) + i_low)
    return 500