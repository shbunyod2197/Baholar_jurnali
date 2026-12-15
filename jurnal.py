BAHOLAR = (2, 3, 4, 5)


def ism_sora():
    while True:
        ism = input("Talaba ismi: ").strip()
        if ism != "" and ";" not in ism:
            return ism
        print("Ism noto'g'ri kiritildi.")


def talaba_topish(jurnal, qidirilgan):
    for ism in jurnal:
        if ism.lower() == qidirilgan.lower():
            return ism
    return None


def ortacha(baholar):
    if len(baholar) == 0:
        return 0
    return round(sum(baholar) / len(baholar), 2)


def talaba_qoshish(jurnal):
    ism = ism_sora()
    if talaba_topish(jurnal, ism) is None:
        jurnal[ism] = []
        print(f"{ism} qo'shildi.")
    else:
        print("Bu talaba allaqachon bor.")


def baho_qoshish(jurnal):
    ism = talaba_topish(jurnal, ism_sora())
    if ism is None:
        print("Bunday talaba yo'q.")
        return

    print("Baholarni kiriting, tugatish uchun Enter bosing.")
    while True:
        matn = input("Baho: ").strip()
        if matn == "":
            break

        try:
            baho = int(matn)
        except ValueError:
            print("Faqat son kiriting.")
            continue

        if baho in BAHOLAR:
            jurnal[ism].append(baho)
        else:
            print("Baho 2 dan 5 gacha bo'ladi.")


def korsatish(jurnal):
    if len(jurnal) == 0:
        print("Jurnal bo'sh.")

    for ism in sorted(jurnal):
        baholar = jurnal[ism]
        if len(baholar) == 0:
            print(f"{ism:<20} baho yo'q")
        else:
            print(f"{ism:<20} {baholar}  o'rtacha: {ortacha(baholar)}")


def reyting(jurnal):
    natijalar = []
    for ism, baholar in jurnal.items():
        if len(baholar) > 0:
            natijalar.append((ortacha(baholar), ism))

    natijalar.sort(reverse=True)
    if len(natijalar) == 0:
        print("Hali baholar yo'q.")
    return natijalar


def guruhlash(jurnal):
    baholanganlar = set()
    alochilar = set()
    qarzdorlar = set()

    for ism, baholar in jurnal.items():
        if len(baholar) == 0:
            continue
        baholanganlar.add(ism)
        if 2 in baholar:
            qarzdorlar.add(ism)
        elif ortacha(baholar) >= 4.5:
            alochilar.add(ism)

    royxatni_chiqar("A'lochilar", alochilar)
    royxatni_chiqar("2 bahosi borlar", qarzdorlar)
    royxatni_chiqar("Qolganlar", baholanganlar - alochilar - qarzdorlar)


def royxatni_chiqar(sarlavha, ismlar):
    if len(ismlar) == 0:
        print(f"{sarlavha}: yo'q")
    else:
        print(f"{sarlavha}: {', '.join(sorted(ismlar))}")


def ochirish(jurnal):
    ism = talaba_topish(jurnal, ism_sora())
    if ism is None:
        print("Bunday talaba yo'q.")
    else:
        del jurnal[ism]
        print(f"{ism} o'chirildi.")
