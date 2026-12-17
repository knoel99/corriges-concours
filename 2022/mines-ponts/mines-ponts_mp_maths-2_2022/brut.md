# Mines-Ponts MP — Maths 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/96379bfa825dfb383442542c36b9593bd0c96657#diff-d01b8b4c83621ef2bde6542a28c69c4c4ae1caf26646eafff5b50de78523d11a) |

## Présentation du sujet

Épreuve de Mathématiques II du concours Mines-Ponts, filière MP, session 2022 (durée 4 h, calculatrice et tout dispositif électronique interdits). Le sujet, intitulé « Autour des exponentielles de matrices », comporte **26 questions en quatre parties** :

- **Partie 1 — Questions préliminaires (Q1–Q5)** : propriétés de base de l'exponentielle matricielle — commutation de $A$ et $e^B$ lorsque $[A,B]=0$ (Q1), formule $e^{t(A+B)}=e^{tA}e^{tB}$ et sa réciproque (Q2–Q3), majoration de la norme de $e^A$ (Q4), déterminant (Q5) ;
- **Partie 2 — Formule de Trotter-Kato (Q6–Q8)** : pour $A,B$ quelconques, $\lim_{k\to+\infty}(e^{A/k}e^{B/k})^k=e^{A+B}$, obtenue par développement limité à l'ordre 2 et identité télescopique ;
- **Partie 3 — Vers les algèbres de Lie (Q9–Q17)** : algèbres de Lie de $SL_n(\mathbb R)$ et $O_n(\mathbb R)$, structure de sous-espace vectoriel et stabilité par le crochet de Lie (via Trotter-Kato), espace tangent en $I_n$, différentielle du déterminant en $I_n$ ;
- **Partie 4 — Comportement asymptotique (Q18–Q26)** : exemple en dimension 3 (forme réduite $T$, calcul de $T^n$ et $e^{tT}$, Q18), puis cas général sur $\mathbb C$ — condition $\alpha=\max\operatorname{Re}\lambda<0$ pour que $e^{tA}\to 0$ (Q19, Q23), décomposition de Dunford (Q20–Q22), croissance $O(t^p e^{\alpha t})$ des coefficients de $e^{tA}$ (Q22), décomposition stable/instable/neutre $E_s\oplus E_i\oplus E_n$ (Q25–Q26) et caractérisation de $E_n$ (Q26).

Notions mobilisées : exponentielle matricielle et équations différentielles linéaires $X'=AX$, norme matricielle vérifiant (N1) et (N2), lemme des noyaux et polynômes d'endomorphismes, matrices nilpotentes, développements limités, continuité et dérivabilité à valeurs matricielles, groupes $SL_n(\mathbb R)$ et $O_n(\mathbb R)$. La partie 4 est indépendante des parties 2 et 3.

## Partie 1 — Questions préliminaires

### Q1
#### Solution
Montrons par récurrence que $A B^k = B^k A$ pour tout $k\ge 0$ : c'est vrai pour $k=0$ car $B^0=I_n$. Si $A B^k=B^k A$, alors $A B^{k+1} = B^k A B = B^{k+1} A$.

Ainsi $A$ commute avec chaque somme partielle $S_m=\sum_{k=0}^m B^k/k!$. La série définissant $e^B$ converge dans l'espace de dimension finie $M_n(K)$, car $\|B^k/k!\|\le \|B\|^k/k!$ d'après (N1) et (N2) et la série majorante a pour somme $e^{\|B\|}$.

La continuité du produit matriciel permet de passer à la limite dans $A S_m = S_m A$. On obtient

$$\boxed{A\,e^B = e^B A}$$

### Q2
#### Solution
Puisque $A$ et $B$ commutent, $A+B$ commute avec $B$ ; d'après Q1, $e^{t(A+B)}$ commute avec $B$, donc avec $e^{-tB}$. La fonction $g$ est $C^1$ comme produit de fonctions $C^1$, et :

$$g'(t) = (A+B)\,e^{t(A+B)}e^{-tB} - e^{t(A+B)}B e^{-tB}$$

$$g'(t) = (A+B)\,g(t) - B\,g(t) = A\,g(t)$$

avec $g(0)=I_n$. Par ailleurs $f_A'(t)=A f_A(t)$ et $f_A(0)=I_n$.

Ainsi $g$ et $f_A$ sont solutions du même problème de Cauchy ($X'=AX$, $X(0)=I_n$), qui admet une unique solution par le théorème de Cauchy linéaire. On en déduit $g=f_A$.

Le produit $e^{-tB}e^{tB}$ vaut $I_n$ en $0$ et sa dérivée est nulle puisque $(e^{-tB})'=-e^{-tB}B$ et $(e^{tB})'=Be^{tB}$. En multipliant $g(t)=e^{tA}$ à droite par $e^{tB}$, on obtient

$$\boxed{\forall t\in\mathbb R,\quad e^{t(A+B)} = e^{tA}e^{tB}}$$

### Q3
#### Solution
Supposons (1) vraie pour tout $t\in\mathbb R$. Les deux membres sont des fonctions $C^\infty$ de $t$. En dérivant deux fois et en évaluant en $t=0$ : à gauche,

$$\frac{d^2}{dt^2}e^{t(A+B)}\Big|_{t=0} = (A+B)^2$$

À droite, on pose $h=f_A f_B$. La règle du produit donne $h''=f_A''f_B+2f_A'f_B'+f_A f_B''$, avec $f_A'(0)f_B'(0)=AB$. Ainsi

$$h''(0) = A^2 + 2AB + B^2$$

L'égalité des dérivées secondes en 0 fournit $(A+B)^2=A^2+2AB+B^2$, soit $AB+BA=2AB$, c'est-à-dire :

$$\boxed{AB = BA}$$

### Q4
#### Solution
Par définition $e^A=\sum_{k\ge0}A^k/k!$, série convergente puisque $\|A^k/k!\|\le\|A\|^k/k!$. Par inégalité triangulaire, (N2) (qui donne par récurrence $\|A^k\|\le\|A\|^k$, initialisée par (N1)) :

$$\|e^A\| \le \sum_{k=0}^{+\infty}\frac{\|A^k\|}{k!} \le \sum_{k=0}^{+\infty}\frac{\|A\|^k}{k!}$$

$$\boxed{\|e^A\| \le e^{\|A\|}}$$

### Q5
#### Solution
Si $K=\mathbb C$, la matrice $A$ est trigonalisable : $A=PTP^{-1}$ avec $T$ triangulaire supérieure, de diagonale $(\lambda_1,\dots,\lambda_n)$ (les valeurs propres de $A$). Par la propriété de similitude admise, $e^A=Pe^TP^{-1}$. Les puissances d'une matrice triangulaire supérieure sont triangulaires supérieures, de diagonale $(\lambda_i^k)$ ; par passage à la limite dans la série, $e^T$ est triangulaire supérieure de diagonale $(e^{\lambda_i})$. Donc :

$$\det e^A = \det e^T = \prod_{i=1}^n e^{\lambda_i}$$

$$\det e^A = e^{\sum_{i=1}^n \lambda_i} = e^{\operatorname{tr}A}$$

car $\sum\lambda_i=\operatorname{tr}A$ (somme des racines de $\chi_A$). Si $K=\mathbb R$, on plonge $M_n(\mathbb R)$ dans $M_n(\mathbb C)$ : le déterminant et la trace sont inchangés, et le résultat complexe s'applique. Dans les deux cas :

$$\boxed{\det e^A = e^{\operatorname{tr}A}}$$

## Partie 2 — Formule de Trotter-Kato

### Q6
#### Solution
Par (N2) puis Q4 :

$$\|X_k\| \le \|e^{A/k}\|\,\|e^{B/k}\| \le e^{\|A\|/k}e^{\|B\|/k}$$

$$\boxed{\forall k\in\mathbb N^*,\quad \|X_k\| \le \exp\Bigl(\frac{\|A\|+\|B\|}{k}\Bigr)}$$

De même, par Q4 et l'inégalité triangulaire de la norme $\|A+B\|\le\|A\|+\|B\|$ :

$$\|Y_k\| = \|e^{(A+B)/k}\| \le e^{\|A+B\|/k}$$

$$\boxed{\forall k\in\mathbb N^*,\quad \|Y_k\| \le \exp\Bigl(\frac{\|A\|+\|B\|}{k}\Bigr)}$$

### Q7
#### Solution
Lemme : pour $M\in M_n(K)$, $e^M = I_n+M+\frac{M^2}{2}+R(M)$ avec $\|R(M)\|\le\frac{\|M\|^3}{6}e^{\|M\|}$, car $\|R(M)\|\le\sum_{j\ge3}\frac{\|M\|^j}{j!}\le\frac{\|M\|^3}{6}\sum_{j\ge3}\frac{6\|M\|^{j-3}}{j!}\le\frac{\|M\|^3}{6}e^{\|M\|}$. Appliqué à $M=A/k$, $B/k$, $(A+B)/k$, les restes sont en $O(k^{-3})$ lorsque $k\to+\infty$ (uniformément en $k\ge1$). En développant les produits :

$$e^{A/k}e^{B/k} = I_n + \frac{A+B}{k} + \frac{1}{k^2}\Bigl(\frac{A^2}{2}+AB+\frac{B^2}{2}\Bigr) + O(k^{-3})$$

$$e^{(A+B)/k} = I_n + \frac{A+B}{k} + \frac{(A+B)^2}{2k^2} + O(k^{-3})$$

Par différence, le terme en $1/k$ disparaît :

$$X_k-Y_k = \frac{AB-BA}{2k^2} + O(k^{-3})$$

$$\boxed{X_k - Y_k = O(k^{-2})\quad\text{lorsque } k\to+\infty}$$

### Q8
#### Solution
Pour $0\le i\le k-1$, $X_k^i(X_k-Y_k)Y_k^{k-1-i} = X_k^{i+1}Y_k^{k-1-i} - X_k^iY_k^{k-i}$ ; la somme sur $i$ télescope, ce qui donne l'identité :

$$X_k^k - Y_k^k = \sum_{i=0}^{k-1} X_k^i\,(X_k-Y_k)\,Y_k^{k-1-i}$$

Majorons chaque terme : d'après Q6, $\|X_k\|\le e^{(\|A\|+\|B\|)/k}$ et de même pour $Y_k$ ; d'après Q7, $\|X_k-Y_k\|\le C/k^2$ pour $k$ assez grand. Alors :

$$\|X_k^k-Y_k^k\| \le \sum_{i=0}^{k-1}\|X_k\|^i\,\|X_k-Y_k\|\,\|Y_k\|^{k-1-i} \le k\,e^{(\|A\|+\|B\|)(k-1)/k}\,\frac{C}{k^2}$$

Le membre de droite est un $O(1/k)$, donc $X_k^k-Y_k^k\to 0$ quand $k\to+\infty$. Or $Y_k^k=\left(e^{(A+B)/k}\right)^k=e^{A+B}$ (par récurrence à l'aide de Q2, puisque les multiples de $(A+B)/k$ commutent entre eux). Ainsi $X_k^k\to e^{A+B}$ :

$$\boxed{\lim_{k\to+\infty}\Bigl(e^{A/k}e^{B/k}\Bigr)^k = e^{A+B}}$$

## Partie 3 — Vers les algèbres de Lie

### Q9
#### Solution
$M\in A_{SL_n(\mathbb R)}$ si et seulement si, pour tout $t\in\mathbb R$, $\det e^{tM}=1$. D'après Q5, $\det e^{tM}=e^{t\operatorname{tr}M}$. La fonction $t\mapsto e^{t\operatorname{tr}M}$ vaut $1$ pour tout $t$ si et seulement si $\operatorname{tr}M=0$ (sa dérivée en $0$ vaut $\operatorname{tr}M$). Donc :

$$\boxed{A_{SL_n(\mathbb R)} = \{M\in M_n(\mathbb R) : \operatorname{tr}M=0\}}$$

### Q10
#### Solution
$M\in A_{O_n(\mathbb R)}$ si et seulement si, pour tout $t$, $(e^{tM})^{\top}e^{tM}=I_n$, c'est-à-dire $e^{tM^{\top}}e^{tM}=I_n$ (la transposée de la série est la série des transposées). En dérivant cette égalité en $t=0$ : $M^{\top}+M=0$, donc $M$ est antisymétrique. Réciproquement, si $M^{\top}=-M$, alors $M$ et $M^{\top}$ commutent, donc d'après Q2 :

$$e^{tM^{\top}}e^{tM} = e^{t(M^{\top}+M)} = e^{0} = I_n$$

pour tout $t$, c'est-à-dire $e^{tM}\in O_n(\mathbb R)$. Ainsi :

$$\boxed{A_{O_n(\mathbb R)} = A_n(\mathbb R) = \{M\in M_n(\mathbb R) : M^{\top}=-M\}}$$

### Q11
#### Solution
Comme $e^{t\,0_n}=I_n\in G$ pour tout $t$, on a $0_n\in A_G$.

Soient $A,B\in A_G$ et $\lambda\in\mathbb R$. Alors $e^{t(\lambda A)}=e^{(\lambda t)A}\in G$ pour tout $t$, donc $\lambda A\in A_G$. Pour la somme, appliquons la formule de Trotter-Kato (Q8) aux matrices $tA$ et $tB$ :

$$e^{t(A+B)} = \lim_{k\to+\infty}\Bigl(e^{tA/k}e^{tB/k}\Bigr)^k$$

Pour chaque $k$, $e^{tA/k}\in G$ et $e^{tB/k}\in G$ (car $A,B\in A_G$) ; comme $G$ est un groupe, $\bigl(e^{tA/k}e^{tB/k}\bigr)^k\in G$.

La limite $e^{t(A+B)}$ est inversible, car son déterminant est non nul d'après Q5. Comme $G$ est fermé dans $GL_n(\mathbb R)$, elle appartient à $G$. Donc $A+B\in A_G$. Conclusion : $A_G$ est un **sous-espace vectoriel** de $M_n(\mathbb R)$.

### Q12
#### Solution
Soit $P=e^{tA}\in G\subset GL_n(\mathbb R)$. Alors $u(t)=PBP^{-1}$ est semblable à $B$, donc par la propriété de similitude admise, pour tout $s\in\mathbb R$ :

$$e^{s\,u(t)} = P\,e^{sB}\,P^{-1} = e^{tA}\,e^{sB}\,e^{-tA}$$

Or $e^{tA}\in G$ et $e^{sB}\in G$ (car $A,B\in A_G$), et $G$ est un groupe : $e^{s\,u(t)}\in G$ pour tout $s$, ce qui signifie exactement $u(t)\in A_G$.

### Q13
#### Solution
D'après Q12, $u(t)\in A_G$ pour tout $t$, et $u(0)=B$. Pour $t\neq0$, le quotient $\frac{u(t)-u(0)}{t}$ appartient à $A_G$, qui est un sous-espace vectoriel (Q11). Or tout sous-espace vectoriel d'un espace de dimension finie est fermé ; en passant à la limite $t\to0$ :

$$u'(0) = \lim_{t\to0}\frac{u(t)-B}{t}\in A_G$$

et $u'(t) = Ae^{tA}Be^{-tA} + e^{tA}B(-A)e^{-tA}$, donc $u'(0)=AB-BA=[A,B]$. Ainsi :

$$\boxed{\forall A,B\in A_G,\quad [A,B]\in A_G}$$

### Q14
#### Solution
Si $M\in A_G$, posons $\gamma(t)=e^{tM}$ pour $t\in\,]-\varepsilon,\varepsilon[$ (avec un $\varepsilon>0$ quelconque). Par définition de $A_G$, $\gamma$ prend ses valeurs dans $G$ ; de plus $\gamma(0)=I_n$, $\gamma$ est dérivable (même $C^1$) et $\gamma'(0)=M$. Donc $M\in T_{I_n}(G)$ :

$$\boxed{A_G \subset T_{I_n}(G)}$$

### Q15
#### Solution
Par multilinéarité du déterminant par rapport aux colonnes, $\det(I_n+tM)$ est un polynôme en $t$. Le terme constant vaut $\det I_n=1$.

Le coefficient de $t$ s'obtient en remplaçant tour à tour la colonne $j$ de $I_n$ par celle de $M$. En développant selon cette colonne, on obtient $M_{jj}$, d'où la somme $\sum_{j=1}^n M_{jj}=\operatorname{tr}M$.

Les termes de degré $\ge2$ forment un $O(t^2)$ au voisinage de $0$. Donc :

$$\delta_M(t) = \det(I_n+tM) = 1 + t\operatorname{tr}M + o(t)$$

$$\boxed{\delta_M \text{ est dérivable en } 0 \text{ et } \delta_M'(0)=\operatorname{tr}M}$$

### Q16
#### Solution
L'application $\det$ est différentiable sur $M_n(\mathbb R)$, car polynomiale en les $n^2$ coefficients. Sa différentielle en $I_n$ appliquée à $H$ est donc la dérivée selon $H$ en ce point

$$d\det_{I_n}(H) = \lim_{t\to0}\frac{\det(I_n+tH)-\det I_n}{t} = \delta_H'(0)$$

D'après Q15, cette dérivée vaut $\operatorname{tr}H$. Donc

$$\boxed{d\det_{I_n} = \operatorname{tr}}$$

### Q17
#### Solution
L'inclusion $A_G\subset T_{I_n}(G)$ est générale (Q14). Cas $G=SL_n(\mathbb R)$ : si $M\in T_{I_n}(G)$, il existe $\gamma:\,]-\varepsilon,\varepsilon[\to SL_n(\mathbb R)$ dérivable avec $\gamma(0)=I_n$ et $\gamma'(0)=M$. Alors $\det\circ\gamma$ est constante égale à $1$ ; en dérivant en $0$ et par Q16 :

$$\operatorname{tr}M = d\det_{I_n}(M) = 0$$

donc $M\in A_{SL_n(\mathbb R)}$ (Q9). Cas $G=O_n(\mathbb R)$ : $\gamma(t)^{\top}\gamma(t)=I_n$ pour tout $t$ ; en dérivant en $0$ :

$$\gamma'(0)^{\top}\gamma(0)+\gamma(0)^{\top}\gamma'(0) = M^{\top}+M = 0$$

donc $M\in A_n(\mathbb R)=A_{O_n(\mathbb R)}$ (Q10). Dans les deux cas :

$$\boxed{T_{I_n}(SL_n(\mathbb R)) = A_{SL_n(\mathbb R)}}$$

$$\boxed{T_{I_n}(O_n(\mathbb R)) = A_n(\mathbb R)}$$

## Partie 4 — Comportement asymptotique : étude d'un exemple (Q18)

### Q18
#### Solution
Le polynôme caractéristique de $A$ est $\chi_A=(X-\alpha)(X-\beta)^2$. Par Cayley-Hamilton, $(A-\alpha I_3)(A-\beta I_3)^2=0$, et comme $(X-\alpha)$ et $(X-\beta)^2$ sont premiers entre eux, le lemme des noyaux donne :

$$\mathbb C^3 = \operatorname{Ker}(A-\alpha I_3)\oplus\operatorname{Ker}\bigl((A-\beta I_3)^2\bigr)$$

$\alpha$ étant simple, $\dim\operatorname{Ker}(A-\alpha I_3)=1$ ; soit $e_1$ un vecteur propre pour $\alpha$. Posons $F=\operatorname{Ker}\bigl((A-\beta I_3)^2\bigr)$, de dimension $2$, stable par $A$.

Si $\dim\operatorname{Ker}(A-\beta I_3)=2$, alors $A|_F=\beta\,\mathrm{Id}$ et $A$ est semblable à $\operatorname{diag}(\alpha,\beta,\beta)$ (cas $a=0$).

Sinon $\dim\operatorname{Ker}(A-\beta I_3)=1$ : choisissons $e_3\in F\setminus\operatorname{Ker}(A-\beta I_3)$ et posons $e_2=(A-\beta I_3)e_3\neq0$.

Alors $e_2\in\operatorname{Ker}(A-\beta I_3)$, la famille $(e_2,e_3)$ est une base de $F$, et dans la base $(e_1,e_2,e_3)$ la matrice de $A$ vaut

$$T = \begin{pmatrix} \alpha & 0 & 0 \\ 0 & \beta & 1 \\ 0 & 0 & \beta \end{pmatrix}$$

(cas $a=1$). Dans tous les cas, $A$ est semblable à une matrice de la forme

$$T = \begin{pmatrix} \alpha & 0 & 0 \\ 0 & \beta & a \\ 0 & 0 & \beta \end{pmatrix}$$

avec $a\in\mathbb C$ ($a=0$ ou $1$).

Écrivons $T=D+N$ avec $D=\operatorname{diag}(\alpha,\beta,\beta)$ et $N=aE_{2,3}$ (matrice nulle hors du coefficient $(2,3)$ égal à $a$). On a $DN=ND=a\beta E_{2,3}$ et $N^2=0$. Pour $n\ge1$, la formule du binôme (licite car $D$ et $N$ commutent) donne :

$$T^n = D^n + nD^{n-1}N$$

$$T^n = \begin{pmatrix} \alpha^n & 0 & 0 \\ 0 & \beta^n & na\beta^{n-1} \\ 0 & 0 & \beta^n \end{pmatrix}\qquad(n\ge 1)$$

et $T^0=I_3$. Par sommation de la série exponentielle (ou $e^{tT}=e^{tD}e^{tN}=e^{tD}(I_3+tN)$) :

$$e^{tT} = \begin{pmatrix} e^{t\alpha} & 0 & 0 \\ 0 & e^{t\beta} & ta\,e^{t\beta} \\ 0 & 0 & e^{t\beta} \end{pmatrix}$$

Puisque $A=PTP^{-1}$ avec $P$ fixe, on a $e^{tA}=Pe^{tT}P^{-1}$, et $e^{tA}\to0_3$ si et seulement si $e^{tT}\to0_3$ (normes équivalentes en dimension finie).

Or $e^{t\alpha}\to0$ ssi $\operatorname{Re}\alpha<0$ ; $e^{t\beta}\to0$ ssi $\operatorname{Re}\beta<0$.

Si $\operatorname{Re}\beta<0$, alors $ta e^{t\beta}\to0$ par croissances comparées. Lorsque $a=0$, ce terme est identiquement nul, mais la condition sur $\beta$ reste nécessaire à cause de la diagonale. La condition nécessaire et suffisante cherchée est donc

$$\boxed{\lim_{t\to+\infty}e^{tA}=0_3 \iff \operatorname{Re}\alpha<0 \text{ et } \operatorname{Re}\beta<0}$$

## Partie 4 — Comportement asymptotique : cas général (Q19–Q26)

### Q19
#### Solution
Soit $\lambda$ une valeur propre de $A$ avec $\operatorname{Re}\lambda=\alpha$, et $X\neq0$ un vecteur propre associé : $AX=\lambda X$, donc $e^{tA}X=e^{t\lambda}X$. Alors :

$$\|e^{tA}X\|_E = e^{t\operatorname{Re}\lambda}\|X\|_E = e^{t\alpha}\|X\|_E$$

Si $e^{tA}\to0_n$, alors $e^{tA}X\to0$, car $M\mapsto MX$ est linéaire et continue en dimension finie. On en déduit $e^{t\alpha}\to0$, ce qui impose $\alpha<0$ (si $\alpha\ge0$, $e^{t\alpha}\ge1$). Donc :

$$\boxed{\lim_{t\to+\infty}e^{tA}=0_n \implies \alpha<0}$$

### Q20
#### Solution
Les polynômes $(X-\lambda)^{m_\lambda}$, pour $\lambda\in\mathrm{Sp}(A)$, sont deux à deux premiers entre eux et leur produit est $\chi_A$. Par Cayley-Hamilton, $\chi_A(A)=0$, donc $\prod_{\lambda}(A-\lambda I_n)^{m_\lambda}=0$. Le lemme des noyaux donne alors :

$$\boxed{\mathbb C^n = \bigoplus_{\lambda\in\mathrm{Sp}(A)} F_\lambda}$$

où $F_\lambda=\operatorname{Ker}\bigl((A-\lambda I_n)^{m_\lambda}\bigr)$.

### Q21
#### Solution
Chaque $F_\lambda$ est stable par $u$, car $u$ commute avec $(u-\lambda\mathrm{Id}_E)^{m_\lambda}$. Soit $\mathcal B$ une base adaptée à la somme directe de Q20 et $P$ la matrice dont les colonnes sont les vecteurs de $\mathcal B$ dans la base canonique.

Dans $\mathcal B$, la matrice de $u$ est $P^{-1}AP$. Son bloc sur $F_\lambda$ s'écrit $\lambda I_{d_\lambda}+N_\lambda$, avec $d_\lambda=\dim F_\lambda$ et $N_\lambda$ la matrice de la restriction de $u-\lambda\mathrm{Id}_E$ à $F_\lambda$.

Notons $D$ et $N$ les matrices diagonales par blocs formées respectivement des $\lambda I_{d_\lambda}$ et des $N_\lambda$. On obtient les propriétés suivantes.

- $P$ est inversible ;
- $D$ est diagonale, avec $\lambda$ répété $\dim F_\lambda$ fois ;
- $N$ est nilpotente, car $N_\lambda^{m_\lambda}=0$ par définition de $F_\lambda$, donc $N^m=0$ avec $m=\max_\lambda m_\lambda\le n$ ;
- $ND=DN$, car chaque bloc $\lambda I_{d_\lambda}$ de $D$ commute avec le bloc correspondant de $N$ ;
- $P^{-1}AP=D+N$, d'où

$$\boxed{A = P(D+N)P^{-1}}$$

Enfin, la nilpotence de $N_\lambda$ donne pour chaque bloc le polynôme caractéristique $(X-\lambda)^{d_\lambda}$. Le produit de ces polynômes est $\chi_A$. Par unicité des multiplicités, $d_\lambda=m_\lambda$ pour tout $\lambda$, donc $\chi_D=\chi_A$.

### Q22
#### Solution
Puisque $D$ et $N$ commutent, Q2 donne $e^{tA}=Pe^{tD}e^{tN}P^{-1}$. Comme $N^m=0$ :

$$e^{tN} = \sum_{j=0}^{m-1}\frac{t^jN^j}{j!}$$

est une matrice polynomiale en $t$, de degré $\le m-1$. De plus $e^{tD}=\operatorname{diag}(e^{t\lambda_1},\dots,e^{t\lambda_n})$ avec $|e^{t\lambda_i}|=e^{t\operatorname{Re}\lambda_i}\le e^{t\alpha}$ pour tout $i$ et tout $t\ge0$.

Chaque coefficient $v_{ij}(t)$ de $e^{tA}$ est une combinaison linéaire finie de termes de la forme $c\,t^r e^{t\lambda_\ell}$ avec $0\le r\le m-1$ et $\operatorname{Re}\lambda_\ell\le\alpha$ ; il existe donc $C\ge0$ tel que, pour $t\ge1$ :

$$|v_{ij}(t)| \le C\,t^{m-1}e^{\alpha t}$$

$$\boxed{\exists p\in\mathbb N,\ \forall(i,j)\in[\![1,n]\!]^2,\quad v_{ij}(t)=O\bigl(t^p e^{\alpha t}\bigr)\ \text{quand } t\to+\infty}$$

(avec $p=m-1$).

### Q23
#### Solution
Réciproquement, supposons $\alpha<0$. D'après Q22, chaque coefficient $v_{ij}(t)$ vérifie $v_{ij}(t)=O(t^p e^{\alpha t})$ avec $\alpha<0$ ; l'exponentielle décroissante l'emportant sur toute puissance de $t$, $t^p e^{\alpha t}\to0$, donc $v_{ij}(t)\to0$ pour tous $i,j$. Ainsi $e^{tA}\to0$ coefficient par coefficient, donc en norme (dimension finie). La réciproque de Q19 est donc vraie :

$$\boxed{\lim_{t\to+\infty}e^{tA}=0_n \iff \alpha<0}$$

### Q24
#### Solution
Si $X=0$, alors $e^{tA}X=0\to0$. Réciproquement, supposons $e^{tA}X\to0$ et montrons $X=0$. Avec les notations de Q21, posons $Y=P^{-1}X$ et $Q(t)=e^{tN}=\sum_{j=0}^{m-1}t^jN^j/j!$ (matrice polynomiale en $t$, avec $Q(0)=I_n$). Alors :

$$w(t):=e^{tD}Q(t)Y = P^{-1}e^{tA}X \to 0$$

Dans la base où $D$ est diagonale, $w_i(t)=e^{t\lambda_i}r_i(t)$ où $r_i(t)=(Q(t)Y)_i$ est un polynôme en $t$.

Supposons que $r_i\not\equiv0$ pour un certain $i$, et choisissons un tel indice $i$ rendant $\operatorname{Re}\lambda_i$ maximal ; notons $\alpha'=\operatorname{Re}\lambda_i\ge0$ (toutes les valeurs propres ont une partie réelle positive ou nulle).

Alors $|w_i(t)|=e^{t\alpha'}|r_i(t)|$. Comme $r_i$ est un polynôme non nul, $|r_i(t)|$ est minoré par une constante strictement positive au voisinage de $+\infty$ (et tend vers $+\infty$ si $\deg r_i\ge1$).

Puisque $\alpha'\ge0$, $e^{t\alpha'}\ge1$ pour $t\ge0$, donc $|w_i(t)|$ ne tend pas vers $0$, ce qui contredit $w(t)\to0$.

Ainsi $r_i\equiv0$ pour tout $i$, c'est-à-dire $Q(t)Y=0$ pour tout $t$ ; en $t=0$, $Y=0$, donc $X=0$. Conclusion :

$$\boxed{\lim_{t\to+\infty}e^{tA}X=0 \iff X=0}$$

### Q25
#### Solution
Les polynômes $P_s$, $P_i$, $P_n$ sont deux à deux premiers entre eux (leurs ensembles de racines sont disjoints) et leur produit vaut $\chi_A$. Par Cayley-Hamilton et le lemme des noyaux :

$$\boxed{\mathbb C^n = E_s\oplus E_i\oplus E_n}$$

En appliquant le même lemme aux facteurs de chacun des trois polynômes, on obtient pour $E_s$, $E_i$ et $E_n$ les sommes directes des $F_\lambda$ correspondant respectivement à $\operatorname{Re}\lambda<0$, $\operatorname{Re}\lambda>0$ et $\operatorname{Re}\lambda=0$. Si l'un des produits est vide, il vaut $1$ et le noyau correspondant se réduit à $\{0\}$.

Montrons que $E_s=\{X\in E : \lim_{t\to+\infty}e^{tA}X=0\}$.

($\subset$) Si $X\in E_s$, alors $X=\sum_{\operatorname{Re}\lambda<0}X_\lambda$ avec $X_\lambda\in F_\lambda$. Sur $F_\lambda$, $(A-\lambda I_n)^{m_\lambda}=0$, donc $e^{t(A-\lambda I_n)}X_\lambda=\sum_{j=0}^{m_\lambda-1}\frac{t^j}{j!}(A-\lambda I_n)^jX_\lambda$ est un polynôme en $t$ de degré $\le m_\lambda-1$. Par conséquent :

$$e^{tA}X = \sum_{\operatorname{Re}\lambda<0} e^{t\lambda}\,e^{t(A-\lambda I_n)}X_\lambda$$

et chaque terme tend vers $0$ quand $t\to+\infty$ car $\operatorname{Re}\lambda<0$. Donc $e^{tA}X\to0$.

($\supset$) Supposons $e^{tA}X\to0$. Reprenons les notations de Q24. Alors $w(t)=P^{-1}e^{tA}X\to0$.

Si $\operatorname{Re}\lambda_i>0$ et $r_i\not\equiv0$, alors $|w_i(t)|=e^{t\operatorname{Re}\lambda_i}|r_i(t)|\to+\infty$, contradiction.

Si $\operatorname{Re}\lambda_i=0$ et $r_i\not\equiv0$, alors $|w_i(t)|=|r_i(t)|$ ne tend pas vers $0$, contradiction.

Donc $r_i\equiv0$ dès que $\operatorname{Re}\lambda_i\ge0$. Comme $Q(0)=I_n$, on a alors $Y_i=r_i(0)=0$ pour ces indices. Ainsi $X=PY$ est combinaison des colonnes de $P$ associées aux valeurs propres de partie réelle strictement négative, donc $X\in E_s$. D'où

$$\boxed{E_s = \Bigl\{X\in\mathbb C^n : \lim_{t\to+\infty}e^{tA}X=0\Bigr\}}$$

### Q26
#### Solution
($\subset$) Si $X\in E_n$, alors $X=\sum_{\operatorname{Re}\lambda=0}X_\lambda$ avec $X_\lambda\in F_\lambda$, et comme en Q25 :

$$e^{tA}X = \sum_{\operatorname{Re}\lambda=0} e^{t\lambda}\,e^{t(A-\lambda I_n)}X_\lambda$$

avec $|e^{t\lambda}|=1$ (car $\operatorname{Re}\lambda=0$) et $e^{t(A-\lambda I_n)}X_\lambda$ polynomiale en $t$ de degré $\le m_\lambda-1$. On peut donc prendre $p=n-1$ et sommer les normes des coefficients de ces polynômes vectoriels pour obtenir, en ajoutant $1$ à cette somme, une constante $C>0$ telle que

$$\|e^{tA}X\|_E \le C(1+|t|)^p \qquad \forall t\in\mathbb R$$

($\supset$) Supposons que $\|e^{tA}X\|_E\le C(1+|t|)^p$ pour tout $t\in\mathbb R$, avec $C>0$ et $p\in\mathbb N$. Chaque application $Z\mapsto(P^{-1}Z)_i$ est linéaire continue. Ainsi, pour $w(t)=P^{-1}e^{tA}X$, il existe $C_i>0$ tel que $|w_i(t)|\le C_i(1+|t|)^p$.

Si $\operatorname{Re}\lambda_i\ne0$ et $r_i\not\equiv0$, faisons tendre $t$ vers $+\infty$ pour $\operatorname{Re}\lambda_i>0$ ou vers $-\infty$ pour $\operatorname{Re}\lambda_i<0$.

Dans les deux cas, $|r_i(t)|$ est minoré par une constante strictement positive pour $|t|$ assez grand. Par croissances comparées,

$$\frac{|w_i(t)|}{(1+|t|)^p}=\frac{e^{t\operatorname{Re}\lambda_i}|r_i(t)|}{(1+|t|)^p}\longrightarrow+\infty,$$

ce qui contredit la borne $C_i$. Ainsi $Y_i=r_i(0)=0$ dès que $\operatorname{Re}\lambda_i\ne0$. Le vecteur $X=PY$ est donc combinaison des seules colonnes de $P$ associées aux valeurs propres de partie réelle nulle, d'où $X\in E_n$. Ainsi

$$\boxed{E_n = \Bigl\{X\in\mathbb C^n : \exists C>0,\ \exists p\in\mathbb N,\ \forall t\in\mathbb R,\ \|e^{tA}X\|_E\le C(1+|t|)^p\Bigr\}}$$

## Bilan

- **Partie 1** : $A$ commute avec $e^B$ dès que $[A,B]=0$ (passage à la limite sur les sommes partielles) ; si $[A,B]=0$, $e^{t(A+B)}=e^{tA}e^{tB}$ par unicité du problème de Cauchy $X'=AX$, $X(0)=I_n$ (Q2), et la réciproque se lit sur la dérivée seconde en $0$ (Q3) ; $\|e^A\|\le e^{\|A\|}$ (Q4) ; $\det e^A=e^{\operatorname{tr}A}$ par trigonalisation sur $\mathbb C$ (Q5).
- **Partie 2 (Trotter-Kato)** : DL à l'ordre 2 des exponentielles (reste $O(\|M\|^3)$) donnant $X_k-Y_k=\frac{AB-BA}{2k^2}+O(k^{-3})=O(k^{-2})$ (Q7) ; identité télescopique $X^k-Y^k=\sum X^i(X-Y)Y^{k-1-i}$ et majoration $k\cdot O(k^{-2})\to0$ (Q8), d'où $\lim(e^{A/k}e^{B/k})^k=e^{A+B}$ pour $A,B$ quelconques.
- **Partie 3** : $A_{SL_n(\mathbb R)}$ = matrices de trace nulle (Q9), $A_{O_n(\mathbb R)}$ = matrices antisymétriques (Q10, dérivation en $0$ + Q2) ; $A_G$ est un sous-espace vectoriel (Trotter-Kato + fermeture de $G$, Q11) et stable par le crochet de Lie (quotient de différences + fermeture, Q12–Q13) ; $A_G\subset T_{I_n}(G)$ (Q14, courbe $\gamma(t)=e^{tM}$) ; $d\det_{I_n}=\operatorname{tr}$ (Q15–Q16) ; égalité $T_{I_n}(G)=A_G$ pour $SL_n$ et $O_n$ (Q17).
- **Partie 4** : exemple $3\times3$ — $A$ semblable à $T=\begin{pmatrix}\alpha&0&0\\0&\beta&a\\0&0&\beta\end{pmatrix}$, $T^n$ et $e^{tT}$ calculés via $T=D+N$ avec $N^2=0$ et $DN=ND$, et $e^{tA}\to0_3$ ssi $\operatorname{Re}\alpha<0$ et $\operatorname{Re}\beta<0$ (Q18) ; cas général : $e^{tA}\to0_n\iff\alpha<0$ (Q19 via un vecteur propre, Q23 via Q22) ; décomposition de Dunford $A=P(D+N)P^{-1}$ avec $D$ diagonale, $N$ nilpotente, $ND=DN$, $\chi_A=\chi_D$ (Q20–Q21) ; coefficients de $e^{tA}$ en $O(t^p e^{\alpha t})$ (Q22) ; si toutes les $\operatorname{Re}\lambda\ge0$, $e^{tA}X\to0\iff X=0$ (Q24) ; décomposition $E=E_s\oplus E_i\oplus E_n$ (Q25) avec $E_s=\{X:e^{tA}X\to0\}$ et $E_n=\{X\in E:\exists C>0,\ \exists p\in\mathbb N,\ \forall t\in\mathbb R,\ \|e^{tA}X\|_E\le C(1+|t|)^p\}$ (Q26).
- **Méthodes transversales** : lemme des noyaux, passage à la limite + fermeture, unicité de Cauchy, DL matriciels, identité télescopique, raisonnement composante par composante sur une base propre généralisée.
