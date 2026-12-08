"""Print a composite/sobjects create payload for parents LO..HI from phase3/direct/create_plan.json."""
import json, sys
p = json.load(open('phase3/direct/create_plan.json'))
lo, hi = int(sys.argv[1]), int(sys.argv[2])
recs = [dict({"attributes": {"type": "Account"}}, **r) for g, r in p['creates'][lo:hi]]
print(json.dumps({"allOrNone": False, "records": recs}, ensure_ascii=False, separators=(',', ':')))
