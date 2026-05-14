peru = df[df['Countries'] == 'Peru']

print("Costo de Vida en Perú:")
print(peru['Cost of Living'].values[0])
//ranking de peru//
print("Ranking de Perú:")
print(peru['Global Rank'].values[0])