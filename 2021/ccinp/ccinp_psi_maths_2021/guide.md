# CCINP PSI — Maths 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Mathématiques du concours CCINP, filière PSI, session 2021 (durée 4 h, **calculatrices interdites**). Le sujet comporte **un exercice et deux problèmes indépendants**, soit **38 questions** :

- **Exercice (Q1–Q5) — « Étude d'extremums »** : points critiques de $f(x,y)=x^3+y^3-3xy$, comportement de $f$ au voisinage de $(0,0)$, étude de $g(u,v)=f(1+u,1+v)-f(1,1)$ en coordonnées polaires, minoration de $g$, minimum local en $(1,1)$, extremums globaux ;
- **Problème 1 (Q6–Q24) — « Étude d'une famille de séries entières »** : $f_\alpha(x)=\sum_{n\ge1}\frac{x^n}{n^\alpha}$ — Partie I (Q6–Q13) : rayon, domaine $D_\alpha$, signe, continuité, limite en $1^-$, fonction génératrice $\lambda f_\alpha$ ; Partie II (Q14–Q19) : construction d'un logarithme complexe $S$ par une équation différentielle ; Partie III (Q20–Q24) : équivalent de $f_\alpha(x)$ en $1^-$ pour $\alpha\in\,]0,1[$, par comparaison série/intégrale et fonction $\Gamma$ ;
- **Problème 2 (Q25–Q38) — « $\det(I_n+C\overline C)\in\mathbb R_+$ »** : Partie I (Q25–Q28) trois cas particuliers (diagonale, symétrique réelle, réelle) ; Partie II (Q29–Q38) le cas général, par matrices par blocs, similitudes, polynôme caractéristique réel et structure anti-linéaire $\Omega$.

**Notions mobilisées** : dérivées partielles et extremums locaux ; séries entières (d'Alembert, convergence normale, dérivation terme à terme), séries de Riemann et alternées, probabilités discrètes (fonction génératrice, espérance) ; intégrales impropres, fonction $\Gamma$, comparaison série/intégrale, équivalents ; réduction des matrices symétriques réelles, déterminants par blocs, similitude, polynôme caractéristique, applications anti-linéaires.

**Difficulté et gestion du temps** : 4 h pour 38 questions (≈ 6 min/question en moyenne) : avancer sans s'arrêter sur les questions courtes. **Questions abordables à ne pas laisser passer** : Q1, Q2, Q6, Q7, Q9, Q14, Q15, Q25, Q27, Q30 (calculs directs), Q20–Q22 (intégrales classiques). Les questions de synthèse du problème 2 (Q32–Q38) demandent plus de recul : les réserver à la fin si le temps manque, mais ne pas les bâcler — elles forment un tout logique (Q29 → Q32 → Q33–Q36 → Q38).

**Source** : extraction texte de l'énoncé ; quelques formules dégradées par l'extraction (barres de conjugaison, exposants, intégrandes) ont été restituées par le contexte mathématique (voir la revue) ; l'énoncé ne comporte aucune figure.

**Mode d'emploi** : chercher chaque question seul, lire l'indication en cas de blocage, réessayer, puis seulement ouvrir la solution.

## Exercice — Étude d'extremums

Cette partie fait manipuler la définition des extremums locaux de fonctions de deux variables : points critiques (annulation du gradient), puis recherche de valeurs de $f$ au-dessus et en dessous de $f(0,0)$ le long de directions simples. **Rappel de cours** : un point critique n'est pas nécessairement un extremum local (penser à la selle $x^2-y^2$) ; pour étudier $f$ au voisinage d'un point critique $(a,b)$, on pose $g(u,v)=f(a+u,b+v)-f(a,b)$ et on cherche le signe de $g$ au voisinage de $(0,0)$.

### Q1
> [!INDICATION]
> Calculer le gradient de $f$ et écrire le système $\nabla f(x,y)=(0,0)$ ; éliminer une variable pour obtenir une équation en une seule inconnue.

> [!INDICATION]
> L'équation obtenue est $x=x^4$ : quelles en sont les racines réelles ?

#### Solution
$f$ est de classe $C^1$ sur $\mathbb R^2$ et :

$$\nabla f(x,y)=\bigl(3x^2-3y,\;3y^2-3x\bigr)$$

Les points critiques vérifient $y=x^2$ et $x=y^2$, d'où $x=x^4$, soit $x(x^3-1)=0$ : les racines réelles sont $x=0$ et $x=1$.

$$\boxed{\text{Les points critiques sont }(0,0)\text{ et }(1,1).}$$

### Q2
> [!INDICATION]
> Tester des directions rectilignes passant par $(0,0)$ (les axes, les bissectrices) : calculer $f$ le long de chacune.

> [!INDICATION]
> Le long de l'axe des abscisses, que vaut $f(x,0)$ pour $x<0$ ? Le long de la droite $y=-x$, que vaut $f(x,-x)$ ?

#### Solution
Pour $\varepsilon>0$ : $f(-\varepsilon,0)=-\varepsilon^3<0=f(0,0)$ et $f(\varepsilon,-\varepsilon)=3\varepsilon^2>0=f(0,0)$. Dans tout voisinage de $(0,0)$, $f$ prend des valeurs des deux côtés de $f(0,0)$ :

$$\boxed{\text{En }(0,0)\text{, }f\text{ n'admet ni maximum local ni minimum local (point col).}}$$

> [!PIEGE]
> Ne pas conclure « point critique = extremum » : ici le point critique $(0,0)$ est une selle.

### Q3
> [!INDICATION]
> Développer $f(1+u,1+v)$ par la formule du binôme ; constater que les constantes et les termes linéaires disparaissent avec $-f(1,1)$.

> [!INDICATION]
> Pour la forme polaire, poser $u=r\cos\theta$, $v=r\sin\theta$ et utiliser $\cos^2+\sin^2=1$.

#### Solution
$f(1,1)=-1$ et le développement donne :

$$\boxed{g(u,v)=3u^2+3v^2-3uv+u^3+v^3}$$

$$\boxed{g(r\cos\theta,r\sin\theta)=3r^2\bigl(1-\sin\theta\cos\theta\bigr)+r^3\bigl(\cos^3\theta+\sin^3\theta\bigr)}$$

### Q4
> [!INDICATION]
> Minorer chaque facteur de l'expression polaire de Q3 : que vaut le minimum de $1-\sin\theta\cos\theta$ ? une minoration grossière mais suffisante de $\cos^3\theta+\sin^3\theta$ ?

> [!INDICATION]
> Montrer que la minoration obtenue s'écrit $r^2(\frac32-2r)$ ; pour quelles valeurs de $r$ est-elle strictement positive ?

#### Solution
On a $\sin\theta\cos\theta=\frac12\sin2\theta\le\frac12$, donc $1-\sin\theta\cos\theta\ge\frac12$, et $\cos^3\theta+\sin^3\theta\ge-2$. Donc, pour $r\ge0$ :

$$\boxed{g(r\cos\theta,r\sin\theta)\ge\frac{3}{2}r^2-2r^3}$$

Or $\frac32r^2-2r^3=r^2(\frac32-2r)>0$ pour $0<r<\frac34$. Ainsi $f(1+u,1+v)>f(1,1)$ dès que $0<\sqrt{u^2+v^2}<\frac34$ :

$$\boxed{f\text{ admet en }(1,1)\text{ un minimum local strict.}}$$

> [!METHODE]
> Pour minorer une forme polaire $r^2A(\theta)+r^3B(\theta)$ : minorer $A$ et $B$ séparément, puis factoriser par $r^2$ — le signe au voisinage de $0$ est donné par le terme de plus basse degré.

### Q5
> [!INDICATION]
> Un extremum global exige une borne atteinte : tester si $f$ est non majorée ou non minorée.

> [!INDICATION]
> Chercher si $f$ est majorée/minorée sur $\mathbb R^2$ en la restreignant à des droites passant par l'origine.

#### Solution
$f(t,t)=2t^3-3t^2\to-\infty$ quand $t\to-\infty$, et $f(t,-t)=3t^2\to+\infty$ quand $t\to+\infty$ :

$$\boxed{f\text{ n'admet aucun extremum global.}}$$

#### Compléments de cours — Extremums d'une fonction de deux variables

**Points critiques et matrice hessienne.** Si $f$ est $C^2$, le développement de Taylor-Young à l'ordre 2 en un point critique $(a,b)$ s'écrit $f(a+u,b+v)-f(a,b)=\frac12\,{}^{t}(u,v)\,H(a,b)\,(u,v)+o(u^2+v^2)$ avec $H=\begin{pmatrix}f_{xx}'' & f_{xy}''\\ f_{xy}'' & f_{yy}''\end{pmatrix}$. Si $H$ est définie positive (resp. définie négative), $(a,b)$ est un minimum (resp. maximum) local strict ; si $\det H<0$, c'est un point col. Ici, en $(1,1)$ : $H=\begin{pmatrix}6&-3\\ -3&6\end{pmatrix}$, de déterminant $27>0$ et $f_{xx}''=6>0$ : minimum local strict — ce que retrouve la minoration polaire de Q4, qui a l'avantage de donner un voisinage explicite ($r<\frac34$). En $(0,0)$ : $H=\begin{pmatrix}0&-3\\ -3&0\end{pmatrix}$, $\det H=-9<0$ : point col, cohérent avec Q2.

**Extremum global.** Un extremum global est une valeur atteinte qui majore (ou minore) toutes les autres ; une fonction non majorée (ou non minorée) n'en admet pas. Sur $\mathbb R^2$, non compact, l'existence d'un extremum global ne va pas de soi : tester $f$ le long de droites (Q5) est le premier réflexe.

## Problème 1 — Étude d'une famille de séries entières

Le problème étudie la famille de séries entières $f_\alpha(x)=\sum_{n\ge1}\frac{x^n}{n^\alpha}$ (c'est le polylogarithme $\mathrm{Li}_\alpha(x)$), en trois parties indépendantes : propriétés élémentaires, construction d'un logarithme complexe, équivalent en $1^-$.

## Partie I — Quelques propriétés des fonctions $f_\alpha$

**Rappel de cours** : pour une série entière $\sum a_nx^n$, la règle de d'Alembert donne le rayon via $\left|\frac{a_{n+1}}{a_n}\right|$. Aux bornes du disque, on discute : série de Riemann en $x=1$, critère des séries alternées en $x=-1$. La convergence normale sur un segment $[-1,1]$ (domination par $\frac{1}{n^\alpha}$) entraîne la continuité. Pour une fonction génératrice $G_X(s)=\mathbb E(s^X)$, on a $G_X(1)=1$ et $\mathbb E(X)=G_X'(1^-)$.

### Q6
> [!INDICATION]
> Écrire la série sous la forme $\sum a_n x^n$ et appliquer la règle de d'Alembert.

> [!INDICATION]
> Appliquer la règle de d'Alembert au coefficient $a_n=\frac{1}{n^\alpha}$ : que vaut $\left(\frac{n}{n+1}\right)^\alpha$ à la limite ?

#### Solution
$$\left|\frac{a_{n+1}x^{n+1}}{a_nx^n}\right|=|x|\left(\frac{n}{n+1}\right)^\alpha\to|x|$$

$$\boxed{R=1\text{ pour tout }\alpha.}$$

### Q7
> [!INDICATION]
> Discuter selon les zones $|x|<1$, $|x|>1$, $x=1$, $x=-1$.

> [!INDICATION]
> Trois zones à discuter : $|x|<1$ (comparer à une géométrique), $x=1$ (Riemann), $x=-1$ (série alternée si $\alpha>0$, divergence grossière sinon). $|x|>1$ : divergence grossière.

#### Solution
- $|x|<1$ : convergence absolue par $\left|\frac{x^n}{n^\alpha}\right|\le|x|^n$ ;
- $x=1$ : $\sum\frac{1}{n^\alpha}$ converge ssi $\alpha>1$ ;
- $x=-1$ : $\sum\frac{(-1)^n}{n^\alpha}$ converge ssi $\alpha>0$ (critère des séries alternées ; sinon divergence grossière).

$$\boxed{D_\alpha=\;]-1,1[\quad(\alpha\le0)}$$
$$\boxed{D_\alpha=[-1,1[\quad(0<\alpha\le1)}$$
$$\boxed{D_\alpha=[-1,1]\quad(\alpha>1)}$$

### Q8
> [!INDICATION]
> Traiter séparément le cas $x\ge0$ et le cas $x<0$.

> [!INDICATION]
> Distinguer $x>0$ (termes tous positifs) et $x<0$ (série alternée de signe celui du premier terme).

#### Solution
Pour $x\in\,]0,1[$ : $f_\alpha(x)>0$ (premier terme $x>0$, autres positifs) ; $f_\alpha(0)=0$. Pour $x\in[-1,0[$, $x=-t$ : $f_\alpha(x)=\sum(-1)^n\frac{t^n}{n^\alpha}$ avec $\frac{t^n}{n^\alpha}$ positive décroissante vers $0$, donc la somme est du signe de $-t<0$.

$$\boxed{\mathrm{signe}(f_\alpha(x))=\mathrm{signe}(x)\text{ sur }D_\alpha.}$$

### Q9
> [!INDICATION]
> Reconnaître des séries usuelles : géométrique, sa dérivée, la primitive de $\frac{1}{1-x}$.

> [!INDICATION]
> $f_0$ est une série géométrique ; $f_{-1}$ s'obtient en dérivant $\sum x^n$ ; $f_1$ est la primitive de $\frac{1}{1-x}$ nulle en $0$.

#### Solution
$$\boxed{f_0(x)=\frac{x}{1-x}}$$
$$\boxed{f_{-1}(x)=\frac{x}{(1-x)^2}}$$
$$\boxed{f_1(x)=-\ln(1-x)\quad\text{sur }[-1,1[}$$

### Q10
> [!INDICATION]
> Penser « convergence normale » sur le segment fermé $D_\alpha$.

> [!INDICATION]
> Si $\alpha>1$, $D_\alpha=[-1,1]$ : montrer la convergence normale sur ce segment (domination uniforme par $\frac{1}{n^\alpha}$).

#### Solution
Pour $x\in[-1,1]$ : $\left|\frac{x^n}{n^\alpha}\right|\le\frac{1}{n^\alpha}$ et $\sum\frac{1}{n^\alpha}$ converge : convergence normale, donc continuité de $f_\alpha$ sur $[-1,1]$.

$$\boxed{f_\alpha\text{ continue sur }D_\alpha.}$$

### Q11
> [!INDICATION]
> Se ramener à $x\in[0,1[$ (les $x<0$ ne servent pas pour une limite en $1^-$) et comparer à $f_1$.

> [!INDICATION]
> Pour $x\in[0,1[$, comparer $f_\alpha$ à $f_1$ terme à terme (utiliser $\alpha\le1$), puis conclure avec $-\ln(1-x)$.

#### Solution
$n^\alpha\le n$ pour $n\ge1$, donc $\frac{x^n}{n^\alpha}\ge\frac{x^n}{n}$ et $f_\alpha(x)\ge f_1(x)=-\ln(1-x)\to+\infty$ quand $x\to1^-$ :

$$\boxed{\lim_{x\to1^-}f_\alpha(x)=+\infty.}$$

### Q12
> [!INDICATION]
> Utiliser la propriété fondamentale d'une fonction génératrice : sa valeur en $1$.

> [!INDICATION]
> Une fonction génératrice vaut toujours $1$ en $1$ : écrire $G_\alpha(1)=\lambda f_\alpha(1)=1$. Quelles valeurs de $\alpha$ rendent $f_\alpha(1)$ fini ?

#### Solution
$G_\alpha(1)=1$ exige $f_\alpha(1)$ fini, donc $\alpha>1$ (Q7, Q11) :

$$\boxed{\alpha>1}$$
$$\boxed{\lambda=\frac{1}{f_\alpha(1)}}$$

### Q13
> [!INDICATION]
> L'espérance d'une variable de $\mathbb N^*$ se lit sur la dérivée en $1^-$ de sa fonction génératrice.

> [!INDICATION]
> $X_\alpha$ a une espérance ssi $G_\alpha'(1^-)$ est finie. Exprimer $G_\alpha'(x)$ à l'aide de $f_{\alpha-1}(x)$, puis discuter suivant que $\alpha-1>1$ ou non (Q11).

#### Solution
Pour $x\in\,]0,1[$ : $G_\alpha'(x)=\frac{\lambda}{x}f_{\alpha-1}(x)$. Quand $x\to1^-$ : fini ssi $\alpha>2$.

$$\boxed{\mathbb E(X_\alpha)\text{ existe si et seulement si }\alpha>2}$$
$$\boxed{\mathbb E(X_\alpha)=\frac{f_{\alpha-1}(1)}{f_\alpha(1)}}$$

> [!PIEGE]
> Ne pas oublier que Q12 impose déjà $\alpha>1$ : la condition « $\alpha>2$ » s'entend avec $\alpha>1$.

#### Compléments de cours — Partie I (séries entières et probabilités discrètes)

**Rayon de convergence.** Pour $\sum a_nx^n$, la règle de d'Alembert compare $\left|\frac{a_{n+1}x^{n+1}}{a_nx^n}\right|$ à $1$ ; ici $\left(\frac{n}{n+1}\right)^\alpha\to1$ pour tout $\alpha$, d'où un rayon toujours égal à $1$ (Q6). Aux points $x=\pm1$ du cercle, la série entière ne dit plus rien : on discute directement (Riemann en $+1$, critère des séries alternées en $-1$, Q7).

**Convergence normale.** Si $|f_n(x)|\le M_n$ sur un segment $I$ avec $\sum M_n<+\infty$, alors $\sum f_n$ converge normalement sur $I$ : la somme est continue sur $I$, et on peut dériver terme à terme à l'intérieur du disque (Q10, Q17). C'est l'outil standard pour la continuité de $f_\alpha$ aux bornes de $D_\alpha$.

**Fonction génératrice.** Pour $X$ à valeurs dans $\mathbb N$, $G_X(s)=\mathbb E(s^X)=\sum_{k\ge0}\mathbb P(X=k)s^k$ ; on a toujours $G_X(1)=1$, $G_X$ est croissante sur $[0,1]$, et $\mathbb E(X)=\sum k\,\mathbb P(X=k)=G_X'(1^-)$ (convergence monotone). Ici $G_\alpha=\lambda f_\alpha$ : la condition $G_\alpha(1)=1$ impose $\alpha>1$ et fixe $\lambda$ (Q12) ; l'espérance existe ssi $G_\alpha'(1^-)$ est finie, ce qui se lit sur $f_{\alpha-1}$ (Q13).

## Partie II — Un logarithme complexe

**Rappel de cours** : le DSE $\ln(1+x)=\sum_{n\ge1}(-1)^{n+1}\frac{x^n}{n}$ vaut sur $\,]-1,1[$. Pour prolonger l'exponentielle à $\mathbb C$, on définit $S$ par la série entière analogue, on montre que $g(t)=S(tz_0)$ est $C^\infty$ sur $[0,1]$ (son rayon en $t$ dépasse $1$), puis on résout l'équation différentielle satisfaite par $h=\exp\circ g$. Dérivation terme à terme d'une série entière à l'intérieur de son disque de convergence ; équation différentielle linéaire du premier ordre à coefficients continus (Cauchy-Lipschitz).

### Q14
> [!INDICATION]
> C'est le DSE usuel de $\ln(1+x)$, à donner sans démonstration.

#### Solution
$$\boxed{\ln(1+x)=\sum_{n\ge1}(-1)^{n+1}\frac{x^n}{n}\quad\text{pour }x\in\,]-1,1[}$$

### Q15
> [!INDICATION]
> Le rayon se calcule comme en Q6 ; pour $x$ réel de $]-1,1[$, reconnaître le DSE de Q14.

> [!INDICATION]
> $S(z)=-\sum\frac{(-z)^n}{n}=\sum(-1)^{n+1}\frac{z^n}{n}$ : même série que $\ln(1+z)$, rayon $1$. Pour $x$ réel de $]-1,1[$, reconnaître Q14.

#### Solution
Rayon $R=1$ (d'Alembert sur $\frac{1}{n}$). Pour $x\in\,]-1,1[$ : $S(x)=\ln(1+x)$, donc

$$\boxed{\exp(S(x))=1+x.}$$

### Q16
> [!INDICATION]
> Voir $g$ comme une série entière en la variable $t$, de terme général en $t^n$.

> [!INDICATION]
> $g(t)=S(tz_0)$ : série entière en $t$ de coefficient $(-1)^{n-1}\frac{z_0^n}{n}$. Appliquer d'Alembert ; utiliser $|z_0|<1$.

#### Solution
Rayon de $g$ en $t$ : $\frac{1}{|z_0|}$ si $z_0\ne0$ (et $+\infty$ si $z_0=0$). Comme $|z_0|<R=1$ :

$$\boxed{\text{rayon de }g=\frac{1}{|z_0|}}$$

strictement supérieur à $1$ car $|z_0|<1$.

### Q17
> [!INDICATION]
> La régularité de $g$ sur $[0,1]$ découle de son rayon de convergence (Q16).

> [!INDICATION]
> Un rayon $>1$ garantit que $g$ est $C^\infty$ sur un ouvert contenant $[0,1]$. Pour $g'$, dériver terme à terme (convergence normale sur $[0,1]$) et reconnaître une somme géométrique.

#### Solution
$g$ est $C^\infty$ sur $]-\frac{1}{|z_0|},\frac{1}{|z_0|}[\supset[0,1]$, et :

$$g'(t)=\sum_{n\ge1}(-1)^{n-1}z_0^n t^{n-1}=z_0\sum_{m\ge0}(-z_0t)^m$$

$$\boxed{g'(t)=\frac{z_0}{1+tz_0}\text{ sur }[0,1].}$$

### Q18
> [!INDICATION]
> Dériver $h=\exp\circ g$ comme une composée de fonctions.

> [!INDICATION]
> $h=\exp\circ g$ : dériver la composée $h'=g'\exp(g)=g'\,h$ et remplacer $g'$ par Q17.

#### Solution
$$\boxed{h'(t)=\frac{z_0}{1+tz_0}\,h(t)\text{ sur }[0,1].}$$

### Q19
> [!INDICATION]
> Résoudre l'équation différentielle linéaire $h'=\frac{z_0}{1+tz_0}h$ : primitive de $\frac{z_0}{1+sz_0}$, condition initiale $h(0)=1$. Conclure en $t=1$.

> [!INDICATION]
> Remarquer que $\frac{\mathrm{d}}{\mathrm{d}s}\ln(1+sz_0)=\frac{z_0}{1+sz_0}$ et que $1+sz_0\ne0$ sur $[0,1]$ car $|z_0|<1$.

#### Solution
$h(t)=C(1+tz_0)$ ; $h(0)=1$ donne $C=1$, donc $h(t)=1+tz_0$. En $t=1$ :

$$\boxed{\exp(S(z_0))=1+z_0.}$$

> [!METHODE]
> Pour montrer qu'une série entière définit un logarithme : composer avec exp, dériver, résoudre l'EDO obtenue — c'est plus simple que de manipuler les sommes directement.

#### Compléments de cours — Partie II (série entière de ln, équation différentielle)

**Le DSE de $\ln(1+x)$.** $\ln(1+x)=\sum_{n\ge1}(-1)^{n+1}\frac{x^n}{n}$ sur $\,]-1,1[$, obtenu en primitivant terme à terme la série géométrique $\frac{1}{1+x}=\sum(-x)^n$. La série $S(z)=-\sum\frac{(-z)^n}{n}$ est le prolongement « formel » de cette série à $\mathbb C$ ; son rayon est $1$ (Q15).

**De la série à l'EDO.** Pour $|z_0|<1$, $g(t)=S(tz_0)$ a un rayon en $t$ égal à $\frac{1}{|z_0|}>1$ (Q16) : elle est donc $C^\infty$ sur un ouvert contenant $[0,1]$, et sa dérivée s'obtient terme à terme, c'est une série géométrique de raison $-z_0t$ (Q17). Alors $h=\exp\circ g$ vérifie $h'=\frac{z_0}{1+tz_0}h$ (Q18), équation linéaire du premier ordre dont la solution est $h(t)=h(0)(1+tz_0)$ ; avec $h(0)=1$, on obtient en $t=1$ que $\exp(S(z_0))=1+z_0$ (Q19). Moralité : sur le disque unité, $S$ se comporte comme un logarithme.

## Partie III — Un équivalent de $f_\alpha(x)$ quand $x\to1^-$, $\alpha\in\,]0,1[$

**Rappel de cours** : fonction $\Gamma(s)=\int_0^{+\infty}t^{s-1}e^{-t}\mathrm{d}t$ sur $\mathbb R_+^*$. L'astuce est de comparer la série $f_\alpha(x)=\sum\frac{x^n}{n^\alpha}$ à l'intégrale $\int\frac{x^t}{t^\alpha}\mathrm{d}t$ (même "terme" avec $t$ continu), via la monotonie de $t\mapsto\frac{x^t}{t^\alpha}$ ; le changement de variable $u=-t\ln x$ fait apparaître $\Gamma(1-\alpha)$ ; enfin $-\ln x\sim1-x$ en $1$.

### Q20
> [!INDICATION]
> Une intégrale impropre converge si chaque borne singulière est contrôlée séparément.

> [!INDICATION]
> Couper en $\int_0^1+\int_1^{+\infty}$ : en $0$, comparer à $\frac{1}{t^\alpha}$ (intégrable car $\alpha<1$) ; en $+\infty$, utiliser la décroissance exponentielle de $x^t$ ($\ln x<0$).

#### Solution
En $0$ : $\frac{x^t}{t^\alpha}\le\frac{1}{t^\alpha}$ et $\int_0^1\frac{\mathrm{d}t}{t^\alpha}=\frac{1}{1-\alpha}<+\infty$. En $+\infty$ : $\frac{x^t}{t^\alpha}=o(\frac{1}{t^2})$. Donc $I(x)$ converge.

$$\boxed{I(x)\text{ converge pour tout }x\in\,]0,1[.}$$

### Q21
> [!INDICATION]
> Changement de variable $u=-t\ln x$ pour faire apparaître $e^{-u}u^{-\alpha}$ ; reconnaître $\Gamma(1-\alpha)$.

#### Solution
$u=-t\ln x$ donne :

$$I(x)=(-\ln x)^{\alpha-1}\int_0^{+\infty}u^{-\alpha}e^{-u}\,\mathrm{d}u$$

$$\boxed{I(x)=\Gamma(1-\alpha)\,(-\ln x)^{\alpha-1}}$$

c'est-à-dire $I(x)=\frac{\Gamma(1-\alpha)}{(-\ln x)^{1-\alpha}}$ (écriture équivalente).

### Q22
> [!INDICATION]
> Étudier le signe de la dérivée de $\varphi$.

> [!INDICATION]
> Dériver $\varphi(t)=x^t t^{-\alpha}$ et factoriser ; conclure sur le signe de $\varphi'$ avec $\ln x<0$ et $\alpha>0$.

#### Solution
$$\varphi'(t)=x^t t^{-\alpha-1}(t\ln x-\alpha)<0$$

$$\boxed{\varphi\text{ strictement décroissante sur }\mathbb R_+^*.}$$

### Q23
> [!INDICATION]
> Pour une fonction positive décroissante $\varphi$, encadrer $\varphi(n)$ par $\int_n^{n+1}\varphi$ et $\int_{n-1}^n\varphi$, puis sommer de $n=1$ à $N$ et faire tendre $N\to+\infty$.

#### Solution
Avec $\varphi(t)=\frac{x^t}{t^\alpha}$, $\varphi(n)=\frac{x^n}{n^\alpha}$ :

$$\int_n^{n+1}\varphi\le\varphi(n)\le\int_{n-1}^n\varphi$$

d'où, en sommant :

$$\int_1^{+\infty}\frac{x^t}{t^\alpha}\,\mathrm{d}t\le f_\alpha(x)$$
$$\boxed{f_\alpha(x)\le I(x)}$$

> [!METHODE]
> Comparaison série/intégrale : pour $\varphi$ positive décroissante, $\sum_{n\ge1}\varphi(n)$ est encadrée par $\int_1^{+\infty}\varphi$ et $\int_0^{+\infty}\varphi$. C'est le réflexe dès qu'on voit une somme $\sum\varphi(n)$.

### Q24
> [!INDICATION]
> Encadrer $f_\alpha$ grâce à Q23, puis faire tendre $x\to1^-$ dans chaque membre.

> [!INDICATION]
> Majorer $f_\alpha$ par $I(x)$ ; minorer par $I(x)-\int_0^1\frac{x^t}{t^\alpha}\mathrm{d}t$, et constater que $\int_0^1\frac{x^t}{t^\alpha}\mathrm{d}t\le\int_0^1\frac{\mathrm{d}t}{t^\alpha}=\frac{1}{1-\alpha}$ est borné quand $I(x)\to+\infty$. Conclure avec $-\ln x\sim1-x$.

#### Solution
$f_\alpha(x)\le I(x)$ et $f_\alpha(x)\ge I(x)-\frac{1}{1-\alpha}$. Comme $I(x)=\Gamma(1-\alpha)(-\ln x)^{\alpha-1}\to+\infty$ en $1^-$ (car $\alpha-1<0$), $f_\alpha\sim I(x)$, et $-\ln x\sim1-x$ :

$$\boxed{f_\alpha(x)\sim\frac{\Gamma(1-\alpha)}{(1-x)^{1-\alpha}}\quad(x\to1^-).}$$

#### Compléments de cours — Partie III (intégrales impropres, fonction $\Gamma$, comparaison série/intégrale)

**Convergence d'une intégrale impropre.** On coupe en chaque borne singulière : en $0$, $\frac{x^t}{t^\alpha}\sim\frac{1}{t^\alpha}$ est intégrable ssi $\alpha<1$ (Q20) ; en $+\infty$, $x^t=e^{t\ln x}$ avec $\ln x<0$ l'emporte sur toute puissance de $t$. **Fonction $\Gamma$.** $\Gamma(s)=\int_0^{+\infty}t^{s-1}e^{-t}\mathrm{d}t$ est définie sur $\mathbb R_+^*$ ; le changement de variable $u=-t\ln x$ transforme $I(x)$ en $\Gamma(1-\alpha)(-\ln x)^{\alpha-1}$ (Q21).

**Comparaison série/intégrale.** Si $\varphi$ est positive et décroissante sur $\mathbb R_+^*$ (Q22), alors pour $n\ge1$ : $\int_n^{n+1}\varphi\le\varphi(n)\le\int_{n-1}^n\varphi$, d'où en sommant $\int_1^{+\infty}\varphi\le\sum_{n\ge1}\varphi(n)\le\int_0^{+\infty}\varphi$ (Q23). Appliqué à $\varphi(t)=\frac{x^t}{t^\alpha}$ (décroissante d'après Q22), cela encadre $f_\alpha(x)$ par deux intégrales dont l'une est $I(x)$ et l'autre $I(x)-O(1)$ : comme $I(x)\to+\infty$ en $1^-$, on a $f_\alpha\sim I$, et $-\ln x\sim1-x$ conclut (Q24). Le résultat $f_\alpha(x)\sim\Gamma(1-\alpha)(1-x)^{\alpha-1}$ est le comportement classique du polylogarithme $\mathrm{Li}_\alpha$ au bord de son disque.

## Problème 2 — Pour tout $C\in M_n(\mathbb C)$, $\det(I_n+C\overline C)\in\mathbb R_+$

Le but est de montrer que $\det(I_n+C\overline C)$ est un réel positif. **Rappel de cours** : déterminant d'une matrice diagonale (produit des coefficients diagonaux) ; réduction des endomorphismes symétriques réels ($C=PDP^{-1}$ avec $P$ orthogonale) ; $\det(\overline A)=\overline{\det A}$ ; pour les matrices par blocs, produit et déterminant de matrices triangulaires par blocs ; deux matrices semblables ont même polynôme caractéristique.

## Partie I — Trois cas particuliers

### Q25
> [!INDICATION]
> Commencer par calculer le produit $C\overline C$.

> [!INDICATION]
> Si $C=\mathrm{diag}(c_1,\dots,c_n)$, que vaut $C\overline C$ ? Et le déterminant de $I_n+C\overline C$ ?

#### Solution
$C\overline C=\mathrm{diag}(|c_1|^2,\dots,|c_n|^2)$, donc :

$$\boxed{\det(I_n+C\overline C)=\prod_{k=1}^n(1+|c_k|^2)}$$
$$\boxed{\det(I_n+C\overline C)\ge1}$$

avec égalité si et seulement si $C=0$ ; en particulier le déterminant est réel.

### Q26
> [!INDICATION]
> Penser au théorème spectral réel.

> [!INDICATION]
> $C$ symétrique réelle : la diagonaliser dans une base orthonormée ($C=PDP^{-1}$, $P$ orthogonale, $D$ réelle diagonale), puis calculer $\det(I_n+C^2)$.

#### Solution
$I_n+C^2=P(I_n+D^2)P^{-1}$, donc :

$$\boxed{\det(I_n+C^2)=\prod_{k=1}^n(1+\lambda_k^2)}$$
$$\boxed{\det(I_n+C^2)\ge1}$$

avec égalité si et seulement si $D=0$, c'est-à-dire $C=0$.

### Q27
> [!INDICATION]
> Procéder par récurrence sur la taille $n$ de la matrice.

> [!INDICATION]
> Récurrence sur $n$ : développer $\det(\overline A)$ suivant la première ligne et appliquer l'hypothèse de récurrence aux mineurs.

#### Solution
$n=1$ : clair. Hérédité : $\det(\overline A)=\sum_j(-1)^{1+j}\overline{a_{1j}}\det(\overline{A_{1j}})=\overline{\sum_j(-1)^{1+j}a_{1j}\det(A_{1j})}$.

$$\boxed{\det(\overline A)=\overline{\det A}.}$$

### Q28
> [!INDICATION]
> Factoriser $I_n+C^2=(C-iI_n)(C+iI_n)$ (les deux commutent) ; remarquer que $C+iI_n=\overline{C-iI_n}$ car $C$ est réelle, et appliquer Q27.

#### Solution
$$\det(I_n+C^2)=\det(C-iI_n)\det(C+iI_n)=|\det(C-iI_n)|^2$$

$$\boxed{\det(I_n+C^2)\in\mathbb R_+}$$
$$\boxed{\det(I_n+C^2)=0\iff i\in\mathrm{Sp}(C)}$$

#### Compléments de cours — Partie I (déterminants et réduction)

**Matrice diagonale.** $\det(\mathrm{diag}(d_1,\dots,d_n))=\prod d_k$ : en particulier $I_n+C\overline C$ est diagonale de terme $1+|c_k|^2$ quand $C$ est diagonale (Q25).

**Réduction des symétriques réelles.** Toute matrice symétrique réelle est diagonalisable dans une base orthonormée : $C=PDP^{-1}$ avec $P$ orthogonale ($P^{-1}=P^{T}$) et $D$ diagonale réelle (Q26). Les valeurs propres d'une matrice symétrique réelle sont réelles.

**Conjugué d'un déterminant.** $\det(\overline A)=\overline{\det A}$, par récurrence sur la taille en développant suivant une ligne (Q27). Conséquence utile (Q28) : si $A$ est réelle, $\det(A+iI_n)=\overline{\det(A-iI_n)}$, donc $\det(A-iI_n)\det(A+iI_n)=|\det(A-iI_n)|^2\in\mathbb R_+$.

## Partie II — Le cas général

**Rappel de cours** : produit de matrices par blocs ; une matrice triangulaire par blocs a pour déterminant le produit des déterminants des blocs diagonaux ; la similitude $PMP^{-1}$ échange les deux blocs diagonaux (avec $P=\begin{pmatrix}0&I\\ I&0\end{pmatrix}$) ou change le signe des blocs extra-diagonaux (avec $Q=\begin{pmatrix}I&0\\0&-I\end{pmatrix}$) ; si $M$ et $\overline M$ sont semblables, $\chi_M$ est à coefficients réels. L'application $\Omega\begin{pmatrix}X\\ Y\end{pmatrix}=\begin{pmatrix}-\overline Y\\ \overline X\end{pmatrix}$ est **anti-linéaire** ($\Omega(\lambda v)=\overline\lambda\Omega(v)$) et vérifie $\Omega^2=-\mathrm{id}$ : c'est une « structure quaternionienne », qui force les dimensions des sous-espaces stables à être paires.

### Q29
> [!INDICATION]
> Le second facteur du produit est triangulaire par blocs inférieure, de déterminant $1$.

> [!INDICATION]
> Effectuer le produit par blocs $\begin{pmatrix}I_n&-C\\ \overline C&I_n\end{pmatrix}\begin{pmatrix}I_n&0\\ -\overline C&I_n\end{pmatrix}$ ; prendre le déterminant des deux côtés.

#### Solution
Le produit vaut $\begin{pmatrix}I_n+C\overline C&-C\\ 0&I_n\end{pmatrix}$, de déterminant $\det(I_n+C\overline C)$, et le second facteur a pour déterminant $1$. Donc, avec $C_0=\begin{pmatrix}I_n&-C\\ \overline C&I_n\end{pmatrix}$ :

$$\boxed{\det(I_n+C\overline C)=\det(C_0).}$$

### Q30
> [!INDICATION]
> Dans une base $(f_1,f_2)$, la matrice d'un endomorphisme a pour colonnes les coordonnées des images des $f_i$.

> [!INDICATION]
> Exprimer $\phi(e_2)$ et $\phi(e_1)$ dans la base $(e_2,e_1)$ : les colonnes de la nouvelle matrice sont les coordonnées de ces images.

#### Solution
$$\boxed{\text{Matrice de }\phi\text{ dans }(e_2,e_1)\ :\ \begin{pmatrix}u&t\\ s&r\end{pmatrix}}$$

### Q31
> [!INDICATION]
> Chercher des matrices de similitude diagonales par blocs, à blocs $I_n$, $0$ ou $-I_n$.

> [!INDICATION]
> S'inspirer de Q30 avec $e_1,e_2$ remplacés par les blocs : $P=\begin{pmatrix}0&I_n\\ I_n&0\end{pmatrix}$ échange les blocs diagonaux. Pour les signes, $Q=\begin{pmatrix}I_n&0\\ 0&-I_n\end{pmatrix}$.

#### Solution
$$\boxed{\begin{pmatrix}R&S\\ T&U\end{pmatrix}\sim\begin{pmatrix}U&T\\ S&R\end{pmatrix}}$$
$$\boxed{\begin{pmatrix}R&S\\ T&U\end{pmatrix}\sim\begin{pmatrix}R&-S\\ -T&U\end{pmatrix}}$$

### Q32
> [!INDICATION]
> Passer au conjugué dans l'expression de $\chi_{C_0}$ et utiliser Q27.

> [!INDICATION]
> Montrer que $C_0$ est semblable à $\overline{C_0}$ en combinant les deux similitudes de Q31 ; conclure que $\chi_{C_0}=\chi_{\overline{C_0}}=\overline{\chi_{C_0}}$ (Q27).

#### Solution
$C_0\sim\begin{pmatrix}I_n&\overline C\\ -C&I_n\end{pmatrix}\sim\begin{pmatrix}I_n&-\overline C\\ C&I_n\end{pmatrix}=\overline{C_0}$, donc :

$$\boxed{\chi_{C_0}\in\mathbb R[X].}$$

### Q33
> [!INDICATION]
> Poser $v=\begin{pmatrix}X\\ Y\end{pmatrix}$ et traiter séparément les trois propriétés.

> [!INDICATION]
> Pour a) et b), calculer directement $C_0\Omega(v)$ et $\Omega(C_0v)$, puis $\Omega(\Omega(v))$ avec $v=\begin{pmatrix}X\\ Y\end{pmatrix}$.

> [!INDICATION]
> Pour c), appliquer la définition de $\Omega$ à $\lambda v$ et faire apparaître $\overline\lambda$.

#### Solution
Avec $\Omega\begin{pmatrix}X\\ Y\end{pmatrix}=\begin{pmatrix}-\overline Y\\ \overline X\end{pmatrix}$ :

$$\boxed{C_0\circ\Omega=\Omega\circ C_0}$$
$$\boxed{\Omega^2=-\mathrm{id}}$$
$$\boxed{\Omega(\lambda v)=\overline\lambda\,\Omega(v)}$$

### Q34
> [!INDICATION]
> Pour la liberté, supposer une combinaison linéaire nulle de $v$ et $\Omega(v)$.

> [!INDICATION]
> Supposer $av+b\,\Omega(v)=0$, appliquer $\Omega$ (attention : $\Omega$ est anti-linéaire et $\Omega^2=-\mathrm{id}$), et conclure avec $|a|^2+|b|^2$.

#### Solution
Le système en $(v,\Omega(v))$ a pour déterminant $|a|^2+|b|^2\ne0$ si $(a,b)\ne(0,0)$, ce qui contredit $v\ne0$. Donc la famille est libre. Le plan $\mathrm{Vect}(v,\Omega(v))$ est stable car $\Omega(v)$ et $\Omega^2(v)=-v$ y sont.

$$\boxed{(v,\Omega(v))\text{ libre, plan stable par }\Omega.}$$

### Q35
> [!INDICATION]
> Si $w=av+b\Omega(v)\in E$, alors $\Omega(w)=\overline a\Omega(v)-\overline b v\in E$ (stabilité de $E$) ; conclure comme en Q34 que $a=b=0$.

#### Solution
Si $(a,b)\ne(0,0)$, le déterminant $|a|^2+|b|^2$ permet d'exprimer $v$ dans $E$, contradiction. Donc $w=0$ :

$$\boxed{E\cap\mathrm{Vect}(v,\Omega(v))=\{0\}.}$$

### Q36
> [!INDICATION]
> $\Omega$ est bijective (Q33b) ; utiliser la commutation Q33a pour faire sortir $\Omega$ des puissances de $(\lambda I-C_0)$.

> [!INDICATION]
> Montrer par récurrence sur $k$ que $(\lambda I-C_0)^k\Omega(v)=\Omega((\overline\lambda I-C_0)^k v)$ (utiliser Q33a,c), puis appliquer à $k=\alpha_\lambda$ pour $v\in F_\lambda$.

#### Solution
On obtient $\Omega(v)\in F_{\overline\lambda}$ pour $v\in F_\lambda$, et $\Omega$ bijective donne :

$$\boxed{\Omega(F_\lambda)=F_{\overline\lambda}}$$
$$\boxed{\Omega(F_\lambda)=F_\lambda\quad\text{si }\lambda\in\mathbb R}$$

### Q37
> [!INDICATION]
> Pour $\lambda$ réel, $F_\lambda$ est stable par $\Omega$ avec $\Omega^2=-\mathrm{id}$ anti-linéaire. Montrer qu'un tel espace a une dimension paire : récurrence, en exhibant des plans stables $\mathrm{Vect}(v,\Omega(v))$ (Q34) et en passant au quotient.

> [!INDICATION]
> Le cas de dimension $1$ est impossible : si $\Omega(e)=\mu e$, alors $\Omega^2(e)=|\mu|^2e=-e$.

#### Solution
Par récurrence sur $\dim F_\lambda$ : on extrait un plan stable $W=\mathrm{Vect}(v,\Omega(v))$, le quotient $F_\lambda/W$ hérite d'une anti-linéarité de carré $-\mathrm{id}$, donc sa dimension est paire, et $\dim F_\lambda=2+\dim(F_\lambda/W)$ est paire.

$$\boxed{\dim F_\lambda\text{ est pair pour }\lambda\in\mathbb R.}$$

> [!METHODE]
> Une application anti-linéaire $\Omega$ avec $\Omega^2=-\mathrm{id}$ sur un $\mathbb C$-espace vectoriel force la dimension complexe à être paire : c'est le même mécanisme que la multiplication par $j$ sur $\mathbb H$.

### Q38
> [!INDICATION]
> Exprimer $\det(C_0)$ à partir de $\chi_{C_0}(0)$.

> [!INDICATION]
> Écrire $\chi_{C_0}=\prod(X-\lambda)^{\alpha_\lambda}$, évaluer en $0$ (le degré $2n$ est pair), et discuter le signe de chaque facteur $(-\lambda)^{\alpha_\lambda}$ : couples conjugués (Q32) et réels de multiplicité paire (Q37).

#### Solution
$\det(C_0)=\chi_{C_0}(0)=\prod(-\lambda)^{\alpha_\lambda}$. Les paires $(\lambda,\overline\lambda)$ contribuent $|\lambda|^{2\alpha_\lambda}>0$ ; les $\lambda$ réels ont $\alpha_\lambda$ pair (Q37, avec $\dim F_\lambda=\alpha_\lambda$ admis), donc $(-\lambda)^{\alpha_\lambda}\ge0$. Ainsi $\det(C_0)\in\mathbb R_+$, et par Q29 :

$$\boxed{\det(I_n+C\overline C)\in\mathbb R_+\quad\text{pour tout }C\in M_n(\mathbb C).}$$

#### Compléments de cours — Partie II (matrices par blocs, similitude, structure anti-linéaire)

**Produits et déterminants par blocs.** Si les blocs sont de tailles compatibles, le produit se fait « ligne par colonne » comme pour des scalaires (Q29). Une matrice triangulaire par blocs a pour déterminant le produit des déterminants de ses blocs diagonaux.

**Similitude par blocs.** Avec $P=\begin{pmatrix}0&I_n\\ I_n&0\end{pmatrix}$ ($P^2=I$), $P\begin{pmatrix}R&S\\ T&U\end{pmatrix}P=\begin{pmatrix}U&T\\ S&R\end{pmatrix}$ : échange des blocs diagonaux (Q30–Q31). Avec $Q=\begin{pmatrix}I_n&0\\ 0&-I_n\end{pmatrix}$, $Q\begin{pmatrix}R&S\\ T&U\end{pmatrix}Q=\begin{pmatrix}R&-S\\ -T&U\end{pmatrix}$ : changement de signe des blocs extra-diagonaux. Deux matrices semblables ont même polynôme caractéristique ; combinées, ces deux similitudes montrent que $C_0$ est semblable à $\overline{C_0}$, donc $\chi_{C_0}=\overline{\chi_{C_0}}$ est réel (Q32).

**Structure anti-linéaire.** $\Omega\begin{pmatrix}X\\ Y\end{pmatrix}=\begin{pmatrix}-\overline Y\\ \overline X\end{pmatrix}$ vérifie $\Omega(\lambda v)=\overline\lambda\Omega(v)$ (anti-linéarité) et $\Omega^2=-\mathrm{id}$ ; elle commute à $C_0$ (Q33). Conséquences : les plans $\mathrm{Vect}(v,\Omega(v))$ sont stables de dimension 2 (Q34–Q35) ; $\Omega$ échange les espaces caractéristiques associés à $\lambda$ et $\overline\lambda$ (Q36) ; sur un espace stable par une telle $\Omega$, la dimension complexe est paire (Q37, récurrence par quotient). C'est ce qui fait « passer au réel » le produit $\prod(-\lambda)^{\alpha_\lambda}$ et conclut $\det(C_0)\in\mathbb R_+$ (Q38).

## Bilan

**Méthodes à retenir**

- **Exercice** : points critiques = annulation du gradient ; pour le signe au voisinage d'un point critique, poser $g(u,v)=f(a+u,b+v)-f(a,b)$ et passer en polaires ; minorer séparément chaque terme en $\theta$ et factoriser par la plus basse puissance de $r$ (Q1–Q4). Extremum global = bornes atteintes : tester $f$ sur des droites (Q5).
- **Séries entières** : rayon par d'Alembert ; domaine aux bornes par Riemann ($x=1$) et séries alternées ($x=-1$) (Q6–Q7) ; signe par série alternée (Q8) ; continuité par convergence normale (Q10) ; divergence en $1^-$ par comparaison à $f_1=-\ln(1-x)$ (Q11) ; fonction génératrice : $G(1)=1$ et $\mathbb E(X)=G'(1^-)$ (Q12–Q13).
- **Logarithme complexe** : définir $S$ par sa série, composer avec exp, dériver ($g'=\frac{z_0}{1+tz_0}$) et résoudre l'EDO (Q14–Q19) — plus efficace que toute manipulation directe des sommes.
- **Équivalent en $1^-$** : comparaison série/intégrale avec $\varphi(t)=\frac{x^t}{t^\alpha}$ décroissante, intégrale $\int_0^{+\infty}\frac{x^t}{t^\alpha}\mathrm{d}t=\Gamma(1-\alpha)(-\ln x)^{\alpha-1}$, et $-\ln x\sim1-x$ (Q20–Q24).
- **Problème 2** : cas particuliers d'abord (diagonale, symétrique réelle par réduction orthogonale, réelle par factorisation $C^2+I=(C-iI)(C+iI)$ et $\det\overline A=\overline{\det A}$) ; cas général par blocs : $\det(I+C\overline C)=\det C_0$, similitudes pour rendre $\chi_{C_0}$ réel, puis la structure anti-linéaire $\Omega$ ($\Omega^2=-\mathrm{id}$, commute à $C_0$) pour apparier les valeurs propres et conclure (Q29–Q38).

**Pré-requis à revoir** : dérivées partielles et définition des extremums locaux ; séries entières (d'Alembert, convergence normale, dérivation terme à terme) ; séries de Riemann et alternées ; fonctions génératrices et espérance ; fonction $\Gamma$ et changement de variable dans une intégrale impropre ; comparaison série/intégrale ; réduction des symétriques réelles ; déterminants par blocs, similitude, polynôme caractéristique ; sous-espaces stables et applications anti-linéaires.

**Questions classiques transposables** : Q2 (selle en un point critique), Q7 (domaine d'une série entière), Q11 (limite en $1^-$ par comparaison), Q13 (espérance via la dérivée de la fonction génératrice), Q19 (résolution d'EDO linéaire du premier ordre), Q21 (intégrale et $\Gamma$), Q23 (comparaison série/intégrale), Q27 ($\det\overline A=\overline{\det A}$), Q29 (déterminant par blocs), Q33–Q37 (structure anti-linéaire et dimension paire).

**Limites** : l'extraction texte de l'énoncé comportait quelques formules dégradées (barres de conjugaison, exposants, intégrandes, signes) ; elles ont été restituées par le contexte mathématique, sans ambiguïté (voir la revue). Aucune figure dans l'énoncé ; aucune valeur numérique hors énoncé n'a été inventée.
