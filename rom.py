import struct

class ROM:
    def __init__(self, path):
        with open(path, "rb") as f:
            self.data = f.read()

        self.title = self._read_title()

    def _read_title(self):
        # En los cartuchos GB, el título está en 0x0134–0x0143
        title_bytes = self.data[0x0134:0x0143]
        return title_bytes.decode(errors="ignore").strip("\0")
