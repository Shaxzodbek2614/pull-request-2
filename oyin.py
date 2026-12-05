import math
import queue
import random
import threading
import time

VAQT_CHEGARASI = 30  # soniya


def _javoblarni_oqish(navbat):
    """Foydalanuvchi yozgan har bir qatorni navbatga qo'yadi.

    Alohida oqimda ishlaydi, shuning uchun foydalanuvchi javob yozmay
    turgan bo'lsa ham asosiy oqim vaqtni kuzatib turaveradi.
    """
    while True:
        try:
            navbat.put(input())
        except EOFError:
            navbat.put(None)
            return


def oyin():
    son = random.randint(1, 100)
    urinishlar = 0

    navbat = queue.Queue()
    threading.Thread(target=_javoblarni_oqish, args=(navbat,), daemon=True).start()

    print(f"1 dan 100 gacha son o'yladim. Uni topish uchun {VAQT_CHEGARASI} soniya vaqtingiz bor!")
    boshlanish = time.monotonic()

    while True:
        qolgan = VAQT_CHEGARASI - (time.monotonic() - boshlanish)
        if qolgan <= 0:
            break

        print(f"[{math.ceil(qolgan)} s qoldi] Taxminingiz: ", end="", flush=True)
        try:
            # Javobni faqat qolgan vaqt davomida kutamiz
            javob = navbat.get(timeout=qolgan)
        except queue.Empty:
            print()
            break

        if javob is None:
            print("\nO'yin to'xtatildi.")
            return

        javob = javob.strip()
        if not javob.isdigit():
            print("Iltimos, son kiriting.")
            continue

        taxmin = int(javob)
        urinishlar += 1

        if taxmin < son:
            print("Kattaroq son ayting.")
        elif taxmin > son:
            print("Kichikroq son ayting.")
        else:
            sarflangan = time.monotonic() - boshlanish
            print(f"Topdingiz! {urinishlar} ta urinish, {sarflangan:.1f} soniyada.")
            return

    print(f"Vaqt tugadi! O'ylangan son: {son}")


if __name__ == "__main__":
    oyin()
