import importlib, pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "tools"))
MODULES = ['twap_advance_115', 'twap_slice_115']
def dec(m, h):
    code = bytes.fromhex(h) + b"\x90" * 16
    return m.decode(lambda va, n: code[va - 0x1000:va - 0x1000 + n], 0x1000)
class T(unittest.TestCase):
    def test_op(self):
        for name in MODULES:
            with self.subTest(name):
                m = importlib.import_module(name)
                for h,op,rax,rdx in [("99","cdq",0x80000000,0xFFFFFFFF),("4899","cqo",1<<63,(1<<64)-1),("6699","cwd",0x8000,0xFFFF),("99","cdq",0x7FFFFFFF,0)]:
                    row = dec(m, h)
                    self.assertEqual(row.op, op)
                    mach = m.Machine(None)
                    mach.regs[0] = rax
                    mach.regs[2] = 0
                    mach.step(row)
                    self.assertEqual(mach.regs[2], rdx)
if __name__ == "__main__":
    unittest.main()
