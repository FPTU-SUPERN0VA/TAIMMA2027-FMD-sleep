"""Tải dữ liệu BRFSS 2025 (và file 2024, 2022 cho phần kiểm chứng theo thời gian) của CDC.

Dữ liệu gốc (~800 MB khi giải nén) KHÔNG đưa lên GitHub vì quá nặng.
Mỗi máy (PC, laptop) chạy file này một lần là có đủ dữ liệu.

Cách chạy: python download_data.py
"""
from pathlib import Path
import urllib.error
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "BRFSS_2025"
OUT_2024 = ROOT / "BRFSS_2024"
URL_2024 = "https://www.cdc.gov/brfss/annual_data/2024/files/LLCP2024XPT.zip"
OUT_2022 = ROOT / "BRFSS_2022"
URL_2022 = "https://www.cdc.gov/brfss/annual_data/2022/files/LLCP2022XPT.zip"
BASE = "https://www.cdc.gov/brfss/annual_data/2025"

FILES = {
    "LLCP2025XPT.zip": f"{BASE}/files/LLCP2025XPT.zip",                       # dữ liệu chính
    "codebook25_llcp-v2-508.zip": f"{BASE}/zip/codebook25_llcp-v2-508.zip",    # codebook
    "2025-calculated-variables.pdf": f"{BASE}/pdf/2025-calculated-variables-version4-508.pdf",
    "Overview_2025.pdf": f"{BASE}/pdf/Overview_2025-508.pdf",
    "2025-Data-Quality-Report.pdf": f"{BASE}/pdf/2025-DQR-508.pdf",
}


def download(name: str, url: str, folder: Path = OUT) -> Path:
    dest = folder / name
    if dest.exists() and dest.stat().st_size > 0:
        print(f"  [bỏ qua] {name} đã có")
        return dest
    print(f"  [tải] {name} ...", flush=True)
    r = None
    # Một số máy chủ/proxy chặn vài User-Agent -> thử lần lượt cho chắc
    for headers in ({}, {"User-Agent": "curl/8.5.0"}):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=120)
            break
        except urllib.error.HTTPError as e:
            if e.code != 403:
                raise
    if r is None:
        raise SystemExit(f"Không tải được {url} (403). Hãy tải thủ công từ trang CDC.")
    with r, open(dest, "wb") as f:
        total = int(r.headers.get("Content-Length", 0))
        done = 0
        while chunk := r.read(1 << 20):
            f.write(chunk)
            done += len(chunk)
            if total:
                print(f"\r     {done / 1e6:6.1f} / {total / 1e6:.1f} MB", end="", flush=True)
    print()
    return dest


def main() -> None:
    OUT.mkdir(exist_ok=True)
    print("Đang tải dữ liệu BRFSS 2025 từ CDC ...")
    for name, url in FILES.items():
        download(name, url)

    xpt = OUT / "LLCP2025.XPT"
    if not xpt.exists():
        print("Đang giải nén dữ liệu chính (~800 MB) ...")
        with zipfile.ZipFile(OUT / "LLCP2025XPT.zip") as z:
            for member in z.namelist():
                # Tên file trong zip của CDC có dấu cách thừa ở cuối -> bỏ đi
                target = OUT / member.strip()
                with z.open(member) as src, open(target, "wb") as dst:
                    while chunk := src.read(1 << 20):
                        dst.write(chunk)

    cb_dir = OUT / "codebook"
    if not cb_dir.exists():
        with zipfile.ZipFile(OUT / "codebook25_llcp-v2-508.zip") as z:
            z.extractall(cb_dir)

    OUT_2024.mkdir(exist_ok=True)
    print("Đang tải BRFSS 2024 (chỉ dùng cho kiểm chứng 2024 -> 2025 ở cuối notebook C) ...")
    download("LLCP2024XPT.zip", URL_2024, OUT_2024)

    OUT_2022.mkdir(exist_ok=True)
    print("Đang tải BRFSS 2022 (có câu hỏi giấc ngủ, dùng cho kiểm chứng 2022 -> 2025 ở Bước 12 của notebook C) ...")
    download("LLCP2022XPT.zip", URL_2022, OUT_2022)

    size = xpt.stat().st_size / 1e6
    print(f"\nXONG! {xpt.name}: {size:,.0f} MB (mong đợi khoảng 800 MB)")
    print("Bước tiếp theo: chạy lần lượt A_du_lieu_va_EDA -> B_mo_hinh_va_danh_gia -> C_giai_thich_va_do_vung")


if __name__ == "__main__":
    main()
