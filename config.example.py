# config.example.py
#
# This is a template for your credentials.
# ─────────────────────────────────────────────────────────────
# SETUP INSTRUCTIONS:
#   Windows : copy config.example.py config.py
#   Mac/Linux: cp config.example.py config.py
#
# Then open config.py and replace each placeholder with your real value.
# NEVER commit config.py — it is already listed in .gitignore.
# ─────────────────────────────────────────────────────────────

# Shodan API key
# get it from: https://account.shodan.io
SHODAN_API_KEY = "your_shodan_api_key_here"

# GitHub Personal Access Token
# get it from: https://github.com/settings/tokens
# required scope: public_repo (read-only is fine)
GITHUB_TOKEN = "your_github_token_here"

# neo4j AuraDBb connection details
# get these from: https://aura.neo4j.io after creating a free instance
# the URI starts with neo4j+s://
NEO4J_URI      = "neo4j+s://xxxxxxxx.databases.neo4j.io"
NEO4J_USER     = "neo4j"
NEO4J_PASSWORD = "your_auradb_password_here"