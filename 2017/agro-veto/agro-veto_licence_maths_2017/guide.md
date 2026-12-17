# Agro-Véto Licence — Maths 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

Le cahier commun B–MP17 totalise 20 points. Ce fichier couvre les pages 1 et 2 de mathématiques, sur 12 points. Les pages 3 et 4 sont corrigées dans le dossier de physique.

## Aborder le sujet

Pour l’intégrale, vérifiez l’ordre des bornes. Pour chaque probabilité, décrivez l’événement avant de sommer.

## Exercice 1 — Intégrale à bornes variables

### 1.1 — Encadrer l’intégrale

> [!INDICATION]
> Comparez le cosinus aux deux bornes fixes de l’intervalle.

#### Solution

Pour $0<x\le\pi/4<1$, $x^2\le t\le x$ implique $1/\sqrt2\le\cos t\le1$. En divisant par $\sqrt{\sin t}>0$ et en intégrant, on obtient $g(x)\le f(x)\le\sqrt2g(x)$.

### 1.2 — Primitive du quotient

> [!INDICATION]
> Dérivez la racine du sinus.

#### Solution

Sur l’intervalle ouvert, $2\sqrt{\sin t}$ a pour dérivée $\cos t/\sqrt{\sin t}$. Ainsi $g(x)=2(\sqrt{\sin x}-\sqrt{\sin(x^2)})$ et la formule vaut aussi en zéro par prolongement.

### 1.3 — Continuité à l’origine

> [!INDICATION]
> Faites tendre les deux bornes de l’encadrement vers zéro.

#### Solution

Les deux termes de la différence en 1.2 tendent vers zéro. L’encadrement de 1.1 donne donc $\lim_{x\to0^+}f(x)=0=f(0)$.

### 1.4 — Taux d’accroissement à droite

> [!INDICATION]
> Comparez la première racine à la racine de x et la seconde à x.

#### Solution

Comme $\sin u\sim u$, on a $g(x)\sim2\sqrt{x}$. Donc $f(x)/x\ge g(x)/x\to+\infty$. Une dérivée à droite finie n’existe pas.

### 1.5 — Dériver les bornes variables

> [!INDICATION]
> La borne inférieure dépend aussi de x.

#### Solution

La formule de dérivation d’une intégrale donne $f'(x)=1/\sqrt{\sin x}-2x/\sqrt{\sin(x^2)}$ pour $0<x\le\pi/4$, avec dérivée à gauche à l’extrémité.

## Exercice 2A — Parité et loi de Poisson

### 2A.1 — Loi de Poisson

> [!INDICATION]
> Indiquez le support.

#### Solution

Pour $k\in\mathbb N$, $\mathbb P(X=k)=e^{-\lambda}\lambda^k/k!$, et la probabilité est nulle ailleurs.

### 2A.2 — Valeurs du cosinus

> [!INDICATION]
> Reliez signe et parité.

#### Solution

$Y=\cos(\pi X)=(-1)^X$ vaut 1 pour $X$ pair et −1 pour $X$ impair. Comme $\lambda>0$, les deux valeurs sont possibles.

### 2A.3 — Somme sur les indices pairs

> [!INDICATION]
> Additionnez les séries exponentielles en lambda et en son opposé.

#### Solution

$\mathbb P(Y=1)=e^{-\lambda}\sum_{j\ge0}\lambda^{2j}/(2j)!=e^{-\lambda}(e^\lambda+e^{-\lambda})/2=(1+e^{-2\lambda})/2$.

### 2A.4 — Espérance du signe

> [!INDICATION]
> Utilisez que les deux probabilités se somment à un.

#### Solution

$\mathbb E(Y)=2\mathbb P(Y=1)-1=e^{-2\lambda}$.

## Exercice 2B — Loi exponentielle

### 2B.1 — Densité exponentielle

> [!INDICATION]
> Ne la prolongez pas par la même formule aux valeurs négatives.

#### Solution

Une densité est $f_Z(z)=e^{-z}$ pour $z\ge0$ et zéro pour $z<0$.

### 2B.2 — Intervalles trigonométriques

> [!INDICATION]
> Intersectez les deux conditions sur un tour puis translatez.

#### Solution

Sur $[0,2\pi)$ le sinus est positif ou nul et le cosinus supérieur ou égal à $1/2$ simultanément pour un angle compris entre 0 et $\pi/3$. Les $r\ge0$ forment donc l’union des $[2k,2k+1/3]$, $k\in\mathbb N$.

### 2B.3 — Probabilité sur l’union

> [!INDICATION]
> Intégrez sur chaque intervalle disjoint.

#### Solution

$\mathbb P(A)=\sum_{k\ge0}\int_{2k}^{2k+1/3}e^{-z}\,dz=(1-e^{-1/3})\sum_{k\ge0}e^{-2k}=(1-e^{-1/3})/(1-e^{-2})$.

## Exercice 3 — Algèbre linéaire

### 3.1 — Polynôme caractéristique

> [!INDICATION]
> Développez le déterminant en gardant les multiplicités.

#### Solution

$\det(tI-M)=t^3-t^2-t+1=(t-1)^2(t+1)$. Les valeurs propres sont 1, de multiplicité algébrique deux, et −1, simple.

### 3.2 — Inversibilité

> [!INDICATION]
> Une matrice est inversible si son noyau est nul.

#### Solution

Zéro n’est pas valeur propre, donc M est inversible. Son déterminant vaut −1.

### 3.3 — Espaces propres

> [!INDICATION]
> Utilisez la troisième ligne pour exprimer z en fonction de x.

#### Solution

Pour 1, $(M-I)v=0$ impose $z=x$ et $y=-x$. L’espace propre est engendré par $(1,-1,1)$. Pour −1, $(M+I)v=0$ impose $z=-x$ et $y=-x$. L’espace propre est engendré par $(-1,1,1)$.

### 3.4 — Diagonalisabilité

> [!INDICATION]
> Comptez les dimensions des espaces propres.

#### Solution

Les deux espaces propres ont dimension 1. Leur somme a dimension 2 dans un espace de dimension 3. M n’est donc pas diagonalisable.

## Sources

[Sujet officiel](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_maths_b_2017.pdf) · [Rapport du jury](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_rapport_b_maths_ecrit_2017.pdf)
