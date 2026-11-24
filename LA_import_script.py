import requests
import pandas as pd
import json
import sqlite3
import time


with sqlite3.connect("/home/justinhuskins/Desktop/STA141BWork/CarsProject/Los_Angeles_Data.db") as conn:
    response1 = requests.get("https://api.auto.dev/listings",params={'retailListing.state':"CA",'limit':20,"sort":"year","make":"Toyota","includes":"total","zip":"90027","distance":"25","page":"1","vehicle.type":"Sedan","vehicle.year":list(range(2020,2028))},headers={'Authorization': 'Bearer sk_ad_5Hp_OSU4ciiV4Z4qm8guyOJL'})

    df = pd.json_normalize(response1.json()["data"])
    df = df.drop(columns = "location")

    df.to_sql(name="cars",con=conn,if_exists="replace",index=False)

    time.sleep(0.2)
    for i in range(2,response1.json()["total"]//20 + 2):
        
        response = requests.get("https://api.auto.dev/listings",params={'retailListing.state':"CA",'limit':20,"sort":"year","make":"Toyota","includes":"total","zip":"90027","distance":"25","page":i,"vehicle.type":"Sedan","vehicle.year":list(range(2020,2028))},headers={'Authorization': 'Bearer sk_ad_5Hp_OSU4ciiV4Z4qm8guyOJL'})
        df = pd.json_normalize(response.json()["data"])
        df = df.drop(columns="location")
             
        df.to_sql(
                name="carsLA",
                con = conn,
                if_exists="append",
                index=False
            )
        time.sleep(0.2)
