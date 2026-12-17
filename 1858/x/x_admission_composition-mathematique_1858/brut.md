# École polytechnique — Composition mathématique 1858 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Composition mathématique

Posons $u=(y+z)/\sqrt2$ et $v=(y-z)/\sqrt2$. Cette transformation est orthogonale dans le plan des deux dernières coordonnées. L’équation étudiée devient

$$x^2-2\sqrt2\,xu+2m^2u^2+2(m^2+1)v^2=(2m-1)(m-1).$$

En posant $X=x-\sqrt2\,u$, on obtient

$$X^2+2(m^2-1)u^2+2(m^2+1)v^2=(2m-1)(m-1).$$

Le changement $(x,u,v)\mapsto(X,u,v)$ est inversible. Deux coefficients de carrés restent strictement positifs. Le signe du troisième est celui de $m^2-1$. Lorsque ce signe est négatif, la somme de deux carrés positifs moins un troisième, après changement d’échelle, définit un hyperboloïde à une nappe si le second membre est positif, un cône si ce membre est nul, et un hyperboloïde à deux nappes s’il est négatif. On obtient ainsi la classification suivante.

| Paramètre | Surface |
|---|---|
| $m<-1$ | Ellipsoïde. |
| $m=-1$ | Cylindre elliptique, d’équation $X^2+4v^2=6$. |
| $-1<m<1/2$ | Hyperboloïde à une nappe. |
| $m=1/2$ | Cône elliptique de sommet l’origine. |
| $1/2<m<1$ | Hyperboloïde à deux nappes. |
| $m=1$ | Droite $X=v=0$, soit $(x,y,z)=(2s,s,s)$ avec $s\in\mathbb R$. |
| $m>1$ | Ellipsoïde. |

La direction des génératrices du cylindre en $m=-1$ est également $(2,1,1)$. Dans la base orthonormée $(x,u,v)$, la direction $v$ a pour coefficient propre $2(m^2+1)$. Le bloc des deux autres directions est $\left(\begin{smallmatrix}1&-\sqrt2\\-\sqrt2&2m^2\end{smallmatrix}\right)$. Ses deux valeurs propres sont distinctes et $2(m^2+1)$ est aussi l’une d’elles exactement lorsque le déterminant du bloc diminué de $2(m^2+1)I_2$, égal à $4m^2$, s’annule. **Pour $m=0$, l’hyperboloïde est de révolution autour de la droite $x=y=z$**. En effet, dans les coordonnées originales, la forme vaut deux fois la norme au carré moins le carré de $x+y+z$.
