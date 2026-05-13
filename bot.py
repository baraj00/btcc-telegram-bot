#!/usr/bin/env python3
# ─────────────────────────────────────────
#  BTCC Telegram Bot  — Main entry point
#  python-telegram-bot v20 (async)
# ─────────────────────────────────────────
import logging
import asyncio

from telegram import Update, BotCommand
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)
from telegram.constants import ParseMode
from apscheduler.schedulers.asyncio import AsyncIOScheduler

import config
import btcc_api
import messages

# ── Logging ───────────────────────────────
logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger("btcc-bot")

# ── State (for block alert dedup) ─────────
_last_known_block: int = 0


# ════════════════════════════════════════════
#  COMMAND HANDLERS
# ════════════════════════════════════════════

async def cmd_start(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    name = update.effective_user.first_name or "miner"
    await update.message.reply_text(
        messages.welcome(name),
        parse_mode=ParseMode.MARKDOWN_V2,
        disable_web_page_preview=True,
    )


async def cmd_stats(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    msg = await update.message.reply_text(
        messages.stats_loading(), parse_mode=ParseMode.MARKDOWN_V2
    )
    height = await btcc_api.get_block_count()
    if height is None:
        await msg.edit_text(messages.stats_error(), parse_mode=ParseMode.MARKDOWN_V2)
        return
    info = btcc_api.compute_halving_info(height)
    await msg.edit_text(
        messages.stats_success(
            height,
            info["current_reward"],
            info["blocks_left"],
            info["days_left"],
        ),
        parse_mode=ParseMode.MARKDOWN_V2,
        disable_web_page_preview=True,
    )


async def cmd_halving(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    msg = await update.message.reply_text(
        messages.stats_loading(), parse_mode=ParseMode.MARKDOWN_V2
    )
    height = await btcc_api.get_block_count()
    if height is None:
        await msg.edit_text(messages.stats_error(), parse_mode=ParseMode.MARKDOWN_V2)
        return
    info = btcc_api.compute_halving_info(height)
    await msg.edit_text(
        messages.halving_message(info),
        parse_mode=ParseMode.MARKDOWN_V2,
    )


async def cmd_mining(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        messages.mining_guide(),
        parse_mode=ParseMode.MARKDOWN_V2,
        disable_web_page_preview=True,
    )


async def cmd_download(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        messages.download_message(),
        parse_mode=ParseMode.MARKDOWN_V2,
        disable_web_page_preview=True,
    )


async def cmd_explorer(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        messages.explorer_message(),
        parse_mode=ParseMode.MARKDOWN_V2,
        disable_web_page_preview=False,
    )


async def cmd_community(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        messages.community_message(),
        parse_mode=ParseMode.MARKDOWN_V2,
        disable_web_page_preview=True,
    )


async def cmd_help(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        messages.help_message(),
        parse_mode=ParseMode.MARKDOWN_V2,
    )


# ════════════════════════════════════════════
#  AUTO BLOCK ALERT (scheduler job)
# ════════════════════════════════════════════

async def job_check_new_block(app: Application) -> None:
    global _last_known_block
    if not config.GROUP_CHAT_ID:
        return
    height = await btcc_api.get_block_count()
    if height is None:
        return
    if _last_known_block == 0:
        _last_known_block = height
        return
    if height > _last_known_block:
        info = btcc_api.compute_halving_info(height)
        try:
            await app.bot.send_message(
                chat_id=config.GROUP_CHAT_ID,
                text=messages.new_block_alert(height, info["current_reward"]),
                parse_mode=ParseMode.MARKDOWN_V2,
                disable_web_page_preview=True,
            )
        except Exception as e:
            logger.warning(f"Failed to send block alert: {e}")
        _last_known_block = height


# ════════════════════════════════════════════
#  STARTUP
# ════════════════════════════════════════════

async def post_init(app: Application) -> None:
    """Set bot commands menu visible in Telegram."""
    await app.bot.set_my_commands([
        BotCommand("start",     "👋 Bienvenue"),
        BotCommand("stats",     "📡 Stats réseau en direct"),
        BotCommand("halving",   "⚡ Countdown halving"),
        BotCommand("mining",    "⛏️ Guide de minage"),
        BotCommand("download",  "📥 Télécharger le wallet"),
        BotCommand("explorer",  "🔍 Block Explorer"),
        BotCommand("community", "🌍 Liens communauté"),
        BotCommand("help",      "❓ Aide"),
    ])
    logger.info("✅ Bot commands registered.")

    # ── Start block-alert scheduler ──
    if config.GROUP_CHAT_ID:
        scheduler = AsyncIOScheduler()
        scheduler.add_job(
            job_check_new_block,
            "interval",
            seconds=config.BLOCK_POLL_INTERVAL,
            args=[app],
        )
        scheduler.start()
        logger.info(f"⏱️  Block alert scheduler started (every {config.BLOCK_POLL_INTERVAL}s).")


def main() -> None:
    if not config.BOT_TOKEN:
        raise ValueError("❌ BOT_TOKEN is not set. Check your .env file.")

    app = (
        Application.builder()
        .token(config.BOT_TOKEN)
        .post_init(post_init)
        .build()
    )

    # Register handlers
    app.add_handler(CommandHandler("start",     cmd_start))
    app.add_handler(CommandHandler("stats",     cmd_stats))
    app.add_handler(CommandHandler("halving",   cmd_halving))
    app.add_handler(CommandHandler("mining",    cmd_mining))
    app.add_handler(CommandHandler("download",  cmd_download))
    app.add_handler(CommandHandler("explorer",  cmd_explorer))
    app.add_handler(CommandHandler("community", cmd_community))
    app.add_handler(CommandHandler("help",      cmd_help))

    logger.info("🚀 BTCC Bot is running...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
