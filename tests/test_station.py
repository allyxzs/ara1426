import json,os,sys,threading,unittest,urllib.request
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from station_life.core import plan,demo,chart_svg
from station_life.web import PAGE
from station_life.server import make_handler
from http.server import ThreadingHTTPServer
ROOT=os.path.join(os.path.dirname(__file__),"..")
class Core(unittest.TestCase):
    def test_demo_limiting(self):
        r=demo()["result"];self.assertEqual(r["limiting_resource"],"food_kg");self.assertEqual(r["limiting_days"],38.9)
    def test_exercise_pct(self): self.assertAlmostEqual(demo()["result"]["exercise_pct"],91.7)
    def test_schedule_24h(self): self.assertAlmostEqual(sum(b["hours"] for b in demo()["result"]["schedule"]),24.0,places=1)
    def test_warnings_short_supply(self):
        r=plan({"crew":2,"days":100,"exercise_min_per_day":30,"supplies":{"water_l":10,"food_kg":10,"o2_kg":10}})
        self.assertEqual(len(r["warnings"]),2)
    def test_validation(self):
        for bad in ({"crew":0,"days":1},{"crew":2,"days":0},{"crew":2,"days":1,"supplies":{"water_l":-1}},"x"):
            with self.assertRaises(ValueError): plan(bad)
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(),chart_svg());self.assertIn("<svg",chart_svg())
class I18n(unittest.TestCase):
    def test_page_three_languages(self):
        for s in ('"en"','"pt"','"es"','data-l="en"','data-l="pt"','data-l="es"','localStorage','ara1426-lang'):
            self.assertIn(s,PAGE)
        for key in ('"run"','"input"','"result"','"m0"','"m1"','"m2"'):
            self.assertEqual(PAGE.count(key+":"),3,key)
    def test_readmes(self):
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            txt=open(os.path.join(ROOT,f),encoding="utf-8").read()
            for other in ("README.md","README.pt-BR.md","README.es.md"): self.assertIn(other,txt)
class Api(unittest.TestCase):
    def test_health_and_demo(self):
        srv=ThreadingHTTPServer(("127.0.0.1",0),make_handler());port=srv.server_address[1]
        t=threading.Thread(target=srv.serve_forever,daemon=True);t.start()
        try:
            h=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health"))
            self.assertEqual(h,{"ok":True,"agente":"ara1426","porta":14260})
            d=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo"))
            self.assertEqual(d["result"]["crew"],6)
            req=urllib.request.Request(f"http://127.0.0.1:{port}/api/plan",data=b'{"crew":1,"days":1,"supplies":{}}',headers={"Content-Type":"application/json"})
            self.assertEqual(json.load(urllib.request.urlopen(req))["crew"],1)
        finally: srv.shutdown()
if __name__=="__main__": unittest.main()
