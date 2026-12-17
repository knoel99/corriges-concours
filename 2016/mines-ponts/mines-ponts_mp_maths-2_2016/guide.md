# Mines-Ponts MP — Maths 2 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4e69696b7ea3bf5e7fcac5a98064d11b4944b130#diff-441c48b632adeb37eb95e10347df87d384d3e2503a6d4ebd80e36136e166f5c2) |

## Présentation du sujet

Problème d'analyse en quatre parties, consacré au **théorème taubérien de Hardy–Littlewood–Karamata** (Mines-Ponts MP, deuxième épreuve de mathématiques, session 2016, durée 4 h, calculatrice et ordinateur interdits). Dans tout le problème, $I=]0,+\infty[$.

**Découpage et notions mobilisées** — 21 questions en quatre parties :

- **Partie A (Q1–Q6)** — intégrale à paramètre $F(x)=\int_0^{+\infty}\frac{e^{-u}}{\sqrt u\,(u+x)}\,du$ : intégrabilité, domaine de définition, classe $C^1$ (théorème de dérivation sous le signe somme), équation différentielle $xF'(x)-(x-\frac12)F(x)=-K$, puis calcul de $K=\int_0^{+\infty}\frac{e^{-u}}{\sqrt u}\,du=\sqrt\pi$. Outils : critère de Riemann, changement de variable, convergence dominée.
- **Partie B (Q7–Q11)** — séries de fonctions $f(x)=\sum_{n\ge1}\frac{e^{-nx}}{\sqrt n}$, $g(x)=\sum_{n\ge0}\sqrt n\,e^{-nx}$ : convergence normale, comparaison série/intégrale, série double (Tonelli), équivalents en $0$ : $f(x)\sim\sqrt{\pi/x}$, $g(x)\sim\frac{\sqrt\pi}{2x^{3/2}}$.
- **Partie C (Q12–Q15)** — séries associées à des parties $A\subseteq\mathbb N$ : domaine $I_A$, identité de sommation double, densité $\Phi(A)=\lim_{x\to0^+}x f_A(x)$.
  Applications aux carrés ($A_1$, $\Phi(A_1)=0$) et aux sommes de deux carrés ($A_2$, $\Phi(A_2)\le\pi/4$).
- **Partie D (Q16–Q21)** — le théorème taubérien : sous $\alpha_n\ge0$ et $x\sum\alpha_n e^{-nx}\to\ell$, on a $\frac1N\sum_{k=0}^N\alpha_k\to\ell$. Outils : théorème de Weierstrass, norme infinie, formes linéaires continues, fonctions continues par morceaux et indicatrices, encadrement par les fonctions affines par morceaux $g_-$ et $g_+$.

**Difficulté et gestion du temps** : 4 h pour 21 questions, soit environ 11 minutes par question. Les questions rapides à ne pas manquer : Q1, Q2, Q7, Q12, Q16 (points quasi immédiats) ; Q9, Q10, Q13 (méthodes standard) ; Q20–Q21 (le cœur du sujet, bien guidé par les questions précédentes). Les questions délicates sont Q4 (l'équation différentielle, qui demande le bon changement de variable), Q6 (les deux limites de $G$), Q18–Q19 (passage des polynômes aux fonctions continues puis par morceaux). **Gestion du temps** : commencer par la partie A en entier (elle fournit $K=\sqrt\pi$ utile partout), puis B, puis C, et garder du temps pour D qui réutilise tout.

## Partie A — Une intégrale à paramètre

Cette partie fait calculer une constante classique ($K=\sqrt\pi$) en faisant d'abord établir une équation différentielle satisfaite par $F$. **Rappels de cours** : critère de Riemann ($u^{-a}$ intégrable en $0$ ssi $a<1$) ; théorème de dérivation sous le signe somme (domination locale de la dérivée partielle par une fonction intégrable) ; théorème de convergence dominée et changement de variable dans une intégrale impropre.

### Q1
> [!INDICATION]
> Séparer l'étude au voisinage de $0$ et au voisinage de $+\infty$ ; utiliser le critère de Riemann en $0$ et une comparaison à l'exponentielle en $+\infty$.

#### Solution
La fonction $\psi:u\mapsto e^{-u}/\sqrt u$ est positive et continue sur $I$.
Au voisinage de $0$, $\psi(u)\sim u^{-1/2}$ et $\int_0^1 u^{-1/2}\,du$ converge (critère de Riemann, $\frac12<1$).
Au voisinage de $+\infty$, $\psi(u)\le e^{-u}$ pour $u\ge1$ et $\int_1^{+\infty}e^{-u}\,du$ converge. Donc $\psi$ est intégrable sur $I$.

> [!METHODE]
> Pour l'intégrabilité d'une fonction positive sur $]0,+\infty[$, toujours couper en $]0,1]$ et $[1,+\infty[$ et comparer des deux côtés.

### Q2
> [!INDICATION]
> Examiner les deux bornes d'intégration et chercher pour quelles valeurs de $x$ le dénominateur s'annule à l'intérieur de $I$.

> [!INDICATION]
> Pour $x>0$, comparer l'intégrande à un multiple de $\psi$. Pour $x=0$, regrouper les puissances de $u$ au dénominateur. Pour $x<0$, étudier l'intégrande de chaque côté de $-x$.

#### Solution
Si $x>0$, l'intégrande est positif et majoré sur $I$ par $\psi(u)/x$. Donc $F(x)$ existe d'après la Q1.

Si $x=0$, l'intégrande vaut $e^{-u}/u^{3/2}\sim u^{-3/2}$ en $0$. L'intégrale diverge par le critère de Riemann.

Si $x<0$, l'intégrande change de signe de part et d'autre de $-x$. Au voisinage de ce point,
$$\frac{e^{-u}}{\sqrt u\,(u+x)}\sim\frac{e^x}{\sqrt{-x}}\frac{1}{u+x}$$
et les deux intégrales impropres divergent.

$$\boxed{F\text{ est définie si et seulement si }x\in I=]0,+\infty[}$$

### Q3
> [!INDICATION]
> Appliquer le théorème de dérivation sous le signe somme sur chaque segment $[a,b]\subset I$ : calculer la dérivée partielle de l'intégrande par rapport à $x$, puis la dominer par une fonction intégrable indépendante de $x\in[a,b]$.

> [!INDICATION]
> Pour la classe $C^1$ (et pas seulement dérivable), montrer en plus que l'expression intégrale obtenue pour $F'$ est continue en $x$, par le même type de domination.

#### Solution
L'intégrande et sa dérivée partielle par rapport à $x$ sont continus sur $I\times I$. L'intégrabilité en $u$ pour chaque $x\in I$ résulte de la Q2. Soient $0<a<b$. Pour $x\in[a,b]$, on a
$$\left|\frac{\partial}{\partial x}\frac{e^{-u}}{\sqrt u\,(u+x)}\right|=\frac{e^{-u}}{\sqrt u\,(u+x)^2}\le\frac{e^{-u}}{\sqrt u\,(u+a)^2}$$
et ce majorant est intégrable car il est borné par $\psi(u)/a^2$ (Q1). Par le théorème de dérivation sous le signe somme, $F$ est dérivable sur $[a,b]$ et :
$$F'(x)=-\int_0^{+\infty}\frac{e^{-u}}{\sqrt u\,(u+x)^2}\,du$$
Le même argument montre que $F'$ est continue. Ceci valant pour tous $0<a<b$, $F\in C^1(I)$ avec la formule ci-dessus.

> [!PIEGE]
> La majoration doit être indépendante de $x$ sur le voisinage considéré. Elle peut dépendre du segment $[a,b]\subset I$ choisi autour de chaque point.

### Q4
> [!INDICATION]
> Le mélange $xF'(x)-(x-\frac12)F(x)$ suggère de faire apparaître une seule échelle : poser $u=xt$ dans $F(x)$ (et non dériver brutalement l'intégrale en $u$), puis exprimer $F'$ dans cette nouvelle écriture.

> [!INDICATION]
> Après le changement de variable, majorer la nouvelle dérivée partielle pour $x\ge a>0$. Dans $xF'-(x-\frac12)F$, regrouper les intégrandes au même dénominateur puis poser $s=xt$.

#### Solution
Par le changement de variable $u=xt$ ($x>0$) :
$$F(x)=\int_0^{+\infty}\frac{e^{-xt}}{\sqrt{xt}\,x(t+1)}\,x\,dt=\frac{1}{\sqrt x}\int_0^{+\infty}\frac{e^{-xt}}{\sqrt t\,(t+1)}\,dt$$
La domination de la Q3 concernait l'intégrande avant substitution. Pour $x\in[a,b]\subset I$, la nouvelle dérivée partielle est continue et vérifie
$$
\left|\frac{\partial}{\partial x}\frac{e^{-xt}}{\sqrt t\,(t+1)}\right|
=\frac{\sqrt t}{1+t}e^{-xt}\le\frac12 e^{-at},
$$
car $2\sqrt t\le 1+t$. Ce majorant est intégrable sur $I$. On peut donc dériver sous l'intégrale et l'on obtient
$$F'(x)=-\frac{1}{2x^{3/2}}\int_0^{+\infty}\frac{e^{-xt}}{\sqrt t\,(t+1)}\,dt-\frac{1}{\sqrt x}\int_0^{+\infty}\frac{\sqrt t\,e^{-xt}}{t+1}\,dt$$
En combinant avec $(x-\frac12)F(x)=\frac{x-1/2}{\sqrt x}\int_0^{+\infty}\frac{e^{-xt}}{\sqrt t(t+1)}\,dt$, les deux intégrales se regroupent :
$$xF'(x)-\Big(x-\frac12\Big)F(x)=-\sqrt x\int_0^{+\infty}\frac{e^{-xt}}{\sqrt t}\left(\frac{1}{t+1}+\frac{t}{t+1}\right)dt=-\sqrt x\int_0^{+\infty}\frac{e^{-xt}}{\sqrt t}\,dt$$
Enfin, avec $s=xt$ : $\int_0^{+\infty}\frac{e^{-xt}}{\sqrt t}\,dt=\frac{1}{\sqrt x}\int_0^{+\infty}\frac{e^{-s}}{\sqrt s}\,ds=\frac{K}{\sqrt x}$. Donc :

$$\boxed{xF'(x)-\Big(x-\frac12\Big)F(x)=-K\qquad(x\in I)}$$

> [!METHODE]
> Le changement de variable $u=xt$ fait apparaître le facteur $1/\sqrt x$. Sa dérivée explique le terme $-F(x)/2$ dans $xF'(x)$.

### Q5
> [!INDICATION]
> Dériver $G(x)=\sqrt x\,e^{-x}F(x)$ en faisant apparaître la combinaison de la Q4 ; conclure par primitive.

#### Solution
$G'(x)=\frac{e^{-x}}{\sqrt x}\Big(xF'(x)+(\frac12-x)F(x)\Big)=-\frac{K\,e^{-x}}{\sqrt x}$ d'après Q4. La fonction $x\mapsto G(x)+K\int_0^x\frac{e^{-t}}{\sqrt t}\,dt$ est donc de dérivée nulle sur l'intervalle $I$ :

$$\boxed{\exists C\in\mathbb R,\quad\forall x\in I,\quad G(x)=C-K\int_0^x\frac{e^{-t}}{\sqrt t}\,dt}$$

### Q6
> [!INDICATION]
> Pour la limite en $0$, écrire $\sqrt x\,F(x)$ avec $u=xt$. Chercher un majorant intégrable en utilisant $e^{-xt}\le1$, puis poser $t=s^2$.

> [!INDICATION]
> Pour la limite en $+\infty$ : écrire $xF(x)=\int_0^{+\infty}e^{-u}u^{-1/2}\frac{x}{u+x}\,du$ et utiliser la convergence dominée ($\frac{x}{u+x}\le1$). Conclure en passant aux limites dans Q5.

#### Solution
Avec le changement de variable de la Q4, l'intégrande de $\sqrt x\,F(x)$ vérifie pour $t>0$
$$0\le \frac{e^{-xt}}{\sqrt t\,(1+t)}\le\frac{1}{\sqrt t\,(1+t)}.$$
Il tend vers ce majorant quand $x\to0^+$. Le majorant est intégrable puisque, par $t=s^2$,
$$
\begin{aligned}
\int_0^{+\infty}\frac{dt}{\sqrt t\,(1+t)}
&=2\int_0^{+\infty}\frac{ds}{1+s^2}\\
&=\pi.
\end{aligned}
$$
Par convergence dominée, $\sqrt x\,F(x)\to\pi$. Comme $e^{-x}\to1$, on a $\lim_{x\to0^+}G(x)=\pi$.

À l'infini, l'intégrande de $xF(x)$ est $\psi(u)x/(u+x)$. Il tend vers $\psi(u)$ et est majoré en valeur absolue par cette fonction intégrable (Q1). Par convergence dominée, $xF(x)\to K$, donc $G(x)=e^{-x}\frac{xF(x)}{\sqrt x}\to0$.
En passant aux limites dans Q5 : $C=\pi$ et $0=\pi-K\int_0^{+\infty}\frac{e^{-t}}{\sqrt t}\,dt=\pi-K^2$. Comme l'intégrande de $K$ est strictement positif sur $I$, on retient la racine positive.

$$\boxed{K=\sqrt\pi}$$

> [!METHODE]
> Le changement de variable $u=s^2$ donne $K=2\int_0^{+\infty} e^{-s^2}\,ds$. On retrouve ainsi la valeur $\sqrt\pi/2$ de l'intégrale de Gauss sur la demi-droite positive.

## Partie B — Étude de deux séries de fonctions

Cette partie met en œuvre la comparaison série/intégrale et les séries doubles à termes positifs. **Rappels de cours** : la convergence normale d'une série de fonctions continues sur chaque $[a,+\infty[$, pour $a>0$, assure la continuité de la somme sur $I$ ; pour $\varphi$ positive décroissante, $\int_n^{n+1}\varphi\le\varphi(n)\le\int_{n-1}^n\varphi$ ; théorème de Tonelli pour les séries doubles à termes positifs (on peut sommer dans l'ordre que l'on veut) ; série géométrique $\sum_{n\ge k}e^{-nx}=\frac{e^{-kx}}{1-e^{-x}}$.

### Q7
> [!INDICATION]
> Montrer la convergence normale sur $[a,+\infty[$ pour tout $a>0$ : majorer le terme général par une suite sommable indépendante de $x\ge a$ (penser à $\sqrt n e^{-na}\le C e^{-na/2}$).

#### Solution
Soit $a>0$. Pour $x\ge a$ et $n\ge1$, on a
$$
\begin{aligned}
0\le\frac{e^{-nx}}{\sqrt n}&\le e^{-na},\\
0\le\sqrt n\,e^{-nx}&\le\sqrt n\,e^{-na}.
\end{aligned}
$$
Les deux majorants sont sommables par comparaison à des séries géométriques, car $\sqrt n\,e^{-na}=o(e^{-na/2})$. Le terme d'indice $0$ de $g$ est nul.

Les deux séries de fonctions continues convergent donc normalement sur chaque $[a,+\infty[$, en particulier uniformément sur tout segment de $I$. Le théorème de continuité des sommes de séries s'applique donc sur chacun de ces segments.

$$\boxed{f\text{ et }g\text{ sont définies et continues sur }I}$$

### Q8
> [!INDICATION]
> Pour $x>0$ fixé, la fonction $\varphi:u\mapsto e^{-ux}/\sqrt u$ est positive décroissante ; appliquer l'encadrement série/intégrale classique, puis calculer l'intégrale par $t=ux$.

> [!INDICATION]
> Pour l'équivalent en $0$, comparer l'écart entre les deux intégrales à $\int_0^1u^{-1/2}\,du$. Que devient cet écart une fois multiplié par $\sqrt x$ ?

#### Solution
Fixons $x>0$. La fonction $\varphi:u\mapsto e^{-ux}/\sqrt u$ est positive, décroissante sur $I$ et intégrable près de $0$ par comparaison à $u^{-1/2}$.
Ainsi $\int_n^{n+1}\varphi\le\varphi(n)\le\int_{n-1}^n\varphi$ pour tout $n\ge1$. En sommant de $1$ à $N$ puis en faisant tendre $N$ vers l'infini, on obtient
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
> L'équivalent $S_n\sim 2\sqrt n$ ne détermine pas la limite de la différence. Ici, on montre que cette différence est décroissante et minorée.

### Q10
> [!INDICATION]
> Tous les termes sont positifs : sommer d'abord sur $n\ge k$ (série géométrique) après avoir échangé l'ordre de sommation (Tonelli).

#### Solution
Fixons $x>0$. Les termes de la famille indexée par $1\le k\le n$ sont positifs. En sommant par paquets selon $k$, on trouve
$$
\begin{aligned}
\sum_{n\ge1}\Big(\sum_{k=1}^n\frac1{\sqrt k}\Big)e^{-nx}
&=\sum_{k\ge1}\frac1{\sqrt k}\sum_{n\ge k}e^{-nx}\\
&=\sum_{k\ge1}\frac1{\sqrt k}\cdot\frac{e^{-kx}}{1-e^{-x}}.
\end{aligned}
$$
Cette dernière somme est finie car $f(x)<+\infty$ (Q7) et $1-e^{-x}>0$. La série définissant $h(x)$ converge donc et

$$\boxed{h(x)=\frac{f(x)}{1-e^{-x}}\qquad(x\in I)}$$

### Q11
> [!INDICATION]
> D'abord l'équivalent de $h$ : combiner Q10 et Q8 ($1-e^{-x}\sim x$).

> [!INDICATION]
> Pour $g$ : écrire la somme partielle intérieure $S_n=2\sqrt n+a_n$ avec $a_n$ bornée (Q9), séparer $h=2g+r$, et montrer que le reste $r$ est négligeable devant $h$.

#### Solution
Par les Q8 et Q10, $h(x)=\frac{f(x)}{1-e^{-x}}\sim\frac{K}{x^{3/2}}$ lorsque $x\to0^+$. La Q9 donne $S_n=2\sqrt n+a_n$ avec $|a_n|\le M$. Ainsi $h(x)=2g(x)+r(x)$, où $r(x)=\sum_{n\ge1}a_n e^{-nx}$ vérifie
$$
\begin{aligned}
|r(x)|&\le M\sum_{n\ge1}e^{-nx}\\
&=\frac{M}{e^x-1}=O(1/x).
\end{aligned}
$$
Comme $1/x=o(x^{-3/2})$, $r=o(h)$ et $h\sim2g$ :

$$\boxed{g(x)\sim\frac{h(x)}{2}\sim\frac{\sqrt\pi}{2\,x^{3/2}}\qquad(x\to0)}$$

> [!METHODE]
> Le point utile de la Q9 est que l'erreur $S_n-2\sqrt n$ reste bornée. C'est cette borne qui permet de contrôler la somme des erreurs par une série géométrique.

## Partie C — Séries de fonctions associées à des ensembles d'entiers

Cette partie associe à $A\subseteq\mathbb N$ la série $f_A(x)=\sum_{n\in A}e^{-nx}$ et étudie la densité $\Phi(A)=\lim_{x\to0^+}x f_A(x)$.

**Rappels de cours** : pour $A$ infini, extraire une sous-suite constante égale à $1$ de $(a_n)$ ; série géométrique ; Tonelli ; produit de Cauchy de deux séries à termes positifs ; partie entière $\lfloor\sqrt n\rfloor=\#\{k\ge1:k^2\le n\}$.

### Q12
> [!INDICATION]
> Distinguer les cas où $A$ est fini ou infini. Dans le second cas, énumérer ses éléments par ordre croissant. Étudier le terme général en $x=0$, puis comparer à une série géométrique pour $x>0$.

#### Solution
Si $A$ est fini, la série ne comporte qu'un nombre fini de termes non nuls pour tout $x\ge0$. Ainsi $I_A=[0,+\infty[$.

Si $A$ est infini, soit $\phi:\mathbb N\to\mathbb N$ l'énumération strictement croissante de ses éléments. Alors $b_n=a_{\phi(n)}=1$ pour tout $n$.
En $x=0$, le terme général $a_n$ ne tend donc pas vers zéro, d'où la divergence. Pour $x>0$, on a $0\le a_n e^{-nx}\le e^{-nx}$ et la série géométrique converge.

$$\boxed{A\text{ infini }\Longrightarrow I_A=I}$$

### Q13
> [!INDICATION]
> Écrire $\mathrm{Card}(A(n))=\sum_{k\in A,\,k\le n}1$, puis sommer d'abord sur $n\ge k$ (Tonelli, termes positifs) : il reste une série géométrique et $f_A(x)$.

#### Solution
Pour tout $A\subseteq\mathbb N$, on a $\mathrm{Card}(A(n))=\sum_{k=0}^n a_k$. Pour $x>0$, la sommation par paquets des termes positifs donne
$$
\begin{aligned}
\sum_{n\ge0}\mathrm{Card}(A(n))\,e^{-nx}
&=\sum_{n\ge0}\sum_{k=0}^n a_k e^{-nx}\\
&=\sum_{k\ge0}a_k\sum_{n\ge k}e^{-nx}\\
&=\sum_{k\ge0}\frac{a_k e^{-kx}}{1-e^{-x}}.
\end{aligned}
$$
Cette somme est finie par la Q12. La convergence et l'identité suivante sont donc acquises sans supposer $A\in S$.

$$\boxed{\sum_{n\ge0}\mathrm{Card}(A(n))\,e^{-nx}=\frac{f_A(x)}{1-e^{-x}}\qquad(x>0)}$$

### Q14
> [!INDICATION]
> Reconnaître $\mathrm{Card}(A_1(n))=\lfloor\sqrt n\rfloor$, appliquer Q13, puis encadrer $\lfloor\sqrt n\rfloor$ par $\sqrt n$ et $\sqrt n-1$ pour faire apparaître $g(x)$.

> [!INDICATION]
> Comparer la majoration de l'erreur à l'équivalent de $g$ obtenu en Q11. Utiliser ensuite $1-e^{-x}\sim x$ pour revenir à $f_{A_1}(x)$.

#### Solution
Les carrés non nuls inférieurs ou égaux à $n$ correspondent aux entiers $k$ tels que $1\le k\le\sqrt n$. Ainsi $\mathrm{Card}(A_1(n))=\lfloor\sqrt n\rfloor$. La Q13 s'applique avant même d'avoir établi que $A_1\in S$.
$$\frac{f_{A_1}(x)}{1-e^{-x}}=\sum_{n\ge0}\lfloor\sqrt n\rfloor e^{-nx}\qquad(x>0)$$
Comme $\lfloor\sqrt n\rfloor\le\sqrt n<\lfloor\sqrt n\rfloor+1$, on obtient
$$
\begin{aligned}
0\le g(x)-\frac{f_{A_1}(x)}{1-e^{-x}}
&=\sum_{n\ge0}\big(\sqrt n-\lfloor\sqrt n\rfloor\big)e^{-nx}\\
&\le\sum_{n\ge0}e^{-nx}\\
&=\frac1{1-e^{-x}}.
\end{aligned}
$$
Donc $\frac{f_{A_1}(x)}{1-e^{-x}}=g(x)+O(1/x)\sim g(x)\sim\frac{\sqrt\pi}{2x^{3/2}}$ (Q11), puis $f_{A_1}(x)\sim x\cdot\frac{\sqrt\pi}{2x^{3/2}}=\frac12\sqrt{\frac\pi x}$. En particulier, $xf_{A_1}(x)\to0$, d'où

$$\boxed{A_1\in S\quad\text{et}\quad\Phi(A_1)=0}$$

### Q15
> [!INDICATION]
> Écrire $f_{A_1}(x)$ avec les coefficients $1_{A_1}(k)$. Dans le produit de Cauchy, chercher ce que compte le coefficient de $e^{-nx}$.

> [!INDICATION]
> Pour la majoration de $\Phi(A_2)$ : utiliser $v(n)\ge1$ si $n\in A_2$, multiplier par $x$ et passer à la limite avec l'équivalent de Q14.

#### Solution
Posons $c_k=1_{A_1}(k)$. Pour $x>0$, la série $\sum_{k\ge0}c_k e^{-kx}$ est absolument convergente d'après la Q12. Son produit de Cauchy avec elle-même converge donc et a pour somme $(f_{A_1}(x))^2$. Son terme d'indice $n$ est
$$\left(\sum_{k=0}^n c_k c_{n-k}\right)e^{-nx}.$$
Chaque indice $k$ tel que $c_k c_{n-k}=1$ correspond à un unique couple ordonné d'entiers strictement positifs $(p,q)$ tel que $k=p^2$ et $n-k=q^2$, et réciproquement. Le coefficient est donc $v(n)$.

$$\boxed{\sum_{n\ge0}v(n)e^{-nx}=(f_{A_1}(x))^2\qquad(x>0)}$$

Si $n\in A_2$, on a $v(n)\ge1$. Par comparaison terme à terme, $f_{A_2}(x)\le(f_{A_1}(x))^2$. L'énoncé admet $A_2\in S$. En multipliant par $x$ puis en utilisant la Q14, on obtient

$$\boxed{\Phi(A_2)\le\frac\pi4}$$

## Partie D — Un théorème taubérien

C'est le cœur du problème. Hypothèse : $(\alpha_n)\ge0$, $S(x)=\sum\alpha_n e^{-nx}$ converge pour $x>0$, et $xS(x)\to\ell\in[0,+\infty[$ quand $x\to0^+$.

Pour $\psi\in E$ (continue par morceaux sur $[0,1]$, norme $\|\cdot\|_\infty$), $(L(\psi))(x)=\sum\alpha_n e^{-nx}\psi(e^{-nx})$, et $\Delta(\psi)=\lim_{x\to0^+}x(L(\psi))(x)$ quand la limite existe.

**Rappels de cours** : une forme linéaire continue sur un espace normé vérifie $|\Delta(\psi)|\le C\|\psi\|$ ; théorème de Weierstrass (les polynômes sont denses dans les fonctions continues sur $[0,1]$ pour la norme uniforme) ; aux points d'une subdivision, les valeurs d'une fonction continue par morceaux peuvent différer de ses limites latérales.

### Q16
> [!INDICATION]
> Majorer $|\psi(e^{-nx})|$ par $\|\psi\|_\infty$ et conclure par convergence de $\sum\alpha_n e^{-nx}$ ; la monotonie vient du signe de $\alpha_n e^{-nx}$.

#### Solution
L'énoncé définit $F$ comme l'espace des fonctions sur $[0,1]$, alors que la variable $x$ de $L(\psi)$ parcourt $I=]0,+\infty[$.
On prend donc pour espace d'arrivée $\mathbb R^I$, l'espace des fonctions réelles sur $I$. Pour $\alpha_n=1$ et $\psi=1$, par exemple, la série divergerait en $x=0$.

Toute fonction $\psi\in E$ est bornée sur $[0,1]$. Pour $x>0$, on a $e^{-nx}\in[0,1]$ et
$$|\alpha_n e^{-nx}\psi(e^{-nx})|\le\|\psi\|_\infty\alpha_n e^{-nx}.$$
La convergence de $S(x)$ assure donc la convergence absolue de la série définissant $L(\psi)(x)$. La linéarité de la somme donne celle de $L$.
Si $\psi_1\le\psi_2$, la positivité des coefficients $\alpha_n e^{-nx}$ entraîne $L(\psi_1)(x)\le L(\psi_2)(x)$ pour tout $x>0$.

### Q17
> [!INDICATION]
> Stabilité de $E_1$ par combinaison linéaire : passer à la limite dans la combinaison des $xL(\psi_i)(x)$. Continuité de $\Delta$ : majorer $|xL(\psi)(x)|$ par $\|\psi\|_\infty\,xS(x)$ et utiliser l'hypothèse $xS(x)\to\ell$.

#### Solution
La fonction nulle appartient à $E_1$. Pour $\psi_1,\psi_2\in E_1$ et $\lambda\in\mathbb R$, on a
$$xL(\lambda\psi_1+\psi_2)(x)=\lambda\,xL(\psi_1)(x)+xL(\psi_2)(x).$$
Le membre de droite tend vers $\lambda\Delta(\psi_1)+\Delta(\psi_2)$. Ainsi $E_1$ est un sous-espace vectoriel de $E$ et $\Delta$ est linéaire. Pour $\psi\in E_1$, la Q16 donne
$$|x\,L(\psi)(x)|\le x\|\psi\|_\infty S(x)\xrightarrow[x\to0^+]{}\ell\|\psi\|_\infty$$
Par passage à la limite, $|\Delta(\psi)|\le\ell\|\psi\|_\infty$. Cette majoration prouve que
$$\boxed{\Delta\text{ est une forme linéaire continue sur }(E_1,\|\cdot\|_\infty).}$$

### Q18
> [!INDICATION]
> Calculer $(L(e_p))(x)$ : c'est $S$ évaluée en $(p+1)x$ ; conclure avec l'hypothèse $yS(y)\to\ell$ en $y=(p+1)x$.

> [!INDICATION]
> Approcher $\psi$ uniformément par des polynômes grâce au théorème de Weierstrass. Pour contrôler l'erreur avant de passer à la limite, utiliser la majoration de $x|L(\psi-P)(x)|$ issue de la Q16.

#### Solution
$(L(e_p))(x)=S((p+1)x)$, donc $x(L(e_p))(x)=\frac1{p+1}(p+1)xS((p+1)x)\to\frac\ell{p+1}$ : $e_p\in E_1$ et $\Delta(e_p)=\frac{\ell}{p+1}=\ell\int_0^1t^p\,dt$. Par linéarité, $\Delta(P)=\ell\int_0^1P$ pour tout polynôme $P$.

La continuité de $\Delta$ sur $E_1$ ne permet pas encore de l'appliquer à une fonction continue quelconque. Il faut d'abord établir l'existence de la limite.
Soit $\psi\in E_0$. Pour tout polynôme $P$, la Q16 et l'inégalité triangulaire donnent
$$
\begin{aligned}
\Big|xL(\psi)(x)-\ell\int_0^1\psi\Big|
&\le \Big|xL(P)(x)-\ell\int_0^1P\Big|\\
&\quad +(xS(x)+\ell)\|\psi-P\|_\infty.
\end{aligned}
$$
En effet, $x|L(\psi-P)(x)|\le xS(x)\|\psi-P\|_\infty$ et $\big|\int_0^1(\psi-P)\big|\le\|\psi-P\|_\infty$.

Soit $\varepsilon>0$. Par le théorème de Weierstrass, choisissons $P$ tel que $\|\psi-P\|_\infty<\varepsilon/(2(2\ell+1))$.
Pour ce polynôme fixé et $x>0$ assez petit, le premier terme est inférieur à $\varepsilon/2$ et $xS(x)\le\ell+1$. Le second terme est alors inférieur à $\varepsilon/2$. On a donc

$$\boxed{E_0\subseteq E_1\quad\text{et}\quad\forall\psi\in E_0,\ \Delta(\psi)=\ell\int_0^1\psi(t)\,dt}$$

> [!METHODE]
> L'ordre des choix importe. On fixe d'abord un polynôme proche de $\psi$, puis on choisit $x$ assez petit pour ce polynôme. La borne sur $xS(x)$ assure que l'erreur d'approximation reste contrôlée.

### Q19
> [!INDICATION]
> Vérifier les raccords de $g_-$ et $g_+$, puis calculer leurs intégrales par des aires. Encadrer $1_{[0,a]}$ et appliquer la monotonie de $L$ (Q16).

> [!INDICATION]
> Pour traiter les valeurs isolées, majorer l'indicatrice d'un singleton par une fonction continue en forme de triangle. Pour supprimer un saut en $d$, utiliser l'indicatrice de $]d,1]$.

#### Solution
Les parties affines de $g_-$ et $g_+$ relient les valeurs $1$ et $0$ sur $[a-\varepsilon,a]$ et $[a,a+\varepsilon]$ respectivement.
Les raccords sont donc continus et $g_-,g_+\in E_0$. Chaque triangle a pour aire $\varepsilon/2$. La Q18 donne
$$
\begin{aligned}
\Delta(g_-)&=\ell\Big(a-\frac{\varepsilon}{2}\Big),\\
\Delta(g_+)&=\ell\Big(a+\frac{\varepsilon}{2}\Big).
\end{aligned}
$$
Comme $g_-\le 1_{[0,a]}\le g_+$, la monotonie de $L$ (Q16) donne pour tout $x>0$
$$xL(g_-)(x)\le xL(1_{[0,a]})(x)\le xL(g_+)(x).$$
Soit $\delta>0$. Choisissons $\varepsilon\in]0,\min(a,1-a)[$ tel que $\ell\varepsilon<\delta$.
Pour $x>0$ assez petit, les deux termes extrêmes sont à moins de $\delta/2$ de leurs limites respectives. Le terme central est donc à moins de $\delta$ de $\ell a$. Ainsi
$$\boxed{1_{[0,a]}\in E_1\quad\text{et}\quad\Delta(1_{[0,a]})=\ell a.}$$

Traitons les valeurs isolées, y compris aux extrémités. Pour $d\in[0,1]$ et $r>0$, la fonction continue $T_r(t)=\max(0,1-|t-d|/r)$ vérifie
$$
\begin{aligned}
0\le 1_{\{d\}}&\le T_r,\\
\int_0^1 T_r(t)\,dt&\le r.
\end{aligned}
$$
Par les Q16 et Q18, $xL(1_{\{d\}})(x)$ est compris entre zéro et $xL(T_r)(x)$, qui tend vers $\ell\int_0^1 T_r(t)\,dt\le\ell r$.
En choisissant $r$ arbitrairement petit puis $x$ assez petit, on obtient $1_{\{d\}}\in E_1$ et $\Delta(1_{\{d\}})=0$.

Soit $\psi\in E$. Notons $d_1,\dots,d_m$ ses points de discontinuité intérieurs et $j_i=\psi(d_i^+)-\psi(d_i^-)$. Pour chacun d'eux,
$$1_{]d_i,1]}=1-1_{[0,d_i]}\in E_1.$$
La fonction $\varphi=\psi-\sum_{i=1}^m j_i 1_{]d_i,1]}$ a des limites à gauche et à droite égales en chaque $d_i$. En y remplaçant ses valeurs par ces limites communes, et ses valeurs en $0$ et $1$ par ses limites unilatérales, on obtient une fonction continue.

Ainsi $\psi$ est somme d'une fonction continue et d'une combinaison linéaire d'indicatrices d'intervalles $]d_i,1]$ et de singletons. Pour chacune de ces fonctions, $\Delta$ vaut $\ell$ fois l'intégrale. Par linéarité, $E_1=E$ et

$$\boxed{\forall\psi\in E,\quad\Delta(\psi)=\ell\int_0^1\psi(t)\,dt}$$

> [!PIEGE]
> Soustraire les sauts égalise les limites latérales, mais la valeur au point de coupure reste libre. Par exemple, $1_{\{a\}}$ a deux limites latérales nulles en $a$ et y vaut $1$.

### Q20
> [!INDICATION]
> Pour quels indices $n$ a-t-on $e^{-n/N}\in[1/e,1]$ ? Examiner le facteur $e^{-n/N}\psi(e^{-n/N})$ en incluant le cas d'égalité. Appliquer ensuite la Q19 le long de la suite $x_N=1/N$.

#### Solution
Pour $N\ge1$ : $\psi(e^{-n/N})=e^{n/N}$ si $n\le N$, et $0$ si $n>N$. Donc :
$$(L(\psi))\Big(\frac1N\Big)=\sum_{n=0}^N\alpha_n$$
La fonction $\psi$ est continue par morceaux sur $[0,1]$. Par la Q19,
$$\Delta(\psi)=\ell\int_{1/e}^1\frac{dt}{t}=\ell.$$
En prenant $x_N=1/N$ dans la limite définissant $\Delta(\psi)$, on obtient le théorème taubérien.
$$\boxed{\lim_{N\to+\infty}\frac1N\sum_{k=0}^N\alpha_k=\ell}$$

> [!METHODE]
> La fonction test $\psi(t)=1/t$ sur $[1/e,1]$ est choisie pour que $\psi(e^{-n/N})e^{-n/N}=1$ exactement sur $n\le N$ : c'est elle qui transforme la limite continue en moyenne de Cesàro discrète.

### Q21
> [!INDICATION]
> Pour $A\in S$, appliquer le théorème taubérien à $\alpha_n=1_A(n)$. Utiliser la limite de $x f_A(x)$ qui définit $\Phi(A)$.

> [!INDICATION]
> Pour $v(n)$ : appliquer le théorème taubérien à $\alpha_n=v(n)$ ; l'hypothèse se vérifie grâce à Q15 ($\sum v(n)e^{-nx}=(f_{A_1}(x))^2$) et à l'équivalent de Q14.

#### Solution
Si $A\in S$, prenons $\alpha_n=a_n$. Ces termes sont positifs ou nuls, la série définissant $f_A(x)$ converge pour $x>0$ (Q12) et $x f_A(x)\to\Phi(A)$. Comme $\mathrm{Card}(A(n))=\sum_{k=0}^n a_k$, la Q20 donne

$$\boxed{\lim_{n\to+\infty}\frac{\mathrm{Card}(A(n))}{n}=\Phi(A)}$$

Avec $\alpha_n=v(n)$, les Q15 et Q14 donnent $x\sum_{n\ge0} v(n)e^{-nx}=x(f_{A_1}(x))^2\to\frac\pi4$. Comme $v(n)\ge0$ et $v(0)=0$, la Q20 donne

$$\boxed{\lim_{n\to+\infty}\frac1n\sum_{k=1}^n v(k)=\frac\pi4}$$

(Interprétation géométrique : $\sum_{k\le n}v(k)=\#\{(p,q)\in(\mathbb N^*)^2:p^2+q^2\le n\}\sim\frac{\pi n}{4}$, aire du quart de disque de rayon $\sqrt n$.)

## Bilan

**Méthodes à retenir** :

- **Intégrale à paramètre (A)** : intégrabilité par découpage $0$/$+\infty$ (critère de Riemann) ; classe $C^1$ par domination locale de la dérivée partielle ; changement de variable $u=xt$ pour obtenir l'équation $xF'(x)-(x-\frac12)F(x)=-K$.
  La convergence dominée donne $\sqrt x\,F(x)\to\pi$ en $0$ et $xF(x)\to K$ à l'infini, d'où $K=\sqrt\pi$.
- **Séries de fonctions (B)** : convergence normale sur tout $[a,+\infty[$ avec $a>0$ ; comparaison série/intégrale pour $\varphi$ positive décroissante (Q8) ; Tonelli pour les séries doubles positives (Q10 et Q13) ; suite convergente $S_n-2\sqrt n$ (Q9) pour remplacer une somme partielle par son équivalent.
  Les équivalents obtenus sont $f\sim\sqrt{\pi/x}$, $h=f/(1-e^{-x})\sim\sqrt\pi x^{-3/2}$, $g\sim\frac{\sqrt\pi}{2x^{3/2}}$.
- **Ensembles d'entiers (C)** : $I_A=[0,+\infty[$ si $A$ fini, $I$ sinon ; $\sum\mathrm{Card}(A(n))e^{-nx}=\frac{f_A(x)}{1-e^{-x}}$.
  On obtient $f_{A_1}\sim\frac12\sqrt{\pi/x}$, $\Phi(A_1)=0$ ; $\sum v(n)e^{-nx}=(f_{A_1})^2$, $\Phi(A_2)\le\pi/4$.
- **Taubérien (D)** — La positivité des $\alpha_n$ rend $L$ monotone (Q16). La majoration de la Q17 et l'approximation uniforme par des polynômes donnent $\Delta(\psi)=\ell\int_0^1\psi$ sur $E_0$ (Q18).
  L'encadrement par $g_-$ et $g_+$, puis le traitement des singletons, étendent la formule à $E$ (Q19).
  La fonction test de la Q20 donne $\frac1N\sum_{k=0}^N\alpha_k\to\ell$. On en déduit $\mathrm{Card}(A(n))/n\to\Phi(A)$ et $\frac1n\sum_{k=1}^n v(k)\to\pi/4$ (Q21).

**Prérequis à revoir** : théorèmes d'intégration à paramètre (continuité, dérivation sous le signe somme), convergence normale, comparaison série/intégrale, séries doubles (Tonelli), théorème de Weierstrass et densité des polynômes, formes linéaires continues, fonctions continues par morceaux et indicatrices, convergence dominée.

**Questions classiques transposables à d'autres sujets** : Q8 (comparaison série/intégrale), Q9 (suite $S_n-2\sqrt n$), Q10/Q13 (Tonelli et série géométrique), Q14 (partie entière et encadrement), Q18 (approximation uniforme et contrôle de l'erreur), Q19 (encadrement d'une indicatrice par des fonctions continues), Q20 (passage d'une limite continue à une moyenne de Cesàro via $x_N=1/N$), Q21 (dénombrement de points entiers dans un disque, problème du cercle de Gauss).
