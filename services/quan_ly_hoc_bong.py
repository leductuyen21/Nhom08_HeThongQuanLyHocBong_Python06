
from models.hoc_bong import HocBong
from services.xu_ly_du_lieu import XuLyDuLieu


class QuanLyHocBong:
    def __init__(self):
        self.danh_sach = []
        self.duong_dan = "data/hoc_bong.json"
        self.doc_du_lieu()

    # Đọc danh sách học bổng
    def doc_du_lieu(self):
        du_lieu = XuLyDuLieu.doc_json(self.duong_dan)
        self.danh_sach = [
            HocBong.from_dict(item) for item in du_lieu
        ]

    # Lưu danh sách học bổng
    def luu_du_lieu(self):
        du_lieu = [hb.to_dict() for hb in self.danh_sach]
        XuLyDuLieu.ghi_json(self.duong_dan, du_lieu)

    # Thêm học bổng
    def them_hoc_bong(self, hoc_bong):
        if self.tim_hoc_bong(hoc_bong.ma_hoc_bong):
            print("Mã học bổng đã tồn tại!")
            return False

        self.danh_sach.append(hoc_bong)
        self.luu_du_lieu()
        print("Thêm học bổng thành công!")
        return True

    # Tìm học bổng
    def tim_hoc_bong(self, ma_hoc_bong):
        for hb in self.danh_sach:
            if hb.ma_hoc_bong == ma_hoc_bong:
                return hb
        return None

    # Xóa học bổng
    def xoa_hoc_bong(self, ma_hoc_bong):
        hoc_bong = self.tim_hoc_bong(ma_hoc_bong)

        if hoc_bong is None:
            print("Không tìm thấy học bổng!")
            return False

        self.danh_sach.remove(hoc_bong)
        self.luu_du_lieu()
        print("Xóa học bổng thành công!")
        return True

    # Hiển thị danh sách
    def hien_thi_danh_sach(self):
        if not self.danh_sach:
            print("Danh sách học bổng trống!")
            return

        for hb in self.danh_sach:
            hb.hien_thi()
            print("------------------------")
