#!/usr/bin/env python
# coding: utf-8

# In[1]:


#imports
import requests
import pandas as pd
import json
import sqlite3
import numpy as np
import seaborn  as sns
import matplotlib.pyplot as plt


# In[2]:


conn = sqlite3.connect("/home/david-cayapan/Downloads/CarsSTA141B-Plots/Cars_Data.db")
test_dataSF = pd.read_sql("SELECT * FROM carsLA LIMIT 10",conn)
test_dataSF.head()


# In[3]:


test_dataSF.columns


# In[4]:


full_data = pd.read_sql("SELECT [vehicle.baseMsrp] AS MSRP, [vehicle.series] AS Model, [vehicle.year] AS Year, [vehicle.make] AS Make, [retailListing.city] AS City, [retailListing.price] AS Price, [retailListing.used] AS Used, [history.accidentCount] AS Accidents, [history.ownerCount] AS NumberOwners,'LA' AS Area FROM carsLA \
                        UNION ALL SELECT [vehicle.baseMsrp] AS MSRP, [vehicle.series] AS Model, [vehicle.year] AS Year, [vehicle.make] AS Make, [retailListing.city] AS City, [retailListing.price] AS Price, [retailListing.used] AS Used, [history.accidentCount] AS Accidents, [history.ownerCount] AS NumberOwners,'SF' AS Area FROM carsSF",conn)
print(full_data)


# In[5]:


full_data.loc[full_data["Used"]==0,["Accidents", "NumberOwners"]] = 0
full_data.isna().sum()


# In[6]:


full_data["Used"] = np.where(full_data["Used"] == 0, "New", "Used")


# In[6]:


# get_ipython().run_line_magic('matplotlib', 'inline')
plt.show()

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

plot.set_ylim(top = 50000)
# Display the plot
plt.show()

plt.close() # clear plot or otherwise it will overwrite the next plot


# In[7]:


full_data["new_accidents"] = (full_data["Accidents"] >= 1).map({True: 'Yes', False: 'No'})


# In[8]:


fig, ax = plt.subplots()
ax = sns.boxplot(x = "Area", y = "Price", data = full_data, palette = "pastel", hue = 'new_accidents')
ax.set(title = "Accidents vs. Price", xlabel = "Area", ylabel = "Price")
ax.legend(title = "Has Accidents")
ax.set_xticklabels(ax.get_xticklabels(), rotation = 45)
ax.set_ylim(top = 50000)
plt.show()
plt.close()


# In[8]:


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
    x="Area",
    y="Price",
    hue="new_accidents",
    style="new_accidents"
)

# Customizing the plot
plot.set_title("Accidents vs. Price")
plot.set_xlabel("Has Accidents")
plot.set_ylabel("Price")

# Display the plot
plt.show()


# In[9]:


full_data["new_owners"] = (full_data["NumberOwners"] == 1).map({True: 'Yes', False: 'No'})


# In[10]:


#boxplots for comparison

fig, ax = plt.subplots()
ax = sns.boxplot(x = "Area", y = "Price", data = full_data, palette = "pastel", hue = 'new_owners')
ax.set(title = "One Past Owner vs. Price", xlabel = "Area", ylabel = "Price")
ax.legend(title = "Past Owner")
ax.set_xticklabels(ax.get_xticklabels(), rotation = 45)
ax.set_ylim(top = 50000)
plt.show()
plt.close()


# In[11]:


full_data["new_owners"] = (full_data["NumberOwners"] >= 1).map({True: 'Yes', False: 'No'})


# In[12]:


fig, ax = plt.subplots()
ax = sns.boxplot(x = "Area", y = "Price", data = full_data, palette = "pastel", hue = 'new_owners')
ax.set(title = "Past Owners vs. Price", xlabel = "Area", ylabel = "Price")
ax.legend(title = "Past Owners")
ax.set_xticklabels(ax.get_xticklabels(), rotation = 45)
ax.set_ylim(top = 50000)
plt.show()
plt.close()


# In[13]:


plot = sns.scatterplot(
    data=full_data,
    x="Year",
    y="Price",
    hue="Area",
    style="Area"
)

# Customizing the plot
plot.set_title("Year vs. Price")
plot.set_xlabel("Year")
plot.set_ylabel("Price")
plot.set_ylim(top = 50000)

# Display the plot
plt.show()


# In[14]:


fig, ax = plt.subplots()
ax = sns.boxplot(x = "new_owners", y = "Year", data = full_data, palette = "pastel")
ax.set(title = "Year vs. Past Owners", xlabel = "Past Owners", ylabel = "Year")
#ax.legend(title = "Area")
ax.set_xticklabels(ax.get_xticklabels(), rotation = 45)
ax.set_ylim(top = 2030)
ax.set_ylim(bottom = 2017)
plt.show()
plt.close()


# In[15]:


full_data["Past Owners"] = full_data["new_owners"] 


# In[16]:


plot = sns.histplot(data=full_data, x="Year", y = "Price", hue = "Past Owners", multiple="stack")
plot.set_ylim(top = 50000)


# In[17]:


fig, ax = plt.subplots()
ax = sns.boxplot(x = "Year", y = "Price", data = full_data, palette = "pastel")
ax.set(title = "Year vs. Price", xlabel = "Area", ylabel = "Price")
#ax.legend(title = "Past Owners")
ax.set_xticklabels(ax.get_xticklabels(), rotation = 45)
ax.set_ylim(top = 50000)
plt.show()
plt.close()


# In[18]:


fig, ax = plt.subplots()
ax = sns.boxplot(x = "Year", y = "Price", data = full_data, #hue = "Area", 
                 palette = "pastel")
ax.set(title = "Year vs. Price", xlabel = "Area", ylabel = "Price")
#ax.legend(title = "Area")
ax.set_xticklabels(ax.get_xticklabels(), rotation = 45)
ax.set_ylim(top = 50000)
plt.show()
plt.close()


# In[19]:


full_data["Model_Fixed"] = full_data["Model"].str.replace(r'\(.*', '', regex = True)


# In[20]:


full_data["Model_Fixed"].head()


# In[21]:


full_data["New_Year"] = np.where(full_data["Year"]>2020, full_data['Model_Fixed'] + ">2020", full_data['Model_Fixed'] + "2020")


# In[22]:


full_data["New_Year"].head()


# In[23]:


plot = sns.histplot(full_data, x="New_Year")


# In[24]:


fig, ax = plt.subplots()
ax = sns.boxplot(x = "Year", y = "Price", data = full_data, #hue = "Area", 
                 palette = "pastel")
ax.set(title = "Year vs. Price", xlabel = "Area", ylabel = "Price")
#ax.legend(title = "Area")
ax.set_xticklabels(ax.get_xticklabels(), rotation = 45)
ax.set_ylim(top = 50000)
plt.show()
plt.close()


# In[25]:


sns.set_theme(style='white', palette = 'pastel')

ax = sns.lineplot(x = "Year", y = "Price", hue = "Past Owners", data = full_data, legend = True)
ax.set_title("Year and Price vs. Past Owners")
plt.show()
plt.close()


# In[26]:


(full_data["Year"]==2020).sum()


# In[27]:


(full_data["Year"]==2021).sum()


# In[28]:


(full_data["Year"]==2022).sum()


# In[29]:


(full_data["Year"]==2023).sum()


# In[30]:


(full_data["Year"]==2024).sum()


# In[31]:


(full_data["Year"]==2025).sum()


# In[32]:


(full_data["Year"]==2026).sum()


# In[33]:


(full_data["Year"]==2027).sum()


# In[ ]:





# In[36]:


factors = ['MSRP'              
'Year'              
'Make'              
'City'              
'Price'             
'Used'              
'Accidents'       
'NumberOwners']
fig, ax = plt.subplots()
ax = sns.boxplot(x = "Area", y = "Price", data = test_dataSF, hue = factors, 
                 palette = "pastel")
ax.set(title = "Factors vs. Price", xlabel = "Factors", ylabel = "Price")
#ax.legend(title = "Area")
ax.set_xticklabels(ax.get_xticklabels(), rotation = 45)
ax.set_ylim(top = 50000)
plt.show()
plt.close()


# In[ ]:




