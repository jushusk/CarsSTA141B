import requests
import pandas as pd
import json
import sqlite3
import time
import numpy as np

#max requests to ensure we don't go over the available API credits
max_requests = 200
request_total = 0

paramaters = {'retailListing.state':"CA",'limit':35,"sort":"year","make":"Toyota","includes":"total","zip":"90027","distance":"25","page":"1","vehicle.type":"Sedan","vehicle.year":list(range(2020,2028))}

#replace with new key if you want to do a new search, this is expired

key = {'Authorization': 'sk_ad_X2fv0OoDGF61WjOqEXi0hJPX'}

with sqlite3.connect("Cars_Data.db") as conn:
    response = requests.get("https://api.auto.dev/listings",params=paramaters,headers=key)

    #read Auto.dev API key for more info, but this is how we get to the next page

    next_request = response.json()["links"]["next"]

    df = pd.json_normalize(response.json()["data"])

    df = df.drop(columns = "location")

    df = df.drop_duplicates(subset=["vin"])

    currvins = df["vin"]


    df.to_sql(name="carsLA",con=conn,if_exists="replace",index=False)

    request_total += 1

    #time.sleep keeps us from getting blocked
    
    time.sleep(0.25)

    while next_request is not None and request_total <= max_requests:
        
        response = requests.get(next_request, headers=key)
        next_request = response.json()["links"]["next"]
        df = pd.json_normalize(response.json()["data"])
        df = df.drop(columns="location")
        df = df.drop_duplicates(subset=["vin"]).loc[~df["vin"].isin(currvins),:]
        currvins = pd.concat([currvins,df["vin"]])
        

        df.to_sql(
                name="carsLA",
                con = conn,
                if_exists="append",
                index=False
            )
        request_total += 1
        time.sleep(0.25)
