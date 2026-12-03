"""Verify a raw Study Lab notice witness, counting disjoint foreground intervals."""
import argparse
import json
import math
from pathlib import Path
NEEDED_MS=5000
SHOWN='listening-notice-shown'
CLOSED='listening-notice-closed'
READING='reading-q101'

def check(condition, reason):
    if not condition: raise ValueError(reason)

def verify(data, require_rehide=False):
    check(data.get('schema')==2 and data.get('droppedSamples')==0,'Wrong witness schema or missing samples')
    events=data.get('reports',[])
    check(sum(e.get('type')=='start' for e in events)==1,'Expected a single source page; reload witnesses are separate')
    check(events and events[0].get('type')=='start','Missing initial page event')
    clock=lambda e:e['monoMs']
    check(all(type(clock(e)) in (int,float) and math.isfinite(clock(e)) for e in events),'Non-finite or invalid monotonic timestamp')
    check(all(clock(a)<=clock(b) for a,b in zip(events,events[1:])),'Monotonic clock went backwards')
    def indices(kind):return [i for i,e in enumerate(events) if e.get('type')==kind]
    a,b,c=map(indices,(SHOWN,CLOSED,READING))
    check(len(a)==len(b)==len(c)==1 and a[0]<b[0]<c[0], 'Expected in-order notice shown, notice closed and first reading observation')
    a,b,c=a[0],b[0],c[0]
    show,close,read=(events[i] for i in (a,b,c))
    check(show.get('vis')==close.get('vis')==read.get('vis')=='visible','Notice must open and close in foreground and enter reading visibly')
    check(read.get('countdown')=='75:00','First reading observation did not show 75:00')
    visible_start=clock(show)
    segments=[];hide_count=0
    for event in events[a+1:b]:
        if event.get('type')!='visibilitychange':continue
        check(event.get('trusted') is True,'Visibility transition not trusted in an acceptance witness')
        status=event.get('vis')
        if status=='hidden':
            check(visible_start is not None,'Repeated hide without return')
            segments.append((visible_start,clock(event)));visible_start=None;hide_count+=1
        elif status=='visible':
            check(visible_start is None,'Repeated return without hide')
            visible_start=clock(event)
        else:raise ValueError('Unknown visibility state')
    check(visible_start is not None,'Notice ended without a trusted visible return')
    segments.append((visible_start,clock(close)))
    total=math.fsum(end-start for start,end in segments)
    check(not require_rehide or hide_count>0,'Re-hide case requires another native hide after the notice begins')
    check(total>=NEEDED_MS,f'Only {total:.3f} ms of measured foreground time')
    frame_span=close.get('visibleFrameSpanMs')
    return dict(foregroundIntervalsMs=[[round(x,4),round(y,4)] for x,y in segments],
        foregroundMs=round(total,4),wallMs=round(clock(close)-clock(show),4),rehides=hide_count,
        uninterruptedFrameSpanMs=round(frame_span,4) if not hide_count and type(frame_span) in (int,float) else None,
        readingAfterCloseMs=round(clock(read)-clock(close),4),readingTimer=read['countdown'])
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('path',type=Path);p.add_argument('--require-rehide',action='store_true');a=p.parse_args()
    print(json.dumps(verify(json.loads(a.path.read_bytes()),a.require_rehide),indent=2))
if __name__=='__main__':main()
