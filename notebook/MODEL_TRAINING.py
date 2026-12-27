#!/usr/bin/env python
# coding: utf-8

# In[4]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

import warnings
warnings.filterwarnings('ignore')

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import (
    RandomForestRegressor,
    GradientBoostingRegressor,
    AdaBoostRegressor
)

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

import os
import joblib


# In[ ]:


# load the dataset

df = pd.read_csv('data/stud.csv')

df.head()


# In[6]:


# Separate X and Y

X = df.drop(columns=['math score'])

y = df['math score']

print("Independent Variables:")
print(X.head())

print("\nDependent Variable:")
print(y.head())


# In[ ]:


# Identify numerical and categorical columns

numerical_columns = X.select_dtypes(
    include=np.number
).columns

categorical_columns = X.select_dtypes(
    include='object'
).columns

print("Numerical Columns:", list(numerical_columns))

print("Categorical Columns:", list(categorical_columns))


# In[ ]:


# train test split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training Data:", X_train.shape)
print("Testing Data:", X_test.shape)


# In[11]:


# Data Processing

numerical_pipeline = Pipeline(
    steps=[
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', StandardScaler())
    ]
)

categorical_pipeline = Pipeline(
    steps=[
        ('imputer', SimpleImputer(strategy='most_frequent')),
        ('onehotencoder', OneHotEncoder(handle_unknown='ignore'))
    ]
)

preprocessor = ColumnTransformer(
    transformers=[
        ('numerical', numerical_pipeline, numerical_columns),
        ('categorical', categorical_pipeline, categorical_columns)
    ]
)


# In[13]:


# create machine Learning models

models = {
    "Linear Regression": LinearRegression(),

    "Decision Tree": DecisionTreeRegressor(
        random_state=42
    ),

    "Random Forest": RandomForestRegressor(
        random_state=42
    ),

    "Gradient Boosting": GradientBoostingRegressor(
        random_state=42
    ),

    "AdaBoost": AdaBoostRegressor(
        random_state=42
    )
}


# In[14]:


# train and evalute models

model_results = []

trained_models = {}

for name, algorithm in models.items():

    model = Pipeline(
        steps=[
            ('preprocessor', preprocessor),
            ('regressor', algorithm)
        ]
    )

    # Train model
    model.fit(X_train, y_train)

    # Make predictions
    y_pred = model.predict(X_test)

    # Evaluate model
    mae = mean_absolute_error(y_test, y_pred)

    mse = mean_squared_error(y_test, y_pred)

    rmse = np.sqrt(mse)

    r2 = r2_score(y_test, y_pred)

    model_results.append({
        'Model': name,
        'MAE': mae,
        'MSE': mse,
        'RMSE': rmse,
        'R2 Score': r2
    })

    trained_models[name] = model

    print(f"\n{name}")
    print("MAE:", mae)
    print("MSE:", mse)
    print("RMSE:", rmse)
    print("R2 Score:", r2)


# In[15]:


# Compare model performance 

results_df = pd.DataFrame(model_results)

results_df = results_df.sort_values(
    by='R2 Score',
    ascending=False
)

results_df


# In[16]:


# visualix model comparison

plt.figure(figsize=(10, 5))

sns.barplot(
    data=results_df,
    x='Model',
    y='R2 Score'
)

plt.title('Model Performance Comparison')
plt.xticks(rotation=45)
plt.show()


# In[17]:


# select base model

best_model_name = results_df.iloc[0]['Model']

best_model = trained_models[best_model_name]

print("Best Model:", best_model_name)
print("Best R2 Score:", results_df.iloc[0]['R2 Score'])


# In[18]:


# save the best model 

os.makedirs('artifacts', exist_ok=True)

joblib.dump(
    best_model,
    'artifacts/best_model.joblib'
)

print("Best model saved successfully!")


# In[19]:


# load the saved model 

loaded_model = joblib.load(
    'artifacts/best_model.joblib'
)

print("Model loaded successfully!")


# In[20]:


# make a sample prediction 

sample_data = X_test.iloc[[0]]

prediction = loaded_model.predict(sample_data)

print("Student Information:")
print(sample_data)

print("\nPredicted Math Score:", prediction[0])

print("Actual Math Score:", y_test.iloc[0])


# In[ ]:




