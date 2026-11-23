#!/usr/bin/env python3
"""Claude Code 스레드에서 특정 날짜(KST)의 사용자 요청만 뽑는다 — 일일업무보고 근거 수집용.

사용: python3 -I day-threads.py YYYY-MM-DD <claude 설정폴더> [<설정폴더> ...]
  예: python3 -I day-threads.py 2026-11-23 ~/.claude-wellconn ~/.claude-wellconn-user5
출력: 스레드(설정폴더·프로젝트·세션 앞 8자리)마다 'HH:MM 요청 첫 300자'.
- 파일 수정시각이 그 날짜 이전인 스레드는 건너뛴다. 날짜는 레코드 timestamp(KST)로 다시 거른다
  (세션을 열기만 해서 메타데이터만 바뀐 스레드는 출력되지 않는다).
- 시스템 알림·툴 결과·압축 요약은 뺀다. 결과는 요청 목록일 뿐이다 — 업무 결과(완료·진행)는
  해당 세션의 마지막 답변이나 산출물로 확인한다.
"""
import json, sys, glob, os, datetime as dt

KST = dt.timezone(dt.timedelta(hours=9))
SKIP = ('<system-reminder', '<local-command', '<command-', '<task-notification',
        'This session is being continued', 'Caveat:')

def main():
    day = sys.argv[1]
    for prof in sys.argv[2:]:
        prof = os.path.expanduser(prof).rstrip('/')
        for f in sorted(glob.glob(prof + '/projects/*/*.jsonl')):
            if dt.datetime.fromtimestamp(os.path.getmtime(f), KST).strftime('%Y-%m-%d') < day:
                continue
            out = []
            for line in open(f, errors='ignore'):
                try:
                    o = json.loads(line)
                except ValueError:
                    continue
                if o.get('type') != 'user' or o.get('isMeta') or o.get('isCompactSummary'):
                    continue
                ts = o.get('timestamp')
                if not ts:
                    continue
                t = dt.datetime.fromisoformat(ts.replace('Z', '+00:00')).astimezone(KST)
                if t.strftime('%Y-%m-%d') != day:
                    continue
                c = o.get('message', {}).get('content')
                if isinstance(c, list):
                    c = ' '.join(x.get('text', '') for x in c
                                 if isinstance(x, dict) and x.get('type') == 'text')
                if not isinstance(c, str) or not c.strip() or c.lstrip().startswith(SKIP):
                    continue
                out.append(f"  {t:%H:%M} {' '.join(c.split())[:300]}")
            if out:
                print(f"## {os.path.basename(prof)} {f.split('/')[-2]} {os.path.basename(f)[:8]}")
                print('\n'.join(out))

if __name__ == '__main__':
    main()
