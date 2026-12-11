#!/usr/bin/env python
# coding: utf-8

# In[1]:


import requests
import pandas as pd
import json
import sqlite3
import time

#replace test_database with final database when done with test
with sqlite3.connect("/Users/nikbhau/CarsSTA141B/test_database.db") as conn:
    #make sure to modify paramaters both here and in the for loop 
    response = requests.get("https://api.auto.dev/listings",params={'retailListing.state':"CA",'limit':20,"sort":"year","make":"Toyota","includes":"total","zip":"94102","distance":"25","page":"1"},headers={'Authorization': 'Bearer sk_ad_U-W2e1zDufdaeQClvsfdpI80'}) #random SF zip code

    df = pd.json_normalize(response.json()["data"])
    #if the modified dataset has any list object in it other than location make sure to remove it here
    df = df.drop(columns = "location")

    df.to_sql(name="cars",con=conn,if_exists="replace",index=False)

    time.sleep(0.2)
    #replace the 6 in range(2,6) with response.json()["total"]//20 +1 for complete amount of listings
    for i in range(2,6):
        #this is the other response variable to change
        response = requests.get("https://api.auto.dev/listings",params={'retailListing.state':"CA",'limit':20,"sort":"year","make":"Toyota","includes":"total","zip":"94102","distance":"25","page":i},headers={'Authorization': 'Bearer sk_ad_U-W2e1zDufdaeQClvsfdpI80'})
        df = pd.json_normalize(response.json()["data"])
        df = df.drop(columns="location")
             
        df.to_sql(
                name="cars",
                con = conn,
                if_exists="append",
                index=False
            )
        time.sleep(0.2)

