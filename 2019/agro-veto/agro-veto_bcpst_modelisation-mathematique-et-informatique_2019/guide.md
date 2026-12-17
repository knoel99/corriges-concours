# Agro-Véto BCPST — Modélisation mathématique et informatique 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## 1 — Ajustement d’une parabole

> [!INDICATION]
> Écrivez le résidu de la ligne $i$. Ses dérivées par rapport aux coefficients sont les opposées des trois entrées de cette ligne dans $T$.

**1a–b.** On cherche la parabole $t\mapsto a+bt+ct^2$ qui minimise la somme des carrés des écarts verticaux aux observations. Posons $r_i=y_i-a-bt_i-ct_i^2$. La fonction $F=\sum_i r_i^2$ est polynomiale et donc dérivable. Ses dérivées partielles valent respectivement $-2\sum_i r_i$, $-2\sum_i t_ir_i$, $-2\sum_i t_i^2r_i$.

**2a–b et 3.** Par multiplication ligne par colonne, $(Y-T\beta)_i=r_i$. Les trois dérivées sont les produits scalaires de $-2(Y-T\beta)$ avec les colonnes $(1)_i$, $(t_i)_i$ et $(t_i^2)_i$ de $T$. Leur nullité équivaut donc à $T^{\mathsf T}(Y-T\widehat\beta)=0$, d’où $T^{\mathsf T}T\widehat\beta=T^{\mathsf T}Y$.

**4a–d.** Si $Au=0$, alors $A^{\mathsf T}Au=0$. Réciproquement, si $A^{\mathsf T}Au=0$, le produit scalaire avec $u$ donne $\|Au\|^2=0$, donc $Au=0$. Les deux noyaux sont égaux. Le théorème du rang sur leur espace de départ commun $\mathbb R^p$ donne dans chaque cas « dimension du noyau + rang » égale à $p$. Ainsi $A^{\mathsf T}A$ est inversible exactement lorsque $A$ est de rang $p$, c’est-à-dire lorsque ses colonnes sont indépendantes.

**5.** $\widehat\beta=(T^{\mathsf T}T)^{-1}T^{\mathsf T}Y$. Ici $T\beta=0$ imposerait au polynôme de degré au plus 2 de s’annuler en au moins trois instants distincts. Il serait identiquement nul. Le rang de $T$ vaut donc 3.

## 2 — Inversion par opérations sur les lignes

> [!INDICATION]
> Les opérations s’appliquent à toute la largeur de la matrice augmentée, y compris au bloc qui deviendra l’inverse.

**1.** Réponses a, b, c, d : **faux, faux, faux, vrai**. La matrice résultante est $(A\mid 0)$ de taille $n\times 2n$, car les deux indices des boucles prennent bien les valeurs de 0 à $n-1$. L’inversibilité de $A$ exclut une matrice entièrement nulle.

**2a–c.** La fonction `multip` remplace $L_i$ par $cL_i$. L’addition et l’échange se programment ainsi. La copie de la première ligne évite qu’une vue de NumPy soit écrasée par l’affectation suivante.

```python
import numpy as np


def ajout(M, i, j, c):
    for k in range(M.shape[1]):
        M[i, k] += c * M[j, k]


def permut(M, i, j):
    temporaire = M[i].copy()
    M[i] = M[j]
    M[j] = temporaire
```

**3.** Le test strict conserve la première occurrence du maximum, donc le plus petit indice qui convient.

```python
def rang_pivot(M, j):
    r = j
    for i in range(j + 1, M.shape[0]):
        if abs(M[i, j]) > abs(M[r, j]):
            r = i
    return r
```

**4a–b.** Il y a trois affichages, un après chaque étape de pivot. Ce sont successivement

$$
\begin{pmatrix}-6&0&12\\0&2&8\\0&1&-1\end{pmatrix},\qquad
\begin{pmatrix}-6&0&12\\0&2&8\\0&0&-5\end{pmatrix},\qquad
\begin{pmatrix}-6&0&12\\0&2&8\\0&0&-5\end{pmatrix}.
$$

Le premier échange place $-6$ en tête. L’addition de la moitié de cette ligne à la suivante donne $(0,2,8)$. Le deuxième pivot annule le coefficient 1 en dessous de 2. Le dernier pivot n’a aucune ligne sous lui. En général cette élimination triangule le premier bloc carré avec choix du pivot de plus grand module parmi les lignes disponibles.

**5a–b.** Après la normalisation déjà donnée dans l’énoncé, terminer `reduire` avec ces lignes :

```python
    for j in range(n - 1, 0, -1):
        for k in range(j - 1, -1, -1):
            ajout(M, k, j, -M[k, j])
```

Elles annulent les coefficients au-dessus de chaque pivot, de droite à gauche. Le premier bloc carré devient l’identité.

**6a–d.** La matrice augmentée part de $(A\mid I)$. Si $E$ est le produit des matrices d’opérations élémentaires utilisées, elle devient $(EA\mid E)=(I\mid A^{-1})$. C’est la méthode de Gauss-Jordan avec pivot partiel. Les noms `initialisation` et `reduire` désignent les fonctions de l’énoncé complétées ci-dessus.

```python
def augmenter(A):
    M = initialisation(A)
    n = A.shape[0]
    for i in range(n):
        M[i, n + i] = 1
    return M


def inverser(A):
    n = A.shape[0]
    M = augmenter(A)
    reduire(M)
    return M[:, n:].copy()
```

## 3 — Bilan de la hauteur du lac

> [!INDICATION]
> Pendant un apport constant $u$, la hauteur tend vers $u/k$. Après cet apport, sa valeur finale décroît exponentiellement en l’absence de nouvelle entrée.

**1.** Avec $x(0)=0$, la solution de $x'+kx=1$ est $x(t)=(1-e^{-kt})/k$ pour $t\ge0$, comme le donne l’intégration de $(e^{kt}x)'=e^{kt}$.

**2a–b.** $h(t)-h(t-\Delta)$ vaut 1 sur $[0,\Delta[$ et 0 ailleurs. Jusqu’à $\Delta$ la réponse est celle de la question 1, avec valeur continue $x(\Delta)=(1-e^{-k\Delta})/k$. Après $\Delta$ elle devient $x(\Delta)e^{-k(t-\Delta)}$, en accord avec l’expression admise.

**3–4.** Pour un apport $u_i$ limité à $[t_{i-1},t_i[$, la solution part de zéro, atteint $u_i(1-e^{-k\Delta})/k$ en $t_i$, puis se multiplie par $e^{-k(t-t_i)}$. Par linéarité, en présence d’apports successifs on somme les contributions déjà reçues :

$$
x(t_i)=\frac{1-e^{-k\Delta}}k\sum_{j=1}^i u_j e^{-k(t_i-t_j)}.
$$

**5–6.** Poser $\ell=i-j$, $\Phi=e^{-k\Delta}$ et $\nu=(1-\Phi)/k$. On obtient $x(t_i)=\nu\sum_{\ell=0}^{i-1}u_{i-\ell}\Phi^\ell$. La suite des puissances géométriques est positive, décroissante et tend vers zéro. Le niveau combine les entrées passées, avec un poids d’autant plus faible que l’apport est ancien.

## 4 — Processus stationnaires

**1a–b.** Pour $p=0$, $\operatorname{Cov}(Z_n,Z_{n+p})=\sigma^2$. Pour $p>0$, l’indépendance donne une covariance nulle. L’espérance $m$ est constante et la covariance ne dépend que du décalage. Le processus est stationnaire au sens de l’énoncé.

**2a–c.** $X_n=W_n+\theta W_{n-1}$ est centré. En développant le produit, seuls les termes d’indices égaux ont une espérance non nulle. On trouve $\gamma_X(0)=(1+\theta^2)\sigma^2$, $\gamma_X(1)=\theta\sigma^2$ et $\gamma_X(p)=0$ pour $p\ge2$. Le processus est donc également stationnaire.

**3a–b.** L’espérance commune $m$ vérifie $m-\phi m=0$, donc $m=0$. En multipliant la récurrence par $X_n$ et en prenant l’espérance, on obtient $\gamma_X(0)-\phi\gamma_X(1)=\mathbb E(W_nX_n)$.

**3c, 1–3.** Par l’orthogonalité admise avec le passé, $\mathbb E(W_nX_n)=\mathbb E(W_n^2)+\phi\mathbb E(W_nX_{n-1})=\sigma^2$. Le produit de la récurrence par $X_{n-1}$ donne $\gamma_X(1)-\phi\gamma_X(0)=0$. Ainsi $\gamma_X(0)=\sigma^2/(1-\phi^2)$ et $\gamma_X(1)=\phi\sigma^2/(1-\phi^2)$.

**3e.** Par substitutions successives, ou par induction sur $p$,

$$
X_n=\phi^{p+1}X_{n-p-1}+\sum_{\ell=0}^p\phi^\ell W_{n-\ell}.
$$

Comme en partie 3, chaque entrée est pondérée par une puissance de la raison. Le premier terme représente l’information antérieure à la fenêtre. Si $\phi<0$, les signes alternent.

## 5 — Modèle des niveaux annuels

> [!INDICATION]
> Dans le carré de la moyenne, au décalage $p>0$ correspondent $n-p$ couples dans chaque sens.

**1.** Le niveau de cette année comporte une contribution $\phi X_{n-1}$ du niveau de l’année précédente et une innovation de moyenne $\mu$, de variance $\sigma^2$ et sans corrélation temporelle. Pour $|\phi|<1$, sa moyenne stationnaire est $\mu/(1-\phi)$.

**2a–b.** Le développement de la somme des carrés centrés donne $\widehat\gamma_U(0)=n^{-1}\sum_j U_j^2-\overline U^2$. Par stationnarité, $\mathbb E(U_iU_j)=m^2+\gamma_U(|i-j|)$. Les $n$ couples diagonaux et les $2(n-p)$ couples au décalage $p>0$ donnent

$$
\mathbb E\widehat\gamma_U(0)=\gamma_U(0)+m^2-
\frac{n(\gamma_U(0)+m^2)+2\sum_{p=1}^{n-1}(n-p)(\gamma_U(p)+m^2)}{n^2}.
$$

**2c–d.** Puisque $n+2\sum_{p=1}^{n-1}(n-p)=n^2$, les termes en $m^2$ se compensent. Le biais vaut $-[n\gamma_U(0)+2\sum_{p=1}^{n-1}(n-p)\gamma_U(p)]/n^2$. Sa valeur absolue est majorée par $(|\gamma_U(0)|+2\sum_{p\ge1}|\gamma_U(p)|)/n$, qui tend vers zéro sous l’hypothèse donnée.

**3.** Ajuster les coefficients sur les couples de niveaux consécutifs puis vérifier que les résidus sont centrés et que leurs covariances aux retards positifs sont compatibles avec zéro. La prévision linéaire à un pas est $\widehat X_{n+1}=\widehat\mu+\widehat\phi X_n$. À horizon $h$, remplacer successivement les futures innovations centrées par zéro : $\widehat X_{n+h}=\widehat\phi^hX_n+\widehat\mu\sum_{j=0}^{h-1}\widehat\phi^j$.
