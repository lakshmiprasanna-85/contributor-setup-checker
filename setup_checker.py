"""Check common development tools for a new contributor."""
import argparse
import json
import shutil
import subprocess

TOOLS = {
    "git": ("git", "--version"),
    "python": ("python", "--version"),
    "node": ("node", "--version"),
    "java": ("java", "-version"),
    "go": ("go", "version"),
    "rust": ("rustc", "--version"),
    "npm": ("npm", "--version"),
}


def check_tools(which=shutil.which, run=subprocess.run):
    results = []
    for name, command in TOOLS.items():
        executable = which(command[0])
        if not executable:
            results.append({"tool": name, "status": "missing", "version": ""})
            continue
        try:
            result = run([executable, command[1]], capture_output=True,
                         text=True, timeout=5, check=True)
            version = (result.stdout or result.stderr).strip().splitlines()
            version = version[0] if version else ""
            status = "installed"
        except (OSError, subprocess.SubprocessError):
            version, status = "", "version unavailable"
        results.append({"tool": name, "status": status, "version": version})
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="print JSON output")
    args = parser.parse_args()
    results = check_tools()
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for item in results:
            detail = item["version"] or item["status"]
            print(f'{item["tool"]}: {detail}')
        if any(item["status"] == "missing" for item in results):
            print("Install missing tools only if your project requires them.")
            for item in results:
                if item["status"] == "missing":
                    print(f'  {item["tool"]}: see your project README for setup instructions.')


if __name__ == "__main__":
    main()

