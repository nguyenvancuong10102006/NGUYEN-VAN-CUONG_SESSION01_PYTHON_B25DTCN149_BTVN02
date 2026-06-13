import os

def safe_create_dir(path):
    try:
        os.makedirs(path, exist_ok=True)
        print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
    except Exception as e:
        print(f"[ERROR] Không thể tạo thư mục {path}: {e}")