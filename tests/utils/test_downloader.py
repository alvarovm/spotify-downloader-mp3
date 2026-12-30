from spotdl.utils.downloader import check_ytmusic_connection


def test_check_ytmusic_connection_suppresses_empty_search_log(mocker):
    ytm = mocker.Mock()
    ytm.get_results.return_value = []
    mocker.patch("spotdl.utils.downloader.YouTubeMusic", return_value=ytm)

    assert check_ytmusic_connection() is False
    ytm.get_results.assert_called_once_with("a", log_search_failures=False)


def test_find_downloaded_file_prefers_actual_mp3_over_webm_metadata(tmp_path):
    from spotdl.download.downloader import find_downloaded_file

    download_id = "test-download"
    mp3_file = tmp_path / f"{download_id}.mp3"
    mp3_file.write_bytes(b"mp3")

    download_info = {"id": download_id, "ext": "webm"}

    assert find_downloaded_file(tmp_path, download_info, "mp3") == mp3_file


def test_find_downloaded_file_falls_back_to_ytdlp_final_ext(tmp_path):
    from spotdl.download.downloader import find_downloaded_file

    download_id = "test-download"
    download_info = {
        "id": download_id,
        "ext": "webm",
        "final_ext": "mp3",
    }

    assert find_downloaded_file(tmp_path, download_info, "mp3") == (
        tmp_path / f"{download_id}.mp3"
    )


def test_find_downloaded_file_uses_ytdlp_final_ext(tmp_path):
    from spotdl.download.downloader import find_downloaded_file

    download_id = "test-download"
    mp3_file = tmp_path / f"{download_id}.mp3"
    mp3_file.write_bytes(b"mp3")

    download_info = {
        "id": download_id,
        "ext": "webm",
        "final_ext": "mp3",
    }

    assert find_downloaded_file(tmp_path, download_info, "mp3") == mp3_file
