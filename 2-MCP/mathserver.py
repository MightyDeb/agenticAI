from mcp.server.fastmcp import FastMCP

mcp= FastMCP("Math")

@mcp.tool()
def add(a:int,b:int)->int:
  """summary:
    Add two numbers
  """
  return a+b

@mcp.tool()
def multiply(a:int,b:int)->int:
  """summary:
    Multiply two numbers
  """
  return a*b

#'stdio' tells the server to use standard input/output (stdin/stdout) to receive and respond to tool function calls
if __name__=="__main__":
  mcp.run(transport="stdio")

