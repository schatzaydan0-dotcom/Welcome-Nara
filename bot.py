import discord
from discord.ext import commands

# ─── Configuration ───────────────────────────────────────────
TOKEN = "MTUwNDc2NTExOTE5NDk4ODYwNA.GrXdcL.FU4fcROXp8bO06LDnfo24ZX5U_sGFOvgFlUyFY"

SALON_1 = 1493697601101500566
SALON_2 = 1493934899520999565

# ─── Intents ─────────────────────────────────────────────────
intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# ─── Message DM ──────────────────────────────────────────────
def get_dm_message():
    return (
        "🎉 **Salut et bienvenue sur Nara🌸 !**\n\n"
        "Merci d'avoir rejoint la communauté 💫\n"
        "Avant de discuter, merci de prendre connaissance du règlement "
        "afin que tout se passe bien pour tout le monde.\n\n"
        "📜 **Quelques règles importantes :**\n\n"
        "🤝 Respect obligatoire envers tous les membres\n"
        "💬 Aucun propos haineux, raciste ou insultant\n"
        "🚫 Pas de spam ni de publicité\n"
        "🔞 Aucun contenu NSFW ou choquant\n"
        "📌 Utilisez les bons salons\n"
        "🛡️ Respectez le staff et les décisions prises\n\n"
        "Le règlement complet est disponible sur le serveur 👀\n\n"
        "Amuse-toi bien parmi nous sur **Nara🌸** ✨"
    )

# ─── Événement : membre qui rejoint ──────────────────────────
@bot.event
async def on_member_join(member):
    guild = member.guild
    member_count = guild.member_count

    # Message public (même texte dans les 2 salons)
    message_public = (
        f"Souhaitez la bienvenue à {member.mention} sur **Nara🌸**, "
        f"nous sommes maintenant **{member_count}** ! 🌸"
    )

    # Envoi dans le salon 1
    salon1 = guild.get_channel(SALON_1)
    if salon1:
        await salon1.send(message_public)

    # Envoi dans le salon 2
    salon2 = guild.get_channel(SALON_2)
    if salon2:
        await salon2.send(message_public)

    # Envoi du DM avec les règles
    try:
        await member.send(get_dm_message())
    except discord.Forbidden:
        # Le membre a ses DM désactivés, on ignore silencieusement
        pass

# ─── Démarrage du bot ────────────────────────────────────────
@bot.event
async def on_ready():
    print(f"✅ Bot connecté en tant que {bot.user}")

bot.run(TOKEN)