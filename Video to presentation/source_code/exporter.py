class Exporter:
    def export_markdown(self, path, text):
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)