import pandas as pd
import pickle
# diabetes.csv faylını oxuyuruq
df = pd.read_csv('diabetes.csv')

# Datasetin sətir və sütun sayına baxırıq
df.shape

# İlk 5 sətri göstəririk
df.head()

# Bu sütunlarda 0 dəyərləri düzgün olmadığı üçün median ilə əvəz edirik
list = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']

for i in list:
    # Hər sütunda 0 olan dəyərləri median ilə dəyişirik
    df[i] = df[i].replace(0, df[i].median())

# Outcome sütununu çıxarıb giriş məlumatlarını (X) yaradırıq
x = df.drop('Outcome', axis=1)

# Outcome sütununu çıxış dəyişəni (y) kimi götürürük
y = df['Outcome']

from sklearn.model_selection import train_test_split

# Məlumatı train və test hissələrinə bölürük
x_train, x_test, y_train, y_test = train_test_split(
    x, y,
    test_size=0.2,      # 20% test üçün ayrılır
    random_state=42     # Eyni nəticə almaq üçün sabit random dəyər
)

from sklearn.linear_model import LogisticRegression

# Logistic Regression modelini yaradırıq
lr = LogisticRegression()

# Modeli train datada öyrədirik
model = lr.fit(x_train, y_train)

# Test məlumatlarında modelin accuracy nəticəsini hesablayırıq
model.score(x_test, y_test)
 
pickle.dump(model,open('model.pkl','wb'))