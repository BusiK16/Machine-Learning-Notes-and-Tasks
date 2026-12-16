# Databricks notebook source
# MAGIC %md
# MAGIC # Feature Selection 

# COMMAND ----------

# MAGIC %md
# MAGIC ###1. What is Feature Selection?
# MAGIC - Feature Selection is the processs of identifying the most relevant **input variables** that contribute to predicting the target variable.
# MAGIC > - Choosing which feature/predictor to keep,
# MAGIC > - Identifying important features
# MAGIC > - Reduces unnecesaary information 

# COMMAND ----------

# MAGIC %md
# MAGIC ###2. How does Feature Selection work?
# MAGIC - While EDA helps understand the dataset and identify patterns, Feature Selection investigates whether those patterns provide sufficient evidence to retain the predictors(features).
# MAGIC - It does this through various methods that depend on the relationships that you seek.
# MAGIC - It should be applied only on training data 

# COMMAND ----------

# MAGIC %md
# MAGIC ###3. Types of Feature Selection techniques

# COMMAND ----------

# MAGIC %md
# MAGIC #####3.1 Statistical Tests
# MAGIC - Is there evidence of a meaningful statistical relationship or difference between individual predictors and the target variable?
# MAGIC For example:
# MAGIC > - Does Admission Type have an association with Readmission?
# MAGIC > - Does the average length of stay differ between readmitted and non-readmitted?
# MAGIC > - Is age correlated with readmission?
# MAGIC
# MAGIC Types of Statistical Tests:
# MAGIC
# MAGIC a. Chi-square test
# MAGIC - Investigate whether two categorical variables are associated 
# MAGIC - It uses:
# MAGIC > - Contigency: a cross tabulation classifying two categorical variables
# MAGIC > - Chi-square: Evidence of an association
# MAGIC > - P-value: Statistical significance
# MAGIC > - Cramér's V: Strength of association
# MAGIC
# MAGIC Interpretation:
# MAGIC > - P-value < 0.05 = Statistically significant relationship.
# MAGIC > - P-value > 0.05 = Insufficient evidence of a relationship.
# MAGIC > - Higher Chi2 score =	Stronger evidence against independence
# MAGIC > - Lower Chi2 score (closer to 0) = Weaker evidence against independence
# MAGIC
# MAGIC Cramér's V - to measure the effect/strength of association
# MAGIC - 0.00–0.10 = Very weak
# MAGIC 0.10–0.30	Weak
# MAGIC 0.30–0.50	Moderate
# MAGIC Above 0.50	Strong
# MAGIC
# MAGIC b. T-Test
# MAGIC - Compares the means (averages)of a numerical variable betwen two independent groups (target classes)
# MAGIC -e.g Investigating whether readmitted patients have a different average hospital stay from patients who were not
# MAGIC - It uses:
# MAGIC > - Correlation coefficient (r) - positive or negative sign indicates direction
# MAGIC > - P-value (same interpretation as Chi2) i.e p-value < 0.05 = evidence that the group means differ, and p-value > 0.05 = insufficient evidence of a difference 
# MAGIC > - Cohen's d (measures the standardized difference between two group means):
# MAGIC > -- 0.2 = Small effect, 0.5 = Medium effect, 0.8 or above = Large effect
# MAGIC
# MAGIC c. Point-biseral correlation
# MAGIC - Measures strength and direction of the relationship between one continuous numerical variable and one binary variable.
# MAGIC - Interpretation: 
# MAGIC > - Close to 0 = very weak relationship
# MAGIC > - >= 0.5 Strong relationship
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC #####3.2 Mutual Information
# MAGIC - How much information does this feature provide about my target?

# COMMAND ----------

# MAGIC %md
# MAGIC #####3.3 Model-based Importance 
# MAGIC - Which features does my model consider important?
# MAGIC 1. Fit Random Forest Feature Importance
# MAGIC - You select your predictors and target
# MAGIC - You traiin a Random Forest Model
# MAGIC - Model learns from training data
# MAGIC - It calculates how much each feature contributes to reducing impurity across decision trees
# MAGIC - You rank the predictors according to their importance
# MAGIC
# MAGIC - Interpretation:
# MAGIC > - Model relies more on features with high importance scores (but score does not equal prediction accuracy)
# MAGIC
# MAGIC 2. Permutation Importance 
# MAGIC > - How much does my model rely on this feature for its predictions?
# MAGIC - Interpretation:
# MAGIC - High positive score = Model relies considerably on the feature
# MAGIC - Score close to zero = Feature contributes little measurable predictive value
# MAGIC - Negative Score = Shuffling the feature improved performance slighlty

# COMMAND ----------

# MAGIC %md
# MAGIC #####3.4 Check Redundancy
# MAGIC - Are there predictors that duplicate each other/multicollinearity?
# MAGIC - Redundancy occurs when two or more predictors contain overlapping or very similar information, for example; `Age`, `Age in months` and `Age group`, these variables represent similar information
# MAGIC - Checking redundancy is imprtant because highly correlated predictors can:
# MAGIC - Introduce multicollinearity
# MAGIC - Introduce complexity 
# MAGIC - Provide overlapping information
# MAGIC
# MAGIC 1. Correlation Matrix
# MAGIC - Identifies redundancy by answering, "How strongly are two numerical variables linearly related?"
# MAGIC - Interpretation:
# MAGIC - +1 = perfect positive correlation
# MAGIC - +0.8 to +0.99 = Very strong positive correlation
# MAGIC - 0 = No linear correlation
# MAGIC - -0.8 to -0.99 = Very strong negative correlation
# MAGIC - -1 = Perfect negative correlation
# MAGIC
# MAGIC For example:
# MAGIC - Age and Age in Months could give us 0.99 Correlation = a very strong correlation, you must investigate whether they represent the same information, you would generally retain one
# MAGIC - Previous admissions and Number of diagnosis could be 0.75 = there's a fairly strong relationship, but doesn't mean you should automatically remove one, investigate if they provide different predictive information
# MAGIC - Age and blood sugar level may be 0.15 = this could indicate weak linear correlation, meaning that there is little evidence of linear redundancy between these predictors.

# COMMAND ----------

# Independent t-test between each numerical predictor and the binary target Readmission
from scipy.stats import ttest_ind

# Split the data into the two Readmission groups
group_readmitted = df[df['Readmission'] == 1]
group_not_readmitted = df[df['Readmission'] == 0]

results = []

for col in numeric_cols:
    t_stat, p_value = ttest_ind(
        group_readmitted[col],
        group_not_readmitted[col],
        equal_var=False  # Welch's t-test, does not assume equal variances
    )

    results.append({
        'Numerical Predictor': col,
        'T-statistic': t_stat,
        'P-value': p_value,
        'Significant (p < 0.05)': 'Yes' if p_value < 0.05 else 'No'
    })

ttest_results = pd.DataFrame(results)
print(ttest_results.to_string(index=False))


# COMMAND ----------

