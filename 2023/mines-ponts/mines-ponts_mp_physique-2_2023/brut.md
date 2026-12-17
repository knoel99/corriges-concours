# Mines-Ponts MP — Physique 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2d2b0dc4b6cfe530530f8216fbce5c24e029b9c7#diff-abfa7f1a1b6b251f6f25aa1aaf52902e5a26a3b9ec3e9870ef1e1baae34483a6) |

## Présentation du sujet

L’épreuve « Déformations élastiques » comporte 29 questions en trois parties, pour 3 heures sans calculatrice. La première partie étudie la loi de Hooke, des masses couplées et une tige en rotation. La deuxième relie le module d’élasticité à l’énergie de confinement d’un électron. La troisième déduit les fluctuations de position d’un ressort de la loi de Boltzmann.

On note $\sigma=1/k$ la souplesse d’un ressort et $\lambda_i\geq 0$ le coefficient de frottement visqueux de la masse $m_i$.

## Partie I — Ressorts et loi de Hooke

### I.A — Mouvements d’un ressort

### Q1
#### Solution

Puisque $\overrightarrow{OM}=\ell\vec u$ et que $\vec u$ est unitaire, $\vec u\cdot\mathrm d\overrightarrow{OM}=\mathrm d\ell$. La force du sujet est $\vec T=-T\vec u$, avec $T=k(\ell-\ell_0)$. Elle fournit le travail élémentaire
$$
\begin{aligned}
\delta W&=-T\,\mathrm d\ell\\
&=-\mathrm d\!\left[\frac{k}{2}(\ell-\ell_0)^2\right].
\end{aligned}
$$

La force est donc conservative. En prenant l’énergie potentielle nulle à vide et en utilisant $\ell-\ell_0=\sigma T$, on obtient
$$\boxed{E_p(T,\sigma)=\frac{\sigma T^2}{2}}$$

### Q2
#### Solution

Avec $M$ à droite de $P$, l’allongement algébrique est $e=x_1-x_2-\ell_0$. Les forces élastiques sur les deux masses sont opposées. Le poids et la réaction normale de l’axe ont une projection nulle sur $(Ox)$. Dans le référentiel galiléen $(R)$, la projection du principe fondamental de la dynamique donne
$$\boxed{m_1\ddot x_1=-ke-\lambda_1\dot x_1}$$
$$\boxed{m_2\ddot x_2=+ke-\lambda_2\dot x_2}$$

### Q3
#### Solution

Pour $\mu\neq 0$, les termes constants et les termes en $e^{\mu t}$ s’identifient séparément. Les premiers donnent :
$$\boxed{x_{01}-x_{02}=\ell_0}$$

Les $x_{0i}$ décrivent une configuration d’équilibre. Seule la distance est fixée, puisque le système est invariant par translation. Si $\mu=0$, les $a_i$ sont eux-mêmes des décalages constants : c’est la distance entre les positions totales qui doit valoir $\ell_0$. On peut toujours choisir les $x_{0i}$ à l’équilibre, convention retenue ci-après.

### Q4
#### Solution

Posons $D_i=m_i\mu^2+\lambda_i\mu+k$. Les amplitudes vérifient
$$
\begin{pmatrix}
D_1&-k\\
-k&D_2
\end{pmatrix}
\begin{pmatrix}a_1\\a_2\end{pmatrix}
=\begin{pmatrix}0\\0\end{pmatrix}.
$$

Pour une solution non nulle, le déterminant doit s’annuler :
$$\boxed{(m_1\mu^2+\lambda_1\mu+k)(m_2\mu^2+\lambda_2\mu+k)-k^2=0}$$

Ce polynôme est de degré quatre et son terme constant est nul.

### Q5
#### Solution

Pour deux masses égales sans frottement, l’équation devient $m\mu^2(m\mu^2+2k)=0$. Il existe deux modes physiquement distincts :

- **Translation sans déformation** : $\mu=0$ est racine double et $a_2/a_1=1$. L’exponentielle constante donne un déplacement commun statique. L’addition des équations de Q2 donne $\ddot x_1+\ddot x_2=0$. Dans ce mode, les deux masses peuvent donc aussi avoir une même vitesse constante, le ressort gardant sa longueur à vide.
- **Oscillation interne** : $\mu=\pm\mathrm j\sqrt{2k/m}$ et $a_2/a_1=-1$. Les deux racines conjuguées décrivent le même mode réel : les masses oscillent en opposition de phase, avec la même amplitude, autour d’un centre de masse fixe dans ce mode.

### I.B — Association de ressorts

### Q6
#### Solution

Orientons l’axe de $P$ vers $M$. Les tensions algébriques sont
$$T_1=k_1(x_A-x_P-\ell_{01}),$$
$$T_2=k_2(x_M-x_A-\ell_{02}).$$

Sur $A$, les deux ressorts exercent respectivement $-T_1\vec e_x$ et $+T_2\vec e_x$. Aux extrémités gauche et droite, ils exercent respectivement $+T_1\vec e_x$ et $-T_2\vec e_x$.

Le point $A$ étant de masse négligeable, $T_1=T_2=T$. En additionnant les longueurs :
$$x_M-x_P=\ell_{01}+\ell_{02}+(\sigma_1+\sigma_2)T.$$

C’est la loi d’un ressort de caractéristiques
$$\boxed{\sigma=\sigma_1+\sigma_2}$$
$$\boxed{\ell_0=\ell_{01}+\ell_{02}}$$

### Q7
#### Solution

Deux traverses communes aux extrémités imposent la même variation de longueur aux deux ressorts :

```text
      ┌──[ k1 ]──┐
P ────┤          ├──── M
      └──[ k2 ]──┘
```

Les tractions s’ajoutent. Pour une variation $\mathrm d\ell$, on a $\mathrm dT=(k_1+k_2)\,\mathrm d\ell$, donc
$$\boxed{k_{\mathrm{eq}}=k_1+k_2}$$

### Q8
#### Solution

Pour un conducteur homogène de conductivité $\sigma_{\mathrm{el}}$, la conductance est $G=\sigma_{\mathrm{el}} s/L$ et la résistance est $R=L/(\sigma_{\mathrm{el}} s)$. **La raideur est l’analogue de la conductance, la souplesse celui de la résistance.** Les lois d’association sont les mêmes.

Comme $E=kL/s$, le module d’élasticité a la dimension d’une force par unité de surface :
$$\boxed{[E]=\mathsf M\,\mathsf L^{-1}\mathsf T^{-2}}$$

Son unité SI est le pascal.

### I.C — Tensions dans une tige élastique

### Q9
#### Solution

La masse linéique dans l’état au repos vaut $M/L$. Ainsi,
$$\boxed{\mathrm dM=\frac{M}{L}\,\mathrm dr}$$

La relation (1) appliquée à la tranche de longueur initiale $\mathrm dr$ donne une raideur $Es/\mathrm dr$, soit une souplesse
$$\boxed{\mathrm d\sigma=\frac{\mathrm dr}{Es}}$$

### Q10
#### Solution

L’allongement de la tranche est la différence des déplacements de ses faces, soit $\xi'(r)\,\mathrm dr$ au premier ordre en $\mathrm dr$. En divisant cet allongement par sa souplesse, on obtient
$$\boxed{T(r)=Es\,\xi'(r)}$$

La force exercée sur la partie intérieure est $T(r)\vec e_r$, orientée vers l’extérieur pour une tige en traction.

### Q11
#### Solution

La tranche est immobile dans le référentiel tournant à vitesse angulaire constante. La force d’inertie de Coriolis est nulle. La résultante radiale des forces de contact est $T(r+\mathrm dr)-T(r)$. En y ajoutant la force centrifuge, dirigée vers l’extérieur, le bilan donne au premier ordre en $\mathrm dr$
$$T'(r)\,\mathrm dr+\frac{M}{L}\,\mathrm dr\,\omega_0^2\big[r+\xi(r)\big]=0.$$

Posons
$$\boxed{\chi=\frac{M\omega_0^2}{EsL}}$$

Avec le rayon déformé, le bilan donne $\xi''=-\chi(r+\xi)$. Pour une faible déformation relative, $|\xi'|\ll1$. Comme $\xi(0)=0$, on en déduit $|\xi(r)|\ll r$ pour $r>0$. On obtient alors l’équation demandée en évaluant la force centrifuge au rayon non déformé :
$$\boxed{\xi''(r)\simeq-\chi r}$$

### Q12
#### Solution

L’attache est fixe, donc $\xi(0)=0$. L’extrémité libre n’est soumise à aucune traction, donc $T(L)=0$, soit $\xi'(L)=0$. Dans l’approximation précédente, une première intégration donne $\xi'(r)=\chi(L^2-r^2)/2$, puis
$$\boxed{\xi(r)=\frac{\chi}{6}\big(3L^2r-r^3\big)}$$

La tension maximale est à l’attache :
$$\boxed{T(0)=\frac{M\omega_0^2L}{2}}$$

C’est la résultante des forces centrifuges évaluées sur la tige non déformée : elle correspond à la masse totale placée au rayon moyen $L/2$. À cet ordre, pour $M$ et $L$ fixés, elle ne dépend pas de la raideur.

## Partie II — Module d’élasticité des solides déformables

### II.A — Estimation en ordre de grandeur

### Q13
#### Solution

La constante de Planck a pour dimension $\mathsf M\mathsf L^2\mathsf T^{-1}$. Dans le produit $m_e^\alpha h^\beta a^\gamma$, les exposants de masse, de longueur et de temps sont respectivement $\alpha+\beta$, $2\beta+\gamma$ et $-\beta$.

En les identifiant à $1$, $-1$ et $-2$, on trouve
$$\boxed{(\alpha,\beta,\gamma)=(-1,2,-5)}$$
$$\boxed{E=C\frac{h^2}{m_ea^5}}$$

### Q14
#### Solution

Une maille métallique a une dimension de **quelques angströms**, l’angström valant $10^{-10}\,\mathrm m$. Avec les constantes de l’énoncé,
$$E\simeq 5\times10^{13}\,C\left(\frac{10^{-10}\,\mathrm m}{a}\right)^5\,\mathrm{Pa}.$$

Pour une taille représentative $a\sim3\times10^{-10}\,\mathrm m$ et $C\sim1$, on obtient $E\sim2\times10^{11}\,\mathrm{Pa}$, soit **de l’ordre de $10^{11}\,\mathrm{Pa}$**. Prendre simplement $a=10^{-10}\,\mathrm m$ donnerait environ $5\times10^{13}\,\mathrm{Pa}$ : l’estimation dépend fortement de la taille retenue.

### II.B — Modèle quantique du puits infini 3D

### Q15
#### Solution

$\Psi(\vec r,t)$ est une **amplitude de probabilité de présence**. La probabilité de trouver la particule dans le volume $\mathrm d^3r$ autour de $\vec r$ est $|\Psi(\vec r,t)|^2\,\mathrm d^3r$. La normalisation sur l’espace donne
$$\int |\Psi(\vec r,t)|^2\,\mathrm d^3r=1,$$
d’où
$$\boxed{[\Psi]=\mathsf L^{-3/2}}$$

### Q16
#### Solution

En substituant $\Psi=\phi W$ dans l’équation de Schrödinger puis en divisant par $\phi W$, on sépare une fonction du temps et une fonction de la position. Leur valeur commune est l’énergie $\mathcal E$. Il vient $\mathrm j\hbar\dot W=\mathcal E W$, soit
$$\boxed{W(t)=W(0)\exp(-\mathrm j\mathcal E t/\hbar)}$$

Il s’agit d’un **état stationnaire** : la densité de probabilité est indépendante du temps.

### Q17
#### Solution

À l’intérieur, le potentiel est constant. Pour $\phi=\prod_i F_i(x_i)$, avec $(x_1,x_2,x_3)=(x,y,z)$, la somme des $F_i''/F_i$ est constante. Chaque terme dépendant d’une coordonnée distincte, il est constant, ce qui donne $F_i''=c_iF_i$.

Les parois imposent $F_i(0)=F_i(a_i)=0$. Pour $c_i=0$, ces deux conditions annulent la solution affine. Pour $c_i>0$, elles annulent aussi la solution, car la condition en zéro ne laisse qu’un multiple de $\sinh(\sqrt{c_i}x_i)$.

Ainsi $c_i<0$. La condition en zéro sélectionne un sinus et celle en $a_i$ impose un nombre d’onde $n_i\pi/a_i$, avec $n_i\in\mathbb N^*$ :
$$\boxed{F_i(x_i)=A_i\sin\!\left(\frac{n_i\pi x_i}{a_i}\right)}$$

La fonction d’onde est nulle à l’extérieur du puits.

### Q18
#### Solution

Le laplacien du produit des trois sinus multiplie celui-ci par $-\sum_i(n_i\pi/a_i)^2$. L’énergie vaut donc
$$\mathcal E_{\boldsymbol n}=U_0+\frac{h^2}{8m}\sum_{i=1}^3\frac{n_i^2}{a_i^2}.$$

Tous les termes sont minimisés pour $n_1=n_2=n_3=1$ :
$$\boxed{E_f=U_0+\frac{h^2}{8m}\left(\frac{1}{a_1^2}+\frac{1}{a_2^2}+\frac{1}{a_3^2}\right)}$$

### Q19
#### Solution

Posons $\varepsilon=\Delta a/a$, où $\Delta a>0$ est le raccourcissement. Comme $a_1=a(1-\varepsilon)$ et $a_1a_2a_3=a^3$, les dimensions latérales sont $a_2=a_3=a/\sqrt{1-\varepsilon}$. En retranchant l’énergie initiale du cube à l’énergie finale,
$$\boxed{\Delta E_1=\frac{h^2}{8ma^2}\left[(1-\varepsilon)^{-2}+2(1-\varepsilon)-3\right]}$$

### Q20
#### Solution

Dans le crochet précédent, le terme constant et le terme linéaire s’annulent. Il reste $3\varepsilon^2+o(\varepsilon^2)$. Ainsi, au premier ordre non nul,
$$\Delta E_1\simeq\frac{3h^2}{8ma^4}(\Delta a)^2.$$

L’identification à $K(\Delta a)^2/2$ donne la raideur élémentaire
$$\boxed{K=\frac{3h^2}{4ma^4}}$$

### II.C — Compression d’une tige

### Q21
#### Solution

Le rapport du volume initial de la tige à celui d’une maille donne
$$\boxed{N=\frac{Ls}{a^3}}$$

### Q22
#### Solution

Il y a $L/a$ mailles successives le long de la tige. Leurs raccourcissements égaux s’ajoutent pour donner $\Delta L$, donc
$$\boxed{\Delta a=a\frac{\Delta L}{L}}$$

### Q23
#### Solution

À raison d’un électron par maille, les $N$ variations d’énergie s’ajoutent. À l’ordre quadratique,
$$\boxed{\Delta E_t=N\frac{K}{2}(\Delta a)^2=\frac{Ks}{2aL}(\Delta L)^2}$$

Le travail élémentaire des forces de compression est $F\,\mathrm d(\Delta L)$, où $\Delta L$ est le rapprochement total des extrémités. En dérivant l’énergie par rapport à ce rapprochement, on obtient l’intensité
$$\boxed{F=\frac{Ks}{a}\frac{\Delta L}{L}}$$

La longueur initiale $L$ intervient aussi dans le résultat, car la compression locale est déterminée par le raccourcissement relatif $\Delta L/L$.

### Q24
#### Solution

La relation (1) impose $F=(Es/L)\Delta L$. Par comparaison avec Q23, $E=K/a$. Pour un électron :
$$\boxed{E=\frac{3h^2}{4m_ea^5}}$$

Le quotient $h^2/(m_ea^2)$ a la dimension d’une énergie. Sa division par $a^3$ donne celle d’une pression. La dépendance de Q13 est retrouvée, avec **$C=3/4$ dans ce modèle**.

## Partie III — L’expérience de Kappler

### Q25
#### Solution

Sur l’axe $(Oz)$ orienté vers le haut comme sur la figure 6, la longueur du ressort est $-z$. Le poids se projette en $-mg$ et la force de rappel en $-(z+\ell_0)/\sigma$. Leur somme s’annule pour
$$\boxed{z_0=-\ell_0-\sigma mg}$$

Le potentiel total est $(z+\ell_0)^2/(2\sigma)+mgz$ à une constante près. En prenant l’origine des énergies à l’équilibre et en posant $z'=z-z_0$, il reste
$$\boxed{E_p(z')=\frac{z'^2}{2\sigma}}$$

### Q26
#### Solution

La densité de Boltzmann est proportionnelle à $\exp[-E_p/(k_B\theta)]$, avec $\theta$ en kelvins. En écrivant l’exponentielle sous la forme $\exp[-\gamma(\theta)z'^2]$, on trouve
$$\boxed{\gamma(\theta)=\frac{1}{2\sigma k_B\theta}}$$

La normalisation de la gaussienne sur la droite donne
$$\zeta(\theta)=2\int_0^\infty e^{-\gamma(\theta)u^2}\,\mathrm du,$$
soit
$$\boxed{\zeta(\theta)=\sqrt{2\pi\sigma k_B\theta}}$$

### Q27
#### Solution

La densité est paire. Deux intervalles images l’un de l’autre par $z'\mapsto-z'$ ont la même probabilité, donc
$$\boxed{\langle z'\rangle=0}$$

### Q28
#### Solution

En notant $\gamma=\gamma(\theta)$ et en utilisant la seconde intégrale fournie,
$$
\begin{aligned}
\langle z'^2\rangle
&=\frac{2}{\zeta(\theta)}\int_0^\infty u^2 e^{-\gamma u^2}\,\mathrm du\\
&=\frac{1}{2\zeta(\theta)}\sqrt{\frac{\pi}{\gamma^3}}\\
&=\frac{1}{2\gamma}.
\end{aligned}
$$

Donc
$$\boxed{\langle z'^2\rangle=\sigma k_B\theta}$$

Il en résulte $\langle E_p\rangle=k_B\theta/2$, conformément à **l’équipartition pour un terme quadratique** de l’énergie.

### Q29
#### Solution

**Mouvement brownien :** on l’observe pour des particules colloïdales en suspension dans l’eau ou de fines particules de fumée dans l’air.

**Vérification de la loi de Boltzmann :** dans l’expérience de sédimentation de Jean Perrin, la concentration en grains d’une émulsion décroît exponentiellement avec l’altitude $h_z$. Pour une masse corrigée de la poussée d’Archimède $m_{\mathrm{eff}}>0$,
$$\frac{n(h_z)}{n(0)}=\exp\!\left(-\frac{m_{\mathrm{eff}}g h_z}{k_B\theta}\right).$$

Les mesures de vitesses par jets moléculaires, comme celles de Stern, testent également la distribution de Maxwell-Boltzmann, en tenant compte de la sélection des molécules par le jet.

## Bilan

La tension algébrique $T$ est la dérivée de l’énergie élastique par rapport à l’allongement. En dérivant de nouveau à l’équilibre, on obtient la raideur. Cette même idée donne le module $E$ à partir de l’énergie électronique de confinement. Réciproquement, une raideur connue permet de mesurer une énergie thermique : pour l’oscillateur de Kappler, $k\langle z'^2\rangle=k_B\theta$.
