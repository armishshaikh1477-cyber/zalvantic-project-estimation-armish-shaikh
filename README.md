
# Zalvantic Project Estimation Engine

**Programme:** Zalvantic Internship Programme
**Domain:** Data Science
**Project:** Software Effort Estimation Engine
**Duration:** 8 Weeks
**Language:** Python

## Project Overview

The Zalvantic Project Estimation Engine is a software effort estimation project developed during an eight-week internship.

The goal is to estimate the effort required to develop a software project using historical project data, data analysis, machine learning models, and a Django-based application.

The project covers the complete estimation workflow, from data collection and exploration to machine learning, prediction intervals, API development, model monitoring, testing, and Docker-based deployment.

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

### Week 2: Baseline Estimators

**Objective:** Develop simple baseline techniques to estimate software development effort.

**Work Completed:**
- Implemented mean-based estimation.
- Implemented median-based estimation.
- Developed a size-based baseline estimator.
- Used a train/test split for evaluation.
- Evaluated predictions using MAE, MMRE, and Pred(25).
- Added unit tests for estimators and metric calculations.

### Week 3: Feature Engineering and Regression Models

**Objective:** Develop machine learning regression models for software effort estimation.

**Work Completed:**
- Prepared and transformed project features.
- Implemented three regression models.
- Used cross-validation to compare model performance.
- Evaluated models using estimation metrics.
- Saved model comparison results.

### Week 4: Prediction Intervals and Calibration

**Objective:** Improve estimates by providing prediction ranges instead of only a single predicted value.

**Work Completed:**
- Implemented conformal prediction intervals.
- Used separate training, calibration, and testing datasets.
- Evaluated intervals at 50%, 80%, and 90% nominal coverage levels.
- Compared observed coverage across both datasets.

**Observed 80% Coverage:**
- COCOMO81: 76.9%
- Desharnais: 88.2%

### Week 5: Django Application and Admin Integration

**Objective:** Build a Django application to manage software project information and actual effort records.

**Work Completed:**
- Created the Django application.
- Developed Project and Actual database models.
- Configured Django Admin.
- Added functionality to manage actual records.
- Created a management command to generate synthetic project records.

**Generate Synthetic Data:**

```bash
python manage.py generate_synthetic_projects --count 20 --seed 42
```

### Week 6: REST API for Software Effort Estimation

**Objective:** Develop an API that accepts project information and returns software effort estimates.

**Work Completed:**
- Integrated Django REST Framework.
- Developed the `POST /api/estimate` endpoint.
- Added input validation for project features.
- Implemented the estimation service.
- Returned low, expected, and high effort estimates.
- Included top project drivers and similar projects.
- Stored estimates in the database with model version information.
- Added automated API tests.

### Week 7: Model Retraining and Calibration Dashboard

**Objective:** Support model retraining and monitor estimation performance.

**Work Completed:**
- Implemented model retraining functionality.
- Added model version tracking.
- Stored model evaluation metrics.
- Developed a calibration dashboard.
- Added visualizations for model error and prediction coverage.
- Implemented a data drift checking command.
- Added tests for the new functionality.

**Outcome:**

The application can train new model versions, record their performance, and display model evaluation history through a dashboard.

### Week 8: Testing, Docker, CI, and Documentation

**Objective:** Prepare the project for easier setup, testing, and deployment.

**Work Completed:**
- Expanded automated tests for machine learning models.
- Added additional prediction interval tests.
- Verified Django API tests.
- Created a Dockerfile for containerizing the application.
- Added Docker Compose configuration.
- Created a `.dockerignore` file.
- Configured GitHub Actions for automated testing.
- Prepared API contract documentation.
- Updated project setup and deployment instructions.

**Testing Results:**
- 28 pytest tests passed.
- 4 Django API tests passed.
- Django system checks completed without errors.

**Docker:**

Build and start the application:

```bash
docker compose up --build
```

Stop the application:

```bash
docker compose down
```

The application is available at:

`http://localhost:8000/`

**Continuous Integration:**

GitHub Actions runs:
- Django system checks.
- Django API tests.
- Pytest tests.

## Technology Stack

- **Programming Language:** Python 3.11
- **Data Analysis:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn
- **Web Framework:** Django
- **API Development:** Django REST Framework
- **Database:** SQLite
- **Testing:** Pytest and Django testing tools
- **Deployment:** Docker and Docker Compose
- **Continuous Integration:** GitHub Actions
- **Version Control:** Git and GitHub

## Repository Structure

```text
zalvantic-project-estimation-armish-shaikh/
│
├── .github/
│   └── workflows/
├── artifacts/
├── config/
├── data/
│   └── raw/
├── docs/
│   ├── api_contract.md
│   ├── data_dictionary.md
│   └── week1_learning_log.md
├── notebooks/
├── projects/
├── results/
├── src/
├── tests/
├── .dockerignore
├── .gitignore
├── Dockerfile
├── compose.yaml
├── manage.py
├── pytest.ini
├── requirements.txt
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

### 7. Run the Django Server

```bash
python manage.py runserver
```

Open:

`http://127.0.0.1:8000/`

Django Admin:

`http://127.0.0.1:8000/admin/`

## Docker Setup

Make sure Docker Desktop is running.

Build and start the application:

```bash
docker compose up --build
```

The application will be available at:

`http://localhost:8000/`

To stop the containers:

```bash
docker compose down
```

Docker Compose uses a persistent volume for the SQLite database.

## API Usage

The estimation endpoint is:

`POST /api/estimate`

Base URL:

`http://localhost:8000/api/`

The endpoint accepts project information and returns:
- Lower effort estimate.
- Expected effort estimate.
- Upper effort estimate.
- Estimation unit.
- Model version.
- Main project drivers.
- Similar projects.

See `docs/api_contract.md` for request and response details.

**Proposal Builder and Quote Builder:** Separate endpoints for these features are not currently implemented. They are documented as possible future extensions.

## Testing

Run Django API tests:

```bash
python manage.py test
```

Run pytest tests:

```bash
python -m pytest -v
```

Run Django system checks:

```bash
python manage.py check
```

The test suite covers estimation metrics, prediction intervals, machine learning models, Django models, and API functionality.

## Limitations and Future Improvements

- The available historical datasets are relatively small.
- COCOMO81 and Desharnais use different effort units and should not be treated as directly interchangeable.
- The current application uses synthetic demonstration records for its estimation workflow.
- Estimates and prediction ranges require further validation using suitable real-world project data.
- Proposal Builder and Quote Builder functionality can be developed in future versions.
- Further improvements could include additional real project records and more robust model calibration.

## Project Outcomes

The eight-week project covered:

1. Data collection and exploratory data analysis.
2. Baseline effort estimators.
3. Feature engineering and regression models.
4. Prediction intervals and calibration.
5. Django application and database integration.
6. REST API development and validation.
7. Model retraining and performance monitoring.
8. Automated testing, Docker, CI, and documentation.

## Conclusion

The Zalvantic Project Estimation Engine demonstrates a complete learning workflow for software effort estimation, from data exploration and machine learning to Django application development, API integration, model monitoring, automated testing, and containerization.

The project provided practical experience in Python programming, data analysis, machine learning, model evaluation, Django, REST API development, software testing, Docker, GitHub Actions, and version control.
