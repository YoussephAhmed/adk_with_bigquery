#!/usr/bin/env python3
"""
Complete example of Google ADK agent with BigQuery integration
Run this script after setting up your GCP credentials and environment
"""

from google.adk import Agent
from google.cloud import bigquery
from dotenv import load_dotenv
import os
from typing import List, Dict, Any, Optional

# Load environment variables
load_dotenv()

# Configuration from environment variables
PROJECT_ID = os.getenv('GCP_PROJECT_ID')
DATASET_ID = os.getenv('BIGQUERY_DATASET_ID', 'sample_dataset')
TABLE_ID = os.getenv('BIGQUERY_TABLE_ID', 'sample_table')

# Initialize BigQuery client
if PROJECT_ID:
    bq_client = bigquery.Client(project=PROJECT_ID)
else:
    # Will use default project from credentials
    bq_client = bigquery.Client()


def query_bigquery(sql_query: str) -> List[Dict[str, Any]]:
    """
    Execute SQL query on BigQuery and return results
    
    Args:
        sql_query: SQL query string
        
    Returns:
        List of dictionaries representing rows
    """
    try:
        print(f"Executing query: {sql_query[:100]}...")
        query_job = bq_client.query(sql_query)
        results = query_job.result()
        
        # Convert to list of dictionaries
        rows = [dict(row) for row in results]
        print(f"Query successful. Retrieved {len(rows)} rows.")
        return rows
    except Exception as e:
        print(f"Query error: {str(e)}")
        return [{"error": str(e)}]


def get_table_info(dataset_id: str, table_id: str) -> Dict[str, Any]:
    """
    Get information about a BigQuery table
    
    Args:
        dataset_id: The dataset ID
        table_id: The table ID
        
    Returns:
        Dictionary with table information
    """
    try:
        table_ref = bq_client.dataset(dataset_id).table(table_id)
        table = bq_client.get_table(table_ref)
        
        info = {
            "table_id": table.table_id,
            "dataset_id": table.dataset_id,
            "num_rows": table.num_rows,
            "num_bytes": table.num_bytes,
            "created": str(table.created),
            "schema": [
                {
                    "name": field.name,
                    "type": field.field_type,
                    "mode": field.mode
                }
                for field in table.schema
            ]
        }
        return info
    except Exception as e:
        return {"error": str(e)}


def list_datasets() -> List[str]:
    """List all datasets in the project"""
    try:
        datasets = list(bq_client.list_datasets())
        return [dataset.dataset_id for dataset in datasets]
    except Exception as e:
        return [f"Error: {str(e)}"]


def list_tables(dataset_id: str) -> List[str]:
    """
    List all tables in a dataset
    
    Args:
        dataset_id: The dataset ID
        
    Returns:
        List of table IDs
    """
    try:
        dataset_ref = bq_client.dataset(dataset_id)
        tables = list(bq_client.list_tables(dataset_ref))
        return [table.table_id for table in tables]
    except Exception as e:
        return [f"Error: {str(e)}"]


def get_sample_data(
    dataset_id: str,
    table_id: str,
    limit: int = 10,
    columns: Optional[List[str]] = None
) -> List[Dict[str, Any]]:
    """
    Get sample data from a BigQuery table
    
    Args:
        dataset_id: Dataset ID
        table_id: Table ID
        limit: Number of rows to return
        columns: List of column names (None for all columns)
        
    Returns:
        List of row dictionaries
    """
    project_id = bq_client.project
    
    if columns:
        columns_str = ", ".join(columns)
    else:
        columns_str = "*"
    
    query = f"""
    SELECT {columns_str}
    FROM `{project_id}.{dataset_id}.{table_id}`
    LIMIT {limit}
    """
    
    return query_bigquery(query)


# Create the agent with BigQuery tools
agent = Agent(
    name="BigQueryAnalyst",
    description="An AI agent that can query and analyze data from BigQuery tables",
    tools=[
        query_bigquery,
        get_table_info,
        list_datasets,
        list_tables,
        get_sample_data
    ]
)


def main():
    """Main function to demonstrate the agent"""
    print("=" * 60)
    print(f"Agent: {agent.name}")
    print(f"Description: {agent.description}")
    print(f"Project ID: {bq_client.project}")
    print("=" * 60)
    
    # Example 1: List datasets
    print("\n[Example 1] Listing datasets in project...")
    datasets = list_datasets()
    if datasets and not datasets[0].startswith("Error"):
        print(f"Found {len(datasets)} dataset(s):")
        for ds in datasets[:5]:  # Show first 5
            print(f"  - {ds}")
    else:
        print(f"Error listing datasets: {datasets[0] if datasets else 'No datasets found'}")
    
    # Example 2: List tables in a dataset
    if DATASET_ID and DATASET_ID != 'sample_dataset':
        print(f"\n[Example 2] Listing tables in dataset '{DATASET_ID}'...")
        tables = list_tables(DATASET_ID)
        if tables and not tables[0].startswith("Error"):
            print(f"Found {len(tables)} table(s):")
            for table in tables[:5]:  # Show first 5
                print(f"  - {table}")
        else:
            print(f"Error: {tables[0] if tables else 'No tables found'}")
    
    # Example 3: Get table information
    if DATASET_ID and TABLE_ID and DATASET_ID != 'sample_dataset':
        print(f"\n[Example 3] Getting info for {DATASET_ID}.{TABLE_ID}...")
        table_info = get_table_info(DATASET_ID, TABLE_ID)
        
        if "error" not in table_info:
            print(f"✓ Table: {table_info['table_id']}")
            print(f"  Rows: {table_info['num_rows']:,}")
            print(f"  Size: {table_info['num_bytes'] / (1024**2):.2f} MB")
            print(f"  Schema fields: {len(table_info['schema'])}")
            print(f"  Fields: {', '.join([f['name'] for f in table_info['schema'][:5]])}...")
        else:
            print(f"✗ Error: {table_info['error']}")
    
    # Example 4: Query sample data
    if DATASET_ID and TABLE_ID and DATASET_ID != 'sample_dataset':
        print(f"\n[Example 4] Getting sample data from {DATASET_ID}.{TABLE_ID}...")
        sample_data = get_sample_data(DATASET_ID, TABLE_ID, limit=3)
        
        if sample_data and "error" not in sample_data[0]:
            print(f"Retrieved {len(sample_data)} row(s):")
            for i, row in enumerate(sample_data, 1):
                print(f"  Row {i}: {dict(list(row.items())[:3])}...")  # Show first 3 columns
        else:
            print(f"✗ Error: {sample_data[0].get('error', 'Unknown error') if sample_data else 'No data'}")
    
    print("\n" + "=" * 60)
    print("Agent is ready to use! You can now interact with BigQuery.")
    print("=" * 60)


if __name__ == "__main__":
    main()

