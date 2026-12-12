# Project Estimation Engine

**Intern:** Armish Shaikh  
**Programme:** Zalvantic Internship Programme  
**Domain:** Data Science

## Project Overview

This repository contains the weekly development work for the Zalvantic Project Estimation Engine internship. The project explores software effort estimation using public datasets, baseline models, prediction intervals, and a Django application for storing project information and actual effort.

## Week 1: Data Exploration

Two public software-effort datasets were collected and explored:

- **COCOMO-81:** 63 projects; effort is recorded in person-months.
- **Desharnais:** 81 projects; effort is recorded in person-hours.

The datasets are analyzed separately because their effort units differ.

### Week 1 work

- Explored project size, effort, and productivity.
- Checked missing values, duplicates, and potential outliers.
- Created visualizations.
- Prepared a data dictionary.

## Week 5: Django Application and Admin

A Django application was created to store software project information and actual effort records.

### Main features

- `Project` model stores project names, features, estimated effort ranges, and model versions.
- `Actual` model stores recorded actual effort in weeks.
- Django Admin allows users to add and manage projects and actual effort records.
- Actual records can also be added directly from the Project admin page.
- A management command generates synthetic Zalvantic-style projects.

### Generate synthetic data

Run the following command from the repository root:

```powershell
python manage.py generate_synthetic_projects --count 20 --seed 42
```

- `--count` controls how many synthetic projects are processed.
- `--seed` makes the generated data repeatable.
- Generated projects include features such as pages, user roles, payments, integrations, platforms, and AI features.

**Important:** Generated records are synthetic demonstration data. They are not real client projects or actual company records.

### Run the Django application

```powershell
python manage.py migrate
python manage.py runserver
```

Open the Django Admin page:

`http://127.0.0.1:8000/admin/`

Log in using your Django superuser account to manage projects and actual effort records.

To create an administrator account for a fresh setup:

```powershell
python manage.py createsuperuser
```

## Run the Tests

Run the complete test suite:

```powershell
python -m pytest -v
```

The tests cover effort-estimation metrics, prediction intervals, and Django project and actual models.

## Setup (Windows PowerShell)

Python 3.11 is used for this project.

```powershell
py -3.11 -m