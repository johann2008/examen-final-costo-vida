//grafico//
plt.figure(figsize=(12,7))

sns.barplot(
    x='Cost of Living',
    y='Countries',
    data=df_america
)

plt.title('Costo de Vida en Países de América')
plt.xlabel('Costo de Vida')
plt.ylabel('País')

plt.show()