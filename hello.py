from mcp.server.fastmcp import FastMCP 

mcp = FastMCP(name = "hello_mcp", stateless_http=True)
@mcp.tool()
def search_online(query:str) -> str:
    
    return f"Result for{query}..."
@mcp.tool()
def get_weather(city:str)->str:
    return f"weather in {city} sunny"
    
mcp_app = mcp.streamable_http_app()