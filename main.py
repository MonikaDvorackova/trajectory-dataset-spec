import json,sys,math
REQUIRED={'episode_id','step','observation','action','reward','terminated','truncated','source'}
def validate(rows):
    issues=[];last={};closed=set()
    for i,r in enumerate(rows):
        missing=REQUIRED-r.keys()
        if missing:issues.append(f'row {i}: missing {sorted(missing)}');continue
        if not isinstance(r['observation'],list) or not isinstance(r['action'],list):issues.append(f'row {i}: observation/action must be arrays')
        ep=r['episode_id']
        if not isinstance(ep,str) or not ep or type(r['step']) is not int or r['step']<0:
            issues.append(f'row {i}: invalid episode ID or step');continue
        if type(r['terminated']) is not bool or type(r['truncated']) is not bool:
            issues.append(f'row {i}: termination flags must be Boolean')
        if type(r['reward']) not in (int,float) or not math.isfinite(r['reward']):
            issues.append(f'row {i}: reward must be finite numeric')
        if ep in closed: issues.append(f'row {i}: step after episode end')
        if r['terminated'] is True or r['truncated'] is True: closed.add(ep)
        expected=last.get(ep,-1)+1
        if r['step']!=expected:issues.append(f'row {i}: expected step {expected}, got {r["step"]}')
        last[ep]=r['step']
    return issues
if __name__=='__main__':
    p=sys.argv[1] if len(sys.argv)>1 else 'data/episodes.jsonl';rows=[json.loads(x) for x in open(p,encoding='utf-8') if x.strip()];errors=validate(rows);print(f'rows={len(rows)} issues={len(errors)}');print('\n'.join(errors) if errors else 'schema valid')
