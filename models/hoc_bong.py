class HocBong:
    def __init__(self, ma_hoc_bong, ten_hoc_bong, gia_tri,
                 gpa_toi_thieu, diem_ren_luyen_toi_thieu):

        self.ma_hoc_bong = ma_hoc_bong
        self.ten_hoc_bong = ten_hoc_bong
        self.gia_tri = gia_tri
        self.gpa_toi_thieu = gpa_toi_thieu
        self.diem_ren_luyen_toi_thieu = diem_ren_luyen_toi_thieu

    # Hiển thị thông tin học bổng
    def hien_thi(self):
        print("Mã học bổng:", self.ma_hoc_bong)
        print("Tên học bổng:", self.ten_hoc_bong)
        print("Giá trị:", self.gia_tri)
        print("GPA tối thiểu:", self.gpa_toi_thieu)
        print("Điểm rèn luyện tối thiểu:",
              self.diem_ren_luyen_toi_thieu)

    # Chuyển đối tượng thành dictionary
    def to_dict(self):
        return {
            "ma_hoc_bong": self.ma_hoc_bong,
            "ten_hoc_bong": self.ten_hoc_bong,
            "gia_tri": self.gia_tri,
            "gpa_toi_thieu": self.gpa_toi_thieu,
            "diem_ren_luyen_toi_thieu": self.diem_ren_luyen_toi_thieu
        }

    # Chuyển dictionary thành đối tượng
    @staticmethod
    def from_dict(data):
        return HocBong(
            data["ma_hoc_bong"],
            data["ten_hoc_bong"],
            data["gia_tri"],
            data["gpa_toi_thieu"],
            data["diem_ren_luyen_toi_thieu"]
        )