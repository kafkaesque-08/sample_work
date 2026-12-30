
import csv, re, sys

ALIASES = {"Node": "Node.js", "Postgres": "PostgreSQL", "JS": "JavaScript",
           "Excel": "Microsoft Excel", "Financial Modeling": "Financial Modelling",
           "ML": "Machine Learning", "Social Media": "Social Media Marketing",
           "API": "REST APIs"}
REQUIRED = [r"We need someone who knows (.+?)\.(?= )", r"You will use (.+?) every day\.",
            r"You must be comfortable with (.+?)\.(?= )", r"Required: (.+?)\.(?= )"]
NICE = [r"Nice to have: (.+?)\.(?= )", r"Bonus if you have used (.+?)\.(?= )",
        r"(?:(?<=\. ))([^.]+?(?:\.js)?) is a plus, not a must\."]

def stated(desc, patterns, skills, jd):
    hits = [m for p in patterns for m in re.findall(p, desc)]
    assert len(hits) == 1, (jd, hits)          # fail loudly on unseen wording
    items = re.split(r", | and ", hits[0])
    assert set(items) <= skills, (jd, items)   # every parsed item is a listed skill
    return items

def label(skill_file, jd_file):
    skills = {r["skill"] for r in csv.DictReader(open(skill_file, encoding="utf-8-sig"))}
    out = []
    for r in csv.DictReader(open(jd_file, encoding="utf-8-sig")):
        jd, d = r["jd_id"], r["description"]
        req, nice = stated(d, REQUIRED, skills, jd), stated(d, NICE, skills, jd)
        seen = set()
        for raw in (t.strip() for t in r["model_tags"].split(";")):
            canon = ALIASES.get(raw, raw)
            assert canon not in seen, (jd, "duplicate", canon)
            seen.add(canon)
            need = "required" if canon in req else "nice" if canon in nice else ""
            verdict = "right" if need else "wrong"
            why = ("" if need and raw == canon else "non-standard name" if need
                   else "not on skill list" if canon not in skills else "on list, not in text")
            out.append([jd, r["title"], raw, canon, verdict, need, why])
        for need, group in (("required", req), ("nice", nice)):
            out += [[jd, r["title"], "", s, "missed", need, ""] for s in group if s not in seen]
    return out

if __name__ == "__main__":
    w = csv.writer(sys.stdout)
    w.writerow("jd_id title model_tag skill verdict requirement note".split())
    w.writerows(label(*sys.argv[1:]))
