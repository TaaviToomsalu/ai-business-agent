# AI Business Agent

A Python-based AI agent built with the OpenAI Responses API and function calling.

The project demonstrates how an AI model can interact with external Python functions to retrieve information and answer user questions.

## Features

- Uses the OpenAI Responses API
- Implements function calling with custom Python tools
- Retrieves customer information
- Retrieves company information
- Supports multiple tool calls in a single conversation
- Uses an iterative agent loop to process tool calls and generate a final response
- Includes a maximum iteration limit to prevent endless execution

## Tech Stack

- Python
- OpenAI API
- OpenAI Responses API
- python-dotenv

## Project Structure

```text
ai-business-agent/
├── main.py
├── tools.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## How It Works

1. The user submits a question.
2. The AI model determines whether it needs additional information.
3. If necessary, the model requests one or more function calls.
4. The application executes the corresponding Python functions.
5. The results are sent back to the AI model.
6. The process continues until the model generates a final response or reaches the iteration limit.

## Available Tools

| Tool | Description |
|---|---|
| `get_customer_info` | Retrieves customer information using a customer ID. |
| `get_company_info` | Returns company details and available services. |

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/ai-business-agent.git
cd ai-business-agent
```

**2. Create and activate a virtual environment**

```bash
python -m venv .venv
source .venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure your API key**

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_api_key_here
```

**5. Run the application**

```bash
python main.py
```

## Example Usage

```text
Ask the agent: Find customer 102 and tell me what services the company offers.

Executing tool: get_customer_info
Executing tool: get_company_info

AI response:
Customer Jane Doe has an active home insurance policy.

Example Insurance offers car insurance, home insurance,
and travel insurance.
```

## Future Improvements

- Add more business-related tools
- Integrate an external database
- Add error handling and input validation
- Support longer, multi-step tasks

## Note

This is a prototype project. The customer and company information is mock data used for demonstration purposes.