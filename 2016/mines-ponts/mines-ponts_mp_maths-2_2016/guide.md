# Mines-Ponts MP — Maths 2 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Problème d'analyse en quatre parties, consacré au **théorème taubérien de Hardy–Littlewood–Karamata** (Mines-Ponts MP, deuxième épreuve de mathématiques, session 2016, durée 4 h, calculatrice et ordinateur interdits). Dans tout le problème, $I=]0,+\infty[$.

**Découpage et notions mobilisées** — 21 questions en quatre parties :

- **Partie A (Q1–Q6)** — intégrale à paramètre $F(x)=\int_0^{+\infty}\frac{e^{-u}}{\sqrt u\,(u+x)}\,du$ : intégrabilité, domaine de définition, classe $C^1$ (théorème de dérivation sous le signe somme), équation différentielle $xF'(x)-(x-\frac12)F(x)=-K$, puis calcul de $K=\int_0^{+\infty}\frac{e^{-u}}{\sqrt u}\,du=\sqrt\pi$. Outils : critère de Riemann, changement de variable, convergences monotone et dominée, $\Gamma(1/2)$.
- **Partie B (Q7–Q11)** — séries de fonctions $f(x)=\sum_{n\ge1}\frac{e^{-nx}}{\sqrt n}$, $g(x)=\sum_{n\ge0}\sqrt n\,e^{-nx}$ : convergence normale, comparaison série/intégrale, série double (Tonelli), équivalents en $0$ : $f(x)\sim\sqrt{\pi/x}$, $g(x)\sim\frac{\sqrt\pi}{2x^{3/2}}$.
- **Partie C (Q12–Q15)** — séries associées à des parties $A\subseteq\mathbb N$ : domaine $I_A$, identité de sommation double, densité $\Phi(A)=\lim_{x\to0^+}x f_A(x)$ ; applications aux carrés ($A_1$, $\Phi(A_1)=0$) et aux sommes de deux carrés ($A_2$, $\Phi(A_2)\le\pi/4$).
- **Partie D (Q16–Q21)** — le théorème taubérien : sous $\alpha_n\ge0$ et $x\sum\alpha_n e^{-nx}\to\ell$, on a $\frac1N\sum_{k=0}^N\alpha_k\to\ell$. Outils : théorème de Weierstrass, norme infinie, formes linéaires continues, fonctions continues par morceaux et indicatrices, encadrement par des « chapeaux » $g^\pm$.

**Difficulté et gestion du temps** : 4 h pour 21 questions, soit environ 11 minutes par question. Les questions rapides à ne pas manquer : Q1, Q2, Q7, Q12, Q16 (points quasi immédiats) ; Q9, Q10, Q13 (méthodes standard) ; Q20–Q21 (le cœur du sujet, bien guidé par les questions précédentes). Les questions délicates sont Q4 (l'équation différentielle, qui demande le bon changement de variable), Q6 (les deux limites de $G$), Q18–Q19 (passage des polynômes aux fonctions continues puis par morceaux). **Gestion du temps** : commencer par la partie A en entier (elle fournit $K=\sqrt\pi$ utile partout), puis B, puis C, et garder du temps pour D qui réutilise tout.

**Lecture de la source** : extraction texte de PDF ; quatre formules ambiguës ont été résolues par cohérence interne et vérifiées par le calcul (détail dans la revue) : le radical de $F$ ne porte que sur $u$ ; le « $x-12$ » de la Q4 se lit $x-\frac12$ ; l'hypothèse de la partie D et la définition de $\Delta$ comportent un facteur $x$ ; l'équivalent de la Q11 se lit $\frac{\sqrt\pi}{2x^{3/2}}$. Aucune figure dans ce sujet.

## Partie A — Une intégrale à paramètre

Cette partie fait calculer une constante classique ($K=\sqrt\pi$) en faisant d'abord établir une équation différentielle satisfaite par $F$. **Rappels de cours** : critère de Riemann ($u^{-a}$ intégrable en $0$ ssi $a<1$) ; théorème de dérivation sous le signe somme (domination locale de la dérivée partielle par une fonction intégrable) ; théorèmes de convergence monotone et de convergence dominée ; changement de variable dans une intégrale impropre ; $\int_0^{+\infty}e^{-t}t^{-1/2}\,dt=\Gamma(1/2)=\sqrt\pi$.

### Q1
> [!INDICATION]
> Séparer l'étude au voisinage de $0$ et au voisinage de $+\infty$ ; utiliser le critère de Riemann en $0$ et une comparaison à l'exponentielle en $+\infty$.

#### Solution
La fonction $\psi:u\mapsto e^{-u}/\sqrt u$ est positive et continue sur $I$. Au voisinage de $0$, $\psi(u)\sim u^{-1/2}$ et $\int_0^1 u^{-1/2}\,du$ converge (critère de Riemann, $\frac12<1$). Au voisinage de $+\infty$, $\psi(u)\le e^{-u}$ pour $u\ge1$ et $\int_1^{+\infty}e^{-u}\,du$ converge. Donc $\psi$ est intégrable sur $I$.

> [!METHODE]
> Pour l'intégrabilité d'une fonction positive sur $]0,+\infty[$, toujours couper en $]0,1]$ et $[1,+\infty[$ et comparer des deux côtés.

### Q2
> [!INDICATION]
> L'intégrande doit être bien définie et intégrable : regarder le signe de $u+x$, le comportement en $u=0$ et l'éventuel pôle intérieur.

> [!INDICATION]
> Discuter selon le signe de $x$ : $x>0$, $x=0$, $x<0$. Pour $x<0$, penser au pôle en $u=-x$ ; pour $x=0$, au comportement $\frac{e^{-u}}{u}$ en $0$.

#### Solution
Si $x>0$ : au voisinage de $0$, $\frac{e^{-u}}{\sqrt u(u+x)}\sim\frac{1}{x\sqrt u}$, intégrable ; au voisinage de $+\infty$, $\frac{e^{-u}}{\sqrt u(u+x)}\le\frac{e^{-u}}{x\sqrt u}$, intégrable. Donc $F(x)$ existe. Si $x=0$ : $\frac{e^{-u}}{u}\sim\frac1u$ en $0$, non intégrable. Si $x<0$ : pôle non intégrable en $u=-x$.

$$\boxed{F\text{ est définie si et seulement si }x\in I=]0,+\infty[}$$

### Q3
> [!INDICATION]
> Appliquer le théorème de dérivation sous le signe somme sur chaque segment $[a,b]\subset I$ : calculer la dérivée partielle de l'intégrande par rapport à $x$, puis la dominer par une fonction intégrable indépendante de $x\in[a,b]$.

> [!INDICATION]
> Pour la classe $C^1$ (et pas seulement dérivable), montrer en plus que l'expression intégrale obtenue pour $F'$ est continue en $x$, par le même type de domination.

#### Solution
Soient $0<a<b$. Pour $x\in[a,b]$ :
$$\left|\frac{\partial}{\partial x}\frac{e^{-u}}{\sqrt u\,(u+x)}\right|=\frac{e^{-u}}{\sqrt u\,(u+x)^2}\le\frac{e^{-u}}{\sqrt u\,(u+a)^2}$$
et $u\mapsto\frac{e^{-u}}{\sqrt u(u+a)^2}$ est intégrable sur $I$ (en $0$ : $\sim\frac{1}{a^2\sqrt u}$ ; en $+\infty$ : $\le\frac{e^{-u}}{a^2\sqrt u}$). Par le théorème de dérivation sous le signe somme, $F$ est dérivable sur $[a,b]$ et :
$$F'(x)=-\int_0^{+\infty}\frac{e^{-u}}{\sqrt u\,(u+x)^2}\,du$$
Le même argument montre que $F'$ est continue. Ceci valant pour tous $0<a<b$, $F\in C^1(I)$ avec la formule ci-dessus.

> [!PIEGE]
> Une domination valable seulement au voisinage d'un point ne suffit pas : il faut une domination uniforme sur chaque compact $[a,b]\subset I$ (c'est pourquoi on introduit $a>0$, qui « éloigne » de la singularité en $0$).

### Q4
> [!INDICATION]
> Le mélange $xF'(x)-(x-\frac12)F(x)$ suggère de faire apparaître une seule échelle : poser $u=xt$ dans $F(x)$ (et non dériver brutalement l'intégrale en $u$), puis exprimer $F'$ dans cette nouvelle écriture.

> [!INDICATION]
> Après le changement de variable, dériver l'expression obtenue, puis regrouper $xF'-(x-\frac12)F$ : les deux intégrales se combinent en une seule, que le changement $s=xt$ identifie à $K$.

#### Solution
Par le changement de variable $u=xt$ ($x>0$) :
$$F(x)=\int_0^{+\infty}\frac{e^{-xt}}{\sqrt{xt}\,x(t+1)}\,x\,dt=\frac{1}{\sqrt x}\int_0^{+\infty}\frac{e^{-xt}}{\sqrt t\,(t+1)}\,dt$$
D'où, en dérivant (Q3) :
$$F'(x)=-\frac{1}{2x^{3/2}}\int_0^{+\infty}\frac{e^{-xt}}{\sqrt t\,(t+1)}\,dt-\frac{1}{\sqrt x}\int_0^{+\infty}\frac{\sqrt t\,e^{-xt}}{t+1}\,dt$$
En combinant avec $(x-\frac12)F(x)=\frac{x-1/2}{\sqrt x}\int_0^{+\infty}\frac{e^{-xt}}{\sqrt t(t+1)}\,dt$, les deux intégrales se regroupent :
$$xF'(x)-\Big(x-\frac12\Big)F(x)=-\sqrt x\int_0^{+\infty}\frac{e^{-xt}}{\sqrt t}\left(\frac{1}{t+1}+\frac{t}{t+1}\right)dt=-\sqrt x\int_0^{+\infty}\frac{e^{-xt}}{\sqrt t}\,dt$$
Enfin, avec $s=xt$ : $\int_0^{+\infty}\frac{e^{-xt}}{\sqrt t}\,dt=\frac{1}{\sqrt x}\int_0^{+\infty}\frac{e^{-s}}{\sqrt s}\,ds=\frac{K}{\sqrt x}$. Donc :

$$\boxed{xF'(x)-\Big(x-\frac12\Big)F(x)=-K\qquad(x\in I)}$$

> [!METHODE]
> Face à une combinaison $xF'(x)+b(x)F(x)$, penser au facteur intégrant (ici $\sqrt x\,e^{-x}$, qui apparaîtra en Q5) ou à un changement de variable qui rend l'équation homogène en échelle.

### Q5
> [!INDICATION]
> Dériver $G(x)=\sqrt x\,e^{-x}F(x)$ en faisant apparaître la combinaison de la Q4 ; conclure par primitive.

#### Solution
$G'(x)=\frac{e^{-x}}{\sqrt x}\Big(xF'(x)+(\frac12-x)F(x)\Big)=-\frac{K\,e^{-x}}{\sqrt x}$ d'après Q4. La fonction $x\mapsto G(x)+K\int_0^x\frac{e^{-t}}{\sqrt t}\,dt$ est donc de dérivée nulle sur l'intervalle $I$ :

$$\boxed{\exists C\in\mathbb R,\quad\forall x\in I,\quad G(x)=C-K\int_0^x\frac{e^{-t}}{\sqrt t}\,dt}$$

### Q6
> [!INDICATION]
> Pour la limite en $0$ : écrire $\sqrt x\,F(x)$ avec $u=xt$ et utiliser la convergence monotone quand $x\downarrow0$ ; reconnaître $\int_0^{+\infty}\frac{dt}{\sqrt t(t+1)}$ (poser $t=s^2$).

> [!INDICATION]
> Pour la limite en $+\infty$ : écrire $xF(x)=\int_0^{+\infty}e^{-u}u^{-1/2}\frac{x}{u+x}\,du$ et utiliser la convergence dominée ($\frac{x}{u+x}\le1$). Conclure en passant aux limites dans Q5.

#### Solution
Limite en $0$ : avec $u=xt$, $\sqrt x\,F(x)=\int_0^{+\infty}\frac{e^{-xt}}{\sqrt t\,(t+1)}\,dt\to\int_0^{+\infty}\frac{dt}{\sqrt t(t+1)}=2\int_0^{+\infty}\frac{ds}{1+s^2}=\pi$ (convergence monotone, $t=s^2$). Donc $\lim_{x\to0^+}G(x)=\pi$.
Limite en $+\infty$ : par convergence dominée, $\lim_{x\to+\infty}xF(x)=\int_0^{+\infty}\frac{e^{-u}}{\sqrt u}\,du=K$, donc $G(x)=e^{-x}\frac{xF(x)}{\sqrt x}\to0$.
En passant aux limites dans Q5 : $C=\pi$ et $0=\pi-K\int_0^{+\infty}\frac{e^{-t}}{\sqrt t}\,dt=\pi-K^2$.

$$\boxed{K=\sqrt\pi}$$

> [!METHODE]
> $K=\Gamma(1/2)=\sqrt\pi$ est la valeur de l'intégrale de Gauss « demi » ; la retrouver ici par les limites de $G$ évite de la supposer connue.

## Partie B — Étude de deux séries de fonctions

Cette partie met en œuvre la comparaison série/intégrale et les séries doubles à termes positifs. **Rappels de cours** : convergence normale sur tout $[a,+\infty[$ (domination par une série numérique convergente indépendante de $x\ge a$) implique continuité ; pour $\varphi$ positive décroissante, $\int_n^{n+1}\varphi\le\varphi(n)\le\int_{n-1}^n\varphi$ ; théorème de Tonelli pour les séries doubles à termes positifs (on peut sommer dans l'ordre que l'on veut) ; série géométrique $\sum_{n\ge k}e^{-nx}=\frac{e^{-kx}}{1-e^{-x}}$.

### Q7
> [!INDICATION]
> Montrer la convergence normale sur $[a,+\infty[$ pour tout $a>0$ : majorer le terme général par une suite sommable indépendante de $x\ge a$ (penser à $\sqrt n e^{-na}\le C e^{-na/2}$).

#### Solution
Soit $a>0$. Pour $x\ge a$ : $0\le\frac{e^{-nx}}{\sqrt n}\le e^{-na}$ et $\sum e^{-na}$ converge (géométrique, raison $e^{-a}<1$) ; de même $0\le\sqrt n\,e^{-nx}\le\sqrt n\,e^{-na}$ avec $\sum\sqrt n\,e^{-na}<+\infty$. Convergence normale sur $[a,+\infty[$ pour tout $a>0$, donc sur $I$ ; les termes sont continus :

$$\boxed{f\text{ et }g\text{ sont définies et continues sur }I}$$

### Q8
> [!INDICATION]
> Pour $x>0$ fixé, la fonction $\varphi:u\mapsto e^{-ux}/\sqrt u$ est positive décroissante ; appliquer l'encadrement série/intégrale classique, puis calculer l'intégrale par $t=ux$.

> [!INDICATION]
> Pour l'équivalent en $0$ : la borne supérieure vaut $K/\sqrt x$ ; la borne inférieure s'en déduit en retranchant $\int_0^1$, qui reste bornée.

#### Solution
Pour $n\ge1$ : $\int_n^{n+1}\varphi\le\varphi(n)\le\int_{n-1}^n\varphi$. En sommant et en faisant tendre $N\to+\infty$ :
$$\int_1^{+\infty}\frac{e^{-ux}}{\sqrt u}\,du\le f(x)\le\int_0^{+\infty}\frac{e^{-ux}}{\sqrt u}\,du$$
Par $t=ux$, la borne supérieure vaut $\frac{K}{\sqrt x}$. La borne inférieure vaut $\frac{K}{\sqrt x}-\int_0^1\frac{e^{-ux}}{\sqrt u}\,du$ avec $0\le\int_0^1\frac{e^{-ux}}{\sqrt u}\,du\le2$. Les deux bornes sont équivalentes à $\frac{K}{\sqrt x}$ :

$$\boxed{f(x)\sim\frac{K}{\sqrt x}=\sqrt{\frac{\pi}{x}}\qquad(x\to0)}$$

> [!METHODE]
> Comparaison série/intégrale : pour $\varphi$ positive décroissante, $\sum_{n\ge1}\varphi(n)$ est encadrée par $\int_1^{+\infty}\varphi$ et $\int_0^{+\infty}\varphi$ — c'est le réflexe dès qu'on voit une série $\sum\varphi(n)$ avec $\varphi$ décroissante.

### Q9
> [!INDICATION]
> Étudier le signe de $a_{n+1}-a_n$ (utiliser $\sqrt{n+1}-\sqrt n=\frac1{\sqrt{n+1}+\sqrt n}$) pour la monotonie, et une comparaison à l'intégrale pour minorer.

#### Solution
Avec $S_n=\sum_{k=1}^n\frac1{\sqrt k}$ et $a_n=S_n-2\sqrt n$ :
$$a_{n+1}-a_n=\frac1{\sqrt{n+1}}-2(\sqrt{n+1}-\sqrt n)=\frac{\sqrt n-\sqrt{n+1}}{\sqrt{n+1}(\sqrt{n+1}+\sqrt n)}<0$$
$(a_n)$ est décroissante. Et $S_n\ge\int_1^{n+1}u^{-1/2}\,du=2\sqrt{n+1}-2$, donc $a_n\ge2(\sqrt{n+1}-\sqrt n)-2\ge-2$ : minorée. Conclusion :

$$\boxed{\Big(\sum_{k=1}^n\frac1{\sqrt k}-2\sqrt n\Big)_{n\ge1}\text{ converge}}$$

> [!PIEGE]
> Ne pas conclure à la convergence de $S_n-2\sqrt n$ par « équivalent » seul : il faut la monotonie (ou un argument d'encadrement serré des deux côtés).

### Q10
> [!INDICATION]
> Tous les termes sont positifs : sommer d'abord sur $n\ge k$ (série géométrique) après avoir échangé l'ordre de sommation (Tonelli).

#### Solution
$$h(x)=\sum_{n\ge1}\Big(\sum_{k=1}^n\frac1{\sqrt k}\Big)e^{-nx}=\sum_{k\ge1}\frac1{\sqrt k}\sum_{n\ge k}e^{-nx}=\sum_{k\ge1}\frac1{\sqrt k}\cdot\frac{e^{-kx}}{1-e^{-x}}$$
La série converge pour $x>0$ car $f(x)<+\infty$ (Q7) :

$$\boxed{h(x)=\frac{f(x)}{1-e^{-x}}\qquad(x\in I)}$$

### Q11
> [!INDICATION]
> D'abord l'équivalent de $h$ : combiner Q10 et Q8 ($1-e^{-x}\sim x$).

> [!INDICATION]
> Pour $g$ : écrire la somme partielle intérieure $S_n=2\sqrt n+a_n$ avec $a_n$ bornée (Q9), séparer $h=2g+r$, et montrer que le reste $r$ est négligeable devant $h$.

#### Solution
$h(x)=\frac{f(x)}{1-e^{-x}}\sim\frac{K/\sqrt x}{x}=\frac{K}{x^{3/2}}$. Avec $S_n=2\sqrt n+a_n$, $|a_n|\le M$ :
$$h(x)=2g(x)+r(x),\qquad |r(x)|\le M\sum_{n\ge1}e^{-nx}=\frac{M}{e^x-1}=O(1/x)$$
Comme $1/x=o(x^{-3/2})$, $r=o(h)$ et $h\sim2g$ :

$$\boxed{g(x)\sim\frac{h(x)}{2}\sim\frac{\sqrt\pi}{2\,x^{3/2}}\qquad(x\to0)}$$

> [!METHODE]
> Pour un équivalent de série en $0$, remplacer la somme partielle intérieure par son équivalent (ici $2\sqrt n$) et contrôler le reste par la série géométrique : c'est toute la technique de cette question.

## Partie C — Séries de fonctions associées à des ensembles d'entiers

Cette partie associe à $A\subseteq\mathbb N$ la série « zeta » $f_A(x)=\sum_{n\in A}e^{-nx}$ et étudie la densité $\Phi(A)=\lim_{x\to0^+}x f_A(x)$. **Rappels de cours** : pour $A$ infini, extraire une sous-suite constante égale à $1$ de $(a_n)$ ; série géométrique ; Tonelli ; produit de Cauchy de deux séries à termes positifs ; partie entière $\lfloor\sqrt n\rfloor=\#\{k\ge1:k^2\le n\}$.

### Q12
> [!INDICATION]
> Cas $A$ fini : la somme est finie, quel que soit $x\ge0$. Cas $A$ infini : extraire de $(a_n)$ une sous-suite $(b_n)$ constante égale à $1$ (énumérer les éléments de $A$), puis comparer en $x=0$ et en $x>0$.

#### Solution
Si $A$ est finie : $I_A=[0,+\infty[$. Si $A$ est infini : soit $\phi$ strictement croissante énumérant $A$ et $b_n=a_{\phi(n)}=1$ pour tout $n$. En $x=0$, $\sum a_n\ge\sum b_n=+\infty$ : $0\notin I_A$. Pour $x>0$, $a_n e^{-nx}\le e^{-nx}$ sommable :

$$\boxed{A\text{ infini }\Longrightarrow I_A=]0,+\infty[=I}$$

### Q13
> [!INDICATION]
> Écrire $\mathrm{Card}(A(n))=\sum_{k\in A,\,k\le n}1$, puis sommer d'abord sur $n\ge k$ (Tonelli, termes positifs) : il reste une série géométrique et $f_A(x)$.

#### Solution
Pour $x>0$ :
$$\sum_{n\ge0}\mathrm{Card}(A(n))\,e^{-nx}=\sum_{k\in A}\sum_{n\ge k}e^{-nx}=\sum_{k\in A}\frac{e^{-kx}}{1-e^{-x}}=\frac{f_A(x)}{1-e^{-x}}$$
La convergence pour $x>0$ vient de $f_A(x)<+\infty$ (Q12, $A\in S$) :

$$\boxed{\sum_{n\ge0}\mathrm{Card}(A(n))\,e^{-nx}=\frac{f_A(x)}{1-e^{-x}}\qquad(x>0)}$$

### Q14
> [!INDICATION]
> Reconnaître $\mathrm{Card}(A_1(n))=\lfloor\sqrt n\rfloor$, appliquer Q13, puis encadrer $\lfloor\sqrt n\rfloor$ par $\sqrt n$ et $\sqrt n-1$ pour faire apparaître $g(x)$.

> [!INDICATION]
> Pour l'équivalent de $f_{A_1}$ en $0$ : passer de $\frac{f_{A_1}}{1-e^{-x}}\sim g$ à $f_{A_1}\sim(1-e^{-x})g$ avec $1-e^{-x}\sim x$, puis conclure sur $\Phi(A_1)$.

#### Solution
$\frac{f_{A_1}(x)}{1-e^{-x}}=\sum_{n\ge0}\lfloor\sqrt n\rfloor e^{-nx}$ (Q13). Comme $\lfloor\sqrt n\rfloor\le\sqrt n<\lfloor\sqrt n\rfloor+1$ :
$$0\le g(x)-\frac{f_{A_1}(x)}{1-e^{-x}}\le\sum_{n\ge0}e^{-nx}=\frac1{1-e^{-x}}$$
Donc $\frac{f_{A_1}(x)}{1-e^{-x}}=g(x)+O(1/x)\sim g(x)\sim\frac{\sqrt\pi}{2x^{3/2}}$ (Q11), puis $f_{A_1}(x)\sim x\cdot\frac{\sqrt\pi}{2x^{3/2}}=\frac12\sqrt{\frac\pi x}$ :

$$\boxed{A_1\in S,\quad\Phi(A_1)=\lim_{x\to0^+}x f_{A_1}(x)=0,\quad f_{A_1}(x)\sim\frac12\sqrt{\frac\pi x}}$$

### Q15
> [!INDICATION]
> Écrire $(f_{A_1}(x))^2$ comme produit de Cauchy des deux séries $\sum e^{-p^2x}$ et $\sum e^{-q^2x}$ ; regrouper les termes selon $n=p^2+q^2$ fait apparaître $v(n)$.

> [!INDICATION]
> Pour la majoration de $\Phi(A_2)$ : utiliser $v(n)\ge1$ si $n\in A_2$, multiplier par $x$ et passer à la limite avec l'équivalent de Q14.

#### Solution
$$\sum_{n\ge0}v(n)e^{-nx}=\sum_{p\ge1}\sum_{q\ge1}e^{-(p^2+q^2)x}=\Big(\sum_{p\ge1}e^{-p^2x}\Big)^2=(f_{A_1}(x))^2$$
Si $n\in A_2$, $v(n)\ge1$, donc $f_{A_2}(x)\le(f_{A_1}(x))^2$. En multipliant par $x>0$ et en passant à la limite ($x(f_{A_1}(x))^2\to\pi/4$ d'après Q14) :

$$\boxed{\sum_{n\ge0}v(n)e^{-nx}=(f_{A_1}(x))^2\quad\text{et}\quad\Phi(A_2)\le\frac\pi4}$$

## Partie D — Un théorème taubérien

C'est le cœur du problème. Hypothèse : $(\alpha_n)\ge0$, $S(x)=\sum\alpha_n e^{-nx}$ converge pour $x>0$, et $xS(x)\to\ell\in[0,+\infty[$ quand $x\to0^+$. Pour $\psi\in E$ (continue par morceaux sur $[0,1]$, norme $\|\cdot\|_\infty$), $(L(\psi))(x)=\sum\alpha_n e^{-nx}\psi(e^{-nx})$, et $\Delta(\psi)=\lim_{x\to0^+}x(L(\psi))(x)$ quand la limite existe. **Rappels de cours** : une forme linéaire continue sur un espace normé vérifie $|\Delta(\psi)|\le C\|\psi\|$ ; théorème de Weierstrass (les polynômes sont denses dans les fonctions continues sur $[0,1]$ pour la norme uniforme) ; toute fonction continue par morceaux s'écrit comme une fonction continue plus une combinaison linéaire d'indicatrices d'intervalles.

### Q16
> [!INDICATION]
> Majorer $|\psi(e^{-nx})|$ par $\|\psi\|_\infty$ et conclure par convergence de $\sum\alpha_n e^{-nx}$ ; la monotonie vient du signe de $\alpha_n e^{-nx}$.

#### Solution
Pour $\psi\in E$ et $x>0$ : $|\alpha_n e^{-nx}\psi(e^{-nx})|\le\|\psi\|_\infty\alpha_n e^{-nx}$, série convergente : $(L(\psi))(x)$ est bien définie, $L$ est linéaire, et si $\psi_1\le\psi_2$ alors $L(\psi_1)(x)\le L(\psi_2)(x)$ pour tout $x>0$ (positivité des $\alpha_n e^{-nx}$).

### Q17
> [!INDICATION]
> Stabilité de $E_1$ par combinaison linéaire : passer à la limite dans la combinaison des $xL(\psi_i)(x)$. Continuité de $\Delta$ : majorer $|xL(\psi)(x)|$ par $\|\psi\|_\infty\,xS(x)$ et utiliser l'hypothèse $xS(x)\to\ell$.

#### Solution
$E_1$ est un sous-espace vectoriel (linéarité de la limite) et $\Delta$ est linéaire. De plus :
$$|x\,L(\psi)(x)|\le x\|\psi\|_\infty S(x)\xrightarrow[x\to0^+]{}\ell\|\psi\|_\infty$$
donc $|\Delta(\psi)|\le\ell\|\psi\|_\infty$ :

$$\boxed{\Delta\text{ forme linéaire continue sur }(E_1,\|\cdot\|_\infty),\ \|\Delta\|\le\ell}$$

### Q18
> [!INDICATION]
> Calculer $(L(e_p))(x)$ : c'est $S$ évaluée en $(p+1)x$ ; conclure avec l'hypothèse $yS(y)\to\ell$ en $y=(p+1)x$.

> [!INDICATION]
> Pour passer de $e_p$ à toute fonction continue : linéarité (polynômes), théorème de Weierstrass, et continuité de $\Delta$ (Q17) pour conclure par un argument de double limite.

#### Solution
$(L(e_p))(x)=S((p+1)x)$, donc $x(L(e_p))(x)=\frac1{p+1}(p+1)xS((p+1)x)\to\frac\ell{p+1}$ : $e_p\in E_1$ et $\Delta(e_p)=\frac{\ell}{p+1}=\ell\int_0^1t^p\,dt$. Par linéarité, $\Delta(P)=\ell\int_0^1P$ pour tout polynôme $P$. Soit $\psi\in E_0$ et $P_n\to\psi$ uniformément (Weierstrass). Alors :
$$\limsup_{x\to0^+}\Big|xL(\psi)(x)-\ell\int_0^1\psi\Big|\le2\ell\|\psi-P_n\|_\infty\xrightarrow[n\to+\infty]{}0$$
d'où :

$$\boxed{E_0\subseteq E_1\quad\text{et}\quad\forall\psi\in E_0,\ \Delta(\psi)=\ell\int_0^1\psi(t)\,dt}$$

> [!METHODE]
> C'est le schéma classique « calcul sur une base dense + continuité de la forme linéaire » : on calcule $\Delta$ sur les $e_p$, on étend aux polynômes par linéarité, puis à $E_0$ par densité (Weierstrass).

### Q19
> [!INDICATION]
> Vérifier que $g^-\le1_{[0,a]}\le g^+$ point par point, utiliser la monotonie de $L$ (Q16) et les valeurs de $\Delta(g^\pm)$ (Q18, ce sont des fonctions de $E_0$) ; conclure en faisant tendre $\varepsilon\to0$.

> [!INDICATION]
> Pour $E_1=E$ : décomposer une fonction continue par morceaux en une fonction continue plus une combinaison linéaire d'indicatrices $1_{[d_i,1]}=1-1_{[0,d_i]}$.

#### Solution
$g^-,g^+\in E_0$ et $g^-\le1_{[0,a]}\le g^+$. Par Q18 : $\Delta(g^-)=\ell(a-\frac\varepsilon2)$ et $\Delta(g^+)=\ell(a+\frac\varepsilon2)$. Par monotonie, pour $x>0$ : $xL(g^-)(x)\le xL(1_{[0,a]})(x)\le xL(g^+)(x)$, d'où à la limite :
$$\ell\Big(a-\frac\varepsilon2\Big)\le\liminf xL(1_{[0,a]})\le\limsup xL(1_{[0,a]})\le\ell\Big(a+\frac\varepsilon2\Big)$$
Comme $\varepsilon$ est arbitraire, la limite existe et vaut $\ell a$ :

$$\boxed{1_{[0,a]}\in E_1,\quad\Delta(1_{[0,a]})=\ell a=\ell\int_0^1 1_{[0,a]}(t)\,dt}$$

Toute $\psi\in E$ n'a qu'un nombre fini de discontinuités $d_i$ ; avec $j_i=\psi(d_i^+)-\psi(d_i^-)$ et $\varphi=\psi-\sum j_i1_{[d_i,1]}$, $\varphi\in E_0$ et $1_{[d_i,1]}=1-1_{[0,d_i]}\in E_1$, donc $\psi\in E_1$ :

$$\boxed{E_1=E\quad\text{et}\quad\forall\psi\in E,\ \Delta(\psi)=\ell\int_0^1\psi(t)\,dt}$$

> [!PIEGE]
> Ne pas oublier de faire tendre $\varepsilon\to0$ : l'encadrement par $g^\pm$ ne donne la limite que par encadrement arbitrairement serré.

### Q20
> [!INDICATION]
> Calculer $\psi(e^{-n/N})$ selon que $e^{-n/N}\ge1/e$ (soit $n\le N$) ou non ; il reste $\sum_{n=0}^N\alpha_n$. Conclure en évaluant $\Delta(\psi)$ de deux façons : par Q19 ($\psi\in E$) et par la suite $x_N=1/N$.

#### Solution
Pour $N\ge1$ : $\psi(e^{-n/N})=e^{n/N}$ si $n\le N$, et $0$ si $n>N$. Donc :
$$(L(\psi))\Big(\frac1N\Big)=\sum_{n=0}^N\alpha_n$$
Par Q19, $\Delta(\psi)=\ell\int_0^1\psi=\ell\int_{1/e}^1\frac{dt}t=\ell$. Et $\Delta(\psi)=\lim_{x\to0^+}xL(\psi)(x)$ le long de $x_N=1/N$ :
$$\lim_{N\to+\infty}\frac1N\sum_{k=0}^N\alpha_k=\lim_{N\to+\infty}\frac1N(L(\psi))\Big(\frac1N\Big)=\ell$$

$$\boxed{\lim_{N\to+\infty}\frac1N\sum_{k=0}^N\alpha_k=\ell\quad\text{(théorème taubérien)}}$$

> [!METHODE]
> La fonction test $\psi(t)=1/t$ sur $[1/e,1]$ est choisie pour que $\psi(e^{-n/N})e^{-n/N}=1$ exactement sur $n\le N$ : c'est elle qui transforme la limite continue en moyenne de Cesàro discrète.

### Q21
> [!INDICATION]
> Pour $A\in S$ : appliquer le théorème taubérien (Q20) à $\alpha_n=a_n=1_A(n)$, dont la « série zeta » est $f_A(x)$ et la limite $\Phi(A)$.

> [!INDICATION]
> Pour $v(n)$ : appliquer le théorème taubérien à $\alpha_n=v(n)$ ; l'hypothèse se vérifie grâce à Q15 ($\sum v(n)e^{-nx}=(f_{A_1}(x))^2$) et à l'équivalent de Q14.

#### Solution
Si $A\in S$, avec $\alpha_n=a_n$ : $x f_A(x)\to\Phi(A)$, donc Q20 donne $\frac{\mathrm{Card}(A(n))}{n}=\frac1n\sum_{k=0}^n a_k\to\Phi(A)$ :

$$\boxed{\lim_{n\to+\infty}\frac{\mathrm{Card}(A(n))}{n}=\Phi(A)}$$

Avec $\alpha_n=v(n)$ : Q15 et Q14 donnent $x\sum v(n)e^{-nx}=x(f_{A_1}(x))^2\to\frac\pi4$, donc :

$$\boxed{\lim_{n\to+\infty}\frac1n\sum_{k=1}^n v(k)=\frac\pi4}$$

(Interprétation géométrique : $\sum_{k\le n}v(k)=\#\{(p,q)\in\mathbb N^{*2}:p^2+q^2\le n\}\sim\frac{\pi n}{4}$, aire du quart de disque de rayon $\sqrt n$.)

## Bilan

**Méthodes à retenir** :

- **Intégrale à paramètre (A)** : intégrabilité par découpage $0$/$+\infty$ (critère de Riemann) ; classe $C^1$ par domination locale de la dérivée partielle ; changement de variable $u=xt$ pour obtenir l'équation $xF'(x)-(x-\frac12)F(x)=-K$ ; limites par convergence monotone ($\sqrt xF(x)\to\pi$) et dominée ($xF(x)\to K$) ; $K=\sqrt\pi$.
- **Séries de fonctions (B)** : convergence normale sur $[a,+\infty[$ ; comparaison série/intégrale pour $\varphi$ positive décroissante (Q8) ; Tonelli pour les séries doubles positives (Q10, Q13, Q15) ; suite convergente $S_n-2\sqrt n$ (Q9) pour remplacer une somme partielle par son équivalent ; équivalents $f\sim\sqrt{\pi/x}$, $h=f/(1-e^{-x})\sim\sqrt\pi x^{-3/2}$, $g\sim\frac{\sqrt\pi}{2x^{3/2}}$.
- **Ensembles d'entiers (C)** : $I_A=[0,+\infty[$ si $A$ fini, $I$ sinon ; $\sum\mathrm{Card}(A(n))e^{-nx}=\frac{f_A(x)}{1-e^{-x}}$ ; $f_{A_1}\sim\frac12\sqrt{\pi/x}$, $\Phi(A_1)=0$ ; $\sum v(n)e^{-nx}=(f_{A_1})^2$, $\Phi(A_2)\le\pi/4$.
- **Taubérien (D)** : positivité des $\alpha_n$ = monotonie de $L$ (Q16) ; continuité de $\Delta$ sur $E_1$ (Q17) ; calcul sur les monômes $\Delta(e_p)=\frac{\ell}{p+1}$, extension à $E_0$ par Weierstrass (Q18), aux indicatrices par encadrement $g^-\le1_{[0,a]}\le g^+$ (Q19), donc à $E$ tout entier : $\Delta(\psi)=\ell\int_0^1\psi$ ; la fonction test $\psi=1/t$ sur $[1/e,1]$ donne le théorème $\frac1N\sum_{k\le N}\alpha_k\to\ell$ (Q20) ; applications $\mathrm{Card}(A(n))/n\to\Phi(A)$ et $\frac1n\sum_{k\le n}v(k)\to\pi/4$ (Q21).

**Pré-requis à revoir** : théorèmes d'intégration à paramètre (continuité, dérivation sous le signe somme), convergence normale, comparaison série/intégrale, séries doubles (Tonelli), théorème de Weierstrass et densité des polynômes, formes linéaires continues, fonctions continues par morceaux et indicatrices, convergence monotone/dominée, $\Gamma(1/2)=\sqrt\pi$.

**Questions classiques transposables à d'autres sujets** : Q8 (comparaison série/intégrale), Q9 (suite $S_n-2\sqrt n$), Q10/Q13 (Tonelli et série géométrique), Q14 (partie entière et encadrement), Q18 (base dense + continuité), Q19 (encadrement d'une indicatrice par des fonctions continues), Q20 (passage d'une limite continue à une moyenne de Cesàro via $x_N=1/N$), Q21 (dénombrement de points entiers dans un disque, problème du cercle de Gauss).
