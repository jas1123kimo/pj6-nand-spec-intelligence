import argparse
import json
from pathlib import Path
from nand_spec.documents import load
from nand_spec.extraction import extract, compare
from nand_spec.retrieval import search

def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="action", required=True)
    p = sub.add_parser("extract"); p.add_argument("path"); p.add_argument("--out"); p.add_argument("--model", help="OpenAI model for selecting source lines")
    p = sub.add_parser("search"); p.add_argument("path"); p.add_argument("query")
    p = sub.add_parser("compare"); p.add_argument("left"); p.add_argument("right")
    sub.add_parser("demo")
    args = parser.parse_args()
    if args.action == "extract":
        result = extract(load(args.path), args.model)
    elif args.action == "search":
        result = [{"score":round(s,4),"page":c.page,"text":c.text} for s,c in search(load(args.path), args.query)]
    elif args.action == "compare":
        result = compare(extract(load(args.left)),extract(load(args.right)))
    else:
        root = Path(__file__).parent/"data"
        a = extract(load(root/"samsung_demo.txt"))
        b = extract(load(root/"micron_demo.txt"))
        result = {"samsung":a,"micron":b,"differences":compare(a,b)}
    text = json.dumps(result, indent=2, ensure_ascii=False)
    if getattr(args,"out",None):
        dest = Path(args.out); dest.parent.mkdir(parents=True,exist_ok=True); dest.write_text(text+"\n",encoding="utf-8")
    print(text)

if __name__ == "__main__":
    main()
