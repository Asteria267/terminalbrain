import subprocess
import sys
import ollama
import re

MODEL = "qwen2.5:3b"

SYSTEM_PROMPT = """You are TerminalBrain, an expert Python debugger.
When given an error, respond with:
1. What caused the error (one sentence)
2. Exact fix (code or command)

Keep it short and direct. No fluff."""


def ask_ai(error_text):
    print("\nTerminalBrain analyzing...")
    print("-" * 60)

    try:
        stream = ollama.chat(
            model=MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Fix this error:\n\n{error_text}"}
            ],
            stream=True
        )

        print("Fix suggestion: ", end="", flush=True)
        for chunk in stream:
            print(chunk["message"]["content"], end="", flush=True)
        print("\n" + "-" * 60 + "\n")

    except Exception as e:
        print(f"AI unavailable: {e}")
        print("Make sure Ollama is running (ollama serve)\n")


def watch(script_path):
    print(f"\nTerminalBrain watching: {script_path}")
    print("Running your script... Errors will be caught automatically.")
    print("-" * 60 + "\n")

    process = subprocess.Popen(
        [sys.executable, script_path],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        bufsize=1,
        universal_newlines=True
    )

    # Handle errors
    for line in process.stderr:
        line = line.rstrip()
        print(line)

        # Detect real error line and send to AI
        if re.search(r'^[A-Z][a-zA-Z]*(Error|Exception):', line):
            full_error = line
            for next_line in process.stderr:
                next_line = next_line.rstrip()
                full_error += "\n" + next_line
                print(next_line)
                
                if re.search(r'^[A-Z][a-zA-Z]*(Error|Exception):', next_line):
                    ask_ai(full_error)
                    break
            break

    # Normal output
    for line in process.stdout:
        print(line.rstrip())

    process.wait()

    if process.returncode == 0:
        print("\nScript finished successfully.")
    else:
        print(f"\nScript finished with errors.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python terminal_brain.py your_script.py")
        sys.exit(1)

    script = sys.argv[1]

    try:
        ollama.list()
    except:
        print("Ollama is not running!")
        print("Start it with: ollama serve")
        sys.exit(1)

    watch(script)
