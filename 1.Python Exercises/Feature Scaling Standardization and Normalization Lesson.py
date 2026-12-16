# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC ### Import Library

# COMMAND ----------

import pandas as pd
from sklearn.preprocessing import StandardScaler

# COMMAND ----------

# MAGIC %md
# MAGIC ### Data Ingetsion

# COMMAND ----------

# Step 1: Create sample dataset
df = pd.DataFrame({
    "Age": [20, 30, 40, 50, 60],
    "Salary": [10000, 20000, 30000, 40000, 50000]
})

display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Feature Scaling

# COMMAND ----------

# Step 2: Initializing the StandardScaler
scaler = StandardScaler()

#Step 3: Scale both columns
scaled_data = scaler.fit_transform(df)

#Step 4: Convert scaled data into a DataFrame
df_scaled = pd.DataFrame(
    scaled_data,
    columns=df.columns  ### What does this do?
)

# Step 5: Display results
display(df_scaled.round(2))


# COMMAND ----------

# MAGIC %md
# MAGIC ###Normalization (Min-Max Scaling)

# COMMAND ----------

#0. Import Libraries
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# COMMAND ----------

# Using Age_Salary dataset created above df_scaled

# Step 2: Initializing the MinMaxScaler (Normalisation)
scaler = MinMaxScaler()

#Step 3: Scale both columns
scaled_data = scaler.fit_transform(df)

#Step 4: Convert scaled data into a DataFrame
df_scaled = pd.DataFrame(
    scaled_data,
    columns=df.columns  ### What does this do?
)

# Step 5: Display results
display(df_scaled)
