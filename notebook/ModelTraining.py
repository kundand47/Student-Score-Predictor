{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "661caa4d",
   "metadata": {},
   "outputs": [],
   "source": [
    "import numpy as np\n",
    "import pandas as pd\n",
    "import matplotlib.pyplot as plt\n",
    "import seaborn as sns\n",
    "\n",
    "import warnings\n",
    "warnings.filterwarnings('ignore')\n",
    "\n",
    "from sklearn.model_selection import train_test_split\n",
    "from sklearn.compose import ColumnTransformer\n",
    "from sklearn.pipeline import Pipeline\n",
    "\n",
    "from sklearn.preprocessing import OneHotEncoder, StandardScaler\n",
    "from sklearn.impute import SimpleImputer\n",
    "\n",
    "from sklearn.linear_model import LinearRegression\n",
    "from sklearn.tree import DecisionTreeRegressor\n",
    "from sklearn.ensemble import (\n",
    "    RandomForestRegressor,\n",
    "    GradientBoostingRegressor,\n",
    "    AdaBoostRegressor\n",
    ")\n",
    "\n",
    "from sklearn.metrics import (\n",
    "    mean_absolute_error,\n",
    "    mean_squared_error,\n",
    "    r2_score\n",
    ")\n",
    "\n",
    "import os\n",
    "import joblib"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "4b860fe1",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>gender</th>\n",
       "      <th>race/ethnicity</th>\n",
       "      <th>parental level of education</th>\n",
       "      <th>lunch</th>\n",
       "      <th>test preparation course</th>\n",
       "      <th>math score</th>\n",
       "      <th>reading score</th>\n",
       "      <th>writing score</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>female</td>\n",
       "      <td>group B</td>\n",
       "      <td>bachelor's degree</td>\n",
       "      <td>standard</td>\n",
       "      <td>none</td>\n",
       "      <td>72</td>\n",
       "      <td>72</td>\n",
       "      <td>74</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>female</td>\n",
       "      <td>group C</td>\n",
       "      <td>some college</td>\n",
       "      <td>standard</td>\n",
       "      <td>completed</td>\n",
       "      <td>69</td>\n",
       "      <td>90</td>\n",
       "      <td>88</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>female</td>\n",
       "      <td>group B</td>\n",
       "      <td>master's degree</td>\n",
       "      <td>standard</td>\n",
       "      <td>none</td>\n",
       "      <td>90</td>\n",
       "      <td>95</td>\n",
       "      <td>93</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>male</td>\n",
       "      <td>group A</td>\n",
       "      <td>associate's degree</td>\n",
       "      <td>free/reduced</td>\n",
       "      <td>none</td>\n",
       "      <td>47</td>\n",
       "      <td>57</td>\n",
       "      <td>44</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4</th>\n",
       "      <td>male</td>\n",
       "      <td>group C</td>\n",
       "      <td>some college</td>\n",
       "      <td>standard</td>\n",
       "      <td>none</td>\n",
       "      <td>76</td>\n",
       "      <td>78</td>\n",
       "      <td>75</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "   gender race/ethnicity parental level of education         lunch  \\\n",
       "0  female        group B           bachelor's degree      standard   \n",
       "1  female        group C                some college      standard   \n",
       "2  female        group B             master's degree      standard   \n",
       "3    male        group A          associate's degree  free/reduced   \n",
       "4    male        group C                some college      standard   \n",
       "\n",
       "  test preparation course  math score  reading score  writing score  \n",
       "0                    none          72             72             74  \n",
       "1               completed          69             90             88  \n",
       "2                    none          90             95             93  \n",
       "3                    none          47             57             44  \n",
       "4                    none          76             78             75  "
      ]
     },
     "execution_count": 5,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "# load the dataset\n",
    "\n",
    "df = pd.read_csv('data/stud.csv')\n",
    "\n",
    "df.head()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 6,
   "id": "999efba0",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Independent Variables:\n",
      "   gender race/ethnicity parental level of education         lunch  \\\n",
      "0  female        group B           bachelor's degree      standard   \n",
      "1  female        group C                some college      standard   \n",
      "2  female        group B             master's degree      standard   \n",
      "3    male        group A          associate's degree  free/reduced   \n",
      "4    male        group C                some college      standard   \n",
      "\n",
      "  test preparation course  reading score  writing score  \n",
      "0                    none             72             74  \n",
      "1               completed             90             88  \n",
      "2                    none             95             93  \n",
      "3                    none             57             44  \n",
      "4                    none             78             75  \n",
      "\n",
      "Dependent Variable:\n",
      "0    72\n",
      "1    69\n",
      "2    90\n",
      "3    47\n",
      "4    76\n",
      "Name: math score, dtype: int64\n"
     ]
    }
   ],
   "source": [
    "# Separate X and Y\n",
    "\n",
    "X = df.drop(columns=['math score'])\n",
    "\n",
    "y = df['math score']\n",
    "\n",
    "print(\"Independent Variables:\")\n",
    "print(X.head())\n",
    "\n",
    "print(\"\\nDependent Variable:\")\n",
    "print(y.head())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "71bacedd",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Numerical Columns: ['reading score', 'writing score']\n",
      "Categorical Columns: ['gender', 'race/ethnicity', 'parental level of education', 'lunch', 'test preparation course']\n"
     ]
    }
   ],
   "source": [
    "# Identify numerical and categorical columns\n",
    "\n",
    "numerical_columns = X.select_dtypes(\n",
    "    include=np.number\n",
    ").columns\n",
    "\n",
    "categorical_columns = X.select_dtypes(\n",
    "    include='object'\n",
    ").columns\n",
    "\n",
    "print(\"Numerical Columns:\", list(numerical_columns))\n",
    "\n",
    "print(\"Categorical Columns:\", list(categorical_columns))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "2792c737",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Training Data: (800, 7)\n",
      "Testing Data: (200, 7)\n"
     ]
    }
   ],
   "source": [
    "# train test split\n",
    "\n",
    "X_train, X_test, y_train, y_test = train_test_split(\n",
    "    X,\n",
    "    y,\n",
    "    test_size=0.2,\n",
    "    random_state=42\n",
    ")\n",
    "\n",
    "print(\"Training Data:\", X_train.shape)\n",
    "print(\"Testing Data:\", X_test.shape)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 11,
   "id": "aee349c7",
   "metadata": {},
   "outputs": [],
   "source": [
    "# Data Processing\n",
    "\n",
    "numerical_pipeline = Pipeline(\n",
    "    steps=[\n",
    "        ('imputer', SimpleImputer(strategy='median')),\n",
    "        ('scaler', StandardScaler())\n",
    "    ]\n",
    ")\n",
    "\n",
    "categorical_pipeline = Pipeline(\n",
    "    steps=[\n",
    "        ('imputer', SimpleImputer(strategy='most_frequent')),\n",
    "        ('onehotencoder', OneHotEncoder(handle_unknown='ignore'))\n",
    "    ]\n",
    ")\n",
    "\n",
    "preprocessor = ColumnTransformer(\n",
    "    transformers=[\n",
    "        ('numerical', numerical_pipeline, numerical_columns),\n",
    "        ('categorical', categorical_pipeline, categorical_columns)\n",
    "    ]\n",
    ")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 13,
   "id": "cd3d44c6",
   "metadata": {},
   "outputs": [],
   "source": [
    "# create machine Learning models\n",
    "\n",
    "models = {\n",
    "    \"Linear Regression\": LinearRegression(),\n",
    "\n",
    "    \"Decision Tree\": DecisionTreeRegressor(\n",
    "        random_state=42\n",
    "    ),\n",
    "\n",
    "    \"Random Forest\": RandomForestRegressor(\n",
    "        random_state=42\n",
    "    ),\n",
    "\n",
    "    \"Gradient Boosting\": GradientBoostingRegressor(\n",
    "        random_state=42\n",
    "    ),\n",
    "\n",
    "    \"AdaBoost\": AdaBoostRegressor(\n",
    "        random_state=42\n",
    "    )\n",
    "}"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 14,
   "id": "81fa1761",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "Linear Regression\n",
      "MAE: 4.214763142474849\n",
      "MSE: 29.095169866715473\n",
      "RMSE: 5.393993869732841\n",
      "R2 Score: 0.8804332983749565\n",
      "\n",
      "Decision Tree\n",
      "MAE: 6.24\n",
      "MSE: 61.48\n",
      "RMSE: 7.840918313565063\n",
      "R2 Score: 0.7473477264582984\n",
      "\n",
      "Random Forest\n",
      "MAE: 4.701466666666667\n",
      "MSE: 36.405085090844665\n",
      "RMSE: 6.033662659682315\n",
      "R2 Score: 0.8503931763714865\n",
      "\n",
      "Gradient Boosting\n",
      "MAE: 4.303784093112586\n",
      "MSE: 31.09705793338526\n",
      "RMSE: 5.576473610928797\n",
      "R2 Score: 0.8722065324117145\n",
      "\n",
      "AdaBoost\n",
      "MAE: 4.681342592935341\n",
      "MSE: 36.099406600644336\n",
      "RMSE: 6.008278172708412\n",
      "R2 Score: 0.8516493631886939\n"
     ]
    }
   ],
   "source": [
    "# train and evalute models\n",
    "\n",
    "model_results = []\n",
    "\n",
    "trained_models = {}\n",
    "\n",
    "for name, algorithm in models.items():\n",
    "\n",
    "    model = Pipeline(\n",
    "        steps=[\n",
    "            ('preprocessor', preprocessor),\n",
    "            ('regressor', algorithm)\n",
    "        ]\n",
    "    )\n",
    "\n",
    "    # Train model\n",
    "    model.fit(X_train, y_train)\n",
    "\n",
    "    # Make predictions\n",
    "    y_pred = model.predict(X_test)\n",
    "\n",
    "    # Evaluate model\n",
    "    mae = mean_absolute_error(y_test, y_pred)\n",
    "\n",
    "    mse = mean_squared_error(y_test, y_pred)\n",
    "\n",
    "    rmse = np.sqrt(mse)\n",
    "\n",
    "    r2 = r2_score(y_test, y_pred)\n",
    "\n",
    "    model_results.append({\n",
    "        'Model': name,\n",
    "        'MAE': mae,\n",
    "        'MSE': mse,\n",
    "        'RMSE': rmse,\n",
    "        'R2 Score': r2\n",
    "    })\n",
    "\n",
    "    trained_models[name] = model\n",
    "\n",
    "    print(f\"\\n{name}\")\n",
    "    print(\"MAE:\", mae)\n",
    "    print(\"MSE:\", mse)\n",
    "    print(\"RMSE:\", rmse)\n",
    "    print(\"R2 Score:\", r2)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 15,
   "id": "7238ec3d",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>Model</th>\n",
       "      <th>MAE</th>\n",
       "      <th>MSE</th>\n",
       "      <th>RMSE</th>\n",
       "      <th>R2 Score</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>Linear Regression</td>\n",
       "      <td>4.214763</td>\n",
       "      <td>29.095170</td>\n",
       "      <td>5.393994</td>\n",
       "      <td>0.880433</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>Gradient Boosting</td>\n",
       "      <td>4.303784</td>\n",
       "      <td>31.097058</td>\n",
       "      <td>5.576474</td>\n",
       "      <td>0.872207</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4</th>\n",
       "      <td>AdaBoost</td>\n",
       "      <td>4.681343</td>\n",
       "      <td>36.099407</td>\n",
       "      <td>6.008278</td>\n",
       "      <td>0.851649</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>Random Forest</td>\n",
       "      <td>4.701467</td>\n",
       "      <td>36.405085</td>\n",
       "      <td>6.033663</td>\n",
       "      <td>0.850393</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>Decision Tree</td>\n",
       "      <td>6.240000</td>\n",
       "      <td>61.480000</td>\n",
       "      <td>7.840918</td>\n",
       "      <td>0.747348</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "               Model       MAE        MSE      RMSE  R2 Score\n",
       "0  Linear Regression  4.214763  29.095170  5.393994  0.880433\n",
       "3  Gradient Boosting  4.303784  31.097058  5.576474  0.872207\n",
       "4           AdaBoost  4.681343  36.099407  6.008278  0.851649\n",
       "2      Random Forest  4.701467  36.405085  6.033663  0.850393\n",
       "1      Decision Tree  6.240000  61.480000  7.840918  0.747348"
      ]
     },
     "execution_count": 15,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "# Compare model performance \n",
    "\n",
    "results_df = pd.DataFrame(model_results)\n",
    "\n",
    "results_df = results_df.sort_values(\n",
    "    by='R2 Score',\n",
    "    ascending=False\n",
    ")\n",
    "\n",
    "results_df"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 16,
   "id": "e1b74f1a",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "image/png": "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bRTpRbz2T6RIkULNmjWzvW8HDRqkr7/+Wp999pmKFStmyWsCIOnhGicASdZ3332nCRMm6JNPPvnHfu+8846uXbumsWPH2tru3r2rYcOGKVu2bLbVuHr37q3z589r4sSJtn7Xrl3T/PnzYxxz8ODBunbtmj755JMY33Lv3Lkz1utM/q3GjRurVKlS+uijj3TlyhW7bbdv37ZbITCumjRpohw5cmjkyJEKCgqytX/33Xe6ePGi+vXr99zHjosiRYro5MmTunz5sq1t2rRpunTp0nMf8/3335eLi4veffddu1GN27dv25Z5HzBggJycnPTOO+/EWDb8yJEjthsrx8bHx0dfffWV5s6dq2HDhsUY3dmzZ4+qVatmC0+9e/dWeHi4hgwZYptq+ejRIw0ePFipUqVSly5dnvtcn2bNmjU6deqU7fGyZcu0detW9enTx9b2Il576fHU0r+v3if93/VQT0KqFa8JgKSHEScASVaZMmVUpkwZh/1atWqlL774QsOGDdOyZcuUO3dubdmyRe7u7vLz87N9eHv99df10UcfqV+/fpo3b54yZcqkU6dO6bPPPovxrXv16tU1b9489enTRwsXLlS5cuUUFRWlY8eOKU2aNJoyZUq8n6+Li4tWrlyprl27qkCBAqpevboyZsyoc+fO6eLFixo8ePBzHztZsmTy8/NTq1atVLRoUVWvXl2XLl3Snj17NGLECLVt2zYez+TpPvnkE61evVplypRRvXr1dOnSJaVOnVrvvvuuBg0a9FzHLFKkiJYsWaLu3burQIECeu2113T//n2dOnXKtnR8oUKFtHLlSnXv3l358uVTpUqV5ObmphMnTkh6vMDEP/nwww+VJUsWDR48WJMmTVK1atXk6emp48ePKzAwUE2aNLFN96tUqZJ++eUXvf/++9q6dauKFi2qnTt36sGDB1q0aNE/Tgt8Xh9++KG6deumzJkzKzQ0VOvXr1eXLl30/vvv2/q8iNdeehw8Bw4cqAIFCihHjhy6ePGidu3apTFjxtiu37PiNQGQ9DiZJ1/NAMAr7ObNm1q0aJGqV69uW9QhNnv27NG+ffv0xhtvyNPT027b9evXtXXrVtsNcKtVq2Z3A9AnTp06pR07dihVqlSqV6+ewsPDNXfuXNWuXTvGRelhYWHavn27zp8/L29vbxUpUsTuQvxLly5pxYoVatGihTJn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8iJqAQAAAICXUpyvcQIAAACApOa57uMkSWvXrtXy5ct1+fJlZcmSRXXq1FHLli3jszYAAAAAeCk814hTz5491bBhQx06dEienp46deqU2rVrp2bNmik6Ojq+awQAAAAAS8V5xGnnzp1auHCh9u3bp1KlStna//zzT1WvXl3Lli1TixYt4rFEAAAAALBWnEec9u7dqxYtWtiFJknKly+funTpor1798ZXbQAAAADwUohzcEqZMqWuXLkS67bLly/Ly8vrXxcFAAAAAC+TOAenhg0baseOHerfv79OnTqlBw8e6OzZs/rss880d+5cpukBAAAAeOXE+RqnTJkyyc/PT7169dIPP/xga8+RI4fmz5+vggULxmuBAAAAAGC151qO3NfXV8eOHdPJkydty5EXKlRI7u7u8V0fAAAAAFjuue/j5OrqqqJFi6po0aLxWQ8AAAAAvHSe6z5OgwYN0u7du+3aTp8+rd69e8dLUQAAAADwMolzcNq1a5c2b96sChUq2LXnz59f169f1/Lly+OtOAAAAAB4GTzXfZxKliwZ67aSJUtqz549/7ooAAAAAHiZxDk4Zc6cWXv27JExJsa2nTt3Kn369PFSGAAAAAC8LOIcnBo0aKArV66oa9euOnr0qO7fv69Tp07p3Xff1fbt29WmTZsXUScAAAAAWCbOq+p5enpqxYoVat++vYoVK2Zrz5Ytm5YuXaosWbLEa4EAAAAAYLXnWo68bNmyOnnypPbv36/r168rffr0KlOmjNzc3OK7PgAAAACw3HPfx8nZ2Vlly5aVJBlj5OTkFG9FAQAAAMDLJE7XOG3dulUHDx60PQ4JCVGbNm2UIkUK5c6dW4sWLYr3AgEAAADAas8cnCIiItSjRw+lS5fO1jZs2DCtW7dOH3/8serUqaOOHTvqxo0bL6RQAAAAALDKM0/VCwgIUL58+ZQ9e3Zb25w5czRy5Ei99957kqTr16/Lz89PPXv2jP9KAQAAAMAizzzidPr0aeXLl8/2+Ny5c7p69aoaNWpka6tQoYIuXboUvxUCAAAAgMWeOTilS5dOZ86csT3etGmTMmTIYBem7t69K29v73gtEAAAAACs9szBydfXV1u2bNHo0aO1fPlyffnll2rWrJndanqBgYEqX778CykUAAAAAKzyzNc4ZcqUSRMnTlTv3r0VGhqqIkWKaMSIEbbthw8f1t27d1W1atUXUigAAAAAWCVOy5G/8cYbunfvni5fvqwjR44oa9astm158uTRpk2b4r1AAAAAALBanG+A6+rqqmzZssVoT5kyZbwUBAAAAAAvmziNOAEAAABAUkRwAgAAAAAHCE4AAAAA4ADBCQAAAAAciHNwOnz4sBYtWqQLFy7E2HbgwAFt27YtXgoDAAAAgJdFnILTkCFDVKJECbVu3Vp58+bVoEGDFB0dbdu+fv16LV68ON6LBAAAAAArPXNwOnHihL7//nv5+fnp3r17+u233zRx4kR17dpVUVFRL7JGAAAAALDUMwennTt3qmXLlmrSpIlSpUqlbt26aceOHfL391eXLl0ITwAAAABeWXGaqufu7m73uEiRIgoICNCmTZsITwAAAABeWc8cnCpXrqydO3fKGGPXnj9/fm3atEmbN2/W2LFj471AAAAAALDaMwenAgUKqHDhwlqxYkWMbfny5dOmTZvk6ekZr8UBAAAAwMvANS6dFy1a9NRtefPm1ZkzZ2KMSDni7++vDRs2KFmyZGrVqpWKFi36zPt+9dVXunbtmoYPH67UqVPH6XkBAAAA4FnF6w1w3dzc9OjRo2fuP3ToULVs2VJhYWE6f/68SpcurSVLljzTvhMnTtS3336rH374QSEhIc9ZMQAAAAA4FqcRp39y8uRJffzxx8qXL98zXet05swZjR49WgsXLlSLFi0kSWnSpFHfvn3VtGlTubi4PHXfI0eOaNSoURo7dqy6desWT2cAAAAAALGL04jToUOH1KxZMxUsWFD16tXT3r17FRYWpv79+6tYsWK6dOmS2rZt+0zH8vPzk5eXl5o0aWJr69Kli65evardu3c/db+HDx+qffv2GjdunLJlyxaX8gEAAADguTxzcAoJCVHt2rV18eJF+fr66t69e2rUqJHatWunhQsXasaMGdq9e7fKly//TMc7deqUcuXKJVfX/xv0ypcvnyTp9OnTT93vvffeU4UKFdSmTZtnep6wsDAFBwfb/QAAAABAXDzzVL3169cre/bs2rdvn5ydH+etunXr6sCBAzp48KDSpk0bpycODQ2Vl5eXXZunp6dcXFwUGhoa6z7z5s3Txo0bdeDAgWd+ntGjR2v48OFxqg0AAAAA/u6Zg9OlS5dUrVo1W2iSpJo1a6pAgQJxDk2S5OXlpbt379q1BQcHKyoqKkagemLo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ZInGjx+vbt268Q0/Etz06dNVv359Zc6cWXnz5pX0eNrek/BUrVo1bd68WQMHDtTQoUN17949iytGYnP16lVlzZpV+/fvV6NGjTRp0iQ1a9ZMkjRx4kT5+flZXOELYIBEbNKkScbJycmMHTs2xrYjR46YUqVKmQsXLlhQGV41e/fuNZLMmjVrYmzz9vY2hQsXNrVq1TLR0dEWVIeE9PDhQ5MpUyazbt06u/Z79+4ZY4yJiooy//nPf4yrq6spUaKEOXHihBVlIgk7c+aMSZs2rTl9+rRd+5P36P37983rr79uJJl69eqZv/76y4oykch98MEHpnTp0iZz5sxm6dKltvaoqChToUIFs3//fuuKe0EYcUKi1qtXL02cOFGDBg3S+PHj7bYVLVpUgYGBypkzp0XVIbF7+PCh7f/Lli2rLl26qEOHDtq2bZutfd++fUqVKpVWrlyprVu3at26dVaUigS0d+9eRUVFqXbt2pKkXbt2qWrVqkqdOrXKlCmjkJAQjR07VsHBwTp48KAKFixoccVIatatW6dixYrJx8dHkrR06VIVKlRIqVOnVsuWLZU8eXLNmzdPoaGhWrNmjdKlS2dxxUiMPvzwQ124cEG5cuWyrWgcHR2tjz76SOnTp38lVxglOCHROHTokDp16qQaNWroP//5j+0+FL169dKECRP03nvvxQhPf59WBTyrW7duqUGDBvL09JSPj48CAgIkSb/88ot8fX1Vs2ZNtWvXTv369VPdunU1btw45c6dW8WLF9fRo0etLR4vXKFChRQVFaWOHTuqTZs2atKkidq3b6/9+/crKChIU6dOlSQlT57c4kqRVFWsWFE7duzQu+++K19fXw0YMEDDhw/Xpk2btGbNGvn7+0viPYpnt3LlSpUuXVre3t5q3LixTp06pWzZsmnFihU6e/as8ubNqwYNGqhQoULavHmzfv/9d6tLfiEITkgUAgICVKtWLWXLlk3VqlXT/PnzVbx4cR04cECSfXj67bffrC0WiV7r1q1VuHBh7d27Vw0aNFDdunW1cOFCeXh4aOHChZozZ47c3Nx0584dLV68WC1bttTNmzd16tQp7iOWBKRPn17r1q2Tq6urihcvrlOnTundd99VqVKllCtXLqVOndrqEpHElS5dWosWLdKdO3fUunVrHTt2TO3atVOVKlXk5eXFexRxsnTpUr311lsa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5OzsrPz58xOa8NyMMbb309/NmzdPnTt3lqenp6TH1wS8/vrr2rRpE6EJQKLwZOSpQ4cOypEjh9XlAHhFEJws9M0338jX11fBwcG2ttu3b2vq1Km6evWqXd/ChQvHCE/A87p+/boWLlyo0NBQDRkyxG5bnjx5NGPGDJ08eVJbtmzRF198ob59+6pcuXIWVQsAcZciRQpNmDBBGTJksLoUAK8IgpOF2rdvr3v37mnnzp16MmOye/fu+vXXX3XgwAF99dVXdv2fhKerV6/q+vXrVpSMV8Rnn32mTp06xXpH85EjRypz5swqVKiQGjdurB9++EEVK1a0oEoAAICXB9c4WSwiIkL+/v764osvtHz5cqVKlUqSNGXKFL311lv67rvv9P7771tcJRK70NBQXb9+XXnz5rU9btKkibZt26adO3eqdOnSdv2NMbpw4YIyZ86sZMmSWVEyAADAS4URJ4u5ubmpaNGiunr1qurVq2ebttejRw9NnjxZAwYM0A8//GBxlUisjDEaO3as8uTJo5EjRyoqKkrS/83/r1Klipo1a6Y///zTbj8nJyflzp2b0AQAAPD/MeL0krh8+bJ8fX2VPn16rV27NsbI08SJE/XWW29ZXCUSk/DwcLVp00b37t3T7NmzlTVr1hh9now8nT59WgEBAcqXL58FlQIAALz8GHF6SWTPnl0BAQH666+/Yow8zZgxQzVr1rS4QiQ27733niTJ39/fLjRFRkZqypQpMsbYRp7y588vX1/fGCNPAAAAeIzglED279+vjh07Kiws7Kl9nhaeOnbsKB8fn4QqFa+AkydPavr06frtt9/k4uJia4+MjFSHDh305ptv6t1337ULTwULFtSuXbssrBoAAODlRXBKIA8ePJCfn59atGjxzOGpe/fuCVghXiWrV69W6dKl7ZbhjY6OVocOHRQeHq4pU6Zo4sSJduFp3bp16tixo4VVAwAAvLxcrS4gqahatapWrlypRo0aqUWLFlqyZIk8PDxi7ZstWzYFBAT8Y8AC/kloaKhu3Lhh1+bs7KymTZuqffv2cnd3l7Ozs7p166YPPvhAPj4+cnJysqhaAACAlx8jTgmoWrVqWrlypbZu3frUkaepU6eqW7duyp49Oxfq47lVrFhRf/75p/z8/Ozau3TpInd3d9vj1157jWmgAAAAz4BV9SywZcsWNWrUSFWrVrUbeZo6daqGDRumDRs28GEW/4oxRlWrVtXJkye1adMmFS1a1G77yZMnVb16da1YsULlypWzqEoAAIDEgxEnC8Q28kRoQnxycnLS3Llz5enpqapVq2rq1KkKDw9XVFSU5s+fL19fX3333XeEJgAAgGfEiJOFnow85cuXT0FBQYQmxLtr166pV69eWr58udzc3OTs7KxcuXJpwoQJqlWrltXlAQAAJBoEJ4tt2bJFvXr1kp+fH6EJL8z58+d14sQJZcyYUaVLl2YhCAAAgDgiOL0EoqKi7O61AwAAAODlQnACAAAAAAdYHAIAAAAAHCA4AQAAAIADBCcAAAAAcIDgBAAAAAAOEJwAAAAAwAGCEwAAAAA4QHACAAAAAAcITgAA/M3x48e1fv36OO1z+PBh+fv7v6CKAAAvA4ITACBROHnypObMmaNt27bF2Hbr1i3NmTNHy5Yt+9fPs3TpUg0dOjRO+8ydO1cjRoz4188NAHh5EZwAAImCn5+fOnTooFatWikiIsJu23//+1916NBB77zzjkXVAQBedQQnAECikTVrVnl5eWn58uW2tujoaP3++++qUaNGjP7GGO3evVuLFi3S/v37Yz1mRESE/P39tX79ev31119Pfe7jx49ryZIl2r17d4zgBgB49blaXQAAAM/KyclJPXr00G+//aaWLVtKktauXavo6GjVq1dPZ86csfW9e/euGjVqpPPnz6tUqVLavXu3KlSooMWLF8vDw0OSdPv2bdWqVUt37txRsWLFdPjwYeXLl8/uOR89eqTOnTtr27ZtKleunM6dOycnJyf5+fkpd+7cCXbuAABrMeIEAEhUunXrpvXr1+vq1auSpF9//VXdu3eXs7P9P2nDhw9XUFCQjh07ppUrV+rQoUMKDAzUDz/8YNfHyclJx48f16pVq7Rp0ybt27fP7jiff/65bty4obNnz8rPz0+HDx9W+fLl9e677774kwUAvDQITgCARCVr1qyqU6eOpk2bplu3bmn58uXq3r17jH5z5szRO++8I29vb9t+3bt315w5c2x95s2bpz59+ihlypSSpHz58ql169Z2x5k6daqKFy+uFStWaP78+Zo/f74yZ86sgIAAGWNe3IkCAF4qTNUDACQ6b775pgYNGiQ3NzdVrVpVefLksdseFham69evK2/evHbt+fLl04ULF2x9bty4EWO6XZ48eXTy5ElJUmhoqG7duqVjx47pzp07dv2aNGmi8PBw27Q/AMCrjeAEAEh0mjRpot69e2vUqFGaMGFCjO0eHh5KlSpVjLBz584dpU+f3tbHy8tLQUFBdn3+/jhZsmRyd3dXx44d1atXrxdwJgCAxIKpegCARMfNzU0jR45U48aNbYtE/K8qVapo0aJFtsfGGC1cuFBVq1a167NkyRLb44iICPn5+dkeOzs7q27dupo8ebKioqLsjn/lypV4OhsAQGLAiBMAIFHq1avXP44CjRkzRpUrV1anTp3k6+urZcuW6ezZs1qwYIGtz8iRI1W1alV1795dr732mubMmaOQkBBlzJjR1mfcuHGqUaOGqlatqo4dOyo6OlqbNm1SypQpNX369Bd6jgCAlwcjTgCARKFQoUJq3rz5U7cXKVLEbnuJEiV04MAB5cyZU1u2bFGZMmV04MAB5ciRw9anXLly2rlzpzw9PXXw4EG99dZb+vXXX1W3bl1bHx8fHx05ckRt27ZVYGCgzp8/r27dutmFphIlSqhWrVrxfMYAgJeJk2FJIAAAAAD4R4w4AQAAAIADBCcAAAAAcIDgBAAAAAAOEJwAAAAAwAGCEwAAAAA4QHACAAAAAAcITgAAAADgAMEJAAAAABwgOAEAAACAAwQnAAAAAHCA4AQAAAAADhCcAAAAAMCB/wdCruLfhAvAWAAAAABJRU5ErkJggg==",
      "text/plain": [
       "<Figure size 1000x500 with 1 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "# visualix model comparison\n",
    "\n",
    "plt.figure(figsize=(10, 5))\n",
    "\n",
    "sns.barplot(\n",
    "    data=results_df,\n",
    "    x='Model',\n",
    "    y='R2 Score'\n",
    ")\n",
    "\n",
    "plt.title('Model Performance Comparison')\n",
    "plt.xticks(rotation=45)\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 17,
   "id": "bee1ff76",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Best Model: Linear Regression\n",
      "Best R2 Score: 0.8804332983749565\n"
     ]
    }
   ],
   "source": [
    "# select base model\n",
    "\n",
    "best_model_name = results_df.iloc[0]['Model']\n",
    "\n",
    "best_model = trained_models[best_model_name]\n",
    "\n",
    "print(\"Best Model:\", best_model_name)\n",
    "print(\"Best R2 Score:\", results_df.iloc[0]['R2 Score'])"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 18,
   "id": "b7003295",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Best model saved successfully!\n"
     ]
    }
   ],
   "source": [
    "# save the best model \n",
    "\n",
    "os.makedirs('artifacts', exist_ok=True)\n",
    "\n",
    "joblib.dump(\n",
    "    best_model,\n",
    "    'artifacts/best_model.joblib'\n",
    ")\n",
    "\n",
    "print(\"Best model saved successfully!\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 19,
   "id": "d5d08c2b",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Model loaded successfully!\n"
     ]
    }
   ],
   "source": [
    "# load the saved model \n",
    "\n",
    "loaded_model = joblib.load(\n",
    "    'artifacts/best_model.joblib'\n",
    ")\n",
    "\n",
    "print(\"Model loaded successfully!\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 20,
   "id": "e5176a66",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Student Information:\n",
      "     gender race/ethnicity parental level of education     lunch  \\\n",
      "521  female        group C          associate's degree  standard   \n",
      "\n",
      "    test preparation course  reading score  writing score  \n",
      "521                    none             86             84  \n",
      "\n",
      "Predicted Math Score: 76.38796970470757\n",
      "Actual Math Score: 91\n"
     ]
    }
   ],
   "source": [
    "# make a sample prediction \n",
    "\n",
    "sample_data = X_test.iloc[[0]]\n",
    "\n",
    "prediction = loaded_model.predict(sample_data)\n",
    "\n",
    "print(\"Student Information:\")\n",
    "print(sample_data)\n",
    "\n",
    "print(\"\\nPredicted Math Score:\", prediction[0])\n",
    "\n",
    "print(\"Actual Math Score:\", y_test.iloc[0])"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "4e64908c",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": ".venv (3.14.10)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.14.10"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
