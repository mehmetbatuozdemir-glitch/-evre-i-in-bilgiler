import discord
from discord.ext import commands
from botlogic import gen_pass
import os
import random
import requests
print(os.listdir('images'))
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba {bot.user}! Ben bir botum!')

@bot.command()
async def pasw(ctx):
    await ctx.send(gen_pass(10))

@bot.command()
async def recommand_anime(ctx):
    await ctx.send("recommand anime:jojos bizarre adventure")

@bot.command()
async def mem(ctx):
    img=random.choice(os.listdir("images"))
    with open(f'images/{img}', 'rb') as f:
        # Dönüştürülen Discord kütüphane dosyasını bu değişkende saklayalım!
        picture = discord.File(f)
   # Daha sonra bu dosyayı bir parametre olarak gönderebiliriz!
    await ctx.send(file=picture)

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']





@bot.command()
async def cevre(ctx): 
    helpfullguy =["BUNU BİLİYORUMUYDUN? CAM ŞİŞELER 4 BİN YILDA AYRIŞORMUŞ TOPRAK TA OoH MY GOD", 
                 "PLASTİK ŞİŞELER 600 YADA 500 YILDA YOK OLUYORMUŞ tabikide eğer o kadar doğada beklerse...",
                 "kağıtlar 2 ay ve eğer değişik bir kağıtsa 5 yıl kadar doğada kalabilirmiş sonra bay bay oluyolar",
                "Bir elma çöpünün doğada ayrışması yaklaşık **2 ay** sürer.", "Alüminyum teneke kutuların doğada tamamen yok olması **200 ile 500 yıl** arasında zaman alır.", "Tek kullanımlık bebek bezlerinin doğada ayrışması **500 yıl** kadar sürebilir."]

    jojo = random.choice(helpfullguy)
    await ctx.send(jojo)




bot.run("")
