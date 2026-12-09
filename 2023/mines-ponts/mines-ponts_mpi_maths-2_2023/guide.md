# Mines-Ponts MPI — Maths 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts, filière MPI, session 2023 : durée 4 h, **calculatrice et tout dispositif électronique interdits**, 5 pages, 22 questions. Le sujet s'intitule « Fonction de Wallis » : on fixe $I=\ ]-1,+\infty[\$ et on définit
$$\sigma(x)=\sum_{k=1}^{+\infty}\frac{x^{k}}{k^{2}}, \qquad f(x)=\int_{0}^{\pi/2}(\sin t)^{x}\,dt.$$

**Découpage et notions mobilisées** — cinq parties qui construisent progressivement l'étude de $f$ :

- **Partie 1 — Calcul de $\sigma(1)$ (Q1–Q3)** : séries de fonctions, convergence normale, intégration par parties, noyau de Dirichlet, lemme de Riemann-Lebesgue ; but : $\sigma(1)=\pi^{2}/6$.
- **Partie 2 — Équivalents (Q4–Q8)** : domaine d'une intégrale généralisée, équation fonctionnelle obtenue par intégration par parties, dérivation sous le signe somme, monotonie et convexité, équivalents en $-1$ et $+\infty$, allure graphique.
- **Partie 3 — Développement en série entière (Q9–Q12)** : intégrales $D_{n}=\int_{0}^{\pi/2}(\ln\sin t)^{n}dt$, changement de variable $u=-\ln\sin t$, équivalent $D_{n}\sim(-1)^{n}n!$, puis analyticité de $f$ sur $]-1,1[$.
- **Partie 4 — Convergence de suite de fonctions (Q13–Q16)** : étude de $\Psi(x)=\ln(a^{2}\cos^{2}x+b^{2}\sin^{2}x)$ (série de Fourier de $\Psi'$), intégrale de $\Psi^{2}$, suite $\Psi_{n}$ et calcul de $f''(0)$.
- **Partie 5 — Convexité logarithmique (Q17–Q22)** : définition d'une fonction ln-convexe, Cauchy-Schwarz, identité de translation de $\tilde f=\ln f(2\cdot)$, inégalité des trois cordes, unicité de $f$, généralisation à un paramètre $T$, impossibilité sur $\mathbb R$.

**Difficulté et gestion du temps** : 4 h pour 22 questions, soit environ 10 minutes par question en moyenne, mais les parties ne sont pas d'égale difficulté : les Q1, Q4, Q9, Q13, Q17, Q18 sont des vérifications directes qui rapportent vite ; les questions charnières sont Q3 ($\sigma(1)$), Q7 (équivalent en $+\infty$), Q11 (équivalent de $D_{n}$), Q16 ($f''(0)$) et Q20 (unicité). **Questions abordables à ne pas laisser passer** : Q1, Q2 (identités de calcul), Q4–Q6, Q9–Q10, Q13–Q15, Q17–Q19, Q22. Garder du temps pour Q16 et Q20, qui demandent un enchaînement.

**Conseil de méthode** : ce sujet enchaîne des résultats — chaque question réutilise les précédentes (Q2 sert à Q3, Q7 sert à rien avant Q19–Q20, Q11 sert à Q12, Q15 sert à Q16, Q17–Q19 servent à Q20). En rédaction, citer explicitement le numéro de la question invoquée.

## Partie 1 — Calcul de σ(1)

Cette partie établit la valeur $\sigma(1)=\pi^{2}/6$ sans utiliser la théorie des séries de Fourier générales : on « fabrique » les coefficients $1/n^{2}$ avec un polynôme en $t$ (Q2), puis on somme les cosinus avec le noyau de Dirichlet et on conclut par le lemme de Riemann-Lebesgue (Q3). **Rappel de cours** : convergence normale d'une série de fonctions (si $\sum\sup|u_{n}|<+\infty$, la somme est continue et on peut intégrer terme à terme) ; règle de d'Alembert pour le rayon d'une série entière ; lemme de Riemann-Lebesgue : si $\varphi\in C^{1}([a,b])$, alors $\int_{a}^{b}\varphi(t)e^{ixt}dt\to0$ quand $x\to\pm\infty$ (démonstration par IBP).

### Q1
> [!INDICATION]
> Quel est le rayon de convergence de $\sum x^{k}/k^{2}$ ? Que se passe-t-il aux deux bornes $x=\pm1$ ?

> [!INDICATION]
> Pour la continuité sur tout le domaine, penser à une majoration uniforme en $x$ : que vaut $|x^{k}/k^{2}|$ pour $x\in[-1,1]$ ?

#### Solution
Le rayon de convergence est $R=1$ : en effet $\left|\frac{a_{k+1}}{a_{k}}=\frac{k^{2}}{(k+1)^{2}}\right|\to1$ (règle de d'Alembert). En $x=1$, la série $\sum 1/k^{2}$ converge ; en $x=-1$, la série $\sum(-1)^{k}/k^{2}$ converge absolument. Donc
$$\boxed{D_{\sigma}=[-1,1]}$$
Pour $x\in[-1,1]$, $|x^{k}/k^{2}|\le 1/k^{2}$ et $\sum_{k\ge1}1/k^{2}<+\infty$ : convergence **normale** sur $[-1,1]$. Chaque terme étant continu, la somme $\sigma$ est continue sur $[-1,1]$.

> [!METHODE]
> Pour montrer qu'une série de fonctions est continue sur un segment fermé : convergence normale, majoration indépendante de $x$ par le terme général d'une série convergente.

### Q2
> [!INDICATION]
> On cherche un polynôme du second degré $P(t)=\alpha t^{2}+\beta t$ dont les intégrales $\int_{0}^{\pi}P(t)\cos(nt)dt$ valent $1/n^{2}$. Calculer d'abord $\int_{0}^{\pi}t\cos(nt)dt$ et $\int_{0}^{\pi}t^{2}\cos(nt)dt$ par intégrations par parties.

> [!INDICATION]
> Après avoir trouvé $\alpha,\beta$, vérifier l'identité sur la somme des cosinus : utiliser la somme géométrique $\sum_{k=-n}^{n}e^{ikt}$.

#### Solution
Pour $n\ge1$, deux intégrations par parties donnent
$$\int_{0}^{\pi}t\cos(nt)\,dt=\frac{(-1)^{n}-1}{n^{2}},\qquad \int_{0}^{\pi}t^{2}\cos(nt)\,dt=\frac{2\pi(-1)^{n}}{n^{2}}.$$
On veut $\alpha\cdot\frac{2\pi(-1)^{n}}{n^{2}}+\beta\cdot\frac{(-1)^{n}-1}{n^{2}}=\frac{1}{n^{2}}$ pour tout $n\ge1$, soit $(-1)^{n}(2\pi\alpha+\beta)-\beta=1$. En identifiant selon la parité de $n$ : $2\pi\alpha=1$ et $-2\beta=2$, d'où
$$\boxed{\alpha=\frac{1}{2\pi},\qquad \beta=-1}$$
(l'identité est pour $n\ge1$ ; $n=0$ est exclu car $1/n^{2}$ n'est pas défini).
Pour $t\in\ ]0,\pi]$, la somme géométrique $\sum_{k=-n}^{n}e^{ikt}=e^{-int}\frac{1-e^{i(2n+1)t}}{1-e^{it}}=\frac{\sin((n+\frac12)t)}{\sin(t/2)}$ donne, en prenant la partie réelle,
$$\boxed{\sum_{k=1}^{n}\cos(kt)=\frac{\sin((2n+1)t/2)}{2\sin(t/2)}-\frac12}$$

> [!PIEGE]
> Ne pas oublier que la formule de la somme des cosinus n'est valable que pour $t\notin 2\pi\mathbb Z$ (dénominateur $\sin(t/2)$) ; ici $t\in\ ]0,\pi]$, donc pas de problème, mais le prolongement par continuité en $t=0$ vaut $n$.

### Q3
> [!INDICATION]
> Pour le lemme de Riemann-Lebesgue $C^{1}$ : intégrer par parties pour faire apparaître un facteur $1/x$. Majorer grossièrement.

> [!INDICATION]
> Pour $\sigma(1)$ : écrire la somme partielle $\sum_{n\le N}1/n^{2}$ comme une intégrale grâce à Q2, faire apparaître la somme des cosinus de Q2, puis passer à la limite. Le terme oscillant sera tué par Riemann-Lebesgue : vérifier que la fonction $\varphi(t)=\frac{t^{2}/(2\pi)-t}{2\sin(t/2)}$ se prolonge en $C^{1}$ en $0$. Calculer séparément l'intégrale non oscillante.

#### Solution
Soit $\varphi\in C^{1}([0,\pi])$. L'IBP donne
$$\int_{0}^{\pi}\varphi(t)\sin(xt)\,dt=\Big[-\frac{\varphi(t)\cos(xt)}{x}\Big]_{0}^{\pi}+\frac1x\int_{0}^{\pi}\varphi'(t)\cos(xt)\,dt,$$
d'où $\left|\int_{0}^{\pi}\varphi(t)\sin(xt)dt\right|\le\frac{|\varphi(0)|+|\varphi(\pi)|+\int_{0}^{\pi}|\varphi'|}{x}\to0$ : c'est le lemme de Riemann-Lebesgue.
Pour $\sigma(1)$, avec Q2 :
$$\sum_{n=1}^{N}\frac{1}{n^{2}}=\int_{0}^{\pi}\Big(\frac{t^{2}}{2\pi}-t\Big)\Big(\frac{\sin((2N+1)t/2)}{2\sin(t/2)}-\frac12\Big)dt.$$
La fonction $\varphi(t)=\frac{t^{2}/(2\pi)-t}{2\sin(t/2)}$ se prolonge en $0$ par $\varphi(0)=-1$ et est $C^{1}$ sur $[0,\pi]$ (les deux fonctions sont analytiques, le dénominateur a un zéro simple en $0$). Riemann-Lebesgue avec $x=\frac{2N+1}{2}\to+\infty$ annule la première intégrale. Il reste
$$-\frac12\int_{0}^{\pi}\Big(\frac{t^{2}}{2\pi}-t\Big)dt=-\frac12\Big(\frac{\pi^{2}}{6}-\frac{\pi^{2}}{2}\Big)=\frac{\pi^{2}}{6}.$$
$$\boxed{\sigma(1)=\frac{\pi^{2}}{6}}$$

> [!METHODE]
> Classique : pour calculer $\zeta(2)$ par Fourier « à la main », on choisit un polynôme dont les coefficients de Fourier sont exactement $1/n^{2}$, on somme (Dirichlet), et Riemann-Lebesgue élimine le terme oscillant.

#### Compléments de cours — Partie 1

**Convergence normale.** Si $u_{n}$ est bornée sur $E$ et $\sum\sup_{E}|u_{n}|$ converge, alors $\sum u_{n}$ converge normalement sur $E$ : la somme est continue si les $u_{n}$ le sont, et on peut intégrer terme à terme sur un segment.

**Rayon d'une série entière.** Règle de d'Alembert : $R=\left(\limsup|a_{n}|^{1/n}\right)^{-1}$, ou $R=\lim|a_{n}/a_{n+1}|$ si la limite existe. Ici $a_{k}=1/k^{2}$, donc $R=1$ ; il faut étudier séparément $x=\pm R$.

**Lemme de Riemann-Lebesgue.** Pour $\varphi\in L^{1}$, $\int\varphi(t)e^{ixt}dt\to0$ quand $|x|\to\infty$ ; en $C^{1}$ la démonstration est une IBP, avec une décroissance en $O(1/|x|)$.

**Noyau de Dirichlet.** $\sum_{k=-n}^{n}e^{ikt}=\frac{\sin((n+1/2)t)}{\sin(t/2)}$, d'où $\sum_{k=1}^{n}\cos(kt)=\frac{\sin((2n+1)t/2)}{2\sin(t/2)}-\frac12$.

## Partie 2 — Équivalents

Cette partie fait le lien entre l'intégrale de Wallis $f(x)=\int_{0}^{\pi/2}(\sin t)^{x}dt$ et une équation fonctionnelle qui la caractérise presque entièrement. **Rappel de cours** : une intégrale généralisée $\int_{0}h$ converge si $h$ est intégrable au voisinage de $0$ ; comparaison avec $t^{x}$ (intégrable en $0$ ssi $x>-1$) ; théorème de dérivation sous le signe somme (domination locale des dérivées partielles) ; une fonction $C^{2}$ est convexe ssi $f''\ge0$.

### Q4
> [!INDICATION]
> Domaine de $f$ : comparer $(\sin t)^{x}$ à $t^{x}$ au voisinage de $0$ (équivalent), et conclure par le critère $x>-1$. Attention au signe de $x$ pour l'inégalité $\sin t\le t$.

> [!INDICATION]
> Pour l'équation fonctionnelle : écrire $\sin^{x+2}t=\sin^{x}t(1-\cos^{2}t)$, puis intégrer par parties $\int\sin^{x}t\cos^{2}t\,dt$ en dérivant $\cos t$ et primitivant $\sin^{x}t\cos t$.

#### Solution
Au voisinage de $0$, $(\sin t)^{x}\sim t^{x}$, et $\int_{0}t^{x}dt$ converge ssi $x>-1$. Pour $x\le-1$, comme $\sin t\le t$ et $u\mapsto u^{x}$ est décroissante ($x<0$), $(\sin t)^{x}\ge t^{x}$, non intégrable. Donc $D_{f}=I=\ ]-1,+\infty[$.
Pour $x\in I$ :
$$f(x+2)=\int_{0}^{\pi/2}\sin^{x}t\,dt-\int_{0}^{\pi/2}\sin^{x}t\cos^{2}t\,dt.$$
L'IBP avec $u=\cos t$, $dv=\sin^{x}t\cos t\,dt$ (donc $v=\frac{\sin^{x+1}t}{x+1}$) donne
$$\int_{0}^{\pi/2}\sin^{x}t\cos^{2}t\,dt=\Big[\frac{\sin^{x+1}t\cos t}{x+1}\Big]_{0}^{\pi/2}+\frac{1}{x+1}f(x+2)=\frac{f(x+2)}{x+1}.$$
D'où $f(x+2)\big(1+\frac{1}{x+1}\big)=f(x)$, soit
$$\boxed{(x+1)f(x)=(x+2)f(x+2)\qquad(x\in I)}\tag{1}$$

> [!METHODE]
> Équation fonctionnelle intégrale classique : écrire $\sin^{x+2}=\sin^{x}-\sin^{x}\cos^{2}$, puis IBP pour « remonter » la puissance de $\sin$. Le bord $[\sin^{x+1}\cos/(x+1)]$ est nul aux deux bornes, c'est ce qui fait marcher le calcul.

### Q5
> [!INDICATION]
> Justifier la classe $C^{2}$ (en fait $C^{\infty}$) par le théorème de dérivation sous le signe somme : quelles sont les dérivées partielles de $(\sin t)^{x}$ par rapport à $x$ ? Dominer $|\ln\sin t|^{k}(\sin t)^{x}$ sur chaque segment $[a,b]\subset I$.

> [!INDICATION]
> Signe de $f'$ et $f''$ : $\ln\sin t$ est strictement négatif sur $\ ]0,\pi/2[$. Pour la décroissance, on peut aussi comparer directement $(\sin t)^{x}$ et $(\sin t)^{y}$.

#### Solution
$\frac{\partial^{k}}{\partial x^{k}}(\sin t)^{x}=(\ln\sin t)^{k}(\sin t)^{x}$. Sur $[a,b]\subset I$ ($a>-1$), pour $t\in\ ]0,\pi/2]$,
$$|\ln(\sin t)|^{k}(\sin t)^{x}\le C_{k}(\sin t)^{(a-1)/2},$$
car $|\ln u|^{k}u^{(a+1)/2}$ est borné sur $\ ]0,1]$ et $(\sin t)^{x-(a+1)/2}\le(\sin t)^{(a-1)/2}$ ; or $(\sin t)^{(a-1)/2}$ est intégrable puisque $(a-1)/2>-1$. Donc $f\in C^{\infty}(I)$ et
$$f^{(k)}(x)=\int_{0}^{\pi/2}(\ln\sin t)^{k}(\sin t)^{x}\,dt.$$
Alors $f'(x)<0$ (intégrande $<0$ sur $\ ]0,\pi/2[$) : $f$ est strictement décroissante ; $f''(x)>0$ : $f$ est strictement convexe. En particulier $f$ est $C^{2}$, décroissante et convexe sur $I$.

> [!PIEGE]
> Ne pas oublier de justifier la domination *locale* (sur chaque $[a,b]$, pas sur $I$ tout entier : en $-1$ il n'y a pas de domination intégrable uniforme).

### Q6
> [!INDICATION]
> Comparer $f(x)$ à $\int_{0}^{\pi/2}t^{x}dt=\frac{(\pi/2)^{x+1}}{x+1}$. Montrer que la différence $\int[(\sin t)^{x}-t^{x}]dt$ reste bornée quand $x\to-1^{+}$ : écrire $(\sin t)^{x}-t^{x}=t^{x}[((\sin t)/t)^{x}-1]$, utiliser que $u\mapsto u^{x}$ est lipschitzienne sur $[2/\pi,1]$ et que $\sin t/t-1=O(t^{2})$.

#### Solution
$$f(x)=\frac{(\pi/2)^{x+1}}{x+1}+\int_{0}^{\pi/2}\big[(\sin t)^{x}-t^{x}\big]dt.$$
Pour $x\in\ ]-1,0]$, $|(\sin t)^{x}-t^{x}|\le C t^{x+2}\le Ct$ (intégrable), avec convergence dominée vers $t^{-1}[\sin t/t-1]$ quand $x\to-1^{+}$. L'intégrale de reste tend donc vers une constante finie, et $(\pi/2)^{x+1}\to1$. D'où
$$\boxed{f(x)\sim\frac{1}{x+1}\quad(x\to-1^{+})}$$

### Q7
> [!INDICATION]
> Pour les entiers : la relation de récurrence de Wallis $f(n+2)=\frac{n+1}{n+2}f(n)$ s'obtient comme en Q4. Étudier la suite $u_{n}=f(n)f(n+1)$.

> [!INDICATION]
> Pour l'équivalent en $+\infty$ : montrer d'abord $f(n)/f(n+1)\to1$ (encadrer $f(n)$ entre $f(n+1)$ et $f(n-1)$, et exprimer $f(n-1)$ via (1)). En déduire $f(n)\sim\sqrt{\pi/(2n)}$, puis encadrer $f(x)$ entre $f(\lfloor x\rfloor)$ et $f(\lfloor x\rfloor+1)$ pour $x$ réel.

#### Solution
Comme en Q4, $f(n+2)=\frac{n+1}{n+2}f(n)$. Avec $u_{n}=f(n)f(n+1)$ : $u_{n+1}=\frac{n+1}{n+2}u_{n}$, $u_{0}=f(0)f(1)=\frac{\pi}{2}$, donc $u_{n}=\frac{\pi}{2}\prod_{k=0}^{n-1}\frac{k+1}{k+2}=\frac{\pi}{2(n+1)}$ :
$$\boxed{f(n)f(n+1)=\frac{\pi}{2(n+1)}}$$
$f$ décroissante donne $f(n)\ge f(n+1)$ ; (1) en $n-1$ donne $f(n)\le f(n-1)=\frac{n+1}{n}f(n+1)$. Donc $1\le\frac{f(n)}{f(n+1)}\le\frac{n+1}{n}\to1$, d'où $f(n)^{2}=u_{n}\cdot\frac{f(n)}{f(n+1)}\sim\frac{\pi}{2n}$, soit $f(n)\sim\sqrt{\pi/(2n)}$. Pour $x\to+\infty$, $n=\lfloor x\rfloor$ : $f(n+1)\le f(x)\le f(n)$ et les deux bornes valent $\sim\sqrt{\pi/(2x)}$ :
$$\boxed{f(x)\sim\sqrt{\frac{\pi}{2x}}\quad(x\to+\infty)}$$

> [!METHODE]
> Pour un équivalent de fonction définie par une intégrale décroissante : utiliser la formule exacte sur les entiers (Wallis) + l'encadrement par les valeurs entières voisines. C'est plus efficace qu'une comparaison directe.

### Q8
> [!INDICATION]
> Rassembler les résultats : domaine, asymptotes (Q6 et Q7), monotonie et convexité (Q5), quelques valeurs ($f(0)=\pi/2$, $f(1)=1$, $f(2)=\pi/4$). Tracer une allure cohérente : pente verticale en $-1$, horizontale en $+\infty$.

#### Solution
Allure de $f$ sur $\ ]-1,+\infty[$ : asymptote verticale $x=-1$ ($f(x)\sim\frac{1}{x+1}$, $f'(x)\sim-\frac{1}{(x+1)^{2}}$) ; courbe strictement décroissante et strictement convexe, passant par $(0,\pi/2)$, $(1,1)$, $(2,\pi/4)$ ; asymptote horizontale $y=0$ en $+\infty$ ($f(x)\sim\sqrt{\pi/(2x)}$, $f'(x)\to0^{-}$).

```text
 f(x)
  +∞ ┤\
     │ \   ← asymptote verticale x = −1
 π/2 ┤  ● (0, π/2)
     │   \
  1  ┤    ● (1, 1)
     │     \___● (2, π/4)
     │         ‾‾‾‾‾‾‾‾‾‾‾………  ← asymptote horizontale y = 0
     └────┬──────────────────────────→ x
         −1
```

> [!PIEGE]
> Convexité + décroissance vers $0$ : la courbe est au-dessus de ses cordes et « s'aplatit » vers $y=0$ sans jamais la toucher — ne pas la faire remonter.

#### Compléments de cours — Partie 2

**Intégrale généralisée en 0.** $\int_{0}h$ converge si $h$ est intégrable au voisinage de $0$ ; critère de comparaison : si $h\sim Ct^{\alpha}$ en $0$, convergence ssi $\alpha>-1$.

**Dérivation sous le signe somme.** Si $x\mapsto F(x,t)$ est $C^{k}$ en $x$ et si les dérivées partielles sont dominées localement (sur chaque $[a,b]$) par une fonction intégrable en $t$, alors $x\mapsto\int F(x,t)dt$ est $C^{k}$ et on dérive sous l'intégrale.

**Convexité.** $f$ convexe ssi $f'$ croissante, ou (si $f\in C^{2}$) $f''\ge0$. Ici $f''>0$ : convexité *stricte*.

**Équation fonctionnelle.** (1) relie les valeurs en $x$ et $x+2$ ; elle sert à télescoper (Q7, Q18) et à prolonger l'égalité de deux fonctions de $]-1,0[$ vers $I$ (Q20).

## Partie 3 — Développement en série entière

On veut développer $f$ en série entière : on écrit $(\sin t)^{x}=e^{x\ln\sin t}$ et on échange somme et intégrale. Les coefficients font apparaître les intégrales $D_{n}=\int_{0}^{\pi/2}(\ln\sin t)^{n}dt$, dont il faut connaître un équivalent (Q11) pour justifier l'échange (Q12). **Rappel de cours** : théorème de Tonelli/Fubini pour les séries à termes positifs ; une série entière $\sum a_{n}x^{n}$ de rayon $R$ définit une fonction analytique sur $]-R,R[$.

### Q9
> [!INDICATION]
> Convergence de $D_{n}$ : en $0$, $\ln\sin t\sim\ln t$, et $|\ln t|^{n}$ est « tué » par n'importe quelle puissance $t^{-\alpha}$ avec $\alpha<1$. Le point $t=\pi/2$ ne pose pas de problème.

> [!INDICATION]
> Pour $D_{1}=\int\ln\cos$ : changement de variable $u=\pi/2-t$.

#### Solution
En $0$, $|\ln\sin t|^{n}\sim|\ln t|^{n}=o(t^{-1/2})$, intégrable. Sur $[\varepsilon,\pi/2]$, l'intégrande est continu. Donc $D_{n}$ converge pour tout $n\in\mathbb N$ (et $D_{0}=\pi/2$). Par $u=\pi/2-t$ :
$$\boxed{D_{1}=\int_{0}^{\pi/2}\ln(\cos u)\,du}$$

### Q10
> [!INDICATION]
> $f'(0)=D_{1}$ d'après Q5. Pour calculer $D_{1}$, écrire $2D_{1}=\int\ln(\sin t\cos t)dt=\int\ln(\sin 2t/2)dt$ et utiliser la symétrie de $\sin$ sur $[0,\pi]$.

> [!INDICATION]
> Pour $f'(1)$ : poser $u=\cos t$, il reste $\int_{0}^{1}\frac12\ln(1-u^{2})du$, que l'on calcule avec $\int\ln(1\pm u)du$.

#### Solution
$f'(x)=\int_{0}^{\pi/2}\ln(\sin t)(\sin t)^{x}dt$, donc $f'(0)=D_{1}$. Avec Q9 :
$$2D_{1}=\int_{0}^{\pi/2}\ln\frac{\sin2t}{2}\,dt=\frac12\int_{0}^{\pi}\ln\sin u\,du-\frac{\pi}{2}\ln2=D_{1}-\frac{\pi}{2}\ln2,$$
car $\int_{0}^{\pi}\ln\sin u\,du=2\int_{0}^{\pi/2}\ln\sin u\,du=2D_{1}$. Donc
$$\boxed{f'(0)=-\frac{\pi}{2}\ln2}$$
Pour $f'(1)$, avec $u=\cos t$ :
$$f'(1)=\int_{0}^{1}\ln\sqrt{1-u^{2}}\,du=\frac12\int_{0}^{1}\ln(1-u)du+\frac12\int_{0}^{1}\ln(1+u)du=\frac12(-1)+\frac12(2\ln2-1),$$
$$\boxed{f'(1)=\ln2-1}$$

### Q11
> [!INDICATION]
> Changement de variable qui élimine le logarithme : poser $u=-\ln(\sin t)$. Exprimer $dt$ en fonction de $du$ (faire intervenir $\cos t=\sqrt{1-e^{-2u}}$).

> [!INDICATION]
> Pour l'équivalent de $I_{n}=\int_{0}^{+\infty}\frac{u^{n}}{\sqrt{e^{2u}-1}}du$ : écrire $\frac{1}{\sqrt{e^{2u}-1}}=e^{-u}(1-e^{-2u})^{-1/2}$, couper en $[0,\sqrt n]$ et $[\sqrt n,+\infty[$. Sur le second, $(1-e^{-2u})^{-1/2}\to1$ uniformément ; comparer à $\int u^{n}e^{-u}du=n!$.

#### Solution
Avec $u=-\ln\sin t$ : $\sin t=e^{-u}$, $dt=-\frac{du}{\sqrt{e^{2u}-1}}$, et $t:0\to\pi/2$ correspond à $u:+\infty\to0$. Pour $n\ge1$ :
$$D_{n}=(-1)^{n}\int_{0}^{+\infty}\frac{u^{n}}{\sqrt{e^{2u}-1}}\,du,$$
$$\boxed{(-1)^{n}D_{n}=I_{n}:=\int_{0}^{+\infty}\frac{u^{n}}{\sqrt{e^{2u}-1}}\,du}$$
Écrivons $I_{n}=\int_{0}^{+\infty}u^{n}e^{-u}(1-e^{-2u})^{-1/2}du$. Sur $[0,\sqrt n]$ : intégrande $\le u^{n}/\sqrt{2u}$, contribution $\le\frac{(\sqrt n)^{n+1/2}}{\sqrt2(n+1/2)}=o(n!)$. Sur $[\sqrt n,+\infty[$ : $(1-e^{-2u})^{-1/2}=1+o(1)$ uniformément, contribution $=(1+o(1))\int_{\sqrt n}^{\infty}u^{n}e^{-u}du=(1+o(1))n!$. Donc
$$\boxed{D_{n}\sim(-1)^{n}n!\quad(n\to+\infty)}$$

> [!METHODE]
> $I_{n}\sim n!$ se « voit » en écrivant $\frac{1}{\sqrt{e^{2u}-1}}=e^{-u}\times(1+o(1))$ au voisinage de $u=+\infty$, là où se concentre la masse de $u^{n}e^{-u}$ (pic en $u=n$). C'est la méthode de Laplace discrète : couper en $\sqrt n$.

### Q12
> [!INDICATION]
> Écrire $(\sin t)^{x}=e^{x\ln\sin t}=\sum\frac{x^{n}(\ln\sin t)^{n}}{n!}$. Pour échanger somme et intégrale, appliquer Tonelli : sommer $\int\frac{|x|^{n}|\ln\sin t|^{n}}{n!}dt=\frac{|x|^{n}I_{n}}{n!}$ et utiliser l'équivalent de Q11.

#### Solution
Par Tonelli,
$$\sum_{n\ge0}\int_{0}^{\pi/2}\frac{|x|^{n}|\ln\sin t|^{n}}{n!}dt=\sum_{n\ge0}\frac{|x|^{n}I_{n}}{n!}<+\infty\quad\text{pour }|x|<1,$$
car $I_{n}/n!\to1$ (Q11) et $|x|<1$. L'échange est donc licite :
$$\boxed{f(x)=\sum_{n=0}^{+\infty}\frac{D_{n}}{n!}x^{n}\qquad(x\in\ ]-1,1[)}$$
Le rayon de convergence vaut exactement $1$ (la série ne peut pas converger en $-1$ puisque $f(x)\to+\infty$ en $-1^{+}$). $f$ est donc développable en série entière sur $]-1,1[$, avec $a_{n}=D_{n}/n!$.

#### Compléments de cours — Partie 3

**Séries entières.** $\sum a_{n}x^{n}$ de rayon $R$ est développable en série entière (analytique) sur $]-R,R[$, et on peut intégrer/dériver terme à terme. Ici les coefficients sont $a_{n}=D_{n}/n!$, et $R=1$ car $|a_{n}|^{1/n}\to1$.

**Tonelli pour les séries.** Si $\sum\int|u_{n}|<+\infty$, alors $\int\sum u_{n}=\sum\int u_{n}$ : c'est le critère qui justifie l'échange en Q12.

**Intégrales de la forme $\int_{0}^{\pi/2}\ln^{n}(\sin t)dt$.** Le changement $u=-\ln\sin t$ les transforme en $\int_{0}^{\infty}\frac{u^{n}}{\sqrt{e^{2u}-1}}du$, intégrales « de Bose » ; leur équivalent $n!$ vient de la concentration de $u^{n}e^{-u}$ en $u=n$.

## Partie 4 — Convergence de suite de fonctions

Cette partie calcule $f''(0)$ par un détour : on introduit $\Psi(x)=\ln(a^{2}\cos^{2}x+b^{2}\sin^{2}x)$, dont la dérivée admet un développement en série de Fourier explicite (Q13–Q14), ce qui permet de calculer $\int\Psi^{2}$ (Q15) ; une suite bien choisie $\Psi_{n}$ (Q16) fait alors apparaître $D_{2}=f''(0)$ et $\sigma(1)$. **Rappel de cours** : série géométrique complexe $\sum_{k\ge1}r^{k}e^{ik\theta}=\frac{re^{i\theta}}{1-re^{i\theta}}$ pour $|r|<1$ ; relations d'orthogonalité $\int_{0}^{\pi}\cos(2kx)\cos(2jx)dx=\frac{\pi}{2}\delta_{kj}$ ; convergence simple d'une suite de fonctions.

### Q13
> [!INDICATION]
> $a^{2}\cos^{2}+b^{2}\sin^{2}\ge\min(a^{2},b^{2})>0$ : $\Psi$ est $C^{\infty}$. Dériver : $\Psi'(x)=\frac{(b^{2}-a^{2})\sin2x}{a^{2}\cos^{2}x+b^{2}\sin^{2}x}$. Mettre le dénominateur sous la forme $\frac{a^{2}+b^{2}}{2}(1+q\cos2x)$.

> [!INDICATION]
> Pour obtenir la série en $\sin(2kx)$ : partir de la partie imaginaire de $\sum\rho^{k}e^{2ikx}=\frac{\rho e^{2ix}}{1-\rho e^{2ix}}$, et choisir $\rho$ pour que $\frac{-2\rho}{1+\rho^{2}}=q$. Quel lien entre $\rho=\frac{b-a}{b+a}$ et $q=\frac{a^{2}-b^{2}}{a^{2}+b^{2}}$ ?

#### Solution
$\Psi\in C^{\infty}(\mathbb R)$ car $a^{2}\cos^{2}x+b^{2}\sin^{2}x\ge\min(a^{2},b^{2})>0$. On a
$$\Psi'(x)=\frac{(b^{2}-a^{2})\sin2x}{a^{2}\cos^{2}x+b^{2}\sin^{2}x}=\frac{-2q\sin2x}{1+q\cos2x},\quad q=\frac{a^{2}-b^{2}}{a^{2}+b^{2}}.$$
Avec $\rho=\frac{b-a}{b+a}$ (donc $|\rho|<1$ si $a\ne b$, et $\rho=0$ si $a=b$), on a $\frac{-2\rho}{1+\rho^{2}}=q$. La partie imaginaire de la série géométrique donne
$$4\sum_{k=1}^{+\infty}\rho^{k}\sin(2kx)=\frac{4\rho\sin2x}{1-2\rho\cos2x+\rho^{2}}=\frac{-2q\sin2x}{1+q\cos2x}=\Psi'(x),$$
avec convergence normale sur $\mathbb R$ car $\sum|\rho|^{k}<+\infty$ :
$$\boxed{\Psi'(x)=4\sum_{k=1}^{+\infty}\rho^{k}\sin(2kx)}$$

### Q14
> [!INDICATION]
> Intégrer terme à terme la série de Q13 entre $0$ et $x$ (convergence normale). Faire apparaître $\sum\rho^{k}/k=-\ln(1-\rho)$ et $\Psi(0)=2\ln a$. Simplifier $a/(1-\rho)$.

#### Solution
$$\Psi(x)=\Psi(0)+4\sum_{k\ge1}\rho^{k}\int_{0}^{x}\sin(2kt)dt=2\ln a+2\sum_{k\ge1}\frac{\rho^{k}}{k}(1-\cos2kx).$$
Comme $\sum_{k\ge1}\frac{\rho^{k}}{k}=-\ln(1-\rho)$ et $1-\rho=\frac{2a}{a+b}$ :
$$\boxed{\Psi(x)=2\ln\frac{a+b}{2}-2\sum_{k=1}^{+\infty}\frac{\rho^{k}\cos(2kx)}{k}}$$

> [!PIEGE]
> La constante d'intégration se retrouve en $x=0$ : $\Psi(0)=\ln a^{2}=2\ln a$, et la formule doit redonner $2\ln a$ en $x=0$ — c'est le contrôle $\sum\rho^{k}/k=-\ln(1-\rho)$.

### Q15
> [!INDICATION]
> Élever au carré la formule de Q14 et intégrer sur $[0,\pi]$ en utilisant l'orthogonalité des cosinus : $\int_{0}^{\pi}\cos(2kx)dx=0$ et $\int_{0}^{\pi}\cos(2kx)\cos(2jx)dx=\frac{\pi}{2}\delta_{kj}$. Le double somme restante fait apparaître $\sum\rho^{2k}/k^{2}=\sigma(\rho^{2})$.

#### Solution
$$\int_{0}^{\pi}\Psi(x)^{2}dx=\pi\Big(2\ln\frac{a+b}{2}\Big)^{2}+4\sum_{k,j\ge1}\frac{\rho^{k+j}}{kj}\int_{0}^{\pi}\cos(2kx)\cos(2jx)dx.$$
Les relations d'orthogonalité donnent
$$\boxed{\int_{0}^{\pi}\Psi(x)^{2}\,dx=4\pi\ln^{2}\frac{a+b}{2}+2\pi\,\sigma(\rho^{2})}$$

> [!METHODE]
> Intégrale du carré d'une série de Fourier = somme des carrés des coefficients (Parseval) : ici seul le coefficient constant et les $\cos(2kx)$ contribuent, d'où le $\sigma(\rho^{2})$.

### Q16
> [!INDICATION]
> Avec $a_{n}=\frac{1}{n+1}$, $b_{n}=\frac{n}{n+1}$ : calculer $\rho_{n}$ et $\frac{a_{n}+b_{n}}{2}$. Pour la convergence simple, distinguer $t\in\ ]0,\pi[$ (où $\sin t>0$) du point $t=\pi$.

> [!INDICATION]
> Pour $f''(0)$ : c'est $D_{2}$ (Q5). Relier $\int_{0}^{\pi}\Psi_{n}^{2}$ à $\int_{0}^{\pi}4\ln^{2}\sin$ par passage à la limite (convergence uniforme sur $[\delta,\pi-\delta]$, et au bord $|\Psi_{n}(t)|\le2\ln(\pi/t)$). Appliquer Q15 à $(a_{n},b_{n})$ et faire tendre $n\to\infty$ : utiliser la continuité de $\sigma$ en $1$ (Q1) et $\sigma(1)=\pi^{2}/6$ (Q3).

#### Solution
$\rho_{n}=\frac{n-1}{n+1}\to1$, $\frac{a_{n}+b_{n}}{2}=\frac12$. Pour $t\in\ ]0,\pi[$, $a_{n}^{2}\cos^{2}t+b_{n}^{2}\sin^{2}t\to\sin^{2}t>0$, donc $\Psi_{n}(t)\to2\ln\sin t$ ; en $t=\pi$, $\Psi_{n}(\pi)=2\ln a_{n}\to-\infty=2\ln\sin\pi$. La convergence simple sur $\ ]0,\pi]$ a bien lieu, vers $t\mapsto2\ln\sin t$.
On a $f''(0)=\int_{0}^{\pi/2}(\ln\sin t)^{2}dt=D_{2}$. Sur $[\delta,\pi-\delta]$, $\Psi_{n}(t)=2\ln\sin t+\ln(b_{n}^{2}+a_{n}^{2}\cot^{2}t)$ converge uniformément vers $2\ln\sin t$ ; au voisinage de $0$ (et de $\pi$, par symétrie), pour $t\in\ ]0,\delta]$, $\frac{t^{2}}{\pi^{2}}\le b_{n}^{2}\sin^{2}t\le a_{n}^{2}\cos^{2}t+b_{n}^{2}\sin^{2}t\le1$, donc $|\Psi_{n}(t)|\le2\ln(\pi/t)$, intégrable et indépendant de $n$. D'où $\int_{0}^{\pi}\Psi_{n}^{2}dx\to\int_{0}^{\pi}4\ln^{2}\sin t\,dt=8D_{2}$.
Q15 appliqué à $(a_{n},b_{n})$ donne $\int_{0}^{\pi}\Psi_{n}^{2}dx=4\pi(\ln2)^{2}+2\pi\sigma(\rho_{n}^{2})\to4\pi(\ln2)^{2}+2\pi\sigma(1)=4\pi(\ln2)^{2}+\frac{\pi^{3}}{3}$. En égalant :
$$\boxed{f''(0)=D_{2}=\frac{\pi^{3}}{24}+\frac{\pi}{2}(\ln2)^{2}}$$

> [!PIEGE]
> Le passage à la limite sous l'intégrale de $\Psi_{n}^{2}$ n'est pas un DCT immédiat ($|\Psi_{n}|$ n'est pas uniformément borné), d'où le découpage $[\delta,\pi-\delta]$ + bords, avec la borne explicite $2\ln(\pi/t)$.

#### Compléments de cours — Partie 4

**Série de Fourier d'une dérivée « logarithmique ».** Pour $\Psi(x)=\ln(a^{2}\cos^{2}x+b^{2}\sin^{2}x)$, la dérivée se met sous la forme $\frac{-2q\sin2x}{1+q\cos2x}$, et le choix $\rho=\frac{b-a}{b+a}$ satisfait $q=\frac{-2\rho}{1+\rho^{2}}$, ce qui développe $\Psi'$ en $\sum\rho^{k}\sin(2kx)$ via la série géométrique complexe. Intégrer ensuite terme à terme.

**Parseval sur $[0,\pi]$.** $\int_{0}^{\pi}\cos(2kx)\cos(2jx)dx=\frac{\pi}{2}\delta_{kj}$ et $\int_{0}^{\pi}\cos(2kx)dx=0$ pour $k\ge1$ : dans l'intégrale du carré d'une série en cosinus, seuls les carrés des coefficients subsistent.

**Convergence simple et passage à la limite.** Pour passer $\lim\int\Psi_{n}^{2}=\int\lim\Psi_{n}^{2}$ : convergence uniforme sur les compacts intérieurs + domination intégrable au voisinage des points singuliers (ici $t=0,\pi$).

## Partie 5 — Convexité logarithmique

Dernière partie : on caractérise $f$ parmi toutes les fonctions vérifiant (1). **Rappel de cours** : $h$ est ln-convexe si $h>0$ et $\ln h$ convexe ; pour $h\in C^{2}$, cela équivaut à $h h''-(h')^{2}\ge0$, ce qui se démontre par Cauchy-Schwarz. L'inégalité des trois cordes pour une fonction convexe $g$ et $u<v<w$ : $\frac{g(v)-g(u)}{v-u}\le\frac{g(w)-g(u)}{w-u}\le\frac{g(w)-g(v)}{w-v}$.

### Q17
> [!INDICATION]
> $f>0$ est clair. Pour la convexité de $\ln f$ : utiliser $f\in C^{2}$ et montrer $ff''\ge(f')^{2}$. Interpréter $f,f',f''$ comme des intégrales contre la mesure $(\sin t)^{x}dt$ et appliquer Cauchy-Schwarz à $1$ et $\ln\sin t$.

#### Solution
$f(x)>0$ sur $I$. Avec $d\mu=(\sin t)^{x}dt$ et $L=\ln\sin t$ : $f=\int1\,d\mu$, $f'=\int L\,d\mu$, $f''=\int L^{2}d\mu$. Cauchy-Schwarz : $(f')^{2}=(\int L\,d\mu)^{2}\le f f''$. Donc $(\ln f)''=\frac{ff''-(f')^{2}}{f^{2}}\ge0$ : $\ln f$ est convexe, **$f$ est ln-convexe sur $I$**.

> [!METHODE]
> ln-convexité d'une intégrale $f(x)=\int e^{xL(t)}d\nu(t)$ : c'est la log-convexité des moments, qui n'est autre que Cauchy-Schwarz. Plus généralement $\int e^{xL}$ est toujours ln-convexe en $x$.

### Q18
> [!INDICATION]
> Appliquer (1) en $t=2x+2k$ pour $k=0,\dots,p-1$, faire le produit télescopique, passer au logarithme. Vérifier que $f>0$ rend le log licite.

#### Solution
(1) en $t=2x+2k$ : $\frac{f(2x+2k+2)}{f(2x+2k)}=\frac{2x+2k+1}{2x+2k+2}$. Produit pour $k=0,\dots,p-1$, puis logarithme :
$$\boxed{\tilde f(x+p)=\tilde f(x)+\sum_{k=0}^{p-1}\ln\frac{2x+2k+1}{2x+2k+2}}$$

### Q19
> [!INDICATION]
> $\tilde f$ est convexe (composée de $\ln f$ convexe avec l'affine $x\mapsto2x$). Appliquer l'inégalité des trois cordes avec les triplets $(n-1,n,n+x)$ puis $(n,n+x,n+p)$.

> [!INDICATION]
> Pour la limite : encadrer le taux d'accroissement par les deux termes extrêmes de l'inégalité, qui tendent vers $0$ grâce à l'identité de Q18 (à $p$ fixé). Conclure par le théorème des gendarmes.

#### Solution
$\tilde f$ convexe sur $\mathbb R_{+}$. Trois cordes avec $n-1<n<n+x$ : $\tilde f(n)-\tilde f(n-1)\le\frac{\tilde f(n+x)-\tilde f(n)}{x}$ ; avec $n<n+x\le n+p$ : $\frac{\tilde f(n+x)-\tilde f(n)}{x}\le\frac{\tilde f(n+p)-\tilde f(n)}{p}$. D'où l'encadrement annoncé.
D'après Q18, $\tilde f(n)-\tilde f(n-1)=\ln\frac{2n-1}{2n}\to0$ et $\tilde f(n+p)-\tilde f(n)=\sum_{k=0}^{p-1}\ln\frac{2n+2k+1}{2n+2k+2}\to0$ (à $p$ fixé). Par encadrement, $\frac{\tilde f(n+x)-\tilde f(n)}{x}\to0$, donc
$$\boxed{\tilde f(n+x)-\tilde f(n)\to0\quad(n\to+\infty)}$$

### Q20
> [!INDICATION]
> Soit $g$ une autre solution. Poser $\tilde g(x)=\ln g(2x)$ et $\varphi=\tilde g-\tilde f$. Montrer que $\varphi$ est 1-périodique (les deux fonctions satisfont la même identité de translation) et que $\tilde g(n)=\tilde f(n)$ sur les entiers (même valeur en $0$, même identité de translation).

> [!INDICATION]
> Écrire $\varphi(x)=\varphi(n+x)$ et faire tendre $n\to+\infty$ : utiliser la limite de Q19 (valable aussi pour $\tilde g$) et $\tilde g(n)=\tilde f(n)$. Conclure $\varphi\equiv0$ sur $\mathbb R_{+}$, donc $g=f$ sur $[0,+\infty[$ ; prolonger à $\ ]-1,0[$ par (1).

#### Solution
Soit $g:I\to\mathbb R$ ln-convexe vérifiant (1) avec $g(0)=\pi/2$. Alors $g>0$, $\tilde g=\ln g(2\cdot)$ est convexe sur $\mathbb R_{+}$, satisfait l'identité de Q18 et $\tilde g(0)=\tilde f(0)$, donc $\tilde g(n)=\tilde f(n)$ pour tout $n\in\mathbb N$. La limite de Q19 vaut aussi pour $\tilde g$ (même démonstration). Alors $\varphi=\tilde g-\tilde f$ est 1-périodique et
$$\varphi(x)=\varphi(n+x)=[\tilde g(n+x)-\tilde g(n)]-[\tilde f(n+x)-\tilde f(n)]+[\tilde g(n)-\tilde f(n)]\xrightarrow[n\to\infty]{}0.$$
Donc $\varphi\equiv0$ : $g=f$ sur $[0,+\infty[$. Pour $t\in\ ]-1,0[$, (1) donne $g(t)=\frac{t+2}{t+1}g(t+2)=\frac{t+2}{t+1}f(t+2)=f(t)$. Ainsi $g=f$ sur $I$, et comme $f$ satisfait les trois conditions :
$$\boxed{f\text{ est l'unique application de }I\text{ dans }\mathbb R\text{, ln-convexe, vérifiant }(1)\text{ et }f(0)=\frac{\pi}{2}}$$

> [!METHODE]
> Unicité par « périodicité de la différence » : deux solutions de la même équation de translation ont une différence périodique ; si cette différence tend vers $0$ le long d'une suite de périodes, elle est nulle. C'est le ressort de Q20 et Q21.

### Q21
> [!INDICATION]
> Changement d'échelle $t=Ts$ : poser $G(s)=\ln g(Ts)$. Vérifier que $G(s+2)-G(s)=\ln\frac{s+1}{s+2}=\ln f(s+2)-\ln f(s)$. Adapter la preuve de Q20 (périodicité de $G-\ln f$, limite des taux d'accroissement).

> [!INDICATION]
> Conclure $g(Ts)=c\,f(s)$ avec $c=g(0)/f(0)$. Vérifier la réciproque : pour $c>0$, $c\,f(t/T)$ convient (ln-convexité par composition avec une affine, équation par (1)).

#### Solution
Avec $t=Ts$ et $G(s)=\ln g(Ts)$ sur $\mathbb R_{+}$ : $G$ est convexe et $G(s+2)-G(s)=\ln\frac{s+1}{s+2}$, comme $\ln f$. Le raisonnement de Q20 (trois cordes avec $n-2<n<n+x\le n+2p$, limites $\ln\frac{n-1}{n}\to0$ et $\frac{G(n+2p)-G(n)}{2p}\to0$) montre que $G-\ln f$ est constante, égale à $\ln\frac{g(0)}{f(0)}$. Donc
$$\boxed{g(t)=c\,f\!\left(\frac{t}{T}\right),\qquad c=\frac{g(0)}{f(0)}=\frac{2g(0)}{\pi}>0}$$et réciproquement toute fonction de cette forme ($c>0$) est ln-convexe sur $\ ]-T,+\infty[$ et vérifie l'équation. **Solutions : exactement les $g(t)=c\,f(t/T)$, $c\in\mathbb R_{+}^{*}$.**

### Q22
> [!INDICATION]
> Tester l'équation fonctionnelle en une valeur particulière de $t$ : laquelle annule le coefficient de gauche ?

#### Solution
**Non.** Si $h:\mathbb R\to\mathbb R$ convenait, l'équation en $t=-T$ donnerait $0\cdot h(-T)=T\,h(T)$, donc $h(T)=0$ — impossible car une fonction ln-convexe est à valeurs dans $\mathbb R_{+}^{*}$.
$$\boxed{\text{Il n'existe pas de telle }h.}$$

> [!PIEGE]
> L'obstruction vient du domaine : sur $\ ]-T,+\infty[$, le point $-T$ est exclu, donc le coefficient $t+T$ ne s'y annule jamais ; sur $\mathbb R$, il s'annule en $-T$ et force une valeur nulle.

#### Compléments de cours — Partie 5

**ln-convexité.** $h>0$ et $\ln h$ convexe ; pour $h\in C^{2}$, équivalent à $hh''-(h')^{2}\ge0$ (Cauchy-Schwarz pour les intégrales $h=\int e^{xL}$). Toute intégrale $x\mapsto\int e^{xL(t)}d\nu(t)$ est ln-convexe.

**Inégalité des trois cordes.** Pour $g$ convexe et $u<v<w$ : $\frac{g(v)-g(u)}{v-u}\le\frac{g(w)-g(u)}{w-u}\le\frac{g(w)-g(v)}{w-v}$. Elle exprime que les taux d'accroissement d'une fonction convexe sont croissants.

**Équations fonctionnelles de translation.** Si deux fonctions $u,v$ vérifient $u(x+p)-u(x)=v(x+p)-v(x)$ pour tout $p$ entier, alors $u-v$ est périodique ; si de plus $u-v$ tend vers $0$ à l'infini (ou est nul en assez de points), $u=v$. C'est tout le mécanisme de Q20–Q21.

## Bilan

**Méthodes à retenir** :

- **Séries de fonctions** : convergence normale (continuité de $\sigma$, Q1 ; intégration terme à terme, Q13–Q14) ; rayon d'une série entière par d'Alembert (Q1, Q12) ; échange somme/intégrale par Tonelli (Q12).
- **Calcul de $\zeta(2)$ « élémentaire »** (Q2–Q3) : polynôme dont les coefficients de Fourier sont $1/n^{2}$, noyau de Dirichlet, Riemann-Lebesgue $C^{1}$ (démontré par IBP).
- **Intégrales dépendant d'un paramètre** : domaine par comparaison en $0$ (Q4), équation fonctionnelle par IBP (Q4), dérivées sous le signe somme avec domination locale (Q5), équivalent en $-1^{+}$ par comparaison à $t^{x}$ (Q6).
- **Wallis** (Q7) : récurrence $f(n+2)=\frac{n+1}{n+2}f(n)$, produit $f(n)f(n+1)$, encadrement $f(n+1)\le f(x)\le f(n)$ pour passer au réel.
- **Changement de variable $u=-\ln\sin t$** (Q11) et concentration de $u^{n}e^{-u}$ en $u=n$ : $D_{n}\sim(-1)^{n}n!$, ce qui justifie le DSE de $f$ sur $]-1,1[$ (Q12).
- **Série de Fourier de $\Psi'$** (Q13–Q14) via la série géométrique complexe et le choix $\rho=\frac{b-a}{b+a}$ ; Parseval pour $\int\Psi^{2}$ (Q15) ; suite $\Psi_{n}$ et passage à la limite contrôlé (Q16) donnant $f''(0)=\frac{\pi^{3}}{24}+\frac{\pi}{2}(\ln2)^{2}$.
- **ln-convexité** : Cauchy-Schwarz (Q17) ; identité de translation (Q18) ; trois cordes (Q19) ; unicité par périodicité de la différence (Q20) ; généralisation par changement d'échelle (Q21) ; obstruction sur $\mathbb R$ entier (Q22).

**Pré-requis à revoir** : convergence normale et séries entières ; théorème de dérivation sous le signe somme ; intégrales généralisées et changements de variable ; lemme de Riemann-Lebesgue ; convexité (caractérisation, inégalité des trois cordes) ; Cauchy-Schwarz intégral ; séries de Fourier élémentaires (orthogonalité des cosinus, Parseval).

**Questions classiques transposables à d'autres sujets** : Q3 (Riemann-Lebesgue + $\zeta(2)$), Q4 (équation fonctionnelle d'une intégrale à paramètre), Q7 (Wallis et équivalents par encadrement), Q11 (équivalent $n!$ par concentration), Q12 (DSE d'une intégrale à paramètre), Q13–Q15 (développement en série de Fourier d'un logarithme trigonométrique), Q16 (limite de suite de fonctions et moment $D_{2}$), Q17 (Cauchy-Schwarz et ln-convexité des intégrales de Laplace), Q20 (unicité par périodicité).

**Valeurs numériques de référence à vérifier dans vos calculs** : $\sigma(1)=\pi^{2}/6\approx1{,}645$ ; $f(0)=\pi/2$, $f(1)=1$, $f(2)=\pi/4$ ; $f'(0)=-\frac{\pi}{2}\ln2\approx-1{,}089$ ; $f'(1)=\ln2-1\approx-0{,}307$ ; $f''(0)=\frac{\pi^{3}}{24}+\frac{\pi}{2}(\ln2)^{2}\approx2{,}047$.
