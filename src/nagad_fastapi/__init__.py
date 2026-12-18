"""Server-side FastAPI dependency for the payment bridge."""
from typing import Annotated
from fastapi import Depends
from nagad_python import Client

__all__ = ["get_client", "PaymentClient"]


def get_client() -> Client:
    """Load configuration from environment for each request."""
    return Client.from_env()


PaymentClient = Annotated[Client, Depends(get_client)]
