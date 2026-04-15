from source_code.slide import Slide

class Recognizer:
    def recognize(self, frame, border):
        raise NotImplementedError

class MockRecognizer(Recognizer):
    def recognize(self, frame, border):
        return Slide(
            title="Detected slide",
            content="This is mock recognized text.",
            image_path="frame_001.png"
        )