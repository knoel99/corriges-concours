# Agro-Véto BCPST — Modélisation mathématique et informatique 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## 1 — Vitesse de l’hydrolyse

> [!INDICATION]
> Additionnez les équations avant d’utiliser l’approximation. Une quantité dont la dérivée s’annule est déterminée par sa valeur initiale.

**1–5.** Initialement le mélange contient du substrat et de l’enzyme libre, avec $c(0)=p(0)=0$. Par addition, $e'+c'=0$ et $s'-e'+p'=0$. Ainsi $e+c=e_0$ et $s-e+p=s_0-e_0$, d’où aussi $s+c+p=s_0$. Après la phase initiale, l’AEQS consiste à poser $c'\simeq0$, traité comme une égalité dans le modèle réduit. L’équation de $c$ devient $k_1s(e_0-c)=(k_{-1}+k_2)c$. Ainsi, en posant $K_M=(k_{-1}+k_2)/k_1$ et $v_{\max}=k_2e_0$, on obtient $c=e_0s/(K_M+s)$ et $p'=v_{\max}s/(K_M+s)$.

**6–8.** La dérivée $f'(s)=v_{\max}K_M/(K_M+s)^2$ est positive. On a $f(0)=0$, $f(K_M)=v_{\max}/2$ et $f(s)\to v_{\max}$ en croissant. Le graphe est concave avec asymptote horizontale.

![Figure 1 — Vitesse de formation en unités réduites.](figures/saturation.svg)

**9–12.** Pour $s_0>0$, $1/v_i=(K_M/v_{\max})/s_0+1/v_{\max}$. Si $\alpha$ et $\beta$ sont la pente et l’ordonnée à l’origine du graphique des inverses, $v_{\max}=1/\beta$ et $K_M=\alpha/\beta$. Les points arrondis $(3,275),(6,275),(12,309),(24,375),(48,473),(96,682),(192,1155)$ donnent graphiquement une pente proche de $4{,}6$ et une ordonnée initiale voisine de 250. Ainsi $v_{\max}\simeq0{,}0040$ mol·L$^{-1}$·min$^{-1}$ et $K_M\simeq0{,}018$ mol·L$^{-1}$.

![Figure 2 — Couples de valeurs inverses et ajustement linéaire.](figures/inverses.svg)

## 2 — Traitement des sept mesures

**1a–c.** Prendre les inverses terme à terme, avec vérification des zéros pour la seconde version. Les nombres de `Lv` sont exprimés en millièmes de l’unité du tableau. Pour retrouver les ordonnées de la question 11, il faut convertir ces vitesses.

```python
def inv(L):
    return [1 / x for x in L]


def inv_ex(L):
    if 0 in L:
        return False
    return inv(L)


v = [x / 1000 for x in Lv]
plt.plot(inv(Ls), inv(v), 'o')
plt.show()
```

**2a–b et 3a.** Pour la moyenne, cumuler les observations puis diviser par leur nombre. Pour la variance, moyenner les carrés des écarts. Pour la covariance, moyenner les produits des écarts correspondants après avoir contrôlé les dimensions.

```python
def moyenne(X):
    total = 0
    for x in X:
        total += x
    return total / len(X)


def variance(X):
    m = moyenne(X)
    total = 0
    for x in X:
        total += (x - m) ** 2
    return total / len(X)


def cov(X, Y):
    nx = len(X)
    if nx != len(Y) or nx == 0:
        return False
    mx, my = moyenne(X), moyenne(Y)
    total = 0
    for k in range(nx):
        total += (X[k] - mx) * (Y[k] - my)
    return total / nx
```

**3b–c.** Les trois premières réponses (`True`, une liste, la chaîne `"False"`) sont impossibles comme objets retournés. La valeur $-0{,}5$ est possible, par exemple avec $X=(0,1)$, $Y=(2,0)$. À la ligne 5 écrire `plt.plot([xmin, xmax], [a*xmin+b, a*xmax+b])`. La droite $y=ax+b$ est la droite de régression de $Y$ en $X$. Seul le tracé 1 convient. Dans le deuxième, le carré marquant le point moyen n’est pas sur la droite. Dans le troisième, les observations sont reliées successivement.

**4a–b.** Le code ci-dessous donne $K_M\simeq0{,}01835$ et $v_{\max}\simeq0{,}003951$ dans les unités du tableau. La corrélation $0{,}9995$ traduit un alignement marqué après transformation des données. Elle ne mesure pas, à elle seule, la concordance sur toute l’évolution temporelle.

```python
alpha, beta = Coef(inv(Ls), inv(v))
KM, vmax = alpha / beta, 1 / beta
```

## 3 — Concentration en fonction du temps

> [!INDICATION]
> Pour inverser $x\mapsto xe^x$ sur la demi-droite positive, sa croissance suffit. Le graphe de sa réciproque échange les deux coordonnées de chaque point.

**1.** Sous l’AEQS, $s'+c'+p'=0$ avec $c'=0$, d’où $s'=-v_{\max}s/(K_M+s)$.

**2a–c.** La fonction $g(x)=xe^x$ a pour dérivée $(1+x)e^x>0$ sur $[0,\infty[$. Elle est continue, part de 0 et tend vers l’infini. Elle admet donc sur cette demi-droite une réciproque $h$ à valeurs dans $[0,\infty[$. Son graphe est le symétrique de celui de $g$ par rapport à $y=x$.

![Figure 3 — Fonction directe et fonction réciproque.](figures/reciproque.svg)

**3–4.** Posons $q=s/K_M$ et $y=qe^q$. Alors $q'=-(v_{\max}/K_M)q/(1+q)$ et $y'=(1+q)e^q q'=-(v_{\max}/K_M)y$. Comme $y(\delta)=g(s_0/K_M)$, on obtient $y(t)=g(s_0/K_M)e^{-(v_{\max}/K_M)(t-\delta)}$ et $s(t)=K_Mh(y(t))$.

**5.** Pour $z\ge0$, chercher le zéro de $g(x)-z$ par dichotomie sur $[0,z]$, car $g(z)\ge z$. Si $g$ au milieu est inférieur à $z$, retenir la moitié droite, sinon la moitié gauche. La largeur après $j$ étapes est $z/2^j$.

## 4 — Écart entre mesures et prédictions

**1–2.** Pour $X$ normale centrée réduite, $\mathbb E X^2=1$. Avec la densité $\varphi$, $\varphi'(x)=-x\varphi(x)$, d’où par intégration par parties $\mathbb E X^4=3\mathbb E X^2=3$ (le terme $x^3\varphi(x)$ tend vers zéro aux deux infinis). Pour $Z=\sum X_i^2$, on a donc $\mathbb EZ=n$ et $\operatorname{Var} Z=n(3-1)=2n$ par indépendance.

**3–4.** La somme de carrés est positive, ce qui exclut les courbes b, e et f. Pour préciser le choix, une densité du chi-deux à $n$ degrés de liberté est proportionnelle à $x^{n/2-1}e^{-x/2}$ sur $x>0$. Son maximum est en $n-2$ pour $n>2$. Les courbes **a** et **c**, dont les modes sont près de 1 et 7, correspondent respectivement à 3 et 9 degrés de liberté. Sous (H), les erreurs normalisées $(M_i-p(t_i))/\sigma$ sont indépendantes de loi $\mathcal N(0,1)$. La somme de leurs carrés suit $\chi^2(n)$.

**5–7.** En divisant les neuf écarts par $0{,}02$, on obtient $0{,}02$, $0{,}58$, $0{,}70$, $-0{,}08$, $0{,}78$, $0{,}845$, $2{,}12$, $2{,}035$, $2{,}51$. Leurs carrés donnent $z=17{,}09135$. L’aire à droite sous la densité $\chi^2(9)$ vaut environ $0{,}0473$. Au seuil de 5 % on rejette (H) de justesse, au seuil de 1 % on la conserve. Les grandes déviations positives en fin de série incitent à examiner un biais de mesure ou un écart systématique du modèle. La variance ou l’indépendance supposée des erreurs pourraient également être en cause.

![Figure 4 — Densité pour neuf degrés de liberté et aire au-delà de la valeur observée.](figures/chi-deux.svg)

## 5 — Validité de l’approximation de quasi-stationnarité

> [!INDICATION]
> Contrôlez séparément la variation du substrat et l’écart du complexe à sa valeur quasi stationnaire pendant le court intervalle initial.

**1–3.** $\varepsilon=e_0/s_0$ est un rapport de concentrations. Comme $k_1$ est l’inverse du produit d’un temps et d’une concentration, $t_0=1/(k_1e_0)$ est un temps. Remplacer $e$ par $e_0-c$ dans les équations de $s$ et $c$ redonne le système (1). Inversement $e=e_0-c$, $p=s_0-s-c$ reconstituent toutes les équations et conditions initiales. Dans les variables $\tau=t/t_0,\ \sigma=s/s_0,\ \gamma=c/e_0$, la chaîne donne

$$
\sigma'=-\sigma+(\sigma+A)\gamma,\qquad
\varepsilon\gamma'=\sigma-(\sigma+B)\gamma,\qquad
A=\frac{k_{-1}}{k_1s_0},\quad B=\frac{k_{-1}+k_2}{k_1s_0}.
$$

Les conditions initiales sont $\sigma(0)=1,\ \gamma(0)=0$.

**4a–c et 5.** La positivité des concentrations entraîne $\sigma'\ge-\sigma$. Ainsi $(e^\tau\sigma)'\ge0$ et $\sigma\ge e^{-\tau}$. Puis $s+c+p=s_0$ donne $\sigma\le1$. Pour $0\le\tau\le\tau_{\max}$, on en déduit $0\le1-\sigma(\tau)\le1-e^{-\tau_{\max}}$. En intégrant la borne inférieure sur $\sigma$, on obtient $\int_0^\tau(\sigma+B)\ge1-e^{-\tau}+B\tau$. Dans l’expression fournie de $\theta$, cela donne
$$
\frac{1-e^{-(1-e^{-\tau}+B\tau)/\varepsilon}}{1+B}
\le\theta(\tau)\le\frac1{1+B}.
$$

**6a–c.** La soustraction des deux équations donne $\varepsilon X'=-(\sigma+B)X+B(\sigma-1)/(1+B)$. Ainsi
$$
V'=-2(\sigma+B)X^2/\varepsilon+
2B(\sigma-1)X/[\varepsilon(1+B)].
$$
Le maximum de ce trinôme en $X$ est $B^2(\sigma-1)^2/[2\varepsilon(1+B)^2(\sigma+B)]$. Pour $0\le u\le\tau$, utiliser $\sigma+B\ge B$ et $1-\sigma(u)\le1-e^{-\tau}$. L’intégration depuis $V(0)=0$ donne $V(\tau)\le B\tau(1-e^{-\tau})^2/[2\varepsilon(1+B)^2]$.

**7a–c.** La fonction $d\mapsto1-e^{-d}+Bd$ est continue strictement croissante sur la demi-droite, de zéro à l’infini. Elle prend donc la valeur $\sqrt\varepsilon$ en un unique $\delta^*>0$. L’enzyme en proportion faible correspond à $\varepsilon\ll1$. Comme $B\delta^*\le\sqrt\varepsilon$, on a $\delta^*\to0$ à $B>0$ fixé.

**8–10.** En $\delta^*$, $1-e^{-\delta^*}\le\sqrt\varepsilon$ et $B\delta^*\le\sqrt\varepsilon$. La borne de la question 6 donne $\sqrt{V(\delta^*)}\le\varepsilon^{1/4}/[\sqrt2(1+B)]$. Celle de la question 5 majore $1/(1+B)-\theta(\delta^*)$ par $e^{-1/\sqrt\varepsilon}/(1+B)$. Leur somme majore $|1/(1+B)-\gamma(\delta^*)|$. Sur toute cette phase $0\le1-\sigma(\tau)\le1-e^{-\delta^*}\le\sqrt\varepsilon$. Ainsi, lorsque $\varepsilon$ tend vers zéro, le substrat varie d’une fraction qui tend vers zéro, tandis que le complexe atteint, à une erreur tendant vers zéro, la valeur quasi stationnaire initiale $\gamma=1/(1+B)$ dans un temps réduit $\delta^*$ tendant vers zéro. Ces estimations justifient le raccord initial du modèle réduit.
