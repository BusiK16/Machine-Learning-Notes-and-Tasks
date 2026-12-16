# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC # Label Encoding:
# MAGIC ###Assigning numbers(integers) to words

# COMMAND ----------

# MAGIC %md
# MAGIC ##### 0. Basic Structure

# COMMAND ----------

# Import Libraties
from sklearn.preprocessing import LabelEncoder
import pandas as pd
import numpy as np

# COMMAND ----------

# Create Sample data of Categories
df=pd.DataFrame ({
    "Category" : ["A", "B", "C", "A"]
})
df.head()

# COMMAND ----------

# Applying 'Transform', calling the LabelEncoder to create a new column using the label encoder
le=LabelEncoder()
df["Category_encoded"]=le.fit_transform(df["Category"]) # this creates new column called 'Category_encoded' and encodes data into different labels

print(df)
### So data (Category) is now encoded as A = 0, B = 1, C = 2
### So we've encoded labels (words to numbers)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Notes:
# MAGIC - Label encoding assigns unique integer to each category
# MAGIC - It preserves uniqueness of  values while minimizing dimensionality,
# MAGIC - Simply put, it answers, "How can I convert categories into numbers without expanding the feature space?",
# MAGIC - By assinging integers, we implicitly place categories along a single numeric axis,
# MAGIC - And, even if no order (rank) exists conceptually , the numnbers impose one mathematically, i.e 0 < 1 < 2 

# COMMAND ----------

# MAGIC %md
# MAGIC ####1. Assigning integers to colours example:

# COMMAND ----------

#import Scikit-Learn
from sklearn.preprocessing import LabelEncoder

# COMMAND ----------

# Data
colours = ["Red", "Blue", "Green", "Red" ]

# COMMAND ----------

# Create encoder
encoder = LabelEncoder()

# COMMAND ----------

# Encode labels - Convert text to numbers
encoded_colours = encoder.fit_transform(colours)

print(encoded_colours)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Ordinal Encoding - Hierarchical Encoding vs Label Encoding vs One-Hot Encoding
# MAGIC - Assinging numbers to categories based on their natural order or hierarchy
# MAGIC - While Label Encoding assigns numbers to categorues, usually used for target variables (labels),
# MAGIC - And One-Hot Encoding is used when categories have no natural order, such as colours, cities, or gender

# COMMAND ----------

# MAGIC %md
# MAGIC ###2. Ordinal Encoding example

# COMMAND ----------

#Import Scikit-Learn
from sklearn.preprocessing import OrdinalEncoder

# COMMAND ----------

# Data - education
education = [["Primary"], ["Secondary"], ["Degree"]]

# COMMAND ----------

# Covert encoder 
encoder = OrdinalEncoder(categories=[["Primary", "Secondary", "Degree"]])

# COMMAND ----------

# Transform 
encoded = encoder.fit_transform(education)

print(encoded)

# COMMAND ----------

# DBTITLE 1,Put everything in a table
#Put everything in a table
oe = OrdinalEncoder(categories=[["Primary", "Secondary", "Degree"]])
df_education = pd.DataFrame(education, columns=["Education"])
df_education["Education_encoded"] = oe.fit_transform(df_education[["Education"]])

print(df_education)


# COMMAND ----------

# You can add emojis directly in comments by typing or pasting the emoji character 🎉
# For example, here's a confetti emoji in a comment: 🎊

# You can also include emojis in print statements:
print("Label Encoding complete! 🎊🎉")

# Tip: On most keyboards you can insert emojis with:
#   Windows  : Win + . (period)
#   Mac      : Cmd + Ctrl + Space
# Or simply copy and paste the emoji (🎊) into your cell.