#!/usr/bin/env python3
"""Read-only SHIFT accent preflight for one round's pinned recording manuscripts."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

P3P4 = frozenset(
    'en-AU en-CA en-GB en-HK en-IE en-IN en-KE en-NG en-NZ en-PH en-SG en-TZ en-US en-ZA'.split()
)
PART_COUNTS = {1: 6, 2: 25, 3: 13, 4: 10}
NAMES = ['manuscript-001-031.json', 'manuscript-032-070.json', 'manuscript-071-100.json']

def audit(payloads):
    counts, regional, roles = Counter(), Counter(), Counter()
    non_us, cues, malformed = [], [], []
    seen = set()
    for source in payloads:
        for group in source['groups']:
            gid, part = group['id'], int(group['part'])
            if gid in seen:
                malformed.append({'groupId':gid, 'reason':'duplicate group'})
            seen.add(gid)
            counts[part] += 1
            speech = group['speech']
            if not speech:
                malformed.append({'groupId':gid, 'reason':'empty shared speech'})
            for row in speech:
                rowid, who = row['index'], row['speaker']
                locale, voice = row.get('locale'), row.get('modelVoice', '')
                x = {'groupId':gid, 'part':part, 'row':rowid, 'speaker':who, 'locale':locale, 'modelVoice':voice}
                roles[part] += 1
                if not locale or not voice.startswith(locale+'-'):
                    malformed.append(dict(x,reason='voice locale does not match declared locale'))
                if part in (1,2) and locale != 'en-US':
                    non_us.append(x)
                if part in (3,4) and locale:
                    regional[locale] += 1
            for mode in ('formal','practice'):
                phases=[p for p in group[mode] if p['phase']=='shared']
                if len(phases)!=1 or phases[0].get('source')!='speech':
                    malformed.append({'groupId':gid,'mode':mode,'reason':'missing shared-speech phase'})
            for phase in group['formal']:
                if phase.get('text') and (phase.get('locale')!='en-US' or not phase.get('modelVoice','').startswith('en-US-')):
                    cues.append({'groupId':gid,'phase':phase['phase'],'locale':phase.get('locale'),'modelVoice':phase.get('modelVoice')})
    missing=sorted(P3P4-regional.keys())
    unexpected=sorted(regional.keys()-P3P4)
    return dict(ok=dict(counts)==PART_COUNTS and not (non_us or cues or malformed or missing or unexpected),
                groupCounts=dict(counts), speechRows=dict(roles),
                nonUsSharedSpeech=non_us, nonUsFormalCues=cues,
                part3And4LocaleCounts=dict(sorted(regional.items())),
                missingPart3And4Locales=missing, unexpectedPart3And4Locales=unexpected,
                malformed=malformed)

def main():
    p=argparse.ArgumentParser()
    p.add_argument('recording',type=Path)
    args=p.parse_args()
    paths=[args.recording/n for n in NAMES]
    payloads=[p.read_bytes() for p in paths]
    out=audit([json.loads(b) for b in payloads])
    out['inputSha256']={n:hashlib.sha256(b).hexdigest() for n,b in zip(NAMES,payloads)}
    print(json.dumps(out,ensure_ascii=False,indent=2,sort_keys=True))
    raise SystemExit(0 if out['ok'] else 2)

if __name__=='__main__': main()
