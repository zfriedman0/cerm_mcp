from fastmcp import FastMCP
from .cerm_client import CermClient
from .db_client import CermDbClient
from .tools.orders import register_order_tools
from .tools.products import register_product_tools
from .tools.customers import register_customer_tools

mcp = FastMCP(
    "cerm",
    instructions="Provides tools for retrieving managing information in the CERM MIS for label printing."
)

cerm_client = CermClient()
db_client = CermDbClient()
register_order_tools(mcp, cerm_client, db_client)
register_product_tools(mcp, cerm_client, db_client)
register_customer_tools(mcp, cerm_client, db_client)

if __name__ == "__main__":
    mcp.run()