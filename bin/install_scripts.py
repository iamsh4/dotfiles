from pathlib import Path
import os
import subprocess 

# Example: ~/.local/share/applications/run-my-script.desktop
template = """
[Desktop Entry]
Type=Application
Name={SCRIPT_NAME}
Exec={SCRIPT_PATH}
Icon={ICON}
Terminal=false
Categories=Utility;Settings;
X-KDE-Shortcuts={SHORTCUT}
"""

def nuke_all_desktop_files():
    for file in Path("~/.local/share/applications").expanduser().glob("dotfiles-*.desktop"):
        file.unlink()

def refresh_desktop_database():
    subprocess.run(["kbuildsycoca6"])

def install_script(script_path: Path, script_name: str, shortcut: str, icon: str):
    script_path = script_path.resolve()

    desktop_file = template.format(
        SCRIPT_NAME=script_name,
        SCRIPT_PATH=script_path,
        ICON=icon,
        SHORTCUT=shortcut
    )

    output_path = Path(f"~/.local/share/applications/dotfiles-{script_name}.desktop").expanduser()
    print(f"Installing {script_name} to {output_path}")
    with open(output_path, "w") as f:
        f.write(desktop_file)

def force_kde_refresh():
    subprocess.run(["kbuildsycoca6", "--noincremental"], capture_output=True)

# As a breadcrumb for the future. If a desktop file is broken and later fixed, you may need to refresh
# the shortcut service like:
# 1. qdbus-qt6 org.kde.kglobalaccel | grep dotfiles
# 2. qdbus-qt6 org.kde.kglobalaccel /component/dotfiles_cycle_audio_sink_desktop org.kde.kglobalaccel.Component.cleanUp
# 3. Then run install again

if __name__ == "__main__":
    # Get path of this script
    scripts_dir = Path(__file__).expanduser().parent
    os.makedirs(Path("~/.local/share/applications").expanduser(), exist_ok=True)

    nuke_all_desktop_files()

    install_script(
        script_path=scripts_dir / "cycle-audio-sink.py",
        script_name="cycle-audio-sink",
        shortcut="Meta+Ctrl+V",
        icon="audio-card",
    )

    force_kde_refresh()
