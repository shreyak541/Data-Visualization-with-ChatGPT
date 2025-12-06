# Employee Performance Analysis

## Data Visualization with ChatGPT - Assignment

**Student:** 24f3004473@ds.study.iitm.ac.in  
**Date:** December 7, 2025  
**Course:** Data Science - IIT Madras

## Overview

This project demonstrates the use of ChatGPT to create data visualizations for employee performance analysis. The analysis focuses on understanding departmental distributions in a retail company with 100 employees across 5 departments and 4 regions.

## Key Findings

- **R&D Department:** 34 employees (34% of workforce)
- **Sales Department:** 22 employees (22%)
- **Marketing Department:** 17 employees (17%)
- **Finance Department:** 16 employees (16%)
- **HR Department:** 11 employees (11%)

## Files

- `employee_data.csv` - Sample dataset with 100 employees
- `employee_analysis.py` - Python script for analysis and visualization
- `employee_visualization.html` - Interactive HTML visualization report
- `department_distribution.png` - Generated visualization chart

## Technologies Used

- Python 3.12
- Pandas - Data manipulation
- Matplotlib - Visualization
- Seaborn - Statistical plots
- ChatGPT - Code generation assistance

## How to Run

1. Install required packages:
   ```bash
   pip install pandas matplotlib seaborn numpy
   ```

2. Run the analysis:
   ```bash
   python employee_analysis.py
   ```

3. Open `employee_visualization.html` in a web browser to view the complete report

## ChatGPT Prompt Used

The following prompt was used with ChatGPT to generate the analysis code:

```
I have an employee performance dataset with 100 employees across departments 
(R&D, Sales, Marketing, Finance, HR) and regions. Please help me create a 
Python script that:

1. Loads the employee data from a CSV file
2. Calculates and prints the frequency count for the R&D department
3. Creates a professional histogram showing the distribution of departments
4. Uses matplotlib or seaborn for visualization
5. Includes proper styling and annotations
6. Adds my email 24f3004473@ds.study.iitm.ac.in in the comments for verification

Please make the visualization suitable for presenting to executives.
```

## Business Context

This analysis supports strategic workforce planning by:
- Identifying departmental resource allocation
- Highlighting high-performing departments
- Informing recruitment strategies
- Supporting executive decision-making

## License

Educational project for IIT Madras Data Science course.
