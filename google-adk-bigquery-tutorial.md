# Google ADK Setup and BigQuery Integration Tutorial

## Table of Contents
1. [Introduction](#introduction)
2. [Prerequisites](#prerequisites)
3. [Installing Google ADK](#installing-google-adk)
4. [Setting Up GCP and BigQuery](#setting-up-gcp-and-bigquery)
5. [Creating Your First ADK Agent](#creating-your-first-adk-agent)
6. [Connecting ADK to BigQuery](#connecting-adk-to-bigquery)
7. [Example: Querying BigQuery Data](#example-querying-bigquery-data)
8. [Best Practices](#best-practices)
9. [Troubleshooting](#troubleshooting)

## Introduction

Google's **Agent Development Kit (ADK)** is a framework for building AI agents that can interact with various services, including Google Cloud Platform (GCP) services like BigQuery. This tutorial will guide you through setting up ADK and connecting it to a BigQuery table.

## Prerequisites

Before you begin, ensure you have:

- **Python 3.8+** installed on your system
- A **Google Cloud Platform (GCP) account** with billing enabled
- A **GCP project** with BigQuery API enabled
- Basic knowledge of Python and SQL

## Installing Google ADK

### Step 1: Create a Virtual Environment

It's recommended to use a virtual environment to manage dependencies:

**On macOS/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**On Windows (CMD):**
```bash
python3 -m venv .venv
.venv\Scripts\activate.bat
```

**On Windows (PowerShell):**
```bash
python3 -m venv .venv
.venv\Scripts\Activate.ps1
```

### Step 2: Install ADK Package

With your virtual environment activated, install the ADK package:

```bash
pip install google-adk
```

### Step 3: Verify Installation

Verify that ADK is installed correctly:

```bash
pip show google-adk
```

You should see the package information including version and location.

### Step 4: Install Additional Dependencies

You'll also need the Google Cloud BigQuery library:

```bash
pip install google-cloud-bigquery
```

## Setting Up GCP and BigQuery

### Step 1: Enable BigQuery API

1. Go to the [Google Cloud Console](https://console.cloud.google.com/)
2. Select your project (or create a new one)
3. Navigate to **APIs & Services** > **Library**
4. Search for "BigQuery API" and click **Enable**

### Step 2: Create a Service Account

1. Navigate to **IAM & Admin** > **Service Accounts**
2. Click **Create Service Account**
3. Fill in the details:
   - **Service account name**: e.g., `adk-bigquery-service`
   - **Description**: Service account for ADK BigQuery integration
4. Click **Create and Continue**

### Step 3: Grant Permissions

Assign the following roles to your service account:
- **BigQuery Data Viewer** (to read data)
- **BigQuery Job User** (to run queries)
- **BigQuery Data Editor** (if you need to write data)

### Step 4: Create and Download JSON Key

1. In the service account details page, go to the **Keys** tab
2. Click **Add Key** > **Create new key**
3. Select **JSON** format
4. Click **Create** - the JSON key file will be downloaded
5. **Important**: Store this file securely and never commit it to version control

### Step 5: Set Up Authentication

Set the `GOOGLE_APPLICATION_CREDENTIALS` environment variable to point to your service account key:

**On macOS/Linux:**
```bash
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/your/service-account-key.json"
```

**On Windows (CMD):**
```cmd
set GOOGLE_APPLICATION_CREDENTIALS=C:\path\to\your\service-account-key.json
```

**On Windows (PowerShell):**
```powershell
$env:GOOGLE_APPLICATION_CREDENTIALS="C:\path\to\your\service-account-key.json"
```

To make this permanent, add it to your shell configuration file (`.bashrc`, `.zshrc`, etc.) or environment variables.

## Creating Your First ADK Agent

### Step 1: Create Project Structure

Create a project directory structure:

```
adk-bigquery-project/
├── __init__.py
├── agent.py
├── .env
├── requirements.txt
└── README.md
```

### Step 2: Create requirements.txt

```txt
google-adk
google-cloud-bigquery
python-dotenv
```

### Step 3: Basic Agent Setup

Create a basic `agent.py` file:

```python
from google.adk import Agent
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize the agent
agent = Agent(
    name="BigQueryAgent",
    description="An agent that can query and analyze data from BigQuery tables"
)

# Agent is ready to use
print(f"Agent '{agent.name}' initialized successfully!")
```

## Connecting ADK to BigQuery

### Method 1: Using Google Cloud BigQuery Library Directly

Create a BigQuery connection utility:

```python
from google.cloud import bigquery
from google.adk import Agent
import os

class BigQueryTool:
    """Tool for interacting with BigQuery"""
    
    def __init__(self, project_id=None):
        """
        Initialize BigQuery client
        
        Args:
            project_id: Your GCP project ID (optional, will use default if not provided)
        """
        self.client = bigquery.Client(project=project_id)
        self.project_id = project_id or self.client.project
    
    def execute_query(self, query: str) -> list:
        """
        Execute a SQL query on BigQuery
        
        Args:
            query: SQL query string
            
        Returns:
            List of rows as dictionaries
        """
        query_job = self.client.query(query)
        results = query_job.result()
        
        # Convert results to list of dictionaries
        rows = []
        for row in results:
            rows.append(dict(row))
        
        return rows
    
    def list_datasets(self) -> list:
        """List all datasets in the project"""
        datasets = list(self.client.list_datasets())
        return [dataset.dataset_id for dataset in datasets]
    
    def list_tables(self, dataset_id: str) -> list:
        """
        List all tables in a dataset
        
        Args:
            dataset_id: The dataset ID
            
        Returns:
            List of table IDs
        """
        dataset_ref = self.client.dataset(dataset_id)
        tables = list(self.client.list_tables(dataset_ref))
        return [table.table_id for table in tables]
    
    def get_table_schema(self, dataset_id: str, table_id: str) -> dict:
        """
        Get the schema of a table
        
        Args:
            dataset_id: The dataset ID
            table_id: The table ID
            
        Returns:
            Dictionary with schema information
        """
        table_ref = self.client.dataset(dataset_id).table(table_id)
        table = self.client.get_table(table_ref)
        
        schema_info = {
            'table_id': table.table_id,
            'dataset_id': table.dataset_id,
            'num_rows': table.num_rows,
            'num_bytes': table.num_bytes,
            'schema': [
                {
                    'name': field.name,
                    'type': field.field_type,
                    'mode': field.mode
                }
                for field in table.schema
            ]
        }
        
        return schema_info
```

### Method 2: Complete Agent Example

Here's a complete example of an ADK agent connected to BigQuery:

```python
from google.adk import Agent
from google.cloud import bigquery
from typing import List, Dict, Any
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize BigQuery client
PROJECT_ID = os.getenv('GCP_PROJECT_ID', 'your-project-id')
bq_client = bigquery.Client(project=PROJECT_ID)

def query_bigquery(query: str) -> List[Dict[str, Any]]:
    """
    Execute a query on BigQuery and return results
    
    Args:
        query: SQL query string
        
    Returns:
        List of dictionaries representing rows
    """
    try:
        query_job = bq_client.query(query)
        results = query_job.result()
        
        # Convert to list of dictionaries
        rows = []
        for row in results:
            rows.append(dict(row))
        
        return rows
    except Exception as e:
        return [{"error": str(e)}]

def list_bigquery_tables(dataset_id: str) -> List[str]:
    """
    List all tables in a BigQuery dataset
    
    Args:
        dataset_id: The dataset ID
        
    Returns:
        List of table names
    """
    try:
        dataset_ref = bq_client.dataset(dataset_id)
        tables = list(bq_client.list_tables(dataset_ref))
        return [table.table_id for table in tables]
    except Exception as e:
        return [f"Error: {str(e)}"]

# Create the agent with tools
agent = Agent(
    name="BigQueryAgent",
    description="An AI agent that can query BigQuery tables and analyze data",
    tools=[query_bigquery, list_bigquery_tables]
)

# Example usage
if __name__ == "__main__":
    print(f"Agent '{agent.name}' initialized successfully!")
    
    # Example: List tables in a dataset
    # dataset_id = "your_dataset_id"
    # tables = list_bigquery_tables(dataset_id)
    # print(f"Tables in {dataset_id}: {tables}")
```

## Example: Querying BigQuery Data

### Example 1: Simple SELECT Query

```python
from google.adk import Agent
from google.cloud import bigquery

# Initialize
bq_client = bigquery.Client(project='your-project-id')

# Define query function
def get_sample_data(dataset_id: str, table_id: str, limit: int = 10):
    """Get sample data from a BigQuery table"""
    query = f"""
    SELECT *
    FROM `{dataset_id}.{table_id}`
    LIMIT {limit}
    """
    
    query_job = bq_client.query(query)
    results = query_job.result()
    
    return [dict(row) for row in results]

# Use with agent
agent = Agent(
    name="DataAnalyzer",
    tools=[get_sample_data]
)
```

### Example 2: Aggregation Query

```python
def analyze_sales_by_region():
    """Analyze sales data by region"""
    query = """
    SELECT 
        region,
        COUNT(*) as total_orders,
        SUM(amount) as total_revenue,
        AVG(amount) as avg_order_value
    FROM `your_project.your_dataset.sales_table`
    GROUP BY region
    ORDER BY total_revenue DESC
    """
    
    query_job = bq_client.query(query)
    results = query_job.result()
    
    return [dict(row) for row in results]
```

### Example 3: Parameterized Query Function

```python
def query_table_with_params(
    dataset_id: str,
    table_id: str,
    filters: Dict[str, Any] = None,
    limit: int = 100
):
    """
    Query a table with dynamic filters
    
    Args:
        dataset_id: Dataset name
        table_id: Table name
        filters: Dictionary of column: value pairs to filter
        limit: Maximum number of rows to return
    """
    query = f"SELECT * FROM `{dataset_id}.{table_id}`"
    
    # Add WHERE clause if filters are provided
    if filters:
        conditions = []
        for key, value in filters.items():
            if isinstance(value, str):
                conditions.append(f"{key} = '{value}'")
            else:
                conditions.append(f"{key} = {value}")
        query += " WHERE " + " AND ".join(conditions)
    
    query += f" LIMIT {limit}"
    
    query_job = bq_client.query(query)
    results = query_job.result()
    
    return [dict(row) for row in results]
```

### Complete Working Example

```python
#!/usr/bin/env python3
"""
Complete example of ADK agent with BigQuery integration
"""

from google.adk import Agent
from google.cloud import bigquery
from dotenv import load_dotenv
import os

load_dotenv()

# Configuration
PROJECT_ID = os.getenv('GCP_PROJECT_ID')
DATASET_ID = os.getenv('BIGQUERY_DATASET_ID', 'your_dataset')
TABLE_ID = os.getenv('BIGQUERY_TABLE_ID', 'your_table')

# Initialize BigQuery client
bq_client = bigquery.Client(project=PROJECT_ID)

def query_bigquery(sql_query: str):
    """Execute SQL query on BigQuery"""
    try:
        query_job = bq_client.query(sql_query)
        results = query_job.result()
        return [dict(row) for row in results]
    except Exception as e:
        return {"error": str(e)}

def get_table_info(dataset_id: str, table_id: str):
    """Get information about a BigQuery table"""
    try:
        table_ref = bq_client.dataset(dataset_id).table(table_id)
        table = bq_client.get_table(table_ref)
        
        return {
            "table_id": table.table_id,
            "dataset_id": table.dataset_id,
            "num_rows": table.num_rows,
            "num_bytes": table.num_bytes,
            "created": str(table.created),
            "schema": [{"name": f.name, "type": f.field_type} for f in table.schema]
        }
    except Exception as e:
        return {"error": str(e)}

# Create agent with BigQuery tools
agent = Agent(
    name="BigQueryAnalyst",
    description="An agent that analyzes data from BigQuery tables",
    tools=[query_bigquery, get_table_info]
)

if __name__ == "__main__":
    print("=" * 50)
    print(f"Agent: {agent.name}")
    print(f"Description: {agent.description}")
    print("=" * 50)
    
    # Example: Get table information
    print(f"\nGetting info for {DATASET_ID}.{TABLE_ID}...")
    table_info = get_table_info(DATASET_ID, TABLE_ID)
    
    if "error" not in table_info:
        print(f"Table has {table_info['num_rows']} rows")
        print(f"Schema fields: {len(table_info['schema'])}")
    else:
        print(f"Error: {table_info['error']}")
    
    # Example: Query data
    sample_query = f"""
    SELECT *
    FROM `{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}`
    LIMIT 5
    """
    
    print(f"\nExecuting sample query...")
    results = query_bigquery(sample_query)
    
    if results and "error" not in results[0]:
        print(f"Retrieved {len(results)} rows")
        if results:
            print(f"Sample row: {results[0]}")
    else:
        print(f"Query error: {results.get('error', 'Unknown error')}")
```

## Best Practices

### 1. Environment Variables

Create a `.env` file for configuration:

```env
GCP_PROJECT_ID=your-project-id
BIGQUERY_DATASET_ID=your_dataset
BIGQUERY_TABLE_ID=your_table
GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account-key.json
```

**Important**: Add `.env` to your `.gitignore` file!

### 2. Error Handling

Always wrap BigQuery operations in try-except blocks:

```python
def safe_query(query: str):
    try:
        query_job = bq_client.query(query)
        results = query_job.result()
        return {"success": True, "data": [dict(row) for row in results]}
    except Exception as e:
        return {"success": False, "error": str(e)}
```

### 3. Query Optimization

- Use `LIMIT` to restrict result sets
- Use `SELECT` with specific columns instead of `SELECT *`
- Use appropriate filters to reduce data scanned
- Consider using partitioned or clustered tables

### 4. Security

- Never commit service account keys to version control
- Use least-privilege IAM roles
- Use parameterized queries to prevent SQL injection
- Rotate service account keys regularly

### 5. Cost Management

- Monitor BigQuery usage in Cloud Console
- Use dry-run queries to estimate costs
- Set up budget alerts
- Use slots efficiently

## Troubleshooting

### Common Issues

**1. Authentication Errors**
```
Error: Could not automatically determine credentials
```
**Solution**: Ensure `GOOGLE_APPLICATION_CREDENTIALS` is set correctly and points to a valid JSON key file.

**2. Permission Denied**
```
Error: Access Denied: BigQuery BigQuery: Permission denied
```
**Solution**: Check that your service account has the necessary BigQuery roles assigned.

**3. Project Not Found**
```
Error: Project 'your-project-id' not found
```
**Solution**: Verify the project ID is correct and the project exists in your GCP account.

**4. Dataset/Table Not Found**
```
Error: Not found: Dataset your-project:your_dataset
```
**Solution**: Ensure the dataset and table names are correct and exist in your project.

### Debugging Tips

1. **Test credentials first:**
   ```python
   from google.cloud import bigquery
   client = bigquery.Client()
   print(f"Default project: {client.project}")
   ```

2. **List available datasets:**
   ```python
   datasets = list(client.list_datasets())
   for dataset in datasets:
       print(f"Dataset: {dataset.dataset_id}")
   ```

3. **Check table exists:**
   ```python
   table_ref = client.dataset('dataset_id').table('table_id')
   try:
       table = client.get_table(table_ref)
       print(f"Table found: {table.num_rows} rows")
   except Exception as e:
       print(f"Table not found: {e}")
   ```

## Additional Resources

- [Google ADK Documentation](https://google.github.io/adk-docs/)
- [BigQuery Python Client Library](https://cloud.google.com/bigquery/docs/reference/libraries)
- [BigQuery SQL Reference](https://cloud.google.com/bigquery/docs/reference/standard-sql/query-syntax)
- [GCP IAM Best Practices](https://cloud.google.com/iam/docs/using-iam-securely)

## Next Steps

After setting up the basic connection, you can:

1. **Build more sophisticated agents** with multiple tools
2. **Implement data visualization** using libraries like matplotlib or plotly
3. **Create scheduled queries** using Cloud Functions or Cloud Scheduler
4. **Build REST APIs** to expose your agent's functionality
5. **Add streaming capabilities** for real-time data processing

---

## Quick Start Checklist

- [ ] Install Python 3.8+
- [ ] Create GCP project and enable BigQuery API
- [ ] Create service account and download JSON key
- [ ] Set `GOOGLE_APPLICATION_CREDENTIALS` environment variable
- [ ] Install `google-adk` and `google-cloud-bigquery`
- [ ] Create basic agent structure
- [ ] Test connection with a simple query
- [ ] Implement error handling
- [ ] Set up `.env` file for configuration
- [ ] Add `.env` to `.gitignore`

---

**Happy coding!** 🚀

