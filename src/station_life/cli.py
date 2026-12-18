import json,sys
from . import __version__
from .core import plan,demo,chart_svg
def main(argv=None):
    argv=list(sys.argv[1:] if argv is None else argv)
    argv=[x for x in argv if not x.startswith("--lang")]
    if not argv or argv[0] in ("-h","--help"):
        print("ARA 1426 Space Station Life\nusage: ara1426 demo|plan <file.json>|grafico [out.svg]|serve|--version");return 0
    cmd=argv[0]
    try:
        if cmd=="--version": print("ara1426 "+__version__)
        elif cmd=="demo": print(json.dumps(demo(),indent=2,ensure_ascii=False))
        elif cmd=="plan":
            data=json.load(open(argv[1],encoding="utf-8")) if len(argv)>1 else json.load(sys.stdin)
            print(json.dumps(plan(data),indent=2,ensure_ascii=False))
        elif cmd=="grafico":
            out=argv[1] if len(argv)>1 else "assets/grafico.svg"
            open(out,"w",encoding="utf-8").write(chart_svg());print("wrote "+out)
        elif cmd=="serve":
            from .server import serve;serve()
        else: print("unknown command: "+cmd,file=sys.stderr);return 2
    except Exception as e:
        print(json.dumps({"error":str(e)}),file=sys.stderr);return 1
    return 0
