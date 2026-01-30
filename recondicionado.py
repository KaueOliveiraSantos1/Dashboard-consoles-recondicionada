import pandas as pd
df = pd.read_excel('vgchartz-2024.xlsx')
print(df.head(10))
df.fillna(0, inplace=True)
print(df.isnull().sum())
colunas_vendas = ['total_sales', 'na_sales', 'jp_sales', 'pal_sales', 'other_sales']
df[colunas_vendas] = df[colunas_vendas].fillna(0)
media_notas = df['critic_score'].mean()
df['critic_score'] = df['critic_score'].fillna(media_notas)
df['publisher'] = df['publisher'].fillna('Unknown')
df['developer'] = df['developer'].fillna('Unknown')
print(df.head(10))
df.to_csv('vgchartz_limpo.csv', index=False)