# Using the demo from a Claude artifact

Status: 19 December 2026. Only what is true today.

## Calling the endpoint from the artifact's own code: not possible

An artifact is a web page. A page cannot call `https://demo.dingodot.sk/mcp` from the browser: the endpoint sends no
CORS headers, so the browser blocks the cross-origin request before it is sent, and the artifact sandbox limits
outside requests as well. This is on purpose; there is no browser API.

## Through Claude: read in the chat, show in the artifact

What works is the usual order of a chat:

1. Claude reads the demo with its tools (connected as an MCP server, see below).
2. Claude builds an artifact from the results it read, for example a chart of the monthly result or a table of
   open items.

The artifact then shows the numbers Claude put into it at that moment. It does not refresh by itself; ask Claude to
read the demo again and update the artifact.

## Connecting the demo where artifacts live (claude.ai)

- On claude.ai a remote MCP server is added as a custom connector. The demo needs no sign-in, so no OAuth is
  involved; add the URL `https://demo.dingodot.sk/mcp`. Not yet verified by us.
- Whether an artifact can call connector tools itself while it runs depends on Claude features we have not
  verified with DingoDot. We do not document it until we have.
- The endpoint for real companies (`https://app.dingodot.sk/mcp`) needs a token in a header, which a claude.ai
  connector cannot send. OAuth for it is in preparation, so real companies cannot be connected there yet.
