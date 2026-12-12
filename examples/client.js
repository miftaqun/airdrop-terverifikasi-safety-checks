// Airdrop Terverifikasi x402 client example (MIT)
// Unpaid call returns 402 + PAYMENT-REQUIRED. Use an x402 client
// (e.g. @x402/fetch with your own Base USDC wallet) to pay and retry.
const BASE = "https://api.airdropterverifikasi.com";

async function checkLink(url) {
  const res = await fetch(`${BASE}/api/x402/cek-link?url=${encodeURIComponent(url)}`);
  if (res.status === 402) {
    console.log("Payment required:", res.headers.get("PAYMENT-REQUIRED"));
    return null; // pay via x402, retry with PAYMENT-SIGNATURE header
  }
  return res.json();
}

checkLink("https://walletpinet.com").then(console.log);
