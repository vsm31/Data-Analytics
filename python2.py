import pandas as pd
import matplotlib.pyplot as plt  

path = "C:\\Users\\mohit\\Desktop\\vsm codes\\python\\students_dataset.csv"
df = pd.read_csv(path)

avg_marks = df.groupby("City")["Marks"].mean()

avg_marks.plot(kind="bar",color="blue")
plt.title("Average Makrs by City")
plt.xlabel("City")
plt.ylabel("Average Marks")
plt.show()

city_counts = df["City"].value_counts()

city_counts.plot(kind="pie",autopct = "%1.1f%%",startangle=90)
plt.ylabel("")
plt.tight_layout()
plt.show()

plt.hist(df["Marks"],bins = 5,
color = "green",edgecolor="black")

plt.title("Distribution of Marks")
plt.xlabel("Marks Range")
plt.ylabel("Number of Students")

plt.tight_layout()
plt.show()