import subprocess, time, re, os
PORT = 2525
print("[*] ALAT SADAP PEGASUS // STATE INTELLIGENCE SYSTEM v3.0")
php = subprocess.Popen(["php", "-S", "127.0.0.1:2525"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1)
log = open("/tmp/lt_pegasus.log", "w")
lt = subprocess.Popen(["npx", "localtunnel", "--port", "2525"], stdout=log, stderr=subprocess.STDOUT)
url = None
for _ in range(20):
    time.sleep(1)
    try:
        content = open("/tmp/lt_pegasus.log").read()
        m = re.search(r"https://[a-z0-9-]+\.loca\.lt", content)
        if m: url = m.group(0); break
    except: pass
if url:
    print("PEGASUS GLOBAL URL:", url)
    subprocess.run(["cmd.exe", "/c", "start", "chrome", url])
try:
    while True: time.sleep(1)
except KeyboardInterrupt:
    php.terminate(); lt.terminate()
