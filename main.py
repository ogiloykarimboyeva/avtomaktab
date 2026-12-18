class Instruktor:
    def __init__(self, ism, tajriba):
        self.ism = ism
        self.tajriba = tajriba

    def info(self):
        return f"Instruktor: {self.ism} (Tajriba: {self.tajriba} yil)"


class Kursant:
    def __init__(self, ism, yosh, instruktor):
        self.ism = ism
        self.yosh = yosh
        self.instruktor = instruktor
        self.nazariy_ball = 0
        self.amaliy_ball = 0

    def ball_kiritish(self, nazariy, amaliy):
        self.nazariy_ball = nazariy
        self.amaliy_ball = amaliy

    def holatni_aniqlash(self):
        # Ikkala imtihondan ham kamida 70 ball olsa "O'tdi"
        if self.nazariy_ball >= 70 and self.amaliy_ball >= 70:
            return "O'tdi ✅"
        else:
            return "O'tmadi ❌"

    def natija(self):
        print("-" * 35)
        print(f"Kursant: {self.ism} ({self.yosh} yosh)")
        print(f"{self.instruktor.info()}")
        print(f"Nazariy ball: {self.nazariy_ball}/100")
        print(f"Amaliy ball:  {self.amaliy_ball}/100")
        print(f"Holati:       {self.holatni_aniqlash()}")
        print("-" * 35)


# --- ASOSIY DASTUR (KONSOL) ---
def main():
    instruktorlar = [
        Instruktor("Sardor Aliyev", 5),
        Instruktor("Jasur Karimov", 8)
    ]
    kursantlar = []

    while True:
        print("\n=== AVTOMAKTAB TIZIMI ===")
        print("1. Yangi kursant qo'shish va ball kiritish")
        print("2. Barcha kursantlar natijasini ko'rish")
        print("3. Instruktorlar ro'yxati")
        print("0. Chiqish")

        tanlov = input("Bo'limni tanlang: ")

        if tanlov == "1":
            ism = input("Kursant ismi: ")
            yosh = int(input("Yoshi: "))

            print("\nInstruktorni tanlang:")
            for i, inst in enumerate(instruktorlar, 1):
                print(f"{i}. {inst.info()}")

            inst_raqam = int(input("Instruktor raqami: ")) - 1
            tanlangan_instruktor = instruktorlar[inst_raqam]

            nazariy = int(input("Nazariy imtihon bali (0-100): "))
            amaliy = int(input("Amaliy imtihon bali (0-100): "))

            yangi_kursant = Kursant(ism, yosh, tanlangan_instruktor)
            yangi_kursant.ball_kiritish(nazariy, amaliy)
            kursantlar.append(yangi_kursant)

            print("\n✅ Kursant saqlandi!")
            yangi_kursant.natija()

        elif tanlov == "2":
            if not kursantlar:
                print("\nHozircha kursantlar yo'q.")
            else:
                print("\n--- BARCHA NATIJALAR ---")
                for k in kursantlar:
                    k.natija()

        elif tanlov == "3":
            print("\n--- INSTRUKTORLAR ---")
            for inst in instruktorlar:
                print(inst.info())

        elif tanlov == "0":
            print("Dastur yakunlandi.")
            break
        else:
            print("Noto'g'ri tanlov, qaytadan urinib ko'ring.")


if __name__ == "__main__":
    main()
