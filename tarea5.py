minimo = df.loc[df['Cost of Living'].idxmin()]

print("País con costo de vida más bajo:")
print(minimo['Countries'])
print(minimo['Cost of Living'])