import pandas as pd 

data = {
    'city' : ['Moscow','SPB','Kazan'],
    'jan_sales' : [100,80,60],
    'feb_sales' : [120,910,70],
    'mar_sales' : [110,85,65]
}

df_wide = pd.DataFrame(data)

# Считаем сумму продаж по строкам
sum_series = df_wide['jan_sales'] + df_wide['feb_sales'] + df_wide['mar_sales']

# Создаём DataFrame с нужными столбцами
sum_data = pd.DataFrame({
    'city': df_wide['city'],
    'sum': sum_series
})

# Сортировка по столбцу 'sum'
sort_data = sum_data.sort_values(by='sum', ascending=False)

# Вывод
print("🔹 Исходные суммы:")
print(sum_data)
print("\n🔹 Отсортированные суммы:")
print(sort_data)
