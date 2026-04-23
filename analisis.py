#analisis de ventas mesuales con archivo csv
#cargar datos CSV
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('ventas_sinteticas_g.csv',parse_dates=['fecha'])

#calcular ventas totales por mes
df['mes'] = df['fecha'].dt.to_period('M')
ventas_por_mes = df.groupby('mes').apply(lambda d: (d['cantidad'] * d['precio']).sum())#agrupamos por mes sumando la cantida por el precio
ventas_por_mes = ventas_por_mes.sort_index()
print("ventas por mes:")
print(ventas_por_mes)

#determinar producto mas vendido y con mayor ingresos

df['ingresos'] = df['cantidad'] * df['precio']
ventas_pro = df.groupby('producto').agg({
    'cantidad': 'sum',
    'ingresos': 'sum'
})

mas_vendido = ventas_pro['cantidad'].idxmax()
menos_vendido = ventas_pro['cantidad'].idxmin()
mayor_ingreso = ventas_pro['ingresos'].idxmax()
menor_ingreso = ventas_pro['ingresos'].idxmin()
print(f"Producto mas vendido: {mas_vendido}(total {ventas_pro.loc[mas_vendido, 'cantidad']})")
print(f"Producto menos vendido: {menos_vendido}(total {ventas_pro.loc[menos_vendido, 'cantidad']})")
print(f"Productos con mayores ingresos: {mayor_ingreso}(total {ventas_pro.loc[mayor_ingreso, 'ingresos']:.2f} Soles)")
print(f"Productos con menores ingresos: {menor_ingreso}(total {ventas_pro.loc[menor_ingreso, 'ingresos']:.2f} Soles)")

#graficar ventas por mes
ventas_por_mes.index = ventas_por_mes.index.astype(str)
plt.figure(figsize=(6,4))
ventas_por_mes.plot(kind='bar')
plt.title("ventas por mes")
plt.xlabel("mes")
plt.ylabel("ventas (S/)")
plt.tight_layout()
plt.savefig("ventas_por_mes.png")
plt.show()


#graficar top 5 productos por ingresos
top5 = ventas_pro.nlargest(5, 'ingresos')
plt.figure(figsize=(6,4))
plt.bar(top5.index, top5['ingresos'])
plt.title("top 5 productos por ingresos")
plt.ylabel("Ingresos (S/)")
plt.xlabel("Producto")
plt.tight_layout()
plt.savefig("top5_productos.png")
plt.show()