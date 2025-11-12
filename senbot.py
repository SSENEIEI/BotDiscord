import discord, os, json
from discord.ext import commands

import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)


with open('safety-settings.json', 'r') as f:
   safetySettings = json.load(f)
   #print(safetySettings)

genai.configure(api_key=os.environ['GEMINI_API_KEY'])
model = genai.GenerativeModel('gemini-pro', safety_settings=safetySettings)

async def generate_response_async(message_content):
  try:
    response = model.generate_content(str(message_content))
    return response.text
  except Exception as error:
    print(f"Error during model generation: {error}")
    raise  # Re-raise to allow handling in calling code



@client.event
async def on_ready():
    print(f"Logged in as: {client.user.name}!")


# @bot.command(name = "SennyBOT")
# async def SennyBOT(ctx: commands.Context, *, prompt: str):
#     try:
#         response = model.generate_content(prompt)
#         await ctx.reply(response.text)
#     except Exception as e:
#         print(f"Error generating content: {e}")
#         await ctx.reply(f"Sorry, I encountered an error. Please try again later.")


@client.event
async def on_message(message):
    if message.author == client.user:
        return
    elif message.channel.id in [1221894847011754005]:
        #userName = message.global_name

        async with message.channel.typing():
            print(f"Message received from {message.author.name}: {message.content}")
            response = await generate_response_async(str(message.content))
            print(f"Reply: {response}")
            await message.channel.send(response[:1999])

client.run(os.environ['DISCORD_TOKEN'])