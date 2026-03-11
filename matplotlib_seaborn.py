import matplotlib.pyplot as plt
import seaborn as sns

# Sample data
data = sns.load_dataset("tips")
# Create a seaborn scatter plot
sns.scatterplot(x="total_bill", y="tip", data=data)
# Show the plot

plt.show()
# Create a seaborn box plot
sns.boxplot(x="day", y="total_bill", data=data)
# Show the plot
plt.show()
# Create a seaborn histogram
sns.histplot(data["total_bill"], bins=20, kde=True)

# Show the plot
plt.show()
# Create a seaborn heatmap
corr = data.corr()
sns.heatmap(corr, annot=True, cmap="coolwarm")
# Show the plot
plt.show()

# Create a seaborn pair plot
sns.pairplot(data)
# Show the plot
plt.show()

# Create a seaborn bar plot
sns.barplot(x="day", y="total_bill", data=data)
# Show the plot
plt.show()

# Create a seaborn line plot
sns.lineplot(x="total_bill", y="tip", data=data)
# Show the plot
plt.show()

# Create a seaborn violin plot
sns.violinplot(x="day", y="total_bill", data=data)
# Show the plot
plt.show()

# Create a seaborn count plot
sns.countplot(x="day", data=data)

# Show the plot
plt.show()

# Create a seaborn swarm plot
sns.swarmplot(x="day", y="total_bill", data=data)
# Show the plot
plt.show()

# Create a seaborn joint plot
sns.jointplot(x="total_bill", y="tip", data=data, kind="hex")\
    .plot_joint(sns.kdeplot, color="red", zorder=0, levels=6)
# Show the plot
plt.show()
