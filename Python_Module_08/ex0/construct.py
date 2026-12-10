import os
import site
import sys


def is_in_venv() -> bool:
    return sys.prefix != sys.base_prefix


def get_site_packages() -> list[str]:
    try:
        return site.getsitepackages()
    except AttributeError:
        return [p for p in sys.path if p.endswith("site-packages")]


def show_outside() -> None:
    print("MATRIX STATUS: You're still plugged in\n")
    print(f"Current Python: {sys.executable}")
    print("Virtual Environment: None detected\n")
    print("WARNING: You're in the global environment!")
    print("The machines can see everything you install.\n")
    print("Global package installation path:")
    for path in get_site_packages():
        print(f"  {path}")
    print("\nTo enter the construct, run:")
    print("python -m venv matrix_env")
    print("source matrix_env/bin/activate  # On Unix")
    print("matrix_env\\Scripts\\activate     # On Windows\n")
    print("Then run this program again.")


def show_inside() -> None:
    env_path = sys.prefix
    env_name = os.path.basename(env_path)
    print("MATRIX STATUS: Welcome to the construct\n")
    print(f"Current Python: {sys.executable}")
    print(f"Virtual Environment: {env_name}")
    print(f"Environment Path: {env_path}\n")
    print("SUCCESS: You're in an isolated environment!")
    print("Safe to install packages without affecting")
    print("the global system.\n")
    print("Package installation path:")
    for path in get_site_packages():
        print(f"  {path}")
    print("\nGlobal Python (outside the construct):")
    print(f"  {sys.base_prefix}")


def main() -> None:
    if is_in_venv():
        show_inside()
    else:
        show_outside()


if __name__ == "__main__":
    main()
