# Strange Foods

A desktop food ordering and management application with user and admin workflows.

## Overview

Strange Foods is a CustomTkinter app for browsing food items, placing orders, and managing food records through database-backed admin features. The project includes image assets, a database schema, and product photos for the UI.

## Key Features

- User and admin login flows
- Food item browsing and ordering
- Product image handling
- Database helper module
- Local SQL schema
- Desktop UI assets

## Tech Stack

- Python
- CustomTkinter
- Tkinter
- Pillow
- Database/SQL assets

## Project Structure

```text
.
|-- Strange Foods.py           # Main desktop app
|-- database.py                # Database helpers
|-- data/
|   |-- Database/              # SQL schema
|   `-- Pictures/              # UI assets
`-- food/                      # Food item images
```

## Getting Started

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python "Strange Foods.py"
```

## GitHub Notes

Do not commit generated archives, real customer/order data, or temporary runner files.
