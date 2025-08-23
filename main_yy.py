import threading
import subprocess

# 定义要运行的Python文件列表
scripts = ['yy_task.py','yy_fast.py']

def run_script(script):
    try:
        result = subprocess.run(['python', script], capture_output=True, text=True, check=True)
        print(f"脚本 {script} 执行成功，输出信息：")
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"脚本 {script} 执行失败，错误信息：")
        print(e.stderr)

# 创建线程列表
threads = []
for script in scripts:
    thread = threading.Thread(target=run_script, args=(script,))
    threads.append(thread)
    thread.start()

# 等待所有线程执行完毕
for thread in threads:
    thread.join()