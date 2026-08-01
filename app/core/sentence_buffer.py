import re


class SentenceBuffer:
    def __init__(self):
        self.buffer = ""

    def add(self, text: str):
        """
        Add streamed text and return any complete sentences.
        """
        self.buffer += text

        pattern = r"(.+?[.!?])(?:\s|$)"

        sentences = []

        while True:
            match = re.match(pattern, self.buffer)

            if not match:
                break

            sentence = match.group(1).strip()

            sentences.append(sentence)

            self.buffer = self.buffer[match.end():]

        return sentences

    def flush(self):
        """
        Return any remaining text.
        """
        remaining = self.buffer.strip()
        self.buffer = ""
        return remaining