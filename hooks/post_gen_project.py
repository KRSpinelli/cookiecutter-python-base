import subprocess
from pathlib import Path


def run(command: list[str]) -> None:
    subprocess.run(command, check=True)


def main() -> None:
    project_dir = Path.cwd()

    run(["git", "init"])
    run(["uv", "sync", "--extra", "dev"])

    print()
    print("Project created successfully.")
    print(f"Next steps:")
    print(f"  cd {project_dir.name}")
    print("  uv run pytest")
    print("  uv run ruff check .")
    print()


if __name__ == "__main__":
    main()
