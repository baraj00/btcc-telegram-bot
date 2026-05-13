# ─────────────────────────────────────────
#  BTCC Bot — Message templates
# ─────────────────────────────────────────
import config


def welcome(first_name: str) -> str:
    return (
        f"👋 *Bienvenue {first_name} !*\n"
        "━━━━━━━━━━━━━━━━━━━━━━━\n"
        "⚡ *BTCC — Bitcoin Classic Bot*\n"
        "━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        "🪙 Bitcoin-Classic \(BTCC\) est une version décentralisée\n"
        "de Bitcoin, accessible à tous via le minage CPU\.\n\n"
        "*Commandes disponibles :*\n"
        "┣ /stats — Stats du réseau en direct\n"
        "┣ /halving — Countdown prochain halving\n"
        "┣ /mining — Guide de minage\n"
        "┣ /download — Télécharger le wallet\n"
        "┣ /explorer — Block Explorer\n"
        "┣ /community — Liens communauté\n"
        "┗ /help — Aide complète\n\n"
        "🚀 *Commence à miner dès aujourd'hui\!*"
    )


def stats_loading() -> str:
    return "⏳ *Récupération des données réseau\.\.\.*"


def stats_success(height: int, reward: float, blocks_left: int, days_left: int) -> str:
    return (
        "📡 *BTCC — Stats Réseau en Direct*\n"
        "━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"📦 Bloc actuel : `{height:,}`\n"
        f"💰 Récompense bloc : `{reward} BTCC`\n"
        f"⏳ Prochain halving dans : `{blocks_left:,} blocs \({days_left}j\)`\n"
        f"🔗 Supply max : `21,000,000 BTCC`\n"
        "━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"🌐 [Voir l'Explorer]({config.EXPLORER_URL})"
    )


def stats_error() -> str:
    return (
        "⚠️ *Impossible de contacter le réseau BTCC\.*\n"
        "Réessaie dans quelques instants ou vérifie :\n"
        f"🌐 {config.EXPLORER_URL}"
    )


def halving_message(info: dict) -> str:
    bar_total  = 20
    interval   = config.HALVING_INTERVAL
    filled     = int((1 - info["blocks_left"] / interval) * bar_total)
    bar        = "█" * filled + "░" * (bar_total - filled)
    pct        = round((1 - info["blocks_left"] / interval) * 100, 1)
    return (
        "⚡ *BTCC — Halving Countdown*\n"
        "━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"🏅 Ère actuelle : `#{info['era'] + 1}`\n"
        f"💰 Récompense actuelle : `{info['current_reward']} BTCC`\n"
        f"💎 Prochaine récompense : `{info['current_reward'] / 2} BTCC`\n\n"
        f"📦 Bloc halving : `{info['next_halving_block']:,}`\n"
        f"🔢 Blocs restants : `{info['blocks_left']:,}`\n"
        f"⏳ Estimé dans : `{info['days_left']}j {info['hours_left']}h`\n\n"
        f"Progression :\n`[{bar}] {pct}%`\n"
        "━━━━━━━━━━━━━━━━━━━━━━━\n"
        "_Intervalle de halving : 210,000 blocs \(~4 ans\)_"
    )


def mining_guide() -> str:
    return (
        "⛏️ *Guide de Minage BTCC*\n"
        "━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        "*Étape 1 — Télécharger le wallet*\n"
        f"👉 [Bitcoin\-Classic\-Setup\.exe]({config.DOWNLOAD_URL})\n\n"
        "*Étape 2 — Installer*\n"
        "📂 Recommandé : installe sur le disque D: ou E:\n"
        "🖱️ Un raccourci sera créé sur le bureau\n\n"
        "*Étape 3 — Synchroniser*\n"
        "⏳ Au premier lancement, la blockchain se synchronise\n"
        "☕ Attends que la synchro soit complète\n\n"
        "*Étape 4 — Créer un wallet*\n"
        "👆 Clique sur *\"Créer un nouveau wallet\"*\n\n"
        "*Étape 5 — Miner\!*\n"
        "🚀 Clique sur *\"Démarrer le minage\"*\n"
        "💼 Un wallet *miner* est créé automatiquement\n"
        "👁️ Switche sur le wallet miner \(coin haut\-droite\)\n\n"
        "*⚠️ Sécurité*\n"
        "🔐 Sauvegarde ton fichier *\.dat* — c'est ta clé privée\n"
        "🚫 Ne partage jamais ce fichier\n"
        "━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"📂 [Code Source]({config.GITHUB_URL}) — 100% Open Source"
    )


def download_message() -> str:
    return (
        "📥 *Télécharger Bitcoin\-Classic*\n"
        "━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        f"🖥️ *Windows* — [Bitcoin\-Classic\-Setup\.exe]({config.DOWNLOAD_URL})\n\n"
        "✅ Installation directe, miner intégré\n"
        "✅ Interface graphique simple\n"
        "✅ CPU mining friendly\n\n"
        f"📂 [Code source GitHub]({config.GITHUB_URL})\n"
        "_Tout le code est open source et auditable_"
    )


def explorer_message() -> str:
    return (
        "🔍 *BTCC Block Explorer*\n"
        "━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        "Explore la blockchain en temps réel :\n"
        "• Blocs minés\n"
        "• Transactions\n"
        "• Adresses wallets\n"
        "• Stats réseau\n\n"
        f"👉 [{config.EXPLORER_URL}]({config.EXPLORER_URL})"
    )


def community_message() -> str:
    return (
        "🌍 *Communauté BTCC*\n"
        "━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        f"🐦 *Twitter CN* : [Btc\_Classic\_KOL]({config.TWITTER_URL})\n"
        f"💻 *GitHub* : [Bitcoin\-Classic]({config.GITHUB_URL})\n"
        f"🔍 *Explorer* : [explorer\.bitcoin\-classic\.net]({config.EXPLORER_URL})\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━\n"
        "_Rejoins la communauté et partage tes blocs minés\!_ 🚀"
    )


def help_message() -> str:
    return (
        "❓ *BTCC Bot — Aide*\n"
        "━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        "*/start* — Message de bienvenue\n"
        "*/stats* — Stats réseau en direct \(bloc, récompense, halving\)\n"
        "*/halving* — Countdown animé vers le prochain halving\n"
        "*/mining* — Guide complet pour commencer à miner\n"
        "*/download* — Lien de téléchargement du wallet\n"
        "*/explorer* — Accès direct au block explorer\n"
        "*/community* — Tous les liens de la communauté\n"
        "*/help* — Affiche cette aide\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━\n"
        "💡 _Le bot envoie aussi des alertes automatiques\n"
        "lors de nouveaux blocs importants\!_"
    )


def new_block_alert(height: int, reward: float) -> str:
    return (
        "🆕 *Nouveau Bloc BTCC Miné\!*\n"
        "━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"📦 Hauteur : `#{height:,}`\n"
        f"💰 Récompense : `{reward} BTCC`\n"
        f"🔗 [Voir sur l'Explorer]({config.EXPLORER_URL}/block/{height})\n"
        "━━━━━━━━━━━━━━━━━━━━━━━\n"
        "⛏️ _Tu mines aussi\? Lance `/mining` pour commencer\!_"
    )
