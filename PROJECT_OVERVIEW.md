# Medical Insurance Cost Prediction

## 1. Problem Statement

Medical insurance charges vary from person to person depending on several factors, such as age, BMI (Body Mass Index), smoking habits, gender, number of children, and residential region.

The objective of this project is to develop a Machine Learning regression model that predicts an individual's medical insurance charges based on these personal attributes.

The project involves performing Exploratory Data Analysis (EDA), cleaning and preprocessing the dataset, handling categorical variables, transforming the target variable, and training multiple regression algorithms.

Different models are evaluated using R² Score, Mean Absolute Error (MAE), and Root Mean Squared Error (RMSE) to identify a suitable prediction model.

The final model is integrated into a Streamlit application, allowing users to enter their personal information and receive an estimated medical insurance cost.

## 2. Key Insights from EDA

### Dataset Overview
- Original dataset contains 2,772 rows and 7 columns.
- No missing values were found.
- 1,435 duplicate records were identified.
- After removing duplicates, 1,337 unique records remained.

### Age and Insurance Charges
- Individuals are aged between 18 and 64.
- Average age is approximately 39 years.
- Age is an important feature to investigate when understanding insurance charges.

### BMI and Insurance Charges
- BMI ranges from 15.96 to 53.13.
- Average BMI is approximately 30.70.
- BMI can help explain differences in insurance costs.

### Smoking Habits
- Smoking status is an important predictive feature.
- Smoking status is represented as a binary feature in the model.

### Number of Children
- Most individuals have between 0 and 2 children.
- Only a small proportion have 4 or 5 children.

### Regional Distribution
- The dataset contains four regions: Southeast, Southwest, Northwest, and Northeast.
- Regional observations are relatively balanced after duplicate removal.

## 3. Model Performance Comparison

| Model | Test R² | MAE | RMSE |
|---|---:|---:|---:|
| Decision Tree | **90.26%** | 2040.49 | 4230.72 |
| XGBoost | 89.81% | **2021.93** | 4327.36 |
| Random Forest | 89.63% | 2075.29 | 4393.71 |
| Gradient Boosting | 89.46% | 2134.87 | 4401.48 |
| Linear Regression | 71.81% | 3755.92 | 7197.03 |

### Model Evaluation Insights
- Decision Tree achieved the highest test R² score of approximately 90.26%.
- XGBoost achieved the lowest MAE of approximately 2,021.93.
- Linear Regression performed considerably worse than the tree-based models.
- Random Forest showed a larger training-test performance gap, suggesting possible overfitting.
- Decision Tree provided the best test R² and RMSE among the evaluated models.

## 4. Conclusion

The Medical Insurance Cost Prediction project demonstrates the application of Machine Learning regression algorithms to estimate medical insurance charges based on individual characteristics.

During the project, Exploratory Data Analysis helped identify the structure of the dataset, understand feature distributions, and detect duplicate records. Data preprocessing involved removing duplicates, encoding categorical variables, and applying a logarithmic transformation to the target variable to improve model learning.

Five regression algorithms were implemented and evaluated: Linear Regression, Decision Tree, Random Forest, Gradient Boosting, and XGBoost.

Among these models, the Decision Tree Regressor achieved the highest test R² score of approximately 90.26%, while XGBoost achieved the lowest MAE of approximately 2,021.93.

Based on the test R² and RMSE results, the Decision Tree Regressor was selected as the final model and saved for deployment.

Finally, a Streamlit application was developed to provide an interactive interface where users can enter their details and obtain estimated medical insurance charges.

This project provided practical experience in data preprocessing, exploratory analysis, feature engineering, regression modelling, model evaluation, and application deployment.

## 5. Future Improvements

- Investigate the high number of duplicate records.
- Perform cross-validation for more reliable model evaluation.
- Improve feature engineering and selection.
- Compare additional regression algorithms.
- Add prediction explanations and feature importance visualizations.
- Deploy the Streamlit application to a cloud platform.

---

**Note:** Predictions are estimates for educational purposes and should not be treated as actual insurance quotations.