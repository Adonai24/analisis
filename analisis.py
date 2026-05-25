import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('datos_ventas.csv')
df['fecha'] = pd.to_datetime(df['fecha'])
df['ingreso'] = df['cantidad'] * df['precio']
df['mes'] = df['fecha'].dt.to_period('M')

ventas_por_mes = df.groupby('mes')['ingreso'].sum().sort_index()

print("Ventas por mes:")
print(ventas_por_mes)

ventas_prod = df.groupby('producto').agg({
    'cantidad': 'sum',
    'ingreso': 'sum',
})

mas_vendido = ventas_prod['cantidad'].idxmax()
mayor_ingreso = ventas_prod['ingreso'].idxmax()

print(f"Producto más vendido en unidades: {mas_vendido} (total {ventas_prod.loc[mas_vendido, 'cantidad']})")
print(f"Producto con mayores ingresos: {mayor_ingreso} (total {ventas_prod.loc[mayor_ingreso, 'ingreso']:.2f} €)")

ventas_por_mes_plot = ventas_por_mes.copy()
ventas_por_mes_plot.index = ventas_por_mes_plot.index.astype(str)

plt.figure(figsize=(6, 4))
ventas_por_mes_plot.plot(kind='bar')
plt.title("Ventas por Mes")
plt.xlabel("Mes")
plt.ylabel("Ventas (€)")
plt.tight_layout()
plt.savefig("ventas_por_mes.png")
plt.show()

top5 = ventas_prod.nlargest(5, 'ingreso')

plt.figure(figsize=(6, 4))
plt.bar(top5.index, top5['ingreso'])
plt.title("Top 5 Productos por Ingresos")
plt.ylabel("Ingresos (€)")
plt.xlabel("Producto")
plt.tight_layout()
plt.savefig("top5_productos.png")
plt.show()
