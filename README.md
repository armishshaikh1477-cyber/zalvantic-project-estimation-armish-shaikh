# Zalvantic Project Estimation Engine

**Programme:** Zalvantic Internship Programme  
**Domain:** Data Science  
**Project:** Software Effort Estimation Engine  
**Duration:** 6 Weeks  
**Language:** Python

## Project Overview

The Zalvantic Project Estimation Engine is a software effort estimation project developed during a six-week internship.

The goal is to estimate the effort required to develop a software project using historical project data, data analysis, machine learning models, and a Django-based application.

The project follows the complete estimation workflow, starting with data collection and exploration, followed by baseline estimators, regression models, prediction intervals, Django integration, and REST API development.

## Weekly Progress

### Week 1: Data Collection and Exploration

**Objective:** Collect and understand software effort estimation datasets.

**Work Completed:**
- Collected two public datasets: COCOMO81 and Desharnais.
- Explored project size, effort, and productivity.
- Checked missing values, duplicate records, and potential outliers.
- Created visualizations to understand the datasets.
- Prepared a data dictionary.

**Datasets:**
- COCOMO81: 63 projects; effort recorded in person-months.
- Desharnais: 81 projects; effort recorded in person-hours.

The datasets were analyzed separately because their effort units are different.

**Deliverables:**
- Exploratory Jupyter Notebook
- Data Dictionary
- Week 1 Learning Log

### Week 2: Baseline Estimators

**Objective:** Develop simple baseline techniques to estimate software development effort.

**Work Completed:**
- Implemented mean-based estimation.
- Implemented median-based estimation.
- Developed a size-based baseline estimator.
- Used a train/test split for evaluation.
- Evaluated predictions using MAE, MMRE, and Pred(25).
- Added unit tests to check estimator and metric calculations.

**Outcome:**

Created baseline models that provide a reference point for evaluating more advanced estimation models.

### Week 3: Feature Engineering and Regression Models

**Objective:** Develop machine learning regression models for software effort estimation.

**Work Completed:**
- Prepared and transformed project features.
- Implemented three regression models.
- Used cross-validation to compare model performance.
- Evaluated the models using estimation metrics.
- Saved model comparison results.

**Deliverables:**
- Feature engineering code
- Regression model implementations
- Model evaluation code
- Cross-validation results in CSV and Markdown formats

**Outcome:**

Established a comparison of regression models and their performance on the available datasets.

### Week 4: Prediction Intervals and Calibration

**Objective:** Improve the reliability of estimates by providing prediction ranges instead of only a single predicted value.

**Work Completed:**
- Implemented conformal prediction intervals.
- Used separate training, calibration, and testing datasets.
- Evaluated prediction intervals at 50%, 80%, and 90% nominal coverage levels.
- Compared observed coverage across the two datasets.

**Observed 80% Coverage:**
- COCOMO81: 76.9%
- Desharnais: 88.2%

**Outcome:**

The estimation workflow was extended to provide lower and upper prediction ranges, helping communicate uncertainty in software effort estimates.

### Week 5: Django Application and Admin Integration

**Objective:** Build a Django application to manage software project information and actual effort records.

**Work Completed:**
- Created the Django application.
- Developed the Project model to store project names, features, estimated effort ranges, and model versions.
- Developed the Actual model to store recorded actual effort in weeks.
- Configured Django Admin to manage project and actual effort records.
- Added functionality to manage actual records from the Project admin page.
- Created a management command to generate synthetic project records.

**Generate Synthetic Data:**

```bash
python manage.py generate_synthetic_projects --count 20 --seed 42
```

**Outcome:**

Created a Django-based application for storing and managing software project information and effort records.

**Important:** Generated records are synthetic demonstration data, not real client projects or company records.

### Week 6: REST API for Software Effort Estimation

**Objective:** Develop an API that accepts project information and returns software effort estimates.

**Work Completed:**
- Integrated Django REST Framework.
- Developed the `POST /api/estimate` endpoint.
- Added input validation for project features.
- Implemented the estimation service.
- Returned low, expected, and high effort estimates.
- Included the top project drivers and three similar past projects in the response.
- Stored estimates in the database with the model version.
- Added automated tests for valid requests, saved estimates, and invalid inputs.

**API Output Includes:**
- Lower effort estimate
- Expected effort estimate
- Upper effort estimate
- Estimation unit
- Model version
- Main project drivers
- Three similar past projects

**Outcome:**

Developed an API that connects project information with the estimation service and returns structured effort estimates with supporting information.

**Important Limitation:** The current API uses synthetic demonstration records. Its estimates are experimental and have not been validated for production use.

## Technology Stack

- **Programming Language:** Python
- **Data Analysis:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn
- **Web Framework:** Django
- **API Development:** Django REST Framework
- **Testing:** Pytest and Django testing tools
- **Development Environment:** Jupyter Notebook and VS Code
- **Version Control:** Git and GitHub

## Repository Structure

```text
zalvantic-project-estimation-armish-shaikh/
│
├── .github/
├── config/
├── data/
│   └── raw/
├── docs/
├── notebooks/
├── projects/
├── results/
├── src/
├── tests/
├── manage.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

Python 3.11 was used for this project.

### 1. Clone the Repository

```bash
git clone https://github.com/armishshaikh1477-cyber/zalvantic-project-estimation-armish-shaikh.git
```

### 2. Open the Project Folder

```bash
cd zalvantic-project-estimation-armish-shaikh
```

### 3. Create a Virtual Environment

```bash
py -3.11 -m venv .venv
```

### 4. Activate the Virtual Environment (Windows PowerShell)

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Create an Admin Account

```bash
python manage.py createsuperuser
```

### 8. Run the Django Server

```bash
python manage.py runserver
```

Open the application at:

`http://127.0.0.1:8000/`

Django Admin:

`http://127.0.0.1:8000/admin/`

## API Usage

The Week 6 estimation endpoint is:

`POST /api/estimate`

The endpoint accepts project information, validates the input, and returns an effort estimate with supporting details.

## Testing

Run the test suite using:

```bash
python manage.py test
```

You can also run:

```bash
python -m pytest -v
```

Tests cover the estimation metrics, prediction intervals, Django models, and API functionality.

## Project Outcomes

By completing the six weeks, the project covered:

1. Data collection and exploratory data analysis.
2. Development of baseline effort estimators.
3. Feature engineering and regression model evaluation.
4. Prediction intervals and calibration.
5. Django application and database integration.
6. REST API development, validation, and testing.

## Limitations and Future Improvements

- The available datasets are relatively small.
- COCOMO81 and Desharnais use different effort units and should not be treated as directly interchangeable.
- The current API uses synthetic demonstration records.
- The API's estimates and prediction ranges require further validation using suitable real-world data.
- Future work could include more real project records, improved model calibration, and additional evaluation.

## Conclusion

The Zalvantic Project Estimation Engine demonstrates a complete learning workflow for software effort estimation, from data exploration and machine learning to Django application development and API integration.

This project provided practical experience in Python programming, data analysis, machine learning, model evaluation, Django, REST API development, software testing, and GitHub version control.
