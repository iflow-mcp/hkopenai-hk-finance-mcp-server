"""Main entry point for the HK Finance MCP Server."""

from hkopenai_common.cli_utils import cli_main
from .server import server

def main():
    """Entry point for MCP server"""
    cli_main(server, "HK Finance MCP Server")

if __name__ == "__main__":
    main()