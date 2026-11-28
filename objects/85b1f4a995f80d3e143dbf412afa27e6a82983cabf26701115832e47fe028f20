# Critical thresholds and certified bounds for spatially averaged backflow

**Release candidate; not adopted, not published, not an experimental result.** This manuscript reorganizes the S11/A11 results and R11/V11 independent-session arguments; it does not add new theorems. See `PROVENANCE.md` for exact historical targets and evidence limitations. Inner products are linear in the second argument. Every spectral claim concerns the infinite-dimensional complex Hilbert space specified below.

## 1. Fixed positive band and optical interpretation (M2)

Fix $0<a<b<\infty$, $A\in L^2([a,b])$ and a real nonnegative $w\in L^1(\mathbb R)$ with integral one. Define

$$\psi(x)=(2\pi)^{-1/2}\int_a^b A(p)e^{ipx}dp,\quad j(x)=\operatorname{Im}(\overline\psi\,\psi'),\quad W(t)=\int w(x)e^{itx}dx.$$
$$J_w(A)=\int wj=\langle A,K_w A\rangle,\qquad K_w(p,q)=\frac{p+q}{4\pi}W(q-p).$$

The kernel identity follows by expanding $(\bar\psi\psi'-\psi\bar\psi')/(2i)$ and interchanging the absolutely convergent integrals: $A,pA\in L^1\cap L^2$ on the finite band. $W$ is continuous and $W(-t)=\overline{W(t)}$, hence the operator is compact (Hilbert–Schmidt) and self-adjoint. Parseval gives $\int j=\int_a^b p|A|^2\ge0$. Backflow here means $J_w<0$ despite the strict positive band. Magnitudes unless stated use $\|A\|_2=1$.

For exact TE optics take a homogeneous isotropic lossless medium, real $\mu>0$, angular frequency $\omega>0$, $k>b$, no $y$ dependence, $E=(0,\psi(x,z),0)$ and time convention $e^{-i\omega t}$, with $k_z=+\sqrt{k^2-p^2}$. At a fixed $z$, its angular spectrum is $A$. From $\nabla\times E=i\omega\mu H$, $H_x=i\partial_z\psi/(\omega\mu)$ and $H_z=-i\partial_x\psi/(\omega\mu)$. The time-averaged Poynting vector has $S_x=j/(2\omega\mu)$ and $S_z=\mathrm{Im}(\bar\psi\partial_z\psi)/(2\omega\mu)$. Total longitudinal power per unit $y$ is $P_z=\int k_z|A|^2/(2\omega\mu)$. It obeys
$$\frac{\sqrt{k^2-b^2}}{2\omega\mu}\|A\|^2\le P_z\le\frac{\sqrt{k^2-a^2}}{2\omega\mu}\|A\|^2.$$
Power normalization corresponds to an invertible bounded positive multiplier on this band; congruence preserves inertia, not eigenvalues. Negative $\mu$, arbitrary vector or absorbing media, evanescent waves, $k=b$, or longitudinal backflow are not covered. $w$ models a weighted flux, not a calibrated intensity detector.

## 2. Analytic response: infinitely many negative eigenvalues (G2)

**Theorem.** If $\int e^{\eta|x|}w(x)dx<\infty$ for some $\eta>0$, then $K_w$ has infinitely many strictly negative eigenvalues, counting multiplicity.

Proof. In $\mathcal H=L^2(w dx)\oplus L^2(w dx)$ let $v(z)=(e^{izx},iz e^{izx})$ and define the bounded Hermitian form $B((f,g),(u,v))=(\langle f,v\rangle_w-\langle g,u\rangle_w)/(2i)$. On compact substrips of $|\mathrm{Im}\,z|<\eta/2$ the exponential margin dominates all derivatives needed for Hilbert-space holomorphy. Let $M$ be the closure of the images $(\psi,\psi')$ of admissible spectra. Narrow rectangular spectra approximate $v(p)$ for all interior $p$ (constant Fourier normalization is immaterial). For $h\in M^\perp$, the scalar holomorphic function $\langle h,v(z)\rangle$ vanishes on the band, hence identically. Consequently $v(r)\in M$ for every real $r$; no assertion that $M=\mathcal H$ is required.

For distinct real $r_1,\dots,r_m$, the Gram matrix $D_{ij}=\int w e^{i(r_j-r_i)x}dx$ is positive definite: a nonzero exponential polynomial has only isolated real zeros, whereas the nonzero integrable weight is positive on a set of positive measure. Shift all frequencies by $-R$. The matrix of $B$ becomes $B_0-RD$, strictly negative for $R>\|B_0\|/\lambda_{\min}(D)$. Approximate each shifted pair by actual band images. Continuity and openness of negative definiteness give an $m$-dimensional strictly negative subspace of $L^2[a,b]$. The spectral theorem gives at least $m$ negative eigenvalues for each $m$. This is a specialization of known holomorphic-kernel negative-square invariance, not a foundational novelty claim.

### Gaussian: a precise two-line blind region and a true three-band witness

For $w_\sigma=(\sqrt{2\pi}\sigma)^{-1}e^{-x^2/(2\sigma^2)}$, $W=e^{-\sigma^2t^2/2}$. Write $H=2\pi K$. For two distinct points $p,q$ the determinant of their $H$ Gram matrix is $pq-(p+q)^2e^{-\sigma^2(p-q)^2}/4$. All such point matrices are PSD iff $\sigma a\ge1/2$: taking logarithms gives the necessary and sufficient maximum of $\log(1+(p-q)^2/(4pq))/(p-q)^2$; it is at most $1/(4a^2)$ and approaches that value as $p,q\downarrow a$. These tests are for monochromatic kernel points, **not arbitrary pairs of shaped packets**.

The inherited S/R/A/V witness has $a=1,b=2,\sigma=1/2$, centers $p=(1.01,1.5,1.99)$, coefficients $c=(1,-1.415,0.535)$, halfwidth $\delta=10^{-4}$. On each disjoint interval set $A=c_i/(2\delta)$; its squared norm is $65769/4$. At the centers the $H$ quadratic is $\sum c_ic_j (p_i+p_j)e^{-(p_i-p_j)^2/8}/2$. Alternating Taylor bounds for $e^{-x}$ on $[0,1]$ give a strict rational upper bound. For all $p,q\in[1,2]$, both partial derivatives of $H$ have absolute value at most $1/2+b\sigma^2(b-a)=1$. Therefore averaging over the three rectangles adds at most $2\delta(\sum|c_i|)^2=3481/2000000$ to the point quadratic. The rational check in `evidence/reproduce.py` verifies that even this upper bound is negative. Divide by $2\pi$ and by the norm squared to get a strictly negative $J$ for the normalized spectrum (upper bound about $-2.36\times10^{-8}$, not detection precision).

### Gaussian amplitude bound

For normalized $A$, put $g=\sqrt w$. Since $g$ is real, $j_{g\psi}=w j_\psi$. In Fourier space discard positive frequencies of $\langle g\psi,Pg\psi\rangle$, and use convolution Cauchy–Schwarz to obtain
$$J\ge-\frac1{2\pi}\int_0^\infty t\int_a^b |\hat g(-t-p)|^2 dp\,dt.$$
Here $|\hat g(\xi)|^2=\sqrt{2/\pi}\,\sigma e^{-2\sigma^2\xi^2}$. Use $(t+p)^2\ge a^2+2a(t+p-a)$ and integrate the separated exponentials. Thus
$$J\ge-\frac{\sqrt{2/\pi} e^{-2\sigma^2a^2}}{32\pi\sigma^3 a^2}\,\frac{1-e^{-4\sigma^2a(b-a)}}{4\sigma^2a}.$$
Replacing the last factor by $b-a$ gives the older weaker bound. No sharpness or detectable lower magnitude is asserted.

## 3. Ordinary Lorentzian response: a unique transition (L2)

**Theorem.** For $w_\sigma(x)=\sigma/[\pi(x^2+\sigma^2)]$, $\sigma>0$, there is a unique $0<\sigma_c<1/(2a)$. Below it $K$ has exactly one negative eigenvalue (multiplicity one); at and above it $\langle A,KA\rangle>0$ for every $A\ne0$. At the transition zero is in the spectrum but is not an eigenvalue; there is no positive spectral gap (also above transition). Define the transition by the scalar variational equation below.

Let $C$ have kernel $e^{-\sigma|p-q|}$ and $P$ multiply by $p$, so $H=2\pi K=(PC+CP)/2$. The identity $(\sigma^2-\partial_p^2)e^{-\sigma|p-q|}=2\sigma\delta(p-q)$ plus one-sided endpoint derivatives implies that $F=CA$ lies in $H^2$ with $F'(a)=\sigma F(a),F'(b)=-\sigma F(b)$ and $A=(\sigma^2 F-F'')/(2\sigma)$. Conversely the homogeneous difference of two solutions has zero energy $\int(|F'|^2+\sigma^2|F|^2)+\sigma(|F(a)|^2+|F(b)|^2)$, so the range is precisely this Robin domain, and $C$ is injective. Taking the real part of $\langle A,pF\rangle$ and integrating by parts gives
$$2\sigma\langle A,HA\rangle=Q_\sigma(F)=\int_a^b p(|F'|^2+\sigma^2|F|^2)dp+(a\sigma-\tfrac12)|F(a)|^2+(b\sigma+\tfrac12)|F(b)|^2.$$
This is valid for complex functions. The restriction $F(a)=0$ is strictly positive on nonzero functions, so the negative index is at most one. The Robin domain is dense in $H^1$: after smooth approximation, correct derivatives by narrow smooth bumps with zero endpoint values, fixed prescribed derivative, and $H^1$ norm $O(\sqrt\varepsilon)$. A strictly negative $H^1$ test can thus be approximated by admissible $F$; this does not imply a zero test is attained on that domain.

Let $B_\sigma$ denote the sesquilinear energy formed by the integral and right endpoint term. Define
$$E_\sigma=\min_{f\in H^1,\ f(a)=1} B_\sigma(f,f),\qquad R(\sigma)=a\sigma-\tfrac12+E_\sigma.$$
The anchor and the positive derivative energy control the $H^1$ norm, so weak compactness, lower semicontinuity and strict convexity give a unique real minimizer $f_\sigma$. The variational equation is $(pf')'=\sigma^2pf$ with $b f'(b)+(b\sigma+1/2)f(b)=0$. For $F=F(a)f_\sigma+v$ with $v(a)=0$, stationarity gives the exact decomposition $Q_\sigma(F)=R(\sigma)|F(a)|^2+B_\sigma(v,v)$. Monotonicity of the positive terms gives $R(\sigma_2)-R(\sigma_1)\ge a(\sigma_2-\sigma_1)$ for $\sigma_2>\sigma_1\ge0$. On compact parameter intervals the trial constant 1 gives uniform $H^1$ bounds; comparison of the respective minimizers gives continuity of $E$. At $\sigma=0$ (limit only, not a valid window) solve the ODE: $f=1-\log(p/a)/(2+\log(b/a))$ and $E_0=1/(2+\log(b/a))$. Hence $R(0)<0$, while $R(1/(2a))>0$. The unique root follows.

For $R<0$ the minimizing test has negative energy; density supplies a true negative direction, so the negative index is exactly one. For $R>0$ the decomposition is strictly positive for every nonzero admissible $F$. At $R=0$, vanishing would imply $v=0$ and $F=cf_\sigma$. The ODE and right natural boundary give $E_\sigma=-a f_\sigma'(a)$, so $f_\sigma'(a)=\sigma-1/(2a)$ at the root, incompatible with the left Robin condition unless $c=0$. Thus no zero eigenvector. Compactness on infinite-dimensional $L^2$ implies zero in the spectrum, with arbitrarily small quadratic form on an orthonormal sequence; strict positivity is not coercivity.

Equivalent Riccati certificate (R11/A11). Solve the same ODE from $f(b)=1$, $f'(b)=-\sigma-1/(2b)$. On its positive component $pf'(p)=bf'(b)-\int_p^b\sigma^2tf(t)dt<0$, so it stays positive going left. Set $h=-pf'/f$; $h'=h^2/p-\sigma^2p$, $h(b)=b\sigma+1/2$. Expanding the square yields $Q=\int p|F'+hF/p|^2+R(\sigma)|F(a)|^2$ with $E=h(a)$. This is an alternative expression of the same criterion, not a separate threshold.

**Squared Lorentzian is different.** For $w=2\sigma^3/[\pi(x^2+\sigma^2)^2]$, $W=(1+\sigma|t|)e^{-\sigma|t|}$. Put $q=p+d$ in the two-point Gram determinant: $-d^2/4+(p+d/2)^2(1-W(d)^2)$. Dividing by $d^2$ and taking $d\to0$ gives $p^2\sigma^2-1/4$. If $\sigma a<1/2$ some interior pair has negative determinant, and narrow rectangles transfer strict negativity to $L^2$. Positivity therefore **requires** $\sigma a\ge1/2$; no sufficiency or negative-index result is claimed for this different response. Neither algebraic-tail response meets G2's exponential moment assumption.

## 4. Rigorous rational root certificates

For rational $a,b,\sigma>0$, take any real polynomial $f$ with $f(a)=1$ and right natural boundary $bf'(b)+(b\sigma+1/2)f(b)=0$. Let $g=f-f_*$ for the anchored minimizer and $r=(pf')'-\sigma^2pf$. Stationarity and integration by parts give $B(f,f)-E=B(g,g)=-\int r g$. For $L=b-a$,
$$|g(p)|^2\le(p-a)\int |g'|^2,\qquad \|g\|^2\le L^2 B(g,g)/(2a).$$
If $|r|\le M$ on the interval, Cauchy–Schwarz then gives $0\le B(f,f)-E\le L^3M^2/(2a)$. Using the looser bound $L^3M^2/a$ also works. Thus the trial energy is an exact upper bound, and subtracting the proven residual bound gives a lower bound, regardless of accuracy of the trial coefficients.

A11 used $y=p-b$ polynomial coefficients $c_0=1,c_1=-\sigma-1/(2b)$, $c_{-1}=0$ and
$$c_{n+2}=\frac{\sigma^2(bc_n+c_{n-1})-(n+1)^2c_{n+1}}{b(n+1)(n+2)}.$$
It used degree 64, normalized by $f(a)$, bounded $M=\sum |r_i|L^i$ and integrated exactly. V11 independently used $t=(b-p)/L$, degree 80, coefficients rounded to rational multiples of $10^{-60}$ after the first two, normalized by their sum. Its recurrence is
$$c_{n+2}=\frac{L(n+1)^2c_{n+1}+\sigma^2L^2(bc_n-Lc_{n-1})}{b(n+1)(n+2)},\quad c_0=1,\ c_1=L(\sigma+1/(2b)).$$
Since $r=( (b-Lt) f_{tt}-Lf_t)/L^2-\sigma^2(b-Lt)f$, bounding the actual residual by the sum of absolute coefficients is rigorous, irrespective of rounding. Exact right boundary and left anchor are checked. Integrate $(b-Lt)(f_t^2/L+L\sigma^2 f^2)$ from 0 to 1 and add the right endpoint. The supplied clean-room packaging implementation repeats the reviewed V11 calculation, not a new research approach.

| $(a,b)$ | $\sigma$ (rational) | outward enclosure of $10^{24}R$ |
|---|---|---|
| (1,2) | 0.06130239284748823896 | [-15131,-15130] |
| (1,2) | 0.06130239284748823897 | [5824,5825] |
| (1,1.1) | 0.01135933879253559910 | [-14276,-14275] |
| (1,1.1) | 0.01135933879253559911 | [5746,5747] |

Strict monotonicity and the signs prove the two open enclosures (width $10^{-20}$):
$$0.06130239284748823896<\sigma_c(1,2)<0.06130239284748823897,$$
$$0.01135933879253559910<\sigma_c(1,1.1)<0.01135933879253559911.$$
These are exact rational certificates, not a measured physical accuracy. A11 retained its failed first bracket [0.0613023928475,0.0613023928476] (both signs positive); the R11 approximation was not certified. Do not silently erase these historical limitations.

## 5. Finite-window truncation: change of inertia with small norm

For $\sigma\ge\sigma_c$ and every finite $T>0$, define $\tau=\int_{|x|>T}w_\sigma=(2/\pi)\arctan(\sigma/T)$ and $w_T=w_\sigma\mathbf1_{[-T,T]}/(1-\tau)$. It is compactly supported and nonzero, so theorem G2 gives infinitely many negative eigenvalues. Nevertheless, with
$$D=\frac{\sqrt{(b-a)(b^3-a^3)/3}}{2\pi}\le\frac{b(b-a)}{2\pi},$$
Cauchy–Schwarz on the band gives $|j|\le D\|A\|^2$. Since $J_{\rm full}\ge0$, $(1-\tau)J_T=J_{\rm full}-\int_{|x|>T}w_\sigma j\ge-D\tau\|A\|^2$. Also $\|w_T-w_\sigma\|_1=2\tau$, so $\|K_T-K\|\le2D\tau$. Thus
$$0<\|(K_T)_-\|\le D\min(2\tau,\tau/(1-\tau)).$$
For any $\epsilon>0$, $T\ge\sigma\cot[\pi\epsilon/(2(D+\epsilon))]$ suffices for $J_T\ge-\epsilon$ at unit field norm. For $P_z=1$ the one-sided weighted transverse flux bound is $-D\tau/[(1-\tau)\sqrt{k^2-b^2}]$ by section 1. The bound decreases as $O(T^{-1})$; not an asymptotic equality, not a signal-to-noise estimate. Finite truncation changes the ideal zero negative index to infinite negative index while magnitudes can vanish uniformly. V11 finite-grid diagnostics cannot resolve signs near roundoff at $T=100$; analytic proof is necessary. No finite discretization proves infinite spectral counts.
