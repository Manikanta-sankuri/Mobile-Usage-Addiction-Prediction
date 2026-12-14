# 📱 Mobile Usage Addiction Prediction

## 📌 Project Overview

Mobile Usage Addiction Prediction is an end-to-end Machine Learning project designed to predict mobile phone addiction scores based on smartphone usage, lifestyle habits and behavioural patterns.

The project covers data cleaning, exploratory data analysis, feature engineering, data preprocessing, model training, evaluation, hyperparameter tuning and the development of an interactive Streamlit application.

## 🎯 Project Objectives

- Understand the factors associated with mobile phone addiction.
- Analyse smartphone usage and behavioural patterns.
- Identify relationships between different features and addiction levels.
- Build and compare multiple Machine Learning regression models.
- Select and optimise the best-performing model.
- Develop an interactive application for addiction score prediction.

## 📊 Dataset Information

| Attribute | Details |
|---|---|
| Total Records | 6,000 |
| Total Columns | 22 |
| Records After Cleaning | 5,968 |
| Input Features | 19 |
| Numerical Features | 17 |
| Categorical Features | 2 |
| Target Variable | Addiction_Level |
| Problem Type | Regression |
| Train-Test Split | 80:20 |

The dataset includes smartphone usage habits, sleep hours, exercise, social interactions, behavioural ratings and other lifestyle-related features.

The dataset is not included in this repository pending verification of redistribution permissions.

## 🛠️ Technologies and Libraries Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit
- Jupyter Notebook
- Visual Studio Code
- Git & GitHub

## 🔄 Project Workflow

### Step 1: Problem Statement and Objective

Defined the business problem, project objectives, target variable and Machine Learning approach.

### Step 2: Data Collection and Understanding

Loaded the dataset and analysed its structure, data types and statistical properties.

### Step 3: Exploratory Data Analysis (EDA)

- Missing value analysis
- Duplicate value analysis
- Univariate analysis
- Bivariate analysis
- Multivariate analysis
- Correlation analysis
- Outlier detection

### Step 4: Data Cleaning and Feature Engineering

- Removed duplicate records.
- Dropped unnecessary columns.
- Retained relevant features for model development.

### Step 5: Feature and Target Selection

Separated independent variables and the target variable.

### Step 6: Train-Test Split

Split the dataset into 80% training data and 20% testing data.

### Step 7: Data Preprocessing

- StandardScaler
- OneHotEncoder
- ColumnTransformer
- Machine Learning Pipeline

### Step 8: Model Building and Training

Trained multiple regression models to compare their predictive performance.

### Step 9: Model Evaluation

Evaluated model performance using regression metrics and 5-fold cross-validation.

### Step 10: Hyperparameter Tuning

Used GridSearchCV to optimise the selected model's hyperparameters.

### Step 11: Final Model Selection

Selected and evaluated the final model based on its predictive performance.

### Step 12: Model Saving

Saved the complete trained Machine Learning pipeline using Joblib and verified its prediction consistency.

### Step 13: Streamlit Application

Developed an interactive web application that accepts user inputs and predicts mobile usage addiction scores.

## 🤖 Machine Learning Models Used

- Dummy Regressor (Baseline Model)
- Linear Regression
- K-Nearest Neighbors Regressor
- Decision Tree Regressor
- Random Forest Regressor
- Gradient Boosting Regressor

## 📈 Evaluation Metrics

The models were evaluated using the following regression metrics:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

Cross-validation and residual analysis were also performed to assess model performance.

## 💡 Key Insights

- Daily mobile usage hours showed the strongest positive correlation with addiction levels among the numerical features.
- Social media usage and gaming hours were positively associated with addiction scores.
- Higher phone-checking frequency was associated with higher addiction scores.
- Sleep hours showed a negative correlation with addiction levels.

These findings represent associations within the dataset and do not establish causation.

## 🖥️ Streamlit Application Features

- Interactive and user-friendly interface.
- Personal information inputs.
- Mobile usage habit inputs.
- Lifestyle and behavioural inputs.
- Input validation and error handling.
- Addiction score prediction using the saved model.
- Visual representation of the predicted score.

## 📁 Project Structure

```
Mobile-Usage-Addiction-Prediction/
│
├── models/
│   ├── best_model.pkl
│   └── input_schema.json
│
├── Mobile Usage Addiction project.ipynb
├── app.py
├── requirements.txt
└── README.md
```

## 🚀 How to Run the Application

### 1. Clone the Repository

```bash
git clone https://github.com/Manikanta8330/Mobile-Usage-Addiction-Prediction.git
```

### 2. Navigate to the Project Directory

```bash
cd Mobile-Usage-Addiction-Prediction
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
python -m streamlit run app.py
```

The application can be accessed locally at:

http://localhost:8501

## 📝 Conclusion

This project demonstrates the complete Machine Learning lifecycle, from data understanding and exploratory data analysis to model development, evaluation, optimisation and application development.

The developed application provides an interactive way to estimate mobile usage addiction scores based on smartphone usage, lifestyle and behavioural patterns.

---

⭐ If you find this project useful, consider giving the repository a star!
