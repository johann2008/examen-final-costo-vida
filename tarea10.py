//Top 10 países con menor costo de vida//
bottom10 = df.sort_values(by='Cost of Living').head(10)

plt.figure(figsize=(10,6))
sns.barplot(x='Cost of Living', y='Countries', data=bottom10)

plt.title('Top 10 Países con Menor Costo de Vida')
plt.xlabel('Costo de Vida')
plt.ylabel('País')

plt.show()