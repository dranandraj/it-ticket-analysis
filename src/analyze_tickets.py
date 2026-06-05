import pandas as pd

# Load ticket log data from CSV file
# This file contains sample IT support tickets with dates, priority, and status
df = pd.read_csv("data/ticket_logs.csv")

# Create a summary of total tickets per issue type
# Helps identify the most common support issues
issue_summary_df = df.groupby("issue_type").size().reset_index(name="ticket_count")

# Define a business-friendly priority order instead of default alphabetical sorting
# This makes reports easier to read (High → Medium → Low)
priority_order = ["High", "Medium", "Low"]

# Convert the priority column to a categorical type with an explicit order
# This ensures pandas respects the business priority sequence during grouping
df["priority"] = pd.Categorical(df["priority"], categories=priority_order, ordered=True)

# Summarize ticket volume by priority to understand workload severity
# observed=True is used to keep grouping behavior explicit and future-proof
priority_summary_df = (df.groupby("priority", observed=True).size().reset_index(name="ticket_count"))

# Convert date columns from string to datetime format
# errors='coerce' ensures invalid or missing dates do not crash the script
df['created_date'] = pd.to_datetime(df['created_date'], errors='coerce')
df['resolved_date'] = pd.to_datetime(df['resolved_date'], errors='coerce')

# Filter only resolved tickets and create a copy to avoid pandas warnings
# Open tickets are excluded from resolution time calculation
resolved_df = df[df["status"] == "Resolved"].copy()

# Calculate resolution time in days for resolved tickets
# Using day-level resolution for simple and readable reporting
resolved_df["resolution_days"] = (resolved_df['resolved_date'] - resolved_df['created_date']).dt.days

# Calculate average resolution time per issue type
# .mean() calculates the average number of days
# .round(2) limits the result to 2 decimal places for clean output
resolution_time_df = resolved_df.groupby("issue_type")["resolution_days"].mean().round(2).reset_index(name="average_resolution_days")

# Export all summary results to CSV files for reporting
issue_summary_df.to_csv("output/issue_summary.csv", index=False)
priority_summary_df.to_csv("output/priority_summary.csv", index=False)
resolution_time_df.to_csv("output/resolution_time_summary.csv", index=False)

# Indicate successful completion of the analysis
print("Ticket analysis completed and summaries saved.")