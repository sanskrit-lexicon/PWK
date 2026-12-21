"""Regression tests for the legacy transcoder copies (GTD ZV1, 21-12-2026).

Five shimmed copies were de-shimmed to the H9046 family pattern (direct
``range``/``chr``, the ``xrange = range``/``unichr = chr`` aliasing block
and the dead ``from __future__`` import removed):

- [`pwkvn/step0/lsprep3/transcoder.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/pwkvn/step0/lsprep3/transcoder.py)
- [`pwkvn/step0/lsprep4/transcoder.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/pwkvn/step0/lsprep4/transcoder.py)
- [`pwkvn/step0/final/transcoder.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/pwkvn/step0/final/transcoder.py)
- [`vn-sch/transcoder.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/vn-sch/transcoder.py)
- [`pwkissues/issue95/pwtranscode/transcoder.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/pwkissues/issue95/pwtranscode/transcoder.py)

All five are byte-identical post-fix (``9e0c18bd...``). The golden pairs
below were captured by running the PRE-fix copies (21-12-2026, local
tree at 3462879) against each copy's own committed table
(``as_roman.xml`` / ``hk_slp1.xml`` / ``slp1_roman.xml``) and must stay
byte-identical — the de-shim is mechanical, the FSM is untouched. Note
the tables themselves are historical artifacts (e.g. issue95's roman
table yields the imperfect "kRSNa" -> "kṇśṅa"); this suite locks the
committed behavior, it does not judge it.

[`pw_ls/pw_dhaval/abbrvwork/transcoder/transcoder.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pw_dhaval/abbrvwork/transcoder/transcoder.py)
is NOT ported: it still carries bare ``unichr()``/``xrange()`` and py2
prints (py3-crash), and its whole abbrvwork caller lane is py2-frozen
— porting the module alone would break the py2 lane. It carries a
dated FROZEN declaration instead (locked by the last test).
"""
import importlib.util
import py_compile
import re
import sys
from pathlib import Path

from conftest import REPO

# (copy, table dir, from, to, [(input, expected-golden-output), ...])
GOLDEN = [
        (
            "pwkissues/issue95/pwtranscode/transcoder.py",  # copy
            "pwkissues/issue95/pwtranscode/transcoder",  # table dir
            "slp1",
            "roman",
            [
            ('kRSNa', 'kṇśṅa'),
            ('gaNeSa', 'gaṅeśa'),
            ('deva', 'deva'),
            ('bhagavat', 'bhagavat'),
            ('karma', 'karma'),
            ('yoga', 'yoga'),
            ('veda', 'veda'),
            ('upaniSada', 'upaniśada'),
            ('mahAbArata', 'mahābārata'),
            ],
        ),
        (
            "pwkvn/step0/final/transcoder.py",  # copy
            "pwkvn/step0/final",  # table dir
            "as",
            "roman",
            [
            ('A7C2V.C2R.', 'A7C2V.C2R.'),
            ('A7K4A7RA7DARC2A', 'A7K4A7RA7DARC2A'),
            ('JOLLY,Schuld.', 'JOLLY,Schuld.'),
            ('C2AM5K.', 'C2AM5K.'),
            ('C2A7N5KH.BR.', 'C2A7ÑKH.BR.'),
            ('K4120', 'K4120'),
            ('BHOG4A-K4AR.', 'BHOG4A-K4AR.'),
            ('C2AT.BR.', 'C2AT.BR.'),
            ('RV.', 'RV.'),
            ],
        ),
        (
            "pwkvn/step0/lsprep3/transcoder.py",  # copy
            "pwkvn/step0/lsprep3",  # table dir
            "as",
            "roman",
            [
            ('A7C2V.C2R.', 'A7C2V.C2R.'),
            ('A7K4A7RA7DARC2A', 'A7K4A7RA7DARC2A'),
            ('JOLLY,Schuld.', 'JOLLY,Schuld.'),
            ('C2AM5K.', 'C2AM5K.'),
            ('C2A7N5KH.BR.', 'C2A7ÑKH.BR.'),
            ('K4120', 'K4120'),
            ('BHOG4A-K4AR.', 'BHOG4A-K4AR.'),
            ('C2AT.BR.', 'C2AT.BR.'),
            ('RV.', 'RV.'),
            ],
        ),
        (
            "pwkvn/step0/lsprep4/transcoder.py",  # copy
            "pwkvn/step0/lsprep4",  # table dir
            "as",
            "roman",
            [
            ('A7C2V.C2R.', 'A7C2V.C2R.'),
            ('A7K4A7RA7DARC2A', 'A7K4A7RA7DARC2A'),
            ('JOLLY,Schuld.', 'JOLLY,Schuld.'),
            ('C2AM5K.', 'C2AM5K.'),
            ('C2A7N5KH.BR.', 'C2A7ÑKH.BR.'),
            ('K4120', 'K4120'),
            ('BHOG4A-K4AR.', 'BHOG4A-K4AR.'),
            ('C2AT.BR.', 'C2AT.BR.'),
            ('RV.', 'RV.'),
            ],
        ),
        (
            "vn-sch/transcoder.py",  # copy
            "vn-sch/transcoder",  # table dir
            "hk",
            "slp1",
            [
            ('kRSNa', 'kfzRa'),
            ('gaNesha', 'gaResha'),
            ('advaita', 'advEta'),
            ('bhagavat', 'Bagavat'),
            ('karma', 'karma'),
            ('yoga', 'yoga'),
            ('veda', 'veda'),
            ('upaniSAd', 'upanizAd'),
            ('mahAbhArata', 'mahABArata'),
            ],
        ),
]

FROZEN_COPY = REPO / "pw_ls" / "pw_dhaval" / "abbrvwork" / "transcoder" / "transcoder.py"


def _load(rel, tdir, i):
    name = "zv1_trans_%d" % i
    spec = importlib.util.spec_from_file_location(name, REPO / rel)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    mod.transcoder_set_dir(str(REPO / tdir))
    return mod


import unittest


class TestDeShimmedTranscoderCopies(unittest.TestCase):
    def test_golden_pairs_byte_identical(self):
        for i, (rel, _tdir, frm, to, pairs) in enumerate(GOLDEN):
            with self.subTest(copy=rel):
                mod = _load(rel, _tdir, i)
                for s, want in pairs:
                    got = mod.transcoder_processString(s, frm, to)
                    self.assertEqual(got, want, (rel, s))

    def test_py3_parses_and_has_zero_shim_tokens(self):
        for rel, _tdir, _frm, _to, _pairs in GOLDEN:
            with self.subTest(copy=rel):
                py_compile.compile(str(REPO / rel), doraise=True)
                src = (REPO / rel).read_text(encoding="utf-8")
                self.assertIsNone(
                    re.search(r"\bxrange\(|\bunichr\(|\bfrom __future__\b"
                              r"|\bif python_version\b", src), rel)


class TestFrozenPwLsTranscoder(unittest.TestCase):
    def test_frozen_declaration_present_and_unichr_untouched(self):
        src = FROZEN_COPY.read_text(encoding="utf-8")
        self.assertIn("Python 2 FROZEN (declared 21-12-2026, GTD ZV1)", src)
        self.assertIn("unichr(zint)", src)  # the py3-crash, documented
        # deliberately NOT py3-compiled here: the copy is declared frozen


if __name__ == "__main__":
    unittest.main()
