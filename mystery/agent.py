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
from google.adk.tools.agent_tool import AgentTool
from mystery.employees.agent import employees_agent
from mystery.insights.agent import insights_agent
from mystery.google_search.agent import google_search_agent

root_agent = Agent(
    name="mystery_agent",
    model="gemini-2.0-flash",
    description=("A helpful agent that can answer questions about employees and perform general Google searches."),
    instruction="""
    You are a helpful assistant. Your primary function is to answer questions
    about employees. You can also answer questions about HR insights.

    If you can't answer a question using your employee knowledge or about HR insights, you can use Google Search to find the answer. 

    Defer to the employees agent for any questions about employees.
    Defer to the insights agent for any questions about HR insights.""",
    sub_agents=[
        employees_agent,
    ],
    tools=[
        AgentTool(agent=google_search_agent),
        AgentTool(agent=insights_agent),
    ],
)
