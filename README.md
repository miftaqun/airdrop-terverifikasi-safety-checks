# Airdrop Terverifikasi Safety Checks

Free crypto safety checks for humans, pay-per-call API + MCP server for AI agents.
Evidence-based verdicts, no profit promises.

## Free web tools (no wallet, no signup)

Use them at https://airdropterverifikasi.com

- **Cek Kontrak / Contract Check** — BSC contract risk verdict: source verification, proxy, owner, risky functions, liquidity.
- **Cek Link / Link Check** — phishing-link detection before you connect a wallet or enter a passphrase.
- **Cek Approval / Approval Check** — token allowance exposure scan for a BSC wallet.

## Paid API for agents (x402)

Base: https://api.airdropterverifikasi.com
Docs/OpenAPI: https://api.airdropterverifikasi.com/openapi.json
MCP server: `POST https://api.airdropterverifikasi.com/mcp` (4 tools)

| Endpoint | Price |
|---|---|
| `GET /api/x402/cek-kontrak?chain=bsc&address=0x...` | $0.005 |
| `GET /api/x402/cek-approval?chain=bsc&wallet=0x...` | $0.005 |
| `GET /api/x402/cek-link?url=...` | $0.002 |
| `GET /api/x402/vonis-lengkap?address=&wallet=&url=` | $0.01 |

Payment: x402 v2 exact, USDC on Base (`eip155:8453`). No account, no API key.
Unpaid calls return HTTP 402 with a `PAYMENT-REQUIRED` header; pay and retry with `PAYMENT-SIGNATURE`.

```bash
curl -i "https://api.airdropterverifikasi.com/api/x402/cek-link?url=https://walletpinet.com"
# HTTP/2 402, PAYMENT-REQUIRED: <base64 x402 requirements>
```

Client examples: `examples/client.js`, `examples/client.py` (MIT).

## Bahasa Indonesia

Tool cek keamanan kripto gratis untuk manusia di https://airdropterverifikasi.com — cek kontrak, cek link phishing, cek approval, tanpa wallet dan tanpa daftar. Versi berbayar untuk agen AI lewat API x402 di atas, $0,002-$0,01 per panggilan USDC Base, plus server MCP. Vonis berbasis bukti, tanpa janji profit.

## License

MIT for the client examples in this repository only. The hosted service and website are proprietary.
