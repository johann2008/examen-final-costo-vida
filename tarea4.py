maximo = df.loc[df['Cost of Living'].idxmax()]

print("País con costo de vida más alto:")
print(maximo['Countries'])
print(maximo['Cost of Living'])