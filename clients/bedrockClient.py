import asyncio
import os
import json
from langchain_mcp_adapters.client import MultiServerMCPClient
from pprint import pprint

async def main():
    # AWS credentials
    aws_key = os.environ.get("AWS_ACCESS_KEY_ID")
    aws_secret = os.environ.get("AWS_SECRET_ACCESS_KEY")
    region = os.environ.get("AWS_REGION", "us-east-1")

    if not aws_key or not aws_secret:
        print("Error: AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY not set")
        return

    # Initialize MCP client
    client = MultiServerMCPClient(
        {
            "repo-tools": {
                "command": "python",
                "args": [os.path.abspath("../servers/awsserver.py")],
                "transport": "stdio",
            }
        }
    )

    # Get tools
    tools = await client.get_tools()
    print("Available tools:", [t.name for t in tools])

    # Open session and call tool
    async with client.session("repo-tools") as session:
        raw_result = await session.call_tool(
            "get_bedrock_models",
            arguments={
                "aws_access_key_id": aws_key,
                "aws_secret_access_key": aws_secret,
                "region_name": region
            }
        )

    # Parse raw_result to structured Python objects
    structured_models = []
    for item in raw_result.content:
        try:
            model_data = json.loads(item.text)
            structured_models.append(model_data)
        except json.JSONDecodeError:
            print("[WARN] Could not parse:", item.text)

    # Print structured output
    print("\n=== Structured Bedrock Models ===")
    pprint(structured_models)

    # Close client
    # await client.close()


if __name__ == "__main__":
    asyncio.run(main())
