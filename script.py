import pandas as pd
import matplotlib.pyplot as plt

# Load file
file_path = "call log2.xlsx"
df = pd.read_excel(file_path)

# -------------------------------
# 1. Data Preprocessing
# -------------------------------
# Normalize column names
df.columns = df.columns.str.strip().str.lower()

# Convert date & time if present
if 'date' in df.columns and 'time' in df.columns:
    df['datetime'] = pd.to_datetime(df['date'].astype(str) + ' ' + df['time'].astype(str), errors='coerce')
elif 'datetime' in df.columns:
    df['datetime'] = pd.to_datetime(df['datetime'], errors='coerce')

# Extract hour
df['hour'] = df['datetime'].dt.hour

# -------------------------------
# 2. Active Hours Analysis
# -------------------------------
active_hours = df['hour'].value_counts().sort_index()
print("\nActive Hours:\n", active_hours)

# -------------------------------
# 3. Frequently Called Numbers
# -------------------------------
if 'number' in df.columns:
    frequent_numbers = df['number'].value_counts().head(10)
    print("\nTop 10 Frequently Called Numbers:\n", frequent_numbers)

# -------------------------------
# 4. Location Analysis
# -------------------------------
if 'location' in df.columns:
    location_counts = df['location'].value_counts()
    print("\nLocation Frequency:\n", location_counts)
else:
    print("\nNo location column found.")

# -------------------------------
# 5. Suspicious Activity Detection
# -------------------------------
suspicious = pd.DataFrame()

# Rule 1: Calls at odd hours (midnight - 5 AM)
suspicious_hours = df[(df['hour'] >= 0) & (df['hour'] <= 5)]

# Rule 2: Very short duration calls (< 10 sec)
if 'duration(sec)' in df.columns:
    suspicious_short = df[df['duration(sec)'] < 10]
else:
    suspicious_short = pd.DataFrame()

# Combine suspicious data
suspicious = pd.concat([suspicious_hours, suspicious_short]).drop_duplicates()

print("\nSuspicious Activities:\n", suspicious)

# -------------------------------
# 6. Graph - Active Hours
# -------------------------------
plt.figure()
active_hours.plot(kind='bar')
plt.title("Call Activity by Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Number of Calls")

graph_filename = "active_hours.png"
plt.savefig(graph_filename)
plt.close()

print(f"\nGraph saved as: {graph_filename}")

# -------------------------------
# 7. Save Report
# -------------------------------
with pd.ExcelWriter("analysis_output.xlsx") as writer:
    active_hours.to_excel(writer, sheet_name="Active Hours")
    if 'number' in df.columns:
        frequent_numbers.to_excel(writer, sheet_name="Frequent Numbers")
    if 'location' in df.columns:
        location_counts.to_excel(writer, sheet_name="Locations")
    suspicious.to_excel(writer, sheet_name="Suspicious Activities")

print("\nAnalysis saved to analysis_output.xlsx")