import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import glob
import os

import kagglehub

# Download the dataset from Kaggle (first run only, ~3 GB, then it is cached)
path = kagglehub.dataset_download("sobhanmoosavi/us-accidents")
print("Path to dataset files:", path)
FILE_PATH = glob.glob(os.path.join(path, "*.csv"))[0]
SAMPLE_FRAC = 0.1   # the full file is ~3 GB, so a random 10% sample is used

# 1. Load data (only the columns needed, random sample to save memory)
cols = ["Severity", "Start_Time", "Start_Lat", "Start_Lng", "City", "State",
        "Weather_Condition", "Visibility(mi)", "Sunrise_Sunset",
        "Crossing", "Junction", "Traffic_Signal", "Stop", "Railway",
        "Bump", "Roundabout"]
df = pd.read_csv(FILE_PATH, usecols=cols,
                 skiprows=lambda i: i > 0 and np.random.RandomState(i).rand() > SAMPLE_FRAC)
print("Rows loaded:", len(df))

# 2. Clean data
df["Start_Time"] = pd.to_datetime(df["Start_Time"], format="mixed", errors="coerce")
df = df.dropna(subset=["Start_Time", "Start_Lat", "Start_Lng"])
df["Hour"] = df["Start_Time"].dt.hour
df["Weather_Condition"] = df["Weather_Condition"].fillna("Unknown")
df = df.drop_duplicates()
print("Rows after cleaning:", len(df))

# 3. Analysis
by_hour = df["Hour"].value_counts().sort_index()
weather = df["Weather_Condition"].value_counts().drop("Unknown", errors="ignore").head(10)
top_cities = df["City"].value_counts().head(10)
severity = df["Severity"].value_counts().sort_index()

road_cols = ["Crossing", "Junction", "Traffic_Signal", "Stop", "Railway", "Bump", "Roundabout"]
road = df[road_cols].mean().sort_values() * 100        # % of accidents near each feature

print("\nPeak hour          :", by_hour.idxmax(), "h")
print("Top weather        :", weather.index[0])
print("Top city           :", top_cities.index[0])
print("Most common severity:", severity.idxmax())

# 4. Output: one image with all charts
fig, axes = plt.subplots(2, 3, figsize=(20, 11))

axes[0, 0].bar(by_hour.index, by_hour.values, color="#1f77b4")
axes[0, 0].set_title("Accidents by Hour of Day")
axes[0, 0].set_xlabel("Hour")
axes[0, 0].set_ylabel("Number of accidents")
axes[0, 0].set_xticks(range(0, 24, 2))

axes[0, 1].barh(weather.index[::-1], weather.values[::-1], color="#ff7f0e")
axes[0, 1].set_title("Top 10 Weather Conditions")
axes[0, 1].set_xlabel("Number of accidents")

axes[0, 2].barh(road.index, road.values, color="#2ca02c")
axes[0, 2].set_title("Road Features Near Accidents")
axes[0, 2].set_xlabel("% of accidents")

hb = axes[1, 0].hexbin(df["Start_Lng"], df["Start_Lat"], gridsize=80,
                       bins="log", cmap="inferno", mincnt=1)
axes[1, 0].set_xlim(-125, -66)
axes[1, 0].set_ylim(24, 50)
axes[1, 0].set_title("Accident Hotspots (USA)")
axes[1, 0].set_xlabel("Longitude")
axes[1, 0].set_ylabel("Latitude")
fig.colorbar(hb, ax=axes[1, 0], label="log10(accidents)")

axes[1, 1].barh(top_cities.index[::-1], top_cities.values[::-1], color="#d62728")
axes[1, 1].set_title("Top 10 Cities by Accidents")
axes[1, 1].set_xlabel("Number of accidents")

axes[1, 2].bar(severity.index.astype(str), severity.values, color="#9467bd")
axes[1, 2].set_title("Accident Severity (1 = least, 4 = most)")
axes[1, 2].set_xlabel("Severity")
axes[1, 2].set_ylabel("Number of accidents")

fig.suptitle("US Traffic Accidents: Patterns by Time, Weather, Road Conditions and Location",
             fontsize=18)
plt.tight_layout(rect=[0, 0, 1, 0.97])
plt.savefig("task5_output.png", dpi=130)
plt.show()
