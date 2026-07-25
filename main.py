import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"تم تشغيل البوت: {bot.user}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    if message.content == "ميو":
        await message.channel.send("نسمسممنمم")

    elif message.content == "بخ":
        await message.channel.send("اياياياياييييي")

    elif message.content == "نومني":
        await message.channel.send("يلا تنام يلا تنام واهديلك طور الحمام")

    elif message.content == "سارق":
        await message.channel.send("يالسروق")

    await bot.process_commands(message)
