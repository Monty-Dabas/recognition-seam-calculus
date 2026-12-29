"""SH-1 finite-horizon reversible signed reduced-history completion."""
from itertools import product
import json

def extend(word,letter):
    return word[:-1] if word and word[-1]==-letter else word+(letter,)

def census(signs,horizon):
    b=len(signs)
    if not 1<=b<=3 or any(type(s) is not int or abs(s)!=1 for s in signs) or type(horizon) is not int or not 0<=horizon<=5:
        raise ValueError("profile: 1..3 generators, signs +/-1, horizon 0..5")
    d=2*b; c=2*sum(signs)
    t=[1]; z=[1]
    if horizon>=1: t.append(d); z.append(c)
    if horizon>=2: t.append(d*(d-1)); z.append(c*c-d)
    for n in range(3,horizon+1):
        t.append(t[-1]*(d-1)); z.append(c*z[-1]-(d-1)*z[-2])
    return t,z,(sum(t)+abs(sum(z)))//2

def words(b,n):
    layer=[()]; out=list(layer)
    letters=[i for i in range(-b,b+1) if i]
    for _ in range(n):
        layer=[w+(a,) for w in layer for a in letters if not w or w[-1]!=-a]
        out+=layer
    return out

def sign(word,signs):
    s=1
    for a in word: s*=signs[abs(a)-1]
    return s

def winding(word,b):
    return tuple(word.count(i)-word.count(-i) for i in range(1,b+1))

def compile_completion(signs,n):
    """Return padded carrier, encoding, and fixed permutations for each letter.

    Permutation extensions outside the declared word-ball action are arbitrary;
    users must not interpret them as a certified out-of-horizon history.
    """
    t,z,B=census(signs,n)
    w=words(len(signs),n)
    encode={}
    counts={-1:0,1:0}
    for word in w:
        s=sign(word,signs); encode[word]=(s,counts[s]); counts[s]+=1
    if max(counts.values())!=B: raise AssertionError("census mismatch")
    carrier=list(product((-1,1),range(B)))
    forward={}
    for a,eps in enumerate(signs,1):
        p={encode[x]:encode[y] for x in w if (y:=extend(x,a)) in encode}
        # Each sign fibre maps to the required sign fibre. Fill remaining
        # domains and codomains canonically, preserving the partial action.
        for s in (-1,1):
            domain=[v for v in carrier if v[0]==s and v not in p]
            used=set(p.values())
            target=[v for v in carrier if v[0]==s*eps and v not in used]
            if len(domain)!=len(target): raise AssertionError("partial map not injective")
            p.update(zip(domain,target))
        if len(p)!=len(carrier) or set(p.values())!=set(carrier): raise AssertionError("not bijective")
        forward[a]=p; forward[-a]={v:k for k,v in p.items()}
    return encode,forward,counts,B

def verify_case(signs,n):
    enc,trans,counts,B=compile_completion(signs,n)
    t,z,_=census(signs,n)
    edges=0
    for w,x in enc.items():
        for a,p in trans.items():
            y=extend(w,a)
            if y in enc:
                if p[x]!=enc[y] or trans[-a][p[x]]!=x:
                    raise AssertionError("in-ball action or inverse failed")
                edges+=1
    for k in range(n+1):
        ws=[w for w in enc if len(w)==k]
        if len(ws)!=t[k] or sum(sign(w,signs) for w in ws)!=z[k]:
            raise AssertionError("length census mismatch")
    return {"signs":list(signs),"horizon":n,"positive_words":counts[1],"negative_words":counts[-1],
            "minimum_auxiliary_labels":B,"minimum_binary_bits":(B-1).bit_length(),
            "in_ball_directed_edges":edges,"total_carrier":2*B}

def demo():
    cases=[verify_case(s,n) for s in ((1,),(-1,),(1,-1),(-1,-1),(1,1),(1,-1,1)) for n in range(6)]
    enc,_,_,_=compile_completion((1,-1),4)
    a=(1,2,-1,-2); b=(2,1,-2,-1)
    if winding(a,2)!=winding(b,2) or sign(a,(1,-1))!=sign(b,(1,-1)) or enc[a]==enc[b]:
        raise AssertionError("order blindness control failed")
    return {"cases":cases,"commutator_collision":{"words":[a,b],"winding":winding(a,2),
            "orientation":sign(a,(1,-1)),"distinct_completed_states":[enc[a],enc[b]]}}

if __name__=="__main__":
    print(json.dumps(demo(),sort_keys=True,indent=2))
