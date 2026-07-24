import os
import time


def snapshot_dir(download_dir):
    return set(os.listdir(download_dir))


def wait_for_download(download_dir, files_before, timeout=15):
    end_time = time.time() + timeout

    while time.time() < end_time:
        files_now = set(os.listdir(download_dir))
        new_files = [
            f for f in (files_now - files_before)
            if f.endswith(".pdf") and not f.endswith(".crdownload")
        ]

        if new_files:
            return os.path.join(download_dir, new_files[0])

        time.sleep(0.5)

    raise TimeoutError("PDF файл не скачался за отведенное время")
