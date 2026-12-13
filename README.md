# Python Workflow Automation

[![tests](https://github.com/duto-rgb/python-workflow-automation/actions/workflows/tests.yml/badge.svg)](https://github.com/duto-rgb/python-workflow-automation/actions/workflows/tests.yml) ![Python 3.8+](https://img.shields.io/badge/Python_3.8+-3776ab)

Two small command-line tools for chores that are dull to do by hand: cleaning a messy CSV and tidying a cluttered folder. This is a demo project and the sample data is made up.

## Before and after

Input (`sample_data/messy_contacts.csv`):
```
 Full Name ,City , Signup Date
  Jane   Doe ,Nairobi,2025-01-04
Jane Doe,Nairobi,2025-01-04
,,
John  Sample , Kisumu ,2025-02-11
```

Output:
```
full_name,city,signup_date
Jane Doe,Nairobi,2025-01-04
John Sample,Kisumu,2025-02-11
```

## Tools
| Script | What it does | Safety net |
|---|---|---|
| `clean_csv.py` | Trims spaces, tidies headers, drops empty and duplicate rows | Won't write over its own input |
| `organize_files.py` | Sorts files into folders by extension | Previews first, never overwrites |

## Run it
The scripts need no extra packages.

```bash
python clean_csv.py sample_data/messy_contacts.csv sample_data/clean_contacts.csv
python organize_files.py path/to/folder           # preview
python organize_files.py path/to/folder --apply   # move files
```

## Test it
```bash
pip install pytest
python -m pytest -v
```

## Known issues
Open bugs are written up in the [QA testing portfolio](https://github.com/duto-rgb/qa-testing-portfolio).
