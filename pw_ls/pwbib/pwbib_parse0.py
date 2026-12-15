""" pwbib_parse0.py
    Nov. 16, 2015.  Test module to parse pwbib
    Command-line usage:
    python pwbib_parse0.py <pwbibx.txt>
    Aug 8, 2016.  Introduced raw_title attribute.
    When type is '==', raw_title and title are the same.
    When type is 'xx', title is an amalgam of abbrv and raw_title
    Python 3 port 15-12-2026 (H9051, E038 wave 2 follow-on): print()
    calls; stdout reconfigured to utf-8 so print() emits the same bytes
    the py2 .encode('utf-8') prints wrote.  Semantics otherwise unchanged;
    stdout is byte-identical to the 2016 py2 pwbib_parse0_log.txt
    (locked by tests/test_pwbib_pipeline.py).
"""
import codecs,sys,re
# H9051 py3 port: py2 wrote utf-8 bytes to stdout via .encode('utf-8');
# force utf-8 stdout so print(str) produces those bytes.
sys.stdout.reconfigure(encoding='utf-8')

def title_adjust_xx(a,t):
 """ a is the abbreviation and t is the raw title.  Construct
     an adjusted title.
 """
 if a.endswith('.'):
  #a = a[0:-1]
  pass
 m = re.search(r'^\(([A-Z].*?)\)(.*)$',t)
 if m:
  if m.group(1) != 'JOLLY':
   t1 = a + m.group(1) + m.group(2)  
  else:
   t1 = a + ' ' +  t
 else:
  t1 = a + ' ' +  t
 return t1
class Pwbib(object):
 """ a record corresponding to a relevant line of pwbibx.txt"""
 def __init__(self,line,n):
  line = line.rstrip('\r\n')
  self.n = n # line number in file
  self.line = line  # the unparsed line
  self.ok=False
  try:
   m = re.search(r'^([+.]+)(.*?) == (.*)\(vol[.] *([1-6])\) *$',line)
   if m:
    self.type='=='
    self.ok = True
    if m.group(1) == '+.':
     self.checked = True
    else:
     self.checked = False
    self.abbrv = m.group(2)
    self.title = m.group(3)
    self.volume = m.group(4)
   else:
    m = re.search(r'^([+.]+)([^ ]+) +(.*)\(vol[.] *([1-6])\) *$',line)
    if m:
     self.type='xx'
     self.ok = True
     if m.group(1) == '+.':
      self.checked = True
     else:
      self.checked = False
     self.abbrv = m.group(2)
     self.raw_title = m.group(3)
     self.volume = m.group(4)
     self.title = title_adjust_xx(self.abbrv,self.raw_title)
    else:
     print("ERROR parsing",n,line)
     exit(1)
  except:
   pass

def parse(filein):
 f = codecs.open(filein,"r","utf-8")
 recs = [] # return list of Pwbib records
 dbg = True #False # no debug messages for skipped lines
 n = 0
 for line in f:
  n = n + 1
  if not (line.startswith('+.') or line.startswith('.')):
   if dbg:
    #print "skip line",n,line.encode('utf-8')
    pass
   continue
  rec = Pwbib(line,n)
  if not rec.ok:
   print("Format problem with line",n)
   print(line)
   continue
  recs.append(rec)
  if dbg:
   if rec.type == 'xx':
    a = rec.abbrv
    t = rec.title
    rt = rec.raw_title
    # py2 wrote: print "Adjust title in line\n",n,"abrv=",a," , raw title=",rt,
    #   "\nadj title=",t,"\n"  -- one space between items, NONE after the
    # "\n"-ending first literal (py2 print softspace), and the final "\n"
    # item followed by the statement's own newline (the blank line between
    # records).  Built as one string so py3 reproduces those bytes exactly.
    print("Adjust title in line\n" + str(n) + " abrv= " + a +
          "  , raw title= " + rt + " \nadj title= " + t + " \n")
 f.close()
 return recs

if __name__ == "__main__":
 filein = sys.argv[1]
 recs = parse(filein)
 print(len(recs),"parsed from",filein)

