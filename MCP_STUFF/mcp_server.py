"""
MCP Server → talks to our local FastAPI
Tools:
  - create_user  → POST /users
  - list_users   → GET  /users
  - delete_user  → DELETE /users/{id}
"""

import asyncio
import httpx
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

app = Server("fastapi-connector")

BASE_URL = "http://localhost:8000"


# ── Tools list ────────────────────────────────────────────────────
@app.list_tools()
async def list_tools() -> list[Tool]:
    return [
        Tool(
            name="create_user",
            description="Send a POST request to FastAPI to create a new user.",
            inputSchema={
                "type": "object",
                "properties": {
                    "name":  {"type": "string", "description": "User's name"},
                    "email": {"type": "string", "description": "User's email"},
                },
                "required": ["name", "email"],
            },
        ),
        Tool(
            name="list_users",
            description="Send a GET request to FastAPI to list all created users.",
            inputSchema={"type": "object", "properties": {}, "required": []},
        ),
        Tool(
            name="delete_user",
            description="Send a DELETE request to FastAPI to remove a user by ID.",
            inputSchema={
                "type": "object",
                "properties": {
                    "user_id": {"type": "integer", "description": "ID of user to delete"},
                },
                "required": ["user_id"],
            },
        ),
    ]


# ── Tool execution ────────────────────────────────────────────────
@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    try:
        async with httpx.AsyncClient(timeout=10) as client:

            if name == "create_user":
                response = await client.post(
                    f"{BASE_URL}/users",
                    json={"name": arguments["name"], "email": arguments["email"]}
                )
                data = response.json()
                result = (
                    f"✅ User created!\n"
                    f"  ID: {data['id']}\n"
                    f"  Name: {data['name']}\n"
                    f"  Email: {data['email']}\n\n"
                    f"👉 Now open http://localhost:8000/docs to see it in Swagger UI"
                )

            elif name == "list_users":
                response = await client.get(f"{BASE_URL}/users")
                users = response.json()
                if not users:
                    result = "No users yet. Use create_user tool first."
                else:
                    lines = [f"📋 All users ({len(users)} total):"]
                    for u in users:
                        lines.append(f"  [{u['id']}] {u['name']} — {u['email']}")
                    result = "\n".join(lines)

            elif name == "delete_user":
                user_id = arguments["user_id"]
                response = await client.delete(f"{BASE_URL}/users/{user_id}")
                if response.status_code == 200:
                    result = f"🗑️ User {user_id} deleted successfully."
                else:
                    result = f"❌ User {user_id} not found."

            else:
                result = f"Unknown tool: {name}"

    except httpx.ConnectError:
        result = "❌ Cannot connect to FastAPI. Make sure it's running:\n  uvicorn api:app --reload"
    except Exception as e:
        result = f"Error: {str(e)}"

    return [TextContent(type="text", text=result)]


# ── Run ───────────────────────────────────────────────────────────
async def main():
    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, app.create_initialization_options())

if __name__ == "__main__":
    asyncio.run(main())