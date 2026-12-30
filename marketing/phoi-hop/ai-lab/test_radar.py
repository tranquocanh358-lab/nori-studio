import unittest
from radar import canonical,relevance,make_row,select,hn_rows,github_rows

class RadarTests(unittest.TestCase):
    def test_reject_url(self):
        self.assertEqual(canonical("file:///etc/passwd"),"")
        self.assertEqual(canonical("https://secret:pw@example.com/"),"")
    def test_canonical_repo(self):
        self.assertEqual(canonical("https://github.com/X/Y/tree/main?x=1#readme"),"https://github.com/x/y")
    def test_word_boundary(self):
        self.assertEqual(relevance("chair repair"),0)
        self.assertGreater(relevance("PDF OCR AI agent"),8)
    def test_ignore_irrelevant(self):
        self.assertIsNone(make_row("HN","baking sourdough","https://example.org/a","2026-12-30",50))
    def test_dedupe_preserve_sources(self):
        a=make_row("HN","MCP AI","https://github.com/X/Y","2026-12-30",2,evidence="https://news.ycombinator.com/item?id=1")
        b=make_row("GitHub","MCP agent","https://github.com/x/y","2026-12-30",33,license_name="MIT")
        result=select([a,b]);self.assertEqual(len(result),1)
        self.assertEqual(result[0]["license"],"MIT");self.assertEqual(len(result[0]["sources"]),2)
        self.assertEqual(len(result[0]["evidence_urls"]),2)
    def test_hn_fixture(self):
        def fake(url):
            if url.endswith("showstories.json"):return [1,2,3]
            if url.endswith("1.json"):return {"id":1,"title":"MCP AI agent","url":"https://example.org/mcp","time":1798660000,"score":5}
            if url.endswith("2.json"):return {"dead":True}
            return {"title":"bread recipe","url":"https://example.org/bread","time":1798660000,"score":99}
        self.assertEqual(len(hn_rows(fake)),1)
    def test_github_fixture(self):
        def fake(url):
            return {"items":[{"full_name":"org/agent","html_url":"https://github.com/org/agent","created_at":"2026-12-29","description":"MCP agent","stargazers_count":8,"license":{"spdx_id":"MIT"}},{"fork":True}]}
        self.assertEqual(github_rows(fake)[0]["license"],"MIT")

if __name__=="__main__":unittest.main()
