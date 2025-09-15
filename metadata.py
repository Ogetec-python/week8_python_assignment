import pandas as pd

df = pd.read_csv('metadata.csv', low_memory=False)
print(df.shape)
print(df.info())
print(df.isnull().sum())
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year
df['abstract_word_count'] = df['abstract'].fillna('').apply(lambda x: len(x.split()))

