# Agro-Véto BCPST — Modélisation mathématique et informatique 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## 1 — Transport à vitesse constante

> [!INDICATION]
> Sur une trajectoire $x=x_0+ct$, l’argument $x-ct$ reste constant. Une section se déplace ainsi sans changer de profil.

**1.1–2.** Pour $u(t,x)=u_0(x-ct)$, la règle de la chaîne donne $u_t=-cu_0'(x-ct)$ et $u_x=u_0'(x-ct)$. Ainsi $u_t+cu_x=0$. À $t=0$, $u(0,x)=u_0(x)$ : le profil initial détermine les valeurs à tout instant.

**3.** Avec $c=1$, les trois courbes ont pour équations $u(t,x)=1/2-\arctan(x-t)/\pi$, $t=0,1,2$. On transporte le graphe initial de 1 puis 2 unités vers la droite. Ses points d’inflexion $(t,1/2)$ se déplacent tandis que ses deux asymptotes restent 1 et 0. À l’échelle de l’énoncé, les points d’inflexion successifs sont distants de 5 cm sur le papier.

![Figure 1 — Translation des trois profils pour les temps 0, 1 et 2.](figures/transport.svg)

**4–6.** Les deux extrémités de la tranche avancent suivant la direction orientée de l’artère puisque $c\ge0$ (immobilité si $c=0$). Intégrer la vitesse constante avec les conditions initiales donne $x_{x_0}(t)=x_0+ct$ et $x_{x_0+h}(t)=x_0+h+ct$. Leur distance reste $h$.

![Figure 2 — Position de la même tranche de fluide à deux instants.](figures/tranche.svg)

**7.1–8.2.** Une aire de section intégrée le long de l’artère donne le volume de la tranche. Par translation de la variable d’intégration,
$$
V(t)=\int_{x_0}^{x_0+h}u(t,s+ct)\,ds,\qquad
V'(t)=\int_{x_0}^{x_0+h}(u_t+cu_x)(t,s+ct)\,ds.
$$
La dérivation sous l’intégrale est permise par la régularité $C^1$ sur tout segment compact. L’hypothèse $V'=0$ exprime la conservation du volume d’une tranche matérielle de fluide incompressible et annule donc la dernière intégrale.

**9.1–10.** En fixant $t$, la différence $G(x_0+h)-G(x_0)$ est précisément cette intégrale nulle, pour tout $x_0$ et tout $h>0$. Le quotient des accroissements est nul. Comme $G$ est une primitive d’une fonction continue, $G'(x_0)=(u_t+cu_x)(t,x_0+ct)=0$. Tout $x$ s’écrit $x_0+ct$, ce qui prouve l’équation en tout point.

## 2 — Simulation par le schéma amont

**1.1–1.2.** Tester l’appartenance à $]-\infty,1]$ calcule la donnée initiale. Pour la norme d’une ligne, conserver la plus grande valeur absolue lue.

```python
def Uzero(x):
    return int(x <= 1)


def MaxiLigne(M, i):
    valeur = abs(M[i, 0])
    for j in range(1, M.shape[1]):
        if abs(M[i, j]) > valeur:
            valeur = abs(M[i, j])
    return valeur
```

**2.1.1–2.1.2.** Les lignes 4 à 7 initialisent la ligne du temps zéro par $u_0(jh)$ et imposent l’entrée $u_{i,0}=1$. Il reste à écrire toutes les autres cases une fois. Le temps source $i$ va de 0 à $N_t-1$ et la colonne $j$ de 1 à $N_x$, pour que $i+1$ et $j-1$ soient des indices valides.

```python
for i in range(Nt):
    for j in range(1, Nx + 1):
        U[i+1, j] = U[i, j] - (k/h) * (U[i, j] - U[i, j-1])
```

**2.2.1–2.2.2.** a **vrai**, le test est faux dès qu’un terme est strictement supérieur à $C[0]$. b **faux**, la valeur est un booléen. c **vrai**, comparer $C[0]$ à lui-même ne modifie rien. L’appel `Stable(U)` renvoie vrai exactement si $\max_j|u_{i,j}|\le\max_j|u_{0,j}|=1$ pour tout $i$ du calcul.

**3.1–3.2.** Le front exact est à $x=1+t$. Dans l’ordre $t_0,t_1,t_2$, les courbes sont donc **A2, A1, A3**. Le front le plus étalé est **B2**, en trait plein, correspondant au maillage grossier $N_x^{(1)}$. **B1**, en tirets, correspond au maillage plus fin $N_x^{(2)}$. Cet étalement vient de la diffusion numérique du schéma amont.

## 3 — Marche aléatoire, diffusion et onde progressive

> [!INDICATION]
> Distinguez l’indice entier du site et sa position physique $ih$. Leurs espérances diffèrent d’un facteur $h$.

**1.1–1.5.** L’arrivée au site $i$ en un pas exige d’être parti de $i-1$ avec un saut à droite ou de $i+1$ avec un saut à gauche. Ce sont deux événements disjoints, ce qui donne l’égalité d’événements de l’énoncé. En conditionnant sur le site au pas précédent,
$$
P((n+1)\tau,i)=pP(n\tau,i-1)+qP(n\tau,i+1).
$$
Pour l’indice entier, l’accroissement a pour moyenne $p-q$. Pour la **position physique** $X_n$ demandée, il vaut $+h$ ou $-h$, de sorte que $\mathbb E X_{n+1}=\mathbb E X_n+h(p-q)$. Le facteur $h$ manque dans la formule imprimée, valable telle quelle pour l’indice ou pour $h=1$. Depuis le site $x_0=0$, la position moyenne est $nh(p-q)$, donc $\mathbb E Y_n=h(p-q)/\tau$ : c’est la vitesse moyenne de déplacement. Depuis une autre abscisse initiale on ajouterait celle-ci à la position moyenne.

**2–4.** Si $p=q=1/2$, la dérive moyenne est nulle. La régularité admise donne $P(t+\tau,x)=P+\tau P_t+o(\tau)$ et $P(t,x\pm h)=P\pm hP_x+(h^2/2)P_{xx}+o(h^2)$, au point $(t,x)$. En moyennant les deux dernières expressions, les termes en $h$ s’annulent. Identifier à la première, soustraire $P$, diviser par $\tau=h^2/(2D)$ et passer à la limite donne $P_t=DP_{xx}$.

**5–6.** $rn(1-n)$ représente une croissance locale logistique avec saturation à la densité normalisée 1. Pour $\widetilde n(t,x)=n(\alpha t,\beta x)$, on a $\widetilde n_t=\alpha n_t$ et $\widetilde n_{xx}=\beta^2 n_{xx}$. Il suffit de prendre $\alpha=1/r$, $\beta=\sqrt{D/r}$ pour obtenir $\widetilde n_t=\widetilde n_{xx}+\widetilde n(1-\widetilde n)$.

**7–8.** En posant $\xi=x-ct$ et $n=\bar n(\xi)$, les dérivées donnent $-c\bar n'=\bar n''+\bar n(1-\bar n)$. Pour toute fonction $f$ convergente à l’infini et de classe $C^1$, le théorème des accroissements finis sur $[k,k+1]$ fournit $\xi_k$ intérieur tel que $f'(\xi_k)=f(k+1)-f(k)\to0$. On a bien $\xi_k\to\infty$.

**9.1–9.3.** Le profil est strictement positif par hypothèse. Pour $V=\bar n'/\bar n$, $V'+V^2=\bar n''/\bar n$. En divisant l’équation de l’onde par $\bar n$ on obtient $-cV=V'+V^2+1-\bar n$. Appliquer la question 8 à $V$ puis passer à la limite le long de cette suite avec $\bar n\to0$, $V\to-\lambda<0$ donne $c\lambda=\lambda^2+1$. Par conséquent $c=\lambda+1/\lambda\ge2$ par $(\lambda-1)^2\ge0$. L’égalité est possible dans cette condition nécessaire pour $\lambda=1$.
