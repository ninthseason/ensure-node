from pathlib import Path
from ensure_node.downloader import stream_downlaod, fetch_file_metadata

def test_stream_download():
    stream_downlaod("https://httpbin.org/bytes/1024", Path("./test_output/testfile.bin"), 64, delay_every_chunk=0.1)


def test_fetch_file_metadata():
    fetch_file_metadata("https://nodejs.org/dist/latest/node-v25.8.2-win-x64.zip")