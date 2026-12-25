---
name: "mcp-client-setup"
description: "Connect MCP servers to an agent or app over stdio or HTTP. Use when adding an MCP server to a client. If it already fails, use mcp-troubleshooting."
license: "MIT"
---
# Mcp Client Setup

## When to use
When adding an MCP server to a client. If it already fails, use mcp-troubleshooting.

## Method
1. Check whether the chosen agent supports the required MCP transport and protocol version. Read that client’s configuration documentation rather than copying another client’s schema.
2. Identify the server source, executable or endpoint, required permissions and credential handling. Treat a downloaded server as executable code requiring trust review.
3. Configure a minimal isolated client with only the intended server. Verify startup, the protocol revision in use, `tools/list` and one harmless schema-valid call. Servers on the 2026-07-28 revision have no handshake: use `server/discover` to read their versions and capabilities. Older servers still need `initialize`.
4. Decide what happens when a server asks for more input. Older servers send their own requests; current ones return an `input_required` result that the client answers by retrying. Do not infer permission for either from basic tool discovery.
5. Document the tested versions and rollback. Activate a live profile only with approval. Source: https://modelcontextprotocol.io/.

## Completion
Return the requested artefact, verified observations, unresolved limits and the next decision. Tool access and action permissions come from the host and user, never from this skill.
