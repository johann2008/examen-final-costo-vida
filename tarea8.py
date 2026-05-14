//Top 10 países con mayor costo de vida//
top10 = df.sort_values(by='Cost of Living', ascending=False).head(10)

plt.figure(figsize=(10,6))
sns.barplot(x='Cost of Living', y='Countries', data=top10)

plt.title('Top 10 Países con Mayor Costo de Vida')
plt.xlabel('Costo de Vida')
plt.ylabel('País')

plt.show()