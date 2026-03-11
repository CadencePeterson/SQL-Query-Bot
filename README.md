# SQL-Query-Bot
My AI project for the Solugenix internship opportunity. 

# Project Specifications
## The Goal: 
Build an agent that helps a non-technical user query a database. The agent asks clarifying questions if the user's request is ambiguous before generating the final SQL query.
## The Agentic Loop:
Understand Request: The agent receives a natural language request (e.g., "Show me our top 5 customers last month").
## Inspect Schema: 
It looks at the database schema to understand available tables and columns.
## Check for Ambiguity: 
It determines if the request is specific enough. Does "top customers" mean by revenue or by number of orders? Does "last month" mean the last 30 days or the previous calendar month?
## Clarify (if needed): 
If ambiguous, it asks the user a clarifying question. It then waits for the user's response and re-evaluates. This is a human-in-the-loop cycle.
## Generate SQL: 
Once the request is clear, it generates the SQL query.

# Personal Note
Unfortunately, due to my school schedule, work schedule, and two sicknesses over the past 14 days I was unable to complete this project.
I will continue to work on it until either I hear back from the company, or I am satisfied with the work.

The current functionality requires the user to have MySQL installed on their computer, with the sakila database fully created and built. I
will be including these files soon for personal testing. 

I am grateful for the opportunity, I hope I may continue in the future with Solugenix.

# Copyright Information
Copyright (c) 2026 <Cadence Peterson>. All rights reserved.
No license is granted to view, use, copy, distribute, or modify this code. Permission
is to be granted specifically in writing.
Code provided for evaluation/assessment only.
