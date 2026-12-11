import sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import search,ask
class KnowledgeDockTests(unittest.TestCase):
 def test_retrieves_relevant_source(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d); (p/"faq.md").write_text("Password reset\n\nCustomers can reset a password from account settings using a verified email.")
   hits=search(p,"How do I reset a password?"); self.assertEqual(hits[0]["source"],"faq.md")
 def test_unknown_query_has_no_evidence(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d); (p/"doc.txt").write_text("Refunds are processed in five days.")
   self.assertEqual(ask(p,"quantum spacecraft")["sources"],[])
 def test_empty_folder(self):
  with tempfile.TemporaryDirectory() as d: self.assertEqual(search(Path(d),"anything"),[])
