import requests
from dotenv import load_dotenv
import os
import pandas as pd
import matplotlib.pyplot as plt

load_dotenv()

cities=[
        'Pune','Mumbai','Delhi','Hyderabad'
    ]

def get_weather(city):
    url='https://api.openweathermap.org/data/2.5/weather'

    params={
        'q':city,
        'appid':os.getenv('API_KEY'),
        'units':'metric'
    }

    try:
        response=requests.get(url,params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f'Error fetching weather of {city}:',e)
        return None

'''
input=input('Enter city: ')
w=get_weather(input)

if w:
    print(w)
'''

weather_data=[]

for city in cities:
    data=get_weather(city)

    if data:
        weather_data.append({
            'City':city,
            'Temperature':data['main']['temp'],
            'Humidity':data['main']['humidity'],
            'Pressure':data['main']['pressure'],
            'min_temp':data['main']['temp_min'],
            'max_temp':data['main']['temp_max']
            })

for i in weather_data:
    print(i)

df=pd.DataFrame(weather_data)
print(df)


plt.bar(df['City'],df['Temperature'])
plt.xlabel('City')
plt.ylabel('Temperature')
plt.show()

print(df['Temperature'].max())