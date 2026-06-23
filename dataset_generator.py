import pandas as pd
import numpy as np

np.random.seed(42)

n = 20000

customer_id = np.arange(100001,100001+n)

age=np.random.randint(18,66,n)

gender=np.random.choice(
    ['Male','Female'],
    n
)

marital=np.random.choice(
    ['Single','Married','Divorced'],
    n,
    p=[0.4,0.5,0.1]
)

education=np.random.choice(
    ['High School','Graduate','Post Graduate'],
    n,
    p=[0.3,0.5,0.2]
)

employment=np.random.choice(
    ['Salaried','Self Employed','Business','Unemployed'],
    n,
    p=[0.5,0.2,0.2,0.1]
)

income=np.random.randint(
    150000,
    2500000,
    n
)

credit=np.random.randint(
    300,
    901,
    n
)

loan=np.random.randint(
    50000,
    1500000,
    n
)

term=np.random.choice(
    [12,24,36,60],
    n
)

interest=np.round(
    np.random.uniform(7,18,n),
    2
)

existing=np.random.choice(
    ['Yes','No'],
    n,
    p=[0.3,0.7]
)

dti=np.round(
    np.random.uniform(0.1,0.8,n),
    2
)

late=np.random.randint(
    0,
    8,
    n
)

default=[]

for i in range(n):

    if (
        (credit[i]<550 and dti[i]>0.55)
        or
        late[i]>4
        or
        (income[i]<300000 and loan[i]>500000)
    ):

        default.append(1)

    else:

        default.append(0)


df=pd.DataFrame({

'Customer_ID':customer_id,
'Age':age,
'Gender':gender,
'Marital_Status':marital,
'Education':education,
'Employment_Type':employment,
'Annual_Income':income,
'Credit_Score':credit,
'Loan_Amount':loan,
'Loan_Term_Months':term,
'Interest_Rate':interest,
'Existing_Loan':existing,
'Debt_To_Income':dti,
'Late_Payments':late,
'Default_Status':default

})

df.to_csv(
    'dataset.csv',
    index=False
)

print(df.head())
print(df.shape)