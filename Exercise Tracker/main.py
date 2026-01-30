import requests
from datetime import datetime
import os

APP_ID=os.environ.get("APP_ID")
APP_KEY=os.environ.get("APP_KEY")
now = datetime.now()
formatted_time = now.strftime("%Y-%m-%d %H:%M:%S")
L=formatted_time.split()


headers = {
    "Content-Type": "application/json",
    "x-app-id": APP_ID,
    "x-app-key": APP_KEY
}
para={}
wo=input("Enter your Exercise : ")
para["query"]=wo
#data
response=requests.post(url="https://app.100daysofpython.dev/v1/nutrition/natural/exercise",headers=headers,json=para)
response.raise_for_status()

data=response.json()

# adding to sheets
dt={
    "workout" : {
        "date" : L[0],
        "time" : L[1],
        "exercise" : data["exercises"][0]["name"],
        "duration" : data["exercises"][0]["duration_min"],
        "calories" : data["exercises"][0]["nf_calories"]
    }
}
rp1=requests.post(url="https://api.sheety.co/4d2777dc18898463dd58d6db8d748a74/myWorkouts/workouts",json=dt)
rp1.raise_for_status()
print("Successfully Added!")