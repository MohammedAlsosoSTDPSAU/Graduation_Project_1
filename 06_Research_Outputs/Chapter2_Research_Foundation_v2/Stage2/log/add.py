import json,sys
# usage: add.py '<json>'  appends one search record
rec=json.loads(sys.argv[1]); open('/home/claude/ch2v2/stage2/log/searches.jsonl','a').write(json.dumps(rec,ensure_ascii=False)+'\n'); print('logged',rec['qid'])
