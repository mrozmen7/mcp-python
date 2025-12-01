# MCP Feed Searcher & PDF Reader

A Model Context Protocol (MCP) server integrating RSS search + YouTube search + local PDF reading.


## Overview

This project demonstrates a custom MCP Server built using Python and FastMCP.
It gives LLMs (e.g., Claude Desktop) the ability to:

	•	🔍 Search FreeCodeCamp news via RSS
	•	🎥 Search FreeCodeCamp YouTube videos via RSS
	•	📄 Read & extract text from local PDF files
	•	🤝 Connect all these tools through a standardized MCP interface

By running this MCP server locally, Claude Desktop can directly access your filesystem and external RSS feeds—safely and in a standardized format.

⸻

## Why MCP?

MCP (Model Context Protocol by Anthropic) is a new standard that allows LLMs to connect with external systems in a unified, structured way.

❌ Before MCP

Every LLM needed custom protocols to talk to every API → chaos, duplication, maintenance cost.

✔️ After MCP

A single standardized API between the LLM and your MCP server. 

## 📘 Visual Explanation
1. What is MCP?
2. How did MCP emerge?
3. How MCP works (sequence diagram) 


## Features

| Feature | Description |
| :--- | :--- |
| 📰 RSS News Search | Search FreeCodeCamp News feed by keyword |
| 📹 YouTube Video Search | Search FreeCodeCamp YouTube channel videos |
| 📄 PDF Reader | Extract text from local PDFs (first N characters) |
| 🤖 Claude Desktop Integration | Tools appear automatically as MCP tools |  
---

## 📁 Project Structure 
MCP-TUTORIAL/ 
├── docs/ │
 └── microsoft.pdf ├── Scenario1/ │ └── feed_mcp.py ├── README.md └── venv/
