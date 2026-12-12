"""Airdrop Terverifikasi x402 client example (MIT)."""
import urllib.request, urllib.parse, json

BASE = "https://api.airdropterverifikasi.com"

def check_link(url: str):
    q = urllib.parse.urlencode({"url": url})
    req = urllib.request.Request(f"{BASE}/api/x402/cek-link?{q}")
    try:
        with urllib.request.urlopen(req) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 402:
            print("Payment required:", e.headers.get("PAYMENT-REQUIRED"))
            return None  # pay via x402, retry with PAYMENT-SIGNATURE header
        raise

if __name__ == "__main__":
    print(check_link("https://walletpinet.com"))
