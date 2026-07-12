import discord
from discord.ext import commands
from config import Token
from logic import Database_manager

db = Database_manager()

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.command()
async def info(ctx):
    await ctx.send("Merhaba ben ders programı botu kodlarım; !program: 9,10,11 ve 12. sınıfların ders programını atar , !tutor <ders_ismi>: girilen dersin öğretmenini söyler")

# Sınıf seçim butonlarının yer alacağı görünüm (View) sınıfı
class SinifSecimGörünümü(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None) # Butonların süresinin dolmaması için

    @discord.ui.button(label="9. Sınıf", style=discord.ButtonStyle.primary, custom_id="sinif_9")
    async def buton_9(self, interaction: discord.Interaction, button: discord.ui.Button):
        program = db.select_program("9")
        program_file = discord.File(program)
        await interaction.response.send_message("9. Sınıf ders programı başarıyla atandı!", ephemeral=True,file=program_file)

    @discord.ui.button(label="10. Sınıf", style=discord.ButtonStyle.success, custom_id="sinif_10")
    async def buton_10(self, interaction: discord.Interaction, button: discord.ui.Button):
        program = db.select_program("10")
        program_file=discord.File(program)
        await interaction.response.send_message("10. Sınıf ders programı başarıyla atandı!", ephemeral=True,file=program_file)

    @discord.ui.button(label="11. Sınıf", style=discord.ButtonStyle.danger, custom_id="sinif_11")
    async def buton_11(self, interaction: discord.Interaction, button: discord.ui.Button):
        program = db.select_program("11")
        program_file = discord.File(program)
        await interaction.response.send_message("11. Sınıf ders programı başarıyla atandı!", ephemeral=True,file=program_file)

    @discord.ui.button(label="12. Sınıf", style=discord.ButtonStyle.secondary, custom_id="sinif_12")
    async def buton_12(self, interaction: discord.Interaction, button: discord.ui.Button):
        program = db.select_program("12")
        program_file = discord.File(program)
        # 12. sınıflar için ayrı bir mesaj dönebilir veya programı tetikleyebilirsin
        await interaction.response.send_message("12. Sınıf (YKS Hazırlık) ders programı başarıyla atandı!", ephemeral=True,file=program_file)

@bot.command()
async def program(ctx):
    # Komut yazıldığında 4 butonu içeren mesajı göndeririz
    view = SinifSecimGörünümü()
    await ctx.send("Lütfen ders programını görmek istediğiniz sınıfı seçin:", view=view)

@bot.command()
async def tutor(ctx,ders_adi:str):
    info = db.select_data(ders_adi)
    await ctx.send(info)

bot.run(Token)