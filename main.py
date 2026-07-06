import tkinter as tk
import feedparser
import requests
import io
import random
from PIL import Image, ImageTk

# ==================== KONFIGURACIJA ====================
# Ovde unesi svoj Pinterest username i naziv javnog boarda koji želiš da vrtiš
PINTEREST_USERNAME = "milenastan03"
PINTEREST_BOARD = "inspo"

# Interval menjanja slika u milisekundama (5000ms = 5 sekundi)
INTERVAL_MENJANJA = 5000


# =======================================================

class VisionBoardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Interaktivni Cyber Vision Board - Fullscreen")

        # Postavljamo tamnu estetiku pozadine
        self.root.configure(bg='#121212')

        # OTVARANJE PREKO CELOG EKRANA (FULLSCREEN)
        self.root.attributes('-fullscreen', True)

        # Prečica na tastaturi: Pritisni 'Escape' da izađeš iz fullscreen-a
        self.root.bind("<Escape>", lambda event: self.root.attributes("-fullscreen", False))
        # Prečica na tastaturi: Klikni bilo gde na ekranu da odmah promeniš sliku
        self.root.bind("<Button-1>", lambda event: self.prikazi_sledecu_sliku(rucno=True))

        # Labela koja će prikazivati sliku (centrirana preko celog ekrana)
        self.image_label = tk.Label(root, bg='#121212')
        self.image_label.pack(expand=True, fill='both')

        # Lista za privremeno čuvanje slika u RAM memoriji
        self.cached_images = []

        # ID tajmera koji koristimo da bismo mogli da ga resetujemo pri ručnom kliku
        self.tajmer_id = None

        # Pokrećemo učitavanje slika
        self.ucitaj_slike_sa_pinteresta()

        # Pokretanje vrteške
        if self.cached_images:
            self.prikazi_sledecu_sliku()
        else:
            self.image_label.config(
                text="Nema slika. Proveri internet, username ili da li je board javan.\n(Pritisni ESC za izlaz)",
                fg="white", font=("Arial", 16))

    def ucitaj_slike_sa_pinteresta(self):
        rss_url = f"https://www.pinterest.com/{PINTEREST_USERNAME}/{PINTEREST_BOARD}.rss"
        feed = feedparser.parse(rss_url)

        print("Povezujem se na Pinterest i punim privremeni keš...")

        for entry in feed.entries:
            description = entry.description
            try:
                start_idx = description.find('src="') + 5
                end_idx = description.find('"', start_idx)
                image_url = description[start_idx:end_idx]

                # Menjamo URL tako da vuče maksimalnu moguću rezoluciju sa Pinteresta (originals umesto 236x)
                image_url = image_url.replace('/236x/', '/originals/')

                response = requests.get(image_url)
                image_data = response.content

                img = Image.open(io.BytesIO(image_data))
                self.cached_images.append(img)

            except Exception as e:
                continue

        print(f"Uspešno učitano {len(self.cached_images)} slika u maksimalnoj rezoluciji!")

    def prikazi_sledecu_sliku(self, rucno=False):
        if not self.cached_images:
            return

        # Ako je korisnik kliknuo mišom, otkazujemo stari automatski tajmer da ne bi preskakao slike prebrzo
        if rucno and self.tajmer_id:
            self.root.after_cancel(self.tajmer_id)

        # Biramo nasumičnu sliku
        izabrana_slika = random.choice(self.cached_images)

        # Uzimamo trenutnu rezoluciju tvog ekrana
        ekran_sirina = self.root.winfo_screenwidth()
        ekran_visina = self.root.winfo_screenheight()

        # Originalne dimenzije slike
        slika_sirina, slika_visina = izabrana_slika.size

        # Računamo odnos (proporciju) kako bismo sliku povećali preko celog ekrana bez izobličenja
        odnos_sirine = ekran_sirina / slika_sirina
        odnos_visine = ekran_visina / slika_visina
        skala = min(odnos_sirine, odnos_visine)

        nova_sirina = int(slika_sirina * skala)
        nova_visina = int(slika_visina * skala)

        # SKALIRANJE I POVEĆANJE REZOLUCIJE:
        # Koristimo LANCZOS algoritam koji radi napredni antialiasing i rekonstrukciju piksela pri povećanju rezolucije
        img_resizovana = izabrana_slika.resize((nova_sirina, nova_visina), Image.Resampling.LANCZOS)

        # Konvertujemo za Tkinter
        tk_image = ImageTk.PhotoImage(img_resizovana)

        # Prikazujemo na ekranu
        self.image_label.config(image=tk_image)
        self.image_label.image = tk_image

        # Postavljamo novi tajmer za sledeću automatsku promenu
        self.tajmer_id = self.root.after(INTERVAL_MENJANJA, self.prikazi_sledecu_sliku)


if __name__ == "__main__":
    root = tk.Tk()
    app = VisionBoardApp(root)
    root.mainloop()