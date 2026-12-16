# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC # What is One Hot Encoding?
# MAGIC - One-Hot Encoding is data preprocessing technique that converts categorical data into seperate numerical columns containing 0s and 1s.
# MAGIC > - Categorical data: data that represents groups or categories, such as gender, colour, city, departments
# MAGIC > - Encoding: Converting words/text into numbers
# MAGIC > - One-hot: binary indicator that corresponds with each category, 1 = Yes/True/Present and, 0 =  No/False/Not

# COMMAND ----------

# MAGIC %md
# MAGIC #How does One-Hot Encoding work?
# MAGIC - It creates indicator columns for categories and marks the matching category with 1.
# MAGIC - One-hot encoding uses **pd.get_dummies()** in pandas or **OneHotEncoder** in Scikit-Learn library to encode data.
# MAGIC
# MAGIC Suppose you have this data:
# MAGIC ![image_1792413808683.png](./image_1792413808683.png "image_1792413808683.png")
# MAGIC
# MAGIC Step 1: Identify the categories
# MAGIC - One-hot encoding will identify the two unique categories in the categorical column 'Gender'
# MAGIC > - Female
# MAGIC > - Male
# MAGIC
# MAGIC Step 2: Create a column for each category
# MAGIC - Encoding separates the categorical column into numerical columns of Female and Male
# MAGIC
# MAGIC Step 3: Assigns 0s and 1s
# MAGIC - The numerical columns contain 0s and 1s 
# MAGIC - 1 is assigned when a category matches the patient's gender and 0 when it doesn't, this converts categorical data into numeric data
# MAGIC - Python code: 
# MAGIC ![image_1792414815846.png](./image_1792414815846.png "image_1792414815846.png")
# MAGIC > - pd.get_dummies identifies the gender categories (Step 1)
# MAGIC > - It created a column for each category
# MAGIC > - It assigned 1 or 0 depending on the value in each row
# MAGIC > - dtype=int ensured that the results were integers rather than Boolean (True and False)
# MAGIC

# COMMAND ----------

import pandas as pd 

#Create sample data
df = pd.DataFrame({
    "Gender": ["Female", "Male", "Female", "Female"]
})

# Convert Gender into numerical columns 
encoded_df = pd.get_dummies(df,dtype=int)

#Display the result
print(encoded_df)

# COMMAND ----------

# MAGIC %md
# MAGIC # When should One-Hot encoding be used?
# MAGIC One-Hot Encoding is useful w**hen you have categorical data that needs to be converted into numerical features for analysis and machine learning**.
# MAGIC For example, an Online Shop **dataset** will have a **categorical column** called Product_category, the examples of **categorical data/categories** within it will be Electronics, Clothing, and Furniture
# MAGIC - A machine learning model can be built to predict the probability of a product being returned (regression) or customer segment (classification)
# MAGIC - It will convert the categories into binary columns of 0s and 1s for the model to predict any continuous number (regression) or distinct label
# MAGIC
# MAGIC ### When to avoid it?
# MAGIC - When a categorical column has a lot of unique categories. 
# MAGIC > - For example, hundreds or thousands of categories alongside thousands of different identifiers, creating a separate column for each of the categories and ids would produce a veru large dataset 

# COMMAND ----------

# MAGIC %md
# MAGIC # Advantages and limitations
# MAGIC
# MAGIC Advantages: 
# MAGIC 1. Easy to understand
# MAGIC > - The resulting values are straightforward: 1 indicates a match and 0 indicates no match.
# MAGIC 2. Avoids inventing an order between categories
# MAGIC > - unlike Label encoding, which assigns values such as 1, 2, and 3 next to the category incorrectly suggesting an order or ranking thathdoes not exist, 
# MAGIC > - one-hot encoding allows machine learning algorithms to use categorical data without introducing any artificial ranking - this avoids a model interpreting the numbers as having numerical relationship where one category can be interpreted as greater than the other based on numerical ranking.
# MAGIC 3. Works with many machine learning algorithms
# MAGIC > - It is commonly used to prepare categorical features for algorithms such as linear regression and logistic regression
# MAGIC
# MAGIC Limitations:
# MAGIC 1. It can create too many colunmns
# MAGIC > - If you have 100 different product categories, one-hot encoding could create 100 new columns, this can increase memory usage and make the dataset more complicated.
# MAGIC 2. It can produce sparse data
# MAGIC > - A sparse data contains many zeros. For example, if you have 100 categories, a single observation may contain 1 and 99 zeros
# MAGIC 3. It does nor automatically solve unseen categories 
# MAGIC > - Suppose your training data contains Female and Male, but new data contains Other, your encoding method must be prepared to handle that new category.
# MAGIC > - Scikit-Learn's OneHotEncoder provides options such as handle_unknown='ignore' to help with this situation.

# COMMAND ----------

# MAGIC %md
# MAGIC # Important distinction
# MAGIC There are two related Python tools that can be used in one-hot encoding:
# MAGIC 1. pd.get_dummies() - a convenient pandas function for quickly converting categorical columns into numerical columns.
# MAGIC 2. OneHotEncoder() - a scikit-learn tool that is especially useful when building machine learning workflows, the machine can learn the categories from training data and reuse the same encoding on new data without crashing.

# COMMAND ----------

# MAGIC %md
# MAGIC # One-Hot Encoding without importing Scikit-Learn 
# MAGIC - Using only pd.get_dummies to encode;
# MAGIC  - Fast data exploration and data analysis
# MAGIC  - Cannot handle new categories 
# MAGIC  - Cannot be saved to a file
# MAGIC - Scikit-Learn - for production of machine learning pipelines for real model that needs to relaiably predict real outcomes

# COMMAND ----------

# MAGIC %md
# MAGIC # Practical Dataset : Hospital Admission

# COMMAND ----------

# MAGIC %md
# MAGIC ### Original dataset: Before One-Hot Encoding

# COMMAND ----------

# 0. Import Library
import pandas as pd

# COMMAND ----------

# 1. Create sample hospital data
data = {
    "Patient": [1, 2, 3, 4],
    "Gender": ["Female", "Male", "Female", "Female"],
    "Admission_Type": ["Emergency", "Elective", "Urgent", "Emergency"],
    "Readmission": ["Yes", "No", "Yes", "No"]    
}

df = pd.DataFrame(data) #Converting data into dataframe for Pandas

#Display dataset
print(df)

# COMMAND ----------

display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Applying One-Hot Encoding in Pandas: Using pd.get_dummies()

# COMMAND ----------

# 2. Convert the categorical data (text columns) into seperate numerical columns (binary columns)
encoded_df = pd.get_dummies(df, columns=["Gender", "Admission_Type", "Readmission"], dtype=int) #dtype=int makes the new values or output integers i.e. 1 and 0 instead of True or False

# Display the encoded dataset
print("---Transformed Data For Machine Learning---")
display(encoded_df)

# COMMAND ----------

encoded_df.shape

# COMMAND ----------

encoded_df.columns

# COMMAND ----------

# MAGIC %md
# MAGIC ###### Code explanation and Output explanation
# MAGIC 1. Code:
# MAGIC  - Code is the shorter and simple version because pandas handles the encoding and DataFrame creation,
# MAGIC  - It also keeps the original 'Patient' and 'Readmission' colummns automatically
# MAGIC  - pd.get_dummies performs one-hot encoding, converts categorical variables into binary columns _by creating new binary columns for each unique value in the categorical column_
# MAGIC  - df is the original Dataframe to transform
# MAGIC  - columns=["Gender"...] tells pandas which columns to encode
# MAGIC  - dtype=int makes the new values integers (1 and 0) instead of Boolean values (True and False)
# MAGIC  - encoded_df= stores the result in a new DataFrame
# MAGIC
# MAGIC 2. Output:
# MAGIC  - Categorical columns disappear and expand into seperate binary columns ()
# MAGIC  - The original categorical/nominal columns get replaced by the encoded columns,
# MAGIC  - While the 'Patient' column gets unchanged because it was not included in the columns=[...] list, as it was already a numerical column in the original dataset 
# MAGIC  - 1s mean Yes/True
# MAGIC  - 0s mean No/False
# MAGIC  - Pandas has picked up on redundacy in the output as checked by .shape and .columns

# COMMAND ----------

# MAGIC %md
# MAGIC ###### Removing unneccesary columns: drop_first=True setting
# MAGIC - drop_first=True removes the first category for each encoded feature 

# COMMAND ----------

# 2. Convert the categorical data (text columns) into seperate numerical columns (binary columns)
encoded_df = pd.get_dummies(df, columns=["Gender", "Admission_Type", "Readmission"], drop_first=True, dtype=int)

# Display cleaner and smaller encoded dataset
display(encoded_df)

# COMMAND ----------

# MAGIC %md
# MAGIC ###### Output from removing redundancy in code
# MAGIC - Gender: The computer instantly knows that a 0 in Gender_Male means they are Female.
# MAGIC - Admission_Type: Patient 2 has 0 for both Emergency and Urgent, because they are both 0, the computer can deduce the admission type to be the missing option: Elective - doesn't require immediate emergency care, it is a scheduled stay/visit in hospital.
# MAGIC - Readmission: If Readmission_Yes is 1, the patient was readmitted. If it is 0(like Patient 2 and 4), they were not.

# COMMAND ----------

# MAGIC %md
# MAGIC #One-Hot Encoding with Scikit-Learn: OneHotEncoder Code
# MAGIC - To use Scikit-Learn for your encoding, we replace pd.get_dummies() by OneHotEncoder,
# MAGIC - Best used for building Machine Learning Model,
# MAGIC - Ensures reliable predictions in real model,
# MAGIC - Enables model to handle new data or new categories that were not present during training with no limitations,
# MAGIC > - OneHotEncoder does not make the model rely only on data it was trained using the original columns,
# MAGIC > - It fits the encoder on the training data and then reuse it on the test data
# MAGIC > - You can also configure how it handles unseen categories for example, with handle_unknown='ignore', an unseen category is represented by zeros acrosss that feature's encoded columns.
# MAGIC - Enables you to build a reusable preprocessing pipeline with scikit-learn,
# MAGIC - Encoder behaves like the machine learning model: it learns the categories from the training data first using the .fit(), and then it memorizes the categorical data, when new data e.g new patient data comes in, it passes through the saved encoder and it formats it perfectly every time

# COMMAND ----------



# COMMAND ----------

# 0. Import Libraries
import pandas as pd
from sklearn.preprocessing import OneHotEncoder

# COMMAND ----------

# 1. Create Sample hospital data as a DataFrame 
df=pd.DataFrame ({
    "Patient": [1, 2, 3, 4],
    "Gender":["Female", "Male", "Female", "Female"],
    "Admission_Type": ["Emergency", "Elective", "Urgent", "Emergency"],
    "Readmission": ["Yes", "No", "Yes", "No"]    
})

# Display dataset
print(df)

# COMMAND ----------

# 2. Select the columns we want to convert into numbers/ binary columns
categorical_cols = ["Gender", "Admission_Type"]

# COMMAND ----------

# 3. Create the encoder
encoder = OneHotEncoder(drop="first", sparse_output=False)

## drop="first" removes the redunant columns/ remove one category from each column
## sparse_output=False returns a normal array of numbers

# COMMAND ----------

# 4. Train the encoder and transform the data - this is where the encoder learns the hospital categorical variables and convert them into numbers
encoded_array = encoder.fit_transform(df[categorical_cols])

# COMMAND ----------

# 5. Get the names of the new columns & Turn encoded results into a clean Pandas DataFrame
encoded_cols = encoder.get_feature_names_out(categorical_cols)
encoded_df = pd.DataFrame(encoded_array, columns=encoded_cols, dtype=int)

display(encoded_df)

# COMMAND ----------

# 6. Combine the patient ids, target column  and encoded columns
final_df = pd.concat([df[["Patient", "Readmission"]], encoded_df], axis=1)

display(final_df)

# COMMAND ----------

# MAGIC %md
# MAGIC ###### Output notes:
# MAGIC - _encoder.fit_transform()_  is used fro training data, it enables machine to learn the categories and then converst them into numbers 
# MAGIC - We created _encoder_ in step 3,
# MAGIC - Because we used _ .fit_transform()_, the encoder object now permanently knows thath the hospital tracks 'Gender' (Female/Male) and 'Admission_Type' (Emergency/Elective/Urgent),
# MAGIC - _drop="first"_ the first category gets removed or ommitted in the encoded columns 
# MAGIC - pd.concat() joins the selected original ccolumns with the new encoded columns 
# MAGIC - axis=1 means that pandas combines the DataFrames horizontally, placing their columnms side by side
# MAGIC