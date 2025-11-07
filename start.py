import os
import subprocess
import sys
import time
from pathlib import Path

def install_requirements():
    requirements_file = Path(__file__).parent / "requirements.txt"
    if requirements_file.exists():
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", str(requirements_file)])

def main():
    install_requirements()
    
    current_dir = Path(__file__).parent
    exe_file = current_dir / "59caliber.exe"
    py_script = current_dir / "shade.py"
    
    processes = []
    
    if exe_file.exists():
        process = subprocess.Popen([str(exe_file)], shell=True)
        processes.append(process)
        time.sleep(1)
    
    if py_script.exists():
        process = subprocess.Popen([sys.executable, str(py_script)], shell=True)
        processes.append(process)
    
    try:
        while any(p.poll() is None for p in processes):
            time.sleep(1)
    except KeyboardInterrupt:
        for process in processes:
            if process.poll() is None:
                process.terminate()

if __name__ == "__main__":
    main()