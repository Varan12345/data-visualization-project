import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

data={
    'Student': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Math': [85, 78, 92, 88, 90],
    'Science': [90, 82, 95, 91, 89],
    'English': [88, 80, 85, 87, 92]
}
df = pd.DataFrame(data)
print("DataFrame:")
print(df)
df['Average'] = df[['Math', 'Science', 'English']].mean(axis=1)
df.sort_values(by='Average', ascending=False, inplace=True)

print ('Average Marks of Students:')
print (df)

plt.figure(figsize=(10, 5))
plt.bar(df['Student'], df['Average'], color='skyblue')  
plt.xlabel('Student')
plt.ylabel('Average Score') 
plt.title('Average Marks of Students')
plt.ylim(0, 100)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()
