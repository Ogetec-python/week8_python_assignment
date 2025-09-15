import matplotlib.pyplot as plt
import seaborn as sns

# Publications by year
year_counts = df['year'].value_counts().sort_index()
plt.figure(figsize=(10,6))
sns.barplot(x=year_counts.index, y=year_counts.values)
plt.title('Publications by Year')
plt.xlabel('Year')
plt.ylabel('Number of Papers')
plt.show()