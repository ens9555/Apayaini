"""
WhatsApp Web Auto Sender - versi GitHub Codespaces (headless)
Copyright (c) 2026 MASENS. All rights reserved.

Cara pakai:
    bash setup.sh
    python kirim_wa_codespace.py
Lalu buka file 'qr.png' di VS Code dan scan dengan HP (WhatsApp > Perangkat tertaut).
"""

import os
import re
import sys
import time

from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

AUTHOR = "MASENS"
VERSION = "1.0-codespace"

C = {"reset": "\033[0m", "bold": "\033[1m", "dim": "\033[2m", "red": "\033[91m",
     "green": "\033[92m", "yellow": "\033[93m", "blue": "\033[94m",
     "magenta": "\033[95m", "cyan": "\033[96m"}

BANNER = r"""
███╗   ███╗ █████╗ ███████╗███████╗███╗   ██╗███████╗
████╗ ████║██╔══██╗██╔════╝██╔════╝████╗  ██║██╔════╝
██╔████╔██║███████║███████╗█████╗  ██╔██╗ ██║███████╗
██║╚██╔╝██║██╔══██║╚════██║██╔══╝  ██║╚██╗██║╚════██║
██║ ╚═╝ ██║██║  ██║███████║███████╗██║ ╚████║███████║
╚═╝     ╚═╝╚═╝  ╚═╝╚══════╝╚══════╝╚═╝  ╚═══╝╚══════╝
"""


def warna(t, *g):
    return "".join(C[x] for x in g) + t + C["reset"]


def info(t):
    print(warna("[i] ", "cyan", "bold") + t)


def sukses(t):
    print(warna("[✔] ", "green", "bold") + t)


def gagal(t):
    print(warna("[✘] ", "red", "bold") + t)


def tanya(t):
    return input(warna("[?] ", "yellow", "bold") + t).strip()


def pembuka():
    os.system("clear")
    for baris, g in zip(BANNER.strip("\n").splitlines(),
                        ["cyan", "cyan", "blue", "blue", "magenta", "magenta"]):
        print(warna(baris, g, "bold"))
        time.sleep(0.08)
    print(warna("\n  " + "═" * 52, "dim"))
    print(warna("   WHATSAPP WEB AUTO SENDER", "bold") + warna(f"  •  v{VERSION}", "dim"))
    print(warna("   Created by ", "dim") + warna(AUTHOR, "yellow", "bold"))
    print(warna(f"   © 2026 {AUTHOR}. All rights reserved.", "dim"))
    print(warna("  " + "═" * 52 + "\n", "dim"))


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PESAN = os.path.join(BASE_DIR, "pesansales.txt")
PROFILE_DIR = os.path.join(BASE_DIR, "wa_profile")
FILE_QR = os.path.join(BASE_DIR, "qr.png")
XPATH_KOTAK_PESAN = '//footer//div[@contenteditable="true"][@role="textbox"]'
USER_AGENT = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")


def baca_pesan(path):
    if not os.path.exists(path):
        gagal(f"File tidak ditemukan: {path}")
        sys.exit(1)
    teks = open(path, encoding="utf-8").read().strip()
    if not teks:
        gagal("File pesansales.txt kosong.")
        sys.exit(1)
    return teks


def normalisasi_nomor(nomor):
    nomor = re.sub(r"\D", "", nomor)
    if nomor.startswith("0"):
        nomor = "62" + nomor[1:]
    elif nomor.startswith("8"):
        nomor = "62" + nomor
    return nomor


def buat_driver():
    o = webdriver.ChromeOptions()
    o.binary_location = "/usr/bin/google-chrome-stable"
    o.add_argument("--headless=new")
    o.add_argument("--no-sandbox")
    o.add_argument("--disable-dev-shm-usage")
    o.add_argument("--disable-gpu")
    o.add_argument("--window-size=1366,900")
    o.add_argument(f"--user-agent={USER_AGENT}")
    o.add_argument(f"--user-data-dir={PROFILE_DIR}")  # simpan sesi login
    return webdriver.Chrome(options=o)


def tunggu_login(driver, batas=300):
    """Simpan screenshot QR berkala sampai login berhasil."""
    info(f"Buka file {warna('qr.png', 'yellow', 'bold')} di VS Code lalu scan dengan HP.")
    info("WhatsApp > Setelan > Perangkat tertaut > Tautkan perangkat.")
    mulai = time.time()
    while time.time() - mulai < batas:
        if driver.find_elements(By.ID, "pane-side"):
            return True
        driver.save_screenshot(FILE_QR)
        time.sleep(3)
    return False


def isi_pesan(driver, kotak, teks):
    kotak.click()
    baris_baris = teks.splitlines()
    for i, baris in enumerate(baris_baris):
        if baris:
            driver.execute_script(
                "arguments[0].focus();document.execCommand('insertText', false, arguments[1]);",
                kotak, baris)
        if i < len(baris_baris) - 1:
            kotak.send_keys(Keys.SHIFT, Keys.ENTER)


def main():
    pembuka()
    pesan = baca_pesan(FILE_PESAN)
    sukses(f"pesansales.txt dimuat ({len(pesan)} karakter)")

    info("Menjalankan Chrome (headless)...")
    driver = buat_driver()
    try:
        driver.get("https://web.whatsapp.com")
        info("Membuka WhatsApp Web...")
        time.sleep(5)

        if not tunggu_login(driver):
            gagal("Waktu habis, login tidak dilakukan.")
            return
        sukses("Login berhasil.\n")
        if os.path.exists(FILE_QR):
            os.remove(FILE_QR)

        while True:
            nomor_input = tanya("Nomor tujuan (cth 081234567890, kosongkan untuk keluar): ")
            if not nomor_input:
                break
            nomor = normalisasi_nomor(nomor_input)
            if len(nomor) < 10:
                gagal("Nomor tidak valid, coba lagi.\n")
                continue

            driver.get(f"https://web.whatsapp.com/send?phone={nomor}")
            info(f"Membuka chat ke +{nomor} ...")
            try:
                kotak = WebDriverWait(driver, 45).until(
                    EC.element_to_be_clickable((By.XPATH, XPATH_KOTAK_PESAN)))
            except TimeoutException:
                gagal("Gagal membuka chat. Nomor mungkin tidak terdaftar di WhatsApp.\n")
                continue

            time.sleep(1.5)
            isi_pesan(driver, kotak, pesan)
            time.sleep(0.5)
            kotak.send_keys(Keys.ENTER)
            time.sleep(3)
            sukses(f"Pesan terkirim ke +{nomor}\n")

    except KeyboardInterrupt:
        print()
        info("Dihentikan oleh pengguna.")
    finally:
        driver.quit()
        print(warna(f"\n  Terima kasih sudah memakai tool buatan {AUTHOR} 🙏", "magenta", "bold"))
        print(warna(f"  © 2026 {AUTHOR}. All rights reserved.\n", "dim"))


if __name__ == "__main__":
    main()
