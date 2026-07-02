import subprocess
import sys
import os
import time

def main():
    """
    Launch both the FastAPI backend and Streamlit frontend.
    """
    print("Starting HireSense AI...")
    
    # Ensure dependencies are installed (optional but good for a root app.py)
    # Get python executable
    python_exec = sys.executable

    # Start FastAPI backend
    print("Starting FastAPI Backend on port 8000...")
    backend_process = subprocess.Popen(
        [python_exec, "-m", "uvicorn", "backend.api.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"],
        cwd=os.path.dirname(os.path.abspath(__file__))
    )
    
    time.sleep(3) # Give backend a moment to start
    
    # Start Streamlit frontend
    print("Starting Streamlit Frontend on port 8501...")
    frontend_process = subprocess.Popen(
        [python_exec, "-m", "streamlit", "run", "frontend/app.py", "--server.port", "8501"],
        cwd=os.path.dirname(os.path.abspath(__file__))
    )
    
    try:
        backend_process.wait()
        frontend_process.wait()
    except KeyboardInterrupt:
        print("\nShutting down HireSense AI...")
        backend_process.terminate()
        frontend_process.terminate()
        backend_process.wait()
        frontend_process.wait()
        print("Shutdown complete.")

if __name__ == "__main__":
    main()
