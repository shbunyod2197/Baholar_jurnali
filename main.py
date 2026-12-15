from fayl import yuklash, saqlash, hisobot_yozish
from jurnal import talaba_qoshish, baho_qoshish, korsatish, reyting, guruhlash, ochirish

MENYU = (
    "1. Talaba qo'shish",
    "2. Baho qo'yish",
    "3. Jurnalni ko'rish",
    "4. Reyting",
    "5. A'lochilar va qarzdorlar",
    "6. Talabani o'chirish",
    "7. Hisobotni faylga yozish",
    "0. Chiqish",
)


def menyuni_chiqar():
    print("\n=== BAHOLAR JURNALI ===")
    for band in MENYU:
        print(band)


def main():
    jurnal = yuklash()

    while True:
        menyuni_chiqar()
        tanlov = input("Tanlang: ").strip()

        match tanlov:
            case "1":
                talaba_qoshish(jurnal)
            case "2":
                baho_qoshish(jurnal)
            case "3":
                korsatish(jurnal)
            case "4":
                for orin, natija in enumerate(reyting(jurnal), 1):
                    print(f"{orin}. {natija[1]:<20} {natija[0]}")
            case "5":
                guruhlash(jurnal)
            case "6":
                ochirish(jurnal)
            case "7":
                hisobot_yozish(reyting(jurnal))
            case "0":
                print("Xayr!")
                break
            case _:
                print("Bunday bo'lim yo'q.")

        if tanlov in ("1", "2", "6"):
            saqlash(jurnal)


main()
