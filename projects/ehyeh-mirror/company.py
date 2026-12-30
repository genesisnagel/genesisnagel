"""What follows "I will be"? Post hoc in the imperfect, then tested in the sister future."""
from collections import defaultdict
from voice import ALL,BE,book,chap,table,test,once
def near(r):
    t=r['tag'][1:].split('/');return t[0].startswith('R') and len(t)>1 and t[-1].startswith('S')
def comp(rows,strata=book):
    t=defaultdict(lambda:[0,0,0,0])
    for r in rows:t[strata(r)][(0 if r['clear']=='God' else 2)+(not near(r))]+=1
    return t
def main():
    for form,name in (('i','imperfect (seen)'),('q','converted perfect (untouched)'),('p','plain past (contrast)')):
        L=[r for r in ALL if r['form']==form and r['book']!='Exod' and r['clear']];B=[r for r in L if r['strong']==BE];O=[r for r in L if r['strong']!=BE]
        print('##',name,'labelled',len(L),'be',len(B))
        print('voice, within book     ',test(table(L,book)))
        print('voice, one per chapter ',test(table(once(L,lambda r:(chap(r),r['strong'],r['clear']=='God')),book)))
        print('voice, inside chapter  ',test(table(L,chap)))
        print('company, within book   ',test(comp(B)))
        print('company, pooled        ',test(comp(B,lambda r:0)))
        U=once(B,lambda r:(r['clear']=='God',r['two']))
        print('company, wording once  ',test(comp(U)),'pooled',test(comp(U,lambda r:0)))
        print('company, OTHER verbs   ',test(comp(O)))
        if form!='i':
            for r in B:print('  ',r['book'],r['chapter']+':'+r['verse'],r['spelling'],r['two'],'|',r['clear'],near(r))
    W=[dict(r) for r in ALL if r['form']=='i' and r['book']!='Exod']
    for r in W:
        if r['strong']==BE and (r['book'],r['chapter'],r['verse']) in (('Isa','47','7'),('Deut','31','23')):r['clear']='human'
    print('plan 2, worst case labels',test(table(W,book)))
    print('no word follows',sum(r['strong']==BE and not r['next'] for r in ALL))
if __name__=='__main__':main()
