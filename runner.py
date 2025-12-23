# runner.py
import subprocess, tempfile, os, sys, shlex, signal

def run_code(code: str, timeout: int = 5):
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
        f.write(code)
        fname = f.name
    try:
        proc = subprocess.Popen(
            [sys.executable, fname],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            preexec_fn=lambda: os.setsid()
        )
        try:
            out, err = proc.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
            return "", "Execution timed out."
        return out.decode('utf-8'), err.decode('utf-8')
    finally:
        try: os.remove(fname)
        except: pass