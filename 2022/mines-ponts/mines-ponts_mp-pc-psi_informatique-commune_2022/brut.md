# Mines-Ponts MP-PC-PSI — Informatique commune 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/471b1201a0dcdfa616b08754cd071e955b9afcba#diff-cbbfb201d93ae11d8c48d95fe6f7595f2f78b72e11b3b5d7057539dc3bc4d0c6) |

## Partie I — Transition paramagnétique/ferromagnétique sans champ magnétique extérieur

### Q1
#### Solution

```python
from math import exp, tanh
from random import randrange, random
```

### Q2
#### Solution

Pour $t>0$, on cherche un zéro de la fonction

$$\boxed{f(x,t)=\tanh(x/t)-x}$$

```python
def f(x, t):
    return tanh(x / t) - x
```

### Q3
#### Solution

On suppose $a\le b$ et $\varepsilon>0$. Si aucune borne n’est un zéro, la dichotomie par les signes exige que les valeurs aux bornes soient de signes opposés. La continuité et l’unicité du zéro ne suffisent pas à garantir cette condition : un zéro peut être atteint sans changement de signe.

```python
def dicho(f, t, a, b, eps):
    fa, fb = f(a, t), f(b, t)
    if fa == 0:
        return a
    if fb == 0:
        return b
    if (fa < 0) == (fb < 0):
        raise ValueError("Pas de changement de signe aux bornes")

    while b - a > 2 * eps:
        c = a + (b - a) / 2
        if not a < c < b:
            raise ValueError("Tolérance trop fine pour la dichotomie en flottants")
        fc = f(c, t)
        if (fc < 0) == (fa < 0):
            a, fa = c, fc
        else:
            b = c
    return a + (b - a) / 2
```

En arithmétique exacte, une borne a une image négative et l’autre une image positive ou nulle. Chaque demi-intervalle conservé contient donc le zéro, y compris si celui-ci est au point de coupe. À la sortie de la boucle, sa largeur est au plus $2\varepsilon$ et **le milieu est à une distance au plus $\varepsilon$ du zéro**. En flottants, le test sur le milieu signale que l’intervalle ne peut plus être réduit, même si la tolérance demandée n’est pas atteinte.

### Q4
#### Solution

Après $k$ divisions, la largeur vaut $(b-a)/2^k$, où $a$ et $b$ sont les bornes initiales. Pour $b>a$, si la dichotomie est nécessaire et que la précision des calculs le permet, le nombre de tours est

$$K=\max\left(0,\left\lceil\log_2\left(\frac{b-a}{2\varepsilon}\right)\right\rceil\right).$$

Avec une évaluation de $f$ en temps constant, le coût au pire est $\Theta(1+K)$. Il est donc **logarithmique en $(b-a)/\varepsilon$** lorsque ce rapport tend vers l’infini. Si $a=b$, le coût est constant.

### Q5
#### Solution

Les 500 températures délimitent 499 intervalles. On résout l’équation réduite (2) sur la branche positive pour $0<t<1$ et on renvoie zéro pour $t\ge 1$.

```python
def construction_liste_m(t1, t2):
    if min(t1, t2) < 0:
        raise ValueError("Température réduite négative")
    valeurs = []
    for k in range(500):
        t = t2 if k == 499 else t1 + (k / 499) * (t2 - t1)
        if t >= 1:
            m = 0.0
        elif t == 0:
            m = 1.0  # prolongement par la limite à droite
        else:
            a = 0.001
            while f(a, t) < 0:
                a /= 2
            m = dicho(f, t, a, 1.0, 1e-6)
        valeurs.append(m)
    return valeurs
```

L’intervalle initial est bien $[0{,}001,1]$. Exceptionnellement, pour $t$ très proche de 1 par valeurs inférieures, la racine positive se situe sous $0{,}001$. On abaisse alors la borne gauche : cela termine car $\partial_x f(0,t)=1/t-1>0$, tandis que $f(1,t)<0$. Le cas $t=0$ est un prolongement physique, non une évaluation de l’équation (2) en zéro.

La dérivée $\partial_x f(x,t)=(1-\tanh^2(x/t))/t-1$ est strictement décroissante pour $x>0$. Deux racines positives, en plus du zéro en 0, donneraient par le théorème de Rolle deux zéros distincts de cette dérivée. La racine positive est donc unique.

## Partie II — Recherche dans une base de données de matériaux magnétiques

### Q6
#### Solution

```sql
SELECT nom
FROM materiaux
WHERE t_curie < 500;
```

### Q7
#### Solution

```sql
SELECT f.nom_fournisseur, 4.5 * p.prix_kg AS prix_total
FROM prix AS p
JOIN fournisseurs AS f ON f.id_fournisseur = p.id_four
WHERE p.id_mat = 8713;
```

Le prix total est exprimé en euros. L’identifiant du nickel étant connu, la table `materiaux` n’est pas nécessaire.

### Q8
#### Solution

```sql
SELECT f.nom_fournisseur, 4.5 * p.prix_kg AS prix_total
FROM prix AS p
JOIN fournisseurs AS f ON f.id_fournisseur = p.id_four
WHERE p.id_mat = 8713
  AND p.prix_kg = (
      SELECT MIN(p2.prix_kg)
      FROM prix AS p2
      WHERE p2.id_mat = 8713
  );
```

La masse est fixée et strictement positive. Minimiser le prix au kilogramme minimise donc le montant à payer. **Toutes les offres de nickel au prix minimal sont conservées.**

### Q9
#### Solution

```sql
SELECT m.nom, AVG(p.prix_kg) AS prix_moyen
FROM materiaux AS m
JOIN prix AS p ON p.id_mat = m.id_materiau
GROUP BY m.id_materiau, m.nom
HAVING AVG(p.prix_kg) < 50;
```

La moyenne porte sur les offres existantes de chaque matériau. `HAVING` sélectionne les groupes après le calcul de leur moyenne.

## Partie III — Modèle microscopique d’un matériau magnétique

### Q10
#### Solution

```python
h = 100
n = h**2

def initialisation():
    return [1] * n
```

### Q11
#### Solution

La figure 3 montre des lignes uniformes de signe alterné, en commençant par une ligne de $+1$. Comme $h$ est pair, on répète le motif de deux lignes.

```python
def initialisation_anti():
    return ([1] * h + [-1] * h) * (h // 2)
```

Si l’on suit la description de l’alignement antiparallèle pour les voisins dans les deux directions, on obtient un damier. Dans ce cas, le spin de la ligne $r$ et de la colonne $c$ vaut $+1$ si $r+c$ est pair et $-1$ sinon.

### Q12
#### Solution

```python
def repliement(s):
    return [s[r * h:(r + 1) * h] for r in range(h)]
```

Chaque tranche contient les $h$ spins d’une ligne. Les calculs suivants utilisent exclusivement la liste unidimensionnelle.

### Q13
#### Solution

L’indice du site de ligne $r$ et de colonne $c$ est $rh+c$. On réduit modulo $h$ la coordonnée qui varie.

```python
def liste_voisins(i):
    r, c = i // h, i % h
    return [r * h + (c - 1) % h,       # gauche
            r * h + (c + 1) % h,       # droite
            ((r + 1) % h) * h + c,     # dessous
            ((r - 1) % h) * h + c]     # dessus
```

### Q14
#### Solution

```python
def energie(s):
    total = 0
    for i in range(n):
        for j in liste_voisins(i):
            total += s[i] * s[j]
    return -(total // 2)
```

Chaque liaison est comptée dans les deux sens ; `total` est donc pair. Le signe moins et la division par deux donnent l’énergie de l’équation (3) pour $J=1$.

### Q15
#### Solution

```python
def test_boltzmann(delta_e, T):
    if delta_e <= 0:
        return True
    if T == 0:
        return False
    return random() < exp(-delta_e / T)
```

Le paramètre `T` représente déjà $k_B T$ et est supposé non négatif. Pour un saut d’énergie positif, la comparaison au tirage uniforme donne la probabilité prescrite. À température nulle, le rejet de ce saut correspond à la limite de cette probabilité.

### Q16
#### Solution

Seules les liaisons issues de $i$ changent d’énergie. Pour chacune, la contribution passe de $-s_i s_j$ à $+s_i s_j$. Ainsi,

$$\boxed{\Delta E=2s_i\sum_{j\in V_i}s_j}$$

```python
def calcul_delta_e2(s, i):
    delta_e = 0
    for j in liste_voisins(i):
        delta_e = delta_e + 2 * s[i] * s[j]
    return delta_e
```

**`calcul_delta_e2` est la plus efficace** : quatre voisins donnent un temps $\Theta(1)$. `calcul_delta_e1` copie $n$ spins et calcule deux énergies globales, d’où un temps $\Theta(n)$ et un espace auxiliaire $\Theta(n)$.

### Q17
#### Solution

```python
def monte_carlo(s, T, n_tests):
    for _ in range(n_tests):
        i = randrange(n)
        delta_e = calcul_delta_e2(s, i)
        if test_boltzmann(delta_e, T):
            s[i] = -s[i]
```

La liste est modifiée en place. Chaque essai utilise la configuration laissée par le précédent.

### Q18
#### Solution

```python
def aimantation_moyenne(n_tests, T):
    s = initialisation()
    monte_carlo(s, T, n_tests)
    return sum(s) / n
```

Il s’agit de la moyenne **signée des spins de la configuration finale**.

### Q19
#### Solution

L’initialisation et la somme finale coûtent chacune $\Theta(n)$. Chaque essai coûte $\Theta(1)$, car il comporte un tirage d’indice, un calcul sur quatre voisins et un test d’acceptation. Le temps total est donc

$$\boxed{\Theta(n+n_{\mathrm{tests}})}$$

### Q20
#### Solution

**Oui, pour le même algorithme de sommation des interactions modifiées.** Un retournement affecterait $n-1$ liaisons au lieu de quatre. Le coût serait $\Theta(n)$ par essai, soit au total

$$\boxed{\Theta\bigl(n(1+n_{\mathrm{tests}})\bigr)}$$

Ce n’est pas une borne imposée à toute implémentation : dans le cas particulier où tous les couplages valent 1, on pourrait maintenir la somme $S$ des spins et obtenir la somme des autres spins par $S-s_i$, en temps constant.

### Q21
#### Solution

**L’augmentation de la température détruit l’ordre ferromagnétique à longue distance.** Un retournement qui augmente l’énergie est de plus en plus facilement accepté. À basse température, une orientation peut prédominer et l’aimantation spontanée est non nulle. Au-dessus de $T_C=2{,}269$ dans les unités de la simulation, le matériau est paramagnétique : sans champ extérieur, les deux orientations se compensent en moyenne. Une configuration finie peut néanmoins présenter une aimantation instantanée non nulle.

Dans la figure 5, les grandes plages de spins de même signe visibles à $T=0{,}5$ laissent place à un mélange beaucoup plus fin à $T=5$.

## Partie IV — Exploration des domaines de Weiss

### Q22
#### Solution

```python
def explorer_voisinage(s, i, weiss, num):
    weiss[i] = num
    for j in liste_voisins(i):
        if weiss[j] == -1 and s[j] == s[i]:
            explorer_voisinage(s, j, weiss, num)
```

À partir d’un site non affecté, le marquage en entrée d’appel empêche les retours cycliques. Le parcours atteint exactement les sites reliés au départ par un chemin de spins de même signe.

### Q23
#### Solution

La pile fournie est vide au départ. On marque au dépilement, conformément à l’énoncé.

```python
def explorer_voisinage_pile(s, i, weiss, num, pile):
    pile.append(i)
    while pile:
        k = pile.pop()
        if weiss[k] != -1:
            continue
        weiss[k] = num
        for j in liste_voisins(k):
            if weiss[j] == -1 and s[j] == s[k]:
                pile.append(j)
```

Un même site peut avoir été empilé par deux voisins avant son premier dépilement. Le test sur `weiss[k]` garantit que son voisinage n’est développé qu’une fois.

### Q24
#### Solution

```python
def construire_domaines_weiss(s):
    weiss = [-1] * n
    pile = []
    num = 0
    for i in range(n):
        if weiss[i] == -1:
            explorer_voisinage_pile(s, i, weiss, num, pile)
            num += 1
    return weiss
```

Le premier parcours part de l’indice 0 et étiquette tout son domaine par 0. Chaque nouveau départ est le premier indice encore libre d’un autre domaine ; les numéros sont donc consécutifs et tous les sites sont affectés.
