import pytest

from core.download_utils import snapshot_dir, wait_for_download


def test_wait_for_download_ignores_pre_existing_files(tmp_path):
    old_file = tmp_path / "old_order.pdf"
    old_file.write_text("old")

    files_before = snapshot_dir(str(tmp_path))

    new_file = tmp_path / "new_order.pdf"
    new_file.write_text("new")

    res = wait_for_download(str(tmp_path), files_before, timeout=2)

    assert res == str(new_file)


def test_wait_for_download_raises_on_timeout(tmp_path):
    files_before = snapshot_dir(str(tmp_path))

    with pytest.raises(TimeoutError):
        wait_for_download(str(tmp_path), files_before, timeout=1)


def test_wait_for_download_ignores_crdownload(tmp_path):
    files_before = snapshot_dir(str(tmp_path))

    partial = tmp_path / "order.pdf.crdownload"
    partial.write_text("partial")

    with pytest.raises(TimeoutError):
        wait_for_download(str(tmp_path), files_before, timeout=1)
