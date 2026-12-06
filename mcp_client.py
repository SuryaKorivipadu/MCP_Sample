import asyncio

from mcp import Client


async def main() -> None:
    async with Client("http://127.0.0.1:8765/mcp") as client:
        tool_calls = [
            ("health_check", {}),
            ("find_customer", {"customer_id": "CUST-001"}),
            ("get_customer_policies", {"customer_id": "CUST-001"}),
        ]
        for name, arguments in tool_calls:
            result = await client.call_tool(name, arguments)
            print(f"{name}: {result.structured_content}\n\n\n\n")


if __name__ == "__main__":
    asyncio.run(main())
