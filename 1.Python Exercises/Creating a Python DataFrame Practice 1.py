# Databricks notebook source
!pip install pandas

dbutils.library.restartPython()

# COMMAND ----------

dbutils.library.restartPython()

# COMMAND ----------

import pandas as pd

# COMMAND ----------

# Creating my customer data table inside a dictionary
data= {
    "Cust_ID": [101, 102, 103, 104],
    "Name": ["John", "Peter", "Jude", "Busisiwe"],
    "Age": [58, 30, 77, 28],
    "City": ["Cape Town", "Durban", "Pretoria", "Johannesburg"]
}

# Declaring my table as a Dataframe - Converting data to DataFrame
df = pd.DataFrame(data) ## Here, what I'm saying is that inside the df, the information/ values of 'data' are contained and pandas executes it

# Displaying my Dataframe/ Python Table
display(df)



# COMMAND ----------

# Applying Python Functions 

## See First Rows
df.head(3)

# COMMAND ----------

## See Last Rows
df.tail(2)

# COMMAND ----------

## See Table Size
df.shape  ### number(rows, columns)

# COMMAND ----------

## See the names of my dataframe columns
df.columns

# COMMAND ----------

## See Data Types of my columns
df.dtypes

# COMMAND ----------

## See the general information about my DataFrame 
df.info() ### This will give all information about the table, the library name (used in the notebook environment), the index of the rows, the number of rows and columns, the column names, null count in each column, data types and a summary of data types. plus the space usage

# COMMAND ----------

## See the statistical summary
df.describe() #Shows the stats summary of only the numerical data i.e. numerical/int columns = percentiles, mean. min/max, count, standard deviation