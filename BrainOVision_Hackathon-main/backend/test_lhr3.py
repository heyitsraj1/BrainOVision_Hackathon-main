import subprocess
import time
with open("lhr_out.txt", "w") as f:
    p = subprocess.Popen(['ssh', '-N', '-R', '80:localhost:8000', '-o', 'StrictHostKeyChecking=no', 'nokey@localhost.run'], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    for i in range(25):
        line = p.stdout.readline()
        if not line: break
        f.write(f"LINE {i}: {line}")
    p.terminate()
