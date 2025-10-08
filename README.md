Expense Tracker MCP Server

A simple, robust backend server for an Expense Tracker tool designed to integrate with the Claude Desktop application via the Model-Context Protocol (MCP). This server allows you to create and retrieve personal expense records from a PostgreSQL database using natural language commands within Claude.

✨ Features
Create Expenses: Add new expense records with a name, date, amount, and optional notes.

Retrieve Expenses: Fetch a complete list of all recorded expenses.

Persistent Storage: Uses a PostgreSQL database to securely store all your expense data.

Seamless Integration: Designed to be launched and managed directly by the Claude Desktop app for a smooth user experience.

🛠️ Tech Stack
Backend: Python

MCP Framework: fastmcp

Database ORM: SQLAlchemy

Database: PostgreSQL

Python Environment: uv

🚀 Getting Started
Follow these instructions to get the server up and running on your local machine.

Prerequisites
Python 3.10+

uv: A fast Python package installer and resolver. If you don't have it, install it with pip install uv.

A running PostgreSQL database instance.

1. Clone the Repository
Clone this project to your local machine:

git clone <your-repository-url>
cd expense-tracker-mcp-server

2. Create the Environment File
Create a file named .env in the root of the project directory. This file will hold your secret database credentials.

# .env

DB_HOST=localhost
DB_USER=your_postgres_username
DB_PASSWORD=your_secret_password
DB_NAME=postgres

Note: Replace the placeholder values with your actual PostgreSQL database credentials.

3. Create the requirements.txt File
Create a file named requirements.txt in the root of the project directory and add the following dependencies:

# requirements.txt

fastmcp
sqlalchemy
psycopg2-binary
python-dotenv

This file tells uv which packages your project needs to run.

⚙️ Claude Desktop Configuration
To allow the Claude Desktop app to launch and communicate with this server, you need to configure it. Open your Claude Desktop configuration file and add the following JSON object under mcpServers:

{
  "mcpServers": {
    "Expense Tracker": {
      "command": "uv",
      "args": [
        "run",
        "python",
        "C:\\path\\to\\your\\project\\main.py" 
      ],
      "cwd": "C:\\path\\to\\your\\project\\",
      "transport": "stdio"
    }
  }
}

Important: Replace C:\\path\\to\\your\\project\\ with the actual, full path to your project folder (e.g., C:\\Users\\Nitesh\\Desktop\\postgres\\).

▶️ Usage
Once configured, the Claude Desktop app will automatically start the server when you invoke the tool. You can then use the following functions:

create_expense(name, date, amount, note)

Example: "Create an expense for 'Coffee' on '2025-10-08' with an amount of 5.50 and a note 'Morning meeting'."

get_all_expenses()

Example: "Show me all my expenses."

📁 File Structure
.
├── db.py             # Contains SQLAlchemy models and database connection setup.
├── main.py           # The main MCP server application with tool definitions.
├── requirements.txt  # Lists all Python dependencies for the project.
└── .env              # Stores secret database credentials (not committed to git).

This README provides a comprehensive guide for setting up and using your expense tracker tool.