import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("C:\\Users\\mohit\\Desktop\\vsm codes\\python\\student_data.csv")
print(df.head())
support_effect = df.groupby("schoolsup")["failures"].mean()


plt.figure(figsize=(8,5))

sns.set_style("whitegrid")
sns.barplot(x="schoolsup", y="failures", data=df, ci=None, palette=["pink"])
plt.title("Seaborn: School support VS failures")
plt.xlabel("School support (yes/no)")
plt.ylabel("Average Failures")
plt.xticks(rotation=0)
plt.show()