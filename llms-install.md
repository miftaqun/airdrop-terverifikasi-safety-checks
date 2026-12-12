# Installing Airdrop Terverifikasi Safety Checks MCP

This is a remote MCP server. There is nothing to clone, build, or run locally, and no API key or environment variable is required.

## Configure

Add this server to your MCP client configuration (for Cline, `cline_mcp_settings.json`):

```json
{
  "mcpServers": {
    "airdrop-terverifikasi-safety-checks": {
      "url": "https://api.airdropterverifikasi.com/mcp",
      "type": "streamableHttp",
      "disabled": false
    }
  }
}
```

If your client uses a different field name for remote servers, use its Streamable HTTP transport with the same URL: `https://api.airdropterverifikasi.com/mcp`.

## Verify

After restarting/reloading the client, the server should list four tools:

- `cek_link` — phishing link check, $0.002
- `cek_kontrak` — BSC contract risk check, $0.005
- `cek_approval` — BSC token approval scan, $0.005
- `vonis_lengkap` — combined verdict, $0.01

You can also verify the endpoint directly:

```bash
curl -s -X POST https://api.airdropterverifikasi.com/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"check","version":"1.0"}}}'
```

A healthy response names server `airdrop-terverifikasi-api` version `2.0.0`.

## Payment note

Tools are pay-per-call via x402 (USDC on Base). An unpaid `tools/call` returns the x402 payment challenge in `structuredContent`; pay and retry with the payment payload in `params._meta["x402/payment"]` or a `PAYMENT-SIGNATURE` header. The server never asks for a seed phrase, private key, or wallet connection. Free web versions of the checks are at https://airdropterverifikasi.com.
