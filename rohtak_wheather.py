import requests
from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt
import os


# 1.Get weather data for the past week for Rohtak
today = datetime.now()
week_ago = today - timedelta(days=7)

# Format dates for API (YYYY-MM-DD)
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

# Get Rohtak weather for past week
url = f"https://api.open-meteo.com/v1/forecast?latitude=28.890270&longitude=76.582573&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"

response = requests.get(url)
data = response.json()
print(data)
data.keys()
data["daily"].keys()

#___________________________________________


# Extract the daily data
daily_data = data['daily']

# 2. process with pandas and create a dataframe
df = pd.DataFrame({
    'date': daily_data['time'],
    'max_temp': daily_data['temperature_2m_max'],
    'min_temp': daily_data['temperature_2m_min']
})

# Convert date strings to datetime
df['date'] = pd.to_datetime(df['date'])

print(df)

#____________________________________________



# 3. Create a visualization of the data using matplotlib
plt.figure(figsize=(10, 6))
plt.plot(df['date'], df['max_temp'], marker='o', label='Max Temp')
plt.plot(df['date'], df['min_temp'], marker='o', label='Min Temp')

# Add labels and title
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('Rohtak Weather - Past 7 Days')
plt.legend()

# Rotate x-axis labels for readability
plt.xticks(rotation=45)
plt.tight_layout()

# Save the plot
plt.savefig('weather_chart.png')
plt.show()

#_______________________________________________


# 4. Save the data to a CSV file
if not os.path.exists('data'):
    os.makedirs('data')

# Save to CSV
df.to_csv('data/Rohtak_weather.csv', index=False)
print("Data saved to data/Rohtak_weather.csv")