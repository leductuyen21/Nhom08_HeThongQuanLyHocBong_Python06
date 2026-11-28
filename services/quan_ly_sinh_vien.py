
from models.sinh_vien import SinhVien
from services.xu_ly_du_lieu import XuLyDuLieu


class QuanLySinhVien:
    def __init__(self):
        self.danh_sach = []
        self.duong_dan = "data/sinh_vien.json"
        self.doc_du_lieu()

    # Đọc danh sách sinh viên
    def doc_du_lieu(self):
        du_lieu = XuLyDuLieu.doc_json(self.duong_dan)
        self.danh_sach = [
            SinhVien.from_dict(item) for item in du_lieu
        ]

    # Lưu danh sách sinh viên
    def luu_du_lieu(self):
        du_lieu = [sv.to_dict() for sv in self.danh_sach]
        XuLyDuLieu.ghi_json(self.duong_dan, du_lieu)

    # Thêm sinh viên
    def them_sinh_vien(self, sinh_vien):
        if self.tim_sinh_vien(sinh_vien.ma_sv):
            print("Mã sinh viên đã tồn tại!")
            return False

        self.danh_sach.append(sinh_vien)
        self.luu_du_lieu()
        print("Thêm sinh viên thành công!")
        return True

    # Tìm sinh viên
    def tim_sinh_vien(self, ma_sv):
        for sv in self.danh_sach:
            if sv.ma_sv == ma_sv:
                return sv
        return None

    # Xóa sinh viên
    def xoa_sinh_vien(self, ma_sv):
        sinh_vien = self.tim_sinh_vien(ma_sv)

        if sinh_vien is None:
            print("Không tìm thấy sinh viên!")
            return False

        self.danh_sach.remove(sinh_vien)
        self.luu_du_lieu()
        print("Xóa sinh viên thành công!")
        return True

    # Hiển thị danh sách
    def hien_thi_danh_sach(self):
        if not self.danh_sach:
            print("Danh sách sinh viên trống!")
            return

        for sv in self.danh_sach:
            sv.gioi_thieu()
            print("------------------------")
