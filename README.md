# Monthly Sales Report Automation

An automated monthly sales report for a small online store.
Python analyzes the sales data, an AI model writes a short summary
in Arabic, and n8n emails it on a schedule.

## What it does
1. Reads order data (CSV) and cleans it with pandas.
2. Calculates total sales, profit, order count, top categories,
   best day, and monthly change.
3. Saves the results to `report.json` and generates charts.
4. An n8n workflow sends the results to Gemini, which writes a
   short summary in simple Egyptian Arabic.
5. The summary is emailed automatically on the 1st of every month.

## Tech stack
Python (pandas, matplotlib), n8n, Google Gemini API, Gmail

## Files
- `analysis.py`: data cleaning, analysis, JSON and charts
- `report.json`: output used by the n8n workflow
- `prompt.txt`: the exact prompt used in the n8n workflow
- `Monthly_Sales_Report_Workflow.json`: exported n8n workflow
- `monthly_sales.png`, `top_categories.png`: sample charts

## How to run
1. Put your sales CSV (`;` separated) in the project folder and
   name it `sales_data.csv`.
2. Run `python analysis.py`.
3. Import the workflow JSON into n8n and add your own credentials.

## Notes
- The dataset is a public sample from Kaggle, not real store data.
- The monthly comparison skips an incomplete last month.
- I reviewed the AI output and improved the prompt after it invented
  a currency and called a monthly change "weekly".

## Planned improvements
- True weekly analysis (last 7 days vs previous 7 days)
- Read data from Google Sheets instead of a static file
- Attach the charts to the email

## Author
Salma Swelam
