import subprocess

def ping():
    target = input("Target > ")
    result = subprocess.run(
        ["ping", "-c" "4", target],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        print("Host is reachable")
    else:
        print("Host is unreachable")


ping()