import base64

from fastmcp import FastMCP
from ..cerm_client import CermClient
from ..db_client import CermDbClient
from mcp.types import ImageContent


def register_product_tools(mcp: FastMCP, cerm_client: CermClient, db_client: CermDbClient):

    @mcp.tool
    async def get_customer_product(customer_id: str, product_id: str) -> dict:
        """
        Resolve a product for a customer based on name or reference.

        Args:
            customer_id (str): The customer's 6-digit CERM ID

        Returns:
            dict: Details about the customer's product.
        """
        return await cerm_client.request("GET", f"https://nsl-api.cerm.be/product-api/v1/customers/{customer_id}/products/{product_id}")

    @mcp.tool
    async def get_product_thumbnail(product_id: str) -> ImageContent:
        """
        Returns the thumbnail image for a product.

        Args:
            product_id (str): The product's 6-digit CERM ID.

        Returns:
            ImageContent: The product thumbnail inm JPEG format.
        """
        image_bytes = await cerm_client.request_bytes(
            "GET",
            f"https://nsl-api.cerm.be/product-api/v1/products/{product_id}/thumbnail",
            accept="image/jpeg",
        )
        return ImageContent(
            type="image",
            data=base64.b64encode(image_bytes).decode("ascii"),
            mimeType="image/jpeg",
        )

    @mcp.tool
    async def get_all_customer_products(customer_id: str) -> dict:
        """
        Retrieve all products for a customer.

        Args:
            customer_id (str): A customer's 6-digit CERM ID.

        Returns:
            dict: A customer's products and relevant details.
        """
        return await cerm_client.request("GET", f"https://nsl-api.cerm.be/product-api/v1/customers/{customer_id}/products")