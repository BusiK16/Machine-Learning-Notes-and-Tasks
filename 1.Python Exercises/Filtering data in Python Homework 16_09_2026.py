# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "5"
# ///
# MAGIC %md
# MAGIC # 0. Import Library

# COMMAND ----------

import pandas as pd
import numpy as np

# COMMAND ----------

# MAGIC %md
# MAGIC # 1. Creating a dataframe 

# COMMAND ----------

# Creating a Pandas employee table, defined as df
data={
    "name":["Alice", "Bob", "Carol", "David"],
    "age":[22, 35, 28, 40],
    "city":["JHB", "CPT", "DBN", "JHB"],
    "salary":[150, 300, 250, 400]
}


# COMMAND ----------

# Declaring table as Pandas DataFrame
df=pd.DataFrame(data)

# COMMAND ----------

# Displaying my created Dataframe
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC # 2. Applying Pandas Filtering Statements

# COMMAND ----------

# 2.1 Filter people older than 30 - return rows whose age is greater than 30 - one codition
df[df["age"]>30]

# Bob (35) and David (40), ages meet the specified condition, where age >30, Alice and Carol don't

# COMMAND ----------

# 2.2 Filter by exact value - filtering data by one defined condition, where row must be == to specified value
df[df["city"] == "JHB"]

## Here we are saying, filter rows whose city is equal to/ exactly JHB, not any other

# COMMAND ----------

# 2.3 Filter using multiple conditions - using logical operators AND (&) and OR (|)

## a. Using '&' operator - both conditions must be met:
df[(df["age"]>25) & (df["salary"]>300)]


# COMMAND ----------

## b. Using '|' operator - at least one of the conditions must be met: 
df[(df["city"]== "JHB") | (df["age"]>=30)]

# COMMAND ----------

# 2.4 Filter using a list of values - .isin() and ~, on multiple values

## a. isin()
df[df["city"].isin(["JHB", "CPT"])] # this means, give me rows whose city values are JHB and CPT

# COMMAND ----------

## b. ~
df[~df["city"].isin(["JHB", "CPT"])] 
# this means, give me rows whose city namees are  not JHB and CPT, opposite return of a. = DBN

# COMMAND ----------

# 2.5 Filter data within a range - .between()
df[df["age"].between (0,30)]

# COMMAND ----------

#2.6 Filter missing values - .isna(): filtering rows where there's a missing value 
df[df["salary"].isna()]

# COMMAND ----------

# 2.7 Filtering non missing value - .notna()
df[df["salary"].notna()]

# COMMAND ----------

# MAGIC %md
# MAGIC ## Today's homework ends here ooooo