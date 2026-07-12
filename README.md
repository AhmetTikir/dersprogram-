# Ders Programı Ve Ders Bilgisi botu
Ders programı botu size sınıfınızın ders programını ve istediğiniz dersin öğretmenini söyleyen bir discord botudur.

## Araçlar
- Sadece Python ve SQL kullanılarak yapılan bir çalışmadır.

- Destek olarak Geminidan yardım alınmıştır.

## Kurulum 
- Kurulum için bu kodu kendi botunuza klonlayıp invite urlsini arama motoruna yapıştırarak kendi botunuzu ekleyebilirsiniz.

- Kendi bot tokeninizi "config.py" dosyasına eklemeyi unutmayın!

- discord.py kütüphanesini kurmak için terminale "pip install discord" yapıştırmanız da gerekmetedir.

- images klasörüne kendi ders programınızı eklemeyi unutmayın!

## Kullanım 
- Botu discord sunucunuza eklediğinizde "!info" komutu ile botun sahip olduğu komutları görebilirsiniz.

- !program: 9,10,11 ve 12. sınıfların ders programını atar.

- !tutor <ders_ismi>: girilen dersin öğretmenini söyler.

## Proje yapısı
- bot.py: Botun çalışmasını sağlar.

- config.py: Botun Tokenini alır.

- logic.py: Veritabanının yapısını ayarlar.