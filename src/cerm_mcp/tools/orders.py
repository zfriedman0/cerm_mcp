import base64

from fastmcp import FastMCP
from ..cerm_client import CermClient
from ..db_client import CermDbClient
from mcp.types import EmbeddedResource, BlobResourceContents, ImageContent


def register_order_tools(mcp: FastMCP, cerm_client: CermClient, db_client: CermDbClient):

    @mcp.tool
    async def get_sales_order(order_id: str) -> dict:
        """
        Retrieve a sales order by its ID.

        Args:
            order_id (str): The ID of the sales order to retrieve. Accepts
                either the user-facing 6-digit order number or the full
                10-digit sales order ID.

        Returns:
            dict: The sales order details.
        """
        if len(order_id) == 6:
            order_id = await db_client.resolve_order_id(order_id)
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
        return await cerm_client.request("GET", f"https://nsl-api.cerm.be/sales-order-api/v1/customers/{customer_id}/sales-orders")

    @mcp.tool
    async def get_order_note(order_id: str) -> EmbeddedResource:
        """
        Retrieve an order note PDF for a sales order.

        Args:
            order_id (str): The ID of the sales order.

        Returns:
            EmbeddedResource: The order note PDF as a base64-encoded blob resource.
        """
        if len(order_id) == 6:
            order_id = await db_client.resolve_order_id(order_id)
            
        pdf_bytes = await cerm_client.request_bytes(
            "GET",
            f"https://nsl-api.cerm.be/sales-order-api/v1/sales-orders/{order_id}/order-note/pdf",
        )
        return EmbeddedResource(
            type="resource",
            resource=BlobResourceContents(
                uri=f"cerm://sales-orders/{order_id}/order-note.pdf",
                mimeType="application/pdf",
                blob=base64.b64encode(pdf_bytes).decode("ascii"),
            ),
        )

    @mcp.tool
    async def get_delivery_note(order_id: str) -> EmbeddedResource:
        """
        Retrive the delivery note PDF for a sales order.

        Args:
            order_id (str): The sales order's 6-digit CERM ID.

        Returns:
            EmbeddedResource: The delivery note PDF as a base64-encoded blob resource.
        """
        if len(order_id) == 6:
            order_id = await db_client.resolve_order_id(order_id)

        pdf_bytes = await cerm_client.request_bytes(
            "GET",
            f"https://nsl-api.cerm.be/sales-order-api/v1/sales-orders/{order_id}/delivery-note/pdf",
        )
        return EmbeddedResource(
            type="resource",
            resource=BlobResourceContents(
                uri=f"cerm://sales-orders/{order_id }/delivery-note.pdf",
                mimeType="application/pdf",
                blob=base64.b64encode(pdf_bytes).decode("ascii"),
            )
        )
