# IT Support Ticket Log Analyzer

## Project Overview
This project is a Python-based tool that analyzes IT support ticket logs and generates summary reports.  
It simulates real-world IT support and application support workflows using CSV-based ticket data.

The script reads ticket logs, performs basic analysis, and outputs business-readable CSV files that can be used for reporting and operational review.

---

## Purpose
- Identify common IT support issues
- Analyze ticket workload by priority
- Calculate average resolution time for resolved tickets
- Practice pandas-based data analysis in an IT operations context

---

## Project Structure
Project2-IT-Ticket-Analyzer/
│
├── data/
│ └── ticket_logs.csv
│
├── src/
│ └── analyze_tickets.py
│
├── output/
│ ├── issue_summary.csv
│ ├── priority_summary.csv
│ └── resolution_time_summary.csv
│
└── README.md

---

## Input Data Description
The input file `ticket_logs.csv` contains sample IT support ticket records with the following columns:

- `ticket_id` – Unique ticket identifier  
- `issue_type` – Type of issue (Login, Network, Application, etc.)  
- `priority` – Ticket priority (High, Medium, Low)  
- `status` – Ticket status (Open or Resolved)  
- `created_date` – Ticket creation date  
- `resolved_date` – Ticket resolution date (empty for open tickets)  
- `assigned_team` – Team responsible for handling the ticket  

⚠️ All data used in this project is mock data created for learning purposes only.

---

## Analysis Performed

### 1. Issue Type Summary
- Counts the number of tickets per issue type
- Helps identify frequently occurring IT support problems

### 2. Priority Summary
- Counts tickets by priority level
- Priority is ordered as **High → Medium → Low** for business readability

### 3. Resolution Time Analysis
- Calculates resolution time (in days) for resolved tickets only
- Computes the average resolution time per issue type
- Open tickets are excluded from resolution time calculations

---

## Tools and Technologies Used
- Python 3
- pandas
- CSV-based data processing

---

## Output Files
The script generates the following CSV reports in the `output/` directory:

- `issue_summary.csv` – Ticket count by issue type  
- `priority_summary.csv` – Ticket count by priority  
- `resolution_time_summary.csv` – Average resolution time per issue type  

---

## How to Run
From the project root directory, run:

```bash
python src/analyze_tickets.py
