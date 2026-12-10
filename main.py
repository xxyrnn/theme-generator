import json
import os
import sys

from modules.generate_conf import ConfGenerator
from modules.generate_css import CssGenerator
from modules.generate_ini import IniGenerator
from modules.generate_json import JsonGenerator
from modules.generate_lua import LuaGenerator
from modules.generate_micro import MicroGenerator
from modules.generate_rasi import RasiGenerator
from modules.generate_toml import TomlGenerator


class Main:
    def __init__(self, themes_dir):
        self.THEMES_DIR = themes_dir

    def load_themes(self) -> tuple[dict[str, dict[str, str]], str | None]:
        COLORS_FILE = os.path.join(self.THEMES_DIR, "colors.json")

        try:
            with open(COLORS_FILE, 'r', encoding="UTF-8") as f:
                themes = json.load(f)
        except IOError:
            return ({}, "[!] ERROR - unable to open colors file")

        return (themes, None)

    def main(self) -> str | None:
        TEMPLATES_DIR = os.path.join(self.THEMES_DIR, "theme_generator", "templates")
        THEMES, err = self.load_themes()

        if err is not None:
            print(err, file=sys.stderr)
            exit(1)

        # generators
        conf_generator = ConfGenerator(self.THEMES_DIR, TEMPLATES_DIR)
        css_generator = CssGenerator(self.THEMES_DIR, TEMPLATES_DIR)
        ini_generator = IniGenerator(self.THEMES_DIR, TEMPLATES_DIR)
        json_generator = JsonGenerator(self.THEMES_DIR, TEMPLATES_DIR)
        lua_generator = LuaGenerator(self.THEMES_DIR, TEMPLATES_DIR)
        micro_generator = MicroGenerator(self.THEMES_DIR, TEMPLATES_DIR)
        rasi_generator = RasiGenerator(self.THEMES_DIR, TEMPLATES_DIR)
        toml_generator = TomlGenerator(self.THEMES_DIR, TEMPLATES_DIR)

        for theme_name, colors in THEMES.items():
            print("[*] Generating colorschemes for theme", theme_name)

            # .conf
            err = conf_generator.generate(theme_name, colors)

            if err is not None:
                print(err, file=sys.stderr)
                print("[!] ERROR - unable to generate .conf colorschemes", file=sys.stderr)
                exit(1)

            print("[*] .conf colorschemes successfully generated")

            # .css
            err = css_generator.generate(theme_name, colors)

            if err is not None:
                print(err, file=sys.stderr)
                print("[!] ERROR - unable to generate .css colorschemes", file=sys.stderr)
                exit(1)

            print("[*] .css colorschemes successfully generated")

            # .ini
            err = ini_generator.generate(theme_name, colors)

            if err is not None:
                print(err, file=sys.stderr)
                print("[!] ERROR - unable to generate .ini colorschemes", file=sys.stderr)
                exit(1)

            print("[*] .ini colorschemes successfully generated")

            # .json
            err = json_generator.generate(theme_name, colors)

            if err is not None:
                print(err, file=sys.stderr)
                print("[!] ERROR - unable to generate .json colorschemes", file=sys.stderr)
                exit(1)

            print("[*] .json colorschemes successfully generated")

            # .lua
            err = lua_generator.generate(theme_name, colors)

            if err is not None:
                print(err, file=sys.stderr)
                print("[!] ERROR - unable to generate .lua colorschemes", file=sys.stderr)
                exit(1)

            print("[*] .lua colorschemes successfully generated")

            # .micro
            err = micro_generator.generate(theme_name, colors)

            if err is not None:
                print(err, file=sys.stderr)
                print("[!] ERROR - unable to generate .micro colorschemes", file=sys.stderr)
                exit(1)

            print("[*] .micro colorschemes successfully generated")

            # .rasi
            err = rasi_generator.generate(theme_name, colors)

            if err is not None:
                print(err, file=sys.stderr)
                print("[!] ERROR - unable to generate .rasi colorschemes", file=sys.stderr)
                exit(1)

            print("[*] .rasi colorschemes successfully generated")

            # .toml
            err = toml_generator.generate(theme_name, colors)

            if err is not None:
                print(err, file=sys.stderr)
                print("[!] ERROR - unable to generate .toml colorschemes", file=sys.stderr)
                exit(1)

            print("[*] .toml colorschemes successfully generated")


if __name__ == "__main__":
    CONFIG_DIR = os.getenv(
        "XDG_CONFIG_HOME",
        os.path.join(os.getenv("HOME"), ".config")
    )

    if not os.path.isdir(CONFIG_DIR):
        print("[!] ERROR - unable to find config directory", file=sys.stderr)
        exit(1)

    THEMES_DIR = os.path.join(CONFIG_DIR, "themes")

    if not os.path.isdir(THEMES_DIR):
        print(f"[!] ERROR - {THEMES_DIR}: directory not found", file=sys.stderr)
        print("\tRun `mkdir ~/.config/themes` to create it", file=sys.stderr)
        exit(1)

    err = Main(THEMES_DIR).main()

    if err is not None:
        print(err, file=sys.stderr)
        exit(1)
