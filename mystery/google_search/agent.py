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
from google.adk.tools.google_search_tool import google_search

google_search_agent = Agent(
    name="google_search_agent",
    model="gemini-2.0-flash",
    description="Agent to search Google for general queries.",
    instruction="""You are a helpful agent who can answer user questions by searching Google.

You have access to a tool to search Google. Use this tool to answer general questions.
""",
    tools=[google_search],
)
