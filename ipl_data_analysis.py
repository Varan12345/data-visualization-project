import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
data = {
    'Team': ['Mumbai Indians', 'Chennai Super Kings', 'Royal Challengers Bangalore', 'Kolkata Knight Riders', 'Sunrisers Hyderabad','Delhi Capitals','Punjab Kings','Rajasthan Royals','Gujarat Titans' ,'Lucknow Super Giants'],         
    'Matches Played': [14, 14, 14, 14, 14, 14, 14,14,14,14],
    'Wins': [10, 9, 8, 7, 6, 5,6,4,3,2],
    'Losses': [4, 5, 6, 7, 8, 9,8 ,10,11,12],
    'Points': [20, 18, 16, 14, 12, 10, 12,8,6,4],
    'Net Run Rate': [0.5, 0.3, 0.1, -0.2, -0.5, -0.8, -1.0, -1.2, -1.5, -2.0],
    'highest_score': [200, 190, 180, 170, 160, 150, 140, 130, 120, 110]
}
df = pd.DataFrame(data)
df.sort_values(by='Points', ascending=False, inplace=True)

print("DataFrame:") 

print(df)
plt.figure(figsize=(12, 6))
plt.bar(df['Team'], df['Points'], color='lightblue')
plt.xlabel('Team')  
plt.ylabel('Points')
plt.title('Points of IPL Teams')
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()

plt.figure(figsize=(12, 6))
plt.bar(df['Team'], df['Net Run Rate'], color='salmon')
plt.xlabel('Team')  
plt.ylabel('Net Run Rate')
plt.title('Net Run Rate of IPL Teams')
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)       
plt.show()

plt.figure(figsize=(12, 6))
plt.bar(df['Team'], df['highest_score'], color='lightgreen')
plt.xlabel('Team')  
plt.ylabel('Highest Score')
plt.title('Highest Score of IPL Teams')
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()
#top 
if df['Points'].max() > 18:
    print("The team with the highest points is:", df.loc[df['Points'].idxmax(), 'Team'])
else:    print("No team has more than 18 points.")
plt.figure(figsize=(12, 6))
plt.bar(df['Team'], df['Points'], color='lightblue')
plt.xlabel('Team')
plt.ylabel('Points')
plt.title('Points of IPL Teams')
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()
