# Centrale-Supélec MP-PC-PSI-TSI — Informatique commune 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment mesurer une force que le dispositif ne donne pas directement ? L'expérience suit une bille attachée à l'extrémité d'un brin d'ADN. La dispersion des positions de la bille renseigne sur la traction ; la forme des anneaux de diffraction renseigne sur l'allongement. Le sujet confronte ensuite ces mesures à deux modèles mécaniques.

| Partie | Questions | Travail demandé |
|---|---|---|
| I — Fonctions utilitaires | Q1–Q3 | Écrire deux réductions statistiques et parcourir une structure imbriquée. |
| II — Mesures expérimentales | Q4–Q9 | Passer d'un tableau de pixels à un centre, à une fluctuation, puis à un profil. Justifier le coût du calcul. |
| III — Modèle du ver | Q10–Q19 | Ajuster une loi explicite, puis construire une méthode de Newton à partir de dérivées numériques. |
| IV — Chaine librement jointe | Q20–Q24 | Proposer un état aléatoire, accepter ou rejeter le changement, moyenner sur une fenêtre glissante. |

**Gestion des 3 heures.** Un découpage possible est de consacrer 15 minutes à la partie I, 40 à la partie II, 70 à la partie III, 40 à la partie IV et 15 à la relecture. Les traitements de Q4 à Q7, la traduction de la formule en Q10 et les projections de Q20–Q21 sont abordables indépendamment de la hessienne de Q19. Si Newton bloque, on peut donc passer à la simulation sans perdre le fil du sujet.

**Conventions de code.** Les tableaux sont des `np.ndarray`, les photos seuillées contiennent des 0 et des 1. Les fonctions sont écrites dans leur ordre d'utilisation. La caméra fournit `prendre_photo`, et `K_B` est la constante de Boltzmann dans des unités cohérentes avec les données. On reprend les importations de l'énoncé :

```python
import math
import numpy as np
import random
```

## Partie I — Fonctions utilitaires

Ces fonctions seront utilisées sur des données de natures différentes : coordonnées, mesures ou allongements simulés. Une même fonction de moyenne doit pouvoir lire une liste ou un vecteur sans y écrire.

### Q1
> [!INDICATION]
> Distinguer l'accumulation des valeurs de la normalisation finale. Quelle donnée faut-il connaître en plus de la somme ?

#### Solution

Pour une séquence non vide, la moyenne arithmétique attribue le même poids à chaque élément. `math.fsum(X)` lit les éléments et en calcule la somme en virgule flottante. On renvoie le quotient, sans affectation dans `X`.

```python
def moyenne(X):
    if len(X) == 0:
        raise ValueError("moyenne non définie pour une séquence vide")
    return math.fsum(X) / len(X)
```

Sur la liste du sujet, le numérateur vaut 10 et le dénominateur 4 : on obtient bien `2.5`. L'exception distingue une moyenne non définie d'une moyenne égale à zéro.

### Q2
> [!INDICATION]
> Relire les deux expressions de la variance. Laquelle permet de ne sommer que des quantités positives ou nulles ?

#### Solution

On effectue un premier parcours pour calculer $m$, puis un second pour sommer les écarts quadratiques :

$$\operatorname{Var}(X)=\frac{1}{n}\sum_{i=1}^n(x_i-m)^2.$$

```python
def variance(X):
    m = moyenne(X)
    return math.fsum((float(x) - m)**2 for x in X) / len(X)
```

Les quatre écarts de l'exemple sont $-1{,}5$, $-0{,}5$, $0{,}5$ et $1{,}5$. Les carrés totalisent 5 ; la division par 4 donne **1,25**. Si toutes les valeurs sont égales, la variance théorique est nulle.

> [!METHODE]
> La formule « moyenne des carrés moins carré de la moyenne » est exacte en mathématiques. En machine, pour des mesures proches les unes des autres mais loin de zéro, elle soustrait deux grands nombres presque égaux. Calculer les écarts avant de les élever au carré évite cette soustraction finale.

### Q3
> [!INDICATION]
> Un élément rencontré dans une séquence peut être de même nature que le problème entier. Comment reconnaître, au contraire, qu'il ne faut plus descendre ?

> [!INDICATION]
> Chercher une règle qui fonctionne aussi quand deux éléments voisins ne sont pas à la même profondeur.

#### Solution

La bonne distinction n'est pas « liste ou tableau » mais **nombre ou groupe d'éléments**. Un nombre donne sa propre contribution. Pour un groupe, la même fonction sait calculer la contribution de chacun de ses enfants : il reste à les additionner.

```python
import numbers

def somme(M):
    if isinstance(M, numbers.Number):
        return M
    return sum(somme(element) for element in M)
```

`numbers.Number` reconnaît en particulier les réels visés par l'indication. La terminaison sur une structure finie sans cycle vient du fait que chaque appel descend dans un élément de la structure. La correction se prouve en remontant : si chaque enfant fournit la somme de ses feuilles, la somme sur les enfants compte toutes les feuilles du parent, sans doublon. L'exemple donne **45**.

> [!PIEGE]
> Tester seulement `isinstance(M, list)` laisserait de côté les tuples et les tableaux. Utiliser deux ou trois boucles imbriquées fixerait à tort la profondeur.

## Partie II — Mesures expérimentales

On traite d'abord une photo à la fois, puis une série de positions. Il faut garder distincts le **barycentre des pixels d'un cliché** et le **barycentre des positions successives** : le premier sert à localiser la bille, le second à calculer ses fluctuations.

### II.A — Position de la bille

### Q4
> [!INDICATION]
> Construire d'abord le masque logique correspondant exactement à la condition de blancheur dans l'image inversée.

#### Solution

La comparaison NumPy d'un tableau avec un scalaire agit sur tous ses éléments. Le masque booléen est vrai là où le niveau de gris est strictement inférieur au seuil. Sa conversion en entiers donne le codage demandé.

```python
def seuillage(A, seuil):
    return (A < seuil).astype(int)
```

Le résultat a la même forme que `A`. Un pixel dont la valeur vaut exactement `seuil` produit `False`, puis 0. **L'image originale n'est pas modifiée.**

### Q5
> [!INDICATION]
> Si l'on avait écrit la liste de tous les couples d'indices des pixels blancs, quelles moyennes faudrait-il calculer ?

> [!INDICATION]
> Peut-on calculer ces moyennes sans conserver la liste des couples ? Distinguer l'étape géométrique de l'arrondi.

#### Solution

Tous les pixels blancs ont le même poids. Si $B$ est l'ensemble de leurs couples d'indices et $N$ son cardinal, le barycentre a pour première coordonnée la somme des indices de ligne divisée par $N$, et de même pour les colonnes. Il suffit donc de maintenir **trois entiers** : deux sommes et un effectif.

```python
def pixel_centre_bille(A):
    nombre = somme_i = somme_j = 0
    for (i, j), valeur in np.ndenumerate(A):
        if valeur == 1:
            nombre += 1
            somme_i += i
            somme_j += j
    if nombre == 0:
        raise ValueError("aucun pixel blanc")
    return round(somme_i / nombre), round(somme_j / nombre)
```

Pourquoi deux arrondis suffisent-ils ? Dans le carré de la distance au barycentre, l'écart de ligne au carré ne dépend pas de la colonne choisie, et réciproquement. On minimise donc chaque terme séparément. Une demi-unité peut donner deux choix également bons. Le pixel renvoyé **n'a pas lui-même à être blanc** : on localise un centre géométrique, pas le pixel blanc le plus proche de ce centre.

### Q6
> [!INDICATION]
> Écrire le traitement complet d'une seule acquisition, puis décider quelle opération doit être répétée pour obtenir des observations successives.

#### Solution

À chaque tour, la caméra renvoie un nouveau tableau ; `seuillage` le convertit, puis `pixel_centre_bille` le réduit à un couple. Seul ce couple doit rester en mémoire pour le résultat.

```python
def positions(n, seuil):
    return [pixel_centre_bille(seuillage(prendre_photo(), seuil))
            for _ in range(n)]
```

La liste est ordonnée dans le temps. Prendre un seul cliché avant la boucle et traiter ce cliché $n$ fois fournirait $n$ fois la même observation, et ne mesurerait pas le mouvement brownien.

### Q7
> [!INDICATION]
> Quelle est la position de référence dans la définition du déplacement : la position précédente ou une position d'équilibre ?

> [!INDICATION]
> Décomposer le carré de la distance dans les deux directions du capteur et suivre l'unité du résultat.

#### Solution

Soit $(\bar i,\bar j)$ la moyenne des couples d'indices. Contrairement à Q5, **on ne l'arrondit pas** : on ne cherche pas un pixel à renvoyer. Les composantes du déplacement physique d'une observation sont $t(i_s-\bar i)$ et $t(j_s-\bar j)$, au signe près selon l'orientation des axes. Le carré de la norme est la somme de leurs carrés. En prenant la moyenne :

$$\boxed{\left\langle\|\mathbf r-\bar{\mathbf r}\|^2\right\rangle=t^2\big(\operatorname{Var}(i)+\operatorname{Var}(j)\big)}$$

```python
def fluctuations(P, t):
    lignes = [i for i, j in P]
    colonnes = [j for i, j in P]
    return t**2 * (variance(lignes) + variance(colonnes))
```

Aucune hypothèse d'indépendance entre ligne et colonne n'est nécessaire : c'est l'expression de la norme dans deux directions orthogonales qui fait apparaître cette somme. Un contrôle simple consiste à déplacer toutes les positions d'un même vecteur : les écarts au barycentre, donc le résultat, doivent rester inchangés.

> [!PIEGE]
> Ne pas prendre la racine carrée. La grandeur utilisée ici est une **moyenne quadratique des écarts au sens de la moyenne de leurs carrés**, exprimée en longueur au carré, et non une distance en longueur.

### II.B — Allongement du brin d'ADN

### Q8
> [!INDICATION]
> Passer des deux indices du pixel à une seule grandeur qui caractérise sa position par rapport aux cercles concentriques.

> [!INDICATION]
> Une fois la bande d'un pixel identifiée, quelles sont les deux informations à y accumuler pour obtenir une proportion ? Examiner le sort du pixel le plus éloigné.

#### Solution

On mesure les distances entre **centres de pixels** : il n'est donc pas nécessaire de déterminer comment un cercle coupe la surface d'un pixel. On utilise le centre entier $(i_c,j_c)$ fourni par Q5. Pour répartir l'ensemble de l'image, choisissons comme rayon extérieur $R$ la distance au centre de pixel le plus éloigné. Celui-ci se trouve à un coin : on peut maximiser séparément l'écart de ligne et l'écart de colonne, puis prendre l'hypoténuse.

Découpons l'intervalle radial en $n$ bandes de largeur $R/n$. La bande d'indice $a$ commence à $aR/n$ et s'arrête avant $(a+1)R/n$, sauf la dernière, qui inclut $R$. Les portions des anneaux extérieures à l'image n'interviennent pas. Pour $R>0$, la conversion directe distance-indice est :

$$a(d)=\min\left(n-1,\left\lfloor\frac{nd}{R}\right\rfloor\right).$$

```python
def profil(A, n):
    if n < 1:
        raise ValueError("il faut au moins un anneau")
    hauteur, largeur = A.shape
    ic, jc = pixel_centre_bille(A)
    R = math.hypot(max(ic, hauteur - 1 - ic),
                   max(jc, largeur - 1 - jc))
    total = [0] * n
    blancs = [0] * n
    for (i, j), valeur in np.ndenumerate(A):
        d = math.hypot(i - ic, j - jc)
        a = min(n - 1, int(n * d / R)) if R > 0 else 0
        total[a] += 1
        blancs[a] += int(valeur)
    return [blancs[a] / total[a] if total[a] else 0.0
            for a in range(n)]
```

Comme la distance est positive ou nulle, `int` effectue ici la partie entière. La limitation à `n - 1` traite le bord extérieur. Le cas $R=0$ correspond à une image d'un seul pixel. Enfin, si le découpage est si fin qu'une bande ne contient aucun centre de pixel, son quotient n'est pas défini : le code convient de renvoyer `0.0` dans cette case. Cette convention ne transforme pas une bande vide en mesure ; en pratique on choisit des bandes peuplées.

**Choix du domaine radial.** Le texte ne fixe pas de rayon extérieur numérique. Si une calibration est établie **uniquement sur des anneaux complets**, on peut plutôt prendre pour $R$ la plus petite distance du centre aux lignes ou colonnes de bord et ignorer les pixels pour lesquels $d>R$. Le reste du comptage ne change pas. Il importe surtout d'utiliser le **même découpage** pour la calibration et pour la mesure.

> [!METHODE]
> Contrôle du profil calculé sur toute l'image : la somme des effectifs `total` doit valoir `A.size`. Pour un seul anneau, le résultat doit être la proportion de blancs de l'image entière.

### Q9
> [!INDICATION]
> Compter séparément les opérations qui dépendent du nombre de pixels et celles qui dépendent seulement du nombre de bandes. Sont-elles dans des boucles imbriquées ?

#### Solution

- La recherche du centre par Q5 parcourt $p^2$ cases.
- Le second parcours effectue une distance, un calcul d'indice et deux mises à jour par case. Il n'y a **pas de recherche parmi les $n$ anneaux**.
- Les deux listes de compteurs sont créées, puis le résultat est construit, en temps proportionnel à $n$.

On obtient donc :

$$\boxed{T(p,n)=\Theta(p^2+n)}$$

Si $n$ est fixé, la complexité est quadratique en $p$, c'est-à-dire linéaire en nombre de pixels. Hors image, l'espace nécessaire est en $\Theta(n)$. Un autre programme qui reparcourrait toute l'image pour chaque anneau aurait un coût différent : la complexité doit se rapporter au **code effectivement écrit**.

### II.C — Synthèse

Le seuillage est commun aux deux mesures, mais les étapes suivantes ne sont pas interchangeables. En Q7, on étudie **plusieurs positions dans le temps** pour accéder aux fluctuations. En Q8, on étudie une **répartition spatiale dans un cliché** pour accéder à la cote après calibration. En changeant la force, on constitue le tableau expérimental de la partie suivante.

## Partie III — Modèle du ver

Le modèle donne ici une force pour un allongement connu. Le premier problème est de présenter les données à une bibliothèque de moindres carrés. Le second est de comprendre le calcul numérique d'un minimum, d'abord le long d'un axe, puis dans le plan des deux paramètres.

### III.A — Calcul des paramètres

### Q10
> [!INDICATION]
> Repérer le rapport sans dimension qui apparaît plusieurs fois dans (III.1). Que devient une opération arithmétique quand ce rapport est un vecteur NumPy ?

#### Solution

En posant $u=z/L_0$, le terme non linéaire est l'inverse de $4(1-u)^2$. Comme `z` est un vecteur NumPy, `u` en est un de même taille. Sommes, produits, puissances et quotients de la formule s'appliquent élément par élément.

```python
def force(z, Lp, L0, T):
    u = z / L0
    return (K_B * T / Lp) * (1 / (4 * (1 - u)**2) - 0.25 + u)
```

Deux contrôles de transcription : pour $z=0$, la parenthèse s'annule ; pour $z$ tendant vers $L_0$ par valeurs inférieures, elle tend vers $+\infty$. Une parenthèse mal placée dans le dénominateur peut faire disparaître cette divergence. Le facteur $k_BT/L_p$ a la dimension d'une force.

### Q11
> [!INDICATION]
> Lire la signature que `curve_fit` impose à la fonction modèle. Parmi les arguments de `force`, distinguer la variable indépendante, les inconnues et la grandeur connue.

> [!INDICATION]
> Vérifier le sens des deux colonnes avant de les passer à l'ajustement.

#### Solution

Pour la mesure $i$, on connaît $z_i$, $F_i$ et la température de l'expérience. L'écart à minimiser par rapport aux deux longueurs est

$$E(L_p,L_0)=\sum_i\big(F_i-\operatorname{force}(z_i,L_p,L_0,T)\big)^2.$$

`modele` a précisément un premier argument indépendant suivi de deux paramètres à ajuster. Définie à l'intérieur de `ajusteWLC`, elle peut lire `T` sans le proposer à l'optimiseur. La notation `Fz[:, 1]` extrait la colonne des allongements, toutes lignes confondues.

```python
from scipy.optimize import curve_fit

def ajusteWLC(Fz, T):
    def modele(z, Lp, L0):
        return force(z, Lp, L0, T)

    popt, _ = curve_fit(modele, Fz[:, 1], Fz[:, 0])
    return float(popt[0]), float(popt[1])
```

Le premier résultat de `curve_fit` est le vecteur des paramètres ajustés ; le second estime leur covariance et n'est pas demandé. L'appel est celui de la documentation abrégée du sujet. Pour exploiter des données réelles, on surveillerait aussi l'échelle des paramètres et l'initialisation ; sur la branche physique, il faut $L_p>0$ et $L_0>\max_i z_i$. Une convergence locale de l'ajustement n'est pas une preuve d'optimalité globale.

### III.B — Algorithme de minimum local

### III.B.1) Implantation d'un algorithme de minimisation 1D

### Q12
> [!INDICATION]
> Séparer les bits qui règlent l'ordre de grandeur de ceux qui règlent la précision à ordre de grandeur fixé. Quelle particularité a le premier chiffre d'un binaire normalisé ?

#### Solution

Un flottant binaire normalisé s'écrit, au signe près, sous la forme $1{,}b_1\ldots b_{52}$ en base 2, multipliée par une puissance de deux. Le 1 de tête n'a pas à être stocké. On a donc une **précision de 53 bits**, et l'espacement entre 1 et le flottant immédiatement supérieur est $2^{-52}$.

Pour convertir une précision binaire en ordre de grandeur décimal, on utilise le logarithme décimal :

$$53\log_{10}2\simeq15{,}95.$$

On parle ainsi **d'environ 16 chiffres significatifs**, ou de **15 chiffres décimaux garantis** pour les nombres de la plage normalisée. Les 11 bits d'exposant permettent de coder des valeurs très grandes ou très petites ; ils ne rendent pas plus précis les chiffres d'un nombre voisin de 1.

### Q13
> [!INDICATION]
> Dessiner mentalement les deux points de la sécante pour la première valeur de $h$. Pour la seconde, examiner d'abord la représentation de leurs abscisses en machine.

> [!INDICATION]
> Identifier une erreur qui diminue quand le pas diminue et une autre que la division par le pas peut amplifier.

#### Solution

Pour $h=1$, les évaluations ont lieu en 0 et en $2x$. Si $x\ne0$, la formule donne une pente sur un intervalle entier ; sans hypothèse particulière sur $\phi$, elle peut différer sensiblement de la pente locale en $x$.

À l'autre extrême, $10^{-16}$ est inférieur à la moitié de l'espacement entre 1 et le flottant suivant. Ainsi, `1.0 + 1e-16` s'arrondit à 1. Il n'est pas nécessaire que les deux abscisses arrondies soient toujours identiques pour que le calcul soit mauvais : il suffit que leur écart soit mal représenté, ou que les deux valeurs de $\phi$ perdent l'essentiel de leurs chiffres utiles lors de la soustraction.

Pour une fonction assez régulière, l'approximation centrée a une erreur de troncature quadratique en $h$ à $x$ fixé. Pour des quantités d'échelles comparables à 1, l'arrondi sur les valeurs soustraites se traduit typiquement par une erreur de l'ordre de $\varepsilon_{\rm mach}/h$ dans le quotient. Équilibrer ces deux termes conduit à l'ordre de grandeur

$$h\sim\varepsilon_{\rm mach}^{1/3}.$$

Avec l'espacement $2^{-52}$, la racine cubique est de l'ordre de quelques millionièmes : **$h=10^{-5}$ est un choix raisonnable**. Ce n'est pas un pas universel : la taille de $\phi$ et de ses dérivées intervient dans les constantes d'erreur.

### Q14
> [!INDICATION]
> Réécrire les deux abscisses de (III.2) comme « point central plus ou moins un déplacement ». Vérifier où le dénominateur pourrait s'annuler.

#### Solution

Le déplacement est $xh$. Pour $x<0$, utiliser à la place la distance positive $|x|h$ échange simplement les deux points et le signe du dénominateur, sans changer la pente. On isole dans `demi_pas` une convention nécessaire pour la suite : à l'origine, le pas relatif de l'énoncé est nul, donc on utilise un **pas absolu** $h$ dans l'unité choisie pour la coordonnée.

```python
def demi_pas(x, h):
    if h <= 0:
        raise ValueError("h doit être strictement positif")
    return abs(x) * h if x != 0 else h

def derive(phi, x, h):
    d = demi_pas(x, h)
    return (phi(x + d) - phi(x - d)) / (2 * d)
```

La distance totale entre les deux abscisses est `2 * d`. Par exemple, en arithmétique exacte, une fonction affine est dérivée exactement par cette formule : le numérateur est sa pente multipliée par cette distance.

### Q15
> [!INDICATION]
> Écrire les deux développements de Taylor autour de $x$. Quelle combinaison fait disparaître la dérivée première tout en conservant le terme quadratique ?

#### Solution

Dans les deux développements, le terme de degré un change de signe, tandis que le terme de degré deux garde le même signe :

$$\phi(x\pm d)=\phi(x)\pm d\phi'(x)+\frac{d^2}{2}\phi''(x)+o(d^2).$$

En additionnant puis en retirant deux fois la valeur centrale, on obtient la formule à trois points :

$$\boxed{\phi''(x)\simeq\frac{\phi(x+d)-2\phi(x)+\phi(x-d)}{d^2}}$$

```python
def derive_seconde(phi, x, h):
    d = demi_pas(x, h)
    centre = phi(x)
    return ((phi(x + d) - centre) + (phi(x - d) - centre)) / d**2
```

**Contrôle.** Pour une fonction affine, les deux différences du numérateur sont opposées : la dérivée seconde calculée en arithmétique exacte est bien nulle. Pour une fonction quadratique, le numérateur est exactement proportionnel à $d^2$.

> [!PIEGE]
> Le dénominateur est le carré du **déplacement effectif** `d`, pas simplement `h**2`. Comme on divise par un carré, les arrondis peuvent être encore plus sensibles que pour la dérivée première.

### Q16
> [!INDICATION]
> Newton sert à annuler une fonction. De quelle fonction un minimum intérieur de $\phi$ est-il un zéro ?

> [!INDICATION]
> Prévoir séparément le test d'arrêt, le calcul du pas et la vérification de la nature du point trouvé.

#### Solution

On cherche une racine de $g=\phi'$. La tangente à $g$ au point courant a pour pente $\phi''(x)$. Son intersection avec l'axe horizontal donne le nouvel itéré :

$$x_{\rm suivant}=x-\frac{\phi'(x)}{\phi''(x)}.$$

Les deux fonctions précédentes estiment le numérateur et le dénominateur. Quand le résidu est sous le seuil demandé, une courbure positive est l'indication attendue pour un minimum non dégénéré.

```python
def min_local(phi, x0, h):
    x = float(x0)
    for _ in range(100):
        g = derive(phi, x, h)
        a = derive_seconde(phi, x, h)
        if abs(g) < 1e-7:
            if a > 0:
                return x
            raise ValueError("minimum non dégénéré non confirmé")
        if a == 0:
            raise ArithmeticError("courbure nulle pour le pas de Newton")
        x -= g / a
    raise RuntimeError("Newton n'a pas convergé dans la limite fixée")
```

Le plafond de 100 tours évite une boucle indéfinie ; il ne permet jamais de déclarer à lui seul la convergence. Newton ne trouve pas forcément un minimum à partir d'un point arbitraire. Un maximum annule lui aussi $\phi'$, et une courbure nulle ne permet pas de conclure par le test du second ordre. Le code est destiné à un **minimum non dégénéré avec une initialisation convenable**. Enfin, le résidu contrôlé est numérique : sans borne sur l'erreur de dérivation, il ne certifie pas une inégalité stricte sur la dérivée exacte.

> [!PIEGE]
> L'itération `x -= phi(x) / derive(phi, x, h)` chercherait un zéro de la **valeur** de $\phi$. Décaler verticalement $\phi$ changerait alors la réponse, alors que ses minima n'ont pas bougé.

### III.B.2) Implantation d'un algorithme de minimisation 2D

### Q17
> [!INDICATION]
> Écrire une seule fois le plan tangent à la surface d'une fonction quelconque de deux variables. Utiliser ensuite les deux choix de fonction du sujet.

> [!INDICATION]
> À l'intersection demandée, quelle est la valeur de la hauteur ? Regrouper les coefficients des deux déplacements horizontaux.

#### Solution

Posons $a=(x_0,y_0)^{\mathsf T}$. Pour une fonction $g$, l'équation du plan tangent est sa fonction affine d'approximation :

$$z=g(a)+\partial_x g(a)(x-x_0)+\partial_y g(a)(y-y_0).$$

Le point cherché a une hauteur nulle et il est sur les **deux** plans. Écrivons donc cette équation pour $g_x$, puis pour $g_y$, avec les mêmes déplacements. En empilant les coefficients, il vient

$$\begin{pmatrix}-g_x(a)\\-g_y(a)\end{pmatrix}=J(a)\begin{pmatrix}x_1-x_0\\y_1-y_0\end{pmatrix}.$$

La matrice des coefficients est

$$\boxed{J(a)=D(\nabla G)(a)}$$

avec, explicitement,

$$J(a)=\begin{pmatrix}\partial_x g_x(a)&\partial_y g_x(a)\\\partial_x g_y(a)&\partial_y g_y(a)\end{pmatrix}.$$

Les **lignes** sont les équations des deux plans et les **colonnes** correspondent aux déplacements en $x$ et en $y$. Chaque $g$ étant déjà une dérivée première de $G$, c'est la hessienne de $G$. Si elle est inversible, on connaît un unique déplacement vers l'intersection. Cette intersection annule les deux **approximations affines** du gradient ; en général elle n'annule pas encore le vrai gradient, d'où l'itération.

### Q18
> [!INDICATION]
> Pour calculer une dérivée partielle, imaginer une coupe de la surface par un plan dans lequel une des coordonnées est constante.

#### Solution

Sur la coupe horizontale en coordonnées $(u,y)$, on dispose d'une fonction d'une seule variable $u$ ; la pente au point $u=x$ est la première dérivée partielle. L'autre coupe donne la seconde. `lambda` permet de passer ces fonctions à Q14, en construisant pour `G` le vecteur de deux nombres attendu.

```python
def grad(G, X, h):
    x, y = X
    gx = derive(lambda u: G(np.array([u, y])), x, h)
    gy = derive(lambda v: G(np.array([x, v])), y, h)
    return np.array([gx, gy])
```

Le vecteur renvoyé est ordonné comme `X`. Déplacer simultanément les deux coordonnées ne donnerait qu'une dérivée **directionnelle** et ne permettrait pas de lire séparément les deux composantes demandées.

### Q19
> [!INDICATION]
> Identifier les dérivées secondes pour lesquelles la formule à trois points de Q15 suffit. Pour l'autre, différencier dans une direction une pente estimée dans l'autre direction.

> [!INDICATION]
> La relation de Q17 est un système linéaire pour le déplacement. Réfléchir au signe du second membre et au test qui impose la tolérance sur les deux composantes.

#### Solution

Notons $d_x$ et $d_y$ les deux demi-pas. Les coefficients diagonaux de la hessienne sont obtenus en restant sur une coupe, comme en Q18. Pour le coefficient mixte, on évalue une pente selon $y$ à droite de $x$, une autre à gauche, puis on fait la différence des pentes. En notant $G_{\pm,\pm}$ les valeurs aux quatre points $(x\pm d_x,y\pm d_y)$ avec les signes correspondants, on trouve

$$\partial_x\partial_yG(x,y)\simeq\frac{(G_{+,+}-G_{+,-})-(G_{-,+}-G_{-,-})}{4d_xd_y}.$$

L'égalité des dérivées croisées pour une fonction de classe $C^2$ permet de ne calculer qu'un terme mixte. La fonction auxiliaire `hessienne` renvoie la matrice symétrique ainsi constituée.

```python
def hessienne(G, X, h):
    x, y = X
    dx, dy = demi_pas(x, h), demi_pas(y, h)

    def f(u, v):
        return G(np.array([u, v]))

    xx = derive_seconde(lambda u: f(u, y), x, h)
    yy = derive_seconde(lambda v: f(x, v), y, h)
    xy = ((f(x + dx, y + dy) - f(x + dx, y - dy))
          - (f(x - dx, y + dy) - f(x - dx, y - dy))) / (4 * dx * dy)
    return np.array([[xx, xy], [xy, yy]])
```

Pour le pas de Newton, `np.linalg.solve(H, g)` renvoie le vecteur $s$ qui vérifie $Hs=g$. Il faut donc **soustraire** ce vecteur au point courant. On exige que le maximum des valeurs absolues des composantes de `g` soit strictement inférieur au seuil. À l'arrêt, pour une matrice symétrique de taille deux, un premier coefficient diagonal positif et un déterminant positif caractérisent une matrice définie positive.

```python
def min_local_2D(G, X0, h):
    X = np.array(X0, dtype=float)
    for _ in range(100):
        g = grad(G, X, h)
        H = hessienne(G, X, h)
        if max(abs(g[0]), abs(g[1])) < 1e-7:
            if H[0, 0] > 0 and np.linalg.det(H) > 0:
                return X
            raise ValueError("minimum non dégénéré non confirmé")
        X = X - np.linalg.solve(H, g)
    raise RuntimeError("Newton n'a pas convergé dans la limite fixée")
```

Une matrice singulière empêche `solve` de calculer un pas unique. Une matrice inversible, à elle seule, ne certifie pas un minimum : un point selle peut aussi avoir une hessienne inversible. Le contrôle final de courbure vise les minima non dégénérés, avec les limites de la différenciation numérique déjà rencontrées en Q16.

> [!METHODE]
> Pour appliquer cette construction à l'ajustement, les deux coordonnées de `X` représentent les **paramètres** $L_p$ et $L_0$. La fonction à minimiser est la somme des carrés des résidus de force, pas la force elle-même. Les valeurs expérimentales de $z$ et la température restent fixées dans cette fonction.

## Partie IV — Modèle de la chaine librement jointe

On change de sens de calcul : la force est imposée et l'allongement résulte d'une succession d'états. À chaque itération, il existe un état **proposé** et un état **retenu**. La distinction est essentielle pour construire la moyenne finale.

### IV.A — Modélisation plane

### Q20
> [!INDICATION]
> Partir du tirage uniforme de `random.random` et chercher comment changer son intervalle. Lancer le tirage au bon niveau de la boucle.

#### Solution

Si $U$ est uniforme dans $[0,1[$, un changement d'échelle suivi d'une translation donne une orientation uniforme sur un tour. On refait le tirage pour chaque segment, puisque l'état initial n'impose aucune corrélation d'orientation.

```python
def conformation(n):
    return [math.pi * (2 * random.random() - 1) for _ in range(n)]
```

La liste comporte $n$ angles en radians dans $[-\pi,\pi[$. Tirer un seul angle, puis répéter cette valeur $n$ fois, ferait démarrer la chaine entièrement alignée.

### Q21
> [!INDICATION]
> L'énoncé demande une longueur dans une direction donnée. Construire le vecteur entre les deux extrémités en additionnant les vecteurs des segments, puis projeter.

#### Solution

Les angles sont déjà mesurés par rapport à la direction **fixe de la force** : ce ne sont pas des rotations successives à cumuler. Le segment $i$ apporte une projection $l\cos\theta_i$. Par linéarité de la projection :

$$\boxed{z=l\sum_{i=0}^{n-1}\cos\theta_i}$$

```python
def allongement(theta, l):
    return l * math.fsum(math.cos(angle) for angle in theta)
```

Si tous les angles sont nuls, on obtient $nl$, la longueur totale de la chaine. Une conformation repliée peut avoir un $z$ négatif : il ne faut prendre ni la valeur absolue de chaque contribution, ni celle du résultat. Cela changerait l'énergie mécanique utilisée ensuite.

### Q22
> [!INDICATION]
> Déterminer les emplacements possibles du bloc en plaçant d'abord son dernier élément. Pourquoi faudra-t-il disposer encore de l'ancienne conformation après le tirage ?

#### Solution

Si `debut` est l'indice de départ, le dernier indice modifié est `debut + k - 1`. Pour qu'il reste au plus égal à `n - 1`, `debut` peut aller jusqu'à `n - k` **inclus**. La deuxième borne de `randrange`, en revanche, est exclue. On tire le bloc d'un seul tenant et on remplace sa tranche par $k$ nouveaux angles uniformes.

```python
def nouvelle_conformation(theta, k):
    n = len(theta)
    if not 0 <= k <= n:
        raise ValueError("longueur de bloc invalide")
    debut = random.randrange(0, n - k + 1)
    proposition = list(theta)
    proposition[debut:debut + k] = conformation(k)
    return proposition
```

Le cas $k=n$ permet de vérifier les bornes : le seul début est alors 0. Les indices ne bouclent pas de la fin vers le début, car on modifie un bloc de la chaine **linéaire**.

> [!PIEGE]
> `proposition = theta` ne copie pas les angles. Une modification en place détruirait alors le précurseur ; même une décision de rejet ne permettrait plus de le restaurer. `list(theta)` crée ici une nouvelle liste de scalaires.

### IV.B — Critère de Metropolis Monte Carlo (MMC)

### Q23
> [!INDICATION]
> Avant de programmer l'exponentielle, tester le signe de la différence d'énergie sur une proposition qui augmente l'allongement dans le sens de la traction.

> [!INDICATION]
> Comment transformer un nombre compris entre 0 et 1 en une décision aléatoire ayant exactement cette probabilité d'acceptation ?

#### Solution

La nouvelle énergie moins l'ancienne s'écrit

$$\Delta E=(-Fz_B)-(-Fz_A)=F(z_A-z_B).$$

Si l'allongement augmente sous une traction positive, l'énergie baisse : la proposition est acceptée. Si l'énergie augmente, on l'accepte quand un uniforme de $[0,1[$ est inférieur à la probabilité de Metropolis. À énergies égales, la formule donne 1 ; on peut traiter ce cas avec la baisse d'énergie.

```python
def accepte(delta_E, T):
    if delta_E <= 0:
        return True
    return random.random() < math.exp(-delta_E / (K_B * T))

def selection_conformation(thetaA, thetaB, F, l, T):
    zA = allongement(thetaA, l)
    zB = allongement(thetaB, l)
    return thetaB if accepte(F * (zA - zB), T) else thetaA
```

La fonction `accepte` prend la **variation proposée moins courante**, pas les deux conformations. Cela permettra de réutiliser la décision sans recalculer des allongements connus. Pour $T>0$, l'exponentielle n'est évaluée que lorsque son exposant est négatif : le nombre comparé au tirage est alors bien une probabilité. En cas de rejet, c'est **l'ancienne conformation** qui est renvoyée.

### IV.C — Implantation de la simulation

### Q24
> [!INDICATION]
> Décrire un tour de simulation en trois temps : proposer, décider, observer. À quel moment la valeur à placer dans la statistique est-elle connue ?

> [!INDICATION]
> Chercher une structure qui oublie automatiquement l'observation la plus ancienne. Quand a-t-on le droit de tester la variance pour la première fois ?

#### Solution

On garde `theta` et `z`, état et allongement **courants**. L'allongement `zp` de la proposition n'est calculé qu'une fois. La décision de Q23 met éventuellement à jour le couple courant ; même si elle ne le modifie pas, **une itération a eu lieu**. On inscrit donc `z` dans la fenêtre après la décision, en dehors du `if`.

```python
from collections import deque

def monte_carlo(F, n, l, T, k, epsilon):
    if epsilon <= 0:
        raise ValueError("epsilon doit être strictement positif")
    theta = conformation(n)
    z = allongement(theta, l)
    derniers = deque(maxlen=500)
    while True:
        proposition = nouvelle_conformation(theta, k)
        zp = allongement(proposition, l)
        if accepte(F * (z - zp), T):
            theta, z = proposition, zp
        derniers.append(z)
        if len(derniers) == 500 and variance(derniers) < epsilon:
            return moyenne(derniers)
```

`deque(maxlen=500)` est une file bornée : quand elle est pleine, insérer à droite retire automatiquement l'élément le plus ancien, à gauche. Après $s$ tours, elle contient donc exactement les $\min(s,500)$ dernières observations. Le test est autorisé à partir du 500e tour. La variance est celle de Q2, avec le diviseur 500, et le seuil $\varepsilon$ est une **longueur au carré**. On renvoie la moyenne de cette même fenêtre, pas la dernière observation.

Le stockage ne grandit pas avec le nombre de tours : il suffit de la conformation courante, de la proposition et d'au plus 500 nombres pour les statistiques. La variance peut ici être recalculée sur la fenêtre, dont la taille est fixée. Le critère demandé est opérationnel, non une preuve d'équilibre statistique : par exemple, de nombreux rejets consécutifs réduisent la variance observée sans signifier que toutes les conformations pertinentes ont été explorées.

> [!PIEGE]
> Si l'on enregistre seulement les propositions acceptées, on supprime le temps passé dans un état lors des rejets. Si l'on teste la variance dès la première valeur, elle vaut zéro et la simulation s'arrête aussitôt. Les deux erreurs changent la grandeur estimée.

## Bilan

Trois contrôles permettent de relire une copie sur ce sujet :

1. **Que compte le dénominateur ?** La variance utilise le nombre d'observations, le profil le nombre de pixels de l'anneau considéré, la simulation les 500 derniers états observés. Ni le nombre total de pixels ni le nombre de propositions acceptées ne peuvent se substituer à ces effectifs.
2. **Quelle fonction doit s'annuler ?** Un minimum se cherche par l'annulation d'une dérivée, puis d'un gradient en dimension deux. La courbure intervient à la fois dans le pas de Newton et dans l'interprétation d'un point stationnaire.
3. **Quel objet doit rester intact ?** On ne modifie pas les données pour en calculer une statistique, ni la conformation courante pour fabriquer une proposition susceptible d'être rejetée.

Les méthodes se transposent au-delà de l'ADN : le classement radial est un histogramme avec deux compteurs par classe ; la hessienne généralise le dénominateur de Newton en une dimension ; la fenêtre glissante permet de traiter un flux d'observations sans mémoriser tout son historique.
