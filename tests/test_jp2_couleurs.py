"""3.02 (F4GOP) : JPEG 2000 du mode EasyPal avec les couleurs regroupées (comme EasyPal) : image plus
nette à taille égale."""
import io
import os
import sys
import unittest

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))


class Jp2Couleurs(unittest.TestCase):
    def setUp(self):
        try:
            import engine
        except (ImportError, OSError) as e:
            raise unittest.SkipTest(str(e))
        self.engine = engine
        # photo simulée : même relief dans les trois couleurs, teintes différentes
        g = np.random.default_rng(1).normal(0, 60, (60, 80))
        g = np.asarray(Image.fromarray((g + 128).clip(0, 255).astype("uint8")).resize((320, 240), Image.BICUBIC),
                       float)
        self.im = Image.fromarray(np.stack([g, g * 0.8 + 20, g * 0.6 + 60], -1).clip(0, 255).astype("uint8"))

    def err(self, data):
        a = np.asarray(self.im, float) - np.asarray(Image.open(io.BytesIO(data)).convert("RGB"), float)
        return (a * a).mean()

    def test_couleurs_regroupees(self):
        d = self.engine._encode(self.im, "jp2", 40, 6)
        cod = d.index(b"\xff\x52")
        self.assertEqual(d[cod + 8], 1)                    # « multiple component transformation »

    def test_plus_net_a_taille_egale(self):
        d = self.engine._encode(self.im, "jp2", 30, 6)
        b = io.BytesIO()
        self.im.save(b, "JPEG2000", quality_mode="rates", quality_layers=[2 ** (8 - 30 / 12)], irreversible=True)
        self.assertLess(len(d), len(b.getvalue()) * 1.05)
        self.assertLess(self.err(d), self.err(b.getvalue()) * 0.8)


if __name__ == "__main__":
    unittest.main()
