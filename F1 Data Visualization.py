#!/usr/bin/env python
# coding: utf-8

# In[27]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

get_ipython().run_line_magic('matplotlib', 'inline')


# In[29]:


results = pd.read_csv(r"C:\Users\Asus\Downloads\F1 data visualization\results.csv")
races = pd.read_csv(r"C:\Users\Asus\Downloads\F1 data visualization\races.csv")
drivers = pd.read_csv(r"C:\Users\Asus\Downloads\F1 data visualization\drivers.csv")
constructors = pd.read_csv(r"C:\Users\Asus\Downloads\F1 data visualization\constructors.csv")


# In[30]:


#merge datasets
df = pd.merge(results,races[['raceId','year','name','round']], on = 'raceId', how ='left')
df = pd.merge(df,drivers[['driverId','driverRef','nationality']], on = 'driverId', how = 'left')
df = pd.merge(df,constructors[['constructorId','name','nationality']], on = 'constructorId', how = 'left')


# In[31]:


#drop columns
df.drop(['number','position','positionText','laps','resultId','raceId','driverId','constructorId','statusId','fastestLap'],axis = 1, inplace=True)


# In[32]:


#rename columns
df.rename(columns ={'rank':'fastest_lap_rank','name_x':'gp_name','nationality_x':'driver_nationality','name_y':'constructor_name','nationality_y':'constructor_nationality','driverRef':'driver'},inplace=True)


# In[33]:


#rearrange columns
df=df[['year','gp_name','round','driver','constructor_name','grid','positionOrder','points','time','milliseconds','fastest_lap_rank','fastestLapTime','fastestLapSpeed','driver_nationality']]


# In[34]:


#drop season 2019
df=df[df['year']!=2019]


# In[35]:


#sort values
df = df.sort_values(by=['year','round','positionOrder'], ascending=[False, True, True])


# In[36]:


#replace \N values in time columns
df.time.replace('\\N',np.nan,inplace=True)
df.milliseconds.replace('\\N',np.nan,inplace=True)
df.fastest_lap_rank.replace('\\N',np.nan,inplace=True)
df.fastestLapTime.replace('\\N',np.nan,inplace=True)
df.fastestLapSpeed.replace('\\N',np.nan,inplace=True)


# In[37]:


#change datatypes
df.fastest_lap_rank=df.fastest_lap_rank.astype(float)
df.fastestLapSpeed=df.fastestLapSpeed.astype(float)
df.milliseconds=df.milliseconds.astype(float)


# In[38]:


#reset index
df.reset_index(drop=True, inplace=True)


# In[39]:


print (df.shape)


# In[40]:


df.shape


# In[41]:


df.info()


# In[42]:


df.head(10)


# In[44]:


sns.set_palette('Set3')
plt.rcParams['figure.figsize']=10,6


# In[45]:


#GP winners
driver_winner = df.loc[df['positionOrder']==1].groupby('driver')['positionOrder'].count().sort_values(ascending=False).to_frame().reset_index()


# In[46]:


driver_winner.head(10)


# In[47]:


#Barplot

import seaborn as sns
import matplotlib.pyplot as plt

sns.barplot(data=driver_winner,
            y='driver', 
            x='positionOrder',color='green', alpha =0.8)
plt.xlabel('No of GP wins')
plt.ylabel('Driver name')
plt.yticks([])

plt.show()


# In[48]:


top10Drivers=driver_winner.head(10)
print(top10Drivers)


# In[49]:


sns.barplot(data=top10Drivers,x='positionOrder',y='driver',color='blue',alpha=0.8,linewidth=0.8,edgecolor='black')
plt.title("Top 10 Most GP Wins in F1")
plt.xlabel('No. of GP Wins')
plt.ylabel('Driver Name')


# In[50]:


constructor_winner = df.loc[df['positionOrder']==1].groupby('constructor_name')['positionOrder'].count().sort_values(ascending=False).to_frame().reset_index()


# In[51]:


import seaborn as sns
import matplotlib.pyplot as plt

sns.barplot(data=constructor_winner,
            y='constructor_name', 
            x='positionOrder',color='green', alpha =0.8)
plt.title('Most no of GP Wins')
plt.xlabel('No of GP wins')
plt.ylabel('Constructor name')
plt.yticks([])

plt.show()


# In[52]:


top10Constructors = constructor_winner.head(10)
print(top10Constructors)


# In[53]:


sns.barplot(data=top10Drivers,x='positionOrder',y='driver',color='red',alpha=0.8,linewidth=0.8,edgecolor='black')
plt.title("Top 10 Most GP Wins in F1")
plt.xlabel('No. of GP Wins')
plt.ylabel('Constructor Name')


# In[54]:


df_no_zero=df[df['grid']!=0]

#Create a plot
plt.figure(figsize=[12,7])
sns.regplot(data=df_no_zero,x='grid',y='positionOrder',x_jitter=0.3,y_jitter=0.3,scatter_kws={'alpha':1/5});
plt.title('Starting position vs Finish place')
plt.xlabel('Starting Position')
plt.ylabel('Finish place')


# In[56]:


# create new data frame for seasons 2004 onwards
df_speed = df[df['year'] >= 2004]
df_group_speed = df_speed.groupby(['gp_name', 'year'])['fastestLapSpeed'].mean().to_frame().reset_index()

# create a facetgrid
g = sns.FacetGrid(data = df_group_speed, col = 'gp_name', col_wrap=5)

g.map(plt.scatter, 'year', 'fastestLapSpeed', alpha = 0.8, linewidth=.8, edgecolor="black", s = 100)

g.set_titles("{col_name}")
g.set_xlabels('year')
g.set_ylabels('Average fastest speed (km/h)')
plt.subplots_adjust(top=0.92)
g.fig.suptitle('Average speed amongst all teams during the fastest lap at individual GPs');


# In[57]:


df.describe()


# In[ ]:





# In[ ]:





# In[ ]:




