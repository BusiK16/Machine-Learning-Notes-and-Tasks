# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC # Matplotlib in Python

# COMMAND ----------

# MAGIC %md
# MAGIC ###1. What is Matplotlib?
# MAGIC - Matplotlib is a Python data visualisation library used to create graphs, charts and other visual representations of data. 
# MAGIC > - It helps us transform raw numerical data into visuals that are easier to understand, analyse and interpret.
# MAGIC - How to install and use on databricks:
# MAGIC > - `pip install Matplotlib`
# MAGIC > - `import matplotlib.pyplot as plt`

# COMMAND ----------

# MAGIC %md
# MAGIC ###2. What is the function of Matplotlib?
# MAGIC - Matplotlib is mainly used for data visualisation.
# MAGIC - Other functions include: 
# MAGIC > - Visualising data: Converts numerical data into graphs and charts
# MAGIC > - Identifying trends: Helps us identify patterns and changes in data
# MAGIC > - Comparing information: Makes it easier to compare different categories
# MAGIC > - Identifying outliers: Helps us visually identify unusual values
# MAGIC > - Communicating insights: Makes findings easier to present and explain.
# MAGIC - Common visualisations created using Matplotlib:
# MAGIC > - Line graphs - showing trends over time
# MAGIC > - Bar Chart - comparing categories
# MAGIC > - Pie Chart - showing proportions
# MAGIC > - Histograms - showing data distributions
# MAGIC > - Scatter plots - identifying relationships between variables
# MAGIC > - Boxplots - identifying potential outliers

# COMMAND ----------

# MAGIC %md
# MAGIC ###3. How does Matplotlib work?
# MAGIC Matplotlib works within Python. First, we import the library before using its functions:
# MAGIC > - `import matplotlib.pyplot as plt`
# MAGIC 1. `matplotlib` is the master package (the library).
# MAGIC 2. `.pyplot` is a specific module inside that library.
# MAGIC 3. `plt` is just the short nickname (alias) we give to `matplotlib.pyplot`.
# MAGIC
# MAGIC The components:
# MAGIC > - `plt.plot()` - Creates a line graph
# MAGIC > - `plt.bar()` - Creates a bar chart
# MAGIC > - `plt.hist()` - Creates a histogram
# MAGIC > - `plt.scatter()` - Creates a scatter plot
# MAGIC > - `plt.title()` - Adds a chart title
# MAGIC > - `plt.xlabel()` - Labels the x-axis
# MAGIC > - `plt.ylabel()` - Labels the y-axis
# MAGIC > - `plt.show()` - Displays the chart
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC ###4. Practical Example - Monthly Sales Analysis

# COMMAND ----------

# Install Matplotlib
%pip install matplotlib

# COMMAND ----------

# Import Matplotlib alone
import matplotlib.pyplot as plt

# COMMAND ----------

# Create sample dataset
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']

sales = [10000, 15000, 12000, 20000, 25000, 18000]

# Create a bar chart
plt.bar(months, sales)

# Add chart title and labels 
plt.title('Monthly Sales Performance')
plt.xlabel('Months')
plt.ylabel('Sales (R)')

# Display the chart
plt.show()

# COMMAND ----------

# MAGIC %md
# MAGIC ### Other additional components: Customisation
# MAGIC > - Colours - `color=`
# MAGIC > - Figure size/ adjust graph dimension - `plt.figure(figsize=(10,5))
# MAGIC > - Gridlines - `plt.grid()`
# MAGIC > - Legend - `plt.legend()`
# MAGIC > - Data labels - `plt.text()`
# MAGIC > - Markers - `marker=`
# MAGIC > - Font size - `fontsize=`
# MAGIC > - Transparency - `alpha=`
# MAGIC > - Axis limits - `plt.xlim()/plt.ylim()`
# MAGIC > - Rotation - `plt.xticks(rotation=45)`
# MAGIC > - Save graph as image - plt.savefig()

# COMMAND ----------

# Example of customisation on sales graph
import pandas as pd
import matplotlib.pyplot as plt

# COMMAND ----------

# Create sample dataset
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
sales = [10000, 15000, 12000, 20000, 25000, 18000]

data = pd.DataFrame({'Months': months, 'Sales': sales})

counts = data['Sales'].value_counts()

# Set graph dimensions
plt.figure(figsize=(10,5))

# Create a bar chart
plt.bar(months, sales,
        color='orange', edgecolor='black',
        label='Monthly Sales')

# Add chart title and labels 
plt.title('Monthly Sales Performance', fontsize=16)
plt.xlabel('Months', fontsize=12)
plt.ylabel('Sales (R)', fontsize=12)

# Add gridlines
plt.grid(axis='y', linestyle='-', alpha=1) 

# Add data labels
for i, value in enumerate(sales):
    plt.text(i, value, 
             f'R{value:,}', ha='center',
    va='bottom')


# Add legend
plt.legend()

# Display the chart
plt.show()

# COMMAND ----------

import pandas as pd

# Build a DataFrame from the notebook's sample dataset
data = pd.DataFrame({'Months': months, 'Sales': sales})

counts = data['Sales'].value_counts()

# COMMAND ----------

# MAGIC %md
# MAGIC # Summary
# MAGIC - Matplotlib is a python library used to create visualizations from data
# MAGIC - To import use `import matplotlib.pyplot as plt`
# MAGIC > - `pyplot` provides functions for creating and customizing plots 
# MAGIC - Matplotlib gives us full control over plots
# MAGIC - Works well with pandas and numpy

# COMMAND ----------

# MAGIC %md
# MAGIC