"""Run the commands of guide.txt, and tell Testoor whether each one still prints what the guide shows under it."""
import subprocess

commands = []
for line in open("guide.txt", encoding="utf-8").read().splitlines():
    if line.startswith("> "):
        commands.append((line[2:], []))
        open_block = True
    elif commands and open_block and line:
        commands[-1][1].append(line)
    else:
        open_block = False

print("[testoor plan", str(len(commands)) + "]")
for command, shown in commands:
    print("[testoor stop", command + "]")
    printed = subprocess.run(command.split(), capture_output=True, text=True).stdout.splitlines()
    if printed == shown:
        print("[testoor ok it prints what the guide shows]")
    else:
        print("[testoor fail it prints what the guide shows]")
        print("    expected:", " / ".join(shown))
        print("    got:     ", " / ".join(printed))
