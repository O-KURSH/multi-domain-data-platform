# Multi-Domain Data Platform

A Streamlit dashboard for exploring IT support tickets and security incidents. I built it as part of my BSc Information Technology degree at Middlesex University.

The dashboard reads from a bundled SQLite database. You can compare incident severity, check the support backlog and filter tickets by status and priority without an API key.

## Sample dashboard

| View | What to check | Sample result |
| --- | --- | ---: |
| Dashboard | Total incidents | 115 |
| Dashboard | Open incidents | 22 |
| Dashboard | High or critical incidents | 31 |
| IT Operations | All tickets | 150 |
| IT Operations | Open tickets | 26 |
| IT Operations | Tickets in progress | 22 |

## Run locally

Use Git and Python 3.13. The dashboard was tested with Streamlit 1.52.1. Run these commands from a terminal.

~~~sh
git clone https://github.com/O-KURSH/multi-domain-data-platform.git
cd multi-domain-data-platform
python -m venv .venv
~~~

On macOS or Linux, use `python3` if your system has no `python` command.

**Windows PowerShell**

~~~powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run multi_domain_platform/app/ui/Home.py
~~~

**macOS or Linux**

~~~sh
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run multi_domain_platform/app/ui/Home.py
~~~

Open the local URL printed by Streamlit. The [sample database](multi_domain_platform/data) is included, so you can skip importing the CSV files.

## Walkthrough · review the open ticket queue

1. Select **Register** and create a temporary account with a made-up password. Switch to **Login** and sign in within the same browser session.
2. On **Dashboard**, compare the incident charts with the ticket count. The 22 open incidents and 26 open support tickets belong to separate queues.
3. Open **IT Operations** in the sidebar. Leave **Priority** set to **All** and change **Status** from **All** to **Open**. The filtered total should drop from 150 to 26.
4. Select **Critical** under **Priority** to narrow the queue further. Review the matching rows in **Ticket List (Filtered)**. Reset both filters to **All** to restore the full list.

## Optional AI features

- **IT Operations** can send a sample of filtered tickets to OpenAI for triage. It reads `OPENAI_API_KEY` from Streamlit secrets. For local use, add the key to `.streamlit/secrets.toml` in the repository root.
- **AI Assistant** uses the OpenAI client directly. Set the `OPENAI_API_KEY` environment variable before starting Streamlit if you want to open this page.

Keep credentials out of Git. Use sample data only. API requests may incur charges.

## How it works

| Component | Responsibility |
| --- | --- |
| [Streamlit interface](multi_domain_platform/app/ui) | Registration, login and page navigation |
| [Dashboard pages](multi_domain_platform/app/ui/pages) | Incident summaries, ticket filters, charts and AI tools |
| [Data access](multi_domain_platform/app/data) | SQLite connections, table definitions and incident queries |
| [User service](multi_domain_platform/app/services/user_service.py) | Separate SQLite account service with bcrypt password hashing |

**Demo limitation** — Streamlit stores bcrypt password hashes for the current session only. The dashboard user count comes from the separate SQLite users table. Reloading the browser can clear the account. Use this project locally with disposable credentials.
