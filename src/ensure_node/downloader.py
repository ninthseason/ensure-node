import httpx
from httpx import URL
from tqdm import tqdm
import pathlib
import time

KB = 1024
MB = 1024 * 1024

def stream_downlaod(url: URL | str, save_path: pathlib.Path, chunk_size: int = 1 * MB, delay_every_chunk: float = 0) -> None:
    with httpx.stream("GET", url) as r:
        content_length = int(r.headers.get("Content-Length", 0))
        save_path.parent.mkdir(parents=True, exist_ok=True)
        file_desc = save_path.open("wb")

        progress_bar = tqdm(total=content_length, unit="bytes", leave=False)
        if delay_every_chunk > 0:
            for chunk in r.iter_bytes(chunk_size):
                file_desc.write(chunk)
                progress_bar.update(chunk_size)
                time.sleep(delay_every_chunk)
        else:
            for chunk in r.iter_bytes(chunk_size):
                file_desc.write(chunk)
                progress_bar.update(chunk_size)

        file_desc.close()


def fetch_file_metadata(url: URL | str):
    resp = httpx.head(url)
    print(resp.headers)