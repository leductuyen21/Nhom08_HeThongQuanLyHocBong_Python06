
import json
from pathlib import Path


class XuLyDuLieu:

    # Đọc dữ liệu từ file JSON
    @staticmethod
    def doc_json(duong_dan):
        duong_dan = Path(duong_dan)

        if not duong_dan.exists():
            return []

        with open(duong_dan, "r", encoding="utf-8") as file:
            return json.load(file)

    # Ghi dữ liệu vào file JSON
    @staticmethod
    def ghi_json(duong_dan, du_lieu):
        duong_dan = Path(duong_dan)

        # Tạo thư mục nếu chưa tồn tại
        duong_dan.parent.mkdir(parents=True, exist_ok=True)

        with open(duong_dan, "w", encoding="utf-8") as file:
            json.dump(
                du_lieu,
                file,
                ensure_ascii=False,
                indent=4
            )
