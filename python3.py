import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("C:\\Users\\mohit\\Desktop\\vsm codes\\python\\student_data.csv")

print(df.head(10))

average_health = df.groupby("age")["health"].mean()

# average_health.plot(kind= "bar", color= "maroon")
plt.bar(average_health.index, average_health.values, color="red")
plt.title("Health average according to age")
plt.xlabel("Age of person")
plt.ylabel("health average")
plt.xticks(rotation=0)
plt.show()



