import os
import subprocess

# Folder with your python files
project_dir = os.path.dirname(os.path.abspath(__file__))

print("🔍 Running all Python tests for PEX integration...\n")

for file in os.listdir(project_dir):
    if file.endswith(".py") and file != "run_tests.py":
        file_path = os.path.join(project_dir, file)
        print(f"▶ Testing {file} ...")
        try:
            result = subprocess.run(
                ["python", file_path],
                capture_output=True,
                text=True
            )
            print(result.stdout)
            if result.stderr:
                print("⚠️ Errors:\n", result.stderr)
        except Exception as e:
            print(f"❌ Failed to run {file}: {e}")
        print("-" * 60)
