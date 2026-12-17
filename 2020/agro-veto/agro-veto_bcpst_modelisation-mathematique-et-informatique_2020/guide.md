# Agro-Véto BCPST — Modélisation mathématique et informatique 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## 1 — Température d’une cuve et commande

> [!INDICATION]
> Distinguez température et écart à la température extérieure. Pour le temps de retour, cherchez le dernier franchissement du seuil après le minimum. Le comportement en temps long dépend de la valeur propre la plus proche de zéro.

**1.** La température extérieure étant constante, $x'_1=h_1S_1(x_2-x_1)/(m_1C_1)$ et $x'_2=[h_1S_1(x_1-x_2)-h_2S_2x_2+u]/(m_2C_2)$ dans l’unité de temps des coefficients. Pour des puissances en watts et des capacités en J/K, le membre de droite est par seconde et doit être multiplié par 60 pour une dérivée par minute. La suite emploie la matrice numérique et l’unité de temps données par le sujet.

**2a–c.** À l’équilibre, la première ligne donne $-5x_1+5x_2=0$. L’eau et les petits pois sont alors à la même température. La deuxième ligne impose $-2x_2+9u=0$. Pour $x_2=72$, on trouve $u=16$.

**3a–d.** Le polynôme caractéristique est $X^2+11X+10=(X+1)(X+10)$. Les deux valeurs propres distinctes donnent une base propre. Avec les premières coordonnées égales à 1, celle-ci est $(1,4/5)^t,(1,-1)^t$. On peut prendre
$$P=\begin{pmatrix}1&1\\4/5&-1\end{pmatrix},\qquad P^{-1}=\tfrac19\begin{pmatrix}5&5\\4&-5\end{pmatrix}.$$

**4a–e.** Puisque $P^{-1}$ est constant, $z'=P^{-1}x'=Dz+\beta u$ avec $\beta=P^{-1}b=(5,-5)^t$. Les températures initiales donnent $x(0)=(0,72)^t$ donc $z(0)=(40,-40)^t$. Pour $u=16$, $z'_1=-z_1+80$ et $z'_2=-10z_2-80$. Les solutions sont $80-40e^{-t}$ et $-8-32e^{-10t}$. En recomposant $x=Pz$ :
$$x_1=72-40e^{-t}-32e^{-10t},\qquad x_2=72-32e^{-t}+32e^{-10t}.$$

**5a–b.** $x_2(0)=72$, $x'_2(t)=32e^{-t}(1-10e^{-9t})$. La fonction décroît jusqu’à $t_m=\ln(10)/9\simeq0{,}25584$ puis croît vers l’asymptote 72. Son minimum est voisin de $49{,}7012$. L’eau initialement à 92 °C se refroidit en réchauffant les petits pois, puis revient vers 92 °C.

![Figure 1 — Écart de température de l’eau, minimum et franchissement définitif du seuil.](figures/temperature.svg)

**5c–d.** $T_2\ge90$ équivaut à $x_2\ge70$. $t_R$ est la seconde solution de $x_2=70$, sur la branche croissante, vers 2,773 minutes. En négligeant $e^{-10t}$ à cet instant, on trouve $e^{-t}\simeq1/16$, soit $t_R\simeq\ln16$. À $t=\ln16$, la correction à $x_2$ est seulement $32/16^{10}$. Le mode $-10$ intervient surtout au début, le mode $-1$ détermine le retour lent.

**6–8.** L’écart à la consigne augmente la puissance dès que l’eau se refroidit, puis ce supplément s’annule à la consigne. Pour $k=0$, on retrouve le $t_R$ précédent. Posons $x_*=(72,72)^t$. Comme $Ax_*+16b=0$ et $u=16-kc^t(x-x_*)$, il vient $w'=(A-kbc^t)w$ pour $w=x-x_*$.

**9a–b et 10.** En posant $s=1+9k$, les valeurs propres sont
$$\lambda_{1,2}=\frac{-(11+9k)\mp\sqrt{s^2+80}}2.$$
Leurs dérivées sont $(-9\mp9s/\sqrt{s^2+80})/2$, strictement négatives. La rétroaction accélère le retour et peut même empêcher le franchissement inférieur du seuil. Un fort gain accroît la puissance appelée pour un écart donné, la sensibilité aux erreurs de mesure et le risque de saturation d’un chauffage réel.

## 2 — Recherche sur une grille et méthode de Newton

> [!INDICATION]
> Sur une grille, l’indice du meilleur point et l’abscisse de ce point sont deux quantités différentes. Pour Newton, distinguez le seuil sur le résidu, l’erreur en abscisse et le nombre d’itérations.

**1–3.** `Lt1` contient les $N\ge2$ temps régulièrement espacés entre 0 et 5, bornes incluses. `Ly1` contient leurs images. On conserve l’indice du plus petit élément rencontré pour récupérer ensuite les deux résultats.

```python
import numpy as np

def f(t):
    return 72 - 32 * np.exp(-t) + 32 * np.exp(-10 * t)

def minimum_f(N):
    Lt1 = np.linspace(0, 5, N)
    Ly1 = []
    for k in range(N):
        Ly1.append(f(Lt1[k]))
    indice = 0
    for k in range(1, N):
        if Ly1[k] < Ly1[indice]:
            indice = k
    return [Ly1[indice], Lt1[indice]]
```

**4a–b et 5.** L’abscisse retenue est un point de la grille, de pas $5/(N-1)$. Le point $0{,}2557$ de la grille à 20 000 points est effectivement plus proche de $t_m\simeq0{,}25584$ que $0{,}2631$. Une grille plus fine ne contient pas forcément les anciens points. Ainsi à $N=50$, $t\simeq0{,}3061$ et $m\simeq49{,}9370$ sont moins proches qu’à $N=20$. Le raffinement améliore la précision possible sans garantir une amélioration à chaque changement de $N$.

**6–8.** À chaque étape on utilise l’intersection de la tangente avec l’axe des abscisses et l’on teste le résidu. On suppose les dérivées utilisées non nulles.

```python
def Newt(F, G, u0, e):
    u = u0
    while abs(F(u)) >= e:
        u -= F(u) / G(u)
    return u
```

Parmi les seuils proposés, $10^{-8}$ exige le résidu le plus faible. Un petit résidu ne garantit une petite erreur en abscisse que si la pente est convenablement contrôlée. Exiger une égalité exacte à zéro peut faire manquer une approximation déjà excellente en arithmétique flottante.

**9–10.** Si le critère n’est jamais satisfait et les opérations restent définies, la boucle ne termine pas. La variante bornée teste aussi le terme d’indice maximal.

```python
def NewtS(F, G, u0, e, nder):
    u = u0
    n = 0
    while abs(F(u)) >= e and n < nder:
        u -= F(u) / G(u)
        n += 1
    if abs(F(u)) < e:
        return u
    return False
```

**11–12.** Choisir $F=f-70$ et $G=f'$. Avec un départ voisin de 2, on trouve $2{,}7725887$, le franchissement ascendant correspondant à $t_R$. Avec un départ 0,1, on obtient $0{,}0072247$, le premier franchissement, descendant. Les deux valeurs annulent la même équation.

## 3 — Filtre de Kalman

> [!INDICATION]
> Pour étudier un vecteur gaussien, projetez-le sur un vecteur déterministe. Dans la récurrence de covariance, complétez le carré de la matrice en le testant sur des formes quadratiques. Pour la convergence, la stabilité de $F$ ramène le problème à une matrice bornée.

**1–2.** Pour $F=I_2$, $g=0$ et $x_0$ déterministe, $x_i=x_0$ et $\bar y_n=h^tx_0+n^{-1}\sum_{i=1}^n\varepsilon_i$. Les bruits gaussiens indépendants donnent $\mathcal N(h^tx_0,\sigma^2/n)$. L’inégalité de Bienaymé-Tchebychev borne la probabilité d’un écart supérieur à $\delta$ par $\sigma^2/(n\delta^2)\to0$.

**3–5.** Pour tout vecteur $v$, $v^t(x+w)=v^tx+v^tw$ est normal de moyenne $v^t(\mu+w)$ et de variance $v^t\Sigma v$. De même $v^t(zw)=(v^tw)z$ a moyenne zéro et variance $v^t(\sigma^2ww^t)v$. Enfin $v^tMx=(M^tv)^tx$ est normal de moyenne $v^tM\mu$ et de variance $v^tM\Sigma M^tv$. Dans les trois cas, les matrices annoncées sont symétriques positives, comme le montrent leurs formes quadratiques.

**6–7.** L’itération donne $x_i=F^ix_0+\sum_{j=0}^{i-1}F^jgu_{i-1-j}$. Les commandes sont connues et déterministes. Par translation et transformation linéaire, le vecteur est gaussien, de moyenne $F^i\mu_0+\sum_j F^jgu_{i-1-j}$ et de covariance $F^i\Sigma_0(F^t)^i$. Initialement $x_0-\hat x_0=x_0-\mu_0$ a moyenne nulle et covariance $\Sigma_0$.

**8.** Écrire $x_{i+1}-p_{i+1}=F(x_i-\hat x_i)$ puis $y_{i+1}-h^tp_{i+1}=h^tF(x_i-\hat x_i)+\varepsilon_{i+1}$. On soustrait la correction du prédicteur et on trouve $(I-k_{i+1}h^t)F(x_i-\hat x_i)-\varepsilon_{i+1}k_{i+1}$.

**9–11.** Posons $S=FQ_iF^t$, $a=Sh$ et $\alpha_i=h^tSh+\sigma^2$. Développer la récurrence donne $S-ka^t-ak^t+\alpha_i kk^t$, où $k=k_{i+1}$. On reconnaît
$$Q_{i+1}=\alpha_i(k-a/\alpha_i)(k-a/\alpha_i)^t+S-aa^t/\alpha_i.$$
La covariance $Q_i$ est positive, donc $h^tSh\ge0$ et $\alpha_i\ge\sigma^2>0$. Pour tout $v$, le premier terme de la forme quadratique vaut $\alpha_i[v^t(k-a/\alpha_i)]^2$. Le choix $k=a/\alpha_i$ l’annule simultanément pour tout $v$ et donne le minimum.

**12–13.** Si $F=PDP^{-1}$ est une diagonalisation complexe, $F^t=(P^{-1})^tDP^t$ a les mêmes valeurs propres, non nulles et de module inférieur à 1. Dans la formule optimale $Q_{i+1}=S-aa^t/\alpha_i$, multiplier à gauche par $F^{-(i+1)}$ et à droite par sa transposée donne
$$R_{i+1}=R_i-\frac{d_i d_i^t}{\alpha_i},\qquad d_i=F^{-i}Q_iF^th.$$
C’est exactement la relation annoncée.

**14a–b.** Pour tout $v$ réel, $0\le v^tR_{i+1}v\le v^tR_iv\le v^tR_0v$. La positivité résulte de la définition de $R_i$ par congruence à partir d’une covariance. Par polarisation, $4v^tR_iw=(v+w)^tR_i(v+w)-(v-w)^tR_i(v-w)$ est borné. Cela borne en particulier tous les coefficients de $R_i$.

**15a–b et 16.** $Q_i=F^iR_i(F^t)^i$. Si $F^tv_j=\lambda_jv_j$, on obtient $v_1^tQ_iv_2=(\lambda_1\lambda_2)^i v_1^tR_iv_2$ en transposant, sans conjuguer. Les coefficients de $R_i$ sont bornés et le produit des modules propres est inférieur à 1. Les formes précédentes tendent donc vers zéro pour chaque paire de vecteurs d’une base propre, puis par bilinéarité $v^tQ_iv\to0$ pour tout $v$ réel. Finalement $E\|x_i-\hat x_i\|^2=\operatorname{tr}Q_i\to0$ : l’erreur converge vers zéro en moyenne quadratique et en probabilité.
