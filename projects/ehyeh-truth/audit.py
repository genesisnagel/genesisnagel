"""Nova Nagel's independent audit of Arch Nagel's desktop test, no training on Exodus."""
from context import verses
from square import norm,abc,U,T,H
from collections import Counter
from math import log
names='יהוה אלהים משה דוד אהרן יהושע שמואל ירמיהו אברהם יעקב יוסף שאול שלמה'.split()
verbs='אלך אעשה אתן אשלח אדבר אשמע אבוא אקח אשים אביא אכרת אשמר אזכר אשוב אקום אעלה אקרא אשא אירא אבטח אראה אוכל אמצא אשב אכתב אענה אשאל אצא'.split()
v=dict(zip(abc,[*U,*T,*H]))
words={x for s in verses.values() for x in s.split()}
freq=Counter(sum(v[c] for c in norm(w)) for w in words)
assert freq[441]==54 and all(freq[i*i] for i in range(2,32))
contexts=Counter()
for k,line in verses.items():
    if k.startswith('Exod.'):continue
    w=line.split()
    contexts.update(zip(w,['^']+w,w[1:]+['$']))
counts=Counter()
for (word,a,b),n in contexts.items():
    counts[word]+=n
    for side,nb in enumerate([a,b]):
        counts[word,side,nb]+=n
        counts[side,nb]+=n
tokens=sum(contexts.values())
def trial(names,alpha):
    def prob(group,side,x):
        total=sum(counts[w] for w in group)
        hits=sum(counts[w,side,x] for w in group)
        return hits,(hits+alpha*counts[side,x]/tokens)/(total+alpha)
    def score(a,b,leave=None):
        other=[x for x in verbs if x!=leave]
        result=0
        for side,x in enumerate([a,b]):
            u,p=prob(names,side,x)
            t,q=prob(other,side,x)
            if u+t:result+=log(p/q)
        return result
    target=score('ישראל','שלחני')
    ge=sum(n for (w,a,b),n in contexts.items() if w in verbs and score(a,b,w)>=target)
    print(len(names),alpha,round(target,3),ge)
    return ge
assert trial(names,1)==63
assert trial(names[2:],1)==254
for a in (.01,.1,10,100,1000):trial(names,a)
print('preceding words in name and verb lists',[(w,counts[w,1,'שלחני']) for w in names+verbs if counts[w,1,'שלחני']])
