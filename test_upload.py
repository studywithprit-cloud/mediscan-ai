from io import BytesIO
from unittest import TestCase
from unittest.mock import patch
from fastapi.testclient import TestClient
from PIL import Image
import app


class UploadTests(TestCase):
    client = TestClient(app.app)

    def send(self, data):
        return self.client.post("/inspect", files={"file": ("test.png", data, "image/png")})

    def test_upload(self):
        buf = BytesIO()
        Image.new("RGB", (17, 13)).save(buf, "PNG")
        data = buf.getvalue()
        self.assertEqual(self.send(data).json(), dict(format="PNG", width=17, height=13, bytes=len(data)))
        self.assertEqual(self.send(data[:30]).status_code, 400)
        with patch.object(app, "MAX_UPLOAD_BYTES", 5):
            self.assertEqual(self.send(data).status_code, 413)

    def test_no_analysis(self):
        self.assertEqual(self.client.post("/scan").status_code, 503)
        self.assertEqual(self.send(b"").status_code, 400)
        self.assertEqual(self.send(b"invalid").status_code, 400)

    def test_reject_multiple_frames(self):
        buf = BytesIO()
        Image.new("RGB", (12, 12), "red").save(
            buf, format="PNG", save_all=True,
            append_images=[Image.new("RGB", (12, 12), "blue")])
        self.assertEqual(self.send(buf.getvalue()).status_code, 415)
