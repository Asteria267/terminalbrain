TerminalBrain - Day 10🧠
#hi ciggaa🤪

~Your terminal watches for errors and suggests fixes using local AI. No cloud, no API keys, no fluff.

How it works:

TerminalBrain runs your Python script as a subprocess and monitors the output line-by-line.
If your code crashes, it captures the entire traceback from its 30-line buffer—giving the AI full context of the failure.
It then sends that error to Ollama (running qwen2.5:3b on your CPU), which returns a one-sentence diagnosis and the exact code fix.

How to run:
Install Ollama and pull the model: ollama pull qwen2.5:3b

Install the helper: pip install ollama

Run the brain: python terminal_brain.py your_script.py

How to use:
Launch TerminalBrain with your script as the argument.

Code as usual. TerminalBrain stays silent while your script runs successfully.

If an error occurs, the terminal turns yellow while analyzing.

Read the green fix suggestion and apply it.

Commands
python terminal_brain.py script.py → Watch and debug a specific file

ollama serve → Ensure the local AI engine is active

Hardware concept
This is Edge AI for developers.
Instead of sending your proprietary code to a third-party server, the inference happens on your local silicon.
It treats the terminal stream as a data feed, triggering the "Brain" only when specific error patterns (like Traceback or SyntaxError) are detected.

Common fixes
Ollama not running → Make sure you've started the Ollama service.

AI too slow → Ensure you are using a lightweight model like qwen2.5:3b.

Missed error → TerminalBrain catches standard Python exceptions; if a logic error occurs without a crash, it analyzes the last 10 lines of output.

Built for Day 10 of Build Core'd Orcas 🐋
