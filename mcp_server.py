from mcp.server.mcpserver import MCPServer

# Create MCP server with tools
mcp = MCPServer(
    name="Insurance Claims MCP Server",
)


@mcp.tool()
def health_check() -> dict[str, str]:
    """Confirm the insurance claims MCP server is ready."""
    return {"status": "ok", "service": "insurance-claims-mcp"}


@mcp.tool()
def find_customer(customer_id: str) -> dict[str, object]:
    """Look up the hardcoded demo customer by exact customer ID."""
    customer = {
        "customer_id": "CUST-001",
        "full_name": "Demo Customer",
        "date_of_birth": "1985-04-12",
        "email": "demo@example.com",
        "phone": "+1-202-555-0101",
        "address": "123 Example Street, Sample City",
        "kyc_status": "verified",
    }
    found = customer_id == customer["customer_id"]
    return {"found": found, "customer": customer if found else None}


@mcp.tool()
def get_customer_policies(customer_id: str) -> dict[str, object]:
    """Return hardcoded policies for the demo customer ID."""
    if customer_id != "CUST-001":
        return {"customer_found": False, "customer_id": customer_id, "policies": []}

    policies = [
        {
            "policy_id": "POL-1002",
            "customer_id": "CUST-001",
            "policy_type": "home",
            "vehicle_registration": None,
            "vehicle_description": None,
            "start_date": "2025-01-01",
            "end_date": "2025-12-31",
            "status": "active",
            "coverage_limit": 300000,
            "deductible": 1000,
            "covered_perils": "fire; theft; storm",
        },
        {
            "policy_id": "POL-1001",
            "customer_id": "CUST-001",
            "policy_type": "auto",
            "vehicle_registration": "DEMO-123",
            "vehicle_description": "2021 Example Sedan",
            "start_date": "2024-06-01",
            "end_date": "2025-05-31",
            "status": "active",
            "coverage_limit": 50000,
            "deductible": 500,
            "covered_perils": "collision; theft; fire",
        },
    ]
    return {
        "customer_found": True,
        "customer_id": customer_id,
        "policies": policies,
    }


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="127.0.0.1",
        port=8765,
    )
