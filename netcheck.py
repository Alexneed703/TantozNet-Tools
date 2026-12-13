import os, socket, time

# Warna
R = "\033[91m"
G = "\033[92m"
Y = "\033[93m"
C = "\033[96m"
W = "\033[0m"

def banner():
    os.system("clear")
    print(f"{Y}==================================={W}")
    print(f"{Y} {C}TANTOZNET{W}")
    print(f"{Y} {C}NET CHECKER V3{W}")
    print(f"{Y}==================================={W}")

def cek_ip():
    print(f"\n{G}[+] Mengecek IP...{W}")
    print("\n--- IP PUBLIK ---")
    os.system("curl -s ifconfig.me; echo ''")
    print("\n--- IP LOKAL ---")
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        print("IP Lokal:", s.getsockname()[0])
        s.close()
    except:
        print("Gak ke-detek Bos")
    input("\nTekan Enter buat balik...")

def cek_ping():
    target = input("\nMau ping kemana? [google.com]: ") or "google.com"
    print(f"\n{G}[+] Ping ke {target} ...{W}\n")
    os.system(f"ping -c 4 {target}")
    input("\nTekan Enter buat balik...")

def cek_speed():
    print(f"\n{G}[+] Tes Kecepatan...{W}")
    os.system("speedtest-cli --simple")
    input("\nTekan Enter buat balik...")

def cek_dns():
    target = input("\nMau cek DNS apa? [google.com]: ") or "google.com"
    os.system(f"nslookup {target}")
    input("\nTekan Enter buat balik...")

def cek_port():
    print(f"\n{G}[+] Scan Port HP Sendiri...{W}")
    target = "127.0.0.1"
    for port in [21,22,23,80,443,8080,8000,5555,5037]:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        hasil = s.connect_ex((target, port))
        if hasil == 0:
            print(f"{R}Port {port} : TERBUKA [OPEN]{W}")
        else:
            print(f"Port {port} : Tertutup")
        s.close()
    input("\nTekan Enter buat balik...")

def cek_wifi():
    print(f"\n{G}[+] Scan Perangkat di WiFi Bos...{W}\n")
    os.system("ip neigh show")
    input("\nTekan Enter buat balik...")

def info_lengkap():
    print(f"\n{G}[+] INFO JARINGAN LENGKAP{W}\n")
    os.system("ifconfig")
    input("\nTekan Enter buat balik...")

while True:
    banner()
    print(f"{C}[1]{W} Cek IP Saya")
    print(f"{C}[2]{W} Ping / Cek Koneksi")
    print(f"{C}[3]{W} Tes Kecepatan Internet")
    print(f"{C}[4]{W} Cek DNS Website")
    print(f"{C}[5]{W} Scan Port HP Sendiri")
    print(f"{C}[6]{W} Liat Yang Nyambung WiFi")
    print(f"{C}[7]{W} Info Jaringan Lengkap")
    print(f"{R}[0]{W} Keluar")
    p = input(f"\n{Y}Pilih Bos: {W}")

    if p == "1": cek_ip()
    elif p == "2": cek_ping()
    elif p == "3": cek_speed()
    elif p == "4": cek_dns()
    elif p == "5": cek_port()
    elif p == "6": cek_wifi()
    elif p == "7": info_lengkap()
    elif p == "0":
        print("Siap Bos! Sampai jumpa!")
        break
    else:
        print("Salah pilih Bos!")
        time.sleep(1)
