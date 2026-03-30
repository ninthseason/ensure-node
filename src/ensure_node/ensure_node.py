from pathlib import Path
from .downloader import stream_downlaod
import shutil

class NodeTriple:
    def __init__(self, npx: Path, node: Path, npm: Path) -> None:
        self.npx = npx
        self.node = node
        self.npm = npm

    def __repr__(self) -> str:
        return f"{{\n\tnpx: {self.npx}\n\tnode: {self.node}\n\tnpm: {self.npm}\n}}"
    
    def __iter__(self):
        yield self.npx
        yield self.node
        yield self.npm


def ensure_node(node_url: str,
                save_dir: Path = Path.home() / ".ensure_node") -> NodeTriple:
    cache_dir = save_dir / "cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    filename = node_url.split("/")[-1]
    file_identity = filename.strip(".zip").strip(".tar.gz").strip(".tar.xz")
    file_identity_path = save_dir / file_identity
    file_save_path = cache_dir / filename
    if file_identity_path.exists():
        return _return_triple(file_identity, file_identity_path)
    stream_downlaod(node_url, file_save_path)
    shutil.unpack_archive(file_save_path, save_dir)
    return _return_triple(file_identity, file_identity_path)


def _return_triple(file_identity, file_identity_path) -> NodeTriple:
    if "win" in file_identity:
        return NodeTriple(file_identity_path / "npx.cmd", file_identity_path / "node.exe", file_identity_path / "npm.cmd")
    if "linux" in file_identity:
        return NodeTriple(file_identity_path / "bin" / "npx", \
               file_identity_path / "bin" / "node", \
               file_identity_path / "bin" / "npm")
    raise RuntimeError