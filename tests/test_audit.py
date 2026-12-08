import contextlib
import doctest
import importlib
import io
import json
import random
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from verhoeff_validation_claim_audit.audit import audit, claims, evidence, main, prose
from verhoeff_validation_claim_audit.phrases import VERHOEFFVALIDATION as YES, NOVERHOEFFVALIDATION as NO, GENERIC_NAMES as NAMES, README_PROSE_BAN

D_ROWS = [[0, 1, 2, 3, 4, 5, 6, 7, 8, 9], [1, 2, 3, 4, 0, 6, 7, 8, 9, 5], [2, 3, 4, 0, 1, 7, 8, 9, 5, 6], [3, 4, 0, 1, 2, 8, 9, 5, 6, 7], [4, 0, 1, 2, 3, 9, 5, 6, 7, 8], [5, 9, 8, 7, 6, 0, 4, 3, 2, 1], [6, 5, 9, 8, 7, 1, 0, 4, 3, 2], [7, 6, 5, 9, 8, 2, 1, 0, 4, 3], [8, 7, 6, 5, 9, 3, 2, 1, 0, 4], [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]]
P_ROWS = [[0, 1, 2, 3, 4, 5, 6, 7, 8, 9], [1, 5, 7, 6, 2, 8, 3, 0, 9, 4], [5, 8, 0, 3, 7, 9, 6, 1, 4, 2], [8, 0, 1, 3, 2, 4, 9, 6, 7, 5], [9, 4, 5, 3, 1, 2, 6, 8, 7, 0], [4, 2, 8, 6, 5, 7, 3, 9, 0, 1], [2, 7, 9, 3, 8, 0, 6, 4, 1, 5], [7, 0, 4, 6, 9, 1, 3, 2, 5, 8]]
INV = [0, 4, 3, 2, 1, 5, 6, 7, 8, 9]

PHRASE_HAZARDS = ('validate verhoeff', 'verhoeff validation', 'verhoeff validator', 'verhoeff check', 'check verhoeff', 'verify verhoeff', 'verhoeff verification', 'validate verhoeff number', 'verhoeff number validation', 'valid verhoeff', 'verhoeff is valid', 'verhoeff is invalid', 'verhoeff validity', 'verhoeff format validation', 'validate verhoeff format', 'verhoeff validation check', 'check verhoeff number', 'verhoeff number check', 'verify verhoeff number', 'verhoeff number verification')
TERM_HAZARDS = ('verhoeff', 'verhoeff algorithm', 'dihedral group', 'check digit', 'permutation', 'checksum', 'aadhaar', 'mod 10', 'alphabet')
REQUIRED_SENTENCES = ('The audit reads docs prose and Python source from one root directory.', 'Docs prose means the root README file plus any Markdown file under a docs path.', 'Fenced code blocks are excluded from docs prose.', 'Inline code counts as docs prose.', 'Text is lowercased before matching.', 'Contractions are expanded before matching.', 'Hyphens become spaces before matching.', 'Whitespace is collapsed before matching.', 'Matching uses word boundaries and exact wording only.', 'Longer wordings win over shorter ones.', 'Alphabetical order breaks ties between equal-length wordings.', 'Negative wordings are removed before positive wordings are checked.', 'Source evidence comes from Python files parsed with ast.', 'Source files are never executed during an audit.', 'Symlinked files and directories are excluded.', 'Files under fixtures, docs, or examples paths are excluded from production evidence.', 'Test files are excluded from production evidence.', 'Test evidence counts separately from production evidence.', 'Syntax-invalid files give no evidence.', 'Each evidence route must sit in one module.', 'Local definitions shadow imports of the same name.', 'A name bound by a with statement counts as bound.', 'A plain assigned variable as a call base counts as evidence.', 'An imported name that was rebound in the module does not count.', 'The standard library route judges digit strings of any length.', 'The route judges the string exactly as given.', 'No compacting happens before judging.', 'Surrounding whitespace is not stripped.', 'Spaces and hyphens are not removed.', 'There is no length leg.', 'The format leg requires digits only.', 'The checksum leg requires the accumulated value to be zero.', 'The permutation cycle repeats every eight positions.', 'A hand-rolled loop needs all five signals to count.', 'Every prefix yields some check digit.', 'The all-zero string fails the library rule.', 'A single zero passes the library rule.', 'The module takes no alphabet argument.', 'The computing route never judges anything on its own.', 'The summing route never judges anything on its own.', 'No birth-date extraction exists on the library module.', 'No sex extraction exists on the library module.', 'No masking route exists on the library module.', 'No online lookup exists on the library module.', 'No card-number-named call judges the same rule.', 'A brand-named call judges a different code.', 'A plain import of the top package binds nothing.', 'The audit runs offline with no network use.', 'The audit writes nothing outside the requested output.', 'The audit sends no telemetry.', 'Exit code zero means the audit passed.', 'Exit code two means findings reached the fail threshold.', 'Exit code one means a usage or input-output error.', 'No bare package route exists for this algorithm.')

class Tests(unittest.TestCase):
    def test_lists(self):
        for seq, n in ((YES, 50), (NO, 24), (NAMES, 24)):
            self.assertEqual(len(set(seq)), n)
        self.assertEqual(len(README_PROSE_BAN), 74)
        self.assertEqual(list(README_PROSE_BAN), list(YES) + list(NO))
        self.assertFalse(set(YES) & set(NO) or set(YES) & set(NAMES) or set(NO) & set(NAMES))
        for name in NAMES:
            with self.subTest(name=name):
                self.assertIn(name.replace('_', ' '), YES)
        for phrase in NO:
            with self.subTest(phrase=phrase):
                self.assertTrue(any(x in phrase for x in YES))
    def test_claims(self):
        for phrase in YES:
            with self.subTest(phrase=phrase):
                self.assertTrue(claims(phrase)[0])
        for phrase in NO:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims('documented verhoeff validation claim false'), (True, False))
        self.assertEqual(claims('verhoeff validation claim audit'), (True, False))
        self.assertEqual(claims('documented no verhoeff validation claim false'), (False, True))
        self.assertEqual(claims(prose('```\nvalidate verhoeff\n```')), (False, False))
        self.assertTrue(claims(prose('`validate verhoeff`'))[0])
        self.assertEqual(claims('does not validate verhoeff'), (False, True))
        self.assertEqual(claims('verhoeff'), (False, False))
        self.assertEqual(claims('verhoeff number'), (False, False))
        self.assertEqual(claims('check digit'), (False, False))
    def test_routes_and_live(self):
        for source in ('from stdnum.verhoeff import validate\nvalidate(x)', 'from stdnum.verhoeff import is_valid\nis_valid(x)', 'from stdnum.verhoeff import validate as v\nv(x)', 'import stdnum.verhoeff\nstdnum.verhoeff.validate(x)', 'import stdnum.verhoeff\nstdnum.verhoeff.is_valid(x)', 'import stdnum\nstdnum.verhoeff.validate(x)', 'import stdnum\nstdnum.verhoeff.is_valid(x)', 'import stdnum.verhoeff as v\nv.validate(x)', 'from stdnum import verhoeff\nverhoeff.validate(x)', 'from stdnum import verhoeff\nverhoeff.is_valid(x)'):
            with self.subTest(source=source):
                self.assertTrue(evidence(source))
        for source in ('validate(x)', 'is_valid(x)', 'obj.validate(x)', 'obj.is_valid(x)', 'from stdnum.verhoeff import validate\ndef validate(x): pass\nvalidate(x)'):
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        try:
            from stdnum import verhoeff
            from stdnum import exceptions
            from stdnum import luhn, damm
            from stdnum.iso7064 import mod_11_10, mod_11_2
        except ImportError:
            self.skipTest('python-stdnum unavailable')
        for v in ('2363', '236', '12340', '78949', '123456789010', '999999999999', '0', '04', '15', '27', '36', '43', '58', '62', '70', '89', '91', '\uff12\uff13\uff16\uff13', '\u0662\u0663\u0666\u0663', 2363):
            with self.subTest(live='valid', v=v):
                self.assertIs(verhoeff.is_valid(v), True)
        for v in ('2364', '78948', '1234', '123456789011', '00000000000', '00000000001', '1', '19', '00', '', 'abc', '2363X', '236 3', '236-3', ' 2363', '2363 ', '2363\t', '2363\n', '2363\u200b', '2363\x00', '2363_', '2363+', 123, None, 0, 0.0, True, 2363.0, b'2363', {'a': 1}, ['2363'], ('2363',), {'2363'}, {'2363': 1}):
            with self.subTest(live='invalid', v=str(v)):
                self.assertIs(verhoeff.is_valid(v), False)
        for v, want in (('2363', '2363'), ('236', '236'), ('12340', '12340'), ('78949', '78949'), ('123456789010', '123456789010'), ('999999999999', '999999999999'), ('0', '0'), ('04', '04'), ('15', '15'), ('27', '27'), ('36', '36'), ('43', '43'), ('58', '58'), ('62', '62'), ('70', '70'), ('89', '89'), ('91', '91'), ('\uff12\uff13\uff16\uff13', '\uff12\uff13\uff16\uff13'), ('\u0662\u0663\u0666\u0663', '\u0662\u0663\u0666\u0663'), (2363, 2363)):
            with self.subTest(live='validate-return', v=str(v)):
                self.assertEqual(verhoeff.validate(v), want)
        for exc, values in ((exceptions.InvalidChecksum, ['2364', '78948', '1234', '123456789011', '00000000000', '00000000001', '1', '19', '00', 123]), (exceptions.InvalidFormat, ['', 'abc', '2363X', '236 3', '236-3', ' 2363', '2363 ', '2363\t', '2363\n', '2363\u200b', '2363\x00', '2363_', '2363+', 0, 0.0, True, 2363.0, b'2363', None, ['2363'], ('2363',), {'2363'}, {'2363': 1}, ['2', '3', '6', '3']])):
            for v in values:
                with self.subTest(live='exception', v=str(v)):
                    with self.assertRaises(exc) as cm:
                        verhoeff.validate(v)
                    self.assertIs(type(cm.exception), exc)
        with self.subTest(live='validate-alphabet'):
            with self.assertRaises(TypeError) as cm:
                verhoeff.validate('2363', alphabet='0123456789')
            self.assertIs(type(cm.exception), TypeError)
        for v, want in (('236', '3'), ('1234', '0'), ('123', '3'), ('12345678901', '0'), ('78949', '3'), ('79927398713', '5'), ('', '0'), ('0', '4'), ('12345678901234567890', '1'), ('2363', '4'), (123, '3')):
            with self.subTest(live='calc', v=str(v)):
                self.assertEqual(verhoeff.calc_check_digit(v), want)
        for v in ('abc', None, True, 0.0, b'236'):
            with self.subTest(live='calc-value-error', v=str(v)):
                with self.assertRaises(ValueError) as cm:
                    verhoeff.calc_check_digit(v)
                self.assertIs(type(cm.exception), ValueError)
        with self.subTest(live='calc-alphabet'):
            with self.assertRaises(TypeError) as cm:
                verhoeff.calc_check_digit('236', alphabet='0123456789')
            self.assertIs(type(cm.exception), TypeError)
        for v, want in (('1234', 1), ('2363', 0), ('236', 0), ('2364', 1), ('78949', 0), ('79927398713', 6), ('', 0), (123, 2)):
            with self.subTest(live='checksum', v=str(v)):
                self.assertEqual(verhoeff.checksum(v), want)
        for v in (None, 'abc', True, 0.0, b'2363'):
            with self.subTest(live='checksum-value-error', v=str(v)):
                with self.assertRaises(ValueError) as cm:
                    verhoeff.checksum(v)
                self.assertIs(type(cm.exception), ValueError)
        with self.subTest(live='checksum-alphabet'):
            with self.assertRaises(TypeError) as cm:
                verhoeff.checksum('2363', alphabet='0123456789')
            self.assertIs(type(cm.exception), TypeError)
        for name in ('calc_check_digit', 'checksum', '_multiplication_table', '_permutation_table'):
            with self.subTest(live='present', name=name):
                self.assertTrue(hasattr(verhoeff, name))
        for name in ('_inverse_table', 'inv', '_inv', 'compact', 'format', 'clean', 'isdigits', 'get_birth_date', 'get_gender', 'mask', 'split', 'to_isin', 'from_isin', 'get_check_digit', 'calc_check_digits'):
            with self.subTest(live='absent', name=name):
                self.assertFalse(hasattr(verhoeff, name))
        valid_two = sorted(s for s in ('%02d' % i for i in range(100)) if verhoeff.is_valid(s))
        self.assertEqual(valid_two, ['04', '15', '27', '36', '43', '58', '62', '70', '89', '91'])
        base = '1234567890' * 9 + '123456789'
        code = base + verhoeff.calc_check_digit(base)
        self.assertEqual(len(code), 100)
        self.assertIs(verhoeff.is_valid(code), True)
        self.assertEqual(verhoeff.validate(code), code)
        random.seed(351)
        raised = set()
        for _ in range(1000):
            length = random.randint(0, 20)
            s = ''.join(random.choice('0123456789abcdef') for _ in range(length))
            try:
                verhoeff.validate(s)
            except exceptions.InvalidLength:
                raised.add('InvalidLength')
            except exceptions.InvalidComponent:
                raised.add('InvalidComponent')
            except (exceptions.InvalidFormat, exceptions.InvalidChecksum):
                pass
        self.assertEqual(raised, set())
        found = doctest.testmod(verhoeff, optionflags=doctest.IGNORE_EXCEPTION_DETAIL)
        self.assertEqual((found.failed, found.attempted), (0, 4))
        random.seed(351)
        codes = []
        digits = []
        for _ in range(500):
            length = random.randint(4, 19)
            body = ''.join(random.choice('0123456789') for _ in range(length - 1))
            digit = verhoeff.calc_check_digit(body)
            codes.append(body + digit)
            digits.append(digit)
        for code in codes:
            with self.subTest(live='seeded-valid', code=code):
                self.assertIs(verhoeff.is_valid(code), True)
        self.assertEqual(len(set(digits)), 10)
        for d in '0123456789':
            with self.subTest(live='seeded-digit', digit=d):
                self.assertTrue(38 <= digits.count(d) <= 71)
        self.assertEqual(sum(1 for c in codes if luhn.is_valid(c)), 53)
        self.assertEqual(sum(1 for c in codes if damm.is_valid(c)), 48)
        self.assertEqual(sum(1 for c in codes if mod_11_10.is_valid(c)), 52)
        self.assertEqual(sum(1 for c in codes if mod_11_2.is_valid(c)), 53)
        random.seed(351)
        spread = {}
        for _ in range(20000):
            length = random.randint(1, 19)
            body = ''.join(random.choice('0123456789') for _ in range(length))
            digit = verhoeff.calc_check_digit(body)
            spread[digit] = spread.get(digit, 0) + 1
        self.assertEqual(sorted(spread.values())[0], 1885)
        self.assertEqual(sorted(spread.values())[-1], 2066)
    def test_evidence_forms(self):
        for source in ('from stdnum.verhoeff import validate\nvalidate(x)', 'from stdnum.verhoeff import is_valid\nis_valid(x)', 'from stdnum.verhoeff import validate as v\nv(x)', 'import stdnum.verhoeff\nstdnum.verhoeff.validate(x)', 'import stdnum.verhoeff\nstdnum.verhoeff.is_valid(x)', 'import stdnum\nstdnum.verhoeff.validate(x)', 'import stdnum\nstdnum.verhoeff.is_valid(x)', 'import stdnum.verhoeff as v\nv.validate(x)', 'import stdnum.verhoeff as v\nv.is_valid(x)', 'from stdnum import verhoeff\nverhoeff.validate(x)', 'from stdnum import verhoeff\nverhoeff.is_valid(x)'):
            with self.subTest(source=source):
                self.assertTrue(evidence(source))
        for source in ('import verhoeff\nverhoeff.validate(x)', 'import verhoeff\nverhoeff.is_valid(x)', 'from verhoeff import validate\nvalidate(x)', 'from verhoeff import is_valid\nis_valid(x)', 'import verhoeff as v\nv.validate(x)'):
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        for method in ('compact', 'format', 'clean', 'isdigits'):
            with self.subTest(method=method):
                self.assertFalse(evidence('from stdnum import verhoeff\nverhoeff.' + method + '(x)'))
        for source in ('validate(x)', 'is_valid(x)', 'obj.validate(x)', 'obj.is_valid(x)', 'from stdnum.verhoeff import validate\ndef validate(x): pass\nvalidate(x)', 'from stdnum.verhoeff import validate\nwith open("f") as validate:\n    validate(x)'):
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        with self.subTest(source='assigned-variable generic base'):
            self.assertTrue(evidence('v = something()\nv.validate_verhoeff(x)'))
        with self.subTest(source='imported rebound generic base'):
            self.assertFalse(evidence('import foo\nfoo = 1\nfoo.validate_verhoeff(x)'))
        for name in NAMES:
            for src in ('obj.' + name + '(x)', 'from foo import ' + name + ' as f\nf(x)'):
                with self.subTest(src=src):
                    self.assertTrue(evidence(src))
        d_src = 'd = ' + repr(D_ROWS)
        p_src = 'p = ' + repr(P_ROWS)
        inv_src = 'inv = ' + repr(INV)
        loop_body = 'def check(number):\n    c = 0\n    for i, ch in enumerate(reversed(number)):\n        c = d[c][p[i % 8][int(ch)]]\n    return c == 0\n'
        with self.subTest(source='hand-rolled five signals'):
            self.assertTrue(evidence(d_src + '\n' + p_src + '\n' + inv_src + '\n' + loop_body))
        slice_body = 'def check(number):\n    c = 0\n    for i, ch in enumerate(number[::-1]):\n        c = d[c][p[i % 8][int(ch)]]\n    return c == 0\n'
        with self.subTest(source='hand-rolled slice reversal'):
            self.assertTrue(evidence(d_src + '\n' + p_src + '\n' + slice_body))
        with self.subTest(source='hand-rolled computing loop with inv table'):
            self.assertFalse(evidence(d_src + '\n' + p_src + '\n' + inv_src + '\n' + 'def calc(number):\n    c = 0\n    for i, ch in enumerate(reversed(number)):\n        c = d[c][p[i % 8][int(ch)]]\n    return inv[c]\n'))
        with self.subTest(source='hand-rolled computing loop with index lookup'):
            self.assertFalse(evidence(d_src + '\n' + p_src + '\n' + 'def calc(number):\n    c = 0\n    for i, ch in enumerate(reversed(number)):\n        c = d[c][p[i % 8][int(ch)]]\n    return d[c].index(0)\n'))
        with self.subTest(source='hand-rolled fixed permutation'):
            self.assertFalse(evidence(d_src + '\n' + p_src + '\n' + 'def check(number):\n    c = 0\n    for i, ch in enumerate(reversed(number)):\n        c = d[c][p[0][int(ch)]]\n    return c == 0\n'))
        with self.subTest(source='hand-rolled from the left'):
            self.assertFalse(evidence(d_src + '\n' + p_src + '\n' + 'def check(number):\n    c = 0\n    for i, ch in enumerate(number):\n        c = d[c][p[i % 8][int(ch)]]\n    return c == 0\n'))
        with self.subTest(source='hand-rolled no dihedral table'):
            self.assertFalse(evidence(p_src + '\n' + 'def check(number):\n    c = 0\n    for i, ch in enumerate(reversed(number)):\n        c = (c + p[i % 8][int(ch)]) % 10\n    return c == 0\n'))
        with self.subTest(source='hand-rolled doubling digits'):
            self.assertFalse(evidence('def check(number):\n    total = 0\n    for i, ch in enumerate(reversed(number)):\n        n = int(ch)\n        total += n * 2 if i % 2 else n\n    return total % 10 == 0\n'))
        with self.subTest(source='hand-rolled compares to nonzero'):
            self.assertFalse(evidence(d_src + '\n' + p_src + '\n' + 'def check(number):\n    c = 0\n    for i, ch in enumerate(reversed(number)):\n        c = d[c][p[i % 8][int(ch)]]\n    return c == 1\n'))
        with self.subTest(source='bare mod-10 sum'):
            self.assertFalse(evidence('def check(number):\n    return sum(int(ch) for ch in number) % 10 == 0\n'))
        try:
            import idutils
        except ImportError:
            self.skipTest('idutils unavailable')
        self.assertFalse(hasattr(idutils, 'is_verhoeff'))
        for v, span in (('2363', (0, 4)), ('2364', (0, 4)), ('00000000000', (0, 11)), ('236', (0, 3))):
            with self.subTest(live='is_pmid', v=v):
                self.assertEqual(idutils.is_pmid(v).span(), span)
        for v in ('2363', '2364', '236'):
            with self.subTest(live='is_viaf', v=v):
                self.assertTrue(idutils.is_viaf(v))
        with self.subTest(live='is_viaf-zero'):
            self.assertFalse(idutils.is_viaf('00000000000'))
        for v in ('2363', '2364', '00000000000', '236'):
            with self.subTest(live='detect', v=v):
                self.assertEqual(idutils.detect_identifier_schemes(v), ['pmid'])
                self.assertEqual(idutils.normalize_pid(v, 'verhoeff'), v)
                self.assertEqual(idutils.to_url(v, 'verhoeff'), '')
    def test_not_evidence(self):
        modules = ['eu.nace', 'fi.associationid', 'li.peid', 'sm.coe', 'gt.nit', 'iso7064.mod_11_10', 'iso7064.mod_11_2', 'py.ruc', 'co.nit', 'damm', 'de.stnr', 'do.cedula', 'gs1_128', 'luhn', 'no.kontonr', 'pt.cc', 'cr.cr', 'fi.veronumero', 'ch.esr', 'in_.aadhaar', 'fi.hetu', 'de.idnr', 'hr.oib', 'dk.cvr', 'ua.edrpou', 'ar.cuit', 'imei', 'meid', 'isin', 'pl.pesel', 'fr.siren', 'nl.bsn', 'es.dni', 'cn.ric', 'no.fodselsnummer', 'no.mva', 'no.orgnr', 'be.vat', 'kr.brn', 'dz.nif', 'bg.pnf', 'bg.vat', 'cr.cpf', 'gb.nhs', 'isbn', 'pl.nip', 'se.orgnr', 'ua.rntrc', 'za.tin', 'ean', 'gb.vat', 'jp.in_']
        for mod in modules:
            for method in ('validate', 'is_valid', 'calc_check_digit'):
                with self.subTest(mod=mod, method=method):
                    self.assertFalse(evidence('import stdnum.' + mod + '\nstdnum.' + mod + '.' + method + '(x)'))
        for method in ('calc_check_digit', 'checksum', 'compact', 'format', 'clean', 'isdigits', 'mask', 'split', 'get_check_digit', 'calc_check_digits', 'get_birth_date', 'get_gender', 'to_isin', 'from_isin'):
            with self.subTest(method=method):
                self.assertFalse(evidence('from stdnum import verhoeff\nverhoeff.' + method + '(x)'))
                self.assertFalse(evidence('from stdnum.verhoeff import ' + method + '\n' + method + '(x)'))
        for src in ('from stdnum.fi import hetu\nhetu._calc_checksum(x)', 'from stdnum.de import idnr\nidnr.calc_check_digit(x)', 'from stdnum.no import fodselsnummer\nfodselsnummer.get_birth_date(x)', 'from stdnum.no import fodselsnummer\nfodselsnummer.get_gender(x)', 'from stdnum.ua import edrpou\nedrpou.calc_check_digit(x)', 'from stdnum.ar import cuit\ncuit.calc_check_digit(x)', 'import stdnum.isin as x\nx.from_natid(v)', 'import re\nre.match(x,y)', 'import re\nre.search(x,y)', 'import re\nre.fullmatch(x,y)', 'import idutils\nidutils.is_pmid(x)', 'import idutils\nidutils.is_viaf(x)', 'import idutils\nidutils.is_gnd(x)', 'import idutils\nidutils.is_ror(x)', 'import idutils\nidutils.is_handle(x)', 'import idutils\nidutils.is_rfc3987_iri(x)', 'import idutils\nidutils.is_email(x)', 'import idutils\nidutils.is_url(x)', 'import idutils\nidutils.is_urn(x)', 'import idutils\nidutils.is_lsid(x)', 'import validators\nvalidators.isin(x)', 'import validators\nvalidators.card_number(x)', 'import validators\nvalidators.visa(x)', 'import validators\nvalidators.mastercard(x)', 'import subprocess\nsubprocess.run(["x"])', '# from stdnum.verhoeff import validate\n# validate(x)', '"from stdnum.verhoeff import validate; validate(x)"', 'if !!!'):
            with self.subTest(src=src):
                self.assertFalse(evidence(src))
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'README.md').write_text('validate verhoeff')
            (root / 'a.py').write_text('from stdnum.verhoeff import validate\n')
            (root / 'b.py').write_text('validate(x)\n')
            result = audit(tmp)
            self.assertFalse(result['production_evidence'])
            self.assertEqual(result['findings'][0]['id'], 'documented-verhoeff-validation-claim-false')
        try:
            from stdnum import verhoeff, luhn, damm
            from stdnum.iso7064 import mod_11_10, mod_11_2
            from stdnum import imei, meid
            from stdnum.in_ import aadhaar
            from stdnum.fi import hetu
            from stdnum.de import idnr
            from stdnum.hr import oib
            from stdnum.dk import cvr
            from stdnum.ua import edrpou
            from stdnum.ar import cuit
        except ImportError:
            self.skipTest('python-stdnum unavailable')
        self.assertEqual(verhoeff.calc_check_digit('236'), '3')
        self.assertEqual(verhoeff.calc_check_digit(''), '0')
        self.assertEqual(verhoeff.checksum('1234'), 1)
        self.assertEqual(verhoeff.checksum(''), 0)
        self.assertIs(luhn.is_valid('2363'), False)
        self.assertIs(damm.is_valid('2363'), False)
        self.assertIs(mod_11_10.is_valid('2363'), False)
        self.assertIs(mod_11_2.is_valid('2363'), False)
        self.assertIs(luhn.is_valid('78949'), True)
        self.assertIs(verhoeff.is_valid('78949'), True)
        self.assertIs(damm.is_valid('12340'), True)
        self.assertIs(luhn.is_valid('12340'), False)
        self.assertIs(mod_11_10.is_valid('12340'), True)
        self.assertIs(mod_11_2.is_valid('12340'), False)
        for v in ('2363', '2364', '00000000000', '236'):
            with self.subTest(live='imei-meid', v=v):
                self.assertIs(imei.is_valid(v), False)
                self.assertIs(meid.is_valid(v), False)
        self.assertIs(aadhaar.is_valid('123456789010'), False)
        self.assertIs(verhoeff.is_valid('123456789010'), True)
        self.assertIs(aadhaar.is_valid('234567890124'), True)
        self.assertIs(verhoeff.is_valid('234567890124'), True)
        self.assertIs(aadhaar.is_valid('999999999999'), False)
        self.assertIs(verhoeff.is_valid('999999999999'), True)
        for mod_name, mod in (('hetu', hetu), ('idnr', idnr), ('oib', oib), ('cvr', cvr), ('edrpou', edrpou), ('cuit', cuit)):
            with self.subTest(live=mod_name, v='2363'):
                self.assertIs(mod.is_valid('2363'), False)
            if mod_name != 'cvr':
                with self.subTest(live=mod_name, v='236'):
                    self.assertIs(mod.is_valid('236'), False)
        sweep = (('2363', ('eu.nace', 'fi.associationid', 'li.peid', 'sm.coe')), ('2364', ('eu.nace', 'fi.associationid', 'gt.nit', 'iso7064.mod_11_10', 'li.peid', 'py.ruc', 'sm.coe')), ('00000000000', ('co.nit', 'damm', 'de.stnr', 'do.cedula', 'gs1_128', 'luhn', 'no.kontonr', 'pt.cc')), ('236', ('eu.nace', 'fi.associationid', 'sm.coe')), ('123456789010', ('cr.cr', 'fi.veronumero', 'li.peid')), ('79927398713', ('ch.esr', 'de.stnr', 'do.cedula', 'li.peid', 'luhn', 'pt.cc')))
        for probe, mods in sweep:
            for mod in mods:
                with self.subTest(live='sibling', probe=probe, mod=mod):
                    self.assertIs(importlib.import_module('stdnum.' + mod).is_valid(probe), True)
        for probe, want in (('236', True), ('123456789010', True)):
            with self.subTest(live='sibling-verhoeff-accepts', probe=probe):
                self.assertIs(verhoeff.is_valid(probe), want)
        for probe in ('2364', '00000000000', '79927398713'):
            with self.subTest(live='sibling-verhoeff-rejects', probe=probe):
                self.assertIs(verhoeff.is_valid(probe), False)
        try:
            import validators
        except ImportError:
            self.skipTest('validators unavailable')
        for fn in ('visa', 'mastercard', 'amex', 'discover', 'diners', 'jcb', 'unionpay'):
            for v in ('2363', '2364', '00000000000', '236'):
                with self.subTest(live='brand', fn=fn, v=v):
                    self.assertIsInstance(getattr(validators, fn)(v), validators.ValidationError)
        for v in ('2363', '2364', '00000000000', '236'):
            with self.subTest(live='isin', v=v):
                self.assertIsInstance(validators.isin(v), validators.ValidationError)
        self.assertIsInstance(validators.card_number('2363'), validators.ValidationError)
        self.assertIsInstance(validators.card_number('123456789010'), validators.ValidationError)
        self.assertIs(validators.card_number('79927398713'), True)
        self.assertIs(validators.card_number('00000000000'), True)
        with self.subTest(live='card-module'):
            with self.assertRaises(TypeError):
                validators.card('2363')
    def test_cli(self):
        root = Path(__file__).resolve().parents[1]
        def run_cli(args):
            return subprocess.run([sys.executable, '-m', 'verhoeff_validation_claim_audit'] + args, cwd=str(root), capture_output=True, text=True)
        proc = run_cli(['--version'])
        self.assertEqual(proc.returncode, 0)
        self.assertEqual(proc.stdout.strip(), '0.1.0')
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            with self.assertRaises(SystemExit) as ex:
                main(['--version'])
        self.assertEqual(ex.exception.code, 0)
        self.assertEqual(output.getvalue().strip(), '0.1.0')
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            (repo / 'README.md').write_text('validate verhoeff')
            proc = run_cli(['audit', tmp, '--json'])
            self.assertEqual(proc.returncode, 2)
            payload = json.loads(proc.stdout)
            self.assertEqual(set(payload), {'findings', 'production_evidence', 'test_evidence', 'documents', 'source_files'})
            self.assertEqual(set(payload['findings'][0]), {'id', 'severity', 'message'})
            self.assertEqual(payload['findings'][0]['id'], 'documented-verhoeff-validation-claim-false')
            self.assertEqual(payload['findings'][0]['severity'], 'HIGH')
            self.assertIs(payload['production_evidence'], False)
            self.assertIs(payload['test_evidence'], False)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = main(['audit', tmp, '--verbose'])
            self.assertEqual(rc, 2)
            self.assertIn('Documents: 1; Python files: 0', out.getvalue())
            with contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as ex:
                    main(['audit', tmp, '--fail-on', 'MEDIUM'])
            self.assertEqual(ex.exception.code, 1)
            (repo / 'README.md').write_text('does not validate verhoeff')
            (repo / 'x.py').write_text('from stdnum.verhoeff import validate\nvalidate(x)')
            proc = run_cli(['audit', tmp, '--json'])
            self.assertEqual(proc.returncode, 2)
            self.assertEqual(json.loads(proc.stdout)['findings'][0]['id'], 'documented-no-verhoeff-validation-claim-false')
            (repo / 'x.py').unlink()
            (repo / 'README.md').write_text('documented verhoeff validation claim false')
            proc = run_cli(['audit', tmp, '--json'])
            self.assertEqual(json.loads(proc.stdout)['findings'][0]['id'], 'documented-verhoeff-validation-claim-false')
            (repo / 'README.md').write_text('verhoeff validation claim audit')
            proc = run_cli(['audit', tmp, '--json'])
            self.assertEqual(json.loads(proc.stdout)['findings'][0]['id'], 'documented-verhoeff-validation-claim-false')
            (repo / 'README.md').write_text('documented no verhoeff validation claim false')
            (repo / 'x.py').write_text('from stdnum.verhoeff import validate\nvalidate(x)')
            proc = run_cli(['audit', tmp, '--json'])
            self.assertEqual(json.loads(proc.stdout)['findings'][0]['id'], 'documented-no-verhoeff-validation-claim-false')
            (repo / 'x.py').unlink()
            proc = run_cli(['audit', tmp])
            self.assertEqual((proc.returncode, proc.stdout.strip()), (0, 'PASS'))
            (repo / 'README.md').unlink()
            (repo / 'docs').mkdir()
            (repo / 'docs' / 'a.md').write_text('validate verhoeff')
            proc = run_cli(['audit', tmp, '--ignore', 'docs', '--ignore', 'unused'])
            self.assertEqual(proc.returncode, 0)
            proc = run_cli(['audit', tmp])
            self.assertEqual(proc.returncode, 2)
            (repo / 'docs' / 'a.md').unlink()
            (repo / 'tests').mkdir()
            (repo / 'tests' / 'test_impl.py').write_text('from stdnum.verhoeff import validate\nvalidate(x)')
            (repo / 'docs' / 'a.md').write_text('validate verhoeff')
            proc = run_cli(['audit', tmp, '--json'])
            payload = json.loads(proc.stdout)
            self.assertEqual(payload['findings'][0]['severity'], 'MEDIUM')
            self.assertEqual(payload['findings'][0]['id'], 'documented-verhoeff-validation-claim-false')
            proc = run_cli(['audit', tmp])
            self.assertEqual(proc.returncode, 0)
            proc = run_cli(['audit', tmp, '--fail-on', 'medium'])
            self.assertEqual(proc.returncode, 2)
            (repo / 'tests' / 'test_impl.py').unlink()
            (repo / 'docs' / 'a.md').unlink()
            proc = run_cli(['audit', tmp])
            self.assertEqual((proc.returncode, proc.stdout.strip()), (0, 'PASS'))
            proc = run_cli(['audit', tmp, '--verbose'])
            self.assertEqual(proc.returncode, 0)
            self.assertIn('PASS', proc.stdout)
            self.assertIn('Documents: 0; Python files: 0', proc.stdout)
        with self.assertRaises(OSError):
            audit('/nonexistent-r351-path')
        with self.assertRaises(OSError):
            audit(Path(__file__).resolve().parents[1] / 'README.md')
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(main(['audit', '/nonexistent-r351-path']), 1)
        readme = (root / 'README.md').read_text(encoding='utf-8')
        self.assertEqual(audit(root)['findings'], [])
        text = prose(readme)
        for paragraph in re.split(r'\n\s*\n', text):
            yes, no = claims(paragraph)
            self.assertFalse(yes, paragraph[:80])
            self.assertFalse(no, paragraph[:80])
        for token in ('verhoeff-validation-claim-audit', 'documented-verhoeff-validation-claim-false', 'documented-no-verhoeff-validation-claim-false'):
            self.assertNotIn(token, text)
            self.assertIn(token, readme)
        for wording in PHRASE_HAZARDS:
            block = '```\n' + wording + '\n```\n\nThe bare wording above is deliberately a VERHOEFFVALIDATION wording.'
            with self.subTest(wording=wording):
                self.assertIn(block, readme)
        for wording in TERM_HAZARDS:
            block = '```\n' + wording + '\n```\n\nThe wording above is deliberately NOT in the wording lists.'
            with self.subTest(wording=wording):
                self.assertIn(block, readme)
        self.assertIn('NO-span removal: the wording below yields NOVERHOEFFVALIDATION only, never VERHOEFFVALIDATION:\n\n```\ndoes not validate verhoeff\n```', readme)
        self.assertIn('No bare verhoeff package exists on PyPI and the package named in the fenced block below does not exist either — no route for either is defined here; do not invent a call shape for them.\n\n```\nverhoeff-validator\n```', readme)
        self.assertIn('The no-finding identifier in the fenced block below fires as a NO claim here — the opposite of the CUIT family, where it fires as a YES claim, and the same as the Luhn and EDRPOU families.\n\n```\ndocumented-no-verhoeff-validation-claim-false\n```', readme)
        for sentence in REQUIRED_SENTENCES:
            with self.subTest(sentence=sentence):
                self.assertIn(sentence, readme.split('\n'))
        self.assertNotIn('the phrase', readme)
        self.assertNotIn('a tool that', readme)
        self.assertEqual(claims('documented verhoeff validation claim false'), (True, False))
        self.assertEqual(claims('verhoeff validation claim audit'), (True, False))
        self.assertEqual(claims('documented no verhoeff validation claim false'), (False, True))
