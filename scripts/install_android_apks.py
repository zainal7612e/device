#!/usr/bin/env python3
"""
Script untuk mengunduh dan memasang paket APK (Browsers, App Store, & 10+ VPN Gratis)
ke Android Emulator via ADB.
"""

import os
import sys
import subprocess
import urllib.request
import ssl

# Bypass SSL verify jika sertifikat bermasalah pada runner
ssl_context = ssl.create_default_context()
ssl_context.check_hostname = False
ssl_context.verify_mode = ssl.CERT_NONE

APK_DIR = "downloaded_apks"
os.makedirs(APK_DIR, exist_ok=True)

# Daftar APK esensial, browsers, app store, dan minimal 10+ VPN gratis
APKS = [
    {
        "name": "Aurora Store (Google Play Store Tanpa Login)",
        "filename": "AuroraStore.apk",
        "urls": [
            "https://gitlab.com/AuroraOSS/AuroraStore/-/raw/master/artifacts/AuroraStore_release.apk",
            "https://github.com/AuroraOSS/AuroraStore/releases/download/4.6.1/AuroraStore-4.6.1.apk"
        ]
    },
    {
        "name": "Brave Browser (Android ARM64)",
        "filename": "BraveBrowser.apk",
        "urls": [
            "https://github.com/brave/brave-browser/releases/download/v1.73.91/Bravearm64.apk"
        ]
    },
    {
        "name": "Kiwi Browser (Chrome Engine + Ekstensi)",
        "filename": "KiwiBrowser.apk",
        "urls": [
            "https://github.com/kiwibrowser/src.next/releases/download/124.0.6367.207/com.kiwibrowser.browser.apk"
        ]
    },
    {
        "name": "VPN 1: Proton VPN",
        "filename": "ProtonVPN.apk",
        "urls": [
            "https://github.com/ProtonVPN/android-app/releases/download/5.6.89.0/ProtonVPN-arm64-v8a.apk"
        ]
    },
    {
        "name": "VPN 2: V2RayNG (Multi-Protocol Fast VPN)",
        "filename": "v2rayNG.apk",
        "urls": [
            "https://github.com/2dust/v2rayNG/releases/download/1.9.15/v2rayNG_1.9.15_arm64-v8a.apk"
        ]
    },
    {
        "name": "VPN 3: Oblivion WARP (Cloudflare 1.1.1.1 VPN)",
        "filename": "OblivionWARP.apk",
        "urls": [
            "https://github.com/bepass-org/oblivion/releases/download/v0.3.3/oblivion-arm64-v8a.apk"
        ]
    },
    {
        "name": "VPN 4: NekoBox for Android (Universal Proxy/VPN)",
        "filename": "NekoBox.apk",
        "urls": [
            "https://github.com/MatsuriDayo/NekoBoxForAndroid/releases/download/1.3.3/NekoBox-1.3.3-arm64-v8a.apk"
        ]
    },
    {
        "name": "VPN 5: Sing-Box (High-speed Proxy VPN)",
        "filename": "sing-box.apk",
        "urls": [
            "https://github.com/SagerNet/sing-box/releases/download/v1.10.4/sing-box-1.10.4-android-arm64.apk"
        ]
    },
    {
        "name": "VPN 6: Hiddify Next (Universal VPN Client)",
        "filename": "Hiddify.apk",
        "urls": [
            "https://github.com/hiddify/hiddify-next/releases/download/v2.5.7/Hiddify-Android-arm64.apk"
        ]
    },
    {
        "name": "VPN 7: FlClash (Clash Meta VPN)",
        "filename": "FlClash.apk",
        "urls": [
            "https://github.com/chen08209/FlClash/releases/download/v0.8.72/FlClash-0.8.72-android-arm64-v8a.apk"
        ]
    },
    {
        "name": "VPN 8: Psiphon Pro (Anti-Censorship VPN)",
        "filename": "PsiphonPro.apk",
        "urls": [
            "https://s3.amazonaws.com/0ub6-vrfd-yrw_3/PsiphonAndroid.apk"
        ]
    },
    {
        "name": "VPN 9: Tailscale (Secure Mesh VPN)",
        "filename": "Tailscale.apk",
        "urls": [
            "https://pkgs.tailscale.com/stable/tailscale-debug.apk"
        ]
    },
    {
        "name": "VPN 10: AdGuard VPN",
        "filename": "AdGuardVPN.apk",
        "urls": [
            "https://download.adguard.com/d/adguard-vpn-android.apk"
        ]
    },
    {
        "name": "VPN 11: Geph VPN (Censorship-Resistant)",
        "filename": "GephVPN.apk",
        "urls": [
            "https://github.com/geph-official/geph4-client/releases/download/v4.99.27/geph-android.apk"
        ]
    },
    {
        "name": "VPN 12: WireGuard Official",
        "filename": "WireGuard.apk",
        "urls": [
            "https://f-droid.org/repo/com.wireguard.android_3389.apk"
        ]
    }
]

def download_file(url, target_path):
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}
    )
    with urllib.request.urlopen(req, timeout=45, context=ssl_context) as response, open(target_path, 'wb') as out_file:
        out_file.write(response.read())

def install_apk(apk_path):
    print(f"--> Memasang ke Android: {apk_path} ...")
    # Coba dengan auto-grant permissions (-g)
    res = subprocess.run(["adb", "install", "-r", "-g", apk_path], capture_output=True, text=True)
    if res.returncode == 0:
        print(f"    [SUKSES] {res.stdout.strip()}")
        return True
    else:
        # Fallback tanpa flag -g jika versi Android tidak mendukung
        res2 = subprocess.run(["adb", "install", "-r", apk_path], capture_output=True, text=True)
        if res2.returncode == 0:
            print(f"    [SUKSES (Fallback)] {res2.stdout.strip()}")
            return True
        else:
            print(f"    [GAGAL] {res.stderr.strip() or res2.stderr.strip()}")
            return False

def main():
    print("=" * 70)
    print("     MEMULAI DOWNLOAD & INSTALASI PAKET APLIKASI ANDROID              ")
    print("=" * 70)

    # Cek koneksi ADB
    dev_check = subprocess.run(["adb", "devices"], capture_output=True, text=True)
    print("Status Perangkat Terhubung:")
    print(dev_check.stdout.strip())
    print("-" * 70)

    # Tambahkan custom APK URL jika diisi pengguna
    custom_urls = os.environ.get("CUSTOM_APK_URL", "").strip()
    if custom_urls:
        for idx, u in enumerate(custom_urls.split(",")):
            u = u.strip()
            if u:
                APKS.append({
                    "name": f"Custom APK {idx+1}",
                    "filename": f"Custom_{idx+1}.apk",
                    "urls": [u]
                })

    success_count = 0
    total_count = len(APKS)

    for item in APKS:
        name = item["name"]
        filename = item["filename"]
        target_path = os.path.join(APK_DIR, filename)

        print(f"\n[*] Mengunduh: {name} ...")
        downloaded = False
        for url in item["urls"]:
            try:
                print(f"    Mencoba URL: {url}")
                download_file(url, target_path)
                if os.path.exists(target_path) and os.path.getsize(target_path) > 10000:
                    size_mb = os.path.getsize(target_path) / (1024 * 1024)
                    print(f"    [OK] Berhasil diunduh ({size_mb:.2f} MB)")
                    downloaded = True
                    break
            except Exception as e:
                print(f"    [PERINGATAN] Gagal mengunduh dari URL: {e}")

        if downloaded:
            if install_apk(target_path):
                success_count += 1
        else:
            print(f"    [LEWATI] Tidak dapat mengunduh {name}.")

    print("\n" + "=" * 70)
    print(f"SELESAI! Berhasil memasang {success_count} dari {total_count} aplikasi.")
    print("Aplikasi yang dipasang siap dibuka langsung di layar Android!")
    print("=" * 70)

if __name__ == "__main__":
    main()
