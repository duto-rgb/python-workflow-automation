# Python Workflow Automation

Demo project with two small command-line tools for repetitive file and data chores. All sample data is made up.

## Problem
Messy spreadsheets and cluttered folders take time to fix by hand, and manual fixes are easy to get wrong.

## Tools
| Script | What it does |
|---|---|
| `clean_csv.py` | Trims spaces, tidies headers, drops empty and duplicate rows |
| `organize_files.py` | Sorts files into folders by extension, with a preview first and no overwriting |

## Run it
Needs Python 3.8+. No extra packages for the scripts.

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

## Skills shown
Python, automated testing, CI with GitHub Actions, safe handling of user files.
