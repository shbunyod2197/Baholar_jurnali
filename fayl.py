JURNAL_FAYLI = "jurnal.txt"
HISOBOT_FAYLI = "hisobot.txt"


def yuklash():
    jurnal = {}
    try:
        with open(JURNAL_FAYLI, "r", encoding="utf-8") as fayl:
            for qator in fayl:
                try:
                    ism, matn = qator.strip().split(";")
                    baholar = []
                    for baho in matn.split():
                        baholar.append(int(baho))
                    jurnal[ism] = baholar
                except ValueError:
                    print("Noto'g'ri qator o'tkazib yuborildi.")
    except FileNotFoundError:
        print("Saqlangan jurnal yo'q, yangisi ochildi.")
    return jurnal


def saqlash(jurnal):
    with open(JURNAL_FAYLI, "w", encoding="utf-8") as fayl:
        for ism, baholar in jurnal.items():
            matn = ""
            for baho in baholar:
                matn += str(baho) + " "
            fayl.write(f"{ism};{matn.strip()}\n")


def hisobot_yozish(natijalar):
    if len(natijalar) == 0:
        return

    with open(HISOBOT_FAYLI, "w", encoding="utf-8") as fayl:
        fayl.write("TALABALAR REYTINGI\n\n")
        for orin, natija in enumerate(natijalar, 1):
            ball, ism = natija
            fayl.write(f"{orin}. {ism} - {ball}\n")
    print(f"Hisobot {HISOBOT_FAYLI} fayliga yozildi.")
