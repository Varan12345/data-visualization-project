import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
data={
    'month': ['January', 'February', 'March', 'April', 'May'],
    'sales': [15000, 18000, 22000, 20000, 25000]
}
df = pd.DataFrame(data)
df_sorted = df.sort_values(by='sales', ascending=False, inplace=False)
df["Average"] = df['sales'].mean(axis=0)
print("DataFrame:")
print(df)

plt.figure(figsize=(10, 5))
plt.bar(df['month'], df['sales'], color='lightgreen')   
plt.axhline(y=df['Average'][0], color='red', linestyle='--', label='Average Sales')
plt.xlabel('Month') 
plt.ylabel('Sales')
plt.title('Monthly Sales')
plt.ylim(0, max(df['sales']) + 5000)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.legend()
plt.show()
