#!/usr/bin/env python3
"""Market DNA portable relationship explorer (standard library, research only)."""
import argparse, csv, json, tempfile
from collections import Counter
from datetime import datetime
from pathlib import Path

FIELDS = ("entity","asof","available_at","a","b","target","target_available_at")

def timestamp(s):
    t = datetime.fromisoformat(s.replace("Z","+00:00"))
    if t.tzinfo is None or t.utcoffset() is None:
        raise ValueError("timestamps must include UTC offset")
    return t

def bit(s):
    if s not in ("0","1"): raise ValueError("a, b and target must be 0 or 1")
    return int(s)

def summarize(rows, minimum):
    groups = {
        "all": lambda a,b: True,
        "a": lambda a,b: a == 1,
        "b": lambda a,b: b == 1,
        "a_and_b": lambda a,b: a == b == 1,
        "a_only": lambda a,b: a == 1 and b == 0,
        "b_only": lambda a,b: a == 0 and b == 1,
        "neither": lambda a,b: a == b == 0,
    }
    out = {}
    for name, rule in groups.items():
        selected = [r for r in rows if rule(r[0],r[1])]
        n = len(selected)
        wins = sum(r[2] for r in selected)
        out[name] = {"n":n,"positive":wins,
                     "distinct_decision_times":len({r[3] for r in selected}),
                     "rate":wins/n if n >= minimum else None,
                     "status":"DESCRIPTIVE_ONLY" if n >= minimum else "INSUFFICIENT_SAMPLE"}
    return out

def analyze(path, split, evaluation, minimum):
    if minimum < 1 or evaluation <= split:
        raise ValueError("require minimum >= 1 and evaluation time after split")
    train, holdout, rejects, seen = [], [], Counter(), set()
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or not set(FIELDS).issubset(reader.fieldnames):
            raise ValueError("required columns: " + ",".join(FIELDS))
        for line, r in enumerate(reader, 2):
            try:
                t, available, label_time = [timestamp(r[k]) for k in
                                            ("asof","available_at","target_available_at")]
                a,b,y = [bit(r[k]) for k in ("a","b","target")]
                if not r["entity"].strip(): raise ValueError("empty entity")
            except (ValueError, TypeError, AttributeError) as exc:
                raise ValueError(f"invalid row {line}: {exc}") from exc
            key = (r["entity"].strip(),t)
            if key in seen: raise ValueError(f"duplicate entity/asof at row {line}")
            seen.add(key)
            if available > t:
                rejects["late_features"] += 1
            elif label_time <= t:
                rejects["nonfuture_target"] += 1
            elif t >= evaluation or label_time > evaluation:
                rejects["unmatured_or_future"] += 1
            elif t < split and label_time > split:
                rejects["train_label_crosses_split"] += 1
            else:
                (train if t < split else holdout).append((a,b,y,t))
    def section(rows):
        counts = Counter(f"{a}{b}" for a,b,_,_ in rows)
        groups = summarize(rows, minimum)
        rate_a, rate_ab = groups["a"]["rate"], groups["a_and_b"]["rate"]
        return {"n":len(rows),"pair_counts":{k:counts[k] for k in ("00","01","10","11")},
                "groups":groups,
                "joint_minus_a_rate":None if rate_a is None or rate_ab is None else rate_ab-rate_a}
    return {"schema":"market-dna-explorer/0.1","relationship":"SIMULTANEOUS",
            "split":split.isoformat(),"evaluation_cutoff":evaluation.isoformat(),
            "minimum_group_rows":minimum,"rejected":dict(rejects),
            "train":section(train),"holdout":section(holdout),
            "evidence_status":"EXPLORATORY",
            "limitations":["No causality, inference, forecast or trading return is established.",
             "Rows can be correlated; minimum rows is not independent sample size.",
             "Input timestamps and rights are asserted by the user, not independently verified.",
             "Only simultaneous binary conditions; no original 4242-row map reconstruction.",
             "Predefine the pair, outcome, horizon and cutoff before opening holdout results."]}

def demo(path):
    rows=[]
    for day in range(1,13):
        t=f"2025-01-{day:02d}T10:00:00+00:00"
        available=f"2025-01-{day:02d}T09:59:00+00:00"
        label=f"2025-01-{day:02d}T16:00:00+00:00"
        a,b=day%2,(day//2)%2
        rows.append([f"SYNTH-{day}",t,available,a,b,int(a==b==1),label])
    rows.append(["SYNTH-LATE","2025-01-08T10:00:00Z","2025-01-08T10:02:00Z",1,1,1,"2025-01-08T16:00:00Z"])
    rows.append(["SYNTH-CROSS","2025-01-06T10:00:00Z","2025-01-06T09:00:00Z",1,1,1,"2025-01-07T16:00:00Z"])
    rows.append(["SYNTH-FUTURE","2025-01-12T10:00:00Z","2025-01-12T09:00:00Z",1,1,1,"2025-01-15T16:00:00Z"])
    with open(path,"w",encoding="utf-8",newline="") as f:
        writer=csv.writer(f); writer.writerow(FIELDS); writer.writerows(rows)

def selftest():
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/"demo.csv"; demo(p)
        result=analyze(p,timestamp("2025-01-07T00:00:00Z"),timestamp("2025-01-13T00:00:00Z"),2)
        assert result["train"]["n"] == result["holdout"]["n"] == 6
        assert result["rejected"] == {"late_features":1,"train_label_crosses_split":1,"unmatured_or_future":1}
        assert result["holdout"]["groups"]["a_and_b"]["n"] == 2
        assert result["holdout"]["groups"]["a_and_b"]["rate"] == 1
        assert result["train"]["groups"]["a_and_b"]["rate"] is None
        assert result["holdout"]["joint_minus_a_rate"] is not None
        with p.open("a",encoding="utf-8") as f:
            f.write("SYNTH-1,2025-01-01T10:00:00Z,2025-01-01T09:59:00Z,1,1,1,2025-01-01T16:00:00Z\n")
        try: analyze(p,timestamp("2025-01-07T00:00:00Z"),timestamp("2025-01-13T00:00:00Z"),2)
        except ValueError as e: assert "duplicate" in str(e)
        else: raise AssertionError("duplicate not rejected")
    print("SELFTEST PASS (synthetic only)")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="command",required=True)
    d=sub.add_parser("demo"); d.add_argument("output")
    sub.add_parser("selftest")
    a=sub.add_parser("analyze"); a.add_argument("input"); a.add_argument("--split",required=True)
    a.add_argument("--evaluation",required=True); a.add_argument("--min-group",type=int,default=30)
    a.add_argument("--output")
    args=p.parse_args()
    if args.command=="demo": demo(args.output)
    elif args.command=="selftest": selftest()
    else:
        result=analyze(args.input,timestamp(args.split),timestamp(args.evaluation),args.min_group)
        data=json.dumps(result,ensure_ascii=False,indent=2)
        if args.output: Path(args.output).write_text(data+"\n",encoding="utf-8")
        else: print(data)
if __name__=="__main__": main()
