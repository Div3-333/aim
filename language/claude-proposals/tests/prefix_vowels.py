"""Tense, mood and aspect in the vowels of the subject and object (the founder's five grades, 28 December 2026).
Run: python3 language/claude-proposals/tests/prefix_vowels.py PART   (PART: verbs, infixes or rest; every part checks its words against all shorter ones too)
A verb is subject CV + nasal + object CV + nasal + (prefix + nasal) + root. Subject and object take any vowel in any grade, freely.
Letters: ' = long; R L = the vowels r and l; E O = short e and o, e o = one beat; q = glottal stop; I Y = half-beat i and u; M = anusvara."""
import itertools as T,collections as C,re,sys
def grades():
    G={}
    for v,(s,l) in {'a':("a","a'"),'i':("i","i'"),'u':("u","u'"),'E':('E','e'),'O':('O','o'),'R':('R',"R'"),'L':('L',"L'")}.items():
        j='q' if v in 'aEO' else ''
        G[v,'shunya'],G[v,'guna']=s,l
        if v in 'RL':G[v,'vriddhi'],G[v,'adhika']='a'+v.lower(),"a'"+v.lower();continue
        G[v,'vriddhi'],G[v,'adhika, a long'],G[v,'adhika, vowel long'],G[v,'ati']='a'+j+s,"a'"+j+s,'a'+j+l,"a'"+j+l
    return G
G=grades();VOW="aiuRLEOeoIY'"
isv=lambda c:c in VOW
nas=lambda c:'n' if c in 'tn' else 'M'
pre=lambda p,w:p+('Y' if p[-1] in 'rl' else '')+nas(w[0])+w              # ar and al take the half-beat u before the nasal
J=lambda *s:[''.join(x) for x in T.product(*s)]
def put(a,x,b):
    va,vb=isv(a[-1]),isv(b[0])
    if not isv(x[0]):return a+('y' if va else 'I')+x+('y' if vb else 'I')+b
    return a+('q' if va else 'y')+x+('q' if vb else 'y')+b
end=lambda w:w+('Y' if re.search(f'I[^{VOW}]$|[^{VOW}]{{2}}$',w) else '')
def run(part):
    S=[(c+s,(c,)+k) for c in 'ts' for k,s in G.items()];W={};bad={}
    def add(w,t):
        w=end(w)
        if W.setdefault(w,t)!=t:bad[w]=(W[w],t)
    R3=J('tn',['a',"a'",'i','R'],'ts');R5=J('ts','ai','tr','au','t');X=J('t','ai','ts')+J('ai','t','ai')+J('t','a','s','i','t')+J('a','s','i','t','a')
    base=[(r,('root',r)) for r in R3+R5]
    inf=[(put(r[:n],x,r[n:]),('inf',r,n,x)) for r in R3[:6]+R3[-2:] for n in range(1,len(r)) if isv(r[n]) or n==len(r)-1 for x in X if r[n]!="'"]
    suf=[(r[:-1]+{'t':'n','s':'sn'}[r[-1]]+z,('suf',r,z)) for r in R3+R5 for z in ('a','it')]
    comp=[(a+b,('comp',a,b)) for a in R3 for b in R3]
    for w,t in base+inf+suf+comp:add(w,t)
    for w,t in base+inf[::3]+suf[::3]:
        for s,k in S:add(pre(s,w),(k,)+t)
    for w,t in {'verbs':base,'infixes':inf[::2],'rest':suf[::4]+comp[::16]}[part]:
        for o,ko in S:
            y=pre(o,w)
            for s,ks in S:add(pre(s,y),(ks,ko)+t)
    if part=='verbs':
        for w,t in base[::4]:
            for p in ('ta','si'):
                for o,ko in S:
                    y=pre(o,pre(p,w))
                    for s,ks in S:add(pre(s,y),(ks,ko,p)+t)
    d=C.Counter(' = '.join(sorted({str(len([z for z in t if isinstance(z,tuple)]))+' prefixes '+[z for z in t if z in('root','inf','suf','comp')][0] for t in v})) for v in bad.values())
    hard=[w for w in W if re.search(f'[^{VOW}]{{2}}[^{VOW}yv]|^[^{VOW}][^{VOW}yv]',w)]
    print(part,f'| vowel forms {len(G)}, different {len(set(G.values()))} | words {len(W):,} | two readings {len(bad):,} | hard to say {len(hard):,}',d.most_common(5),list(bad.items())[:3],hard[:4])
if __name__=='__main__':
    for p in sys.argv[1:] or ('verbs','infixes','rest'):run(p)
