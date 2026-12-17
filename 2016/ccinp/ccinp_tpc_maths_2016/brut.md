# CCINP TPC — Maths 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Mathématiques du concours CCINP, filière TPC, session 2016 (code TPCMA02, mardi 3 mai, 14 h – 18 h, calculatrices autorisées). Le sujet comporte **deux exercices et un problème indépendants**, soit **54 questions** :

- **Exercice 1** (Q1–Q15) : algèbre linéaire dans $M_3(\mathbb{R})$ — valeur de $\alpha$ rendant 5 valeur propre de $A$, spectre et diagonalisabilité ; spectre, diagonalisation de $B$ et résolution du commutant $BN=NB$ par changement de base ; sous-espace $F$ des matrices $M(a,b,c)$, vecteur propre $(1,1,1)^T$, polynôme caractéristique factorisé, valeurs propres multiples.
- **Exercice 2** (Q16–Q26) : partie I, sommes de référence $S$, $S_1$, $S_2$, $T$, $U$ pour $q\in\,]-1,1[$ ; partie II, probabilités — un jeu vidéo s'arrête à la première paire de salles vides consécutives : loi de $X$ (valeurs, événements, récurrence), cas $p=\frac13$, espérance et variance.
- **Problème** (Q27–Q54) : fonctions ch et sh ; courbe paramétrée $x=a\,\mathrm{ch}(t)$, $y=b\,\mathrm{sh}(t)$ (symétrie, points stationnaires, variations, foyer/directrice, construction point par point) ; fonction th (dérivées $n$-ièmes et formule de Leibniz, coefficients $a_n$ du DSE, DL à l'ordre 5) ; fonction $f(x)=\ln(\mathrm{ch}(x))/x$ prolongée par 0 en 0 (continuité, classe $C^1$ puis $C^\infty$, développement asymptotique en $+\infty$, nature d'une intégrale généralisée).

**Numérotation** : les questions sont numérotées Q1 à Q54 dans l'ordre du sujet ; le repère local du sujet (exercice, partie, lettre) est rappelé au début de chaque solution.

**Limite de la source** : extraction texte du PDF ; la formule annoncée en Exercice 2, II.5)b a perdu ses exposants. La formule retenue, $q_n=\frac{2^{n+1}+4(-1)^n}{3^{n+1}}$, est l'unique solution de la récurrence de II.5)a avec $q_2=\frac49$ et $q_3=\frac4{27}$ (détail dans la revue). Aucune figure dans le sujet.

## Exercice 1 — Spectre, diagonalisabilité, commutant dans $M_3(\mathbb{R})$

### Q1
#### Solution

*(Exercice 1, 1)a)* 5 est valeur propre de $A$ si et seulement si $\det(A-5I_3)=0$. Or

$$A-5I_3=\begin{pmatrix}\alpha-3&2&2\\2&0&0\\2&0&\alpha-1\end{pmatrix}$$

et le développement selon la deuxième ligne, qui ne contient qu'un seul coefficient non nul, donne

$$\det(A-5I_3)=2\times(-1)^{2+1}\det\begin{pmatrix}2&2\\0&\alpha-1\end{pmatrix}=-4(\alpha-1)$$

Ainsi $\det(A-5I_3)=0$ si et seulement si $\alpha=1$ : la valeur est unique, et

$$\boxed{\alpha=1}$$

### Q2
#### Solution

*(Exercice 1, 1)b)* Pour $\alpha=1$,

$$A=\begin{pmatrix}3&2&2\\2&5&0\\2&0&5\end{pmatrix}$$

Le polynôme caractéristique $\chi_A(X)=\det(XI_3-A)$ se développe selon la première ligne :

$$\chi_A(X)=\det\begin{pmatrix}X-3&-2&-2\\-2&X-5&0\\-2&0&X-5\end{pmatrix}=(X-3)(X-5)^2-8(X-5)$$

$$\chi_A(X)=(X-5)\bigl[(X-3)(X-5)-8\bigr]=(X-5)(X^2-8X+7)$$

$$\boxed{\chi_A(X)=(X-1)(X-5)(X-7)}$$

$$\boxed{\mathrm{Sp}(A)=\{1,\,5,\,7\}}$$

### Q3
#### Solution

*(Exercice 1, 1)c)* Oui. La matrice $A$ admet trois valeurs propres distinctes (1, 5, 7) en dimension 3, donc elle est diagonalisable dans $M_3(\mathbb{R})$ :

$$\boxed{\text{A est diagonalisable dans } M_3(\mathbb{R})}$$

### Q4
#### Solution

*(Exercice 1, 2)a)*

$$B=\begin{pmatrix}a+c&0&c\\0&a+2c&0\\c&0&a+c\end{pmatrix}$$

Le vecteur $e_2$ est vecteur propre pour la valeur $a+2c$, et le bloc $2\times2$ sur $(e_1,e_3)$, de matrice $\begin{pmatrix}a+c&c\\c&a+c\end{pmatrix}$, a pour valeurs propres $(a+c)\pm c$, c'est-à-dire $a$ et $a+2c$. Donc

$$\boxed{\mathrm{Sp}(B)=\{a,\ a+2c\}\quad (a+2c\ \text{valeur propre double})}$$

### Q5
#### Solution

*(Exercice 1, 2)b)* Oui : $B$ est symétrique réelle, donc diagonalisable d'après le théorème spectral, dans une base orthonormée de vecteurs propres :

$$\boxed{\text{B est diagonalisable dans } M_3(\mathbb{R})}$$

### Q6
#### Solution

*(Exercice 1, 2)c)* Des vecteurs propres sont : $(1,0,-1)$ pour $a$ ; $(1,0,1)$ et $(0,1,0)$ pour $a+2c$. En posant

$$P=\begin{pmatrix}1&1&0\\0&0&1\\-1&1&0\end{pmatrix}$$

$$D=\begin{pmatrix}a&0&0\\0&a+2c&0\\0&0&a+2c\end{pmatrix}$$

on a $\det P=-2\neq0$ (P inversible) et $BP=PD$, donc

$$\boxed{P^{-1}BP=D,\qquad \lambda=a,\quad \mu=a+2c}$$

### Q7
#### Solution

*(Exercice 1, 2)d)* De $P^{-1}BP=D$ on tire $B=PDP^{-1}$. En notant $\tilde N=P^{-1}NP$, et en multipliant l'égalité $BN=NB$ à gauche par $P^{-1}$ et à droite par $P$ :

$$BN=NB\iff PDP^{-1}N=NPDP^{-1}\iff DP^{-1}NP=P^{-1}NPD$$

$$\iff D\tilde N=\tilde N D$$

Donc $N$ est solution de (E1) si et seulement si $\tilde N=P^{-1}NP$ est solution de (E2).

### Q8
#### Solution

*(Exercice 1, 2)e)* Posons $D=\mathrm{diag}(d_1,d_2,d_3)$ avec $d_1=a$ et $d_2=d_3=a+2c$, et $\tilde N=(n_{ij})$. L'égalité $D\tilde N=\tilde ND$ s'écrit coefficient par coefficient

$$(d_i-d_j)\,n_{ij}=0\qquad\text{pour tous } i,j$$

Comme $c\neq0$, on a $d_1\neq d_2=d_3$ : on obtient $n_{12}=n_{13}=n_{21}=n_{31}=0$, et les cinq autres coefficients sont libres. Les solutions de (E2) sont donc les matrices diagonales par blocs $\mathrm{diag}(\alpha,M)$ avec $M\in M_2(\mathbb{R})$ :

$$\boxed{\tilde N=\begin{pmatrix}n_{11}&0&0\\0&n_{22}&n_{23}\\0&n_{32}&n_{33}\end{pmatrix},\qquad (n_{11},n_{22},n_{23},n_{32},n_{33})\in\mathbb{R}^5}$$

### Q9
#### Solution

*(Exercice 1, 2)f)* D'après Q7 et Q8, les solutions de (E1) sont exactement les matrices

$$\boxed{N=P\begin{pmatrix}\alpha&0&0\\0&m_{11}&m_{12}\\0&m_{21}&m_{22}\end{pmatrix}P^{-1},\qquad (\alpha,m_{11},m_{12},m_{21},m_{22})\in\mathbb{R}^5}$$

### Q10
#### Solution

*(Exercice 1, 3)a)* On a la décomposition linéaire

$$M(a,b,c)=a\,I_3+b\,J+c\,K$$

avec

$$J=\begin{pmatrix}0&1&0\\1&0&0\\0&0&1\end{pmatrix},\qquad K=\begin{pmatrix}1&0&1\\0&2&0\\1&0&1\end{pmatrix}$$

Donc $F=\mathrm{Vect}(I_3,J,K)$ : c'est un sous-espace vectoriel de $M_3(\mathbb{R})$ (stable par combinaisons linéaires et contenant la matrice nulle).

### Q11
#### Solution

*(Exercice 1, 3)b)* L'application $(a,b,c)\mapsto M(a,b,c)$ est linéaire, et elle est injective car on lit directement $b=M_{12}$, $c=M_{13}$, puis $a=M_{11}-c$ sur les coefficients de la matrice. La famille $(I_3,J,K)$ est donc libre ; elle engendre $F$ par définition :

$$\boxed{\mathcal{B}_F=(I_3,\,J,\,K),\qquad \dim F=3}$$

### Q12
#### Solution

*(Exercice 1, 3)c)*

$$M(a,b,c)\begin{pmatrix}1\\1\\1\end{pmatrix}=\begin{pmatrix}a+c+b+c\\b+a+2c\\c+a+b+c\end{pmatrix}=(a+b+2c)\begin{pmatrix}1\\1\\1\end{pmatrix}$$

Donc $(1,1,1)^T$ est vecteur propre de $M(a,b,c)$ pour la valeur propre

$$\boxed{\lambda_1=a+b+2c}$$

### Q13
#### Solution

*(Exercice 1, 3)d)* $\chi_M(X)=\det(XI_3-M)$. L'opération élémentaire $C_1\leftarrow C_1+C_2+C_3$ fait apparaître $X-\lambda_1$ en facteur dans toute la première colonne (car $(1,1,1)^T$ est vecteur propre) :

$$\chi_M(X)=(X-\lambda_1)\det\begin{pmatrix}1&-b&-c\\1&X-a-2c&0\\1&0&X-a-b-c\end{pmatrix}$$

Puis $L_2\leftarrow L_2-L_1$ et $L_3\leftarrow L_3-L_1$ :

$$\chi_M(X)=(X-\lambda_1)\det\begin{pmatrix}X-a-2c+b&c\\b&X-a-b\end{pmatrix}$$

En posant $u=X-a$, le déterminant $2\times2$ vaut $u^2-2cu+bc-b^2$, dont le discriminant est $4c^2-4(bc-b^2)=4(b^2-bc+c^2)\geq0$ puisque $b^2-bc+c^2=\left(b-\frac{c}{2}\right)^2+\frac{3c^2}{4}$. D'où la forme factorisée

$$\boxed{\chi_M(X)=(X-a-b-2c)\Bigl[(X-a-c)^2-(b^2-bc+c^2)\Bigr]}$$

et les valeurs propres sont $a+b+2c$ et $a+c\pm\sqrt{b^2-bc+c^2}$.

### Q14
#### Solution

*(Exercice 1, 3)e)* Une valeur propre triple exige que les trois racines de $\chi_M$ soient égales. Les deux racines $a+c\pm\sqrt{b^2-bc+c^2}$ coïncident si et seulement si $b^2-bc+c^2=0$, c'est-à-dire $\left(b-\frac{c}{2}\right)^2+\frac{3c^2}{4}=0$, soit $b=c=0$ ; dans ce cas les trois valeurs propres valent $a$. Réciproquement, si $b=c=0$, alors $M(a,0,0)=aI_3$ admet $a$ pour valeur propre triple. Condition :

$$\boxed{b=0\ \text{et}\ c=0\quad(\text{valeur propre triple } a)}$$

Dans ce cas $M(a,0,0)=aI_3$ est déjà diagonale, donc diagonalisable :

$$\boxed{\text{Oui, } M(a,0,0)=aI_3 \text{ est diagonalisable}}$$

### Q15
#### Solution

*(Exercice 1, 3)f)* Une valeur propre double non triple signifie qu'exactement deux des trois racines coïncident. Si les deux racines $a+c\pm\sqrt{b^2-bc+c^2}$ coïncident, on retombe sur $b=c=0$, cas triple exclu ici. Il faut donc que $\lambda_1$ égale l'une d'elles :

$$a+b+2c=a+c\pm\sqrt{b^2-bc+c^2}\iff b+c=\pm\sqrt{b^2-bc+c^2}$$

En élevant au carré : $(b+c)^2=b^2-bc+c^2\iff 3bc=0$. Réciproquement, si $b=0$ et $c\neq0$, les valeurs propres sont $a+2c$, $a+c+|c|$, $a+c-|c|$ : double $a+2c$, simple $a$ ; si $c=0$ et $b\neq0$, double $a+b$, simple $a-b$. D'où la condition

$$\boxed{bc=0\ \text{et}\ (b,c)\neq(0,0)\quad\text{(exactement l'un des deux paramètres } b,c \text{ est nul)}}$$

## Exercice 2 — I. Sommes de référence

### Q16
#### Solution

*(Exercice 2, I.1)* Pour $q\in\,]-1,1[$, la série géométrique converge et

$$\boxed{S(q)=\sum_{n=0}^{+\infty}q^n=\frac{1}{1-q}}$$

### Q17
#### Solution

*(Exercice 2, I.2)* La série géométrique a un rayon de convergence égal à 1. Par le théorème de dérivation terme à terme des séries entières (licite à l'intérieur du disque de convergence), les séries dérivées ont même rayon 1, convergent absolument pour $|q|<1$, et

$$S_1(q)=\sum_{n=1}^{+\infty}nq^{n-1}=S'(q)=\frac{1}{(1-q)^2}$$

$$S_2(q)=\sum_{n=2}^{+\infty}n(n-1)q^{n-2}=S''(q)=\frac{2}{(1-q)^3}$$

### Q18
#### Solution

*(Exercice 2, I.3)* Pour $T$, on écrit $nq^n=q\cdot nq^{n-1}$, donc $T(q)=q\,(S_1(q)-1)$ (on retire le terme $n=1$, qui vaut $q$) :

$$T(q)=q\left(\frac{1}{(1-q)^2}-1\right)=\frac{q^2(2-q)}{(1-q)^2}$$

Pour $U$, on décompose $n^2=n(n-1)+n$, donc $U(q)=q^2S_2(q)+T(q)$ :

$$U(q)=\frac{2q^2}{(1-q)^3}+\frac{q^2(2-q)}{(1-q)^2}=\frac{q^2(q^2-3q+4)}{(1-q)^3}$$

$$\boxed{T(q)=\frac{q^2(2-q)}{(1-q)^2}}$$

$$\boxed{U(q)=\frac{q^2(q^2-3q+4)}{(1-q)^3}}$$

## Exercice 2 — II. Le jeu vidéo

### Q19
#### Solution

*(Exercice 2, II.1)* La partie s'arrête lorsqu'on traverse deux salles vides consécutives : il faut au moins 2 salles, donc $X\geq2$. Réciproquement, tout entier $n\geq2$ est atteint : l'événement $M_1\cap\cdots\cap M_{n-2}\cap\overline{M}_{n-1}\cap\overline{M}_n$ (monstres dans les salles $1$ à $n-2$, salles $n-1$ et $n$ vides) a pour probabilité $p^{n-2}(1-p)^2>0$ et réalise $(X=n)$. Donc

$$\boxed{X\text{ prend toutes les valeurs entières } n\geq2\quad (X\in\{2,3,4,\dots\})}$$

### Q20
#### Solution

*(Exercice 2, II.2)* « S'arrêter en $n$ » signifie : salles $n-1$ et $n$ vides, et aucune paire de salles vides consécutives avant. D'où :

$$(X=2)=\overline{M_1}\cap\overline{M_2}$$

$$(X=3)=M_1\cap\overline{M_2}\cap\overline{M_3}$$

$$(X=4)=M_2\cap\overline{M_3}\cap\overline{M_4}$$

$$(X=5)=(M_1\cup M_2)\cap M_3\cap\overline{M_4}\cap\overline{M_5}$$

### Q21
#### Solution

*(Exercice 2, II.3)* Par indépendance des $M_i$ (loi de Bernoulli de paramètre $p$, probabilité d'une salle vide : $1-p$) :

$$\boxed{P(X=2)=(1-p)^2}$$

$$\boxed{P(X=3)=p(1-p)^2}$$

$$\boxed{P(X=4)=p(1-p)^2}$$

$$\boxed{P(X=5)=\bigl(1-(1-p)^2\bigr)\,p\,(1-p)^2=p^2(2-p)(1-p)^2}$$

### Q22
#### Solution

*(Exercice 2, II.4)* Formule des probabilités totales avec le système complet $(M_1,\overline{M_1})$. Si $M_1$ est réalisé, la salle 1 n'est pas vide : la partie se poursuit à partir de la salle 2 comme une partie neuve, donc $X=1+X'$ où $X'$ est indépendante de $M_1$ et a même loi que $X$, d'où $P(X=n\mid M_1)=q_{n-1}$. Si $\overline{M_1}$ est réalisé et si de plus $\overline{M_2}$, alors $X=2$ ; si $\overline{M_1}\cap M_2$, la partie repart de la salle 3 comme une partie neuve, donc $X=2+X''$ avec $X''$ de même loi que $X$, d'où $P(X=n\mid\overline{M_1})=p\,q_{n-2}$ pour $n\geq4$. Ainsi, pour $n\geq4$ :

$$q_n=p\,q_{n-1}+(1-p)\,p\,q_{n-2}$$

$$\boxed{a=p,\qquad b=p(1-p)}$$

### Q23
#### Solution

*(Exercice 2, II.5)a)* Pour $p=\frac13$, on a $a=\frac13$ et $b=\frac13\times\frac23=\frac29$, donc

$$\boxed{\forall n\geq4,\quad q_n=\frac13\,q_{n-1}+\frac29\,q_{n-2}}$$

### Q24
#### Solution

*(Exercice 2, II.5)b)* Équation caractéristique de la récurrence : $r^2=\frac13 r+\frac29$, soit $9r^2-3r-2=0$, de racines $r=\frac23$ et $r=-\frac13$. Donc $q_n=A\left(\frac23\right)^n+B\left(-\frac13\right)^n$. Les conditions initiales $q_2=\frac49$ et $q_3=\frac4{27}$ donnent $4A+B=4$ et $8A-B=4$, d'où $A=\frac23$, $B=\frac43$. Finalement

$$\boxed{\forall n\geq2,\quad q_n=\frac{2^{n+1}+4(-1)^n}{3^{n+1}}}$$

(On vérifie que $\sum_{n\geq2}q_n=1$.)

### Q25
#### Solution

*(Exercice 2, II.6)* Comme $X\geq2$ est à valeurs entières et que $\sum n q_n$ converge (termes en $n(2/3)^n$) :

$$E(X)=\sum_{n=2}^{+\infty}n\,q_n=\sum_{n=2}^{+\infty}n\left(\frac23\right)^{n+1}+\frac43\sum_{n=2}^{+\infty}n\left(-\frac13\right)^n$$

$$E(X)=\frac23\,T\!\left(\frac23\right)+\frac43\,T\!\left(-\frac13\right)=\frac23\times\frac{16}{3}+\frac43\times\frac{7}{48}=\frac{32}{9}+\frac{7}{36}$$

$$\boxed{E(X)=\frac{15}{4}=3{,}75}$$

En moyenne, il faut traverser $\frac{15}{4}=3{,}75$ salles pour terminer une partie.

### Q26
#### Solution

*(Exercice 2, II.7)* De même, avec $U$ de I.3 :

$$E(X^2)=\sum_{n=2}^{+\infty}n^2q_n=\frac23\,U\!\left(\frac23\right)+\frac43\,U\!\left(-\frac13\right)=\frac23\times\frac{88}{3}+\frac43\times\frac{23}{96}=\frac{176}{9}+\frac{23}{72}=\frac{159}{8}$$

$$V(X)=E(X^2)-E(X)^2=\frac{159}{8}-\left(\frac{15}{4}\right)^2=\frac{159}{8}-\frac{225}{16}$$

$$\boxed{V(X)=\frac{93}{16}}$$

## Problème — I. Étude de ch et sh

### Q27
#### Solution

*(Problème, I.1)* Pour tout $x\in\mathbb{R}$ :

$$\mathrm{ch}(-x)=\frac{e^{-x}+e^{x}}{2}=\mathrm{ch}(x)$$

$$\mathrm{sh}(-x)=\frac{e^{-x}-e^{x}}{2}=-\mathrm{sh}(x)$$

Donc **ch est paire et sh est impaire**.

### Q28
#### Solution

*(Problème, I.2)*

$$\mathrm{ch}^2(x)-\mathrm{sh}^2(x)=\frac{(e^x+e^{-x})^2-(e^x-e^{-x})^2}{4}=\frac{4}{4}=1$$

$$\boxed{\forall x\in\mathbb{R},\quad \mathrm{ch}^2(x)-\mathrm{sh}^2(x)=1}$$

### Q29
#### Solution

*(Problème, I.3)* ch et sh sont $C^\infty$ sur $\mathbb{R}$ (composées de la fonction exp) et

$$\mathrm{ch}'(x)=\frac{e^x-e^{-x}}{2}=\mathrm{sh}(x)$$

$$\mathrm{sh}'(x)=\frac{e^x+e^{-x}}{2}=\mathrm{ch}(x)$$

### Q30
#### Solution

*(Problème, I.4)* $\mathrm{sh}'=\mathrm{ch}>0$ sur $\mathbb{R}$ : sh est **strictement croissante** sur $\mathbb{R}$, avec $\mathrm{sh}(0)=0$. De plus

$$\lim_{x\to-\infty}\mathrm{sh}(x)=-\infty$$

$$\lim_{x\to+\infty}\mathrm{sh}(x)=+\infty$$

### Q31
#### Solution

*(Problème, I.5)* $\mathrm{ch}'=\mathrm{sh}$ : ch est strictement décroissante sur $\left]-\infty,0\right]$, strictement croissante sur $\left[0,+\infty\right[$, avec un minimum $\mathrm{ch}(0)=1$. De plus

$$\lim_{x\to-\infty}\mathrm{ch}(x)=+\infty$$

$$\lim_{x\to+\infty}\mathrm{ch}(x)=+\infty$$

## Problème — II. Courbe paramétrée

### Q32
#### Solution

*(Problème, II.1)* ch est paire et sh impaire : le point de paramètre $-t$ est $(x(t),-y(t))$. La courbe $\Gamma$ est donc **symétrique par rapport à l'axe $(O,\vec i)$** (l'axe des abscisses), et l'on peut réduire l'étude à $t\in I=\left[0,+\infty\right[$.

$$\boxed{I=[0,+\infty[,\qquad \Gamma \text{ symétrique par rapport à } (O,\vec i)}$$

### Q33
#### Solution

*(Problème, II.2)* $x'(t)=a\,\mathrm{sh}(t)$ et $y'(t)=b\,\mathrm{ch}(t)$. Un point stationnaire exigerait $x'(t)=y'(t)=0$, soit $\mathrm{sh}(t)=0$ et $\mathrm{ch}(t)=0$, impossible car $\mathrm{ch}\geq1$. En fait

$$x'(t)^2+y'(t)^2=a^2\mathrm{sh}^2(t)+b^2\mathrm{ch}^2(t)\geq b^2>0$$

$$\boxed{\Gamma \text{ n'admet pas de point stationnaire}}$$

### Q34
#### Solution

*(Problème, II.3)* Pour $t\in[0,+\infty[$ : $x'(t)=a\,\mathrm{sh}(t)\geq0$ (nul en $t=0$ seulement) et $y'(t)=b\,\mathrm{ch}(t)>0$. Tableau des variations simultanées :

| $t$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $x'(t)$ | $0$ | $+$ | $+$ |
| $x(t)$ | $a$ | $\nearrow$ | $+\infty$ |
| $y'(t)$ | | $+$ | $+$ |
| $y(t)$ | $0$ | $\nearrow$ | $+\infty$ |

### Q35
#### Solution

*(Problème, II.4)a)* Soit $M=(a\,\mathrm{ch}(t), b\,\mathrm{sh}(t))\in\Gamma$, avec $c=\sqrt{a^2+b^2}$ et $e=\frac ca$. En utilisant $\mathrm{ch}^2-\mathrm{sh}^2=1$ et $c^2=a^2+b^2$ :

$$MF^2=(a\,\mathrm{ch}(t)-c)^2+b^2\mathrm{sh}^2(t)=c^2\mathrm{ch}^2(t)-2ac\,\mathrm{ch}(t)+a^2=(c\,\mathrm{ch}(t)-a)^2$$

Comme $c\,\mathrm{ch}(t)\geq c>a$, on a $c\,\mathrm{ch}(t)-a>0$, donc $MF=c\,\mathrm{ch}(t)-a$. D'autre part $H$, projeté orthogonal de $M$ sur $\Delta$, a pour abscisse $\frac{a^2}{c}$, donc

$$MH=x-\frac{a^2}{c}=a\,\mathrm{ch}(t)-\frac{a^2}{c}=\frac{a}{c}\bigl(c\,\mathrm{ch}(t)-a\bigr)$$

$$e\cdot MH=\frac{c}{a}\times\frac{a}{c}\bigl(c\,\mathrm{ch}(t)-a\bigr)=c\,\mathrm{ch}(t)-a=MF$$

$$\boxed{\forall M\in\Gamma,\quad MF=e\cdot MH}$$

### Q36
#### Solution

*(Problème, II.4)b)* Soit $M(x,y)$ vérifiant $x\geq a$, $MF=e\cdot MH$ avec $H$ projeté orthogonal sur $\Delta$. Comme $x\geq a>\frac{a^2}{c}$ (car $c>a$), on a $MH=x-\frac{a^2}{c}$, et l'égalité s'écrit

$$MF=\frac{c}{a}\left(x-\frac{a^2}{c}\right)=\frac{c}{a}x-a$$

En élevant au carré, $(x-c)^2+y^2=\left(\frac{c}{a}x-a\right)^2$, ce qui se simplifie (avec $c^2=a^2+b^2$) en

$$\frac{x^2}{a^2}-\frac{y^2}{b^2}=1$$

Puisque $x\geq a$, la fonction ch réalise une bijection strictement croissante de $[0,+\infty[$ sur $[1,+\infty[$, donc il existe un unique $t\in[0,+\infty[$ tel que $x=a\,\mathrm{ch}(t)$. Alors $y^2=b^2(\mathrm{ch}^2(t)-1)=b^2\mathrm{sh}^2(t)$, donc $y=\pm b\,\mathrm{sh}(t)$, c'est-à-dire $M=(a\,\mathrm{ch}(t), b\,\mathrm{sh}(t))$ ou $M=(a\,\mathrm{ch}(-t), b\,\mathrm{sh}(-t))$. Dans les deux cas :

$$\boxed{M\in\Gamma}$$

### Q37
#### Solution

*(Problème, II.4)c)* Ici $a=1$, $b=3$, donc $c=\sqrt{10}$, $e=\sqrt{10}$, $F=(\sqrt{10},0)$ et $\Delta: x=\frac{1}{\sqrt{10}}$. **Méthode de construction point par point** : pour chaque réel $r\geq 1-\frac{1}{\sqrt{10}}$, on trace la droite verticale $x=\frac{1}{\sqrt{10}}+r$ (parallèle à $\Delta$, à distance $r$ de $\Delta$) et le cercle de centre $F$ et de rayon $e\cdot r=\sqrt{10}\,r$ ; leurs points d'intersection sont des points de $\Gamma$, symétriques deux à deux par rapport à $(O,\vec i)$. En faisant varier $r$ (le sommet $(1,0)$ correspond à $r=1-\frac{1}{\sqrt{10}}$), on obtient $\Gamma$ point par point, sans calculer de coordonnées $( \mathrm{ch}(t), 3\,\mathrm{sh}(t))$.

## Problème — III. Étude de th

### Q38
#### Solution

*(Problème, III.1)* Pour tout $x\in\mathbb{R}$, $\mathrm{ch}(x)\geq1>0$ : le quotient $\mathrm{th}=\frac{\mathrm{sh}}{\mathrm{ch}}$ est bien défini sur $\mathbb{R}$. ch et sh sont $C^\infty$ sur $\mathbb{R}$ et ch ne s'annule pas, donc

$$\boxed{\text{th est de classe } C^\infty \text{ sur } \mathbb{R}}$$

### Q39
#### Solution

*(Problème, III.2)* $\mathrm{th}'=\frac{1}{\mathrm{ch}^2}>0$ (voir Q40) : th est strictement croissante sur $\mathbb{R}$, avec $\mathrm{th}(0)=0$. De plus

$$\lim_{x\to-\infty}\mathrm{th}(x)=\lim_{x\to-\infty}\frac{e^x-e^{-x}}{e^x+e^{-x}}=-1$$

$$\lim_{x\to+\infty}\mathrm{th}(x)=\lim_{x\to+\infty}\frac{e^x-e^{-x}}{e^x+e^{-x}}=1$$

### Q40
#### Solution

*(Problème, III.3)a)* En dérivant le quotient et en utilisant $\mathrm{ch}^2-\mathrm{sh}^2=1$ :

$$\mathrm{th}'(x)=\frac{\mathrm{ch}^2(x)-\mathrm{sh}^2(x)}{\mathrm{ch}^2(x)}=\frac{1}{\mathrm{ch}^2(x)}=1-\mathrm{th}^2(x)$$

$$\boxed{\forall x\in\mathbb{R},\quad \mathrm{th}'(x)=1-\mathrm{th}^2(x)}$$

### Q41
#### Solution

*(Problème, III.3)b)* On a $\mathrm{th}^{(n+1)}=(\mathrm{th}')^{(n)}=(1-\mathrm{th}^2)^{(n)}=-(\mathrm{th}^2)^{(n)}$. La formule de Leibniz appliquée à $\mathrm{th}^2=\mathrm{th}\times\mathrm{th}$ donne

$$\boxed{\mathrm{th}^{(n+1)}(x)=-\sum_{k=0}^{n}\binom{n}{k}\mathrm{th}^{(k)}(x)\,\mathrm{th}^{(n-k)}(x)}$$

### Q42
#### Solution

*(Problème, III.4)* En évaluant en $x=0$ et avec $a_k=\frac{\mathrm{th}^{(k)}(0)}{k!}$ :

$$\mathrm{th}^{(n+1)}(0)=-\sum_{k=0}^{n}\binom{n}{k}k!\,a_k\,(n-k)!\,a_{n-k}=-n!\sum_{k=0}^{n}a_k a_{n-k}$$

Comme $a_{n+1}=\frac{\mathrm{th}^{(n+1)}(0)}{(n+1)!}$, on obtient

$$\boxed{\forall n\in\mathbb{N},\quad a_{n+1}=-\frac{1}{n+1}\sum_{k=0}^{n}a_k a_{n-k}}$$

### Q43
#### Solution

*(Problème, III.5)* th est impaire ; la dérivée d'une fonction impaire est paire, et la dérivée d'une fonction paire est impaire : par récurrence, $\mathrm{th}^{(2n)}$ est impaire pour tout $n$. Une fonction impaire dérivable s'annule en 0, donc

$$\boxed{\forall n\in\mathbb{N},\quad \mathrm{th}^{(2n)}(0)=0\quad\text{et}\quad a_{2n}=0}$$

### Q44
#### Solution

*(Problème, III.6)a)* Le développement en série entière de th en 0 s'écrit avec les $a_n$ ; d'après Q43 seuls les termes impairs subsistent :

$$\boxed{\mathrm{th}(x)=\sum_{n=0}^{+\infty}a_n x^n=\sum_{n=0}^{+\infty}a_{2n+1}\,x^{2n+1}}$$

### Q45
#### Solution

*(Problème, III.6)b)* On a $a_0=\mathrm{th}(0)=0$ et $a_1=\mathrm{th}'(0)=1-\mathrm{th}^2(0)=1$. La récurrence de Q42 donne successivement $a_2=0$, $a_3=-\frac13$, $a_4=0$, $a_5=\frac{2}{15}$ (par exemple $a_5=-\frac15(2a_1a_3)=\frac{2}{15}$). Le DL à l'ordre 5 en 0 est donc

$$\boxed{\mathrm{th}(x)=x-\frac{x^3}{3}+\frac{2x^5}{15}+o(x^5)}$$

avec $b_0=0$, $b_1=1$, $b_2=0$, $b_3=-\frac13$, $b_4=0$, $b_5=\frac{2}{15}$.

## Problème — IV. Fonction définie par morceaux

### Q46
#### Solution

*(Problème, IV.1)* Sur $\mathbb{R}^*$, $f$ est continue comme quotient de fonctions continues (ch $>0$). En 0 : comme $\mathrm{ch}(x)-1\sim\frac{x^2}{2}$ au voisinage de 0,

$$f(x)=\frac{\ln(\mathrm{ch}(x))}{x}=\frac{\ln(\mathrm{ch}(x))}{\mathrm{ch}(x)-1}\times\frac{\mathrm{ch}(x)-1}{x}\xrightarrow[x\to0]{}1\times\mathrm{ch}'(0)=0=f(0)$$

car $\mathrm{ch}'(0)=\mathrm{sh}(0)=0$. Donc

$$\boxed{f\text{ est continue sur } \mathbb{R}}$$

### Q47
#### Solution

*(Problème, IV.2)* Le taux d'accroissement en 0 vaut

$$\frac{f(x)-f(0)}{x}=\frac{\ln(\mathrm{ch}(x))}{x^2}=\frac{\ln(\mathrm{ch}(x))}{\mathrm{ch}(x)-1}\times\frac{\mathrm{ch}(x)-1}{x^2}\xrightarrow[x\to0]{}1\times\frac12=\frac12$$

car $\mathrm{ch}(x)-1\sim\frac{x^2}{2}$ (car $\mathrm{ch}'(0)=0$, $\mathrm{ch}''(0)=1$). Donc f est dérivable en 0 et

$$\boxed{f'(0)=\frac12}$$

### Q48
#### Solution

*(Problème, IV.3)* Sur $\mathbb{R}^*$, f est dérivable et

$$f'(x)=\frac{x\,\mathrm{th}(x)-\ln(\mathrm{ch}(x))}{x^2}$$

Au voisinage de 0, $\ln(\mathrm{ch}(x))=\frac{x^2}{2}-\frac{x^4}{12}+o(x^4)$ et $x\,\mathrm{th}(x)=x^2-\frac{x^4}{3}+o(x^4)$, donc

$$f'(x)=\frac{\frac{x^2}{2}-\frac{x^4}{4}+o(x^4)}{x^2}=\frac12-\frac{x^2}{4}+o(x^2)\xrightarrow[x\to0]{}\frac12=f'(0)$$

Ainsi $f'$ est continue en 0, et sur $\mathbb{R}^*$ elle est continue : f est de classe $C^1$ sur $\mathbb{R}$.

$$\boxed{f\text{ est de classe } C^1 \text{ sur } \mathbb{R}}$$

### Q49
#### Solution

*(Problème, IV.4)a)* ch est $C^\infty$ et strictement positive, donc $\ln\circ\mathrm{ch}$ est définie et dérivable sur $\mathbb{R}$, avec

$$(\ln\circ\mathrm{ch})'(x)=\frac{\mathrm{ch}'(x)}{\mathrm{ch}(x)}=\mathrm{th}(x)$$

### Q50
#### Solution

*(Problème, IV.4)b)* La fonction $\ln\circ\mathrm{ch}$ est analytique en 0, de rayon de convergence $R=\frac{\pi}{2}$ : les zéros complexes de ch sont les $i\left(\frac{\pi}{2}+k\pi\right)$, $k\in\mathbb{Z}$, dont les plus proches de 0 sont $\pm i\frac{\pi}{2}$. Comme $\ln\circ\mathrm{ch}$ est paire, son DSE ne contient que des puissances paires :

$$\ln(\mathrm{ch}(x))=\sum_{n=1}^{+\infty}\gamma_n x^{2n}\quad\text{pour } |x|<\frac{\pi}{2}$$

En divisant par $x$ (et en prolongeant par continuité en 0), sur $J=\left]-\frac{\pi}{2},\frac{\pi}{2}\right[$ :

$$\boxed{f(x)=\sum_{n=1}^{+\infty}\gamma_n x^{2n-1}\quad\text{sur } J=\left]-\frac{\pi}{2},\frac{\pi}{2}\right[}$$

f est donc égale sur $J$ (non réduit à un point) à la somme d'une série entière convergente (de rayon $\frac{\pi}{2}$).

### Q51
#### Solution

*(Problème, IV.4)c)* Sur $J=\left]-\frac{\pi}{2},\frac{\pi}{2}\right[$, f est somme d'une série entière, donc analytique, en particulier $C^\infty$. Sur $\mathbb{R}^*$, f est le quotient de deux fonctions $C^\infty$ ($\ln\circ\mathrm{ch}$ et $x$), avec dénominateur non nul, donc $C^\infty$. Ces deux ouverts recouvrent $\mathbb{R}$ :

$$\boxed{f\text{ est de classe } C^\infty \text{ sur } \mathbb{R}}$$

### Q52
#### Solution

*(Problème, IV.5)a)* En factorisant par $e^x$ : $\mathrm{ch}(x)=\frac{e^x}{2}\left(1+e^{-2x}\right)$, donc

$$\ln(\mathrm{ch}(x))=x-\ln2+\ln\left(1+e^{-2x}\right)=x-\ln2+e^{-2x}-\frac{e^{-4x}}{2}+o\left(e^{-4x}\right)$$

puis, en divisant par $x$ :

$$f(x)=1-\frac{\ln2}{x}+\frac{e^{-2x}}{x}-\frac{e^{-4x}}{2x}+o\left(\frac{e^{-4x}}{x}\right)$$

C'est la forme annoncée $f(x)=c_1+\frac{c_2}{x}+c_3\frac{e^{-\alpha x}}{x}+o\left(\frac{e^{-\alpha x}}{x}\right)$ avec

$$\boxed{c_1=1,\qquad c_2=-\ln2,\qquad c_3=1,\qquad \alpha=2}$$

### Q53
#### Solution

*(Problème, IV.5)b)* D'après Q52,

$$\boxed{\lim_{x\to+\infty}f(x)=c_1=1}$$

### Q54
#### Solution

*(Problème, IV.6)* La fonction $1-f$ est continue sur $[0,+\infty[$ (valeur 1 en 0), et pour $x>0$ on a $\mathrm{ch}(x)<e^x$ donc $f(x)<1$ : l'intégrande est positive. Au voisinage de $+\infty$, d'après Q52 :

$$1-f(x)=\frac{\ln2}{x}-\frac{e^{-2x}}{x}+o\left(\frac{e^{-2x}}{x}\right)\sim\frac{\ln2}{x}$$

Or $\int_1^{+\infty}\frac{dx}{x}$ diverge (critère de Riemann, exposant 1) : par équivalence de fonctions positives, l'intégrale généralisée diverge vers $+\infty$ :

$$\boxed{\int_0^{+\infty}\bigl(1-f(x)\bigr)\,dx=+\infty\quad\text{(intégrale divergente)}}$$

## Bilan

- **Exercice 1** : $\det(A-5I_3)=-4(\alpha-1)$ donne $\alpha=1$ unique ; $\chi_A(X)=(X-1)(X-5)(X-7)$, trois valeurs propres simples donc $A$ diagonalisable. $\mathrm{Sp}(B)=\{a,a+2c\}$ ($a+2c$ double), $B$ symétrique donc diagonalisable, $P$ formée des vecteurs propres $(1,0,-1)$, $(1,0,1)$, $(0,1,0)$, $D=\mathrm{diag}(a,a+2c,a+2c)$ ; le commutant $BN=NB$ se lit après réduction : $\tilde N$ diagonale par blocs $\mathrm{diag}(\alpha,M)$, $M\in M_2(\mathbb{R})$, et $N=P\tilde NP^{-1}$. $F=\mathrm{Vect}(I_3,J,K)$, $\dim F=3$ ; $(1,1,1)^T$ vecteur propre pour $\lambda_1=a+b+2c$ ; $\chi_M(X)=(X-a-b-2c)[(X-a-c)^2-(b^2-bc+c^2)]$ ; valeur propre triple ssi $b=c=0$ (alors $M=aI_3$, diagonalisable) ; valeur propre double non triple ssi $bc=0$ et $(b,c)\neq(0,0)$.
- **Exercice 2** : $S=\frac{1}{1-q}$, $S_1=\frac{1}{(1-q)^2}$, $S_2=\frac{2}{(1-q)^3}$, $T(q)=\frac{q^2(2-q)}{(1-q)^2}$, $U(q)=\frac{q^2(q^2-3q+4)}{(1-q)^3}$. $X\in\{2,3,\dots\}$ ; $q_n=p\,q_{n-1}+p(1-p)\,q_{n-2}$ pour $n\geq4$ (probabilités totales sur $M_1,\overline{M_1}$) ; pour $p=\frac13$ : $q_n=\frac{2^{n+1}+4(-1)^n}{3^{n+1}}$, $E(X)=\frac{15}{4}$, $V(X)=\frac{93}{16}$.
- **Problème** : ch paire, sh impaire, $\mathrm{ch}^2-\mathrm{sh}^2=1$, $\mathrm{ch}'=\mathrm{sh}$, $\mathrm{sh}'=\mathrm{ch}$ ; $\Gamma$ symétrique de $(O,\vec i)$, sans point stationnaire, c'est la branche $x\geq a$ de l'hyperbole $\frac{x^2}{a^2}-\frac{y^2}{b^2}=1$, de foyer $F(c,0)$ et directrice $x=\frac{a^2}{c}$ ($c=\sqrt{a^2+b^2}$, $e=\frac ca$) : $MF=e\cdot MH$, construction point par point par cercles $(F,e\,r)$ et droites parallèles à $\Delta$. th est $C^\infty$, strictement croissante de $-1$ à $+1$, $\mathrm{th}'=1-\mathrm{th}^2$, $a_{n+1}=-\frac{1}{n+1}\sum_{k=0}^n a_k a_{n-k}$, $a_{2n}=0$, $\mathrm{th}(x)=x-\frac{x^3}{3}+\frac{2x^5}{15}+o(x^5)$. $f(x)=\frac{\ln(\mathrm{ch}(x))}{x}$ prolongée par 0 est continue, $C^1$ ($f'(0)=\frac12$) puis $C^\infty$ (série entière sur $\left]-\frac{\pi}{2},\frac{\pi}{2}\right[$) ; en $+\infty$, $f(x)=1-\frac{\ln2}{x}+\frac{e^{-2x}}{x}+o\left(\frac{e^{-2x}}{x}\right)$, $\lim f=1$, et $\int_0^{+\infty}(1-f(x))\,dx$ diverge ($1-f(x)\sim\frac{\ln2}{x}$).
- **Limite** : la formule de II.5)b, dont les exposants sont perdus dans l'extraction texte, a été reconstruite en solution unique de la récurrence (voir la revue).
