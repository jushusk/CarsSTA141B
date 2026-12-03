#!/usr/bin/env python
# coding: utf-8

# In[13]:


#imports
import requests
import pandas as pd
import json
import sqlite3
import numpy as np
import seaborn  as sns
import matplotlib.pyplot as plt


# In[14]:


conn = sqlite3.connect("/Users/nikbhau/Downloads/Cars_Dataa.db")
test_dataSF = pd.read_sql("SELECT * FROM carsLA LIMIT 10",conn)
test_dataSF.head()


# In[49]:


full_data = pd.read_sql("SELECT [vehicle.baseMsrp] AS MSRP, [vehicle.make] AS Make, [retailListing.city] AS City, [retailListing.price] AS Price, [retailListing.used] AS Used, [history.accidentCount] AS Accidents, [history.ownerCount] AS NumberOwners,'LA' AS Area FROM carsLA \
                        UNION ALL SELECT [vehicle.baseMsrp] AS MSRP, [vehicle.make] AS Make, [retailListing.city] AS City, [retailListing.price] AS Price, [retailListing.used] AS Used, [history.accidentCount] AS Accidents, [history.ownerCount] AS NumberOwners,'SF' AS Area FROM carsSF",conn)
print(full_data)


# In[16]:


full_data.loc[full_data["Used"]==0,["Accidents", "NumberOwners"]] = 0
full_data.isna().sum()


# In[17]:


full_data["Used"] = np.where(full_data["Used"] == 0, "New", "Used")


# In[50]:


get_ipython().run_line_magic('matplotlib', 'inline')

# Change the default theme to "whitegrid"
sns.set_theme(style = 'white', palette = 'pastel')  # dark/white/whitegrid/darkgrid/ticks, ... palette = Set2, crest, tab10
# find more colors:
# https://seaborn.pydata.org/generated/seaborn.color_palette.html#seaborn.color_palette
# and the theme:
# https://seaborn.pydata.org/generated/seaborn.set_theme.html

# Creating a scatter plot
plot = sns.scatterplot(
    data=full_data,
    x="MSRP",
    y="Price",
    hue="Area",
    style="Area"
)

# Customizing the plot
plot.set_title("MSRP vs. Price")
plot.set_xlabel("MSRP")
plot.set_ylabel("Price")

# Display the plot
plt.show()

plt.close() # clear plot or otherwise it will overwrite the next plot


# In[54]:


full_data["new_accidents"] = full_data["Accidents"] > 1 


# In[61]:


fix, ax = plt.subplots()
ax = sns.boxplot(x = "new_accidents", y = "Price", data = full_data, palette = "pastel", hue = 'Area')
ax.set(title = "Accidents vs. Price", xlabel = "Have Accidents", ylabel = "Price")
ax.set_xticklabels(ax.get_xticklabels(), rotation = 45)
ax.set_ylim()
plt.show()
plt.close()


# In[57]:


get_ipython().run_line_magic('matplotlib', 'inline')

# Change the default theme to "whitegrid"
sns.set_theme(style = 'white', palette = 'pastel')  # dark/white/whitegrid/darkgrid/ticks, ... palette = Set2, crest, tab10
# find more colors:
# https://seaborn.pydata.org/generated/seaborn.color_palette.html#seaborn.color_palette
# and the theme:
# https://seaborn.pydata.org/generated/seaborn.set_theme.html

# Creating a scatter plot
plot = sns.scatterplot(
    data=full_data,
    x="new_accidents",
    y="Price",
    hue="Area",
    style="Area"
)

# Customizing the plot
plot.set_title("Accidents vs. Price")
plot.set_xlabel("Have Accidents")
plot.set_ylabel("Price")

# Display the plot
plt.show()


# In[ ]:




