import os

def safe_create_dir(path):
    try:
        os.makedirs(
            path,
            exist_ok=True
        )
    except Exception as error:
        print(
            f"[ERROR] Không thể tạo thư mục: {error}"
        )