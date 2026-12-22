import io,json,os,unittest
from pathlib import Path
from unittest.mock import patch
from rag.assistant import answer
class RagTest(unittest.TestCase):
    def test_retrieval(self):
        r=answer("failed release rollback procedure")
        self.assertEqual(r["citations"][0]["id"],"KB-001")
        self.assertNotIn("unverified_draft",r)
    def test_abstain(self):self.assertEqual(answer("cooking pasta recipe")["status"],"abstain")
    def test_adapter_mock(self):
        fake=io.BytesIO(json.dumps({"output":[{"type":"message","content":[{"type":"output_text","text":"Synthetic KB-001 draft"}]}]}).encode())
        with patch.dict(os.environ,{"OPENAI_API_KEY":"test-fixture-not-a-key","OPENAI_MODEL":"test-model"}),patch("urllib.request.urlopen",return_value=fake) as request:
            r=answer("failed release rollback",True);self.assertIn("KB-001",r["unverified_draft"])
            body=json.loads(request.call_args.args[0].data);self.assertFalse(body["store"]);self.assertNotIn("tools",body)
if __name__=="__main__":unittest.main()
