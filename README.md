# Medical Insurance Cost Prediction

A machine learning project that estimates an individual's medical insurance charges using personal and insurance-related features. The project includes data exploration, data cleaning and transformation, model training, and a Streamlit web application for making predictions.

## Features

- Explore and visualize the medical insurance dataset.
- Clean and transform the raw data.
- Train and compare regression models.
- Predict estimated insurance charges through a Streamlit interface.
- Display the predicted charge in Indian currency formatting.

## Project Structure

```text
Insaurence/
├── app/
│   └── app.py
├── data/
│   ├── raw/
│   │   └── medical_insurance.csv
│   └── processed/
│       └── clean_insurance_data.csv
├── models/
│   └── insurance_model.pkl
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_data_transformation.ipynb
│   └── 03_model_building.ipynb
├── .gitignore
├── README.md
└── requirements.txt
```

## Dataset

The project uses a medical insurance dataset containing these fields:

- `age`: Age of the individual
- `sex`: Gender
- `bmi`: Body Mass Index
- `children`: Number of dependent children
- `smoker`: Smoking status
- `region`: Residential region
- `charges`: Medical insurance charges (prediction target)

The repository contains both raw and processed CSV files.

## Machine Learning Workflow

1. **Data exploration:** inspect the dataset and explore feature distributions and relationships.
2. **Data transformation:** clean the data, encode categorical variables, and prepare the features for modelling.
3. **Model building:** train and compare regression algorithms, including Linear Regression, Decision Tree, Random Forest, Gradient Boosting, and XGBoost.
4. **Model saving:** save the selected trained model as `models/insurance_model.pkl`.
5. **Prediction:** load the saved model in the Streamlit application and estimate insurance charges from user inputs.

The current application expects the saved model to expose `feature_names_in_` and to predict the log-transformed target. It converts the prediction back to the original charge scale using `expm1`.

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd Insaurence
```

### 2. Create and activate a virtual environment (recommended)

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

** macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the Streamlit App

Run this command from the project root directory (the directory containing the `app`, `models`, and `data` folders):

```bash
streamlit run app/app.py
```

Streamlit will display a local URL in the terminal. Open that URL in your browser to use the prediction app.

## Run the Notebooks

Start Jupyter from the project root:

```bash
jupyter notebook
```

Open the notebooks in numerical order, beginning with `01_data_exploration.ipynb`.

## Important Notes

- Keep the `models/insurance_model.pkl` file in the `models` directory. The app loads it using the relative path `models/insurance_model.pkl`.
- Run the Streamlit command from the project root so that the model path resolves correctly.
- The app calculates BMI from the entered height and weight.
- This project is for educational and demonstration purposes. Predictions are estimates and should not be treated as actual insurance quotations or medical/financial advice.

## Future Improvements

- Add input validation and clearer handling for missing selections.
- Compare models using consistent evaluation metrics on the original charge scale.
- Improve the user interface and add visual explanations of predictions.
- Deploy the Streamlit application.

## Author

**Your Name**
