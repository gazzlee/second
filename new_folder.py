import os
from pathlib import Path

# ===============================
# ===============================
# 📌 사용자 설정 구간
# ===============================
START_NUM = 81        # 시작 번호
END_NUM = 100        # 끝 번호
NUMBER_FORMAT = '03' # 예: '1' → '1', '2' → '01', '3' → '001'
SUFFIX_TYPE = '_'    # '-' 또는 '_', 또는 '' (아무것도 안 붙이려면 빈 문자열)
# ===============================

def make_folders():
    base_path = Path(__file__).parent  # 현재 파이썬 파일이 있는 폴더
    digits = int(NUMBER_FORMAT)
    
    for i in range(START_NUM, END_NUM + 1):
        number_str = str(i).zfill(digits)
        folder_name = f"{number_str}{SUFFIX_TYPE}"
        folder_path = base_path / folder_name

        try:
            folder_path.mkdir(exist_ok=False)
            print(f"✅ 폴더 생성: {folder_name}")
        except FileExistsError:
            print(f"⚠️ 이미 존재: {folder_name}")

if __name__ == "__main__":
    make_folders()
