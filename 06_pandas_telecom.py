import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('telecom_churn.csv')

print(data['Total day calls'].mean())

state = data['State'].iloc[0]
print(data.loc[data['State'] == state, 'Total day calls'].mean())

state_calls = data.groupby('State')['Total day calls'].mean()
print(state_calls)

average_calls = data['Total day calls'].mean()
print(state_calls[state_calls > average_calls])

state_day_eve = data.groupby('State')[['Total day calls', 'Total eve calls']].mean()
print(state_day_eve)

state_day_eve['Day more than evening'] = state_day_eve['Total day calls'] > state_day_eve['Total eve calls']
print(state_day_eve)

print(data['International plan'].value_counts(normalize=True))
print(data['Voice mail plan'].value_counts(normalize=True))

print(data['Area code'].nunique())

support = data.groupby('Customer service calls')['Churn'].count()
print(support)

churn = data.groupby('Customer service calls')['Churn'].mean()
print(churn)

plt.plot(churn.index, churn.values)
plt.xlabel('Число звонков в поддержку')
plt.ylabel('Доля оттока')
plt.grid()
plt.show()

print(data['Total intl minutes'].sum() / data['Total intl calls'].sum())

minutes = [data['Total day minutes'].sum(),
           data['Total eve minutes'].sum(),
           data['Total night minutes'].sum()]

calls = [data['Total day calls'].sum(),
         data['Total eve calls'].sum(),
         data['Total night calls'].sum()]

average = [minutes[i] / calls[i] for i in range(3)]

result = pd.DataFrame(
    [minutes, calls, average],
    index=['Число минут', 'Число звонков', 'Среднее время звонка'],
    columns=['День', 'Вечер', 'Ночь']
)
print(result)

print(data.groupby('Churn')['Total day charge'].mean())

print(data.groupby('State')['Total day charge'].mean().sort_values())

print(data.groupby('Area code').mean(numeric_only=True))

print(data.iloc[[100, 102, 104]][['State', 'Churn']])

df = pd.DataFrame({'A': [1, 2, 3, 4, 5],
                   'B': [6, 7, 8, 9, 10]})

df['C'] = df['A'] ** 2 + df['B'] ** 2
df['D'] = df[['A', 'B', 'C']].mean(axis=1)

print(df)
