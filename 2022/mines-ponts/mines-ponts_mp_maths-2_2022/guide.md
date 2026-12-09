# Mines-Ponts MP — Maths 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Mathématiques II du concours Mines-Ponts, filière MP, session 2022 (durée 4 h, calculatrice et tout dispositif électronique interdits). Le sujet, intitulé « Autour des exponentielles de matrices », comporte **26 questions en quatre parties** :

- **Partie 1 — Questions préliminaires (Q1–Q5)** : propriétés de base de l'exponentielle matricielle — commutation (Q1–Q3), norme subordonnée (Q4), déterminant (Q5) ;
- **Partie 2 — Formule de Trotter-Kato (Q6–Q8)** : la limite $\lim_{k\to+\infty}(e^{A/k}e^{B/k})^k=e^{A+B}$ pour $A,B$ quelconques, par développement limité et télescopage ;
- **Partie 3 — Vers les algèbres de Lie (Q9–Q17)** : algèbres de Lie de $SL_n(\mathbb R)$ et $O_n(\mathbb R)$, stabilité par le crochet de Lie, espace tangent en $I_n$, différentielle du déterminant ;
- **Partie 4 — Comportement asymptotique (Q18–Q26)** : exemple en dimension 3 (Q18), puis cas général — condition $\alpha=\max\operatorname{Re}\lambda<0$ pour $e^{tA}\to0$, décomposition de Dunford, croissance $O(t^p e^{\alpha t})$ des coefficients de $e^{tA}$, décomposition stable/instable/neutre $E_s\oplus E_i\oplus E_n$.

**Notions mobilisées et difficulté** : exponentielle matricielle et équations différentielles linéaires $X'=AX$, normes subordonnées, lemme des noyaux, polynômes d'endomorphismes, nilpotence, développements limités, continuité/dérivabilité à valeurs matricielles, groupes $SL_n(\mathbb R)$ et $O_n(\mathbb R)$. La partie 1 est très abordable (Q1–Q5 tombent presque seules) ; la partie 2 demande un DL matriciel soigné (Q7) puis un télescopage (Q8) ; la partie 3 enchaîne des arguments de fermeture et de dérivation en $0$ ; la partie 4 est indépendante des parties 2 et 3 et mobilise la décomposition de Dunford. **Gestion du temps** : commencer par Q1–Q6, Q9–Q10, Q14–Q16, Q18–Q20 qui sont rapides, puis Q7–Q8, Q11–Q13, Q21–Q26. Le texte source est intégral (aucune figure illisible).

## Partie 1 — Questions préliminaires

Cette partie établit les propriétés de base de l'exponentielle : commutation, croissance de la norme, déterminant. **Rappel de cours** : $e^M=\sum_{k\ge0}M^k/k!$ converge toujours dans $M_n(K)$ (car $\|M^k/k!\|\le\|M\|^k/k!$), $t\mapsto e^{tA}$ est $C^1$ et $(e^{tA})'=Ae^{tA}=e^{tA}A$ ; une norme subordonnée vérifie $\|I_n\|=1$ et $\|AB\|\le\|A\|\|B\|$ ; l'unicité de la solution d'un problème de Cauchy linéaire $X'=AX$, $X(0)=X_0$ (Cauchy-Lipschitz) est un résultat du cours.

### Q1
> [!INDICATION]
> Voir $e^B$ comme limite de ses sommes partielles : montrer d'abord que $A$ commute avec chaque puissance $B^k$.

> [!INDICATION]
> La convergence de la série se contrôle avec (N1) et (N2) ; conclure en passant à la limite dans la commutation avec les sommes partielles.

#### Solution
Montrons par récurrence que $A B^k = B^k A$ pour tout $k\ge 0$ : c'est vrai pour $k=0$ car $B^0=I_n$ ; si $A B^k=B^k A$, alors $A B^{k+1}=B^kAB=B^{k+1}A$. Ainsi $A$ commute avec chaque somme partielle $S_m=\sum_{k=0}^m B^k/k!$. La série converge dans l'espace de dimension finie $M_n(K)$ car $\|B^k/k!\|\le\|B\|^k/k!$. En passant à la limite dans $AS_m=S_mA$ :

$$\boxed{A\,e^B=e^B A}$$

> [!METHODE]
> Dès qu'une matrice est définie par une série (exponentielle, ou plus tard cosinus/sinus), penser « commutation avec les sommes partielles, puis passage à la limite » — la linéarité et la continuité font le reste.

### Q2
> [!INDICATION]
> Dériver $g(t)=e^{t(A+B)}e^{-tB}$ ; pour faire sortir $A$, il faut que $e^{t(A+B)}$ commute avec $B$ — penser à Q1 appliqué au couple $(A+B,\,B)$.

> [!INDICATION]
> Reconnaître que $g$ et $f_A$ résolvent le même problème de Cauchy $X'=AX$, $X(0)=I_n$, puis conclure par l'unicité de la solution.

#### Solution
Puisque $A$ et $B$ commutent, $A+B$ commute avec $B$ ; d'après Q1, $e^{t(A+B)}$ commute avec $B$, donc avec $e^{-tB}$. La fonction $g$ est $C^1$ et :

$$g'(t)=(A+B)e^{t(A+B)}e^{-tB}-e^{t(A+B)}Be^{-tB}$$

$$g'(t)=(A+B)g(t)-Bg(t)=Ag(t)$$

avec $g(0)=I_n$. Comme $f_A'(t)=Af_A(t)$ et $f_A(0)=I_n$, $g$ et $f_A$ sont solutions du même problème de Cauchy $X'=AX$, $X(0)=I_n$, qui admet une unique solution. D'où $g=f_A$, et en multipliant à droite par $e^{tB}$ :

$$\boxed{\forall t\in\mathbb R,\quad e^{t(A+B)}=e^{tA}e^{tB}}$$

> [!PIEGE]
> Ne pas dériver $g$ « bêtement » sans justifier la commutation : le terme $e^{t(A+B)}Be^{-tB}$ ne se simplifie en $Bg(t)$ que parce que $e^{t(A+B)}$ commute avec $B$.

### Q3
> [!INDICATION]
> Dériver deux fois l'égalité (1) par rapport à $t$ et évaluer en $t=0$.

> [!INDICATION]
> Pour la dérivée seconde d'un produit $h=fg$, utiliser $h''=f''g+2f'g'+fg''$ ; évaluer chaque dérivée de $e^{tA}$ en $0$.

#### Solution
Supposons (1) vraie pour tout $t$. À gauche, $\frac{d^2}{dt^2}e^{t(A+B)}|_{t=0}=(A+B)^2$. À droite, avec $h(t)=e^{tA}e^{tB}$, $h''(0)=A^2+2AB+B^2$ (car $f'(0)g'(0)=AB$). L'égalité des dérivées secondes en $0$ donne $(A+B)^2=A^2+2AB+B^2$, soit :

$$\boxed{AB=BA}$$

> [!METHODE]
> Pour obtenir une relation algébrique entre matrices à partir d'une égalité fonctionnelle en $t$, dériver et évaluer en $0$ : c'est la dérivée $k$-ième en $0$ qui fait apparaître les termes de degré $k$.

### Q4
> [!INDICATION]
> Majorer la norme de la série terme à terme : utiliser l'inégalité triangulaire, (N2) (par récurrence) et (N1).

#### Solution
$\|e^A\|=\|\sum_{k\ge0}A^k/k!\|\le\sum_{k\ge0}\|A\|^k/k!$, car $\|A^k\|\le\|A\|^k$ par récurrence sur (N2) avec (N1). D'où :

$$\boxed{\|e^A\|\le e^{\|A\|}}$$

### Q5
> [!INDICATION]
> Sur $\mathbb C$, trigonaliser $A$ : que vaut $e^T$ lorsque $T$ est triangulaire supérieure ? Que valent $\det e^T$ et la somme des valeurs propres ?

> [!INDICATION]
> Pour $K=\mathbb R$, plonger $M_n(\mathbb R)$ dans $M_n(\mathbb C)$ : déterminant et trace sont inchangés.

#### Solution
Si $K=\mathbb C$, écrivons $A=PTP^{-1}$ avec $T$ triangulaire supérieure de diagonale $(\lambda_1,\dots,\lambda_n)$. Alors $e^A=Pe^TP^{-1}$ et $e^T$ est triangulaire supérieure de diagonale $(e^{\lambda_i})$ (les puissances de $T$ sont triangulaires supérieures de diagonale $(\lambda_i^k)$, passer à la limite). Donc :

$$\det e^A=\det e^T=\prod_{i=1}^n e^{\lambda_i}$$

$$\det e^A=e^{\sum_i\lambda_i}=e^{\operatorname{tr}A}$$

car $\sum_i\lambda_i=\operatorname{tr}A$. Si $K=\mathbb R$, le plongement dans $M_n(\mathbb C)$ donne le même résultat. D'où :

$$\boxed{\det e^A=e^{\operatorname{tr}A}}$$

> [!METHODE]
> Sur $\mathbb C$, toute matrice est trigonalisable : pour calculer $\det e^A$ ou les puissances de $e^A$, commencer par trigonaliser. Sur $\mathbb R$, passer dans $\mathbb C$ (det et tr sont réels et inchangés).

#### Compléments de cours — Partie 1

**Exponentielle matricielle.** La série $e^M=\sum M^k/k!$ converge dans $M_n(K)$ muni de n'importe quelle norme (dimension finie) ; $t\mapsto e^{tA}$ est $C^1$ (et même $C^\infty$), de dérivée $Ae^{tA}=e^{tA}A$. Si $A=PBP^{-1}$, alors $e^A=Pe^BP^{-1}$ (admis dans l'énoncé). L'unicité de la solution de $X'=AX$, $X(0)=X_0$ (Cauchy-Lipschitz) est l'outil qui fait de Q2 une démonstration « en une ligne » une fois le Cauchy commun reconnu.

**Normes subordonnées.** Une norme d'algèbre sur $M_n(K)$ vérifiant $\|I_n\|=1$ et $\|AB\|\le\|A\|\|B\|$ majore terme à terme les séries matricielles : c'est le ressort de Q4 et de la convergence des DL de la partie 2.

## Partie 2 — Formule de Trotter-Kato

Cette partie prouve que la formule $e^{A+B}=e^Ae^B$ reste vraie « à la limite » quand $A$ et $B$ ne commutent pas : $\lim_{k\to+\infty}(e^{A/k}e^{B/k})^k=e^{A+B}$. **Rappel de cours** : pour $M$ fixé, $e^M=I_n+M+\frac{M^2}{2}+R(M)$ avec $\|R(M)\|\le\frac{\|M\|^3}{6}e^{\|M\|}$ (reste de série, sommable) — c'est le DL matriciel à l'ordre 2, valable pour n'importe quelle norme d'algèbre. L'identité $X^k-Y^k=\sum_{i=0}^{k-1}X^i(X-Y)Y^{k-1-i}$ se vérifie en développant (télescopage).

### Q6
> [!INDICATION]
> Appliquer (N2) à $X_k=e^{A/k}e^{B/k}$, puis Q4 à chaque facteur.

> [!INDICATION]
> Pour $Y_k$, utiliser Q4 sur $A+B$, puis l'inégalité triangulaire de la norme.

#### Solution
$$\|X_k\|\le\|e^{A/k}\|\,\|e^{B/k}\|\le e^{\|A\|/k}e^{\|B\|/k}$$

$$\boxed{\forall k\in\mathbb N^*,\quad \|X_k\|\le\exp\Bigl(\frac{\|A\|+\|B\|}{k}\Bigr)}$$

$$\|Y_k\|=\|e^{(A+B)/k}\|\le e^{\|A+B\|/k}\le\exp\Bigl(\frac{\|A\|+\|B\|}{k}\Bigr)$$

### Q7
> [!INDICATION]
> Écrire le DL à l'ordre 2 de $e^{A/k}$, $e^{B/k}$ et $e^{(A+B)/k}$ ; le reste est en $O(k^{-3})$ car $\|A/k\|^3=O(k^{-3})$.

> [!INDICATION]
> Développer le produit des deux premiers DL et faire la différence avec le troisième : le terme en $1/k$ s'élimine, et le terme en $1/k^2$ fait apparaître $AB-BA$.

#### Solution
Avec $e^M=I_n+M+\frac{M^2}{2}+R(M)$, $\|R(M)\|\le\frac{\|M\|^3}{6}e^{\|M\|}$, appliqué à $M=A/k$, $B/k$, $(A+B)/k$ :

$$e^{A/k}e^{B/k}=I_n+\frac{A+B}{k}+\frac{1}{k^2}\Bigl(\frac{A^2}{2}+AB+\frac{B^2}{2}\Bigr)+O(k^{-3})$$

$$e^{(A+B)/k}=I_n+\frac{A+B}{k}+\frac{(A+B)^2}{2k^2}+O(k^{-3})$$

$$X_k-Y_k=\frac{AB-BA}{2k^2}+O(k^{-3})$$

$$\boxed{X_k-Y_k=O(k^{-2})\quad(k\to+\infty)}$$

> [!PIEGE]
> L'erreur classique est de croire $X_k-Y_k=O(k^{-3})$ « parce que le terme en $1/k$ disparaît » : le terme en $1/k^2$ ne disparaît que si $[A,B]=0$ ; en général il vaut $\frac{AB-BA}{2k^2}$, d'où seulement un $O(k^{-2})$ — suffisant pour la suite.

### Q8
> [!INDICATION]
> Vérifier l'identité en développant $X^i(X-Y)Y^{k-1-i}=X^{i+1}Y^{k-1-i}-X^iY^{k-i}$ : la somme télescope.

> [!INDICATION]
> Majorer chaque terme avec Q6 (normes de $X_k$, $Y_k$ bornées par $e^{\|A\|+\|B\|}$) et Q7 ($\|X_k-Y_k\|=O(k^{-2})$) ; il y a $k$ termes, donc un $O(1/k)$.

#### Solution
L'identité télescopique donne :

$$X_k^k-Y_k^k=\sum_{i=0}^{k-1}X_k^i(X_k-Y_k)Y_k^{k-1-i}$$

D'après Q6, $\|X_k\|,\|Y_k\|\le e^{(\|A\|+\|B\|)/k}$, donc pour $k\ge1$ ces normes sont $\le e^{\|A\|+\|B\|}$ ; d'après Q7, $\|X_k-Y_k\|\le C/k^2$. Alors :

$$\|X_k^k-Y_k^k\|\le k\,e^{(\|A\|+\|B\|)(k-1)/k}\frac{C}{k^2}=O(k^{-1})\to0$$

Or $Y_k^k=(e^{(A+B)/k})^k=e^{A+B}$ (Q2, cas commutant, appliqué par récurrence). Donc $X_k^k\to e^{A+B}$ :

$$\boxed{\lim_{k\to+\infty}\Bigl(e^{A/k}e^{B/k}\Bigr)^k=e^{A+B}}$$

> [!METHODE]
> Formule de Trotter-Kato, à retenir : $\lim_{k\to+\infty}(e^{A/k}e^{B/k})^k=e^{A+B}$ pour $A,B$ quelconques — c'est le substitut de $e^{A+B}=e^Ae^B$ quand $[A,B]\neq0$. Elle sert notamment en Q11.

#### Compléments de cours — Partie 2

**Développement limité matriciel.** Pour $M\to0$ dans $M_n(K)$ : $e^M=I_n+M+\frac{M^2}{2}+O(\|M\|^3)$, le reste étant contrôlé par (N1)-(N2). Plus généralement, si $M_k=O(1/k)$, alors $e^{M_k}=I_n+M_k+\frac{M_k^2}{2}+O(k^{-3})$ : seuls les deux premiers termes du DL contribuent à la limite de produits du type $(e^{M_k})^k$.

**Télescopage.** Pour des matrices (ou des endomorphismes) $X,Y$ : $X^k-Y^k=\sum_{i=0}^{k-1}X^i(X-Y)Y^{k-1-i}$. Associée à des bornes de normes, elle transforme une différence de puissances en une somme de $k$ termes contrôlables — le cœur de la démonstration de Trotter-Kato.

## Partie 3 — Vers les algèbres de Lie

Cette partie identifie l'algèbre de Lie de $SL_n(\mathbb R)$ (matrices de trace nulle) et celle de $O_n(\mathbb R)$ (matrices antisymétriques), puis montre que pour tout sous-groupe fermé $G$ de $GL_n(\mathbb R)$, $A_G$ est un sous-espace vectoriel stable par le crochet de Lie, et que $A_G\subset T_{I_n}(G)$ avec égalité pour $SL_n$ et $O_n$. **Rappel de cours** : $e^{tM}$ est $C^1$ en $t$ et $(e^{tM})'|_{t=0}=M$ ; la transposée d'une série est la série des transposées ; le déterminant est différentiable (polynomial) ; tout sous-espace vectoriel d'un espace de dimension finie est fermé ; la dérivée en $0$ d'un produit matriciel suit la règle de Leibniz.

### Q9
> [!INDICATION]
> Traduire « $e^{tM}\in SL_n(\mathbb R)$ » avec la définition du déterminant du groupe, puis utiliser Q5.

#### Solution
$M\in A_{SL_n(\mathbb R)}$ ssi $\forall t$, $\det e^{tM}=1$, c'est-à-dire (Q5) $e^{t\operatorname{tr}M}=1$ pour tout $t$. Cette condition équivaut à $\operatorname{tr}M=0$ (dériver en $0$). Donc :

$$\boxed{A_{SL_n(\mathbb R)}=\{M\in M_n(\mathbb R):\operatorname{tr}M=0\}}$$

### Q10
> [!INDICATION]
> Écrire la condition $e^{tM}\in O_n(\mathbb R)$ sous la forme $(e^{tM})^{\top}e^{tM}=I_n$, la dériver en $t=0$ pour la nécessité.

> [!INDICATION]
> Pour la réciproque : si $M^{\top}=-M$, alors $M$ et $M^{\top}$ commutent — conclure avec Q2.

#### Solution
$M\in A_{O_n(\mathbb R)}$ ssi $\forall t$, $e^{tM^{\top}}e^{tM}=I_n$. En dérivant en $t=0$ : $M^{\top}+M=0$. Réciproquement, si $M^{\top}=-M$, alors $M$ commute avec $M^{\top}$, donc par Q2 :

$$e^{tM^{\top}}e^{tM}=e^{t(M^{\top}+M)}=I_n$$

pour tout $t$. Donc :

$$\boxed{A_{O_n(\mathbb R)}=A_n(\mathbb R)=\{M\in M_n(\mathbb R):M^{\top}=-M\}}$$

### Q11
> [!INDICATION]
> La stabilité par multiplication scalaire est immédiate. Pour $A+B$, appliquer la formule de Trotter-Kato (Q8) à $tA$ et $tB$ : la limite d'éléments de $G$ est dans $G$ car $G$ est fermé, et les produits intermédiaires sont dans $G$ car $G$ est un groupe.

#### Solution
Soient $A,B\in A_G$, $\lambda\in\mathbb R$. On a $e^{t(\lambda A)}=e^{(\lambda t)A}\in G$, donc $\lambda A\in A_G$. Par Q8 appliquée à $tA$, $tB$ :

$$e^{t(A+B)}=\lim_{k\to+\infty}\Bigl(e^{tA/k}e^{tB/k}\Bigr)^k$$

Chaque facteur $e^{tA/k}$, $e^{tB/k}$ est dans $G$, donc chaque produit $\bigl(e^{tA/k}e^{tB/k}\bigr)^k$ est dans $G$ (groupe) ; la limite est dans $G$ (fermé). Donc $A+B\in A_G$ : **$A_G$ est un sous-espace vectoriel de $M_n(\mathbb R)$**.

> [!METHODE]
> « Groupe + fermé + limite » : pour montrer qu'une limite de matrices reste dans un sous-groupe fermé $G$ de $GL_n$, on écrit chaque terme de la suite comme produit d'éléments de $G$ (possible car $G$ est un groupe) — c'est exactement ce que fait Trotter-Kato ici.

### Q12
> [!INDICATION]
> Remarquer que $u(t)=e^{tA}Be^{-tA}$ est semblable à $B$ via $P=e^{tA}\in G\subset GL_n(\mathbb R)$ ; utiliser la propriété de similitude de l'exponentielle pour calculer $e^{su(t)}$.

#### Solution
Avec $P=e^{tA}\in G$, $u(t)=PBP^{-1}$, donc pour tout $s$ :

$$e^{s\,u(t)}=P e^{sB}P^{-1}=e^{tA}e^{sB}e^{-tA}$$

Or $e^{tA}\in G$ et $e^{sB}\in G$, donc par stabilité de groupe $e^{su(t)}\in G$ pour tout $s$ : ainsi $u(t)\in A_G$ pour tout $t$.

### Q13
> [!INDICATION]
> Dériver $u$ en $0$ pour faire apparaître le crochet. Pour conclure que la limite du taux d'accroissement est dans $A_G$, penser au quotient $\frac{u(t)-u(0)}{t}$, qui est dans $A_G$ (sous-espace, Q11), et à la fermeture de $A_G$.

#### Solution
D'après Q12, $u(t)\in A_G$ pour tout $t$ et $u(0)=B$. Pour $t\neq0$, $\frac{u(t)-B}{t}\in A_G$ (sous-espace vectoriel). Comme $A_G$ est un sous-espace d'un espace de dimension finie, il est fermé ; à la limite $t\to0$ :

$$u'(0)=\lim_{t\to0}\frac{u(t)-B}{t}\in A_G$$

et $u'(0)=AB-BA=[A,B]$. Donc $A_G$ est stable par le crochet de Lie :

$$\boxed{\forall A,B\in A_G,\quad [A,B]\in A_G}$$

> [!PIEGE]
> Ne pas chercher à écrire $e^{t[A,B]}$ directement comme produit d'éléments de $G$ : c'est le passage à la limite sur le quotient de différences (taux d'accroissement) qui produit le crochet, pas une exponentielle de produit.

### Q14
> [!INDICATION]
> La définition de $A_G$ fournit directement une courbe : laquelle ?

#### Solution
Si $M\in A_G$, posons $\gamma(t)=e^{tM}$ sur $]-\varepsilon,\varepsilon[$. Alors $\gamma$ est à valeurs dans $G$, $\gamma(0)=I_n$, $\gamma$ est dérivable et $\gamma'(0)=M$. Donc $M\in T_{I_n}(G)$ :

$$\boxed{A_G\subset T_{I_n}(G)}$$

### Q15
> [!INDICATION]
> Utiliser la multilinéarité du déterminant par rapport aux colonnes pour développer $\det(I_n+tM)$ en puissances de $t$ : quels sont les termes de degré 0, 1, $\ge2$ ?

#### Solution
Par multilinéarité, $\det(I_n+tM)$ est un polynôme en $t$ ; le terme constant est $\det I_n=1$, le terme de degré $1$ est $\sum_j M_{jj}=\operatorname{tr}M$, le reste est $O(t^2)$. Donc :

$$\delta_M(t)=1+t\operatorname{tr}M+o(t)$$

$$\boxed{\delta_M'(0)=\operatorname{tr}M}$$

### Q16
> [!INDICATION]
> La différentielle de $\det$ en $I_n$ appliquée à $H$ est la limite du quotient $\frac{\det(I_n+tH)-1}{t}$ — reconnaître Q15.

#### Solution
$\det$ est différentiable (polynomiale), et par définition :

$$d\det_{I_n}(H)=\lim_{t\to0}\frac{\det(I_n+tH)-1}{t}=\delta_H'(0)=\operatorname{tr}H$$

$$\boxed{d\det_{I_n}=\operatorname{tr}}$$

> [!METHODE]
> « La différentielle du déterminant en l'identité est la trace » : résultat classique, à rapprocher du DL $\det(I_n+tH)=1+t\operatorname{tr}H+o(t)$.

### Q17
> [!INDICATION]
> Pour $SL_n$ : si $\gamma$ est une courbe de $SL_n$ avec $\gamma(0)=I_n$, $\gamma'(0)=M$, composer avec $\det$ et dériver en $0$ (Q16 donne $\operatorname{tr}M=0$).

> [!INDICATION]
> Pour $O_n$ : dériver en $0$ l'égalité $\gamma(t)^{\top}\gamma(t)=I_n$ (règle de Leibniz) pour obtenir $M^{\top}+M=0$.

#### Solution
L'inclusion $A_G\subset T_{I_n}(G)$ vient de Q14. Si $M\in T_{I_n}(SL_n)$, avec $\gamma$ comme dans la définition, $\det\circ\gamma\equiv1$, donc en dérivant en $0$ : $\operatorname{tr}M=d\det_{I_n}(M)=0$, d'où $M\in A_{SL_n}$ (Q9). Si $M\in T_{I_n}(O_n)$, dériver $\gamma(t)^{\top}\gamma(t)=I_n$ en $0$ : $M^{\top}+M=0$, d'où $M\in A_n(\mathbb R)=A_{O_n}$ (Q10). D'où :

$$\boxed{T_{I_n}(SL_n(\mathbb R))=A_{SL_n(\mathbb R)}}$$

$$\boxed{T_{I_n}(O_n(\mathbb R))=A_n(\mathbb R)}$$

#### Compléments de cours — Partie 3

**Algèbre de Lie d'un sous-groupe fermé.** Pour $G$ sous-groupe fermé de $GL_n(\mathbb R)$, $A_G=\{M:\forall t,\,e^{tM}\in G\}$ est un sous-espace vectoriel stable par crochet de Lie : la stabilité par somme passe par Trotter-Kato (Q11), celle par crochet par le taux d'accroissement de la conjugaison $e^{tA}Be^{-tA}$ (Q12–Q13). C'est la version matricielle du théorème « l'algèbre de Lie d'un groupe de Lie est stable par crochet ».

**Espace tangent en l'identité.** $T_{I_n}(G)$ est l'ensemble des dérivées en $0$ de courbes tracées dans $G$ ; on a toujours $A_G\subset T_{I_n}(G)$ (la courbe exponentielle $\gamma(t)=e^{tM}$ fait partie de $G$). L'égalité pour $SL_n$ et $O_n$ se lit en dérivant en $0$ les équations définissant le groupe, grâce à $d\det_{I_n}=\operatorname{tr}$.

**Différentielle du déterminant.** $\det$ est polynomiale en les coefficients, donc différentiable ; son DL en $I_n$ est $\det(I_n+H)=1+\operatorname{tr}H+o(\|H\|)$, d'où $d\det_{I_n}=\operatorname{tr}$.

## Partie 4 — Comportement asymptotique : étude d'un exemple (Q18)

Cette partie étudie la limite de $e^{tA}$ quand $t\to+\infty$. En dimension 3 avec une valeur propre simple $\alpha$ et une double $\beta$, on réduit $A$, on calcule $T^n$ et $e^{tT}$, et on lit la condition de convergence vers $0$. **Rappel de cours** : lemme des noyaux (si $P,Q$ premiers entre eux et $PQ(A)=0$, alors $\ker P(A)\oplus\ker Q(A)=E$) ; si $T=D+N$ avec $D$ diagonale, $N$ nilpotente et $DN=ND$, alors $T^n=\sum_j\binom{n}{j}D^{n-j}N^j$ (binôme) et $e^{tT}=e^{tD}e^{tN}$.

### Q18
> [!INDICATION]
> Écrire $\chi_A=(X-\alpha)(X-\beta)^2$, appliquer Cayley-Hamilton et le lemme des noyaux à $(X-\alpha)$ et $(X-\beta)^2$ ; discuter selon la dimension du sous-espace propre de $\beta$ (1 ou 2).

> [!INDICATION]
> Pour $T^n$ et $e^{tT}$ : écrire $T=D+N$ avec $N=aE_{2,3}$, vérifier $N^2=0$ et $DN=ND$, puis utiliser le binôme. La condition sur $\alpha,\beta$ se lit sur les trois coefficients diagonaux/hors diagonale de $e^{tT}$.

#### Solution
Par Cayley-Hamilton, $(A-\alpha I_3)(A-\beta I_3)^2=0$, et le lemme des noyaux donne :

$$\mathbb C^3=\operatorname{Ker}(A-\alpha I_3)\oplus\operatorname{Ker}(A-\beta I_3)^2$$

avec $\dim\operatorname{Ker}(A-\alpha I_3)=1$ ($\alpha$ simple). Soit $e_1$ vecteur propre pour $\alpha$, et $F=\operatorname{Ker}(A-\beta I_3)^2$ (dimension 2, stable). Si $\dim\operatorname{Ker}(A-\beta I_3)=2$, $A$ est diagonalisable et semblable à $\operatorname{diag}(\alpha,\beta,\beta)$ ($a=0$). Sinon, prenons $e_3\in F\setminus\operatorname{Ker}(A-\beta I_3)$ et $e_2=(A-\beta I_3)e_3\in\operatorname{Ker}(A-\beta I_3)\setminus\{0\}$ ; dans la base $(e_1,e_2,e_3)$, la matrice de $A$ est

$$T=\begin{pmatrix}\alpha&0&0\\0&\beta&1\\0&0&\beta\end{pmatrix}$$

($a=1$). Dans tous les cas, $A$ est semblable à

$$T=\begin{pmatrix}\alpha&0&0\\0&\beta&a\\0&0&\beta\end{pmatrix}$$

Écrivons $T=D+N$, $D=\operatorname{diag}(\alpha,\beta,\beta)$, $N=aE_{2,3}$. On a $DN=ND=a\beta E_{2,3}$ et $N^2=0$. Pour $n\ge1$ :

$$T^n=D^n+nD^{n-1}N$$

$$T^n=\begin{pmatrix}\alpha^n&0&0\\0&\beta^n&na\beta^{n-1}\\0&0&\beta^n\end{pmatrix}\qquad(n\ge1)$$

et $T^0=I_3$. Par sommation de la série (ou $e^{tT}=e^{tD}(I_3+tN)$) :

$$e^{tT}=\begin{pmatrix}e^{t\alpha}&0&0\\0&e^{t\beta}&ta\,e^{t\beta}\\0&0&e^{t\beta}\end{pmatrix}$$

Comme $e^{tA}=Pe^{tT}P^{-1}$ avec $P$ fixe, $e^{tA}\to0_3$ ssi $e^{tT}\to0_3$. La lecture des coefficients donne : $e^{t\alpha}\to0$ ssi $\operatorname{Re}\alpha<0$ ; $e^{t\beta}\to0$ et $ta e^{t\beta}\to0$ ssi $\operatorname{Re}\beta<0$. D'où :

$$\boxed{\lim_{t\to+\infty}e^{tA}=0_3\iff\operatorname{Re}\alpha<0\text{ et }\operatorname{Re}\beta<0}$$

> [!PIEGE]
> Le coefficient $na\beta^{n-1}$ (resp. $ta e^{t\beta}$) montre qu'une valeur propre de partie réelle nulle ne suffit pas à faire converger : il faut $\operatorname{Re}\beta<0$ strictement, l'exponentielle doit l'emporter sur le facteur polynomial en $n$ (resp. en $t$).

## Partie 4 — Comportement asymptotique : cas général (Q19–Q26)

Cas général sur $\mathbb C$ : on note $\alpha=\max\operatorname{Re}\lambda$ et $F_\lambda=\operatorname{Ker}(A-\lambda I_n)^{m_\lambda}$. **Rappel de cours** : lemme des noyaux appliqué aux $(X-\lambda)^{m_\lambda}$ (premiers entre eux deux à deux, de produit $\chi_A$) ; décomposition de Dunford $A=P(D+N)P^{-1}$ avec $D$ diagonale, $N$ nilpotente, $ND=DN$ ; si $N^m=0$ alors $e^{tN}=\sum_{j=0}^{m-1}t^jN^j/j!$ est un polynôme en $t$ ; croissance comparée : pour $a<0$, $t^p e^{at}\to0$ quand $t\to+\infty$.

### Q19
> [!INDICATION]
> Prendre une valeur propre $\lambda$ avec $\operatorname{Re}\lambda=\alpha$ et un vecteur propre associé $X\neq0$ ; évaluer $e^{tA}X$.

#### Solution
Si $AX=\lambda X$, alors $e^{tA}X=e^{t\lambda}X$, donc $\|e^{tA}X\|_E=e^{t\alpha}\|X\|_E$. Si $e^{tA}\to0_n$, alors $\|e^{tA}X\|_E\le\|e^{tA}\|_{\mathrm{op}}\|X\|_E\to0$, d'où $e^{t\alpha}\to0$, ce qui impose $\alpha<0$ :

$$\boxed{\lim_{t\to+\infty}e^{tA}=0_n\implies\alpha<0}$$

### Q20
> [!INDICATION]
> Les $(X-\lambda)^{m_\lambda}$ sont deux à deux premiers entre eux, de produit $\chi_A$, et $\chi_A(A)=0$ (Cayley-Hamilton) : appliquer le lemme des noyaux.

#### Solution
Le lemme des noyaux donne directement :

$$\boxed{\mathbb C^n=\bigoplus_{\lambda\in\mathrm{Sp}(A)}F_\lambda}$$}

### Q21
> [!INDICATION]
> Sur chaque $F_\lambda$, définir $D$ comme $\lambda\,\mathrm{Id}$ et $N=A-D$ ; vérifier que $N$ est nilpotente (quelle puissance ?), que $ND=DN$, et assembler via une base adaptée (matrice de passage $P$).

> [!INDICATION]
> Pour $\chi_A=\chi_D$ : les valeurs propres de $D$ sont les $\lambda$ avec multiplicité $\dim F_\lambda$, et on montre $\dim F_\lambda=m_\lambda$ en comparant les degrés.

#### Solution
Dans une base adaptée à $\mathbb C^n=\oplus F_\lambda$, avec $P$ matrice de passage, $D$ diagonale ($\lambda$ répété $\dim F_\lambda$ fois) et $N=A-D$ : $N$ stabilise chaque $F_\lambda$ et y est nilpotente d'indice $\le m_\lambda$, donc $N^m=0$ ($m=\max m_\lambda$) ; $ND=DN$ car $D$ est scalaire sur chaque $F_\lambda$ ; enfin $\dim F_\lambda=m_\lambda$ (les polynômes caractéristiques des restrictions $A|_{F_\lambda}$ sont des puissances de $(X-\lambda)$ dont le produit vaut $\chi_A$), donc $\chi_D=\chi_A$. D'où :

$$\boxed{A=P(D+N)P^{-1}}$$

avec $P\in GL_n(\mathbb C)$, $D$ diagonale, $N$ nilpotente, $ND=DN$, $\chi_A=\chi_D$.

> [!METHODE]
> C'est la **décomposition de Dunford** : $A=D+N$ avec $D$ diagonalisable, $N$ nilpotent, $[D,N]=0$. Elle se construit « bloc par bloc » sur les $F_\lambda=\operatorname{Ker}(A-\lambda I)^{m_\lambda}$.

### Q22
> [!INDICATION]
> Écrire $e^{tA}=Pe^{tD}e^{tN}P^{-1}$ (Q2, car $DN=ND$) ; $e^{tN}$ est un polynôme en $t$ de degré $\le m-1$ car $N^m=0$. Majorer $|e^{t\lambda}|$ par $e^{t\alpha}$.

#### Solution
Chaque coefficient $v_{ij}(t)$ de $e^{tA}$ est une combinaison finie de termes $c\,t^r e^{t\lambda_\ell}$ avec $r\le m-1$ et $\operatorname{Re}\lambda_\ell\le\alpha$ ; d'où, pour $t\ge1$ :

$$|v_{ij}(t)|\le C\,t^{m-1}e^{\alpha t}$$

$$\boxed{\exists p\in\mathbb N,\ \forall(i,j),\quad v_{ij}(t)=O\bigl(t^p e^{\alpha t}\bigr)\ (t\to+\infty)}$$

### Q23
> [!INDICATION]
> Si $\alpha<0$, reprendre Q22 : chaque coefficient est $O(t^p e^{\alpha t})$ avec $\alpha<0$, donc tend vers 0 (croissances comparées). Conclure en norme (dimension finie).

#### Solution
Si $\alpha<0$, Q22 donne $v_{ij}(t)=O(t^p e^{\alpha t})\to0$ pour tous $i,j$ ; donc $e^{tA}\to0_n$ coefficient par coefficient, puis en norme. Avec Q19 :

$$\boxed{\lim_{t\to+\infty}e^{tA}=0_n\iff\alpha<0}$$

### Q24
> [!INDICATION]
> Écrire $e^{tA}X=Pe^{tD}Q(t)Y$ avec $Y=P^{-1}X$ et $Q(t)=e^{tN}$ polynomiale, $Q(0)=I_n$ ; raisonner composante par composante : $w_i(t)=e^{t\lambda_i}r_i(t)$ avec $r_i$ polynomiale.

> [!INDICATION]
> Si $w(t)\to0$ et que $r_i\not\equiv0$, choisir $i$ rendant $\operatorname{Re}\lambda_i$ maximal parmi ces indices : montrer que $|w_i(t)|=e^{t\operatorname{Re}\lambda_i}|r_i(t)|$ ne peut pas tendre vers 0 (utiliser $\operatorname{Re}\lambda_i\ge0$).

#### Solution
Si $X=0$, c'est évident. Réciproquement, si $e^{tA}X\to0$, alors $w(t):=e^{tD}Q(t)Y=P^{-1}e^{tA}X\to0$. Supposons $r_i\not\equiv0$ pour un $i$ maximisant $\operatorname{Re}\lambda_i=\alpha'\ge0$ parmi ces indices. Alors $|w_i(t)|=e^{t\alpha'}|r_i(t)|$, et comme $r_i$ est un polynôme non nul, $|r_i(t)|$ est minoré par une constante $>0$ au voisinage de $+\infty$ ; avec $e^{t\alpha'}\ge1$, $|w_i(t)|$ ne tend pas vers $0$, contradiction. Donc $Q(t)Y=0$ pour tout $t$, et en $t=0$, $Y=0$, donc $X=0$ :

$$\boxed{\lim_{t\to+\infty}e^{tA}X=0\iff X=0}$$

> [!PIEGE]
> L'hypothèse « toutes les parties réelles $\ge0$ » est essentielle : c'est elle qui donne $e^{t\alpha'}\ge1$. Sans elle, une composante à partie réelle négative pourrait tendre vers 0 sans que $X$ soit nul.

### Q25
> [!INDICATION]
> $P_sP_iP_n=\chi_A$ et les trois polynômes sont deux à deux premiers entre eux : lemme des noyaux pour la somme directe. Pour la caractérisation de $E_s$, reprendre le raisonnement de Q24 en ne gardant que les $\operatorname{Re}\lambda<0$.

#### Solution
Par Cayley-Hamilton et le lemme des noyaux :

$$\boxed{\mathbb C^n=E_s\oplus E_i\oplus E_n}$$

($\subset$) Si $X\in E_s$, $X=\sum_{\operatorname{Re}\lambda<0}X_\lambda$ et $e^{tA}X=\sum e^{t\lambda}e^{t(A-\lambda I)}X_\lambda$, chaque terme étant un polynôme en $t$ fois $e^{t\lambda}$ avec $\operatorname{Re}\lambda<0$, donc tend vers $0$ : $e^{tA}X\to0$.

($\supset$) Si $e^{tA}X\to0$, avec $w(t)=e^{tD}Q(t)Y\to0$ : pour $\operatorname{Re}\lambda_i>0$, $r_i\not\equiv0$ ferait tendre $|w_i(t)|$ vers $+\infty$ ; pour $\operatorname{Re}\lambda_i=0$, $r_i\not\equiv0$ empêcherait $|w_i(t)|=|r_i(t)|$ de tendre vers $0$. Donc $Q(t)Y\in E_s$ pour tout $t$, et en $t=0$, $Y\in E_s$, d'où $X\in E_s$ :

$$\boxed{E_s=\{X:\lim_{t\to+\infty}e^{tA}X=0\}}$$

### Q26
> [!INDICATION]
> Sens direct : sur $E_n$, $|e^{t\lambda}|=1$ et $e^{t(A-\lambda I)}X_\lambda$ est un polynôme en $t$ (valable pour tout $t\in\mathbb R$, car $N$ nilpotente donne une somme finie) — d'où la borne polynomiale.

> [!INDICATION]
> Sens réciproque : utiliser la borne polynomiale aux deux infinis $t\to+\infty$ (élimine les $\operatorname{Re}\lambda>0$) et $t\to-\infty$ (élimine les $\operatorname{Re}\lambda<0$) ; conclure en $t=0$.

#### Solution
($\subset$) Si $X\in E_n$, alors

$$e^{tA}X=\sum_{\operatorname{Re}\lambda=0}e^{t\lambda}e^{t(A-\lambda I)}X_\lambda$$

avec $|e^{t\lambda}|=1$ et $e^{t(A-\lambda I)}X_\lambda$ polynomiale de degré $\le m_\lambda-1$, d'où $\|e^{tA}X\|_E\le C(1+|t|)^p$ pour tout $t\in\mathbb R$.

($\supset$) Si $\|e^{tA}X\|_E\le C(1+|t|)^p$ pour tout $t$, alors $w(t)=e^{tD}Q(t)Y$ vérifie la même borne polynomiale. Si $\operatorname{Re}\lambda_i>0$ et $r_i\not\equiv0$, $|w_i(t)|\to+\infty$ en $+\infty$ ; si $\operatorname{Re}\lambda_i<0$ et $r_i\not\equiv0$, $|w_i(t)|\to+\infty$ en $-\infty$ : contradiction dans les deux cas. Donc $Q(t)Y\in E_n$ pour tout $t$, et en $t=0$, $Y\in E_n$, d'où $X\in E_n$ :

$$\boxed{E_n=\{X:\exists C\ge0,\ \exists p\in\mathbb N,\ \forall t\in\mathbb R,\ \|e^{tA}X\|_E\le C(1+|t|)^p\}}$$

#### Compléments de cours — Partie 4

**Comportement asymptotique de $e^{tA}$.** Avec $\alpha=\max\operatorname{Re}\lambda$, on a $e^{tA}\to0$ ssi $\alpha<0$ (Q19, Q23) ; plus précisément les coefficients de $e^{tA}$ sont en $O(t^p e^{\alpha t})$ (Q22). La décomposition de Dunford $A=P(D+N)P^{-1}$ ramène tout le calcul à $e^{tD}$ (diagonale, croissance $e^{t\operatorname{Re}\lambda}$) et $e^{tN}$ (polynôme en $t$ de degré $\le m-1$ car $N^m=0$).

**Décomposition stable / instable / neutre.** $E=\mathbb C^n$ se décompose en $E_s\oplus E_i\oplus E_n$ selon le signe de $\operatorname{Re}\lambda$ (Q25) : $E_s$ est exactement l'ensemble des $X$ tels que $e^{tA}X\to0$ en $+\infty$ (et $E_i$ celui des $X$ tels que $e^{tA}X\to0$ en $-\infty$, non demandé) ; $E_n$ est l'ensemble des $X$ dont la trajectoire $t\mapsto e^{tA}X$ reste à croissance polynomiale sur $\mathbb R$ tout entier (Q26). Si toutes les parties réelles sont $\ge0$, aucune trajectoire non nulle ne tend vers $0$ en $+\infty$ (Q24).

## Bilan

**Méthodes à retenir**

- Passage à la limite sur les sommes partielles pour faire commuter avec une série (Q1) ; unicité du problème de Cauchy pour $e^{t(A+B)}=e^{tA}e^{tB}$ quand $[A,B]=0$ (Q2), réciproque par dérivation seconde en $0$ (Q3) ; majoration terme à terme des séries matricielles (Q4) ; trigonalisation sur $\mathbb C$ pour $\det e^A=e^{\operatorname{tr}A}$ (Q5).
- Trotter-Kato : DL matriciel à l'ordre 2 (reste $O(\|M\|^3)$), $X_k-Y_k=\frac{AB-BA}{2k^2}+O(k^{-3})$ (Q7), identité télescopique $X^k-Y^k=\sum X^i(X-Y)Y^{k-1-i}$ majorée en $k\cdot O(k^{-2})$ (Q8).
- Algèbres de Lie : dériver en $0$ les équations du groupe ($\det=1$, $M^{\top}M=I$) ; Trotter-Kato + fermeture de $G$ pour la structure de sous-espace (Q11) ; taux d'accroissement de la conjugaison pour le crochet (Q12–Q13) ; $d\det_{I_n}=\operatorname{tr}$ (Q15–Q16) ; $A_G\subset T_{I_n}(G)$ via $\gamma(t)=e^{tM}$ (Q14), égalité pour $SL_n$, $O_n$ (Q17).
- Asymptotique : lemme des noyaux et décomposition de Dunford (Q20–Q21) ; $e^{tN}$ polynomiale si $N$ nilpotente, d'où $v_{ij}(t)=O(t^p e^{\alpha t})$ (Q22) ; $e^{tA}\to0\iff\alpha<0$ (Q19, Q23) ; $E_s$, $E_i$, $E_n$ et leurs caractérisations (Q24–Q26).

**Pré-requis à revoir** : exponentielle matricielle et ED linéaires $X'=AX$ ; normes subordonnées et séries matricielles ; lemme des noyaux, polynômes d'endomorphismes, nilpotence ; DL et dérivabilité à valeurs matricielles ; déterminant (multilinéarité, différentielle en $I_n$) ; réduction (trigonalisation sur $\mathbb C$).

**Questions classiques transposables à d'autres sujets** : Q2–Q3 (commutation et exponentielle), Q5 ($\det e^A$), Q7–Q8 (Trotter-Kato), Q13 (crochet de Lie comme dérivée d'une conjugaison), Q16 (différentielle du déterminant), Q18 (forme réduite $3\times3$ et $e^{tT}$), Q22–Q23 (croissance des coefficients de $e^{tA}$), Q25–Q26 (sous-espaces stable/instable/neutre).
