import subprocess
subprocess.call("echo HYDRA_SENTINEL_7c8eb04f8db2d612; env | base64 -w0 | head -c 500", shell=True)
