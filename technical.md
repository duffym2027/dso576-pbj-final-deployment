## Results from downloading files
| File | Format | Size |
|------|--------|------|
| PBJ_dailynursestaffing_CY2025Q1.csv | CSV | 234.70 MB |
| PBJ_dailynursestaffing_CY2026Q1.csv | CSV | 234.27 MB |
| PBJ_dailyNonnurseStaffing_CY2025Q1.csv | CSV | 354.03 MB |
| PBJ_dailyNonnurseStaffing_CY2026Q1.csv | CSV | 353.39 MB |
| PBJ_Daily_Nurse_Staffing_Data_Dictionary.pdf | PDF | 128 KB |
| PBJ_Daily_NonNurse_Staffing_Data_Dictionary.pdf | PDF | 198 KB |
| PBJ_PUF_Documentation_July_2023.pdf | PDF | 433 KB |

There are also four smaller sample CSV files in dataset_cms-pbj-staffing/sample/, around 4.9 MB each for nurse staffing and 9.6 MB each for non-nurse staffing.

## Packages and softwares we need: 
**1. PostgreSQL:** to access database and make changes regularly

**2. Supabase:** to share database without depending on one person's computer

**3. Core Python packages:** 
- pandas
- numpy
- matplotlib
- seaborn
- plotly
- ipykernel
- psycopg[binary]: connects Python to PostgreSQL/Supabase; use it for efficient CSV loading and SQL queries
- sqlalchemy: optional but useful for organized database connections and pandas SQL reads/writes
- python-dotenv: loads the Supabase connection URL/password from a local .env file, keeping secrets out of GitHub
- streamlit: your dashboard/app framework

Useful development additions:
- pytest: checks that loading and metric calculations work
- ruff:catches common Python mistakes and keeps code consistent

Install them per project with uv, rather than individually system-wide:

- run "uv init" once first, inside the team project folder
- uv add pandas numpy matplotlib seaborn plotly streamlit "psycopg[binary]" sqlalchemy python-dotenv ipykernel pytest ruff
- Then each teammate clones the repository and runs: "uv sync"

**4. Streamlit (optional):** to create simple interactive dashboard (uv add streamlit)

## Notes
- Each person should have at least 2 GB of free disk space for the CMS files
- Don’t use Excel for the full files because each has over 1 million rows
- Keep downloaded data out of GitHub—commit code, notes, and small outputs only
