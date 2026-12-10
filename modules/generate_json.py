import json
import os


class JsonGenerator:
    def __init__(self, config_dir: str, templates_dir: str):
        self.config_dir = config_dir
        self.templates_dir = os.path.join(templates_dir, "json")

    def _create_content(self, filename: str, colors: dict[str, str]) -> tuple[dict[str, str], str | None]:
        template = os.path.join(self.templates_dir, filename)
        content = {}

        if not os.path.isfile(template):
            return (content, f"[!] ERROR - {template}: file not found")

        try:
            with open(template, 'r', encoding="UTF-8") as f:
                j = json.load(f)
        except IOError:
            return ({}, f"[!] ERROR - unable to read {template}")

        for k, v in j.items():
            pass  # TODO: implement

        return (content, None)

    def generate(self, theme_name: str, colors: dict[str, str]) -> str | None:
        output_path = os.path.join(self.config_dir, theme_name, "colorschemes")

        for template in os.listdir(self.templates_dir):
            output_file = os.path.join(output_path, template)
            content, err = self._create_content(template, colors)

            if err is not None:
                return err

            try:
                with open(output_file, 'w', encoding="UTF-8") as f:
                    json.dump(content, f)
            except IOError:
                return f"[!] ERROR - unable to write {template} for theme {theme_name}"

        return None
