# Signed reduced-history completion (SH-1 transfer)

The original [finite phase-seam example](../src/rsc_examples/holonomy.py) records one memory holonomy despite visible phase return. The new [SH-1 theorem](https://github.com/Parveen117/Publications/blob/b881b5ceb8f60432a738e2e8864646cb80a89cb9/papers/signed-seam-history/THEOREM.md) treats many independent generator loops; winding and orientation are not enough to distinguish order.

For b generators with signs epsilon_i, let d=2b and c=2 sum epsilon_i. Freely reduced words of length n have counts T_0=1, T_n=d(d-1)^(n-1) for n>=1. Signed totals D_0=1, D_1=c, D_2=c²-d, D_n=cD_(n-1)-(d-1)D_(n-2) for n>=3. The subtraction removes forbidden inverse extensions: each remaining prefix of length n-2 has d-1 choices of last letter, and each canceled pair contributes sign +1. At length 2 the empty prefix has d choices instead. The signed class sizes summed through the horizon N are (sum T +/- sum D)/2. Thus B=(sum T+|sum D|)/2 is the exact auxiliary-label minimum when the sign is already read, by the pigeonhole principle and enumerative coding.

Within the declared word ball, right multiplication and free cancellation are injective on each eligible partial domain with inverse right multiplication. Assign labels separately within each sign class; pad to B labels per sign. Each partial generator bijection maps into the prescribed sign fibre, and the unused input/output counts match, so matching them extends the partial map to a full permutation. Define inverse commands by inverse permutations. Induction gives faithful reconstruction for any command sequence whose every reduced prefix remains within the declared horizon. No length counter is consulted by the permutation. Outside the horizon the arbitrary extension is not faithful; the caller must establish the in-ball condition. Literal histories (including canceled backtracks) are a different target.

The executable transfer verifies 36 profiles across horizons 0–5 and 16,116 directed in-ball edges, including generator inverses and the commutator-order collision. For two loops with signs (+,-) and N=5, the sharp alphabet has 247 labels (8 supplementary binary bits); the two commutator words have identical winding and orientation yet distinct completed states. These are exact finite controls and an explicit implementation of the written conditional theorem, not a claim of physical memory, new cryptographic security, or actual irreversible time. The archived v0.1.0 release is unchanged.

```sh
PYTHONPATH=src python -B -m rsc_examples.signed_history
python -m pytest tests/test_signed_history.py -q
```

[Exact certificate](SIGNED_HISTORY_CERTIFICATE.json).
