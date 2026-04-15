class PresentationBuilder:
    def build_marp(self, slides):
        parts = []
        for slide in slides:
            parts.append("---")
            parts.append(f"# {slide.title}")
            parts.append(slide.content)
            if slide.image_path:
                parts.append(f"![bg contain]({slide.image_path})")
            parts.append("")
        return "\n".join(parts)