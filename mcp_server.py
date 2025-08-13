from mcp.server.fastmcp import FastMCP
from datetime import datetime

mcp = FastMCP("current_date_server")

@mcp.tool(name="get_current_date", description="Get the current date in YYYY-MM-DD format")
def get_current_date():
    """
    Returns the current date in YYYY-MM-DD format.
    """
    current_date = datetime.now().strftime("%Y-%m-%d")
    return {"current_date": current_date}


if __name__ == "__main__":
    mcp.run(transport='stdio')
