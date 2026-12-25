---
name: "mcp-spec-reference"
description: "Check Model Context Protocol behaviour against a named spec revision, including the stateless 2026-07-28 design and older handshake-based servers. Use when judging MCP conformance or reading MCP messages."
license: "MIT"
---
# Mcp Spec Reference

## When to use
Checking what a Model Context Protocol message, server or client should do under a specific spec revision.

## Method
1. Pin the protocol revision each side speaks before interpreting anything. The design changed fundamentally in 2026-07-28 (last checked December 2026; confirm the current revision).
2. Apply the matching column. Never report a missing handshake as a fault on a current server, or a missing `server/discover` as a fault on an older one.

| Topic | Up to 2025-11-25 | 2026-07-28 |
|---|---|---|
| Start-up | `initialize`, then `notifications/initialized` | No handshake. Every request carries its protocol version and client capabilities in `_meta` |
| Discovering capabilities | Returned by `initialize` | Servers must implement `server/discover`; calling it is optional for clients |
| State | Optional `Mcp-Session-Id` | No sessions. Servers return explicit handles passed as ordinary tool arguments |
| HTTP headers | Session and protocol version | `Mcp-Method` and `Mcp-Name` required on POST |
| Server needs more input | Server sends its own request | Result has `resultType: "input_required"`; the client retries with `inputResponses` |
| Lists | Re-fetch or listen for changes | Results carry `ttlMs` and `cacheScope`; tools should come back in a stable order |
| Lost stream | Resume with `Last-Event-ID` | Not resumable; send a new request with a new ID |

   In 2026-07-28, Roots, Sampling and Logging are deprecated, as is the older HTTP+SSE transport. They still work, but new builds should not adopt them.
3. Validate tool schemas and result/error shapes against the selected revision. A transport connection alone does not prove protocol conformance.
4. Treat optional capabilities and extensions as declared per request or per server, not universally available. Review authentication and server-initiated requests against the client’s actual policy.
5. Cite the relevant official section and report version-dependent uncertainty. Source: https://modelcontextprotocol.io/specification/.

## Completion
Return the requested artefact, verified observations, unresolved limits and the next decision. Tool access and action permissions come from the host and user, never from this skill.
