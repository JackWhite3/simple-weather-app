#Weather App
import requests

#Warning! Obfuscate key when pulling to GitHub repo!
#2000 free API calls per day
api_key = "################################"

user_input = input("Enter city: ")

weather_data = requests.get(
  f"https://api.openweathermap.org/data/2.5/weather?q={user_input}&units=metric&appid={api_key}")

#Error Handling
if weather_data.json()['cod'] != 200:
  print("No City Found.")

else:
  weather = weather_data.json()['weather'][0]['main']
  temp = round(weather_data.json()['main']['temp'])

  #TODO
  #Outputs the data to the user, pass this data through to UX once implementation is complete
  print(f"The weather in {user_input} is: {weather}")
  print(f"the temperature in {user_input} is: {temp}°C")
