# ─────────────────────────────────────────
#  BTCC Bot — Configuration
# ─────────────────────────────────────────
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN      = os.getenv("BOT_TOKEN", "")
ADMIN_ID       = int(os.getenv("ADMIN_ID", "0"))
GROUP_CHAT_ID  = int(os.getenv("GROUP_CHAT_ID", "0"))

# ── BTCC Network ──────────────────────────
EXPLORER_URL   = "https://explorer.bitcoin-classic.net"
EXPLORER_API   = "https://explorer.bitcoin-classic.net/api"
DOWNLOAD_URL   = "https://github.com/Marcus-Vane/Bitcoin-Classic/releases/download/v1.0.0/Bitcoin-Classic-Setup.exe"
GITHUB_URL     = "https://github.com/Marcus-Vane/Bitcoin-Classic"
TWITTER_URL    = "https://x.com/Btc_Classic_KOL"

# ── Tokenomics ───────────────────────────
TOTAL_SUPPLY        = 21_000_000
INITIAL_REWARD      = 50
HALVING_INTERVAL    = 210_000

# ── Auto-alert interval (seconds) ────────
BLOCK_POLL_INTERVAL = 60   # check every 60s
