
import os
import json

from openai import OpenAI
from dotenv import load_dotenv
from tools import get_customer_info, get_company_info

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

available_tools = {
    "get_customer_info": get_customer_info,
    "get_company_info": get_company_info
}

# 1. Kirjeldame AI-le kättesaadava tööriista
tools = [
    {
        "type": "function",
        "name": "get_customer_info",
        "description": "Get customer information using their customer ID.",
        "parameters": {
            "type": "object",
            "properties": {
                "customer_id": {
                    "type": "integer",
                    "description": "The ID of the customer."
                }
            },
            "required": ["customer_id"],
            "additionalProperties": False
        },
        "strict": True
    },

    {
        "type": "function",
        "name": "get_company_info",
        "description": "Get general information about the insurance company.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": False
        },
        "strict": True
    }
]

# 2. Saadame kasutaja päringu AI-le

user_input = input("Ask the agent: ")

response = client.responses.create(
    model="gpt-5.4-mini",
    input=user_input,
    tools=tools
)

# 3. Kontrollime, kas AI soovis tööriista kasutada
max_iterations = 5
iteration = 0
while iteration < max_iterations:
    iteration += 1

    tool_calls = [
        item for item in response.output
        if item.type == "function_call"
    ]

    if not tool_calls:
        break

    tool_outputs = []

    for item in tool_calls:

        print("Executing tool:", item.name)

        arguments = json.loads(item.arguments)

        tool_function = available_tools.get(item.name)

        if tool_function:
            result = tool_function(**arguments)

            tool_outputs.append({
                "type": "function_call_output",
                "call_id": item.call_id,
                "output": json.dumps(result)
            })

    response = client.responses.create(
        model="gpt-5.4-mini",
        previous_response_id=response.id,
        input=tool_outputs
    )

if iteration == max_iterations and any(
    item.type == "function_call"
    for item in response.output
):
    print("Agent stopped: maximum iterations reached.")
else:
    print("\nAI response:")
    print(response.output_text)