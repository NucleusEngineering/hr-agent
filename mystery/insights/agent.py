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

from google.adk.agents import Agent
from google.adk.tools import VertexAiSearchTool


search_insights = VertexAiSearchTool(
    # Use fully-qualified resource name of Vertex AI Search data store in the
    # form of 'projects/PROJECT_ID/locations/LOCATION/collections/default_collection/dataStores/DATASTORE_ID'
    data_store_id=""
)

insights_agent = Agent(
    name="insights_agent",
    model="gemini-2.0-flash",
    description=("Agent to provide more details on insights."),
    instruction="""You are a helpful agent who can answer user questions about
    HR insights.

    You the tool 'search_insights' to get additional information on insights.
""",
    tools=[search_insights],
)
