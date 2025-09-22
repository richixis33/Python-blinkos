import platform, psutil, time, os

def blinkfetch(name, start_time):
    uptime = int(time.time() - start_time)
    m, s = divmod(uptime, 60)
    ram = psutil.virtual_memory()
    print("""░█▀▄░█░░░▀█▀░█▀█░█░█
░█▀▄░█░░░░█░░█░█░█▀▄
░▀▀░░▀▀▀░▀▀▀░▀░▀░▀░▀
""")
    print(f"OS: {platform.system()} {platform.release()}")
    print(f"Host: Python {platform.python_version()}")
    print(f"Kernel: {platform.version()}")
    print(f"Uptime: {m}m {s}s")
    print("Packages: 1")
    print("Shell: bash")
    print("Resolution: default")
    print(f"CPU: {platform.processor() or 'Unknown CPU'}")
    print("GPU: Unknown GPU")
    print(f"RAM: {ram.used // 1024**2}MB / {ram.total // 1024**2}MB")
    print(f"User: {name}")
