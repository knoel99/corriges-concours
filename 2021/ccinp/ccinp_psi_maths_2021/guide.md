# CCINP PSI — Maths 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/271dc608c15227ae2b84181f1d688d5365647642#diff-17c18d4c840122d8005e12e20b7771cc5bba2aef25e9e7488958750c03998d2c) |

## Présentation du sujet

Épreuve de Mathématiques du concours CCINP, filière PSI, session 2021 (durée 4 h, **calculatrices interdites**). Le sujet comporte **un exercice et deux problèmes indépendants**, soit **38 questions** :

- **Exercice (Q1–Q5) — « Étude d'extremums »** : points critiques de $f(x,y)=x^3+y^3-3xy$, comportement de $f$ au voisinage de $(0,0)$, étude de $g(u,v)=f(1+u,1+v)-f(1,1)$ en coordonnées polaires, minoration de $g$, minimum local en $(1,1)$, extremums globaux ;
- **Problème 1 (Q6–Q24) — « Étude d'une famille de séries entières »** : $f_\alpha(x)=\sum_{n\ge1}\frac{x^n}{n^\alpha}$ — Partie I (Q6–Q13) : rayon, domaine $D_\alpha$, signe, continuité, limite en $1^-$, fonction génératrice $\lambda f_\alpha$ ;
  Partie II (Q14–Q19) : construction d'un logarithme complexe $S$ par une équation différentielle ;
  Partie III (Q20–Q24) : équivalent de $f_\alpha(x)$ en $1^-$ pour $\alpha\in\,]0,1[$, par comparaison série/intégrale et fonction $\Gamma$ ;
- **Problème 2 (Q25–Q38) — « $\det(I_n+C\overline C)\in\mathbb R_+$ »** : Partie I (Q25–Q28) trois cas particuliers (diagonale, symétrique réelle, réelle) ; Partie II (Q29–Q38) le cas général, par matrices par blocs, similitudes, polynôme caractéristique réel et structure anti-linéaire $\Omega$.

**Notions mobilisées** : dérivées partielles et extremums locaux ; séries entières (d'Alembert, convergence normale, dérivation terme à terme), séries de Riemann et alternées, probabilités discrètes (fonction génératrice, espérance) ; intégrales impropres, fonction $\Gamma$, comparaison série/intégrale, équivalents ; réduction des matrices symétriques réelles, déterminants par blocs, similitude, polynôme caractéristique, applications anti-linéaires.

**Difficulté et gestion du temps** : 4 h pour 38 questions (≈ 6 min/question en moyenne) : avancer sans s'arrêter sur les questions courtes. **Questions abordables à ne pas laisser passer** : Q1, Q2, Q6, Q7, Q9, Q14, Q15, Q25, Q27, Q30 (calculs directs), Q20–Q22 (intégrales classiques). Les questions de synthèse du problème 2 (Q32–Q38) demandent plus de recul : les réserver à la fin si le temps manque, mais ne pas les bâcler — elles forment un tout logique (Q29 → Q32 → Q33–Q37 → Q38).

**Mode d'emploi** : chercher chaque question seul, lire l'indication en cas de blocage, réessayer, puis seulement ouvrir la solution.

## Exercice — Étude d'extremums

Cette partie fait manipuler la définition des extremums locaux de fonctions de deux variables : points critiques (annulation du gradient), puis recherche de valeurs de $f$ au-dessus et en dessous de $f(0,0)$ le long de directions simples.

**Rappel de cours** : un point critique n'est pas nécessairement un extremum local (penser à la selle $x^2-y^2$) ; pour étudier $f$ au voisinage d'un point critique $(a,b)$, on pose $g(u,v)=f(a+u,b+v)-f(a,b)$ et on cherche le signe de $g$ au voisinage de $(0,0)$.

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
> Développer $f(1+u,1+v)$ par la formule du binôme. Vérifier que les termes linéaires s'annulent entre eux, puis soustraire $f(1,1)$ pour éliminer la constante.

> [!INDICATION]
> Pour la forme polaire, poser $u=r\cos\theta$, $v=r\sin\theta$ et utiliser $\cos^2+\sin^2=1$.

#### Solution
$f(1,1)=-1$ et le développement donne :

$$\boxed{g(u,v)=3u^2+3v^2-3uv+u^3+v^3}$$

$$\boxed{g(r\cos\theta,r\sin\theta)=3r^2\bigl(1-\sin\theta\cos\theta\bigr)+r^3\bigl(\cos^3\theta+\sin^3\theta\bigr)}$$

### Q4
> [!INDICATION]
> Minorer chaque facteur de l'expression polaire de Q3 : que vaut le minimum de $1-\sin\theta\cos\theta$ ? Quelle est une minoration grossière mais suffisante de $\cos^3\theta+\sin^3\theta$ ?

> [!INDICATION]
> Factoriser la borne obtenue par $r^2$ et la comparer à celle du sujet. Pour quelles valeurs de $r$ la borne obtenue est-elle strictement positive ?

#### Solution
On a $\sin\theta\cos\theta=\frac12\sin2\theta\le\frac12$, donc $1-\sin\theta\cos\theta\ge\frac12$, et $\cos^3\theta+\sin^3\theta\ge-2$. Donc, pour $r\ge0$ :

$$g(r\cos\theta,r\sin\theta)\ge\frac{3}{2}r^2-2r^3.$$

Comme $-2r^3\ge-6r^3$ pour $r\ge0$, on en déduit la minoration demandée

$$\boxed{g(r\cos\theta,r\sin\theta)\ge3r^2\Bigl(\frac12-2r\Bigr).}$$

Or $\frac32r^2-2r^3=r^2(\frac32-2r)>0$ pour $0<r<\frac34$. Ainsi $f(1+u,1+v)>f(1,1)$ dès que $0<\sqrt{u^2+v^2}<\frac34$ :

$$\boxed{f\text{ admet en }(1,1)\text{ un minimum local strict.}}$$

> [!METHODE]
> Pour minorer $r^2A(\theta)+r^3B(\theta)$, chercher des bornes indépendantes de $\theta$.
> Si $A(\theta)\ge a>0$ et $B(\theta)\ge-b$ avec $b>0$, la borne $r^2(a-br)$ est strictement positive pour $0<r<a/b$, dans toutes les directions.

### Q5
> [!INDICATION]
> Un extremum global exige une borne atteinte : tester si $f$ est non majorée ou non minorée.

> [!INDICATION]
> Chercher si $f$ est majorée/minorée sur $\mathbb R^2$ en la restreignant à des droites passant par l'origine.

#### Solution
$f(t,t)=2t^3-3t^2\to-\infty$ quand $t\to-\infty$, et $f(t,-t)=3t^2\to+\infty$ quand $t\to+\infty$ :

$$\boxed{f\text{ n'admet aucun extremum global.}}$$

#### Compléments de cours — Extremums d'une fonction de deux variables

**Points critiques.** Pour une fonction de classe $C^1$ sur un ouvert, le gradient s'annule en tout extremum local. En Q2, deux directions suffisent à exclure un extremum en $(0,0)$. En Q4, pour établir le minimum local strict en $(1,1)$, on vérifie la positivité de $g$ sur tout le disque privé de son centre, avec un même rayon $3/4$ pour tous les angles.

**Extremum global.** Un extremum global est une valeur atteinte qui majore (ou minore) toutes les autres. Une fonction non majorée n'a pas de maximum global et une fonction non minorée n'a pas de minimum global. Sur $\mathbb R^2$, non compact, l'existence d'un extremum global ne va pas de soi : tester $f$ le long de droites (Q5) est le premier réflexe.

## Problème 1 — Étude d'une famille de séries entières

Le problème étudie la famille de séries entières $f_\alpha(x)=\sum_{n\ge1}\frac{x^n}{n^\alpha}$ (c'est le polylogarithme $\mathrm{Li}_\alpha(x)$), en trois parties indépendantes : propriétés élémentaires, construction d'un logarithme complexe, équivalent en $1^-$.

## Partie I — Quelques propriétés des fonctions $f_\alpha$

**Rappel de cours** — Pour une série entière $\sum a_nx^n$ dont les coefficients sont non nuls à partir d'un certain rang, la règle de d'Alembert s'applique lorsque $\left|a_{n+1}/a_n\right|$ admet une limite. Aux bornes de l'intervalle de convergence, il faut étudier chaque série séparément.

La convergence normale d'une série de fonctions continues assure la continuité de sa somme. Pour une variable $X$ à valeurs dans $\mathbb N$, on a $G_X(1)=1$ et, si l'espérance existe, $\mathbb E(X)=G_X'(1^-)$.

### Q6
> [!INDICATION]
> Écrire la série sous la forme $\sum a_n x^n$ et appliquer la règle de d'Alembert.

> [!INDICATION]
> Appliquer la règle de d'Alembert au coefficient $a_n=\frac{1}{n^\alpha}$ : que vaut $\left(\frac{n}{n+1}\right)^\alpha$ à la limite ?

#### Solution
Posons $a_n=1/n^\alpha$. Pour $x\ne0$, on a

$$\left|\frac{a_{n+1}x^{n+1}}{a_nx^n}\right|=|x|\left(\frac{n}{n+1}\right)^\alpha\to|x|.$$

La règle de d'Alembert donne la convergence absolue pour $0<|x|<1$ et la divergence pour $|x|>1$. En $0$, la somme est nulle.

$$\boxed{R=1\text{ pour tout }\alpha.}$$

### Q7
> [!INDICATION]
> Discuter selon les zones $|x|<1$, $|x|>1$, $x=1$, $x=-1$.

> [!INDICATION]
> Utiliser Q6 pour $|x|\ne1$. Aux deux bornes, penser aux séries de Riemann et au critère des séries alternées. Vérifier d'abord si le terme général tend vers zéro.

#### Solution
- D'après Q6, il y a convergence absolue pour $|x|<1$ et divergence pour $|x|>1$.
- En $x=1$, la série de Riemann $\sum 1/n^\alpha$ converge si et seulement si $\alpha>1$.
- En $x=-1$, pour $\alpha>0$, la suite $(1/n^\alpha)$ décroît vers $0$, donc la série alternée converge. Pour $\alpha\le0$, son terme général ne tend pas vers $0$.

$$\boxed{D_\alpha=\;]-1,1[\quad(\alpha\le0)}$$
$$\boxed{D_\alpha=[-1,1[\quad(0<\alpha\le1)}$$
$$\boxed{D_\alpha=[-1,1]\quad(\alpha>1)}$$

### Q8
> [!INDICATION]
> Traiter séparément le cas $x\ge0$ et le cas $x<0$.

> [!INDICATION]
> Pour $x<0$, encadrer la somme par ses deux premières sommes partielles. La seconde peut-elle s'annuler ?

#### Solution
On suppose $\alpha>0$. Pour $x>0$ dans $D_\alpha$, tous les termes sont positifs et le premier vaut $x$.
Ainsi $f_\alpha(x)>0$, y compris pour $x=1$ lorsque $\alpha>1$. On a aussi $f_\alpha(0)=0$.

Pour $x\in[-1,0[$, posons $t=-x$. Les termes de $f_\alpha(x)=\sum_{n\ge1}(-1)^nt^n/n^\alpha$ alternent et leurs valeurs absolues décroissent strictement vers zéro. La deuxième somme partielle fournit donc le majorant

$$f_\alpha(x)\le -t+\frac{t^2}{2^\alpha}<0.$$

$$\boxed{\mathrm{signe}(f_\alpha(x))=\mathrm{signe}(x)\text{ sur }D_\alpha.}$$

### Q9
> [!INDICATION]
> Reconnaître des séries usuelles : géométrique, sa dérivée, la primitive de $\frac{1}{1-x}$.

> [!INDICATION]
> Après dérivation de la série géométrique, comment retrouver la puissance $x^n$ ? Pour $f_1$, contrôler aussi le reste de la série alternée sur $[-1,0]$.

#### Solution
Pour $|x|<1$, on somme la série géométrique à partir de $n=1$, puis on la dérive terme à terme et on multiplie par $x$ pour obtenir $f_{-1}(x)=xf_0'(x)$. On trouve

$$\boxed{f_0(x)=\frac{x}{1-x}}$$
$$\boxed{f_{-1}(x)=\frac{x}{(1-x)^2}}$$

Sur $]-1,1[$, $f_1$ est la primitive de $\sum_{n\ge1}x^{n-1}=1/(1-x)$ nulle en $0$, donc $f_1(x)=-\ln(1-x)$. Pour $-1\le x\le0$, le critère des séries alternées donne

$$\left|\sum_{n>N}\frac{x^n}{n}\right|\le\frac{|x|^{N+1}}{N+1}\le\frac1{N+1}.$$

La convergence est uniforme sur $[-1,0]$. La somme y est donc continue et la formule se prolonge en $-1$, avec $f_1(-1)=-\ln 2$.

$$\boxed{f_1(x)=-\ln(1-x)\quad\text{sur }[-1,1[}$$

### Q10
> [!INDICATION]
> Penser « convergence normale » sur le segment fermé $D_\alpha$.

> [!INDICATION]
> Si $\alpha>1$, $D_\alpha=[-1,1]$ : montrer la convergence normale sur ce segment (domination uniforme par $\frac{1}{n^\alpha}$).

#### Solution
Pour $\alpha>1$ et $x\in[-1,1]$, on a $\left|\frac{x^n}{n^\alpha}\right|\le\frac{1}{n^\alpha}$. La série majorante converge par le critère de Riemann. La série de fonctions continues converge donc normalement sur $[-1,1]$, ce qui assure la continuité de sa somme.

$$\boxed{f_\alpha\text{ continue sur }D_\alpha.}$$

### Q11
> [!INDICATION]
> Se ramener à $x\in[0,1[$ (les $x<0$ ne servent pas pour une limite en $1^-$) et comparer à $f_1$.

> [!INDICATION]
> Pour $x\in[0,1[$, comparer $f_\alpha$ à $f_1$ terme à terme (utiliser $\alpha\le1$), puis conclure avec $-\ln(1-x)$.

#### Solution
Pour $\alpha\le1$ et $x\in[0,1[$, $n^\alpha\le n$ pour $n\ge1$, donc $\frac{x^n}{n^\alpha}\ge\frac{x^n}{n}$
et $f_\alpha(x)\ge f_1(x)=-\ln(1-x)\to+\infty$ quand $x\to1^-$.

$$\boxed{\lim_{x\to1^-}f_\alpha(x)=+\infty.}$$

### Q12
> [!INDICATION]
> Utiliser la propriété fondamentale d'une fonction génératrice : sa valeur en $1$.

> [!INDICATION]
> Identifier les coefficients des deux séries entières en $0$. Que vaut la somme des probabilités obtenues ?

#### Solution
Par unicité des coefficients du développement en série entière de $G_\alpha=\lambda f_\alpha$, on a $\mathbb P(X_\alpha=k)=\lambda/k^\alpha$ pour $k\ge1$.

Leur somme vaut $1$, donc $\lambda>0$ et la série de Riemann $\sum_{k\ge1}1/k^\alpha$ converge. Ainsi $\alpha>1$ d'après Q7 et $\lambda f_\alpha(1)=1$.

$$\boxed{\alpha>1}$$
$$\boxed{\lambda=\frac{1}{f_\alpha(1)}}$$

### Q13
> [!INDICATION]
> L'espérance d'une variable de $\mathbb N^*$ se lit sur la dérivée en $1^-$ de sa fonction génératrice.

> [!INDICATION]
> Exprimer $G_\alpha'(x)$ à l'aide de $f_{\alpha-1}(x)$. Utiliser Q10 et Q11, puis le théorème des accroissements finis entre $x$ et $1$.

#### Solution
Une variable à valeurs dans $\mathbb N$ admet une espérance si et seulement si sa fonction génératrice est dérivable à gauche en $1$. Pour $0<x<1$, la dérivation terme à terme donne

$$G_\alpha'(x)=\lambda\sum_{n\ge1}\frac{x^{n-1}}{n^{\alpha-1}}=\frac{\lambda}{x}f_{\alpha-1}(x).$$

Si $\alpha>2$, Q10 donne $G_\alpha'(x)\to\lambda f_{\alpha-1}(1)$ en $1^-$. Si $1<\alpha\le2$, Q11 et $\lambda>0$ donnent $G_\alpha'(x)\to+\infty$.

Comme $G_\alpha$ est continue en $1$ par Q10 et Q12, le théorème des accroissements finis donne, pour un certain $c_x\in\,]x,1[$,

$$\frac{G_\alpha(1)-G_\alpha(x)}{1-x}=G_\alpha'(c_x).$$

Lorsque $x\to1^-$, $c_x\to1^-$ également. Le taux d'accroissement a donc une limite finie exactement dans le premier cas, et celle-ci vaut alors $\mathbb E(X_\alpha)$. On conclut avec Q12.

$$\boxed{\mathbb E(X_\alpha)\text{ existe si et seulement si }\alpha>2}$$

Pour $\alpha>2$, on obtient

$$\boxed{\mathbb E(X_\alpha)=\frac{f_{\alpha-1}(1)}{f_\alpha(1)}}$$

> [!PIEGE]
> Ne pas oublier que Q12 impose déjà $\alpha>1$ : la condition « $\alpha>2$ » s'entend avec $\alpha>1$.

#### Compléments de cours — Partie I (séries entières et probabilités discrètes)

**Rayon de convergence.** Ici, pour $x\ne0$, la règle de d'Alembert compare $\left|\frac{a_{n+1}x^{n+1}}{a_nx^n}\right|$ à $1$. On a $\left(\frac{n}{n+1}\right)^\alpha\to1$ pour tout $\alpha$, d'où un rayon toujours égal à $1$ (Q6).

Aux points $x=\pm1$ du cercle, le rayon seul ne permet pas de conclure : on discute directement (Riemann en $+1$, critère des séries alternées en $-1$, Q7).

**Convergence normale.** Si $|f_n(x)|\le M_n$ sur un segment $I$ avec $\sum M_n<+\infty$, alors $\sum f_n$ converge normalement sur $I$. Si les $f_n$ sont continues, leur somme l'est aussi (Q10). La dérivation terme à terme de Q17 repose sur le théorème de dérivation des séries entières à l'intérieur de leur intervalle de convergence.

**Fonction génératrice.** Pour $X$ à valeurs dans $\mathbb N$, $G_X(s)=\mathbb E(s^X)=\sum_{k\ge0}\mathbb P(X=k)s^k$ sur $[-1,1]$.
On a toujours $G_X(1)=1$ et $G_X$ est croissante sur $[0,1]$.

L'espérance existe si et seulement si $G_X$ est dérivable à gauche en $1$. Dans ce cas, $\mathbb E(X)=G_X'(1^-)$.

On peut aussi retrouver Q13 directement. Avec la loi de Q12, la série définissant l'espérance est $\lambda\sum_{k\ge1}1/k^{\alpha-1}$. Elle converge exactement pour $\alpha>2$ et vaut alors $\lambda f_{\alpha-1}(1)$.

## Partie II — Un logarithme complexe

Cette partie construit, pour $|z|<1$, un logarithme de $1+z$ à partir du développement en série entière (DSE) du logarithme réel. On étudie $g(t)=S(tz_0)$ en faisant varier le paramètre réel $t$ sur $[0,1]$, puis on résout l'équation différentielle vérifiée par $h=\exp\circ g$.

### Q14
> [!INDICATION]
> C'est le DSE usuel de $\ln(1+x)$, à donner sans démonstration.

#### Solution
$$\boxed{\ln(1+x)=\sum_{n\ge1}(-1)^{n+1}\frac{x^n}{n}\quad\text{pour }x\in\,]-1,1[}$$

### Q15
> [!INDICATION]
> Le rayon se calcule comme en Q6 ; pour $x$ réel de $]-1,1[$, reconnaître le DSE de Q14.

> [!INDICATION]
> Comparer les valeurs absolues des coefficients de $S$ à celles des coefficients de $f_1$. Que donne ensuite la composition avec l'exponentielle sur l'intervalle réel de convergence ?

#### Solution
Les coefficients de $S$ ont pour valeurs absolues $1/n$, comme ceux de $f_1$. D'après Q6, le rayon vaut donc $R=1$. Pour $x\in\,]-1,1[$, Q14 donne $S(x)=\ln(1+x)$, donc

$$\boxed{\exp(S(x))=1+x.}$$

### Q16
> [!INDICATION]
> Voir $g$ comme une série entière en la variable $t$, de terme général en $t^n$.

> [!INDICATION]
> $g(t)=S(tz_0)$ : série entière en $t$ de coefficient $(-1)^{n-1}\frac{z_0^n}{n}$. Isoler le cas $z_0=0$ avant d'appliquer la règle de d'Alembert.

#### Solution
Si $z_0=0$, tous les coefficients sont nuls. Sinon, les coefficients $b_n=(-1)^{n-1}z_0^n/n$ vérifient $|b_{n+1}/b_n|=|z_0|n/(n+1)\to|z_0|$. La règle de d'Alembert donne donc

$$\boxed{R_g=\begin{cases}+\infty & \text{si }z_0=0,\\ 1/|z_0| & \text{si }0<|z_0|<1.\end{cases}}$$

Dans les deux cas, $R_g>1$.

### Q17
> [!INDICATION]
> La régularité de $g$ sur $[0,1]$ découle de son rayon de convergence (Q16).

> [!INDICATION]
> Dériver la série entière à l'intérieur de son intervalle de convergence et reconnaître une somme géométrique.

#### Solution
D'après Q16, $[0,1]\subset\,]-R_g,R_g[$. La somme $g$ est donc de classe $C^\infty$ sur un ouvert contenant $[0,1]$.

Pour $t\in[0,1]$, on dérive terme à terme et on somme la série géométrique de raison $-z_0t$, de module strictement inférieur à $1$.

$$g'(t)=\sum_{n\ge1}(-1)^{n-1}z_0^n t^{n-1}=z_0\sum_{m\ge0}(-z_0t)^m$$

$$\boxed{g'(t)=\frac{z_0}{1+tz_0}\text{ sur }[0,1].}$$

### Q18
> [!INDICATION]
> Dériver $h=\exp\circ g$ comme une composée de fonctions.

> [!INDICATION]
> Écrire $g=u+iv$ avec $u,v$ réelles, puis exprimer l'exponentielle complexe à l'aide de $\cos$ et $\sin$.

#### Solution
Posons $g=u+iv$ avec $u$ et $v$ réelles. En dérivant $h=e^u(\cos v+i\sin v)$ par rapport à la variable réelle $t$, on obtient

$$h'=u'h+iv'h=g'h.$$

La formule de Q17 donne alors

$$\boxed{h'(t)=\frac{z_0}{1+tz_0}\,h(t)\text{ sur }[0,1].}$$

### Q19
> [!INDICATION]
> Chercher une solution affine qui ne s'annule pas sur $[0,1]$. Comment en déduire toutes les solutions ?

> [!INDICATION]
> Vérifier que $1+tz_0\ne0$ sur $[0,1]$, puis dériver $\frac{h(t)}{1+tz_0}$. Utiliser ensuite $g(0)$ et $g(1)$.

#### Solution
Pour $t\in[0,1]$, on a $|tz_0|\le|z_0|<1$, donc $1+tz_0\ne0$. Or

$$\left(\frac{h(t)}{1+tz_0}\right)'=\frac{(1+tz_0)h'(t)-z_0h(t)}{(1+tz_0)^2}.$$

L'équation de Q18 équivaut à la nullité de cette dérivée. Le quotient est donc constant sur $[0,1]$ et les solutions sont exactement les fonctions $h(t)=C(1+tz_0)$, avec $C\in\mathbb C$.

Ici $h(0)=\exp(g(0))=1$ donne $C=1$. En $t=1$, on a $g(1)=S(z_0)$, d'où

$$\boxed{\exp(S(z_0))=1+z_0.}$$

> [!METHODE]
> Pour montrer qu'une série entière définit un logarithme : composer avec exp, dériver, résoudre l'EDO obtenue — c'est plus simple que de manipuler les sommes directement.

#### Compléments de cours — Partie II (série entière de ln, équation différentielle)

**Le DSE de $\ln(1+x)$.** $\ln(1+x)=\sum_{n\ge1}(-1)^{n+1}\frac{x^n}{n}$ sur $\,]-1,1[$, obtenu en primitivant terme à terme la série géométrique $\frac{1}{1+x}=\sum(-x)^n$. La série $S(z)=-\sum\frac{(-z)^n}{n}$ définit une fonction sur le disque $|z|<1$ (Q15).

**De la série à l'EDO.** Pour $|z_0|<1$, $g(t)=S(tz_0)$ a un rayon de convergence strictement supérieur à $1$ (Q16).
La fonction $g$ est donc $C^\infty$ sur un ouvert contenant $[0,1]$, et sa dérivée s'obtient terme à terme. C'est une série géométrique de raison $-z_0t$ (Q17).

Alors $h=\exp\circ g$ vérifie $h'=\frac{z_0}{1+tz_0}h$ (Q18), équation linéaire du premier ordre dont la solution est $h(t)=h(0)(1+tz_0)$ ; avec $h(0)=1$, on obtient en $t=1$ que $\exp(S(z_0))=1+z_0$ (Q19)
Ainsi, pour $|z|<1$, $S(z)$ est un logarithme de $1+z$.

## Partie III — Un équivalent de $f_\alpha(x)$ quand $x\to1^-$, $\alpha\in\,]0,1[$

**Rappel de cours** : fonction $\Gamma(s)=\int_0^{+\infty}t^{s-1}e^{-t}\mathrm{d}t$ sur $\mathbb R_+^*$.

L'astuce est de comparer la série $f_\alpha(x)=\sum\frac{x^n}{n^\alpha}$ à l'intégrale $\int\frac{x^t}{t^\alpha}\mathrm{d}t$ (même "terme" avec $t$ continu), via la monotonie de $t\mapsto\frac{x^t}{t^\alpha}$.
Le changement de variable $u=-t\ln x$ fait apparaître $\Gamma(1-\alpha)$.
Enfin, $-\ln x\sim1-x$ en $1$.

### Q20
> [!INDICATION]
> Une intégrale impropre converge si chaque borne singulière est contrôlée séparément.

> [!INDICATION]
> Couper en $\int_0^1+\int_1^{+\infty}$ : en $0$, comparer à $\frac{1}{t^\alpha}$ (intégrable car $\alpha<1$).
> En $+\infty$, utiliser la décroissance exponentielle de $x^t$ ($\ln x<0$).

#### Solution
Pour $0<x<1$, l'intégrande est continue et positive sur $]0,+\infty[$. Près de $0$, on a $\frac{x^t}{t^\alpha}\le\frac{1}{t^\alpha}$ et $\int_0^1\frac{\mathrm{d}t}{t^\alpha}=\frac{1}{1-\alpha}<+\infty$.

À l'infini, comme $\ln x<0$, la décroissance exponentielle de $e^{t\ln x}$ donne $\frac{x^t}{t^\alpha}=o(1/t^2)$, ce qui assure la convergence.

$$\boxed{I(x)\text{ converge pour tout }x\in\,]0,1[.}$$

### Q21
> [!INDICATION]
> Changement de variable $u=-t\ln x$ pour faire apparaître $e^{-u}u^{-\alpha}$ ; reconnaître $\Gamma(1-\alpha)$.

#### Solution
Comme $-\ln x>0$, le changement de variable $u=-t\ln x$ conserve les bornes $0$ et $+\infty$. Avec $\mathrm{d}t=\mathrm{d}u/(-\ln x)$ et $x^t=e^{-u}$, on obtient

$$I(x)=(-\ln x)^{\alpha-1}\int_0^{+\infty}u^{-\alpha}e^{-u}\,\mathrm{d}u$$

$$\boxed{I(x)=\Gamma(1-\alpha)\,(-\ln x)^{\alpha-1}}$$

c'est-à-dire $I(x)=\frac{\Gamma(1-\alpha)}{(-\ln x)^{1-\alpha}}$ (écriture équivalente).

### Q22
> [!INDICATION]
> Étudier le signe de la dérivée de $\varphi$.

> [!INDICATION]
> Dériver $\varphi(t)=x^t t^{-\alpha}$ et factoriser ; conclure sur le signe de $\varphi'$ avec $\ln x<0$ et $\alpha>0$.

#### Solution
Pour $x\in\,]0,1[$ fixé, posons $\varphi(t)=x^t t^{-\alpha}$. Comme $\ln x<0$ et $\alpha>0$, on obtient pour tout $t>0$

$$\varphi'(t)=x^t t^{-\alpha-1}(t\ln x-\alpha)<0.$$

$$\boxed{\varphi\text{ strictement décroissante sur }\mathbb R_+^*.}$$

### Q23
> [!INDICATION]
> Pour une fonction positive décroissante $\varphi$, encadrer $\varphi(n)$ par $\int_n^{n+1}\varphi$ et $\int_{n-1}^n\varphi$.
> Sommer ensuite de $n=1$ à $N$ et faire tendre $N\to+\infty$.

#### Solution
D'après Q22, $\varphi(t)=x^t/t^\alpha$ est décroissante. Sur $[n,n+1]$, elle est majorée par $\varphi(n)$ et sur $]n-1,n]$, elle est minorée par $\varphi(n)$.

Pour $n=1$, l'intégrale en $0$ converge d'après Q20. En intégrant sur ces intervalles de longueur $1$, on obtient

$$\int_n^{n+1}\varphi\le\varphi(n)\le\int_{n-1}^n\varphi$$

En sommant de $n=1$ à $N$, on encadre la somme partielle entre $\int_1^{N+1}\varphi$ et $\int_0^N\varphi$. Le passage à la limite est justifié par Q6 et Q20, d'où

$$\boxed{\int_1^{+\infty}\frac{x^t}{t^\alpha}\,\mathrm{d}t\le f_\alpha(x)\le I(x).}$$

> [!METHODE]
> Pour une fonction $\varphi$ positive, décroissante et intégrable sur $]0,+\infty[$, les rectangles de largeur $1$ donnent un encadrement de $\sum_{n\ge1}\varphi(n)$ par $\int_1^{+\infty}\varphi$ et $\int_0^{+\infty}\varphi$.

### Q24
> [!INDICATION]
> Diviser l'encadrement de Q23 par $I(x)$ avant de faire tendre $x$ vers $1$ par valeurs inférieures.

> [!INDICATION]
> Majorer l'intégrale sur $]0,1]$ indépendamment de $x$. Quel est alors son poids dans le quotient par $I(x)$ quand $x\to1^-$ ? Conclure avec $-\ln x\sim1-x$.

#### Solution
Par Q23, la différence entre $I(x)$ et $f_\alpha(x)$ est positive ou nulle et vérifie

$$0\le I(x)-f_\alpha(x)\le\int_0^1\frac{x^t}{t^\alpha}\,\mathrm{d}t.$$

Cette intégrale est majorée par $\int_0^1 t^{-\alpha}\,\mathrm{d}t=1/(1-\alpha)$, indépendamment de $x$. D'après Q21, $I(x)=\Gamma(1-\alpha)(-\ln x)^{\alpha-1}\to+\infty$ en $1^-$ car $\alpha-1<0$.

En divisant par $I(x)$, on obtient $f_\alpha(x)/I(x)\to1$. Enfin, $-\ln x\sim1-x$, donc

$$\boxed{f_\alpha(x)\sim\frac{\Gamma(1-\alpha)}{(1-x)^{1-\alpha}}\quad(x\to1^-).}$$

#### Compléments de cours — Partie III (intégrales impropres, fonction $\Gamma$, comparaison série/intégrale)

**Convergence d'une intégrale impropre.** On coupe en chaque borne singulière : en $0$, $\frac{x^t}{t^\alpha}\sim\frac{1}{t^\alpha}$ est intégrable ssi $\alpha<1$ (Q20).
En $+\infty$, $x^t=e^{t\ln x}$ avec $\ln x<0$ l'emporte sur toute puissance de $t$.

**Fonction $\Gamma$.** $\Gamma(s)=\int_0^{+\infty}t^{s-1}e^{-t}\mathrm{d}t$ est définie sur $\mathbb R_+^*$.
Le changement de variable $u=-t\ln x$ transforme $I(x)$ en $\Gamma(1-\alpha)(-\ln x)^{\alpha-1}$ (Q21).

**Comparaison série/intégrale.** Si $\varphi$ est positive, décroissante et intégrable sur $\mathbb R_+^*$, alors pour $n\ge1$ : $\int_n^{n+1}\varphi\le\varphi(n)\le\int_{n-1}^n\varphi$, d'où en sommant $\int_1^{+\infty}\varphi\le\sum_{n\ge1}\varphi(n)\le\int_0^{+\infty}\varphi$ (Q23).

Appliqué à $\varphi(t)=\frac{x^t}{t^\alpha}$ (Q20 et Q22), cela encadre $f_\alpha(x)$ par deux intégrales dont l'une est $I(x)$ et l'autre $I(x)-O(1)$.
Comme $I(x)\to+\infty$ en $1^-$, on a $f_\alpha\sim I$, et $-\ln x\sim1-x$ conclut (Q24).
Le résultat $f_\alpha(x)\sim\Gamma(1-\alpha)(1-x)^{\alpha-1}$ est le comportement classique du polylogarithme $\mathrm{Li}_\alpha$ quand $x$ tend vers $1$ par valeurs inférieures.

## Problème 2 — Pour tout $C\in M_n(\mathbb C)$, $\det(I_n+C\overline C)\in\mathbb R_+$

Le but est de montrer que $\det(I_n+C\overline C)$ est un réel positif. **Rappel de cours** : déterminant d'une matrice diagonale (produit des coefficients diagonaux) ; réduction des endomorphismes symétriques réels ($C=PDP^{-1}$ avec $P$ orthogonale) ; $\det(\overline A)=\overline{\det A}$ ; pour les matrices par blocs, produit et déterminant de matrices triangulaires par blocs ; deux matrices semblables ont même polynôme caractéristique.

## Partie I — Trois cas particuliers

### Q25
> [!INDICATION]
> Commencer par calculer le produit $C\overline C$.

> [!INDICATION]
> Si $C=\mathrm{diag}(c_1,\dots,c_n)$, que vaut $C\overline C$ ? Et le déterminant de $I_n+C\overline C$ ?

#### Solution
Si $C=\mathrm{diag}(c_1,\ldots,c_n)$, alors $C\overline C=\mathrm{diag}(|c_1|^2,\dots,|c_n|^2)$. On prend le produit des termes diagonaux de $I_n+C\overline C$, tous réels et supérieurs ou égaux à $1$. Ainsi,

$$\boxed{\det(I_n+C\overline C)=\prod_{k=1}^n(1+|c_k|^2)}$$
$$\boxed{\det(I_n+C\overline C)\ge1}$$

L'égalité exige que chaque facteur vaille $1$, donc que tous les $c_k$ soient nuls. Réciproquement, $C=0$ donne bien l'égalité.

### Q26
> [!INDICATION]
> Penser au théorème spectral réel.

> [!INDICATION]
> $C$ symétrique réelle : la diagonaliser dans une base orthonormée ($C=PDP^{-1}$, $P$ orthogonale, $D$ réelle diagonale), puis calculer $\det(I_n+C^2)$.

#### Solution
Le théorème spectral donne $C=PDP^{-1}$ avec $P$ orthogonale et $D=\mathrm{diag}(\lambda_1,\ldots,\lambda_n)$ réelle. Ainsi $I_n+C^2=P(I_n+D^2)P^{-1}$. En prenant le déterminant, on trouve

$$\boxed{\det(I_n+C^2)=\prod_{k=1}^n(1+\lambda_k^2)}$$
$$\boxed{\det(I_n+C^2)\ge1}$$

avec égalité si et seulement si $D=0$, c'est-à-dire $C=0$.

### Q27
> [!INDICATION]
> Procéder par récurrence sur la taille $n$ de la matrice.

> [!INDICATION]
> Récurrence sur $n$ : développer $\det(\overline A)$ suivant la première ligne et appliquer l'hypothèse de récurrence aux mineurs.

#### Solution
En taille $1$, l'identité se réduit à $\det([\overline a])=\overline a$. Pour $n\ge2$, supposons-la vraie en taille $n-1$.
Notons $A_{1j}$ la matrice obtenue en supprimant la première ligne et la colonne $j$ de $A$.

Développons suivant la première ligne. Les sous-matrices de $\overline A$ qui interviennent sont les conjuguées des $A_{1j}$, donc l'hypothèse de récurrence donne

$$\begin{aligned}\det(\overline A)&=\sum_{j=1}^n(-1)^{1+j}\overline{a_{1j}}\,\overline{\det(A_{1j})}\\&=\overline{\sum_{j=1}^n(-1)^{1+j}a_{1j}\det(A_{1j})}.\end{aligned}$$

On reconnaît le conjugué du développement de $\det A$, ce qui conclut la récurrence.

$$\boxed{\det(\overline A)=\overline{\det A}.}$$

### Q28
> [!INDICATION]
> Factoriser $I_n+C^2=(C-iI_n)(C+iI_n)$ (les deux commutent) ; remarquer que $C+iI_n=\overline{C-iI_n}$ car $C$ est réelle, et appliquer Q27.

#### Solution
Comme $C$ est réelle, $C+iI_n=\overline{C-iI_n}$. En factorisant $I_n+C^2$ et en appliquant Q27, on trouve

$$\det(I_n+C^2)=\det(C-iI_n)\det(C+iI_n)=|\det(C-iI_n)|^2.$$

$$\boxed{\det(I_n+C^2)\in\mathbb R_+}$$

Ce carré s'annule exactement lorsque $C-iI_n$ n'est pas inversible, d'où

$$\boxed{\det(I_n+C^2)=0\iff i\in\mathrm{Sp}(C)}$$

#### Compléments de cours — Partie I (déterminants et réduction)

**Matrice diagonale.** $\det(\mathrm{diag}(d_1,\dots,d_n))=\prod d_k$ : en particulier $I_n+C\overline C$ est diagonale de terme $1+|c_k|^2$ quand $C$ est diagonale (Q25).

**Réduction des symétriques réelles.** Toute matrice symétrique réelle est diagonalisable dans une base orthonormée : $C=PDP^{-1}$ avec $P$ orthogonale ($P^{-1}=P^{T}$) et $D$ diagonale réelle (Q26). Les valeurs propres d'une matrice symétrique réelle sont réelles.

**Conjugué d'un déterminant.** $\det(\overline A)=\overline{\det A}$, par récurrence sur la taille en développant suivant une ligne (Q27). Conséquence utile (Q28) : si $A$ est réelle, $\det(A+iI_n)=\overline{\det(A-iI_n)}$, donc $\det(A-iI_n)\det(A+iI_n)=|\det(A-iI_n)|^2\in\mathbb R_+$.

## Partie II — Le cas général

**Rappel de cours** — Une matrice triangulaire par blocs a pour déterminant le produit des déterminants des blocs diagonaux. Deux matrices semblables ont le même polynôme caractéristique.

Pour étudier $C_0$, on utilisera ensuite l'application $\Omega\begin{pmatrix}X\\ Y\end{pmatrix}=\begin{pmatrix}-\overline Y\\ \overline X\end{pmatrix}$. Lorsqu'on lui applique une combinaison linéaire, il faut penser à conjuguer les scalaires.

### Q29
> [!INDICATION]
> Observer que le second facteur est une matrice triangulaire inférieure par blocs, de déterminant $1$.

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
Dans l'ordre $(e_2,e_1)$, on a $\phi(e_2)=ue_2+se_1$ et $\phi(e_1)=te_2+re_1$. Les colonnes de la matrice sont donc les coordonnées de ces deux vecteurs dans cet ordre.

$$\boxed{\mathrm{Mat}_{(e_2,e_1)}(\phi)=\begin{pmatrix}u&t\\ s&r\end{pmatrix}}$$

### Q31
> [!INDICATION]
> Chercher d'abord une matrice de permutation par blocs, puis une matrice diagonale par blocs.

> [!INDICATION]
> Pour la première similitude, échanger les deux groupes de $n$ vecteurs de la base. Pour la seconde, changer le signe des $n$ derniers vecteurs.

#### Solution
Posons $M=\begin{pmatrix}R&S\\ T&U\end{pmatrix}$, $P=\begin{pmatrix}0&I_n\\ I_n&0\end{pmatrix}$ et $Q=\begin{pmatrix}I_n&0\\ 0&-I_n\end{pmatrix}$. Comme $P^2=Q^2=I_{2n}$, chacune de ces deux dernières matrices est son propre inverse.

Multiplier par $P$ à gauche échange les deux lignes de blocs, puis multiplier à droite échange les colonnes de blocs. On obtient

$$\boxed{PMP^{-1}=\begin{pmatrix}U&T\\ S&R\end{pmatrix}.}$$

De même, $Q$ change le signe de la seconde ligne de blocs à gauche et de la seconde colonne de blocs à droite. Le bloc $U$ change deux fois de signe, d'où

$$\boxed{QMQ^{-1}=\begin{pmatrix}R&-S\\ -T&U\end{pmatrix}.}$$

### Q32
> [!INDICATION]
> Passer au conjugué dans l'expression de $\chi_{C_0}$ et utiliser Q27.

> [!INDICATION]
> Comparer $C_0$ et $\overline{C_0}$ en combinant les deux similitudes de Q31. Évaluer ensuite les polynômes caractéristiques en un réel $x$.

#### Solution
D'après Q31, $C_0\sim\begin{pmatrix}I_n&\overline C\\ -C&I_n\end{pmatrix}\sim\begin{pmatrix}I_n&-\overline C\\ C&I_n\end{pmatrix}=\overline{C_0}$. Ces matrices ont le même polynôme caractéristique. Pour $x$ réel, Q27 donne

$$\chi_{C_0}(x)=\det(xI_{2n}-\overline{C_0})=\overline{\chi_{C_0}(x)}.$$

Le polynôme obtenu en conjuguant les coefficients de $\chi_{C_0}$ coïncide donc avec lui sur une infinité de réels. Les deux polynômes sont identiques, d'où

$$\boxed{\chi_{C_0}\in\mathbb R[X].}$$

### Q33
> [!INDICATION]
> Poser $v=\begin{pmatrix}X\\ Y\end{pmatrix}$ et traiter séparément les trois propriétés.

> [!INDICATION]
> Pour a) et b), calculer directement $C_0\Omega(v)$ et $\Omega(C_0v)$, puis $\Omega(\Omega(v))$ avec $v=\begin{pmatrix}X\\ Y\end{pmatrix}$.

> [!INDICATION]
> Pour c), appliquer la définition de $\Omega$ à $\lambda v$ et faire apparaître $\overline\lambda$.

#### Solution
Posons $v=\begin{pmatrix}X\\ Y\end{pmatrix}$. L'application $\Omega$ est additive puisque la conjugaison l'est.

**a)** Les deux compositions donnent

$$C_0\Omega(v)=\begin{pmatrix}-\overline Y-C\overline X\\ \overline X-\overline C\,\overline Y\end{pmatrix},$$

$$\Omega(C_0v)=\begin{pmatrix}-\overline{\overline C X+Y}\\ \overline{X-CY}\end{pmatrix}=\begin{pmatrix}-C\overline X-\overline Y\\ \overline X-\overline C\,\overline Y\end{pmatrix}.$$

$$\boxed{C_0\circ\Omega=\Omega\circ C_0}$$

**b)** En appliquant deux fois la définition, on obtient

$$\Omega^2(v)=\Omega\begin{pmatrix}-\overline Y\\ \overline X\end{pmatrix}=\begin{pmatrix}-X\\ -Y\end{pmatrix}.$$

$$\boxed{\Omega^2=-\mathrm{id}}$$

**c)** Pour $\lambda\in\mathbb C$, la conjugaison porte aussi sur le scalaire, donc

$$\Omega(\lambda v)=\begin{pmatrix}-\overline{\lambda Y}\\ \overline{\lambda X}\end{pmatrix}=\overline\lambda\begin{pmatrix}-\overline Y\\ \overline X\end{pmatrix}.$$

$$\boxed{\Omega(\lambda v)=\overline\lambda\,\Omega(v)}$$

### Q34
> [!INDICATION]
> Pour la liberté, supposer une combinaison linéaire nulle de $v$ et $\Omega(v)$.

> [!INDICATION]
> Supposer $av+b\,\Omega(v)=0$, appliquer $\Omega$ (attention : $\Omega$ est anti-linéaire et $\Omega^2=-\mathrm{id}$), et conclure avec $|a|^2+|b|^2$.

#### Solution
Soit $v\ne0$. Si $av+b\Omega(v)=0$ avec $a,b\in\mathbb C$, l'application de $\Omega$ donne par Q33

$$-\overline b\,v+\overline a\,\Omega(v)=0.$$

Le déterminant du système en $(v,\Omega(v))$ vaut $|a|^2+|b|^2$. S'il était non nul, on aurait $v=0$. Ainsi $a=b=0$ et la famille est libre.

Pour tous $a,b\in\mathbb C$, l'image $\Omega(av+b\Omega(v))=\overline a\,\Omega(v)-\overline b\,v$ appartient encore au plan, ce qui prouve sa stabilité.

$$\boxed{(v,\Omega(v))\text{ libre, plan stable par }\Omega.}$$

### Q35
> [!INDICATION]
> Prendre un vecteur $w$ de l'intersection. Quelle combinaison de $w$ et $\Omega(w)$ permet d'éliminer $\Omega(v)$ ?

#### Solution
Soit $v\notin E$ et soit $w=av+b\Omega(v)$ dans l'intersection. Comme $E$ est stable, $\Omega(w)=\overline a\,\Omega(v)-\overline b\,v$ appartient aussi à $E$. On élimine $\Omega(v)$ en formant

$$\overline a\,w-b\,\Omega(w)=(|a|^2+|b|^2)v\in E.$$

Si $(a,b)\ne(0,0)$, on aurait $v\in E$. Donc $a=b=0$ et $w=0$, d'où

$$\boxed{E\cap\mathrm{Vect}(v,\Omega(v))=\{0\}.}$$

### Q36
> [!INDICATION]
> D'après Q32, que peut-on dire des multiplicités de $\lambda$ et de $\overline\lambda$ ? Tenir compte de la conjugaison des scalaires en utilisant Q33.

> [!INDICATION]
> Comparer $(\overline\lambda I_{2n}-C_0)\Omega(v)$ et $\Omega((\lambda I_{2n}-C_0)v)$, puis itérer. Pour l'inclusion réciproque, échanger $\lambda$ et $\overline\lambda$ et utiliser Q33b.

#### Solution
Soit $\lambda\in\mathrm{Sp}(C_0)$. Comme $\chi_{C_0}$ est à coefficients réels (Q32), $\overline\lambda$ est valeur propre de même multiplicité que $\lambda$. Par Q33, pour tout vecteur $v$,

$$(\overline\lambda I_{2n}-C_0)\Omega(v)=\Omega((\lambda I_{2n}-C_0)v).$$

En appliquant cette relation successivement à $v$, puis à $(\lambda I_{2n}-C_0)v$ et ainsi de suite, on obtient pour tout $k\ge1$

$$(\overline\lambda I_{2n}-C_0)^k\Omega(v)=\Omega((\lambda I_{2n}-C_0)^k v).$$

Pour $v\in F_\lambda$ et $k=\alpha_\lambda=\alpha_{\overline\lambda}$, le membre de droite est nul. Ainsi $\Omega(F_\lambda)\subset F_{\overline\lambda}$.

En échangeant $\lambda$ et $\overline\lambda$, on obtient $\Omega(F_{\overline\lambda})\subset F_\lambda$. Si $w\in F_{\overline\lambda}$, alors $-\Omega(w)\in F_\lambda$ et $\Omega(-\Omega(w))=w$. Cela prouve l'inclusion réciproque.

$$\boxed{\Omega(F_\lambda)=F_{\overline\lambda}}$$
$$\boxed{\Omega(F_\lambda)=F_\lambda\quad\text{si }\lambda\in\mathbb R}$$

### Q37
> [!INDICATION]
> Pour $\lambda$ réel, utiliser Q36. Dans $F_\lambda$, comment construire un premier plan stable par $\Omega$ ?

> [!INDICATION]
> Partir de $E=\{0\}$. Tant que $E$ est strictement inclus dans $F_\lambda$, choisir $v\in F_\lambda\setminus E$. Que garantit Q35 lorsqu'on ajoute à $E$ le plan de Q34 ?

#### Solution
Pour $\lambda\in\mathrm{Sp}(C_0)\cap\mathbb R$, Q36 donne $\Omega(F_\lambda)=F_\lambda$. Partons de $E=\{0\}$, stable par $\Omega$ et de dimension paire.

Si $E\ne F_\lambda$, prenons $v\in F_\lambda\setminus E$. Le plan $W=\mathrm{Vect}(v,\Omega(v))$ est contenu dans $F_\lambda$ et stable d'après Q34.

Par Q35, son intersection avec $E$ est nulle. Le sous-espace $E\oplus W$ est donc de dimension $\dim E+2$ et reste stable par additivité de $\Omega$.

On remplace $E$ par cette somme directe. Comme la dimension augmente de deux à chaque étape et ne peut dépasser $2n$, on atteint $F_\lambda$ en un nombre fini d'étapes. Sa dimension est donc paire.

$$\boxed{\dim F_\lambda\text{ est paire pour }\lambda\in\mathrm{Sp}(C_0)\cap\mathbb R.}$$

> [!METHODE]
> Pour prouver qu'un espace de dimension finie a une dimension paire, on peut le construire en ajoutant des plans successifs. Il faut vérifier à chaque étape que le nouveau plan rencontre le sous-espace déjà construit uniquement en $0$.

### Q38
> [!INDICATION]
> Exprimer $\det(C_0)$ à partir de $\chi_{C_0}(0)$.

> [!INDICATION]
> Évaluer la factorisation de $\chi_{C_0}$ en $0$ et regrouper les racines non réelles par paires conjuguées (Q32). Pour les racines réelles, utiliser Q37 et le résultat admis pour Q38.

#### Solution
Comme $2n$ est pair, $\det(C_0)=\chi_{C_0}(0)=\prod_{\lambda\in\mathrm{Sp}(C_0)}(-\lambda)^{\alpha_\lambda}$. D'après Q32, deux racines non réelles conjuguées ont la même multiplicité. Chaque paire contribue donc $|\lambda|^{2\alpha_\lambda}>0$.

Pour chaque racine réelle $\lambda$, la multiplicité $\alpha_\lambda=\dim F_\lambda$ (égalité admise pour Q38) est paire d'après Q37. Ainsi $(-\lambda)^{\alpha_\lambda}\ge0$, y compris si $\lambda=0$. On obtient $\det(C_0)\in\mathbb R_+$, puis par Q29

$$\boxed{\det(I_n+C\overline C)\in\mathbb R_+\quad\text{pour tout }C\in M_n(\mathbb C).}$$

#### Compléments de cours — Partie II (matrices par blocs, similitude, structure anti-linéaire)

**Produits et déterminants par blocs.** Si les blocs sont de tailles compatibles, le produit se fait « ligne par colonne » comme pour des scalaires (Q29). Une matrice triangulaire par blocs a pour déterminant le produit des déterminants de ses blocs diagonaux.

**Similitude par blocs.** Avec $P=\begin{pmatrix}0&I_n\\ I_n&0\end{pmatrix}$ ($P^2=I$), $P\begin{pmatrix}R&S\\ T&U\end{pmatrix}P=\begin{pmatrix}U&T\\ S&R\end{pmatrix}$ : échange des blocs diagonaux (Q30–Q31).

Avec $Q=\begin{pmatrix}I_n&0\\ 0&-I_n\end{pmatrix}$, $Q\begin{pmatrix}R&S\\ T&U\end{pmatrix}Q=\begin{pmatrix}R&-S\\ -T&U\end{pmatrix}$ : changement de signe des blocs extra-diagonaux.

Deux matrices semblables ont même polynôme caractéristique ; combinées, ces deux similitudes montrent que $C_0$ est semblable à $\overline{C_0}$, donc $\chi_{C_0}=\overline{\chi_{C_0}}$ est réel (Q32).

**Structure anti-linéaire.** L'application $\Omega$ est additive et vérifie $\Omega(\lambda v)=\overline\lambda\Omega(v)$. Elle commute à $C_0$ et son carré vaut $-\mathrm{id}$ (Q33). Pour $v\ne0$, le plan $\mathrm{Vect}(v,\Omega(v))$ est stable (Q34).

L'application $\Omega$ échange les espaces $F_\lambda$ et $F_{\overline\lambda}$ (Q36). Lorsque $\lambda$ est réel, on décompose donc $F_\lambda$ en somme directe de plans stables (Q35 et Q37). La parité des multiplicités réelles garantit alors le signe du déterminant (Q38).

## Bilan

**Méthodes à retenir**

- **Exercice** : points critiques = annulation du gradient ; pour le signe au voisinage d'un point critique, poser $g(u,v)=f(a+u,b+v)-f(a,b)$ et passer en polaires ; minorer séparément chaque terme en $\theta$ et factoriser par la plus basse puissance de $r$ (Q1–Q4). Extremum global = bornes atteintes : tester $f$ sur des droites (Q5).
- **Séries entières** : rayon par d'Alembert ; domaine aux bornes par Riemann ($x=1$) et séries alternées ($x=-1$) (Q6–Q7) ;
  signe pour $\alpha>0$ par série alternée sur $[-1,0[$ (Q8) ; continuité par convergence normale (Q10) ; divergence en $1^-$ par comparaison à $f_1=-\ln(1-x)$ (Q11) ;
  fonction génératrice : $G(1)=1$ et, si l'espérance existe, $\mathbb E(X)=G'(1^-)$ (Q12–Q13).
- **Logarithme complexe** : définir $S$ par sa série, composer avec exp, dériver ($g'=\frac{z_0}{1+tz_0}$) et résoudre l'EDO (Q14–Q19) — plus efficace que toute manipulation directe des sommes.
- **Équivalent en $1^-$** : comparaison série/intégrale avec $\varphi(t)=\frac{x^t}{t^\alpha}$ décroissante, intégrale $\int_0^{+\infty}\frac{x^t}{t^\alpha}\mathrm{d}t=\Gamma(1-\alpha)(-\ln x)^{\alpha-1}$, et $-\ln x\sim1-x$ (Q20–Q24).
- **Problème 2** : cas particuliers d'abord (diagonale, symétrique réelle par réduction orthogonale, réelle par factorisation $C^2+I=(C-iI)(C+iI)$ et $\det\overline A=\overline{\det A}$) ;
  cas général par blocs : $\det(I+C\overline C)=\det C_0$, similitudes pour rendre $\chi_{C_0}$ réel, puis la structure anti-linéaire $\Omega$ ($\Omega^2=-\mathrm{id}$, commute à $C_0$) pour apparier les valeurs propres et conclure (Q29–Q38).

**Pré-requis à revoir** : dérivées partielles et définition des extremums locaux ; séries entières (d'Alembert, convergence normale, dérivation terme à terme) ; séries de Riemann et alternées ; fonctions génératrices et espérance ; fonction $\Gamma$ et changement de variable dans une intégrale impropre ; comparaison série/intégrale ; réduction des symétriques réelles ; déterminants par blocs, similitude, polynôme caractéristique ; sous-espaces stables et applications anti-linéaires.

**Questions classiques transposables** : Q2 (selle en un point critique), Q7 (domaine d'une série entière), Q11 (limite en $1^-$ par comparaison), Q13 (espérance via la dérivée de la fonction génératrice), Q19 (résolution d'EDO linéaire du premier ordre), Q21 (intégrale et $\Gamma$), Q23 (comparaison série/intégrale), Q27 ($\det\overline A=\overline{\det A}$), Q29 (déterminant par blocs), Q33–Q37 (structure anti-linéaire et dimension paire).
