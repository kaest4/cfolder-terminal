import subprocess

subprocess.run(["powershell", "-ExecutionPolicy", "Bypass", "-File", "install.ps1"], shell=True)
