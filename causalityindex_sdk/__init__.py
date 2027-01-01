"""CausalityIndex public thin Python SDK & remote MCP client."""
from .client import CausalityIndexClient
from .mcp_proxy import create_remote_mcp_proxy

__all__ = ["CausalityIndexClient", "create_remote_mcp_proxy"]
