# Agro-Véto BCPST — Modélisation mathématique et informatique 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## 1 — Ajuster une droite au nombre de feuilles

> [!INDICATION]
> Introduisez $d_i=x_i-\bar x$ et $S=\sum d_i^2$. La relation $\sum d_i=0$ simplifie toutes les équations normales.

**1–3.** En développant le carré et en utilisant $\sum x_i=n\bar x$, on a $S=\sum x_i^2-n\bar x^2=\sum x_i^2-\bar x\sum x_i$. Comme les $x_i$ sont distincts et $n>1$, $S>0$. Les deux dérivées de $F$ valent $-2\sum (y_i-a-bx_i)$ et $-2\sum x_i(y_i-a-bx_i)$. L’annulation de la première donne $a=\bar y-b\bar x$. Substituer dans la seconde donne $bS=\sum y_i d_i$. Il existe donc une solution unique $\widehat b=\sum y_i d_i/S$, $\widehat a=\bar y-\widehat b\bar x$. La droite de pente $\widehat b$ passant par $(\bar x,\bar y)$ minimise la somme des carrés des écarts verticaux aux observations.

**4–5.** L’ajustement sur les dix couples est $y\simeq1{,}8667+3{,}01212x$. En Python, la bonne numérotation d’une liste de longueur $n$ est de 0 à $n-1$, avec $n$ éléments : propositions i et iv. Pour les trois fonctions, cumuler d’abord les éléments pour la moyenne, cumuler ensuite les deux sommes de la pente, puis substituer cette pente dans la formule de l’ordonnée initiale.

```python
def moy(L):
    total = 0
    for valeur in L:
        total += valeur
    return total / len(L)


def Bchap(x, y):
    centre = moy(x)
    numerateur = 0
    denominateur = 0
    for i in range(len(x)):
        ecart = x[i] - centre
        numerateur += y[i] * ecart
        denominateur += ecart ** 2
    return numerateur / denominateur


def Achap(x, y):
    return moy(y) - Bchap(x, y) * moy(x)
```

## 2 — Propriétés des estimateurs

**1–5.** Les erreurs sont centrées, donc $\mathbb EY_i=a+bx_i$. Par linéarité, $\mathbb E(\sum Y_id_i)=a\sum d_i+b\sum x_id_i=bS$, puisque $x_i=d_i+\bar x$. Par division par le nombre déterministe $S$, $\mathbb E\widehat b=b$. De même $\mathbb E\bar Y=a+b\bar x$, d’où $\mathbb E\widehat a=a$. En remplaçant $Y_i$ par son expression dans la pente, $\widehat b-b=\sum_i\varepsilon_i d_i/S$.

**6–8.** Une translation par une constante laisse la variance inchangée. Par indépendance, $\operatorname{Var}(\widehat b)=\sum d_i^2\sigma^2/S^2=\sigma^2/S$. Si $x_i=i$, alors $\bar x=(n+1)/2$ et $S=n(n+1)(2n+1)/6-n(n+1)^2/4=n(n^2-1)/12$. Pour tout $\eta>0$, l’inégalité de Bienaymé-Tchebychev donne $\mathbb P(|\widehat b-b|\ge\eta)\le12\sigma^2/[\eta^2n(n^2-1)]\to0$, soit la convergence en probabilité.

**9–10.** Écrire $\widehat b=\sum w_iY_i$ avec $w_i=d_i/S$. Pour les coefficients $\mu_i$ du sujet, $\sum\mu_i d_i=1$. Par indépendance, $\operatorname{Cov}(\widetilde b,\widehat b)=\sigma^2\sum\mu_i d_i/S=\sigma^2/S=\operatorname{Var}(\widehat b)$. Donc $\widetilde b-\widehat b$ et $\widehat b$ sont décorrélés. La variance de leur somme est la somme de leurs variances, d’où $\operatorname{Var}(\widetilde b)\ge\operatorname{Var}(\widehat b)$. Tout estimateur linéaire sans biais pour tous $a,b$ satisfait précisément $\sum\mu_i=0$ et $\sum\mu_i x_i=1$, en identifiant dans $\mathbb E\sum\mu_iY_i=a\sum\mu_i+b\sum\mu_ix_i$. Le résultat vaut donc pour toute la classe demandée.

## 3 — Régression gaussienne et ruptures de pente

> [!INDICATION]
> Centrer les quatre données revient à les projeter orthogonalement sur le sous-espace des vecteurs dont la somme des coordonnées est nulle.

**1–2a.** Combinaison linéaire de gaussiennes indépendantes, $\widehat b$ suit $\mathcal N(b,\sigma^2/S)$. Dans la phase de floraison, la droite est horizontale ($b=0$). Ainsi $Y_i-\bar Y=\varepsilon_i-\bar\varepsilon$ et la formule proposée pour $\widehat\sigma^2$ suit.

**2b–g.** Si $\widetilde E$ contient les quatre erreurs brutes, $J\widetilde E/4$ est le vecteur constant de valeur $\bar\varepsilon$. Donc $E=(I-J/4)\widetilde E=\Gamma\widetilde E$. Toutes les colonnes de $J$ sont égales et non nulles, son rang vaut 1. Le vecteur $\mathbf1$ est propre de valeur 4. Sur son orthogonal, $J$ est nul, ce qui donne l’autre valeur propre, 0 de multiplicité 3. Ainsi $\Gamma$ est nulle sur $\mathbf1$ et agit comme l’identité sur $\mathbf1^\perp$. Étant symétrique réelle, elle s’écrit $PDP^{\mathsf T}$ avec $P$ orthogonale (colonnes propres orthonormées) et $D=\operatorname{diag}(0,1,1,1)$, dans cet ordre de colonnes.

**2h–i.** Si $V=P^{\mathsf T}\widetilde E$, alors $E=PDV$, d’où $\sum(\varepsilon_i-\bar\varepsilon)^2=\|DV\|^2=\sum\lambda_i^2V_i^2$. Après division par $\sigma^2$, les trois termes correspondant à la valeur propre 1 sont les carrés de normales centrées réduites indépendantes. Par conséquent $3\widehat\sigma^2/\sigma^2\sim\chi^2(3)$.

**3–4.** Trier les observations par temps thermique. Pour une séparation candidate $k$, ajuster une droite sur chaque groupe puis minimiser sur $k$ la somme de leurs deux sommes de carrés résiduels. Estimer $T_1$ entre $x_k$ et $x_{k+1}$. Pour trois phases, parcourir les deux coupures $k<l$ et minimiser la somme sur les trois groupes ; ajuster une constante dans la dernière phase si l’on impose la floraison horizontale. Réserver assez de points pour estimer chaque droite. Si la continuité est imposée, on minimise le même critère avec raccordement des droites aux deux seuils.

## 4 — Différences finies et lissage

**1a–b.** Taylor-Young donne, pour $s\to0$,
$$
u(x_i+s)=u_i+s u'_i+\frac{s^2}2u''_i+
\frac{s^3}6u^{(3)}_i+\frac{s^4}{24}u^{(4)}_i+o(s^4).
$$
Additionner les deux expressions en $s=h$ et $s=-h$ annule les termes impairs. On obtient $u''(x_i)=(u_{i-1}-2u_i+u_{i+1})/h^2-h^2u^{(4)}(x_i)/12+o(h^2)$, ce qui explicite $e(h)$.

**2a–b.** Dans un segment affine, la différence seconde $D_i$ est exactement nulle car la pente est constante. Les ruptures produisent au contraire des groupes de valeurs non nulles. Rechercher un pic de $|D_i|$ dans chacune des deux zones séparées et utiliser les temps thermiques correspondants. Entre deux observations, la précision est limitée par le pas $h$.

**3a–c.** La fonction renvoie le premier indice du maximum. L’inégalité stricte conserve le premier en cas d’égalité. Sur la liste vide, la fonction d’origine déclenche une erreur d’indice à `L[0]` (réponse i). En gardant la valeur courante implicitement dans `L[p]`, la version suivante renvoie 0 si la liste vide est donnée, car aucune comparaison n’est exécutée.

```python
def Mystere(L):
    p = 0
    for k in range(1, len(L)):
        if L[p] < L[k]:
            p = k
    return p
```

**3d.i–ii.** Trier les couples (valeur, indice initial) puis extraire les indices des deux dernières valeurs, par ordre décroissant. Pour la variante sans tri du sujet, garder un candidat distinct de `p1`. Si le premier candidat initial est `p1`, le remplacer dès qu’une position différente est visitée.

```python
def DeuxMax(L):
    """Indices du plus grand et du deuxième plus grand élément."""
    n = len(L)
    p1 = Mystere(L)
    p2 = 0
    for k in range(1, n):
        if k != p1 and (p2 == p1 or L[p2] < L[k]):
            p2 = k
    return [p1, p2]
```

**4a–b.** Sur un segment affine, seul le bruit contribue et $\varepsilon_{i-1}=\varepsilon_{i+1}=-\varepsilon_i$. Ainsi $D_i=-4(-1)^i\varepsilon/h^2$. Si le bruit est petit devant les différences dues aux ruptures, chercher les deux pics distincts de $|D_i|$ au-dessus de ce niveau.

**5a–c.** À l’intérieur d’une phase, une itération donne $a_1+b_1x_i+(1-4\alpha/h^2)\varepsilon_i$. Le bruit diminue en amplitude si $|1-4\alpha/h^2|<1$, soit $0<\alpha<h^2/2$, et il disparaît dans les points intérieurs en une itération pour $\alpha=h^2/4$. Pour l’ensemble du tableau, garder les extrémités et calculer chaque nouvelle valeur uniquement à partir de l’ancienne liste.

```python
def Lisse(Y, a, h):
    resultat = list(Y)
    for i in range(1, len(Y) - 1):
        resultat[i] = Y[i] + a * (Y[i-1] - 2*Y[i] + Y[i+1]) / h**2
    return resultat
```

**5d–e.** Répéter le lissage sur la série, recalculer les différences secondes et localiser les deux pics de leur valeur absolue associés aux deux transitions. Le lissage réduit le bruit mais arrondit et étale aussi les changements de pente. Les temps repérés sont approximatifs et plusieurs points voisins peuvent représenter la même transition.
