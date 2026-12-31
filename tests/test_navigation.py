import unittest, pathlib, re, json, importlib.util, hashlib
ROOT=pathlib.Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('checker',ROOT/'tools/check_book.py')
checker=importlib.util.module_from_spec(spec);spec.loader.exec_module(checker)
class NavigationTest(unittest.TestCase):
 def test_navigation_and_theme_limits(self):
  self.assertEqual(checker.validate_navigation(ROOT),[])
  entries=checker.parse_chapter_links((ROOT/'src/SUMMARY.md').read_text())
  self.assertEqual([n for n,p in entries],list(range(1,20)))
  self.assertEqual([sum(p.startswith(d) for n,p in entries) for d in ['01-foundations/','02-ecommerce/','03-case-studies/']],[8,7,4])
  for n,p in entries:self.assertEqual(checker.validate_headings(ROOT/'src'/p,n),[])
 def test_examples_preserved(self):
  manifest=json.loads((ROOT/'docs/migration/manifest.json').read_text())
  for item in manifest['chapters']:
   text=(ROOT/'src'/item['new']).read_text()
   fences=re.findall(r'(?ms)^('+chr(96)*3+r'|~~~)([^\n]*)\n(.*?)^\1',text)
   self.assertEqual(hashlib.sha256(json.dumps(fences,ensure_ascii=False).encode()).hexdigest(),item['fence_sha256'])
