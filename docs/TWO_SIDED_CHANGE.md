# Two-sided seam change: compositional return and the retained channel

29 December 2026 (IST). Written transfer of [the framework's paired-morphism and cut-cube extension](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/05b2b262ae285060adb5b54b4945b55807fa56a4/theorum/TWO_SIDED_CHANGE_MEMORY.md) and [TCM](https://github.com/Parveen117/Publications/blob/b55bc41ca4b344ae1bf632d48a950600d627b16c/papers/layered-shunya/prime-gamma-flux/TWO_SIDED_CHANGE_AND_PRIME_MEMORY.md). Both are written-development review branches at the pinned revisions. This note complements, rather than changes, the [SH-1 signed history](SIGNED_HISTORY.md) finite examples and their existing horizon guarantee.

## Clock-free paired seam composition

On a common declared carrier let an ordered pair of endpoint transports be (a_+,a_-). Use its lossless coordinates m=(a_++a_-)/2 and d=(a_+-a_-)/2. The symbols 0^+,0^- label the two sides of a distinction, not two different real numbers. For a following pair (b_+,b_-) the ordered composition is (b_+ a_+, b_- a_-). Substitution shows

    m_new = m_b m_a + d_b d_a,
    d_new = m_b d_a + d_b m_a.

The operation is associative (it is transported from componentwise composition by the inverse (m+d,m-d)); the neutral pair is (I,0). This is valid for composable linear operators without commutativity. It is not the same operation as adding seam jumps. No external clock or order counter is included. Store source IDs and the appropriate SH-1 history separately when the target includes them.

A direct exact scalar control uses a=(2,1/2) and its inverse b=(1/2,2). Then m_a=m_b=5/4, d_a=3/4, d_b=-3/4. The completed pair has m=25/16-9/16=1 and d=0. Omitting the memory product d_b d_a would give 25/16, a wrong common reading. Both individual legs have nonzero difference; final zero difference alone does not certify that the intermediate legs had none.

## Repeated cuts, four sectors and interaction memory

For a genuine four-sector assignment x_{s,t}, s,t∈{-1,1}, use

    M = sum x_{s,t}/4,
    D_s = sum s x_{s,t}/4,
    D_t = sum t x_{s,t}/4,
    C = sum st x_{s,t}/4.

Then x_{s,t}=M+s D_s+t D_t+st C. Expanding this inverse proves the lossless relation. The jump for varying s at fixed t is 2(D_s+tC). Its average over t is 2D_s and can vanish while opposite local jumps survive. E.g. x_{s,t}=st: M=D_s=D_t=0, C=1, local jumps ±2. This is the exact distinction between summed cancellation and the retained interaction of cuts. On a finite normal-crossing cut cube the framework proof applies this inversion to every sign subset. A real arithmetic source must first supply genuine compatible sector traces at each cut; do not introduce artificial symmetric sectors and infer cancellation of primes.

## Winding and positive radial change

On an admitted nonvanishing continuous closed scalar loop, multiply by any positive continuous factor; interpolation to factor 1 stays nonvanishing, so degree is unchanged. Terminal return does not tell us the winding: exp(ik theta) has endpoint 1 for every integer k and degree k. Neither result implies that any prescribed Euler completion has zero winding. SH-1 additionally distinguishes ordered loops even after winding and orientation coincide.

## Actual arithmetic example without normalization

For I(n)=-mu(n) and n=p^a m with p∤m, a≥2, the two possibly nonzero convolution contributions are I(m)log p and I(pm)log p=-I(m)log p. They cancel as scalars while retaining distinct prime-power source IDs; when m is squarefree each absolute mass is log p. For n=12,p=2 the contributions +log 2 and -log 2 balance when both k=2 and k=1 are admitted. At cutoff X=2 only k=1 is admitted and the residue is -log 2. This is actual arithmetic rather than a model phase loop. The precise all-n truncation law is TCM-4; it does not equate prime arithmetic memory with the positive RPT spectral radial defect.

## Exact actual sector refinement

The [TCM-6 arithmetic cut-cube construction](https://github.com/Parveen117/Publications/blob/54393ba33e8de6af08a0e32e189bfd9971c39961/papers/layered-shunya/prime-gamma-flux/TWO_SIDED_CHANGE_AND_PRIME_MEMORY.md#tcm-6--actual-divisibility-cut-cube-and-unnormalized-signed-refinement) removes the need to model divisibility sectors artificially. On the actual Möbius-weighted divisibility cube, the old unnormalized sign coefficient C_T is preserved when the next prime q splits every old sector. The new interaction is C_(T union q)=-(Iop+A_q)(Iop-A_q)^(-1) C_T with A_q a causal log-q shift of weight 1/q. Its inverse sum terminates pointwise at finite cutoff. Thus the four-sector mixing law has an exact arithmetic source adapter; it does not imply vanishing new interactions or RPT radial neutrality.

## Scope

These are exact written identities and negative controls, not a new executable replay. The package's frozen software examples and SH-1 certificate remain unchanged. The two-sided and cut-cube composition provide a route for later prime-sector recognition, but the requisite faithful arithmetic-to-radial adapter, all-depth estimates and RH remain open.
