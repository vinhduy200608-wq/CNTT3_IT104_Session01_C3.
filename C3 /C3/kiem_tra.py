"""Bài C3 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html)
Kiểm tệp khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_html import BaiKiem
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiem(__file__, "C3")
k.bo_khung(tieu_de="Đội bóng khoa Công nghệ")
k.dong_the()
k.long_nhau()
k.khong_dung()
k.dan_y([(1, "Đội bóng khoa Công nghệ")])
k.anh("images/ao-dau.png", "Ảnh áo đấu", goc=(400, 300), rong=200)
k.lien_ket("Xem lịch thi đấu", "Liên kết \"Xem lịch thi đấu\" tới đúng địa chỉ, mở ở tab mới",
           href="https://example.com/doi-bong/lich-thi-dau", tab_moi=True)
k.noi_dung("Xem lịch thi đấu", "p", "Liên kết nằm trong một đoạn văn")
k.moi_anh_va_lien_ket()
k.ket_luan()