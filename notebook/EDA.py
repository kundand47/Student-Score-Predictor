#!/usr/bin/env python
# coding: utf-8

# In[19]:


import numpy as np
import pandas as pd

import matplotlib.pyplot as plt
import seaborn as sns


# In[20]:


df = pd.read_csv('data/stud.csv')

df.head()


# In[21]:


df.shape


# In[22]:


df.info()


# In[23]:


df.describe()


# In[24]:


df.isnull().sum()


# In[26]:


df.duplicated().sum()


# In[27]:


df.select_dtypes(include='object').columns


# In[28]:


for col in df.select_dtypes(include='object').columns:
    print(df[col].value_counts())


# In[29]:


sns.histplot(df['math score'], kde=True)

plt.title('Math Score Distribution')
plt.show()


# In[30]:


sns.heatmap(
    df[['math score', 'reading score',
        'writing score']].corr(),
    annot=True,
    cmap='coolwarm'
)

plt.show()


# In[ ]:




