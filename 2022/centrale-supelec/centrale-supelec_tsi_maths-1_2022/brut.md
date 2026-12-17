# Centrale-Supélec TSI — Maths 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a8054857a91399f338712b021533d9b970b0e1fc#diff-a51fb4482a14d284a3d78206de11afb41681945956f55b41467ecff54c090de0) |

## Présentation du sujet

L’épreuve dure 4 heures, calculatrice autorisée. Ses 41 questions étudient l’exponentielle sous quatre aspects : caractérisation de l’exponentielle réelle et application aux probabilités ; géométrie d’une courbe paramétrée complexe ; calcul de deux exponentielles matricielles par les séries ; résolution d’un système différentiel par diagonalisation.

## Partie I — L’exponentielle réelle

### I.A — Une équation fonctionnelle

### Q1
#### Solution

La fonction $x\mapsto e^x$ est de classe $\mathcal C^1$ sur $\mathbb R$. Elle prend la valeur $e$ en $1$ et vérifie $e^{s+t}=e^se^t$ pour tous réels $s,t$. **Elle est donc solution de (I.1).**

### Q2
#### Solution

En appliquant l’équation fonctionnelle aux arguments $x$ et $1-x$, on obtient
$$\boxed{f(x)f(1-x)=e}$$
puisque leur somme vaut $1$.

### Q3
#### Solution

Le produit de Q2 n’étant jamais nul, $f$ ne s’annule pas sur $\mathbb R$. Or l’équation fonctionnelle donne $f(x)=f(x/2)^2$. Ce carré étant non nul, **$f$ est strictement positive sur $\mathbb R$.**

### Q4
#### Solution

Comme $f(1)=f(1)f(0)$ et que $f(1)\ne 0$, la simplification donne
$$\boxed{f(0)=1}$$

### Q5
#### Solution

Pour $t$ fixé, on dérive l’équation fonctionnelle par rapport à $s$, ce qui est permis puisque $f$ est de classe $\mathcal C^1$. Le facteur $f(t)$ est constant, d’où
$$\boxed{f'(s+t)=f'(s)f(t)}$$
pour tous réels $s,t$.

### Q6
#### Solution

Le choix $s=0$ donne $f'(t)=f'(0)f(t)$. En posant $a=f'(0)$, on reconnaît l’équation différentielle linéaire homogène du premier ordre $y'=ay$, à coefficient constant.

Ses solutions sont de la forme $t\mapsto ke^{at}$ avec $k\in\mathbb R$. On retrouve cette forme par le calcul
$$\frac{\mathrm d}{\mathrm dt}\big(e^{-at}f(t)\big)=e^{-at}\big(f'(t)-af(t)\big)=0.$$
La fonction $t\mapsto e^{-at}f(t)$ est donc constante sur $\mathbb R$. Il existe ainsi $k\in\mathbb R$ tel que
$$\boxed{f(t)=ke^{f'(0)t}}$$

### Q7
#### Solution

L’évaluation en $0$ donne $k=f(0)$, donc $k=1$. L’évaluation en $1$ donne alors $e^{f'(0)}=e$. Par injectivité de l’exponentielle réelle,
$$\boxed{(k,f'(0))=(1,1)}$$
Ainsi $f(0)=1$ et, par Q6, $f'=f$ : **$f$ résout (I.2).**

### Q8
#### Solution

Par Q6 et Q7, toute solution de (I.1) est $t\mapsto e^t$. Réciproquement, Q1 en établit l’existence. **La solution est unique :**
$$\boxed{f(t)=e^t}$$

### Q9
#### Solution

Le développement en série entière de l’exponentielle est
$$\boxed{e^x=\sum_{n=0}^{\infty}\frac{x^n}{n!}}$$
Pour $x\ne 0$, le quotient des valeurs absolues de deux termes consécutifs est $|x|/(n+1)$ et tend vers $0$. La série converge donc pour tout réel $x$ et son **rayon de convergence est $+\infty$.**

### I.B — Un problème de probabilité faisant intervenir l’exponentielle réelle

### Q10
#### Solution

On a $h'(x)=1-e^{-x}$. Cette dérivée est négative sur $]-\infty,0[$ et positive sur $]0,+\infty[$. Ainsi $h$ décroît strictement de $+\infty$ à $h(0)=0$, puis croît strictement vers $+\infty$. La limite en $-\infty$ résulte de la domination de $|x|$ par $e^{-x}$. Le minimum n’étant atteint qu’en $0$, on obtient
$$\boxed{e^{-x}>1-x\quad(x\ne 0)}$$

### Q11
#### Solution

Posons $u=\alpha\theta>0$. Comme $e^{-u}<1$, le numérateur de $p$ est positif. Q10 donne en outre $1-e^{-u}<u$. En divisant par $u$, on conclut que **$p\in]0,1[$**.

### Q12
#### Solution

Comme $\theta>0$, l’événement $N_\theta=s$ est de probabilité strictement positive. On interprète les hypothèses du modèle à effectif fixé. Conditionnellement à $N_\theta=s$, les $s$ indicatrices de présence au-delà de $\theta$ sont indépendantes et suivent chacune la loi de Bernoulli de paramètre $p$.

Leur somme suit donc la loi binomiale de paramètres $s,p$. Avec $q=1-p$,
$$\mathbb P(R_\theta=k\mid N_\theta=s)=
\begin{cases}
\displaystyle\binom{s}{k}p^kq^{s-k},&0\le k\le s,\\
0,&k>s.
\end{cases}$$

### Q13
#### Solution

Pour $k\le s$, la formule des probabilités composées donne
$$\begin{aligned}
\mathbb P\big((R_\theta=k)\cap(N_\theta=s)\big)
&=\mathbb P(N_\theta=s)\,\mathbb P(R_\theta=k\mid N_\theta=s)\\
&=e^{-\theta}\frac{\theta^s}{s!}\binom{s}{k}p^kq^{s-k}\\
&=\frac{e^{-\theta}(p\theta)^k(q\theta)^{s-k}}{k!(s-k)!}.
\end{aligned}$$

### Q14
#### Solution

Les événements $(N_\theta=s)_{s\in\mathbb N}$ forment un système complet. Les termes d’indice $s<k$ sont nuls. Par la formule des probabilités totales, puis le changement d’indice $j=s-k$,
$$\begin{aligned}
\mathbb P(R_\theta=k)
&=\sum_{s=k}^{\infty}\mathbb P\big((R_\theta=k)\cap(N_\theta=s)\big)\\
&=e^{-\theta}\frac{(p\theta)^k}{k!}\sum_{j=0}^{\infty}\frac{(q\theta)^j}{j!}\\
&=e^{-\theta}\frac{(p\theta)^k}{k!}e^{q\theta}.
\end{aligned}$$
Puisque $1-q=p$,
$$\boxed{\mathbb P(R_\theta=k)=e^{-p\theta}\frac{(p\theta)^k}{k!}}$$

### Q15
#### Solution

On reconnaît **la loi de Poisson de paramètre $p\theta$**. L’espérance d’une variable de Poisson étant son paramètre, on trouve $\mathbb E(R_\theta)=p\theta$, soit
$$\boxed{\mathbb E(R_\theta)=\frac{1-e^{-\alpha\theta}}{\alpha}}$$

## Partie II — Forme exponentielle des fonctions trigonométriques

### Q16
#### Solution

La formule d’addition de l’exponentielle complexe et l’identité $e^{2ik\pi}=1$ pour $k\in\mathbb Z$ donnent
$$\begin{aligned}
z(t+2\pi)&=\tfrac13\big(2e^{it}e^{2i\pi}+e^{-2it}e^{-4i\pi}\big)\\
&=z(t).
\end{aligned}$$
Remplacer $t$ par $-t$ conjugue les deux exponentielles et leurs coefficients sont réels. Ainsi $z(-t)=\overline{z(t)}$.

### Q17
#### Solution

La périodicité permet de se restreindre à $[-\pi,\pi]$. La conjugaison est la symétrie par rapport à l’axe réel : l’arc pour $t\in[-\pi,0]$ est l’image de celui obtenu pour $t\in[0,\pi]$. On retient donc **$\gamma=\pi$ et la symétrie d’axe $(Ox)$** ; l’arc et son symétrique constituent $\Gamma$.

### Q18
#### Solution

La dérivée est
$$z'(t)=\frac{2i}{3}\big(e^{it}-e^{-2it}\big).$$
Elle s’annule si et seulement si $e^{3it}=1$, soit $3t\in 2\pi\mathbb Z$. Les paramètres cherchés, dans l’ordre, sont
$$\boxed{(t_1,t_2,t_3)=(-2\pi/3,0,2\pi/3)}$$

### Q19
#### Solution

Pour chaque paramètre stationnaire, $e^{-2it}=e^{it}$, donc $z(t)=e^{it}$. Les trois points ont pour affixes les racines cubiques de l’unité. Ils sont régulièrement espacés sur le cercle unité : **leur triangle est équilatéral**, de centre $O$ et de côté $2\sin(\pi/3)=\sqrt3$.

### Q20
#### Solution

Posons $\omega=e^{2i\pi/3}$. La translation de $t$ par $2\pi/3$ multiplie le premier terme de $z$ par $\omega$ et le second par $\omega^{-2}$. Puisque $\omega^3=1$, ces facteurs sont égaux. Par conséquent,
$$\boxed{z(t+2\pi/3)=\omega z(t)}$$

### Q21
#### Solution

La multiplication par $\omega$ est la rotation de centre $O$ et d’angle $2\pi/3$. Comme $t+2\pi/3$ décrit $\mathbb R$ lorsque $t$ décrit $\mathbb R$, **cette rotation laisse $\Gamma$ globalement invariante**.

### Q22
#### Solution

Il suffit d’étudier $[0,2\pi/3]$ : deux rotations successives de l’arc d’angle $2\pi/3$ complètent une période. Les coordonnées sont
$$\begin{aligned}
x(t)&=(2\cos t+\cos 2t)/3,\\
y(t)&=(2\sin t-\sin 2t)/3.
\end{aligned}$$
En factorisant $z'$ sous la forme $-\frac43 e^{-it/2}\sin(3t/2)$, on obtient
$$\begin{aligned}
x'(t)&=-\tfrac43\sin(3t/2)\cos(t/2),\\
y'(t)&=\tfrac43\sin(3t/2)\sin(t/2).
\end{aligned}$$
Sur l’intérieur de l’intervalle, $x'<0$ et $y'>0$ ; les deux dérivées s’annulent aux extrémités.

$$\begin{array}{c|ccccc}
t & 0 & & \pi/3 & & 2\pi/3\\ \hline
x(t) & 1 & \searrow & 1/6 & \searrow & -1/2\\
y(t) & 0 & \nearrow & \sqrt3/6 & \nearrow & \sqrt3/2
\end{array}$$

Notons $S_j=M(t_j)$. La tangente en $S_2$ est $(Ox)$. Ses images par les rotations d’angles $-2\pi/3$ et $2\pi/3$ sont respectivement les tangentes en $S_1$ et $S_3$. **Les trois tangentes sont donc :**
$$\begin{aligned}
T_{S_1}&:\ y=\sqrt3\,x,\\
T_{S_2}&:\ y=0,\\
T_{S_3}&:\ y=-\sqrt3\,x.
\end{aligned}$$

Le premier arc va de $S_2$ à $S_3$ par le point du tableau de paramètre $\pi/3$. Par rotation, le suivant va de $S_3$ à $S_1$ par $D=M(\pi)$, de coordonnées $(-1/3,0)$. Le troisième revient de $S_1$ à $S_2$. Croquis des trois arcs :

```text
S3
 :'.
  : '.
   :  '-.
    :    '--.
    :        '---.
     :            '----.
     :                  '------.
     D         O                '----------S2
     :                  .------'
     :            .----'
    :        .---'
    :    .--'
   :  .-'
  : .'
 :.'
S1
```

### Q23
#### Solution

La vitesse est $|z'(t)|=\frac43|\sin(3t/2)|$. Le premier arc est simple par stricte décroissance de $x$. Son intérieur est dans le secteur d’angles $0$ et $2\pi/3$ : pour $0<t<2\pi/3$, on a $y(t)>0$ et $y(t-2\pi/3)<0$. Les trois arcs obtenus par rotation ne se recouvrent donc qu’aux extrémités.

La formule de longueur d’un arc régulier s’applique sur $[\varepsilon,2\pi/3-\varepsilon]$ pour $0<\varepsilon<\pi/3$, puisque $z'$ ne s’y annule pas. Sur chaque portion retranchée, l’inégalité triangulaire et la monotonie des coordonnées majorent la longueur de toute ligne polygonale inscrite par la somme des écarts absolus d’abscisse et d’ordonnée entre les extrémités de la portion. Cette borne tend vers zéro par continuité de $x$ et de $y$. En faisant tendre $\varepsilon$ vers zéro,
$$\begin{aligned}
L_{\mathrm{arc}}
&=\frac43\int_0^{2\pi/3}\sin(3t/2)\,\mathrm dt\\
&=\frac{16}{9}.
\end{aligned}$$
Les rotations conservant les longueurs, **la longueur totale** est
$$\boxed{L(\Gamma)=\frac{16}{3}}$$

## Partie III — Exponentielles de deux matrices de $\mathcal M_2(\mathbb R)$

### III.A — Étude de la matrice $A$

### Q24
#### Solution

Pour $u=(x,y)$, l’équation $(A-I_2)u=0$ se réduit à $x-2y=0$, et $(A-2I_2)u=0$ à $x-3y=0$. Ainsi
$$\begin{aligned}
F_1&=\operatorname{Vect}(u_1),& u_1&=(2,1),\\
F_2&=\operatorname{Vect}(u_2),& u_2&=(3,1).
\end{aligned}$$
Le déterminant des deux vecteurs vaut $-1$. Ils forment une base de $\mathbb R^2$, donc **les deux droites sont supplémentaires**.

### Q25
#### Solution

Dans la décomposition $(x,y)=a u_1+b u_2$, on a $a=3y-x$ et $b=x-2y$. Les projections sont respectivement $a u_1$ et $b u_2$. **Leurs matrices dans la base canonique sont**
$$\begin{aligned}
Q_1&=\begin{pmatrix}-2&6\\-1&3\end{pmatrix},\\
Q_2&=\begin{pmatrix}3&-6\\1&-2\end{pmatrix}.
\end{aligned}$$

### Q26
#### Solution

Chaque projecteur fixe sa droite image et annule l’autre droite. La somme des deux composantes redonne le vecteur initial. Il en résulte
$$\begin{aligned}
Q_i^2&=Q_i &&(i=1,2),\\
Q_iQ_j&=0_2 &&(i\ne j),\\
Q_1+Q_2&=I_2.
\end{aligned}$$
Enfin, $f$ agit par multiplication par $1$ sur $F_1$ et par $2$ sur $F_2$. Par décomposition sur ces deux droites,
$$\boxed{A=Q_1+2Q_2}$$

### Q27
#### Solution

Pour $k=0$, Q26 donne bien $A^0=Q_1+Q_2$. Si la formule est vraie au rang $k$, alors
$$\begin{aligned}
A^{k+1}
&=(Q_1+2Q_2)(Q_1+2^kQ_2)\\
&=Q_1^2+2^kQ_1Q_2+2Q_2Q_1+2^{k+1}Q_2^2\\
&=Q_1+2^{k+1}Q_2
\end{aligned}$$
par idempotence et annulation des produits croisés. Par récurrence,
$$\boxed{A^k=Q_1+2^kQ_2\quad(k\in\mathbb N)}$$

### Q28
#### Solution

Les développements en série entière en $0$, tous deux de rayon infini, sont
$$\begin{aligned}
\cos t&=\sum_{j=0}^{\infty}(-1)^j\frac{t^{2j}}{(2j)!},\\
\sin t&=\sum_{j=0}^{\infty}(-1)^j\frac{t^{2j+1}}{(2j+1)!}.
\end{aligned}$$

### Q29
#### Solution

En substituant Q27 dans la somme définissant $E_n(t)$, on trouve
$$E_n(t)=\left(\sum_{k=0}^{n}\frac{t^k}{k!}\right)Q_1+
\left(\sum_{k=0}^{n}\frac{(2t)^k}{k!}\right)Q_2.$$
Les deux coefficients scalaires convergent respectivement vers $e^t$ et $e^{2t}$ par Q9. Chaque entrée de la matrice converge donc, avec
$$\boxed{E(t)=e^tQ_1+e^{2t}Q_2}$$

### Q30
#### Solution

En $0$, on retrouve $Q_1+Q_2$, donc **$E(0)=I_2$**. D’après Q26, la multiplication donne
$$\begin{aligned}
E(t)E(s)&=e^{t+s}Q_1+e^{2(t+s)}Q_2\\
&=E(t+s).
\end{aligned}$$
Enfin, en dérivant coefficient par coefficient,
$$\begin{aligned}
E'(t)&=e^tQ_1+2e^{2t}Q_2\\
&=(Q_1+2Q_2)E(t)\\
&=AE(t).
\end{aligned}$$

### Q31
#### Solution

On a $(tA)^k=t^kA^k$. Par Q29, la série de l’exponentielle évaluée en la matrice $tA$ converge pour tout $t$. Sa somme est précisément
$$\boxed{e^{tA}=\sum_{k=0}^{\infty}\frac{(tA)^k}{k!}=E(t)}$$
Les propriétés de Q30 sont cohérentes avec cette notation.

### III.B — Étude de la matrice $B$

### Q32
#### Solution

Les colonnes de $B$ donnent $g(e_1)=e_2$ et $g(e_2)=-e_1$. Dans la base canonique orthonormée directe, **$g$ est la rotation de centre $O$ et d’angle $\pi/2$.**

### Q33
#### Solution

Comme $B^2=-I_2$, élever cette identité à la puissance $n$, puis multiplier par $B$, donne pour $n\in\mathbb N$
$$\begin{aligned}
B^{2n}&=(-1)^n I_2,\\
B^{2n+1}&=(-1)^n B.
\end{aligned}$$

### Q34
#### Solution

Séparons dans $R_n(t)$ les puissances paires et impaires. Par Q33, $R_n(t)=C_n I_2+S_n B$, où
$$\begin{aligned}
C_n&=\sum_{j=0}^{\lfloor n/2\rfloor}(-1)^j\frac{t^{2j}}{(2j)!},\\
S_n&=\sum_{j=0}^{\lfloor(n-1)/2\rfloor}(-1)^j\frac{t^{2j+1}}{(2j+1)!}.
\end{aligned}$$
La seconde somme est vide pour $n=0$. Par Q28, $C_n\to\cos t$ et $S_n\to\sin t$. Les coefficients diagonaux valent $C_n$, celui en haut à droite vaut $-S_n$ et celui en bas à gauche vaut $S_n$. Ainsi **les quatre suites convergent** :
$$\boxed{(\alpha_n,\beta_n,\gamma_n,\delta_n)(t)\longrightarrow(\cos t,-\sin t,\sin t,\cos t)}$$

### Q35
#### Solution

Dans la base canonique orientée, la matrice limite est
$$R(t)=\begin{pmatrix}\cos t&-\sin t\\ \sin t&\cos t\end{pmatrix}.$$
C’est **la rotation de centre $O$ et d’angle $t$ modulo $2\pi$** ; pour $t\in2\pi\mathbb Z$, c’est l’identité.

## Partie IV — Un système différentiel

Dans cette partie, $A$ désigne la matrice d’ordre trois de l’énoncé.

### Q36
#### Solution

On a
$$A-I_3=\begin{pmatrix}-1&-1&0\\-1&-1&0\\1&1&0\end{pmatrix}.$$
Les lignes sont proportionnelles et non nulles : **le rang vaut $1$**. Le noyau a pour équation $x+y=0$. Tout vecteur du noyau s’écrit de manière unique $(-y,y,z)=y v_1+z v_2$. Ainsi **$(v_1,v_2)$ est une base du noyau**.

### Q37
#### Solution

On a
$$A+I_3=\begin{pmatrix}1&-1&0\\-1&1&0\\1&1&2\end{pmatrix}.$$
La deuxième ligne est l’opposée de la première. La première est non nulle et de dernier coefficient nul, tandis que le dernier coefficient de la troisième vaut $2$. Ces deux lignes sont donc indépendantes et **le rang vaut $2$**. Le système du noyau impose $x=y$ puis $z=-x$. Ainsi **le noyau est la droite dirigée par $v_3=(1,1,-1)$.**

### Q38
#### Solution

Les noyaux de Q36 et Q37 sont les espaces propres associés aux valeurs propres distinctes $1$ et $-1$. Leur intersection est nulle et leurs dimensions ont pour somme $3$. Ils sont donc supplémentaires, et **$(v_1,v_2,v_3)$ est une base de $\mathbb R^3$.**

### Q39
#### Solution

Prenons pour colonnes de $P$ les vecteurs de cette base et, sur la diagonale de $D$, leurs valeurs propres :
$$\begin{aligned}
P&=\begin{pmatrix}-1&0&1\\1&0&1\\0&1&-1\end{pmatrix},\\
D&=\begin{pmatrix}1&0&0\\0&1&0\\0&0&-1\end{pmatrix}.
\end{aligned}$$
Alors $P$ est inversible par Q38. Les équations propres donnent $AP=PD$ colonne par colonne, donc **$A=PDP^{-1}$.**

### Q40
#### Solution

Avec $X=PY$ et $P$ constante inversible, le système équivaut à $Y'=DY$. Les deux premières coordonnées vérifient $y'=y$, la troisième $y'=-y$. En revenant à $X$, on obtient **toutes les solutions** :
$$\boxed{X(t)=\lambda e^t v_1+\mu e^t v_2+\nu e^{-t}v_3}$$
où $\lambda,\mu,\nu$ sont trois constantes réelles arbitraires.

### Q41
#### Solution

L’égalité $X(0)=(a,b,c)$ donne $a=-\lambda+\nu$, $b=\lambda+\nu$ et $c=\mu-\nu$. On en déduit
$$\begin{aligned}
\lambda&=(b-a)/2,\\
\nu&=(a+b)/2,\\
\mu&=c+(a+b)/2.
\end{aligned}$$
En reportant dans Q40 et en regroupant les coefficients de $a,b,c$, on obtient $X(t)=M(t)X(0)$ avec **la matrice**
$$M(t)=\frac12\begin{pmatrix}
e^t+e^{-t}&e^{-t}-e^t&0\\
e^{-t}-e^t&e^t+e^{-t}&0\\
e^t-e^{-t}&e^t-e^{-t}&2e^t
\end{pmatrix}.$$
En particulier, $M(0)=I_3$.

## Bilan

L’équation fonctionnelle normalisée caractérise l’exponentielle réelle. Sa série permet de sommer la loi du nombre de patients présents, puis de définir les exponentielles matricielles. Dans le plan complexe, les rotations ramènent le calcul de longueur à un seul arc. Pour le système final, la séparation en espaces propres ramène l’évolution à deux facteurs scalaires, $e^t$ et $e^{-t}$.
