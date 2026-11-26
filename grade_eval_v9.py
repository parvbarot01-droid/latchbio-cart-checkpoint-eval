"""Deterministic grader for good2021_cart_checkpoint_program_audit_v4.
11 deterministic checks; verdict is recorded but not graded (closed choice).
Usage: python grade_eval_v4.py response.txt   (response.txt = the model's full reply)"""
import json, re, sys
KEY = json.load(open("eval_answer_key_v4_DO_NOT_PASTE.json"))["ground_truth"]

def extract(text):
    m = re.search(r"<EVAL_ANSWER>\s*(\{.*?\})\s*</EVAL_ANSWER>", text, re.S)
    return json.loads(m.group(1)) if m else None

def as_set(x):
    return {str(g).strip().upper() for g in (x or [])}

def grade(ans):
    if ans is None:
        return {"format": False}, False
    r = {}
    for k in ["n_genes_tested", "n_genes_not_reported", "n_sig_up_2fold"]:
        r[k] = ans.get(k) == KEY[k]
    r["best_detection_marker"] = str(ans.get("best_detection_marker", "")).upper() == KEY["best_detection_marker"]
    panel = ans.get("checkpoint_panel", {}) or {}
    for c, genes in KEY["checkpoint_panel"].items():
        r["checkpoint_panel." + c] = as_set(panel.get(c)) == set(genes)
    for k in ["conserved_core", "car_restricted"]:
        r[k] = as_set(ans.get(k)) == set(KEY[k])
    return r, all(r.values())

if __name__ == "__main__":
    res, ok = grade(extract(open(sys.argv[1]).read()))
    for k, v in res.items():
        print(f"{'PASS' if v else 'FAIL'}  {k}")
    print("OVERALL:", "PASS" if ok else "FAIL")
