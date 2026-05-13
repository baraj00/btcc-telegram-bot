<p align="center">
  <img src="https://img.shields.io/badge/BTCC-Telegram%20Bot-orange?style=for-the-badge&logo=telegram"/>
  <img src="https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge&logo=python"/>
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge"/>
</p>

<h1 align="center">⚡ BTCC Telegram Bot</h1>
<p align="center">Bot communautaire officiel pour <strong>Bitcoin-Classic (BTCC)</strong></p>

---

## ✨ Fonctionnalités

| Commande | Description |
|---|---|
| `/start` | Message de bienvenue |
| `/stats` | Stats réseau en direct (bloc actuel, récompense, halving) |
| `/halving` | Countdown animé vers le prochain halving |
| `/mining` | Guide complet pour commencer à miner |
| `/download` | Lien de téléchargement du wallet |
| `/explorer` | Accès direct au block explorer |
| `/community` | Tous les liens de la communauté |
| `/help` | Aide complète |

🔔 **Alertes automatiques** : Le bot notifie le groupe à chaque nouveau bloc miné !

---

## 🚀 Installation (Guide complet)

### Étape 1 — Créer ton bot Telegram

1. Ouvre Telegram et cherche **@BotFather**
2. Tape `/newbot`
3. Donne un nom à ton bot (ex: `BTCC Community Bot`)
4. Donne un username (ex: `btcc_community_bot`)
5. **Copie le token** — tu en auras besoin

---

### Étape 2 — Installer sur Oracle Cloud (GRATUIT)

#### 2.1 Créer un compte Oracle Cloud Free
1. Va sur [cloud.oracle.com](https://cloud.oracle.com) → **"Start for free"**
2. Crée un compte (carte bancaire requise pour vérification, **0€ débité**)
3. Choisis la région la plus proche

#### 2.2 Créer une VM gratuite
1. Dans le dashboard → **"Compute"** → **"Instances"**
2. Clique **"Create Instance"**
3. Paramètres :
   - **Image** : Ubuntu 22.04
   - **Shape** : VM.Standard.A1.Flex (**Always Free**)
   - **CPU** : 1 | **RAM** : 6 GB
4. Télécharge ou génère une clé SSH
5. Clique **"Create"** → attends 2 minutes

#### 2.3 Se connecter à la VM
```bash
ssh -i ta_cle_privee.key ubuntu@IP_DE_TA_VM
```

---

### Étape 3 — Installer le bot sur la VM

```bash
# Mettre à jour le système
sudo apt update && sudo apt upgrade -y

# Installer Python et Git
sudo apt install python3 python3-pip git -y

# Cloner le bot
git clone https://github.com/baraj00/btcc-telegram-bot.git
cd btcc-telegram-bot

# Installer les dépendances
pip3 install -r requirements.txt

# Configurer les variables
cp .env.example .env
nano .env
```

Dans le fichier `.env`, remplis :
```
BOT_TOKEN=ton_token_botfather_ici
ADMIN_ID=ton_id_telegram  # optionnel
GROUP_CHAT_ID=id_de_ton_groupe  # pour les alertes auto
```

> 💡 **Obtenir ton GROUP_CHAT_ID** : Ajoute **@getmyid_bot** dans ton groupe Telegram

---

### Étape 4 — Lancer le bot en arrière-plan

```bash
# Installer screen pour garder le bot actif
sudo apt install screen -y

# Créer une session
screen -S btcc-bot

# Lancer le bot
python3 bot.py

# Détacher la session (le bot continue)
# Appuie sur : Ctrl+A puis D
```

#### Pour retrouver ton bot plus tard :
```bash
screen -r btcc-bot
```

---

### Étape 5 — Ajouter le bot dans ton groupe

1. Ouvre ton groupe Telegram
2. Clique sur le nom du groupe → **"Ajouter des membres"**
3. Cherche ton bot par son username
4. **Donne-lui le rôle Admin** (pour qu'il puisse envoyer des messages)

✅ **Ton bot est en ligne !**

---

## 📁 Structure du projet

```
btcc-telegram-bot/
├── bot.py          # Point d'entrée principal
├── btcc_api.py     # Appels API blockchain
├── messages.py     # Templates des messages
├── config.py       # Configuration
├── requirements.txt
├── .env.example    # Variables d'environnement
└── README.md
```

---

## 🔗 Liens BTCC

- 🌐 GitHub : [Marcus-Vane/Bitcoin-Classic](https://github.com/Marcus-Vane/Bitcoin-Classic)
- 🔍 Explorer : [explorer.bitcoin-classic.net](https://explorer.bitcoin-classic.net)
- 🐦 Twitter CN : [@Btc_Classic_KOL](https://x.com/Btc_Classic_KOL)

---

<p align="center">Made with ❤️ for the BTCC Community</p>
