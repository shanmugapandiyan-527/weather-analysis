import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"./weather_data_100_rows (1).csv")
print(df)


print(df.info())
print(df.describe())

print("Average temperature",df["Temperature"].mean())
print("Maximum Temperature:", df["Temperature"].max())
print("Minimum Temperature:", df["Temperature"].min())

print("Average Humidity:", df["Humidity"].mean())
print("Total Rainfall:", df["Rainfall"].sum())

plt.plot(df["Date"], df["Temperature"])

plt.xlabel=("Date")
plt.ylabel=("Temperature (°C)")
plt.title("-- Daily Temperature --")

plt.xticks(rotation=180)
plt.show()

print(df.to_string)

