from fastmcp import FastMCP
from ..cerm_client import CermClient
from ..db_client import CermDbClient


def register_customer_tools(mcp: FastMCP, cerm_client: CermClient, db_client: CermDbClient):

    @mcp.tool
    async def get_all_customers() -> dict:
        """
        Retrieves all customers in CERM.

        Args:
            None

        Returns:
            dict: All customers in CERM and their details.
        """
        return await cerm_client.request("GET", f"https://nsl-api.cerm.be/customer-api/v1/customers")

    @mcp.tool
    async def get_customer(customer_id: str) -> dict:
        """
        Retrieves relevant details of a single customer in CERM.

        Args:
            customer_id (str): The customer's 6-digit CERM ID.

        Returns:
            dict: Details about the customer.
        """
        return await cerm_client.request("GET", f"https://nsl-api.cerm.be/customer-api/v1/customers/{customer_id}")

    @mcp.tool
    async def get_customer_contacts(customer_id: str) -> dict:
        """
        Retrieves the points-of-contact and their details for a customer in CERM.

        Args:
            customer_id (str): The customer's 6-digit CERM ID.

        Returns:
            dict: Details for points-of-contact for a customer.
        """
        return await cerm_client.request("GET", f"https://nsl-api.cerm.be/customer-api/v1/customers/{customer_id}/contacts")

    @mcp.tool
    async def get_contact_details(customer_id: str, contact_id: str) -> dict:
        """
        Retrieves details for a single customer point-of-contact in CERM.

        Args:
            customer_id (str): The customer's 6-digit CERM ID.
            contact_id (str): The point-of-contact's 3-digit CERM ID.

        Returns:
            dict: Details for a single customer point-of-contact.
        """
        return await cerm_client.request("GET", f"https://nsl-api.cerm.be/customer-api/v1/customers/{customer_id}/contacts/{contact_id}")