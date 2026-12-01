#!/usr/bin/env python
# coding: utf-8

# In[28]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os


# In[29]:


sns.set_style("whitegrid")
df = pd.read_csv("C:\\Users\\Dell\\Downloads\\archive (2)\\IMDB Dataset.csv")


# In[30]:


df.head()


# In[31]:


df.tail()


# In[33]:


df.shape


# In[34]:


df.info()


# In[35]:


df.describe()


# In[36]:


df.isnull().sum()


# In[37]:


df['sentiment'].value_counts()


# In[38]:


df['sentiment'].value_counts(normalize=True) * 100


# In[39]:


sns.countplot(data=df, x='sentiment')
plt.title('Sentiment Distribution')
plt.xlabel('Sentiment') 
plt.ylabel('Count') 
plt.show()


# In[40]:


df.groupby('sentiment')['review_length'].describe()


# In[41]:


df['review_length'] = df['review'].apply(len)

sns.boxplot(data=df, x='sentiment', y='review_length')

plt.title('Review Length by Sentiment')
plt.xlabel('Sentiment')
plt.ylabel('Review Length')
plt.show()


# In[42]:


df['review_length'] = df['review'].apply(len)

sns.histplot(data=df, x='review_length', bins=50)

plt.title('Review Length Distribution')
plt.xlabel('Review Length')
plt.ylabel('Frequency')
plt.show()


# In[ ]:




