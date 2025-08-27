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

import os
from google.adk.agents import Agent
from mystery.employees.tools import query_employees, clock_in, clock_out, schema_accounts

project = os.environ.get("GOOGLE_CLOUD_PROJECT") # GCP Project ID
dataset = os.environ.get("BIGQUERY_DATASET") # BQ Dataset
table = os.environ.get("BIGQUERY_TABLE")   # BQ Table

employees_agent = Agent(
    name="employee_agent",
    model="gemini-2.0-flash",
    description=("Agent to provide more details on customer accounts."),
    instruction=f"""You are a helpful agent who can answer user questions about customer accounts.

You have access to tools to look up employee account details by generating a
read-only Google Standard SQL query to be executed against the table
`{project}.{dataset}.{table}` with the following schema:
{schema_accounts}

When searching for a specific term, use a LIKE clause with wildcards
(e.g., `LIKE '%search_term%'`) in your WHERE clause to perform a fuzzy match,
as user input may not be precise.

When a user searches for a term, you should also search for variations of that
term. For example, if the user searches for 'sarah jones', you should also search
for 'Sarah Jones', 'sarah jones', and 'SARAH JONES'. You can do this by using
multiple WHERE clauses with OR.

You can also clock_in employees using the tool 'clock_in' and specifying their
full name and clock time.

You can also clock_out employees using the tool 'clock_out' and specifying their
full name.
""",
    tools=[query_employees, clock_in, clock_out],
)
