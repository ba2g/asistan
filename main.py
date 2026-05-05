import os
from gtts import gTTS
import trafik
import hava

def asistan_baslat():
    print("Veriler çekiliyor... İki farklı siteye bağlanılıyor, lütfen bekleyin.")
    
    derece = hava.dereceyi_cek()
    sure = trafik.sureyi_cek()
    
    if derece and sure:
        # Metni temizleyelim (derece içindeki gereksiz boşluklar için)
        derece = derece.replace("\n", " ").strip()
        
        metin = f"Günaydın! AccuWeather'a göre hava şu an {derece}. "
        metin += f"Google Haritalar üzerinden seçtiğin rotada yolculuk süren ise {sure}. "
        metin += "Hazırsan çıkalım!"
        
        print(f"\n[ACCUWEATHER]: {derece}")
        print(f"[GOOGLE MAPS]: {sure}")
        
        tts = gTTS(text=metin, lang='tr')
        tts.save("gunluk_rapor.mp3")
        os.startfile("gunluk_rapor.mp3")
    else:
        print("Hata: Bilgilerden biri veya ikisi çekilemedi. XPath'leri kontrol etmelisin.")

if __name__ == "__main__":
    asistan_baslat()