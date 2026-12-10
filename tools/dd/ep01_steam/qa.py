import sys,re,os,difflib
exec(open('gsynth.py').read().split('jobs=[]')[0])
names=sys.argv[1:]
J={}
for f in sorted(os.listdir(TXT)):
    if re.match(r'\d\d_.*\.txt',f):
        for i,c in enumerate(chunks(os.path.join(TXT,f))): J[f"{f[:-4]}_{i:02d}"]=c
for n in names:
    cps,r,noise,tr=check(f'aud/{n}.wav',J[n])
    a,b=norm(J[n]),norm(tr or '')
    diffs=[(op,' '.join(a[i1:i2]),' '.join(b[j1:j2])) for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b).get_opcodes() if op!='equal']
    print(n,round(cps,1),round(r,2),noise,diffs[:8]); print('  TR:',tr)
