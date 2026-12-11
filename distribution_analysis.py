import pandas as pd
import matplotlib.pyplot as plt

# Student Performance Dataset
data = {
    'Student_ID': [101, 102, 103, 104, 105, 106, 107, 108, 109, 110,
                   111, 112, 113, 114, 115, 116, 117, 118, 119, 120],
    'Name': [
        'Ali', 'Sara', 'John', 'Mike', 'Emma',
        'David', 'Sophia', 'James', 'Olivia', 'Daniel',
        'Ava', 'Noah', 'William', 'Mia', 'Ethan',
        'Emily', 'Lucas', 'Charlotte', 'Henry', 'Amelia'
    ],
    'Marks': [
        45, 52, 60, 65, 70,
        72, 75, 78, 80, 82,
        85, 87, 88, 90, 92,
        94, 96, 98, 76, 81
    ]
}

# Create DataFrame
df = pd.DataFrame(data)

# Display Dataset
print("Student Performance Dataset")
print(df)

print("\nDataset Information")
print(df.info())

print("\nDescriptive Statistics")
print(df['Marks'].describe())

# Calculate Basic Statistics
mean_marks = df['Marks'].mean()
median_marks = df['Marks'].median()
max_marks = df['Marks'].max()
min_marks = df['Marks'].min()

print("\nAnalysis Summary")
print(f"Average Marks : {mean_marks:.2f}")
print(f"Median Marks  : {median_marks}")
print(f"Highest Marks : {max_marks}")
print(f"Lowest Marks  : {min_marks}")

# Create Histogram
plt.figure(figsize=(10, 6))

plt.hist(
    df['Marks'],
    bins=6,
    color='skyblue',
    edgecolor='black'
)

plt.title('Distribution Analysis of Student Marks')
plt.xlabel('Marks')
plt.ylabel('Frequency')
plt.grid(axis='y', linestyle='--', alpha=0.7)

plt.show()

print("\nObservations")
print("1. Most students scored between 70 and 95 marks.")
print("2. The distribution is relatively balanced.")
print("3. No significant outliers are present in the dataset.")
