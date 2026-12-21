# SOL SYSTEM DASHBOARD V4 PRO
Separate Flask dashboard project. Deploy on Render with Dockerfile.
Environment variables: FLASK_SECRET_KEY, BOT_API_KEY.
Dashboard config API is protected by shared BOT_API_KEY and read by bot every 15 seconds.
This starter currently has no Discord OAuth/server-user authentication; do not expose it publicly
with sensitive controls until authentication and per-guild authorization are added.
UI provides embed settings, feature switches and basic command enable toggles.
Some module switches are configuration scaffolding and do not yet implement full feature behavior.
