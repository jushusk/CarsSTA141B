import requests
import pandas as pd
import numpy as np
import json
import sqlite3
import time
import random

num_pulls = 10

randnums = np.zeros(num_pulls)

random.seed(40)


#replace test_database with final database when done with test
with sqlite3.connect("/home/justinhuskins/Desktop/STA141BWork/CarsProject/test_database.db") as conn:
    #make sure to modify paramaters both here and in the for loop 
    response = requests.get("https://api.auto.dev/listings",params={'retailListing.state':"CA",'limit':20,"sort":"year","make":"Toyota","includes":"total","zip":"95822","distance":"25","page":"1"},headers={'Authorization': 'Bearer sk_ad_5Hp_OSU4ciiV4Z4qm8guyOJL'})

    if response.json()["total"] % 20 == 0:
        num_pages = response.json()["total"]//20
    else:
        num_pages = response.json()["total"]//20 + 1
    
    for i in range(num_pulls):
        randnums[i] = random.randint(1,num_pages)

    time.sleep(0.2)
    for i in range(num_pulls):
        response = requests.get("https://api.auto.dev/listings",params={'retailListing.state':"CA",'limit':20,"sort":"year","make":"Toyota","includes":"total","zip":"95822","distance":"25","page":int(randnums[i])},headers={'Authorization': 'Bearer sk_ad_5Hp_OSU4ciiV4Z4qm8guyOJL'})

        time.sleep(2)
        
        df = pd.json_normalize(response.json()["data"])
        df = df.drop(columns="location")

        if int(randnums[i]) != num_pages:
            df = df.iloc[random.randint(0,19),:]
        else:
            df = df.iloc[random.randint(0,response.json()["total"]% 20 + 1),:]
        df.to_sql(
                name="cars",
                con = conn,
                if_exists="append",
                index=False
            )
        
