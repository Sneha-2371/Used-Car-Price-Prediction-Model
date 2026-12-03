# 🚗 Used Car Price Prediction Model

## Overview

A Machine Learning-based web application that estimates the selling price of used cars based on vehicle information. The project uses regression algorithms and integrates a trained Random Forest model with an interactive Streamlit interface.

## Features

- Used car selling price prediction
- Interactive and user-friendly interface
- Data preprocessing and model training
- Comparison of multiple regression algorithms
- Instant price estimation in INR

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Jupyter Notebook

## Machine Learning Algorithms

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

The web application uses a trained Random Forest Regression model for price estimation.

## Project Structure

```text
Used-Car-Price-Prediction-Model/
├── car_prediction/
│   ├── data/
│   │   └── car prediction.csv
│   └── notebook/
│       ├── car_prediction.ipynb
│       ├── car_price_model.pkl
│       └── training_columns.pkl
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/Sneha-2371/Used-Car-Price-Prediction-Model.git
cd Used-Car-Price-Prediction-Model
```

### 2. Create and activate virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Future Improvements

- Improve model prediction performance
- Advanced feature engineering
- Hyperparameter tuning
- Cloud deployment

## Note

This project is developed for educational and experimental purposes. Predicted prices are estimates.

## Author

**Sneha Rathore**

[GitHub Profile](https://github.com/Sneha-2371)

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.