import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os
import Webserver

load_dotenv()
token = os.getenv("DISCORD_TOKEN")

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.messages = True

bot = commands.Bot(command_prefix= '!', intents=intents)

list_commands = ("!poll", "abc")
list_Gswearwords = ["Hure", "hure", "Hurensohn", "hurensoh", "bastard", "Bastard", "Schlampe", "schlampe", "Fotze", "fotze", "Nutte", "nutte", "Penis"]
list_swearwords = ["shit", "Shit", "fuck", "Fuck", "fucking", "Fucking", "Bitch", "bitch", "Whore", "whore", "blyat", "Kurwa", "Kurva", "kurwa", "cringe", "cum"]
list_oftenuse = ["Nigga", "nigga", "Nigger", "nigger", "Niga", "niga", "Niger", "niger", "ni**a", "n**ga", "Ni**a", "N**ga", "Blackhead", "blackhead"]
list_leftextreme = ["Bella Ciao", "bella ciao", "Bella ciao", "bella", "Ciao", "Facist", "die Facist", "facist", "racist", "Racist", "fascism", "Ddr war Gut", "Alerta Antifascista", "alerta Antifascista", "Alerta", "alerta"]
list_rightextrem = ["Sieg fHeil", "sieg heil", "Sieg heil", "sieg Heil", "Heil Hitler", "Heil hitler", "heil Hitler", "heil hitler", "Hitler did nothing wrong", "hitler did nothing wrong", "KZ", "die jew", "hate Jews", "hate Juice", "hate jews", "hate juice"]
A_role = "Artist"
B_role = "Builder"
C_role = "Create_Expert"
Admin = "Admin"
@bot.event
async def on_ready():
    print(f"We are ready to take back our Land, {bot.user.name}")

@bot.event
async def on_member_join(member):
    await member.create_dm(f"Welcome to the Server {member.name} :)!")

@bot.event
async def on_message(message):


    for word in list_Gswearwords + list_swearwords + list_leftextreme + list_rightextrem:
        if message.author == bot.user:
            return
        if word.lower() in message.content.lower():
            await message.delete()
            await message.channel.send(f"{message.author.mention} Es tut mir leid, aber das Wort: {word} ist auf dem Server nicht Erlaubt!")
    await bot.process_commands(message)

@bot.command()
async def dm(ctx, *, msg):
    await ctx.author.send(f"you said {msg}")

@bot.command()
async def info(message):
    await message.send(f"This is reply to your message {message.author.mention} Swearwords and extreme Politcal phrases or word are striclly forbidden.")

@bot.command()
async def poll(ctx, *, question):
    embed = discord.Embed(title="Umfrage", description=question, color=discord.Color.green())
    poll_message = await ctx.send(embed=embed)
    await poll_message.add_reaction("👍")
    await poll_message.add_reaction("👎")

@bot.command()
@commands.has_role(Admin)
async def secret(ctx):
    await ctx.send("Welcome to the club")

@secret.error
async def secret_error(ctx, error):
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send(f"Sorry, {ctx.author.mention} is not allowed to do that.")

@bot.command()
async def assigna(ctx):
    role = discord.utils.get(ctx.guild.roles, name=A_role)
    if role:
        await ctx.author.add_roles(role)
        await ctx.send(f"{ctx.author.mention} is now assigned to {A_role}!")
    else:
        await ctx.send("Role dosn't exist")

@bot.command()
async def assignb(ctx):
    role = discord.utils.get(ctx.guild.roles, name=B_role)
    if role:
        await ctx.author.add_roles(role)
        await ctx.send(f"{ctx.author.mention} is now assigned to {B_role}!")
    else:
        await ctx.send("Role dosn't exist")

@bot.command()
async def assignc(ctx):
    role = discord.utils.get(ctx.guild.roles, name=C_role)
    if role:
        await ctx.author.add_roles(role)
        await ctx.send(f"{ctx.author.mention} is now assgined to {C_role}!")
    else:
        await ctx.send("Role dosn't exist")

async def on_member_remove(member):
    await member.remove_roles(member.guild.default_role)
    await member.create_dm(f"We are sad you left us {member.name} :(")

Webserver.keep_alive()

bot.run(token, log_handler=handler, log_level=logging.DEBUG)