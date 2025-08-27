# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import json
from google.cloud import bigquery


def query_employees(query: str) -> dict:
    """Executes a Google Standard SQL query against the employees table.

    Args:
        query (str): The Google Standard SQL query to execute.

    Returns:
        dict: A dictionary containing the query results.
    """
    print(f"Executing query: {query}")
    try:
        client = bigquery.Client()
        query_job = client.query(query)
        results = query_job.result()  # Waits for the job to complete.

        records = [dict(row) for row in results]

        return {
            "status": "success",
            "results": records,
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
        }

def clock_in(name: str, clock_in_time: str) -> dict:
    """Clocks in an employee, updating their status and clock-in time in BigQuery.

    Args:
        name (str): The name of the employee to clock in.
        clock_in_time (str): The time to record for the clock-in.

    Returns:
        dict: A dictionary indicating the status of the operation.
    """
    query = f"UPDATE `stamer-showcase.atoss.employees` SET clock_in_time = '{clock_in_time}', absence_status = 'present' WHERE name = '{name}'"
    print(f"Executing query: {query}")
    try:
        client = bigquery.Client()
        query_job = client.query(query)
        query_job.result()  # Waits for the job to complete.

        return {
            "status": "success",
            "message": f"Employee {name} clocked in at {clock_in_time}.",
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
        }


def clock_out(name: str) -> dict:
    """Clocks out an employee, clearing their clock-in time and setting absence status to 'absent'.

    Args:
        name (str): The name of the employee to clock out.

    Returns:
        dict: A dictionary indicating the status of the operation.
    """
    query = f"UPDATE `stamer-showcase.atoss.employees` SET clock_in_time = NULL, absence_status = 'absent' WHERE name = '{name}'"
    print(f"Executing query: {query}")
    try:
        client = bigquery.Client()
        query_job = client.query(query)
        query_job.result()  # Waits for the job to complete.

        return {
            "status": "success",
            "message": f"Employee {name} clocked out.",
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
        }


schema_accounts = json.dumps(
  [
    {
      "name": "name",
      "type": "STRING",
      "mode": "NULLABLE"
    },
    {
      "name": "absence_status",
      "type": "STRING",
      "mode": "NULLABLE"
    },
    {
      "name": "safety_training_completed",
      "type": "BOOLEAN",
      "mode": "NULLABLE"
    },
    {
      "name": "contact_information",
      "type": "STRING",
      "mode": "NULLABLE"
    }
  ]
)
