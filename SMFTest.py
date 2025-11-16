import unittest
from SMF import SMF

class TestSMF(unittest.TestCase):
    def test1(self):
        smf = SMF()
        smf.data = [0x00]
        smf.offset = 0
        self.assertEqual(0x00, smf.read_delta())

    def test2(self):
        smf = SMF()
        smf.data = [0x40]
        smf.offset = 0
        self.assertEqual(0x40, smf.read_delta())

    def test3(self):
        smf = SMF()
        smf.data = [0x7f]
        smf.offset = 0
        self.assertEqual(0x7f, smf.read_delta())

    def test4(self):
        smf = SMF()
        smf.data = [0x81, 0x00]
        smf.offset = 0
        self.assertEqual(0x80, smf.read_delta())

    def test5(self):
        smf = SMF()
        smf.data = [0xc0, 0x00]
        smf.offset = 0
        self.assertEqual(0x2000, smf.read_delta())

    def test6(self):
        smf = SMF()
        smf.data = [0xff, 0x7f]
        smf.offset = 0
        self.assertEqual(0x3fff, smf.read_delta())

