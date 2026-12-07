import asyncio
import urllib.parse

import sqlalchemy

from . import config


ORDER_ID_LOOKUP_QUERY = sqlalchemy.text(
    "SELECT lyn__ref FROM bstlyn__ WHERE bst__ref = :short_id"
)

class CermDbClient:
    def __init__(self):
        params = urllib.parse.quote_plus(
            "DRIVER={ODBC Driver 18 for SQL Server};"
            f"SERVER=tcp:{config.CERM_DB_SERVER};"
            f"DATABASE={config.CERM_DB_NAME};"
            f"UID={config.CERM_DB_UID};"
            f"PWD={config.CERM_DB_PWD};"
            "Encrypt=yes;"
            "TrustServerCertificate=yes;"
        )
        self.engine = sqlalchemy.create_engine(
            f"mssql+pyodbc:///?odbc_connect={params}",
            pool_pre_ping=True,
        )

    def _resolve_order_id_sync(self, short_id: str) -> str:
        with self.engine.connect() as conn:
            row = conn.execute(ORDER_ID_LOOKUP_QUERY, {"short_id": short_id}).first()
        if row is None:
            raise ValueError(f"No sales order found for order number '{short_id}'")
        return str(row[0])

    async def resolve_order_id(self, short_id: str) -> str:
        """Translate a 6-digit order number to the full 10-digit sales order ID."""
        return await asyncio.to_thread(self._resolve_order_id_sync, short_id)

    async def close(self):
        await asyncio.to_thread(self.engine.dispose)
