

# Week 4: Prediction Ranges and Calibration

### Work Completed

- Implemented split conformal prediction intervals.
- Divided the datasets into training, calibration, and testing sets.
- Used calibration residuals to calculate prediction interval widths.
- Evaluated nominal coverage levels of 50%, 80%, and 90%.
- Tested the conformal quantile function using pytest.
- Saved prediction interval results for COCOMO81 and Desharnais.

### 80% Coverage Results

| Dataset | Target Coverage | Actual Coverage |
|---|---:|---:|
| COCOMO81 | 80% | 76.9% |
| Desharnais | 80% | 88.2% |

Both datasets achieved actual coverage within 10 percentage points of the target 80% coverage.

### Testing

- Six Week 4 tests passed.
- Thirteen tests passed in the complete test suite.
- Dependency check completed without errors.

### Learning Outcomes

Learned how conformal prediction estimates uncertainty, how calibration residuals determine prediction ranges, and how coverage measures the reliability of those ranges.

### Limitations

The datasets are small, so the test results may vary with a different data split. Some prediction intervals, particularly at 90% coverage, are very wide.

