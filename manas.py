import pandas as pd
url="https://raw.githubusercontent.com/Sainathmudigonda/Student-Result-Analysis/main/student_exam_scores.csv"
df=pd.read_csv(url)
print(df.head())
print(df.isnull)
print(df.describe())
print(df.info())
print(df.duplicated())
x=df[["hours_studied","sleep_hours","previous_scores"]]
y=df["exam_score"]
from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test=train_test_split(
x,y,test_size=0.2,random_state=42)
from sklearn.linear_model import LinearRegression
model=LinearRegression()
model.fit(x_train,y_train)
y_pred=model.predict(x_test)
hours=float(input("enter study hours:"))

sleep=float(input("enter sleep hours:"))

previous=float(input("enter previous score:"))
student=pd.DataFrame([{"hours_studied":hours,
"sleep_hours":sleep,
"previous_scores": previous,}])


result=model.predict(student)
print(result)
