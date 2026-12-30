# coding=utf-8
"""Regression pins for csl-devanagari issues #4 (MD), #32 (BEN), #42 (PWG).

Each test uses a verbatim excerpt from the current csl-orig SLP1 source and
asserts the exact Devanagari mirror line committed under v02/. They lock the
three converter contracts that closed those triage findings:
  #4  Devanagari belongs only inside {#...#}; {@...@} stays IAST/Latin.
  #32 Non-Sanskrit English/Latin strings (e.g. 'shower') and [PageNNNN-a + NN]
      page markers outside {#...#} are preserved byte-for-byte.
  #42 SLP1 anunasika \\~ inside {#...#} round-trips losslessly via \\ँ.
"""
import re
import unittest

from to_devanagari import convert_partially_to_devanagari
from to_slp1 import convert_partially_to_slp1

DEVANAGARI = re.compile(r'[\u0900-\u097F]')
AT_SPAN = re.compile(r'\{@[^}]*\}')


class IssueContractRegressionTest(unittest.TestCase):
    def test_issue_4_md_devanagari_only_inside_hash_spans(self):
        # csl-orig/v02/md/md.txt line 80 -> v02/md/md.txt line 80
        slp1 = (
            '{#aMsakUwa#}¦ aṃsa-kūṭa, <lex>m.</lex> top of the shoulder; '
            '🞄{@-pṛṣṭha,@} <lex>n.</lex> ridge of the shoulder.'
        )
        expected = (
            '{#अंसकूट#}¦ aṃsa-kūṭa, <lex>m.</lex> top of the shoulder; '
            '🞄{@-pṛṣṭha,@} <lex>n.</lex> ridge of the shoulder.'
        )
        out = convert_partially_to_devanagari('{#', '#}', 'slp1', slp1)
        self.assertEqual(out, expected)
        self.assertEqual(
            [m.group(0) for m in AT_SPAN.finditer(out) if DEVANAGARI.search(m.group(0))],
            [],
        )

    def test_issue_4_gra_at_span_stays_iast(self):
        # csl-orig/v02/gra/gra.txt line 55286 (accented scheme, slp1_accented)
        slp1 = '<div n="Pf">{@-ā́@} 1〉 {%sich gut verstehen%}'
        out = convert_partially_to_devanagari('{#', '#}', 'slp1_accented', slp1)
        self.assertEqual(out, slp1)
        self.assertFalse(DEVANAGARI.search(out))

    def test_issue_32_ben_english_sh_and_page_marker_preserved(self):
        # csl-orig/v02/ben/ben.txt line 76444 -> v02/ben/ben.txt line 76444
        slp1 = (
            '--With {#samA#} {%sam-ā%}, {@1.@} To approach, '
            '[Page1000-a + 43] <ls>Chr. 58, 10</ls>.'
        )
        expected = (
            '--With {#समा#} {%sam-ā%}, {@1.@} To approach, '
            '[Page1000-a + 43] <ls>Chr. 58, 10</ls>.'
        )
        out = convert_partially_to_devanagari('{#', '#}', 'slp1', slp1)
        self.assertEqual(out, expected)
        self.assertIn('To approach', out)
        self.assertIn('[Page1000-a + 43]', out)

    def test_issue_32_ben_english_sh_not_retrograded(self):
        slp1 = 'the eyelashes and <ab>Engl.</ab> shower <ls>Man. 2, 178</ls>'
        out = convert_partially_to_devanagari('{#', '#}', 'slp1', slp1)
        self.assertEqual(out, slp1)
        self.assertNotIn('ṣ', out)

    def test_issue_42_pwg_anunasika_roundtrip(self):
        # csl-orig/v02/pwg/pwg.txt line 13639 -> v02/pwg/pwg.txt line 13639
        slp1 = r'<div n="1">— 2〉 {%das Zeichen für den nasalen Nachklang%} ({#\~#}): {#niranunAsika, sAnunAsika#} <ls>VOP. 2,28</ls>.'
        expected = r'<div n="1">— 2〉 {%das Zeichen für den nasalen Nachklang%} ({#\ँ#}): {#निरनुनासिक, सानुनासिक#} <ls>VOP. 2,28</ls>.'
        dev = convert_partially_to_devanagari('{#', '#}', 'slp1', slp1)
        self.assertEqual(dev, expected)
        self.assertEqual(convert_partially_to_slp1('{#', '#}', 'slp1_accented', dev), slp1)


if __name__ == '__main__':
    unittest.main()
