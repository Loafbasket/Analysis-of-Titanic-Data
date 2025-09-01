#!/usr/bin/env python
# coding: utf-8

# Problem Statement :  Analysis of titanic dataset

# In[2]:


# Step 1 : Import the data in pandas
import pandas as pd
df_titanic = pd.read_csv(r"C:\Users\Abidingvoice\Titanic_Dataset_dummy.csv") # eg : .csv , .xlsx, json,...

df_titanic


# In[3]:


# quantity of data
# rows , columns
df_titanic.shape


# In[4]:


df_titanic.columns 


# In[5]:


# Quality of data 
 # 1. if data has missing values 
 # 2. if data has duplicate rows


# In[6]:


# 1. if data has missing values 
# Note : NAN represents missing value

df_titanic.isna().sum() # in each column how many values are missing


# Age column doesn't have 177 people details 
# Cabin column doesn't have 701 people details 
# Embarked column doesn't have 2 people details 


# In[7]:


# 2. if data has duplicate rows

df_titanic.duplicated().sum() # total number of duplicate rows

# there are 39 duplicate rows


# In[8]:


# ACTIONS FOR DUPLICATES :
    # we can keep this duplicates and start our analysis 
    # DROP THE DUPLICATES


# In[9]:


df_titanic.drop_duplicates(inplace = True) # it means permanent removal of duplicates


# In[10]:


df_titanic.shape


# In[11]:


# ACTIONS FOR MISSING VALUES :

    # 1. DROP THE MISSING VALUES 
       # 1. DROP THE ROWS 
       # 2. DROP THE COLUMNS

    # 2. FILL THE MISSING VALUES
       # 1. FILL THE ROWS 
       # 2. FILL THE COLUMNS


# In[12]:


# IN case if the column has more then 40% data missing then DROP the column
# IN case if the column has less then 40% data missing then FILL the value 


# In[13]:


df_titanic['Age'].isna().sum() # missing values in AGE column


# In[14]:


len(df_titanic['Age']) # total number of rows


# In[15]:


df_titanic['Age'].isna().sum() / len(df_titanic['Age'])


# In[16]:


df_titanic['Age'].isna().sum() / len(df_titanic['Age']) * 100


# In[17]:


# the data is less then 40% missing value so we will fill the value.


# In[18]:


# How to fill the values? 
# select the column in which you want to fill the values

df_titanic['Age'].fillna(35, inplace = True)


# In[19]:


# check again to cross verify the missing values in age column
df_titanic['Age'].isna().sum()


# In[20]:


df_titanic['Cabin'].isna().sum() # missing values in CABIN column


# In[21]:


len(df_titanic['Cabin']) # total number of rows


# In[22]:


df_titanic['Cabin'].isna().sum() / len(df_titanic['Cabin'])


# In[23]:


df_titanic['Cabin'].isna().sum() / len(df_titanic['Cabin']) * 100


# In[24]:


# the data is more than 40% missing value so we will drop the column.


# In[25]:


# drop the column

df_titanic.drop('Cabin' , axis  = 1, inplace = True)


# In[26]:


df_titanic.head()


# In[27]:


df_titanic['Embarked'].isna().sum() # missing values in CABIN column


# In[28]:


len(df_titanic['Embarked']) # total number of rows


# In[29]:


df_titanic['Embarked'].isna().sum() / len(df_titanic['Embarked']) * 100


# In[30]:


# the data is less then 40% missing value so we will fill the value.


# In[31]:


# WHICH ALL VALUES ARE THERE IN THIS COLUMNS

df_titanic['Embarked'].unique()


# In[32]:


df_titanic['Embarked'].fillna("Q", inplace = True)


# In[33]:


df_titanic['Embarked'].isna().sum()


# In[34]:


df_titanic.isna().sum()


# In[35]:


# Analysis of titanic data set


# In[36]:


df_titanic.head()


# In[37]:


df_titanic.shape


# In[38]:


# df_titanic.tail()


# In[39]:


# Identify the data inside each column

df_titanic.info()


# In[40]:


# object is string , # int - integer , # float - integer with decimal


# In[41]:


# UNDERSTANDING THE DATA :

    # 1. Continious Data 
    # 2. Categorical Data


# 1. Continious Data : Simpler less repeatative values : like age,name, salary, marks, tax ....
# 
# 2. Categorical Data : Simpler less repeatative values : like age_group, salary_category , grade, tax_applicable_or_not ....

# In[42]:


df_titanic['PassengerId'].nunique() # no. of unique or different values # CONTINIOUS DATA


# In[43]:


df_titanic['Survived'].nunique() # no. of unique or different values


# In[44]:


df_titanic['Survived'].value_counts() # CATEGORCAL COLUMN


# In[45]:


# DO THIS FOR ALL THE COLUMNS


# In[46]:


# START BUILDING THE INSIGHTS


# In[47]:


df_titanic


# In[48]:


# how many people on boreded that ship ?

len(df_titanic)


# In[49]:


# how many people survived ?
df_titanic['Survived'].value_counts()


# In[50]:


condition = df_titanic['Survived'] == 1

df_titanic[ condition ]  # DATA FOR CONDITION


# In[51]:


# How many males survived ?
condition1 = df_titanic['Sex'] == "male"
condition2 = df_titanic['Survived'] == 1


df_titanic[ condition1 & condition2 ]  # DATA FOR CONDITION


# In[52]:


# How many % of males died?

# How many males survived ?
condition1 = df_titanic['Sex'] == "male"
condition2 = df_titanic['Survived'] == 0


len(df_titanic[ condition1 & condition2 ]) /  len(df_titanic) * 100  # DATA FOR CONDITION


# In[53]:


# How many females with age less than 30 survied and belongs to pClass 1?

condition1 = df_titanic['Sex'] == "female"
condition2 = df_titanic['Survived'] == 1
condition3 = df_titanic['Age'] < 30
condition4 = df_titanic['Pclass'] == 1

df_titanic[ condition1 & condition2 & condition3 & condition4]


# In[54]:


len(df_titanic[ condition1 & condition2 & condition3 & condition4])


# In[ ]:




