

# Week 4: Prediction Interval Methodology

## 1. Objective

The objective of Week 4 was to estimate project effort using prediction ranges instead of providing only a single predicted value. These ranges help communicate uncertainty in software effort estimation.

## 2. Method Used

This project uses **Split Conformal Prediction** with a Gradient Boosting regression model.

The method follows three stages:

1. **Training set (60%):** The model learns patterns from the project data.
2. **Calibration set (20%):** Prediction errors are calculated to determine the interval radius.
3. **Testing set (20%):** The prediction intervals are evaluated on unseen projects.

## 3. Calculating Prediction Intervals

Absolute calibration residuals are calculated by taking the difference between actual and predicted effort:

Absolute Residual = |Actual Effort − Predicted Effort|

A conformal quantile is calculated from these residuals for the requested coverage level.

The prediction interval is:

Lower Bound = Prediction − Interval Radius

Upper Bound = Prediction + Interval Radius

## 4. Evaluation Metrics

- **Nominal Coverage:** The requested percentage of projects expected to fall inside the prediction intervals.
- **Actual Coverage:** The percentage of test projects whose actual effort falls within the predicted intervals.
- **Average Interval Width:** The average difference between the upper and lower interval bounds.

## 5. Results for 80% Coverage

| Dataset | Nominal Coverage | Actual Coverage |
|---|---:|---:|
| COCOMO81 | 80% | 76.9% |
| Desharnais | 80% | 88.2% |

Both datasets achieved coverage within 10 percentage points of the requested 80%.

## 6. Limitations

- Both datasets contain a relatively small number of projects.
- The evaluation uses one random train-calibration-test split.
- Actual coverage can vary because the test sets are small.
- Higher coverage levels can produce wider prediction intervals.
- COCOMO81 effort is measured in person-months, while Desharnais effort is measured in person-hours. Their interval widths should not be directly compared.

## 7. Conclusion

Split conformal prediction provides a practical way to communicate uncertainty in software effort estimates. The Week 4 results show that the 80% prediction intervals achieved the required coverage tolerance on both datasets.

