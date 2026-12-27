import glob, os, unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def read_text(path):
    with open(path, encoding="utf-8") as f:
        return f.read()

class TestLocalSitePreviews(unittest.TestCase):
    def test_01_directory_lists_all_44_sites(self):
        html = read_text(os.path.join(REPO, "index.html"))
        sites = [os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(REPO, "*", "index.html"))]
        self.assertEqual(len(sites), 44)
        for slug in sites:
            self.assertIn(f"./{slug}/", html, slug)

    def test_02_directory_has_search_and_trade_filters(self):
        html = read_text(os.path.join(REPO, "index.html"))
        self.assertIn('type="search"', html)
        self.assertIn('data-filter="all"', html)

    def test_03_all_44_pages_have_upgraded_cta_and_mailto(self):
        for p in glob.glob(os.path.join(REPO, "*", "index.html")):
            txt = read_text(p)
            self.assertIn("local-preview-cta-v2", txt, p)
            self.assertIn("30-Day 50/50 Launch", txt, p)
            self.assertIn("Monthly Care", txt, p)
            self.assertIn("mailto:jameswaldrepnolan@gmail.com", txt, p)

    def test_04_all_44_pages_have_hidden_loom_slot(self):
        for p in glob.glob(os.path.join(REPO, "*", "index.html")):
            txt = read_text(p)
            self.assertIn('class="loom-slot"', txt, p)
            self.assertIn('data-loom-url="" hidden', txt, p)

    def test_05_no_duplicate_cta_markers(self):
        for p in glob.glob(os.path.join(REPO, "*", "index.html")):
            txt = read_text(p)
            self.assertEqual(txt.count("local-preview-cta-v2"), 1, p)

    def test_06_first_10_cohort_excludes_placeholder_phones_and_warns_142(self):
        md = read_text(os.path.join(REPO, "outreach", "FIRST_10_COHORT.md"))
        self.assertIn("142+", md)
        table_section = md.split("## First-10 Cohort Ready for Outreach")[1].split("## Excluded Pending")[0]
        for bad in ["anthony-gennaro-plumbing-orlando", "duraverde-roofing-orlando", "mechanical-one-orlando"]:
            self.assertNotIn(bad, table_section)

if __name__ == "__main__":
    unittest.main()
