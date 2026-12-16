# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC  %restart_python 
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC # Building graphs using Matplotlib (07/10/2026)

# COMMAND ----------

# MAGIC %md
# MAGIC ##0. Import Libraries

# COMMAND ----------

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# COMMAND ----------

# MAGIC %md
# MAGIC ### 1. Creating sample data

# COMMAND ----------

months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [120, 180, 150, 220, 280]

# COMMAND ----------

# MAGIC %md
# MAGIC ###2. Creating plots (graphs)

# COMMAND ----------

# Creating a line graph
plt.plot(months,sales)

# COMMAND ----------

# Add title and labels on graph
plt.plot (months, sales)
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.show ##displays the plot