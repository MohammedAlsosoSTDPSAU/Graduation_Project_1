import openpyxl,re,sys
R=openpyxl.load_workbook('/home/claude/ch2v2/stage1/04_Evidence_Matrix_REVISED.xlsx')['Evidence matrix']
h=[c.value for c in R[1]]; m={}
for r in R.iter_rows(min_row=2,values_only=True):
  blob=' '.join(str(v) for v in r if v)
  for a in re.findall(r'\d{4}\.\d{4,5}',blob): m.setdefault(a,set()).add(r[0])
for pair in sys.argv[1].split(','):
  i,a=pair.split(':')
  if a in m: print(i,a,sorted(m[a]))
