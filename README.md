# Distribution Analysis Using Histogram

## Internship Details

**Organization:** Nexvia Technologies

**Track:** AI & ML Internship Program

**Task Number:** 27

**Task Name:** Distribution Analysis

---

## Objective

Create a histogram for a numerical variable and analyze the distribution of its values.

---

## Tools Used

- Python
- Pandas
- Matplotlib
- Jupyter Notebook

---

## Dataset

Sample Student Marks Dataset

---

## Python Code

```python
import pandas as pd
import matplotlib.pyplot as plt

data = {
    'Marks': [45, 52, 60, 65, 70, 72, 75, 78, 80, 82,
              85, 87, 88, 90, 92, 94, 96, 98, 76, 81]
}

df = pd.DataFrame(data)

plt.hist(df['Marks'], bins=6)
plt.show()
```

---

## Distribution Analysis

### Observation 1

Most student marks are concentrated between 70 and 95.

### Observation 2

The distribution appears moderately balanced without extreme outliers.

### Observation 3

Higher marks occur more frequently compared to lower marks.

---

## Deliverables

- Histogram Visualization
- Distribution Description
- Three Observations

---

## Conclusion

The histogram helps visualize how marks are distributed across students. Most values are concentrated in the higher score range, indicating good overall performance.

---

## Author

MD Yash Johar Ali

GitHub:
https://github.com/mdyashjoharali

Internship Organization:
Nexvia Technologies
