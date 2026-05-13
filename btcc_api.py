# ─────────────────────────────────────────
#  BTCC Bot — Blockchain API helpers
# ─────────────────────────────────────────
import aiohttp
import config


async def _get(path: str) -> dict | None:
    """Generic async GET to the BTCC explorer API."""
    url = f"{config.EXPLORER_API}{path}"
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, timeout=aiohttp.ClientTimeout(total=8)) as r:
                if r.status == 200:
                    return await r.json(content_type=None)
    except Exception:
        pass
    return None


async def get_block_count() -> int | None:
    """Returns the current block height."""
    data = await _get("/blocks?limit=1")
    if data and isinstance(data, list) and data:
        return data[0].get("height")
    # fallback: try /status endpoint
    data = await _get("/status")
    if data:
        return data.get("blockcount") or data.get("blocks")
    return None


async def get_network_stats() -> dict | None:
    """Returns general network info."""
    data = await _get("/status")
    return data


async def get_latest_block() -> dict | None:
    """Returns the latest block data."""
    data = await _get("/blocks?limit=1")
    if data and isinstance(data, list):
        return data[0]
    return None


def compute_halving_info(height: int) -> dict:
    """Compute halving stats from current block height."""
    import config
    era            = height // config.HALVING_INTERVAL
    current_reward = config.INITIAL_REWARD / (2 ** era)
    next_halving   = (era + 1) * config.HALVING_INTERVAL
    blocks_left    = next_halving - height
    # ~10 min per block
    minutes_left   = blocks_left * 10
    days_left      = minutes_left // 1440
    hours_left     = (minutes_left % 1440) // 60
    return {
        "era": era,
        "current_reward": current_reward,
        "next_halving_block": next_halving,
        "blocks_left": blocks_left,
        "days_left": int(days_left),
        "hours_left": int(hours_left),
    }
