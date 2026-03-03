import os
import discord
import requests
from dotenv import load_dotenv
from discord.ext import commands, tasks

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

intents = discord.Intents.default()
intents.message_content = True 
bot = commands.Bot(command_prefix='!', intents=intents)

# Cấu hình radar cảnh báo
TARGET_COIN = "bitcoin"
ALERT_CHANNEL_ID = 1390387727740047513
last_price = None

def get_crypto_trending():
    try:
        url = "https://api.coingecko.com/api/v3/search/trending"
        data = requests.get(url, timeout=10).json()
        msg = "🚀 **Top 5 Crypto Xu Hướng:**\n"
        for i, coin in enumerate(data['coins'][:5]):
            c = coin['item']
            msg += f"{i+1}. **{c['name']}** ({c['symbol']})\n"
        return msg
    except:
        return "❌ Lỗi lấy dữ liệu xu hướng."

def get_coin_price(coin_id):
    try:
        coin_id = coin_id.lower()
        url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin_id}&vs_currencies=usd&include_24hr_change=true"
        data = requests.get(url, timeout=10).json()
        if coin_id not in data: return None
        
        price = data[coin_id]['usd']
        change = data[coin_id]['usd_24h_change']
        icon = "📈" if change > 0 else "📉"
        
        return {
            "msg": f"🪙 **{coin_id.upper()}**\n💵 Giá: **${price:,.2f}**\n{icon} 24h: **{change:.2f}%**",
            "price": price
        }
    except:
        return None

@tasks.loop(minutes=10)
async def auto_price_alert():
    global last_price
    await bot.wait_until_ready()
    channel = bot.get_channel(ALERT_CHANNEL_ID)
    if not channel: return

    data = get_coin_price(TARGET_COIN)
    if data:
        current_price = data['price']
        if last_price is not None:
            change_pct = ((current_price - last_price) / last_price) * 100
            if abs(change_pct) >= 1.0:
                status = "PUMP 📈" if change_pct > 0 else "DUMP 📉"
                await channel.send(f"🚨 **{TARGET_COIN.upper()} {status}**\nBiến động: **{change_pct:.2f}%**\nGiá hiện tại: **${current_price:,.2f}**")
        last_price = current_price

@bot.event
async def on_ready():
    print(f'✅ Bot {bot.user} online!')
    if not auto_price_alert.is_running():
        auto_price_alert.start()

@bot.command()
async def trending(ctx):
    await ctx.send(get_crypto_trending())

@bot.command()
async def price(ctx, coin: str):
    data = get_coin_price(coin)
    await ctx.send(data['msg'] if data else f"❌ Không tìm thấy `{coin}`")

@bot.command()
async def convert(ctx, amount: float, coin: str):
    data = get_coin_price(coin)
    if data:
        total = amount * data['price']
        await ctx.send(f"🧮 **{amount} {coin.upper()}** = **${total:,.2f} USD**")
    else:
        await ctx.send("❌ Lỗi quy đổi.")

@bot.command()
async def menu(ctx):
    embed = discord.Embed(title="🤖 Crypto Bot Menu", color=0x00ff00)
    embed.add_field(name="🔥 `!trending`", value="Top xu hướng", inline=True)
    embed.add_field(name="💵 `!price <coin>`", value="Xem giá hiện tại", inline=True)
    embed.add_field(name="🧮 `!convert <số> <coin>`", value="Tính giá trị USD", inline=False)
    embed.set_footer(text="Cảnh báo tự động mỗi 10 phút nếu biến động > 1%")
    await ctx.send(embed=embed)

bot.run(TOKEN)