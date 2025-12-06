"""
Employee Performance Analysis
Created for: 24f3004473@ds.study.iitm.ac.in
Date: December 7, 2025

This script analyzes employee performance data for a retail company,
focusing on departmental distributions and R&D department frequency.
Generated with assistance from ChatGPT for data visualization assignment.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

def load_and_analyze_data(filepath):
    """
    Load employee data and perform basic analysis
    
    Parameters:
    filepath (str): Path to the CSV file containing employee data
    
    Returns:
    pd.DataFrame: Loaded employee data
    """
    # Load the data
    df = pd.read_csv(filepath)
    
    print("=" * 60)
    print("EMPLOYEE PERFORMANCE ANALYSIS")
    print("Analyst: 24f3004473@ds.study.iitm.ac.in")
    print("=" * 60)
    print(f"\nDataset Overview:")
    print(f"Total Employees: {len(df)}")
    print(f"Columns: {', '.join(df.columns)}")
    print(f"\nFirst 5 rows:")
    print(df.head())
    
    return df

def calculate_rd_frequency(df):
    """
    Calculate and print the frequency count for R&D department
    
    Parameters:
    df (pd.DataFrame): Employee dataframe
    
    Returns:
    int: Count of R&D employees
    """
    rd_count = len(df[df['Department'] == 'R&D'])
    
    print("\n" + "=" * 60)
    print("R&D DEPARTMENT FREQUENCY ANALYSIS")
    print("=" * 60)
    print(f"Number of employees in R&D department: {rd_count}")
    print(f"Percentage of total workforce: {(rd_count/len(df)*100):.2f}%")
    print("=" * 60)
    
    return rd_count

def create_department_histogram(df, output_file='department_distribution.png'):
    """
    Create a histogram showing the distribution of departments
    
    Parameters:
    df (pd.DataFrame): Employee dataframe
    output_file (str): Filename to save the plot
    """
    # Create figure with subplots
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    # Count employees by department
    dept_counts = df['Department'].value_counts().sort_values(ascending=True)
    
    # Color palette - highlight R&D in a different color
    colors = ['#3498db' if dept != 'R&D' else '#e74c3c' for dept in dept_counts.index]
    
    # Plot 1: Horizontal bar chart
    ax1.barh(dept_counts.index, dept_counts.values, color=colors, edgecolor='black', linewidth=1.2)
    ax1.set_xlabel('Number of Employees', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Department', fontsize=12, fontweight='bold')
    ax1.set_title('Employee Distribution by Department\n(R&D Highlighted in Red)', 
                  fontsize=14, fontweight='bold', pad=20)
    ax1.grid(axis='x', alpha=0.3)
    
    # Add value labels on bars
    for i, (dept, count) in enumerate(zip(dept_counts.index, dept_counts.values)):
        ax1.text(count + 0.5, i, str(count), va='center', fontweight='bold')
    
    # Plot 2: Pie chart
    colors_pie = sns.color_palette("husl", len(dept_counts))
    explode = [0.1 if dept == 'R&D' else 0 for dept in dept_counts.index]
    
    wedges, texts, autotexts = ax2.pie(dept_counts.values, 
                                        labels=dept_counts.index,
                                        autopct='%1.1f%%',
                                        startangle=90,
                                        colors=colors_pie,
                                        explode=explode,
                                        shadow=True)
    
    # Enhance text
    for text in texts:
        text.set_fontsize(11)
        text.set_fontweight('bold')
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontsize(10)
        autotext.set_fontweight('bold')
    
    ax2.set_title('Department Distribution\n(R&D Exploded)', 
                  fontsize=14, fontweight='bold', pad=20)
    
    # Add overall statistics
    fig.text(0.5, 0.02, 
             f'Total Employees: {len(df)} | Analysis for: 24f3004473@ds.study.iitm.ac.in | Date: Dec 7, 2025',
             ha='center', fontsize=10, style='italic', color='gray')
    
    plt.tight_layout(rect=[0, 0.03, 1, 1])
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"\nVisualization saved as: {output_file}")
    
    return fig

def generate_department_statistics(df):
    """
    Generate detailed statistics for each department
    
    Parameters:
    df (pd.DataFrame): Employee dataframe
    """
    print("\n" + "=" * 60)
    print("DEPARTMENT STATISTICS")
    print("=" * 60)
    
    dept_stats = df.groupby('Department').agg({
        'PerformanceScore': ['mean', 'min', 'max'],
        'Salary': ['mean', 'min', 'max'],
        'YearsOfExperience': 'mean',
        'EmployeeID': 'count'
    }).round(2)
    
    dept_stats.columns = ['Avg Performance', 'Min Performance', 'Max Performance',
                          'Avg Salary', 'Min Salary', 'Max Salary',
                          'Avg Experience', 'Employee Count']
    
    print(dept_stats)
    print("=" * 60)

def main():
    """
    Main execution function
    """
    # File path
    filepath = 'employee_data.csv'
    
    # Load and analyze data
    df = load_and_analyze_data(filepath)
    
    # Calculate R&D frequency (required task)
    rd_count = calculate_rd_frequency(df)
    
    # Generate additional statistics
    generate_department_statistics(df)
    
    # Create histogram (required task)
    fig = create_department_histogram(df)
    
    # Display the plot
    plt.show()
    
    print("\n" + "=" * 60)
    print("ANALYSIS COMPLETE")
    print("Created for: 24f3004473@ds.study.iitm.ac.in")
    print("=" * 60)

if __name__ == "__main__":
    main()
