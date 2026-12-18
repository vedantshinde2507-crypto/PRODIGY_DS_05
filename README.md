# PRODIGY_DS_05
Task 5 - Traffic Accident Data Analysis

### Objective

Analyze traffic accident data to identify patterns related to road conditions, weather, and time of day, and visualize accident hotspots and contributing factors.

### Dataset

US Accidents dataset (Kaggle): https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents

### Tools Used

* Python
* Pandas
* NumPy
* Matplotlib
* KaggleHub
* VS Code

### Steps Performed

1. Downloaded the dataset using KaggleHub.
2. Loaded a random 10% sample of the large file using Pandas.
3. Cleaned the data: fixed date and time values, removed rows with missing time or location, and removed duplicates.
4. Analyzed accidents by hour of day.
5. Analyzed accidents by weather condition.
6. Analyzed road features near accidents (crossing, junction, traffic signal, stop, railway, bump, roundabout).
7. Visualized accident hotspots on a map of the USA.
8. Compared accidents across cities and severity levels.

### Visualizations

* Bar chart: Accidents by Hour of Day
* Bar chart: Top 10 Weather Conditions
* Bar chart: Road Features Near Accidents
* Hexbin map: Accident Hotspots (USA)
* Bar chart: Top 10 Cities by Accidents
* Bar chart: Accident Severity

### Key Insights

* Accidents change clearly with the time of day, with peaks at certain hours.
* Weather conditions show which conditions are linked to the most accidents.
* Road features such as traffic signals, junctions and crossings are commonly found near accidents.
* Accident hotspots are concentrated in certain cities and regions of the USA.

### How to Run

pip install kagglehub pandas matplotlib numpy
python task5.py

### Files in Repository

* `task5.py` : Python source code
* `task5_output.png` : Generated visualizations
* `README.md` : Project documentation

### Learning Outcomes

* Data Cleaning
* Working with Large Datasets
* Time-Based Analysis
* Geospatial Visualization
* Python Data Analysis Libraries

**Data Science Intern at Prodigy InfoTech**
