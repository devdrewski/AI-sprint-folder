import requests
from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt
import os

# Calculate dates
today = datetime.now()
bi_week_ago = today - timedelta(days=14)

# Format dates for API (YYYY-MM-DD)
start_date = bi_week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

# Get Paris weather for past week
url = f"https://api.open-meteo.com/v1/forecast?latitude=48.85&longitude=2.35&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"

response = requests.get(url)
data = response.json()
print(data)


# Extract the daily data
daily_data = data['daily']

# Create a DataFrame
df = pd.DataFrame({
    'date': daily_data['time'],
    'temp_max': daily_data['temperature_2m_max'],
    'temp_min': daily_data['temperature_2m_min']
})

# Convert date strings to datetime
df['date'] = pd.to_datetime(df['date'])

print(df)

# visualize the data 
# 1. Create the plot
plt.figure(figsize=(10, 6))
plt.plot(df['date'], df['temp_max'], marker='o', label='temp_max')
plt.plot(df['date'], df['temp_min'], marker='o', label='temp_min')

# 2. Add labels and title
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('Paris Weather - Past 7 Days')
plt.legend()

# 3. Rotate x-axis labels for readability
plt.xticks(rotation=45)
plt.tight_layout()

# 4. Save the plot
plt.savefig('weather_chart.png')
plt.show()

# Create data folder if it doesn't exist
if not os.path.exists('data'):
    os.makedirs('data')

# Save to CSV
df.to_csv('data/paris_weather.csv', index=False)
print("Data saved to data/paris_weather.csv")
