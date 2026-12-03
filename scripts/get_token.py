import asyncio
import sys

import httpx

from cerm_mcp.cerm_client import CermClient


async def main() -> None:
    client = CermClient()
    try:
        await client.authenticate()
        print(client.access_token)
    except httpx.HTTPStatusError as e:
        print(f"Token request failed: {e.response.status_code}", file=sys.stderr)
        print(e.response.text, file=sys.stderr)
        sys.exit(1)
    finally:
        await client.close()


if __name__ == "__main__":
    asyncio.run(main())