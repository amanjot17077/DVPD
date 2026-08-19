import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\Amanjot  Kaur\Downloads\archive (4).zip")

data = df[["datetime_utc", " _tempm"]]

data["datetime_utc"] = pd.to_datetime(data["datetime_utc"])

extreme_days = data[
    (data[" _tempm"] >= 40) |
    (data[" _tempm"] <= 5)
]


print("Extreme Temperature Days:")
print(extreme_days)

plt.figure(figsize=(12, 6))

plt.plot(
    data["datetime_utc"],
    data[" _tempm"],
    label="Temperature"
)

plt.scatter(
    extreme_days["datetime_utc"],
    extreme_days[" _tempm"],
    label="Extreme Days"
)

plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.title("Delhi Temperature Trend")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.show()

extreme_days.to_csv("extreme_days.csv", index=False)

print("Extreme-day list saved successfully.")
