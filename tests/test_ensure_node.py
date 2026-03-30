from ensure_node.ensure_node import ensure_node
import subprocess

def test_ensure_node():
    triple = ensure_node("https://nodejs.org/dist/latest/node-v25.8.2-win-x64.zip")
    ensure_node("https://nodejs.org/dist/latest/node-v25.8.2-linux-x64.tar.gz")
    print(triple)

def test_full_example():
    npx, node, npm = ensure_node("https://nodejs.org/dist/latest/node-v25.8.2-win-x64.zip")
    completed_process = subprocess.run([
        str(npx),
        "--version"
    ], capture_output=True)
    print(completed_process.stdout.decode())