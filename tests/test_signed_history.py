from rsc_examples.signed_history import *

def test_exact_census_and_reversible_completion():
    result=demo()
    assert len(result["cases"])==36
    assert all(c["minimum_auxiliary_labels"]==max(c["positive_words"],c["negative_words"]) for c in result["cases"])
    assert sum(c["in_ball_directed_edges"] for c in result["cases"])>0

def test_two_loops_need_order_not_just_winding():
    enc,ops,_,_=compile_completion((-1,1),4)
    a=(1,2,-1,-2); b=(2,1,-2,-1)
    assert winding(a,2)==winding(b,2)==(0,0)
    assert sign(a,(-1,1))==sign(b,(-1,1))==1
    assert enc[a]!=enc[b]
    for w in (a,b):
        x=enc[()]
        for g in w: x=ops[g][x]
        assert x==enc[w]
        for g in reversed(w): x=ops[-g][x]
        assert x==enc[()]

def test_validation_and_zero_horizon():
    assert census((1,),0)==([1],[1],1)
    for signs,h in [((),1),((True,),0),((1,),6)]:
        try: census(signs,h)
        except ValueError: pass
        else: raise AssertionError("invalid profile was accepted")
