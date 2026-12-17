# Mines-Ponts MP — Physique 2 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

« L’indice et le froid » comporte deux parties indépendantes de dix questions, à traiter en trois heures sans calculatrice. La première mesure la dépendance de l’indice de l’air envers la pression, puis l’explique par le mouvement des électrons liés. La seconde relie les états magnétiques d’un ion au refroidissement d’un sel paramagnétique. En Q18–Q20, une hypothèse sur l’enthalpie est incompatible avec les autres données : on distingue le calcul demandé de sa version thermodynamiquement cohérente.

## Partie I — Vérification de la loi de Gladstone-Dale

### Q1
#### Solution

À composition fixée, on assimile l’air à un gaz parfait de masse molaire $\mathcal M$. Sa masse volumique vaut $\rho=\mathcal M p/(RT)$, où $p$ est la pression absolue et $T$ la température absolue. La loi $n-1=K\rho$ donne donc, avec $a=K\mathcal M/R$,

$$\boxed{n-1=a\frac{p}{T}}$$

En soustrayant les expressions aux pressions $p$ et $p_0$, toutes deux à $T_0$, on obtient

$$\boxed{n-n_0=\frac{a}{T_0}(p-p_0)}$$

### Q2
#### Solution

```text
                           M2
                        ───────
                           ↕
S étendue → (Lécl) ─────── / ─────── │ M1
                           ↓
                         (Lproj)
                           ↓ f′
                          écran
```

La séparatrice est le trait oblique à $45^\circ$. La source est dans le plan focal objet de la lentille d’éclairage : chaque point éclaire les miroirs sous une inclinaison déterminée. L’écran est dans le plan focal image de la lentille de projection, où l’on observe les franges d’égale inclinaison, localisées à l’infini.

Les miroirs réels sont perpendiculaires. Le miroir $M_1$ et l’image $M'_2$ de $M_2$ par la séparatrice sont **parallèles**, distants de $d>0$ : c’est le réglage en lame d’air. Pour une inclinaison $\theta$ sur leur normale, le trajet supplémentaire $2d/\cos\theta$ doit être corrigé de $2d\tan\theta\sin\theta$ pour comparer les deux rayons sur le même front d’onde. En choisissant la différence de marche positive au centre,

$$\boxed{\delta(\theta)=2n_0d\cos\theta=\delta_0\cos\theta}$$

Du centre brillant au $k$-ième anneau brillant, l’ordre diminue de $k$. Ainsi $\delta_0-\delta(\theta_k)=k\lambda$. Avec $1-\cos\theta_k\simeq\theta_k^2/2$ et $R_k=f'\tan\theta_k$, il vient

$$\boxed{R_k\simeq f'\sqrt{\frac{2k\lambda}{\delta_0}}}$$

Le centre correspond à $k=0$ et le premier anneau à $k=1$.

### Q3
#### Solution

Sur l’axe, la lumière traverse deux fois la longueur $L$. En comptant positivement le chemin dans le bras de la cuve, l’excédent de différence de marche par rapport à la pression ambiante est

$$\boxed{\Delta\delta=2L(n-n_0)}$$

Cet excédent disparaît pendant la fuite. Une variation de différence de marche de $\lambda$ déplace une frange brillante sur la photodiode. Pour une surpression initiale $p-p_0$, le nombre de périodes d’interférence parcourues est donc, à la fraction de frange près lors du comptage,

$$\boxed{N=\frac{2La}{\lambda T_0}(p-p_0)}$$

### Q4
#### Solution

La droite théorique passe par l’origine. Le dernier point, éloigné de l’origine, fournit une estimation de sa pente $b$ :

$$b\simeq\frac{111}{2{,}5\times10^5}\ \mathrm{Pa^{-1}}$$

Avec $L=4\times10^{-2}\ \mathrm m$ et $\lambda=5{,}30\times10^{-7}\ \mathrm m$,

$$\boxed{a=\frac{\lambda T_0}{2L}\,b\simeq8{,}8\times10^{-7}\ \mathrm{K\,Pa^{-1}}}$$

Avec un outil numérique, on ajusterait tous les couples $(X_i,N_i)$, où $X_i=p_i-p_0$, par moindres carrés. La pente de la droite imposée à l’origine est $\sum_i X_iN_i/\sum_i X_i^2$ ; elle donne également $a\simeq8{,}8\times10^{-7}\ \mathrm{K\,Pa^{-1}}$. Un tracé des résidus et un ajustement à ordonnée à l’origine libre permettraient de contrôler le modèle.

### Q5
#### Solution

Le principe fondamental de la dynamique appliqué à l’électron donne

$$\boxed{\ddot{\vec r}+\Gamma\dot{\vec r}+\omega_0^2\vec r=-\frac{e}{m_e}\vec E}$$

Pour l’onde, $B/E\simeq n/c$. Le rapport des normes des forces magnétique et électrique est donc au plus $nv/c\ll1$ pour un électron non relativiste dans l’air.

Avec la convention $e^{i\omega t}$, posons $D(\omega)=\omega_0^2-\omega^2+i\Gamma\omega$. En régime forcé, $\underline{\vec v}=i\omega\underline{\vec r}$, d’où

$$\boxed{\underline{\vec v}=-\frac{e}{m_e}\frac{i\omega}{D(\omega)}\,\underline{\vec E}}$$

### Q6
#### Solution

Les noyaux, beaucoup plus massifs que les électrons, ont une réponse négligeable à la fréquence optique. Il y a deux électrons actifs par molécule ; leur densité de courant est donc $\underline{\vec j}=-2en^\ast\underline{\vec v}$. Ainsi $\underline{\vec j}=\gamma\underline{\vec E}$ avec

$$\boxed{\gamma(\omega)=\frac{\kappa n^\ast e^2}{m_e}\frac{i\omega}{\omega_0^2-\omega^2+i\Gamma\omega}}$$

Le facteur numérique est **$\kappa=2$**.

### Q7
#### Solution

Notons $C=\kappa n^\ast e^2/m_e$. Pour $\omega>0$,

$$\gamma=\frac{C}{\Gamma+i(\omega-\omega_0^2/\omega)}$$

Le module tend vers zéro aux deux extrémités du spectre et atteint son maximum quand la partie imaginaire du dénominateur s’annule, à $\omega=\omega_0$. Il s’agit d’un **passe-bande** et

$$\boxed{\gamma_0=\frac{C}{\Gamma}}$$

Avec $y=\omega/\omega_0$, la fonction normalisée et le facteur de qualité sont

$$\boxed{H(\omega)=\frac{1}{1+iQ(y-1/y)}}$$

$$\boxed{Q=\frac{\omega_0}{\Gamma}}$$

Le gain vaut $G=-10\log_{10}[1+Q^2(y-1/y)^2]$. Allure pour $Q=100$ :

```text
G (dB)
   0 |                    ●
 −20 |                    │
 −40 |                  ╱   ╲
 −60 |          ╱                     ╲
 −80 |╱                                       ╲
     +-----------------------------------------→ log10(ω/ω0)
      −2        −1        0         1         2
```

Les asymptotes ont pour pentes $+20$ puis $-20\ \mathrm{dB/décade}$ et se croisent à $-40\ \mathrm{dB}$. Le pic réel atteint $0\ \mathrm{dB}$ ; sa largeur à $-3\ \mathrm{dB}$ vaut $\omega_0/Q$.

### Q8
#### Solution

Dans le volume homogène, neutre et non magnétique, en comptant le mouvement des charges liées dans $\vec j$, les équations de Maxwell sont

$$\begin{aligned}
\nabla\cdot\vec E&=0,\\
\nabla\cdot\vec B&=0,\\
\nabla\times\vec E&=-\partial_t\vec B,\\
\nabla\times\vec B&=\mu_0\bigl(\vec j+\epsilon_0\partial_t\vec E\bigr).
\end{aligned}$$

En régime harmonique, le courant total dans Maxwell-Ampère s’écrit $i\omega\epsilon_0\epsilon_r\underline{\vec E}$, avec

$$\boxed{\epsilon_r(\omega)=1+\frac{\gamma}{i\omega\epsilon_0}
=1+\frac{\kappa n^\ast e^2}{m_e\epsilon_0 D(\omega)}}$$

Le rotationnel de Maxwell-Faraday, avec $\nabla\times(\nabla\times\vec E)=-\Delta\vec E$, donne alors, pour le champ complexe monochromatique,

$$\boxed{\Delta\underline{\vec E}=\mu_0\epsilon_0\epsilon_r\,\partial_t^2\underline{\vec E}}$$

### Q9
#### Solution

Avec $\Gamma=0$ et $\omega^2\ll\omega_0^2$, on peut remplacer $D$ par $\omega_0^2$ :

$$\boxed{\epsilon_r\simeq1+\frac{\kappa e^2 n^\ast}{m_e\epsilon_0\omega_0^2}}$$

Dans ce milieu non magnétique et sans absorption, **$n^2=\epsilon_r$**. Comme $n^2-1\ll1$, on développe la racine carrée au premier ordre. Avec $\kappa=2$,

$$\boxed{n\simeq1+\frac{e^2 n^\ast}{m_e\epsilon_0\omega_0^2}}$$

### Q10
#### Solution

La loi des gaz parfaits sous forme moléculaire est $p=n^\ast k_BT$. Il en résulte

$$n\simeq1+\frac{e^2}{m_e\epsilon_0 k_B\omega_0^2}\frac{p}{T}$$

On identifie le coefficient de Gladstone-Dale, puis on utilise la valeur de travail $a=1{,}0\times10^{-6}\ \mathrm{K\,Pa^{-1}}$ :

$$\boxed{a=\frac{e^2}{m_e\epsilon_0 k_B\omega_0^2}}$$

$$\boxed{\omega_0=\frac{e}{\sqrt{a m_e\epsilon_0 k_B}}\simeq1{,}5\times10^{16}\ \mathrm{rad\,s^{-1}}}$$

La fréquence propre correspondante, $2{,}4\times10^{15}\ \mathrm{Hz}$, est dans l’ultraviolet. À $530\ \mathrm{nm}$, $\omega/\omega_0\simeq0{,}24$ : le visible est en dessous de la résonance et le terme négligé est de l’ordre de quelques pour cent de $\omega_0^2$.

## Partie II — Refroidissement par désaimantation adiabatique

### Q11
#### Solution

Pour $\mu B\ne0$, le couple $\vec\mu\times\vec B$ s’annule si les deux vecteurs sont parallèles ou antiparallèles. L’énergie est $E_m(\theta)=-\mu B\cos\theta$ ; sa dérivée seconde vaut $\mu B\cos\theta$.

```text
Em
 +μB |                 ╭──●
     |              ╭──╯
   0 |           ╱
     |      ╭───╯
 −μB | ●────╯
     +---------------------→ θ
       0        π/2       π
```

**À $\theta=0$, l’énergie est minimale : l’équilibre est stable. À $\theta=\pi$, elle est maximale : l’équilibre est instable.**

### Q12
#### Solution

La vitesse étant tangentielle, $L=m_e r v$. La période vaut $\tau=2\pi r/v$. En orientant la surface selon $\vec L$, le courant algébrique de la charge négative est

$$I=-\frac{e}{\tau}=-\frac{ev}{2\pi r}$$

La surface de l’orbite vaut $\pi r^2$. Il vient donc

$$\boxed{\vec\mu=-\frac{e}{2m_e}\vec L}$$

Les moments sont colinéaires de sens opposés. Avec $L=p\hbar$, la norme est $\mu=p\mu_B$, où, en utilisant $\hbar=h/(2\pi)$ avant l’arrondi final,

$$\boxed{\mu_B=\frac{e\hbar}{2m_e}\simeq9\times10^{-24}\ \mathrm{J\,T^{-1}}}$$

### Q13
#### Solution

Le poids de Boltzmann d’un état est $\exp[-E_k/(k_BT)]$. Avec $E_k=-kg\mu_B B$, la proportion cherchée est

$$\boxed{P_k=\frac{\exp(kx)}{Z}}$$

Le paramètre sans dimension est **$x=g\mu_B B/(k_BT)$** et $Z$ impose $\sum_kP_k=1$.

### Q14
#### Solution

Les valeurs de $k$ sont séparées d’une unité, même si $m$ est demi-entier. En posant $k=-m+j$,

$$\begin{aligned}
Z&=\sum_{k=-m}^{m}e^{kx}\\
 &=e^{-mx}\sum_{j=0}^{2m}(e^x)^j\\
 &=e^{-mx}\frac{e^{(2m+1)x}-1}{e^x-1}\qquad(x\ne0).
\end{aligned}$$

En factorisant les exponentielles de demi-argument au numérateur et au dénominateur, on obtient

$$\boxed{Z=\frac{\sinh[(m+\tfrac12)x]}{\sinh(x/2)}}$$

À $x=0$, la somme donne directement **$Z=2m+1$**.

### Q15
#### Solution

La dérivée de $Z$ fait apparaître le facteur $k$ dans chaque terme. Ainsi

$$\langle\mu_z\rangle=g\mu_B\sum_k kP_k=g\mu_B\frac{d\ln Z}{dx}$$

Les autres composantes moyennes étant nulles, $\vec M=n^\ast\langle\mu_z\rangle\vec u_z$. En dérivant le logarithme du quotient de Q14 et en posant $M_\infty=n^\ast g\mu_B$, on trouve

$$\boxed{M=M_\infty\left[\left(m+\tfrac12\right)\coth\!\left((m+\tfrac12)x\right)-\tfrac12\coth(x/2)\right]}$$

Ici $\coth t=1/\tanh t$. Avec la normalisation du sujet, l’aimantation à saturation est $mM_\infty$.

### Q16
#### Solution

Au voisinage de zéro, $\coth t=1/t+t/3+O(t^3)$. Les deux termes en $1/x$ de Q15 se compensent. Comme $(m+1/2)^2-1/4=m(m+1)$,

$$\frac{M}{M_\infty}=\frac{m(m+1)}{3}x+O(x^3)$$

En remplaçant $x$ par son expression, on retrouve $M\simeq\gamma B/T$ avec

$$\boxed{\gamma=\frac{n^\ast(g\mu_B)^2m(m+1)}{3k_B}}$$

### Q17
#### Solution

Pour $x\to0$, les états $k$ et $-k$ sont équiprobables à la limite : le moment moyen est nul. Pour $x\to+\infty$, seul l’état de plus basse énergie, $k=m$, reste peuplé à la limite. **L’asymptote est donc $f=3/2$, et non $f=1$.**

Pour $m=3/2$, la somme des quatre poids donne $Z=4\cosh x\cosh(x/2)$. Sa dérivée logarithmique est

$$f(x)=\tanh x+\tfrac12\tanh(x/2)$$

La courbe, de pente initiale $5/4$, croît en se rapprochant de son asymptote par dessous.

```text
 f
3/2 | · · · · · · · · · · · · · ·
    |               _____________
    |          ____/
    |       __/
    |    __/
    |  _/
  0 |●/
    +----------------------------→ x
```

En régime de Curie, $\chi=\mu_0\gamma/T$. La concentration de $10^3\ \mathrm{mol\,m^{-3}}$ correspond à $n^\ast\simeq6{,}0\times10^{26}\ \mathrm{m^{-3}}$. Pour $g=2$ et $m=3/2$, à $300\ \mathrm K$, avec le magnéton non arrondi dans le calcul,

$$\boxed{\chi=\frac{5\mu_0n^\ast\mu_B^2}{k_BT}\simeq7{,}9\times10^{-5}}$$

On retrouve bien l’ordre de grandeur expérimental de $10^{-4}$.

### Q18
#### Solution

L’analogue de $B\,dM$ est le travail réversible de pression **$-p\,dV$** dans la différentielle de l’énergie interne totale d’un gaz. La différentiation de $h=u-BM$ donne

$$\boxed{dh=T\,ds-M\,dB}$$

En appliquant littéralement la prescription $dh=c_B\,dT$ et en remplaçant $M$ par $\gamma B/T$, on obtient

$$\boxed{ds=\frac{c_B}{T}\,dT+\frac{\gamma B}{T^2}\,dB\qquad\text{(calcul prescrit)}}$$

Si $h$ ne dépend que de $T$, $c_B=h'(T)$ ne peut cependant pas dépendre de $B$. Cette contrainte entre en contradiction avec l’exactitude de $ds$ en Q19.

### Q19
#### Solution

Dans le calcul prescrit, le théorème de Schwarz appliqué à $s(T,B)$ impose

$$\frac{1}{T}\left(\frac{\partial c_B}{\partial B}\right)_T
=\left(\frac{\partial}{\partial T}\frac{\gamma B}{T^2}\right)_B
=-\frac{2\gamma B}{T^3}$$

Ainsi **$\eta=2$**. L’intégration en $B$ avec la valeur donnée à champ nul conduit à

$$\boxed{c_B=\frac{\alpha-\gamma B^2}{T^2}\qquad\text{(résultat formel)}}$$

Cette dépendance en $B$ exclut $h=h(T)$ ; pour $\alpha=0$, elle donne même une capacité négative.

**Version cohérente.** On conserve $du=T\,ds+B\,dM$ et on définit $c_B=(\partial h/\partial T)_B$, sans supposer $h=h(T)$. La fonction $\phi=h-Ts$ vérifie $d\phi=-s\,dT-M\,dB$. Par Schwarz, $(\partial s/\partial B)_T=(\partial M/\partial T)_B=-\gamma B/T^2$. Alors

$$ds=\frac{c_B}{T}\,dT-\frac{\gamma B}{T^2}\,dB$$

L’exactitude de cette différentielle donne $(\partial c_B/\partial B)_T=+2\gamma B/T^2$, soit $\eta=-2$ dans l’écriture de la question, et

$$\boxed{c_B=\frac{\alpha+\gamma B^2}{T^2}\qquad\text{(version cohérente)}}$$

### Q20
#### Solution

La désaimantation adiabatique réversible vérifie $ds=0$. Dans le calcul prescrit,

$$ds=-\tfrac12\,d\!\left(\frac{\alpha-\gamma B^2}{T^2}\right)$$

L’égalité de cette quantité entre les deux états, après intégration, donne, lorsque le rapport est défini et positif,

$$\boxed{T_f=T_i\sqrt{\frac{\alpha-\gamma B_f^2}{\alpha-\gamma B_i^2}}\qquad\text{(calcul prescrit)}}$$

Dans la version cohérente, c’est $(\alpha+\gamma B^2)/T^2$ qui reste constant :

$$\boxed{T_f=T_i\sqrt{\frac{\alpha+\gamma B_f^2}{\alpha+\gamma B_i^2}}\qquad\text{(version cohérente)}}$$

Pour $\alpha=0$ et des champs positifs, les deux calculs donnent le même résultat :

$$\boxed{T_f=T_i\frac{B_f}{B_i}=35\ \mathrm{mK}}$$

## Bilan

L’interféromètre mesure un excédent de chemin optique $2L(n-n_0)$ ; il conduit à $a\simeq8{,}8\times10^{-7}\ \mathrm{K\,Pa^{-1}}$. Le modèle des électrons liés explique la proportionnalité de $n-1$ à la densité moléculaire. Pour le sel, la statistique de Boltzmann donne la loi de Curie en champ faible et une aimantation bornée en champ fort. Lorsque $\alpha=0$, la désaimantation réversible conserve $B/T$ et abaisse la température de $350$ à $35\ \mathrm{mK}$.
