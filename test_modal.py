import modal
app = modal.App("gpu-check")

@app.function(gpu="T4")
def check():
    import subprocess
    print(subprocess.run(["nvidia-smi"], capture_output=True, text=True).stdout)

@app.local_entrypoint()
def main():
    check.remote()
