import pandas as pd

# Task 1
s = pd.Series([5, 10, 15, 20, 25])
print("--- Task 1: Series ---")
print(s)

# Task 2
data = {
    'image_id': [101, 102, 103, 104],
    'status': ['PASS', 'FAIL', 'PASS', 'FAIL'],
    'inference_time_ms': [12.5, 15.2, 11.8, 14.0]
}
df = pd.DataFrame(data)
print("\n--- Task 2: DataFrame ---")
print(df)

# Task 3
print("\n--- Task 3: Status Column ---")
print(df['status'])

# Task 4
print("\n--- Task 4: Shape ---")
print(df.shape)

# Task 5
print("\n--- Task 5: First 2 Rows ---")
print(df.head(2))