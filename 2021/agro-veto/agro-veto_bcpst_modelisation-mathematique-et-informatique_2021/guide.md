# Agro-Véto BCPST — Modélisation mathématique et informatique 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## 1 — Calcul d’une espérance de vie

> [!INDICATION]
> Distinguez l’effectif encore vivant au temps $t$, la proportion déjà décédée et le nombre de décès sur un intervalle. Une moyenne d’âges groupe les décès par classe d’âge et pondère chaque âge par un effectif.

**1.** La solution de $z'=-\alpha z$ avec $z(0)=1300$ est $z(t)=1300e^{-\alpha t}$.

**2a–b.** $F(t)=1-z(t)/z_0$ représente la fraction de la cohorte décédée avant l’âge $t$. Prolongée par zéro sur les temps négatifs, c’est la fonction de répartition d’une exponentielle de taux $\alpha>0$. Sa densité est $\alpha e^{-\alpha t}$ sur $t\ge0$. L’intégrale de $t$ contre cette densité converge et une intégration par parties donne $\mathcal E=1/\alpha$.

**3a–c.** $z(t)-z(t+\Delta t)$ compte les décès durant cet intervalle. $\mathcal E_{\Delta t}$ approxime la durée de vie moyenne en attribuant à chaque décès l’âge du début de sa classe. Dans (3), le dénominateur est $-z_0$ et le numérateur vaut $-\int_0^\infty z(t)\,dt=-z_0/\alpha$, car $tz(t)\to0$. Le quotient est $1/\alpha$ années. Le paramètre $\alpha$ s’exprime donc en années inverses. Avec les décès annuels, on calcule la moyenne des âges de début de classe pondérée par les effectifs décédés. Si des personnes survivent à la fin de l’observation, la contribution ultérieure reste à estimer.

## 2 — Comparaison de cohortes historiques

> [!INDICATION]
> Additionnez les deux équations pour faire disparaître les changements d’état internes à la cohorte. Dans une intégration de dérivées logarithmiques, le rapport des effectifs à la naissance fixe la constante.

**1a–c.** La figure 1 montre une forte mortalité au cours des premières années, puis un palier. Le modèle autorise donc $a$ à dépendre de l’âge. $-x'$ est le débit total de décès et $cS$ la part imputée dans le modèle à la variole. En additionnant les équations, $x'=-ax-cS$, donc $a=-(x'+cS)/x$. Dans la cohorte fictive les décès ne proviennent que des autres causes, d’où $z'=-az=(x'+cS)z/x$.

**2a–b.** La dérivée du quotient $q=x/S$ donne $q'=(b+c)q-c$. Avec les valeurs du sujet et $q(0)=1$, c’est $q'=q/8-1/64$. En retranchant l’équilibre $1/8$, il reste une équation homogène. Ainsi $q(t)=1/8+(7/8)e^{t/8}$.

**3a–b.** $H'=z'/z-x'/x=cS/x=c/q=1/[8(1+7e^{t/8})]$. L’égalité entre les dérivées de $H$ et de $\ln G$ implique $z/x=KG$. À la naissance $z/x=1$ et $G(0)=1/8$, donc $K=8$.

**4–5.** Dans l’expérience de pensée historique du sujet, la perte initiale représente $1/200$ de l’effectif. La courbe des survivants est donc $y(t)=(199/200)z(t)$. Pour chaque année, calculer $y(i)$ puis $y(i)-y(i+1)$ avant de pondérer cet effectif par l’âge $i$. Si l’on estime l’espérance **à la naissance**, les pertes immédiates reçoivent l’âge zéro et le dénominateur est l’effectif initial avant cette perte. Une moyenne conditionnelle aux survivants du premier événement utilise $y(0)$ au dénominateur. Le facteur reliant $y$ à $x$ dépend de l’âge, donc il faut calculer séparément les deux effectifs successifs.

## 3 — Estimation à partir des données

> [!INDICATION]
> Dans la conversion en nombres, un espace termine le nombre en cours. Après la boucle, il reste le dernier nombre. Dans la recherche du minimum, conservez toujours un intervalle contenant le minimiseur. Une liste d’évaluations renseigne sur les points testés et sur eux seuls.

**1a–d.** Le gestionnaire de contexte referme le fichier. La variable `sh` accumule les caractères du nombre en cours. L’espace déclenche sa conversion puis sa remise à zéro. Le dernier nombre est ajouté après la boucle. Le format du sujet comporte un espace séparateur entre deux valeurs. Un éventuel saut de ligne final est accepté par `float`.

```python
def extraction_ch():
    with open("data.txt", "r") as fichier:
        return [fichier.readline(), fichier.readline()]

def ch_vers_list(ch):
    L = []
    sh = ""
    for k in range(len(ch)):
        if ch[k] != " ":
            sh += ch[k]
        else:
            L.append(float(sh))
            sh = ""
    L.append(float(sh))
    return L

def division(L1, L2):
    if len(L1) != len(L2):
        return False
    return [x / y for x, y in zip(L1, L2)]

lignes = extraction_ch()
Lnorm = division(ch_vers_list(lignes[0]), ch_vers_list(lignes[1]))
```

**2a.** Le premier critère ajuste une droite $\alpha t+\beta$ aux valeurs observées par minimisation de la somme des carrés des écarts. Le second ajuste $\lambda e^{-\mu t}+\gamma$ de la même façon. Pour $\mu>0$, ce modèle décrit une chute rapide puis un palier fini, ce qu’un polynôme non constant ne peut reproduire en temps long.

**2b–d.** Le palier de la figure 1 donne $\gamma_0\simeq0{,}01$. La première ordonnée vaut environ $0{,}283$, donc $\lambda_0\simeq0{,}273$. La fonction `M_mu` calcule $M(\lambda_0,\mu,\gamma_0)$. L’abscisse de son minimum sur la figure 2 situe $\mu_0$ vers $0{,}7$.

**3a–b.** `argmin2` renvoie un point où la plus petite valeur est atteinte. On l’applique deux fois. Les points intérieurs partagent l’intervalle en trois. La stricte monotonie de chaque côté du minimum autorise à éliminer un tiers, et deux tiers en cas d’égalité. L’intervalle a donc après $k$ itérations une largeur au plus $(B-A)(2/3)^k$.

```python
def argmin2(f, x, y):
    if f(x) <= f(y):
        return x
    return y

def argmin3(f, x, y, z):
    return argmin2(f, argmin2(f, x, y), z)

def minimum(f, A, B, eps):
    g, d = A, B
    while d - g > eps:
        xg = g + (d - g) / 3
        xd = d - (d - g) / 3
        fg, fd = f(xg), f(xd)
        if fg < fd:
            d = xd
        elif fg > fd:
            g = xg
        else:
            g, d = xg, xd
    return argmin3(f, g, (g + d) / 2, d)
```

**4a–d.** Le contrôle porte sur les voisins consécutifs. Le premier écart descendant suffit à invalider la croissance.

```python
def test_croissant(L):
    for i in range(1, len(L)):
        if L[i] < L[i - 1]:
            return False
    return True
```

Prendre des abscisses croissantes régulièrement espacées sur $[0{,}8,3]$ et appliquer ce test à la liste de leurs images par `M_mu`. Un échec réfute la croissance. Un succès constitue seulement un contrôle discret. Sous l’hypothèse d’un minimum unique encadré par la figure, l’appel `minimum(M_mu, 0, 2, 0.0001)` donne une abscisse à $10^{-4}$ près. Avec $\mu_0\simeq0{,}7061$, on trouve $a(t)\simeq0{,}273e^{-0{,}7061t}+0{,}01$. Un taux constant restitue mal les premières années et devient plus plausible au palier.

## 4 — Modèle individuel en temps discret

> [!INDICATION]
> Les colonnes de la matrice sont les probabilités conditionnelles depuis l’état précédent. Pour déterminer la loi de la durée de vie définie dans le sujet, soustrayez deux probabilités de survie successives. Repérez l’étape à laquelle intervient l’approximation annoncée.

**1 et 2a.** $Z_0=(1,0,0)^t$ et $Z_1=(1-a-b-c,b,a+c)^t$. Par la formule des probabilités totales appliquée aux trois états à la date $n$, $Z_{n+1}=QZ_n$. Une récurrence donne $Z_n=Q^nZ_0$.

**2b–d.** La matrice triangulaire a pour valeurs propres $u=1-a-b-c$, $v=1-a$ et 1. Les hypothèses de probabilités strictement positives pour les transitions correspondantes donnent $0<u<v<1$. Posons $h=b/(b+c)$ et $k=c/(b+c)$, de sorte que $h+k=1$. Les colonnes de $P$ ci-dessous sont propres et indépendantes, comme le vérifie le produit par $Q$ :
$$P=\begin{pmatrix}1&0&0\\-h&1&0\\-k&-1&1\end{pmatrix},\qquad
P^{-1}=\begin{pmatrix}1&0&0\\h&1&0\\1&1&1\end{pmatrix}.$$
Il en résulte $Q=P\operatorname{diag}(u,v,1)P^{-1}$. Les facteurs $P^{-1}P$ se simplifient dans la puissance, donc $Z_n=P\operatorname{diag}(u^n,v^n,1)P^{-1}Z_0$.

**2e.** Les termes en $u^n$ et $v^n$ tendent vers zéro. Les probabilités des états $S,R,D$ tendent respectivement vers $0,0,1$. L’état absorbant est atteint presque sûrement.

**3a–b.** La survie à la date $n$ vaut $ku^n+hv^n$. La différence entre cette valeur et celle à $n+1$ donne $P(A_n)=k(a+b+c)u^n+hav^n$. Pour $0<\rho<1$, la série entière géométrique se dérive terme à terme à l’intérieur de son rayon de convergence, donc $\sum_{n\ge0}n\rho^n=\rho/(1-\rho)^2$.

**3c–d.** L’espérance exacte est $ku/(1-u)+hv/(1-v)$. En négligeant le premier terme comme le demande (15), elle devient $hv/(1-v)=b(1-a)/(a(b+c))$. Avec les nombres du sujet, l’approximation vaut $27{,}125$ ans, environ 6,5 mois de plus que les 26 ans et 7 mois observés. À titre de contrôle, le terme écarté vaut $0{,}675$ an et la valeur exacte est $27{,}8$ ans. La proximité des moyennes ne valide pas à elle seule une mortalité constante à tout âge, comme le montre la figure 1.
