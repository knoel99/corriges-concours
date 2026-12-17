# Mines-Ponts MPI — Maths 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1755da8ef57ece3f3f120a94e34aa7fe2563c070#diff-a98dc9ade5cba45c34970a7831d4ae59aa11e6955205b0e1928dfb1beee18e03) |

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts, filière MPI, session 2023 : durée 4 h, **calculatrice et tout dispositif électronique interdits**, 5 pages, 22 questions. Le sujet s'intitule « Fonction de Wallis » : on fixe $I=\ ]-1,+\infty[$ et on définit
$$
\begin{aligned}
\sigma(x)&=\sum_{k=1}^{+\infty}\frac{x^{k}}{k^{2}},\\
f(x)&=\int_{0}^{\pi/2}(\sin t)^{x}\,dt.
\end{aligned}
$$

**Découpage et notions mobilisées** — cinq parties qui construisent progressivement l'étude de $f$ :

- **Partie 1 — Calcul de $\sigma(1)$ (Q1–Q3)** : séries de fonctions, convergence normale, intégration par parties, noyau de Dirichlet, lemme de Riemann-Lebesgue ; but : $\sigma(1)=\pi^{2}/6$.
- **Partie 2 — Équivalents (Q4–Q8)** : domaine d'une intégrale généralisée, équation fonctionnelle obtenue par intégration par parties, dérivation sous le signe somme, monotonie et convexité, équivalents en $-1$ et $+\infty$, allure graphique.
- **Partie 3 — Développement en série entière (Q9–Q12)** : intégrales $D_{n}=\int_{0}^{\pi/2}(\ln\sin t)^{n}dt$, changement de variable $u=-\ln\sin t$, équivalent $D_{n}\sim(-1)^{n}n!$, puis analyticité de $f$ sur $]-1,1[$.
- **Partie 4 — Convergence de suite de fonctions (Q13–Q16)** : étude de $\Psi(x)=\ln(a^{2}\cos^{2}x+b^{2}\sin^{2}x)$ (série de Fourier de $\Psi'$), intégrale de $\Psi^{2}$, suite $\Psi_{n}$ et calcul de $f''(0)$.
- **Partie 5 — Convexité logarithmique (Q17–Q22)** : définition d'une fonction ln-convexe, Cauchy-Schwarz, identité de translation de $\tilde f=\ln f(2\cdot)$, inégalité des trois cordes, unicité de $f$, généralisation à un paramètre $T$, impossibilité sur $\mathbb R$.

**Difficulté et gestion du temps** : 4 h pour 22 questions, soit environ 10 minutes par question en moyenne, mais les parties ne sont pas d'égale difficulté : les Q1, Q4, Q9, Q13, Q17, Q18 sont des vérifications directes qui rapportent vite ; les questions charnières sont Q3 ($\sigma(1)$), Q7 (équivalent en $+\infty$), Q11 (équivalent de $D_{n}$), Q16 ($f''(0)$) et Q20 (unicité). **Questions abordables à ne pas laisser passer** : Q1, Q2 (identités de calcul), Q4–Q6, Q9–Q10, Q13–Q15, Q17–Q19, Q22. Garder du temps pour Q16 et Q20, qui demandent un enchaînement.

**Conseil de méthode** — Citer explicitement le numéro de la question invoquée. Par exemple, Q2 sert à Q3, Q7 à Q8, Q11 à Q12, Q15 à Q16 et Q17–Q19 à Q20.

## Partie 1 — Calcul de σ(1)

Cette partie établit la valeur $\sigma(1)=\pi^{2}/6$ sans utiliser la théorie des séries de Fourier générales : on « fabrique » les coefficients $1/n^{2}$ avec un polynôme en $t$ (Q2), puis on somme les cosinus avec le noyau de Dirichlet et on conclut par le lemme de Riemann-Lebesgue (Q3). **Rappel de cours** : La convergence normale d'une série de fonctions continues sur un segment assure la continuité de sa somme et permet d'intégrer terme à terme. On utilise aussi la règle de d'Alembert pour le rayon d'une série entière. Le cas du lemme de Riemann-Lebesgue utile ici sera démontré en Q3.

### Q1
> [!INDICATION]
> Quel est le rayon de convergence de $\sum x^{k}/k^{2}$ ? Que se passe-t-il aux deux bornes $x=\pm1$ ?

> [!INDICATION]
> Pour la continuité sur tout le domaine, penser à une majoration uniforme en $x$ : que vaut $|x^{k}/k^{2}|$ pour $x\in[-1,1]$ ?

#### Solution
Avec $a_k=1/k^2$ pour $k\ge1$, on a
$$\left|\frac{a_{k+1}}{a_k}\right|=\frac{k^2}{(k+1)^2}\longrightarrow1.$$
La règle de d'Alembert donne donc $R=1$. En $x=1$, la série $\sum 1/k^{2}$ converge ; en $x=-1$, la série $\sum(-1)^{k}/k^{2}$ converge absolument. Donc
$$\boxed{D_{\sigma}=[-1,1]}$$
Pour $x\in[-1,1]$, $|x^{k}/k^{2}|\le 1/k^{2}$ et $\sum_{k\ge1}1/k^{2}<+\infty$ : convergence **normale** sur $[-1,1]$. Chaque terme étant continu, la somme $\sigma$ est continue sur $[-1,1]$.

> [!METHODE]
> Pour une série de fonctions continues, chercher une majoration indépendante de $x$ par le terme général d'une série convergente. La convergence normale garantit alors la continuité de la somme.

### Q2
> [!INDICATION]
> On cherche un polynôme du second degré $P(t)=\alpha t^{2}+\beta t$ dont les intégrales $\int_{0}^{\pi}P(t)\cos(nt)dt$ valent $1/n^{2}$. Calculer d'abord $\int_{0}^{\pi}t\cos(nt)dt$ et $\int_{0}^{\pi}t^{2}\cos(nt)dt$ par intégrations par parties.

> [!INDICATION]
> Après avoir trouvé $\alpha,\beta$, vérifier l'identité sur la somme des cosinus : utiliser la somme géométrique $\sum_{k=-n}^{n}e^{ikt}$.

#### Solution
Pour $n\ge1$, deux intégrations par parties donnent
$$
\begin{aligned}
\int_{0}^{\pi}t\cos(nt)\,dt&=\frac{(-1)^{n}-1}{n^{2}},\\
\int_{0}^{\pi}t^{2}\cos(nt)\,dt&=\frac{2\pi(-1)^{n}}{n^{2}}.
\end{aligned}
$$
On veut $\alpha\cdot\frac{2\pi(-1)^{n}}{n^{2}}+\beta\cdot\frac{(-1)^{n}-1}{n^{2}}=\frac{1}{n^{2}}$ pour tout $n\ge1$, soit $(-1)^{n}(2\pi\alpha+\beta)-\beta=1$. En identifiant selon la parité de $n$ : $2\pi\alpha=1$ et $-2\beta=2$, d'où
$$\boxed{(\alpha,\beta)=\left(\frac{1}{2\pi},-1\right)}$$
(l'identité est pour $n\ge1$ ; $n=0$ est exclu car $1/n^{2}$ n'est pas défini).
Pour $t\in\ ]0,\pi]$, la somme géométrique $\sum_{k=-n}^{n}e^{ikt}=e^{-int}\frac{1-e^{i(2n+1)t}}{1-e^{it}}=\frac{\sin((n+\frac12)t)}{\sin(t/2)}$ donne, en prenant la partie réelle,
$$\boxed{\sum_{k=1}^{n}\cos(kt)=\frac{\sin((2n+1)t/2)}{2\sin(t/2)}-\frac12}$$

> [!PIEGE]
> Ne pas oublier que la formule de la somme des cosinus n'est valable que pour $t\notin 2\pi\mathbb Z$ (dénominateur $\sin(t/2)$) ; ici $t\in\ ]0,\pi]$, donc pas de problème, mais le prolongement par continuité en $t=0$ vaut $n$.

### Q3
> [!INDICATION]
> Pour le lemme de Riemann-Lebesgue $C^{1}$ : intégrer par parties pour faire apparaître un facteur $1/x$. Majorer grossièrement.

> [!INDICATION]
> Pour $\sigma(1)$ : écrire la somme partielle $\sum_{n=1}^N1/n^{2}$ comme une intégrale grâce à Q2, faire apparaître la somme des cosinus de Q2, puis passer à la limite. Le terme oscillant sera tué par Riemann-Lebesgue : vérifier que la fonction $\varphi(t)=\frac{t^{2}/(2\pi)-t}{2\sin(t/2)}$ se prolonge en $C^{1}$ en $0$. Calculer séparément l'intégrale non oscillante.

#### Solution
Soit $\varphi\in C^{1}([0,\pi])$. Pour $x>0$, une intégration par parties donne
$$\int_{0}^{\pi}\varphi(t)\sin(xt)\,dt=\Big[-\frac{\varphi(t)\cos(xt)}{x}\Big]_{0}^{\pi}+\frac1x\int_{0}^{\pi}\varphi'(t)\cos(xt)\,dt,$$
d'où $\left|\int_{0}^{\pi}\varphi(t)\sin(xt)dt\right|\le\frac{|\varphi(0)|+|\varphi(\pi)|+\int_{0}^{\pi}|\varphi'|}{x}\to0$ : c'est le lemme de Riemann-Lebesgue.
Pour $\sigma(1)$, avec Q2 :
$$\sum_{n=1}^{N}\frac{1}{n^{2}}=\int_{0}^{\pi}\Big(\frac{t^{2}}{2\pi}-t\Big)\Big(\frac{\sin((2N+1)t/2)}{2\sin(t/2)}-\frac12\Big)dt.$$
Pour $t\in\ ]0,\pi]$, posons
$$
\begin{aligned}
\varphi(t)&=\frac{t^{2}/(2\pi)-t}{2\sin(t/2)}\\
&=\frac{t/(2\pi)-1}{2\sin(t/2)/t}.
\end{aligned}
$$
Le dénominateur de la dernière fraction se prolonge en $0$ par la valeur $1$ et est de classe $C^1$ grâce à la série entière
$$\frac{2\sin(t/2)}{t}=\sum_{k=0}^{+\infty}\frac{(-1)^k(t/2)^{2k}}{(2k+1)!}.$$
Il ne s'annule pas sur $[0,\pi]$. Ainsi, en posant $\varphi(0)=-1$, on obtient une fonction de classe $C^1$ sur ce segment.
Le lemme de Riemann-Lebesgue avec $x=(2N+1)/2\to+\infty$ montre que l'intégrale du terme oscillant tend vers zéro. Il reste
$$
\begin{aligned}
-\frac12\int_{0}^{\pi}\Big(\frac{t^{2}}{2\pi}-t\Big)dt&=-\frac12\Big(\frac{\pi^{2}}{6}-\frac{\pi^{2}}{2}\Big)\\
&=\frac{\pi^{2}}{6}.
\end{aligned}
$$
$$\boxed{\sigma(1)=\frac{\pi^{2}}{6}}$$

> [!METHODE]
> Pour calculer $\zeta(2)$, on choisit un polynôme $P$ tel que $\int_0^\pi P(t)\cos(nt)\,dt=1/n^2$. On somme ensuite les cosinus et le lemme de Riemann-Lebesgue élimine le terme oscillant à la limite.

#### Compléments de cours — Partie 1

**Convergence normale.** Si $u_{n}$ est bornée sur $E$ et $\sum\sup_{E}|u_{n}|$ converge, alors $\sum u_{n}$ converge normalement sur $E$ : la somme est continue si les $u_{n}$ le sont, et on peut intégrer terme à terme sur un segment.

**Rayon d'une série entière.** Si les coefficients sont non nuls à partir d'un certain rang et si $|a_n/a_{n+1}|$ admet une limite, la règle de d'Alembert donne $R=\lim |a_n/a_{n+1}|$. Ici $a_k=1/k^2$, donc $R=1$. Il faut étudier séparément $x=\pm R$.

**Lemme de Riemann-Lebesgue.** Pour $\varphi\in C^1([a,b])$, l'intégration par parties de Q3 donne $\int_a^b\varphi(t)\sin(xt)\,dt=O(1/|x|)$ quand $|x|\to+\infty$.

**Noyau de Dirichlet.** Pour $t\notin 2\pi\mathbb Z$, $\sum_{k=-n}^{n}e^{ikt}=\frac{\sin((n+1/2)t)}{\sin(t/2)}$, d'où $\sum_{k=1}^{n}\cos(kt)=\frac{\sin((2n+1)t/2)}{2\sin(t/2)}-\frac12$.

## Partie 2 — Équivalents

Cette partie fait le lien entre l'intégrale de Wallis $f(x)=\int_{0}^{\pi/2}(\sin t)^{x}dt$ et l'équation fonctionnelle qui, avec la ln-convexité et la valeur en zéro, la caractérise en Q20.

**Rappel de cours** : une intégrale généralisée $\int_{0}h$ converge si $h$ est intégrable au voisinage de $0$ ; comparaison avec $t^{x}$ (intégrable en $0$ ssi $x>-1$) ;
théorème de dérivation sous le signe somme (domination locale des dérivées partielles) ; une fonction $C^{2}$ est convexe ssi $f''\ge0$.

### Q4
> [!INDICATION]
> Comparer $(\sin t)^x$ à $t^x$ au voisinage de $0$. Pour quels exposants cette puissance est-elle intégrable en $0$ ?

> [!INDICATION]
> Pour l'équation fonctionnelle : écrire $\sin^{x+2}t=\sin^{x}t(1-\cos^{2}t)$, puis intégrer par parties $\int\sin^{x}t\cos^{2}t\,dt$ en dérivant $\cos t$ et primitivant $\sin^{x}t\cos t$.

#### Solution
Au voisinage de $0$, $(\sin t)^{x}\sim t^{x}$, et $\int_{0}t^{x}dt$ converge ssi $x>-1$.
Pour $x\le-1$, comme $\sin t\le t$ et $u\mapsto u^{x}$ est décroissante ($x<0$), $(\sin t)^{x}\ge t^{x}$, non intégrable.
Donc $D_{f}=I=\ ]-1,+\infty[$.
Pour $x\in I$ :
$$f(x+2)=\int_{0}^{\pi/2}\sin^{x}t\,dt-\int_{0}^{\pi/2}\sin^{x}t\cos^{2}t\,dt.$$
L'IPP avec $u=\cos t$, $dv=\sin^{x}t\cos t\,dt$ (donc $v=\frac{\sin^{x+1}t}{x+1}$) donne
$$
\begin{aligned}
\int_{0}^{\pi/2}\sin^{x}t\cos^{2}t\,dt&=\Big[\frac{\sin^{x+1}t\cos t}{x+1}\Big]_{0}^{\pi/2}+\frac{1}{x+1}f(x+2)\\
&=\frac{f(x+2)}{x+1}.
\end{aligned}
$$
D'où $f(x+2)\big(1+\frac{1}{x+1}\big)=f(x)$, soit
$$\boxed{(x+1)f(x)=(x+2)f(x+2)\qquad(x\in I)}\tag{1}$$

> [!METHODE]
> Équation fonctionnelle intégrale classique : écrire $\sin^{x+2}=\sin^{x}-\sin^{x}\cos^{2}$, puis IPP pour « remonter » la puissance de $\sin$. Le bord $[\sin^{x+1}\cos/(x+1)]$ est nul aux deux bornes, c'est ce qui fait marcher le calcul.

### Q5
> [!INDICATION]
> Justifier la classe $C^{2}$ (en fait $C^{\infty}$) par le théorème de dérivation sous le signe somme : quelles sont les dérivées partielles de $(\sin t)^{x}$ par rapport à $x$ ? Dominer $|\ln\sin t|^{k}(\sin t)^{x}$ sur chaque segment $[a,b]\subset I$.

> [!INDICATION]
> Signe de $f'$ et $f''$ : $\ln\sin t$ est strictement négatif sur $\ ]0,\pi/2[$. Pour la décroissance, on peut aussi comparer directement $(\sin t)^{x}$ et $(\sin t)^{y}$.

#### Solution
$\frac{\partial^{k}}{\partial x^{k}}(\sin t)^{x}=(\ln\sin t)^{k}(\sin t)^{x}$. Sur $[a,b]\subset I$ ($a>-1$), pour $t\in\ ]0,\pi/2]$,
$$|\ln(\sin t)|^{k}(\sin t)^{x}\le C_{k}(\sin t)^{(a-1)/2},$$
car $|\ln u|^{k}u^{(a+1)/2}$ est borné sur $\ ]0,1]$ et $(\sin t)^{x-(a+1)/2}\le(\sin t)^{(a-1)/2}$ ; or $(\sin t)^{(a-1)/2}$ est intégrable puisque $(a-1)/2>-1$. Le théorème de dérivation sous l'intégrale donne alors $f\in C^{\infty}(I)$ et
$$f^{(k)}(x)=\int_{0}^{\pi/2}(\ln\sin t)^{k}(\sin t)^{x}\,dt.$$
Alors $f'(x)<0$ (intégrande $<0$ sur $\ ]0,\pi/2[$) : $f$ est strictement décroissante ; $f''(x)>0$ : $f$ est strictement convexe.
En particulier $f$ est $C^{2}$, décroissante et convexe sur $I$.

> [!PIEGE]
> Ne pas oublier de justifier la domination *locale* (sur chaque $[a,b]$, pas sur $I$ tout entier : en $-1$ il n'y a pas de domination intégrable uniforme).

### Q6
> [!INDICATION]
> Comparer $f(x)$ à $\int_{0}^{\pi/2}t^{x}dt=\frac{(\pi/2)^{x+1}}{x+1}$. Montrer que la différence $\int[(\sin t)^{x}-t^{x}]dt$ reste bornée quand $x\to-1^{+}$.
> Pour cela, écrire $(\sin t)^{x}-t^{x}=t^{x}[((\sin t)/t)^{x}-1]$, utiliser que $u\mapsto u^{x}$ est lipschitzienne uniformément en $x\in\ ]-1,0]$ sur $[2/\pi,1]$ et que $\sin t/t-1=O(t^{2})$.

#### Solution
$$f(x)=\frac{(\pi/2)^{x+1}}{x+1}+\int_{0}^{\pi/2}\big[(\sin t)^{x}-t^{x}\big]dt.$$
Pour $-1<x\le0$ et $0<t\le\pi/2$, on a
$$(\sin t)^x-t^x=t^x\left[\left(\frac{\sin t}{t}\right)^x-1\right].$$
Par concavité du sinus, $\sin t/t\in[2/\pi,1]$. Sur ce segment, $|xu^{x-1}|\le(\pi/2)^2$ uniformément en $x$. L'inégalité des accroissements finis et la majoration $0\le1-\sin t/t\le t^2/6$ issue de la formule de Taylor à l'ordre deux donnent
$$|(\sin t)^x-t^x|\le C t^{x+2}\le C\frac{\pi}{2}\,t,$$
car $t^{x+1}\le\max(1,t)$. Par convergence dominée, le reste tend donc, quand $x\to-1^+$, vers la constante finie
$$\int_0^{\pi/2}\left(\frac{1}{\sin t}-\frac{1}{t}\right)dt.$$
Comme $(\pi/2)^{x+1}\to1$, on obtient
$$\boxed{f(x)\sim\frac{1}{x+1}\quad(x\to-1^{+})}$$

### Q7
> [!INDICATION]
> Pour les entiers : la relation de récurrence de Wallis $f(n+2)=\frac{n+1}{n+2}f(n)$ s'obtient comme en Q4. Étudier la suite $u_{n}=f(n)f(n+1)$.

> [!INDICATION]
> Pour l'équivalent en $+\infty$, comparer $f(n)$ à $f(n+1)$ en utilisant la décroissance et (1) au rang $n-1$.

> [!INDICATION]
> Passer de $f(n)$ à $f(x)$ en encadrant $x$ par deux entiers consécutifs.

#### Solution
Comme en Q4, $f(n+2)=\frac{n+1}{n+2}f(n)$. Avec $u_{n}=f(n)f(n+1)$ : $u_{n+1}=\frac{n+1}{n+2}u_{n}$, $u_{0}=f(0)f(1)=\frac{\pi}{2}$, donc $u_{n}=\frac{\pi}{2}\prod_{k=0}^{n-1}\frac{k+1}{k+2}=\frac{\pi}{2(n+1)}$ :
$$\boxed{f(n)f(n+1)=\frac{\pi}{2(n+1)}}$$
$f$ décroissante donne $f(n)\ge f(n+1)$ ; pour $n\ge1$, (1) en $n-1$ donne $f(n)\le f(n-1)=\frac{n+1}{n}f(n+1)$.
Donc $1\le\frac{f(n)}{f(n+1)}\le\frac{n+1}{n}\to1$, d'où $f(n)^{2}=u_{n}\cdot\frac{f(n)}{f(n+1)}\sim\frac{\pi}{2n}$, soit $f(n)\sim\sqrt{\pi/(2n)}$.
Pour $x\to+\infty$, $n=\lfloor x\rfloor$ : $f(n+1)\le f(x)\le f(n)$ et les deux bornes valent $\sim\sqrt{\pi/(2x)}$ :
$$\boxed{f(x)\sim\sqrt{\frac{\pi}{2x}}\quad(x\to+\infty)}$$

> [!METHODE]
> Pour un équivalent de fonction définie par une intégrale décroissante : utiliser la formule exacte sur les entiers (Wallis) + l'encadrement par les valeurs entières voisines. C'est plus efficace qu'une comparaison directe.

### Q8
> [!INDICATION]
> Rassembler les résultats sur le domaine, les asymptotes (Q6 et Q7), la monotonie et la convexité (Q5). Placer les points d'abscisses $0$, $1$ et $2$.

#### Solution
Allure de $f$ sur $\ ]-1,+\infty[$

- asymptote verticale $x=-1$ ($f(x)\sim\frac{1}{x+1}$, $f'(x)\sim-\frac{1}{(x+1)^{2}}$) ;
- courbe strictement décroissante et strictement convexe, passant par $(0,\pi/2)$, $(1,1)$, $(2,\pi/4)$ ;
- asymptote horizontale $y=0$ en $+\infty$ ($f(x)\sim\sqrt{\pi/(2x)}$, $f'(x)\to0^{-}$).

En dérivant (1) et en utilisant la continuité de $f$ et $f'$ en $1$, on obtient
$$(x+1)^2 f'(x)=-f(x+2)+(x+1)(x+2)f'(x+2)\xrightarrow[x\to-1^+]{}-1.$$
En $+\infty$, $f'$ est croissante et négative. Sa limite est nulle, car une limite strictement négative entraînerait $f(x)\to-\infty$ par le théorème des accroissements finis.

```text
     ┊     ↑ f(x)
     ┊ ↑   │
   3 ┊ ·   ┤
     ┊  ·  │
     ┊  ·  │
     ┊  ·  │
     ┊   · │
   2 ┊   · ┤
     ┊    ·│
 π/2 ┊     ●
     ┊     │·
     ┊     │ ╲··
   1 ┊     ┤    ·●··
 π/4 ┊     ┤        ···●····
     ┊     │                ··················
     ┊     │                                  ···············…
     ┊     │
─────┼─────┼─────┬─────┬─────┬─────┬─────┬─────┬─────┬─────┬──→ x
    −1     0     1     2     3     4     5     6     7     8
```

> [!PIEGE]
> Le graphe d'une fonction strictement convexe est **au-dessous de ses cordes** entre leurs extrémités. Comme $f$ est strictement positive et décroît vers $0$, la courbe se rapproche de l'axe des abscisses sans le toucher.

#### Compléments de cours — Partie 2

**Intégrale généralisée en 0.** $\int_{0}h$ converge si $h$ est intégrable au voisinage de $0$ ; critère de comparaison : si $h\sim Ct^{\alpha}$ en $0$, convergence ssi $\alpha>-1$.

**Dérivation sous le signe intégrale.** Supposons $F(\cdot,t)$ de classe $C^k$ et les $\partial_x^j F(x,\cdot)$ continues par morceaux pour $0\le j\le k$.
Si, sur chaque segment de valeurs de $x$, ces fonctions (ordre zéro compris) sont majorées en valeur absolue par des fonctions intégrables en $t$, alors $x\mapsto\int F(x,t)\,dt$ est de classe $C^k$ et on dérive sous l'intégrale.

**Convexité.** Sur un intervalle, une fonction dérivable est convexe si et seulement si sa dérivée est croissante. Si $f\in C^{2}$, cela équivaut à $f''\ge0$. Ici $f''>0$ : convexité *stricte*.

**Équation fonctionnelle.** (1) relie les valeurs en $x$ et $x+2$ ; elle sert à télescoper (Q7, Q18) et à prolonger l'égalité de deux fonctions de $[0,+\infty[$ à $]-1,0[$ (Q20).

## Partie 3 — Développement en série entière

On veut développer $f$ en série entière : on écrit $(\sin t)^{x}=e^{x\ln\sin t}$ et on échange somme et intégrale. Les coefficients font apparaître les intégrales $D_{n}=\int_{0}^{\pi/2}(\ln\sin t)^{n}dt$, dont l'équivalent obtenu en Q11 permet de justifier l'intégration terme à terme en Q12.

### Q9
> [!INDICATION]
> En $0$, on a $\ln\sin t\sim\ln t$. Comparer $|\ln t|^n$ à $t^{-\alpha}$ pour $0<\alpha<1$. Le point $t=\pi/2$ ne pose pas de problème.

> [!INDICATION]
> Pour $D_{1}=\int\ln\cos$ : changement de variable $u=\pi/2-t$.

#### Solution
En $0$, $|\ln\sin t|^{n}\sim|\ln t|^{n}=o(t^{-1/2})$, intégrable. Sur $[\varepsilon,\pi/2]$, l'intégrande est continu.
Donc $D_{n}$ converge pour tout $n\in\mathbb N$ (et $D_{0}=\pi/2$). Par $u=\pi/2-t$ :
$$\boxed{D_{1}=\int_{0}^{\pi/2}\ln(\cos u)\,du}$$

### Q10
> [!INDICATION]
> $f'(0)=D_{1}$ d'après Q5. Pour calculer $D_{1}$, écrire $2D_{1}=\int\ln(\sin t\cos t)dt=\int\ln(\sin 2t/2)dt$ et utiliser la symétrie de $\sin$ sur $[0,\pi]$.

> [!INDICATION]
> Pour $f'(1)$ : poser $u=\cos t$, il reste $\int_{0}^{1}\frac12\ln(1-u^{2})du$, que l'on calcule avec $\int\ln(1\pm u)du$.

#### Solution
$f'(x)=\int_{0}^{\pi/2}\ln(\sin t)(\sin t)^{x}dt$, donc $f'(0)=D_{1}$. Avec Q9 :
$$
\begin{aligned}
2D_{1}&=\int_{0}^{\pi/2}\ln\frac{\sin2t}{2}\,dt\\
&=\frac12\int_{0}^{\pi}\ln\sin u\,du-\frac{\pi}{2}\ln2\\
&=D_{1}-\frac{\pi}{2}\ln2,
\end{aligned}
$$
car $\int_{0}^{\pi}\ln\sin u\,du=2\int_{0}^{\pi/2}\ln\sin u\,du=2D_{1}$. Donc
$$\boxed{f'(0)=-\frac{\pi}{2}\ln2}$$
Pour $f'(1)$, avec $u=\cos t$ :
$$
\begin{aligned}
f'(1)&=\int_{0}^{1}\ln\sqrt{1-u^{2}}\,du\\
&=\frac12\int_{0}^{1}\ln(1-u)du+\frac12\int_{0}^{1}\ln(1+u)du\\
&=\frac12(-1)+\frac12(2\ln2-1),
\end{aligned}
$$
$$\boxed{f'(1)=\ln2-1}$$

### Q11
> [!INDICATION]
> Changement de variable qui élimine le logarithme : poser $u=-\ln(\sin t)$. Exprimer $dt$ en fonction de $du$ (faire intervenir $\cos t=\sqrt{1-e^{-2u}}$).

> [!INDICATION]
> Pour l'équivalent de $I_{n}=\int_{0}^{+\infty}\frac{u^{n}}{\sqrt{e^{2u}-1}}du$ : écrire $\frac{1}{\sqrt{e^{2u}-1}}=e^{-u}(1-e^{-2u})^{-1/2}$, couper en $]0,\sqrt n]$ et $[\sqrt n,+\infty[$. Sur le second, $(1-e^{-2u})^{-1/2}\to1$ uniformément ; comparer à $\int_0^{+\infty} u^{n}e^{-u}\,du$, à calculer par récurrence.

#### Solution
Avec $u=-\ln\sin t$ : $\sin t=e^{-u}$, $dt=-\frac{du}{\sqrt{e^{2u}-1}}$, et $t:0\to\pi/2$ correspond à $u:+\infty\to0$. Pour $n\ge1$ :
$$D_{n}=(-1)^{n}\int_{0}^{+\infty}\frac{u^{n}}{\sqrt{e^{2u}-1}}\,du,$$
$$\boxed{(-1)^{n}D_{n}=I_{n}:=\int_{0}^{+\infty}\frac{u^{n}}{\sqrt{e^{2u}-1}}\,du}$$
Pour comparer $I_n$ à une factorielle, posons $J_n=\int_0^{+\infty}u^ne^{-u}\,du$. Ces intégrales convergent par croissance comparée. Une intégration par parties donne $J_n=nJ_{n-1}$ pour $n\ge1$, et $J_0=1$, donc $J_n=n!$.

Pour $u>0$, les inégalités $2u\le e^{2u}-1\le e^{2u}$ donnent
$$u^ne^{-u}\le\frac{u^n}{\sqrt{e^{2u}-1}}\le\frac{u^{n-1/2}}{\sqrt2}.$$
Les contributions de $]0,\sqrt n]$ à $I_n$ et à $J_n$ sont donc majorées par
$$\frac{(\sqrt n)^{n+1/2}}{\sqrt2\,(n+1/2)}=o(n!),$$
car, par la formule de Stirling, le quotient de ce majorant par $n!$ est en $O\big((e/\sqrt n)^n\big)$.

Pour $u\ge\sqrt n$, le rapport des intégrandes vérifie
$$1\le(1-e^{-2u})^{-1/2}\le(1-e^{-2\sqrt n})^{-1/2}\longrightarrow1.$$
L'intégrale sur $[\sqrt n,+\infty[$ qui complète $J_n$ est équivalente à $n!$. Par encadrement, celle qui complète $I_n$ lui est équivalente. Ainsi
$$\boxed{D_{n}\sim(-1)^{n}n!\quad(n\to+\infty)}$$

> [!METHODE]
> Le facteur $(1-e^{-2u})^{-1/2}$ tend vers $1$ en $+\infty$. La coupure en $\sqrt n$ permet de contrôler uniformément ce facteur sur la seconde partie et de prouver que la première est négligeable devant $n!$.

### Q12
> [!INDICATION]
> Développer $e^{x\ln\sin t}$ en série entière. Pour justifier l'intégration terme à terme, calculer les intégrales des valeurs absolues des termes à l'aide des $D_n$, puis utiliser Q11.

#### Solution
Pour $|x|<1$ et $0<t\le\pi/2$, la série de l'exponentielle donne
$$(\sin t)^x=\sum_{n=0}^{+\infty}\frac{x^n(\ln\sin t)^n}{n!}.$$
Ses termes sont intégrables par Q9. Comme $\ln\sin t\le0$, on a
$$
\begin{aligned}
\sum_{n=0}^{+\infty}\int_0^{\pi/2}\frac{|x|^n|\ln\sin t|^n}{n!}\,dt
&=\sum_{n=0}^{+\infty}\frac{|D_n|}{n!}|x|^n\\
&<+\infty,
\end{aligned}
$$
par comparaison à une série géométrique, puisque $|D_n|/n!\to1$ d'après Q11. La somme est continue sur $]0,\pi/2]$. Le théorème d'intégration terme à terme donne donc
$$\boxed{f(x)=\sum_{n=0}^{+\infty}\frac{D_{n}}{n!}x^{n}}$$
Pour $|x|\ge1$, le terme général ne tend pas vers zéro puisque $|D_n|/n!\to1$. Le rayon de convergence vaut donc exactement $1$, et $f$ est développable en série entière sur $]-1,1[$, avec $a_n=D_n/n!$.

#### Compléments de cours — Partie 3

**Séries entières.** Sur l'intervalle ouvert de convergence $]-R,R[$ d'une série entière, on peut intégrer et dériver terme à terme. Ici $R=1$ car $|a_n|\to1$.

**Intégration terme à terme.** Si une série de fonctions continues par morceaux et intégrables converge simplement sur un intervalle, si sa somme y est continue par morceaux et si $\sum_n\int |u_n|<+\infty$, alors $\int\sum_n u_n=\sum_n\int u_n$. C'est le critère utilisé en Q12.

**Intégrales de la forme $\int_{0}^{\pi/2}\ln^{n}(\sin t)\,dt$.** Avec $u=-\ln\sin t$, le facteur $(-1)^n$ provient de $(\ln\sin t)^n=(-u)^n$.
Ainsi $D_n=(-1)^n I_n$ pour $n\ge1$, avec $I_n\sim n!$.

## Partie 4 — Convergence de suite de fonctions

Cette partie calcule $f''(0)$ par un détour : on introduit $\Psi(x)=\ln(a^{2}\cos^{2}x+b^{2}\sin^{2}x)$, dont la dérivée admet un développement en série de Fourier explicite (Q13–Q14), ce qui permet de calculer $\int\Psi^{2}$ (Q15) ; une suite bien choisie $\Psi_{n}$ (Q16) fait alors apparaître $D_{2}=f''(0)$ et $\sigma(1)$.

**Rappel de cours** : série géométrique complexe $\sum_{k\ge1}r^{k}e^{ik\theta}=\frac{re^{i\theta}}{1-re^{i\theta}}$ pour $|r|<1$ ; pour $k,j\ge1$, relations d'orthogonalité $\int_{0}^{\pi}\cos(2kx)\cos(2jx)dx=\frac{\pi}{2}\delta_{kj}$ ; convergence simple d'une suite de fonctions.

### Q13
> [!INDICATION]
> Minorer l'argument du logarithme par une constante strictement positive. Après dérivation, mettre le dénominateur sous la forme $\frac{a^2+b^2}{2}(1+q\cos 2x)$.

> [!INDICATION]
> Calculer la partie imaginaire de la somme géométrique de raison $\rho e^{2ix}$. Quel lien y a-t-il entre $\rho=\frac{b-a}{b+a}$ et $q=\frac{a^2-b^2}{a^2+b^2}$ ?

#### Solution
$\Psi\in C^{\infty}(\mathbb R)$ car $a^{2}\cos^{2}x+b^{2}\sin^{2}x\ge\min(a^{2},b^{2})>0$. On a
$$
\begin{aligned}
q&=\frac{a^2-b^2}{a^2+b^2},\\
\Psi'(x)&=\frac{(b^2-a^2)\sin 2x}{a^2\cos^2x+b^2\sin^2x}\\
&=\frac{-2q\sin 2x}{1+q\cos 2x}.
\end{aligned}
$$
Avec $\rho=\frac{b-a}{b+a}$ (donc $|\rho|<1$ si $a\ne b$, et $\rho=0$ si $a=b$), on a $\frac{-2\rho}{1+\rho^{2}}=q$. La partie imaginaire de la série géométrique donne
$$
\begin{aligned}
4\sum_{k=1}^{+\infty}\rho^{k}\sin(2kx)&=\frac{4\rho\sin2x}{1-2\rho\cos2x+\rho^{2}}\\
&=\frac{-2q\sin2x}{1+q\cos2x}\\
&=\Psi'(x),
\end{aligned}
$$
avec convergence normale sur $\mathbb R$ car $\sum|\rho|^{k}<+\infty$ :
$$\boxed{\Psi'(x)=4\sum_{k=1}^{+\infty}\rho^{k}\sin(2kx)}$$

### Q14
> [!INDICATION]
> Intégrer terme à terme la série de Q13 entre $0$ et $x$ (convergence normale). Faire apparaître $\sum\rho^{k}/k=-\ln(1-\rho)$ et $\Psi(0)=2\ln a$. Simplifier $a/(1-\rho)$.

#### Solution
La convergence normale établie en Q13 permet d'intégrer terme à terme de $0$ à $x$. On obtient
$$
\begin{aligned}
\Psi(x)&=\Psi(0)+4\sum_{k\ge1}\rho^{k}\int_{0}^{x}\sin(2kt)dt\\
&=2\ln a+2\sum_{k\ge1}\frac{\rho^{k}}{k}(1-\cos2kx).
\end{aligned}
$$
Comme $\sum_{k\ge1}\frac{\rho^{k}}{k}=-\ln(1-\rho)$ et $1-\rho=\frac{2a}{a+b}$ :
$$\boxed{\Psi(x)=2\ln\frac{a+b}{2}-2\sum_{k=1}^{+\infty}\frac{\rho^{k}\cos(2kx)}{k}}$$

> [!PIEGE]
> La constante d'intégration se retrouve en $x=0$ : $\Psi(0)=\ln a^{2}=2\ln a$, et la formule doit redonner $2\ln a$ en $x=0$ — c'est le contrôle $\sum\rho^{k}/k=-\ln(1-\rho)$.

### Q15
> [!INDICATION]
> Travailler d'abord sur les sommes partielles de Q14. Quels produits de cosinus ont une intégrale non nulle sur $[0,\pi]$ ? Justifier ensuite le passage à la limite.

#### Solution
Soit $S_N$ la somme de Q14 arrêtée à l'indice $N$, terme constant compris.
Comme $\sum_{k\ge1}|\rho|^k/k$ converge, $S_N$ converge uniformément vers $\Psi$ sur $[0,\pi]$.
Les $S_N$ sont donc uniformément bornées, et $S_N^2-\Psi^2=(S_N-\Psi)(S_N+\Psi)$ tend uniformément vers zéro.

Pour $k,j\ge1$, on a $\int_0^\pi\cos(2kx)\,dx=0$. En écrivant $2\cos A\cos B=\cos(A-B)+\cos(A+B)$, on obtient
$$\int_0^\pi\cos(2kx)\cos(2jx)\,dx=\frac{\pi}{2}\delta_{k,j}.$$
En développant le carré de la somme finie, il vient
$$\int_0^\pi S_N(x)^2\,dx=4\pi\ln^2\frac{a+b}{2}+2\pi\sum_{k=1}^N\frac{\rho^{2k}}{k^2}.$$
Par convergence uniforme des carrés, on peut passer à la limite dans l'intégrale. On obtient
$$\boxed{\int_{0}^{\pi}\Psi(x)^{2}\,dx=4\pi\ln^{2}\frac{a+b}{2}+2\pi\,\sigma(\rho^{2})}$$

> [!METHODE]
> L'orthogonalité élimine les produits croisés. Le carré du terme constant est pondéré par $\pi$ et celui de chaque coefficient de cosinus par $\pi/2$.

### Q16
> [!INDICATION]
> Avec $a_{n}=\frac{1}{n+1}$, $b_{n}=\frac{n}{n+1}$ : calculer $\rho_{n}$ et $\frac{a_{n}+b_{n}}{2}$.
> Pour la convergence simple, distinguer $t\in\ ]0,\pi[$ (où $\sin t>0$) du point $t=\pi$.

> [!INDICATION]
> Pour calculer $f''(0)$, utiliser la symétrie par rapport à $\pi/2$. Sur $]0,\pi/2]$, minorer $\sin t$ par $2t/\pi$ pour dominer $\Psi_n^2$. Comparer ensuite la limite de l'intégrale avec celle donnée par Q15, Q1 et Q3.

#### Solution
$\rho_{n}=\frac{n-1}{n+1}\to1$, $\frac{a_{n}+b_{n}}{2}=\frac12$. Pour $t\in\ ]0,\pi[$, $a_{n}^{2}\cos^{2}t+b_{n}^{2}\sin^{2}t\to\sin^{2}t>0$, donc $\Psi_{n}(t)\to2\ln\sin t$.

En revanche,
$$\Psi_n(\pi)=2\ln a_n=-2\ln(n+1)\longrightarrow-\infty.$$
**L'énoncé est donc faux en $\pi$.** La suite ne converge pas simplement à valeurs réelles sur $]0,\pi]$. Pour la suite, on retient la convergence simple sur $]0,\pi[$ vers $t\mapsto 2\ln(\sin t)$, ce qui suffit pour les intégrales impropres.
D'après Q5, $f''(0)=D_2$. Pour $0<t\le\pi/2$, on a $b_n\ge1/2$ et $\sin t\ge2t/\pi$. Ainsi
$$\frac{t^2}{\pi^2}\le a_n^2\cos^2t+b_n^2\sin^2t\le1,$$
d'où $0\le\Psi_n(t)^2\le4\ln^2(\pi/t)$. Ce majorant indépendant de $n$ est intégrable sur $]0,\pi/2]$ par la comparaison de Q9. Comme $\Psi_n(\pi-t)=\Psi_n(t)$, la convergence dominée donne
$$
\begin{aligned}
\int_0^\pi\Psi_n(t)^2\,dt
&=2\int_0^{\pi/2}\Psi_n(t)^2\,dt\\
&\xrightarrow[n\to+\infty]{}8\int_0^{\pi/2}\ln^2(\sin t)\,dt\\
&=8D_2.
\end{aligned}
$$
En appliquant Q15 au couple $(a_n,b_n)$, on obtient
$$
\begin{aligned}
\int_0^\pi\Psi_n(x)^2\,dx
&=4\pi(\ln 2)^2+2\pi\sigma(\rho_n^2)\\
&\xrightarrow[n\to+\infty]{}4\pi(\ln 2)^2+2\pi\sigma(1)\\
&=4\pi(\ln 2)^2+\frac{\pi^3}{3},
\end{aligned}
$$
par continuité de $\sigma$ en $1$ (Q1) et d'après Q3. En identifiant les deux limites, il vient
$$\boxed{f''(0)=D_{2}=\frac{\pi^{3}}{24}+\frac{\pi}{2}(\ln2)^{2}}$$

> [!PIEGE]
> Vérifier la domination du **carré** de $\Psi_n$. Le majorant peut être non borné près de $0$, pourvu qu'il soit intégrable et indépendant de $n$.

#### Compléments de cours — Partie 4

**Série de Fourier d'une dérivée « logarithmique ».** Pour $\Psi(x)=\ln(a^{2}\cos^{2}x+b^{2}\sin^{2}x)$, la dérivée se met sous la forme $\frac{-2q\sin2x}{1+q\cos2x}$, et le choix $\rho=\frac{b-a}{b+a}$ satisfait $q=\frac{-2\rho}{1+\rho^{2}}$, ce qui développe $\Psi'$ en $4\sum_{k\ge1}\rho^{k}\sin(2kx)$ via la série géométrique complexe. Intégrer ensuite terme à terme.

**Orthogonalité sur $[0,\pi]$.** Pour $k,j\ge1$, on a $\int_{0}^{\pi}\cos(2kx)\cos(2jx)\,dx=\frac{\pi}{2}\delta_{kj}$ et $\int_{0}^{\pi}\cos(2kx)\,dx=0$. Le calcul sur des sommes finies s'étend ici à la série grâce à la convergence uniforme.

**Convergence simple et passage à la limite.** En Q16, la symétrie ramène l'intégrale à $]0,\pi/2]$. Sur cet intervalle, la convergence simple de $\Psi_n^2$ et la domination par une fonction intégrable permettent de passer à la limite.

## Partie 5 — Convexité logarithmique

Dernière partie : on caractérise $f$ parmi toutes les fonctions vérifiant (1).

**Rappel de cours** : $h$ est ln-convexe si $h>0$ et $\ln h$ convexe.
Pour $h$ strictement positive de classe $C^{2}$, la convexité de $\ln h$ équivaut à $h h''-(h')^{2}\ge0$ par calcul de $(\ln h)''$.
L'inégalité des trois cordes pour une fonction convexe $g$ et $u<v<w$ : $\frac{g(v)-g(u)}{v-u}\le\frac{g(w)-g(u)}{w-u}\le\frac{g(w)-g(v)}{w-v}$.

### Q17
> [!INDICATION]
> Pour étudier la convexité de $\ln f$, exprimer sa dérivée seconde à l'aide de $f$, $f'$ et $f''$. Dans les intégrales de Q5, partager le facteur $(\sin t)^x$ en deux facteurs égaux pour appliquer Cauchy-Schwarz.

#### Solution
Pour $x\in I$, l'intégrande $(\sin t)^x$ est strictement positif sur $]0,\pi/2]$, donc $f(x)>0$. Posons
$$
\begin{aligned}
u(t)&=(\sin t)^{x/2},\\
v(t)&=u(t)\ln(\sin t).
\end{aligned}
$$
D'après Q5, sur $]0,\pi/2]$, on a
$$
\begin{aligned}
\int_0^{\pi/2}u^2\,dt&=f(x),\\
\int_0^{\pi/2}uv\,dt&=f'(x),\\
\int_0^{\pi/2}v^2\,dt&=f''(x).
\end{aligned}
$$
En appliquant Cauchy-Schwarz sur $[\varepsilon,\pi/2]$ puis en faisant tendre $\varepsilon$ vers $0$, on obtient
$$f'(x)^2\le f(x)f''(x).$$
Ainsi
$$(\ln f)''(x)=\frac{f(x)f''(x)-f'(x)^2}{f(x)^2}\ge0.$$
Donc $\ln f$ est convexe et **$f$ est ln-convexe sur $I$**.

> [!METHODE]
> La même preuve s'applique à $h(x)=\int_J e^{xL(t)}\,dt$ sur tout intervalle où l'intégrale est finie, strictement positive et deux fois dérivable sous le signe intégrale. Les deux facteurs à utiliser sont $e^{xL(t)/2}$ et $L(t)e^{xL(t)/2}$.

### Q18
> [!INDICATION]
> Appliquer (1) en $t=2x+2k$ pour $k=0,\dots,p-1$, faire le produit télescopique, passer au logarithme. Vérifier que $f>0$ rend le log licite.

#### Solution
(1) en $t=2x+2k$ : $\frac{f(2x+2k+2)}{f(2x+2k)}=\frac{2x+2k+1}{2x+2k+2}$. Produit pour $k=0,\dots,p-1$, puis logarithme :
$$\boxed{\tilde f(x+p)=\tilde f(x)+\sum_{k=0}^{p-1}\ln\frac{2x+2k+1}{2x+2k+2}}$$

### Q19
> [!INDICATION]
> $\tilde f$ est convexe (composée de $\ln f$ convexe avec l'affine $x\mapsto2x$).
> Appliquer l'inégalité des trois cordes avec les triplets $(n-1,n,n+x)$ puis $(n,n+x,n+p)$ si $x<p$. Que devient la seconde inégalité si $x=p$ ?

> [!INDICATION]
> Pour la limite, exprimer les deux termes extrêmes de l'encadrement à l'aide de Q18. Garder $p$ fixé et appliquer le théorème des gendarmes.

#### Solution
$\tilde f$ convexe sur $\mathbb R_{+}$. Trois cordes avec $n-1<n<n+x$ : $\tilde f(n)-\tilde f(n-1)\le\frac{\tilde f(n+x)-\tilde f(n)}{x}$ ; avec $n<n+x<n+p$ : $\frac{\tilde f(n+x)-\tilde f(n)}{x}\le\frac{\tilde f(n+p)-\tilde f(n)}{p}$.
Si $x=p$, la seconde inégalité est une égalité. D'où l'encadrement annoncé.
D'après Q18, $\tilde f(n)-\tilde f(n-1)=\ln\frac{2n-1}{2n}\to0$ et $\tilde f(n+p)-\tilde f(n)=\sum_{k=0}^{p-1}\ln\frac{2n+2k+1}{2n+2k+2}\to0$ (à $p$ fixé). Par encadrement, $\frac{\tilde f(n+x)-\tilde f(n)}{x}\to0$, donc
$$\boxed{\tilde f(n+x)-\tilde f(n)\to0\quad(n\to+\infty)}$$

### Q20
> [!INDICATION]
> Soit $g$ une autre solution. Poser $\tilde g(x)=\ln g(2x)$ et $\varphi=\tilde g-\tilde f$. Montrer que $\varphi$ est 1-périodique (les deux fonctions satisfont la même identité de translation) et que $\tilde g(n)=\tilde f(n)$ sur les entiers (même valeur en $0$, même identité de translation).

> [!INDICATION]
> Pour chaque $x>0$ fixé, écrire $\varphi(x)=\varphi(n+x)$ et faire tendre $n$ vers $+\infty$ en utilisant Q19 pour les deux fonctions. Comment traiter ensuite $t\in\ ]-1,0[$ ?

#### Solution
Soit $g:I\to\mathbb R$ ln-convexe vérifiant (1) avec $g(0)=\pi/2$.
Alors $g>0$, $\tilde g=\ln g(2\cdot)$ est convexe sur $\mathbb R_{+}$, satisfait l'identité de Q18 et $\tilde g(0)=\tilde f(0)$, donc $\tilde g(n)=\tilde f(n)$ pour tout $n\in\mathbb N$.
La limite de Q19 vaut aussi pour $\tilde g$ (même démonstration). Alors $\varphi=\tilde g-\tilde f$ est 1-périodique et
$$
\begin{aligned}
\varphi(x)&=\varphi(n+x)\\
&=\big[\tilde g(n+x)-\tilde g(n)\big]-\big[\tilde f(n+x)-\tilde f(n)\big]\\
&\xrightarrow[n\to+\infty]{}0.
\end{aligned}
$$
Donc $\varphi\equiv0$ : $g=f$ sur $[0,+\infty[$.
Pour $t\in\ ]-1,0[$, (1) donne $g(t)=\frac{t+2}{t+1}g(t+2)=\frac{t+2}{t+1}f(t+2)=f(t)$.
Ainsi $g=f$ sur $I$, et comme $f$ satisfait les trois conditions :
**$f$ est l'unique application de $I$ dans $\mathbb R$, ln-convexe, vérifiant $(1)$ et $f(0)=\frac{\pi}{2}$.**

> [!METHODE]
> Pour conclure par périodicité, on établit $\varphi(x+n)\to0$ pour **chaque** $x$ fixé. La seule égalité aux entiers serait insuffisante, comme le montre la fonction $x\mapsto\sin(2\pi x)$.

### Q21
> [!INDICATION]
> Poser $t=Ts$. Sur quel intervalle la fonction $s\mapsto g(Ts)$ est-elle définie ? Quelle équation vérifie-t-elle ?

> [!INDICATION]
> Multiplier cette fonction par une constante positive pour retrouver la condition en zéro de Q20. Penser à vérifier la réciproque.

#### Solution
Soit $T>0$ et soit $g$ une solution ln-convexe sur $]-T,+\infty[$. Comme $g(0)>0$, on peut poser
$$H(s)=\frac{\pi}{2g(0)}\,g(Ts)\qquad(s\in I).$$
Alors $H(0)=\pi/2$ et $\ln H$ est convexe sur $I$, car c'est la somme de $s\mapsto\ln g(Ts)$ et d'une constante.
En prenant $t=Ts$ dans l'équation de $g$ et en divisant par $T$, on obtient après normalisation
$$(s+1)H(s)=(s+2)H(s+2)\qquad(s\in I).$$
Par Q20, $H=f$ sur tout $I$. En revenant à $t=Ts$, on trouve donc
$$\boxed{g(t)=c\,f\!\left(\frac{t}{T}\right)}$$
avec $c=g(0)/f(0)=2g(0)/\pi>0$.

Réciproquement, pour $c>0$, le logarithme de $t\mapsto c\,f(t/T)$ est convexe sur $]-T,+\infty[$ par Q17.
L'équation (1) appliquée en $t/T$, puis multipliée par $cT$, donne l'équation demandée.
**Les solutions sont exactement les $g(t)=c\,f(t/T)$ avec $c>0$.**

### Q22
> [!INDICATION]
> Tester l'équation fonctionnelle en une valeur particulière de $t$ : laquelle annule le coefficient de gauche ?

#### Solution
**Non.** Si $h:\mathbb R\to\mathbb R$ convenait, l'équation en $t=-T$ donnerait $0\cdot h(-T)=T\,h(T)$, donc $h(T)=0$ — impossible car une fonction ln-convexe est à valeurs dans $\mathbb R_{+}^{*}$.
$$\boxed{\text{Il n'existe pas de telle }h.}$$

> [!PIEGE]
> L'obstruction vient du domaine : sur $\ ]-T,+\infty[$, le point $-T$ est exclu, donc le coefficient $t+T$ ne s'y annule jamais ; sur $\mathbb R$, il s'annule en $-T$ et force une valeur nulle.

#### Compléments de cours — Partie 5

**ln-convexité.** Une fonction $h$ de classe $C^2$ est ln-convexe si et seulement si $h>0$ et $hh''-(h')^2\ge0$. Pour les intégrales de Q17, la seconde condition résulte de l'inégalité de Cauchy-Schwarz.

**Inégalité des trois cordes.** Pour $g$ convexe et $u<v<w$ : $\frac{g(v)-g(u)}{v-u}\le\frac{g(w)-g(u)}{w-u}\le\frac{g(w)-g(v)}{w-v}$. Elle exprime que les taux d'accroissement d'une fonction convexe sont croissants.

**Équations fonctionnelles de translation.** Si $u(x+1)-u(x)=v(x+1)-v(x)$ pour tout $x\ge0$, alors $u-v$ est 1-périodique sur $\mathbb R_+$.
Si, pour tout $x\ge0$, $u(x+n)-v(x+n)$ tend vers zéro quand $n$ tend vers l'infini dans $\mathbb N$, alors $u=v$.

## Bilan

**Méthodes à retenir** :

- **Séries de fonctions** : convergence normale (continuité de $\sigma$, Q1 ; intégration terme à terme, Q13–Q14) ; rayon d'une série entière par la règle de d'Alembert (Q1) ou par comparaison (Q12), intégration terme à terme par sommabilité des intégrales des valeurs absolues (Q12).
- **Calcul de $\zeta(2)$ « élémentaire »** (Q2–Q3) : polynôme dont les intégrales contre $\cos(nt)$ sur $[0,\pi]$ valent $1/n^{2}$, noyau de Dirichlet, Riemann-Lebesgue $C^{1}$ (démontré par IPP).
- **Intégrales dépendant d'un paramètre** : domaine par comparaison en $0$ (Q4), équation fonctionnelle par IPP (Q4), dérivées sous le signe somme avec domination locale (Q5), équivalent en $-1^{+}$ par comparaison à $t^{x}$ (Q6).
- **Wallis** (Q7) : récurrence $f(n+2)=\frac{n+1}{n+2}f(n)$, produit $f(n)f(n+1)$, encadrement $f(n+1)\le f(x)\le f(n)$ pour passer au réel.
- **Changement de variable $u=-\ln\sin t$** (Q11) et comparaison avec l'intégrale de $u^{n}e^{-u}$ : $D_{n}\sim(-1)^{n}n!$, ce qui justifie le DSE de $f$ sur $]-1,1[$ (Q12).
- **Série de Fourier de $\Psi'$** (Q13–Q14) via la série géométrique complexe et le choix $\rho=\frac{b-a}{b+a}$ ; orthogonalité des cosinus pour $\int\Psi^{2}$ (Q15) ; suite $\Psi_{n}$ et passage à la limite contrôlé (Q16) donnant $f''(0)=\frac{\pi^{3}}{24}+\frac{\pi}{2}(\ln2)^{2}$.
- **ln-convexité** : Cauchy-Schwarz (Q17) ; identité de translation (Q18) ; trois cordes (Q19) ; unicité par périodicité de la différence (Q20) ; généralisation par changement d'échelle (Q21) ; obstruction sur $\mathbb R$ entier (Q22).

**Pré-requis à revoir** : convergence normale et séries entières ; théorème de dérivation sous le signe somme ; intégrales généralisées et changements de variable ; convexité (caractérisation, inégalité des trois cordes) ; Cauchy-Schwarz intégral ; séries géométriques et linéarisation des produits de cosinus.

**Questions classiques transposables à d'autres sujets** : Q3 (Riemann-Lebesgue + $\zeta(2)$), Q4 (équation fonctionnelle d'une intégrale à paramètre), Q7 (Wallis et équivalents par encadrement), Q11 (équivalent de $|D_n|$ par découpage de l'intégrale), Q12 (DSE d'une intégrale à paramètre), Q13–Q15 (développement en série de Fourier d'un logarithme trigonométrique), Q16 (limite de suite de fonctions et moment $D_{2}$), Q17 (Cauchy-Schwarz et ln-convexité des intégrales de Laplace), Q20 (unicité par périodicité).

**Valeurs numériques de référence à vérifier dans vos calculs** : $\sigma(1)=\pi^{2}/6\approx1{,}645$ ;
$f(0)=\pi/2$, $f(1)=1$, $f(2)=\pi/4$ ;
$f'(0)=-\frac{\pi}{2}\ln2\approx-1{,}089$ ;
$f'(1)=\ln2-1\approx-0{,}307$ ;
$f''(0)=\frac{\pi^{3}}{24}+\frac{\pi}{2}(\ln2)^{2}\approx2{,}047$.
