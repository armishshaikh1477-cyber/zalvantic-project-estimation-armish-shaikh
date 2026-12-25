# API Contract - Proposal and Quote Builder

## 1. Project Overview

The Software Project Effort Estimation Engine provides an API for estimating software development effort based on project features.

The current API is built using Django REST Framework.

Base URL (local development):

`http://localhost:8000/api/`

## 2. Existing Estimate API

### Endpoint

`POST /api/estimate`

### Description

Accepts project details and returns an estimated development effort range.

### Request Headers

`Content-Type: application/json`

### Request Body

```json
{
  "name": "Online Shopping Website",
  "features": {
    "pages": 15,
    "user_roles": 3,
    "payments": true,
    "integrations": 2,
    "platforms": "web",
    "ai_features": false
  }
}
```

### Required Fields

| Field | Type | Description |
|---|---|---|
| name | String | Project name |
| pages | Number | Number of project pages |
| user_roles | Number | Number of user roles |
| payments | Boolean | Payment functionality |
| integrations | Number | Number of integrations |
| platforms | String | web, mobile, or both |
| ai_features | Boolean | Whether AI features are required |

### Successful Response

Status code: `200 OK`

```json
{
  "low": 6.41,
  "expected": 8.31,
  "high": 10.21,
  "unit": "weeks",
  "model_version": "synthetic-random-forest-v1",
  "data_note": "Experimental estimates trained on synthetic demonstration records. Not production-validated.",
  "top_drivers": [],
  "similar_projects": []
}
```

The numerical values above are illustrative. Actual estimates depend on the available training data.

### Error Responses

**400 Bad Request**

Returned when required information is missing or invalid.

Example:

```json
{
  "platforms": [
    "platforms must be web, mobile, or both."
  ]
}
```

Other validation errors include:
- Missing required features.
- Negative numeric values.
- Invalid Boolean values.
- Empty project name.
- Invalid platform selection.

## 3. Proposal Builder API

**Implementation Status: Not Implemented**

A separate Proposal Builder endpoint is not currently available in the project.

A future Proposal Builder could use an existing project estimate to prepare a project proposal containing:

- Project name and description.
- Project scope.
- Estimated development effort.
- Project requirements.
- Expected deliverables.

No endpoint or request/response format is currently implemented for this feature.

## 4. Quote Builder API

**Implementation Status: Not Implemented**

A separate Quote Builder endpoint is not currently available in the project.

A future Quote Builder could use project estimation results to prepare a quotation containing:

- Project name.
- Estimated effort.
- Hourly or weekly development rate.
- Total estimated cost.
- Payment terms.

Pricing calculations and quotation generation are not currently implemented.

## 5. Data and Model Limitations

- Estimates depend on the available project training records.
- The current demonstration model uses synthetic project records.
- Results are experimental and have not been production-validated.
- The estimated low and high values represent a demonstration range, not a statistically guaranteed confidence interval.
- Actual project effort may differ from the predicted values.

## 6. Technology Stack

- Python
- Django
- Django REST Framework
- Scikit-learn
- SQLite
- Gunicorn
- Docker

## 7. Conclusion

The current API supports project effort estimation through the `POST /api/estimate` endpoint. Proposal Builder and Quote Builder are documented as planned extensions because separate implementations are not currently present in the project.
