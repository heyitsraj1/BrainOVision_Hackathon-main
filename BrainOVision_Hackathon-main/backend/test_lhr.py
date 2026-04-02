import subprocess
p = subprocess.Popen(['ssh', '-N', '-R', '80:localhost:8000', '-o', 'StrictHostKeyChecking=no', 'nokey@localhost.run'], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
for i in range(15):
    line = p.stdout.readline()
    if not line: break
    print(f"LINE {i}: {line.strip()}")
p.terminate()
