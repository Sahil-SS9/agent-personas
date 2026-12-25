---
name: "mcp-troubleshooting"
description: "Diagnose MCP startup, transport, discovery and execution failures. Use when an MCP server will not connect, shows no tools, or errors when a tool is called."
license: "MIT"
---
# Mcp Troubleshooting

## When to use
When an MCP server will not connect, shows no tools, or errors when a tool is called.

## Method
1. Establish which protocol revision each side speaks; a mismatch looks like a broken server. Then separate server process startup, transport connectivity, version errors, tool discovery, authentication and tool execution failures.
2. Capture the installed client/server versions and sanitized error output. For stdio check executable resolution, working directory and non-protocol output on stdout.
3. For HTTP transports inspect endpoint, status, auth scope and timeouts, then the revision-specific causes:
   - **2026-07-28 servers:** missing `Mcp-Method` or `Mcp-Name` headers, a missing protocol version in `_meta`, a client still sending `initialize`, or an `input_required` result treated as a final answer.
   - **Older servers:** a lost or missing session ID, sticky routing behind a load balancer, or a client that skipped the handshake.
   - **Either:** a tool list served from a stale cache.
4. Test discovery before a harmless tool call. Compare advertised schema with the real call and response rather than treating process uptime as health.
5. Keep secrets out of logs, avoid unauthorised restarts and do not widen permissions to make a probe pass. Source: https://modelcontextprotocol.io/.

## Completion
Return the requested artefact, verified observations, unresolved limits and the next decision. Tool access and action permissions come from the host and user, never from this skill.
