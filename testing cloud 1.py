import pandas as pd

# 數據清洗的基本步驟（以Python pandas為例）


# 1. 讀取數據
df = pd.read_csv('your_data.csv')

# 2. 查看數據基本信息
print(df.info())
print(df.describe())
print(df.head())

# 3. 處理缺失值
# 刪除含有缺失值的行
df = df.dropna()
# 或用均值/中位數/眾數填充
# df['column_name'] = df['column_name'].fillna(df['column_name'].mean())

# 4. 處理重複數據
df = df.drop_duplicates()

# 5. 格式轉換（如日期、類型等）
# df['date_column'] = pd.to_datetime(df['date_column'])

# 6. 處理異常值（如用IQR方法）
Q1 = df.quantile(0.25)
Q3 = df.quantile(0.75)
IQR = Q3 - Q1
df = df[~((df < (Q1 - 1.5 * IQR)) | (df > (Q3 + 1.5 * IQR))).any(axis=1)]

# 7. 標準化/正規化（如有需要）
# from sklearn.preprocessing import StandardScaler
# scaler = StandardScaler()
# df[['col1', 'col2']] = scaler.fit_transform(df[['col1', 'col2']])

# 8. 保存清洗後的數據
df.to_csv('cleaned_data.csv', index=False)
