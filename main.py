import argparse, json
from pathlib import Path
RULES={"permitrootlogin":{"no"},"passwordauthentication":{"no"},"permitemptypasswords":{"no"},"pubkeyauthentication":{"yes"},"x11forwarding":{"no"}}
def audit(text):
    global_settings={}; complex_directives=[]
    for raw in text.splitlines():
        line=raw.split("#",1)[0].strip()
        if not line: continue
        parts=line.split(None,1)
        if len(parts)!=2: continue
        key,value=parts[0].lower(),parts[1].strip().lower()
        if key=="match":
            complex_directives.append("Match block not evaluated"); break
        if key=="include": complex_directives.append("Include directive not evaluated"); continue
        global_settings.setdefault(key,value)
    findings=[]
    for key,allowed in RULES.items():
        value=global_settings.get(key)
        if value is None or value not in allowed: findings.append({"setting":key,"observed":value,"recommendation":sorted(allowed),"status":"review"})
    return {"findings":findings,"limitations":complex_directives}
def main():
    p=argparse.ArgumentParser(); p.add_argument("config",type=Path); a=p.parse_args()
    print(json.dumps(audit(a.config.read_text(encoding="utf-8")),indent=2))
if __name__=="__main__": main()
