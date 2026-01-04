import os
import uuid
import time
import threading
import logging
from IPython.core.interactiveshell import InteractiveShell
from typing import Optional, Dict, Any

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("IPythonManager")

class IPythonSession:
    def __init__(self, session_id: str):
        self.session_id = session_id
        self.base_dir = os.path.abspath(os.path.join("ipython_results", session_id))
        os.makedirs(self.base_dir, exist_ok=True)
        
        # 初始化 IPython Shell
        self.shell = InteractiveShell()
        self.last_activity = time.time()
        self.is_active = True
        
        # 预导入依赖
        self.pre_import()
        
        # 启动超时监控线程
        self.timeout_thread = threading.Thread(target=self._monitor_timeout, daemon=True)
        self.timeout_thread.start()
        
        logger.info(f"Session {session_id} started at {self.base_dir}")

    def pre_import(self):
        pre_import_code = """
import pandas as pd
import os
from oemof.solph import EnergySystem, Bus, Flow, Model, views
from oemof.solph.components import Source, Sink, Converter, GenericStorage
import matplotlib.pyplot as plt

# 设置结果保存路径
RESULTS_DIR = "{results_dir}"
if not os.path.exists(RESULTS_DIR):
    os.makedirs(RESULTS_DIR)

class SessionState:
    def __init__(self):
        self.es = None
        self.buses = {{}}
        self.results = None

session = SessionState()
print("Pre-import successful, session object created.")
        """.format(results_dir=self.base_dir)
        res = self.run_code(pre_import_code)
        if res["status"] == "error":
            logger.error(f"Pre-import failed: {res['error']}\n{res['output']}")
        else:
            logger.info(f"Pre-import successful: {res['output']}")

    def run_code(self, code: str) -> Dict[str, Any]:
        if not self.is_active:
            return {"status": "error", "output": "Session is inactive"}
        
        self.last_activity = time.time()
        # 捕获标准输出和错误
        import sys
        from io import StringIO
        
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        redirected_output = StringIO()
        redirected_error = StringIO()
        sys.stdout = redirected_output
        sys.stderr = redirected_error
        
        try:
            result = self.shell.run_cell(code)
            sys.stdout = old_stdout
            sys.stderr = old_stderr
            
            output = redirected_output.getvalue()
            error = redirected_error.getvalue()
            
            if result.success:
                return {
                    "status": "success",
                    "output": output,
                    "error": error,
                    "result": str(result.result) if result.result is not None else None
                }
            else:
                return {
                    "status": "error",
                    "output": output,
                    "error": str(result.error_in_exec) if result.error_in_exec else error
                }
        except Exception as e:
            sys.stdout = old_stdout
            sys.stderr = old_stderr
            return {"status": "error", "output": str(e)}

    def save_model_script(self, code_history: list):
        script_path = os.path.join(self.base_dir, "model.py")
        with open(script_path, "w") as f:
            f.write("\n".join(code_history))
        return script_path

    def _monitor_timeout(self):
        while self.is_active:
            if time.time() - self.last_activity > 300: # 5 minutes
                logger.info(f"Session {self.session_id} timed out. Terminating...")
                self.stop()
                break
            time.sleep(10)

    def stop(self):
        self.is_active = False
        logger.info(f"Session {self.session_id} stopped.")

class IPythonManager:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super(IPythonManager, cls).__new__(cls)
                cls._instance.sessions = {}
        return cls._instance

    def create_session(self) -> str:
        session_id = str(uuid.uuid4())[:8]
        session = IPythonSession(session_id)
        self.sessions[session_id] = session
        return session_id

    def get_session(self, session_id: str) -> Optional[IPythonSession]:
        return self.sessions.get(session_id)

    def stop_session(self, session_id: str):
        if session_id in self.sessions:
            self.sessions[session_id].stop()
            del self.sessions[session_id]

manager = IPythonManager()
