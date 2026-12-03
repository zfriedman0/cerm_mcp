from fastmcp import FastMCP
from ..cerm_client import CermClient


def register_order_tools(mcp: FastMCP, cerm_client: CermClient):
    
    @mcp.tool
    async def get_sales_order(order_id: str) -> dict:
        """
        Retrieve a sales order by its ID.

        Args:
            order_id (str): The ID of the sales order to retrieve.

        Returns:
            dict: The sales order details.
        """
        return await cerm_client.request("GET", f"https://nsl-api.cerm.be/sales-order-api/v1/sales-orders/{order_id}")

    @mcp.tool
    async def get_customer_orders(customer_id: str) -> dict:
        """
        Retrieve all sales orders for a customer.

        Args:
            customer_id (str): The ID of the customer to retrieve orders for.

        Returns:
            dict: The customer's sales orders and relevant details.
        """
        return await cerm_client.request("GET", f"https://nsl-api.cerm.be/sales-orders-api/v1/customers/{customer_id}/sales-orders")