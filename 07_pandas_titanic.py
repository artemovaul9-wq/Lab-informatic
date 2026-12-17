import pandas as pd
import seaborn as sns

tit = sns.load_dataset('titanic')

task1 = tit.groupby('pclass')['age'].mean()
print(task1)

rolling_sum = tit['fare'].rolling(5).sum()
print(rolling_sum)
print(rolling_sum.max())

tit['date'] = pd.to_datetime(pd.date_range('1912-04-10', periods=len(tit), freq='min'))
print(tit[['date']])

contains_t = tit['embark_town'].str.contains('t', case=False, na=False)
print(contains_t.sum())

men_first_class = tit.query("sex == 'male' and pclass == 1")
print(len(men_first_class))

alone_men_survived = tit.query("sex == 'male' and alone == True and survived == 1")
print(len(alone_men_survived))

tit['alone'] = tit['alone'].astype(int)
print(tit['alone'])

print(tit.isna().sum())
print(tit.isna().any(axis=1).sum())

tit['age'] = tit['age'].fillna(tit['age'].mean())
print(tit['age'])

tit['fare'] = tit['fare'].interpolate()
print(tit['fare'])

print(tit.groupby('sex')['survived'].mean())
print(tit.groupby('pclass')['survived'].mean())
print(tit.groupby('who')['survived'].mean())
print(tit.groupby('alone')['survived'].mean())
