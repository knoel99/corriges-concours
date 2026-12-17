# Agro-Véto Licence — Mathématiques-Physique 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## Périmètre

25 éléments entièrement traités sur 26. Questions non traitées : M2.3c.

## Aborder le sujet

La puissance du modèle sphérique est le double de celle de l’animal. Pour la suite, distinguez les deux régimes thermiques, puis la loi exacte d’une approximation statistique.

## Physique A — Fourrure et transfert permanent

### P1 — Flux à travers la sphère

> [!INDICATION]
> Utilisez la surface d’une sphère, puis distinguez le modèle entier de l’animal.

#### Solution

Par symétrie radiale, $\mathbf j=-k(dT/dr)\mathbf e_r$. Le débit de chaleur à travers la sphère entière est $\Phi(r)=-4\pi k r^2\,dT/dr$. Le modèle entier représente deux hémisphères identiques.

### P2 — Intégrer le bilan stationnaire

> [!INDICATION]
> La surface varie entre les deux rayons.

#### Solution

$\Phi=2\dot Q$ donne $dT/dr=-\dot Q/(2\pi k r^2)$. En intégrant de $R_1$ à $r$, $T(r)-T_1=(\dot Q/(2\pi k))(1/r-1/R_1)$.

### P3 — Débit de chaleur de l’animal

> [!INDICATION]
> Appliquez la seconde condition de température.

#### Solution

Pour $r=R_2$, $T_1-T_2=\dot Q(1/R_1-1/R_2)/(2\pi k)$, donc $\dot Q=2\pi kR_1R_2(T_1-T_2)/(R_2-R_1)$.

### P4 — Moyenne géométrique

> [!INDICATION]
> Remplacez le produit et la différence des rayons.

#### Solution

$R_{\rm mg}^2=R_1R_2$ et $e=R_2-R_1$. La puissance vaut donc $\dot Q=2\pi R_{\rm mg}^2 k(T_1-T_2)/e$.

### P5 — Résistances en série

> [!INDICATION]
> Le même flux traverse successivement la fourrure et la surface.

#### Solution

Par convection $\dot Q=2\pi R_2^2h(T_2-T_a)$. En additionnant les deux écarts de température, $\dot Q=(T_1-T_a)/R_{\rm th}$ avec $R_{\rm th}=e/(2\pi k R_{\rm mg}^2)+1/(2\pi R_2^2h)$. La première contribution est la conduction dans la fourrure, la seconde l’échange avec l’air.

### P6 — Unités

> [!INDICATION]
> Calculez la résistance comme un écart de température divisé par une puissance.

#### Solution

| Grandeur | Rayon | Temps | Puissance thermique | Conductivité | Coefficient convectif | Résistance thermique |
|---|---|---|---|---|---|---|
| Unité SI | m | s | W | W·m⁻¹·K⁻¹ | W·m⁻²·K⁻¹ | K·W⁻¹ |

## Physique B — Réchauffement de la boule de glace

### P7 — Réchauffement avant fusion

> [!INDICATION]
> Le flux entrant est l’opposé du flux sortant.

#### Solution

$mc\,dT_1/dt=(T_a-T_1)/R_{\rm th}$. On identifie $a=T_a/(mcR_{\rm th})$ et $b=1/(mcR_{\rm th})$.

### P8 — Température transitoire

> [!INDICATION]
> Faites évoluer l’écart à la température extérieure.

#### Solution

Pour $\tau=mcR_{\rm th}$, $T_1(t)=T_a+(T_0-T_a)e^{-t/\tau}$. Le modèle retrouve la condition initiale et tend vers la température de l’air.

### P9 — Atteindre la température de fusion

> [!INDICATION]
> Isolez l’exponentielle quand la température atteint Tf.

#### Solution

$t_f=mcR_{\rm th}\ln[(T_a-T_0)/(T_a-T_f)]$. Le logarithme est positif pour $T_0<T_f<T_a$.

### P10 — Durée de la fusion

> [!INDICATION]
> Prenez uniquement la masse d’eau de la boule.

#### Solution

Pendant le palier, la puissance entrante est constante, $(T_a-T_f)/R_{\rm th}$. Pour la fraction massique d’eau $\alpha=0{,}50$, il faut $\alpha mL$, donc $\Delta t_{\rm fusion}=\alpha mLR_{\rm th}/(T_a-T_f)$, à compter du début de fusion.

## Mathématiques 1 — Analyse

### M1.1 — Dériver le produit

> [!INDICATION]
> Factorisez le terme exponentiel.

#### Solution

Polynôme et exponentielle sont dérivables sur $\mathbb R$. Pour $f=(1+x+x^2/2)e^{-x}$, on obtient $f'=((1+x)-(1+x+x^2/2))e^{-x}=-x^2e^{-x}/2$.

### M1.2 — Variations et limites

> [!INDICATION]
> Le signe de la dérivée change-t-il en zéro ?

#### Solution

La dérivée est négative sauf en zéro, donc la fonction est strictement décroissante sur toute la droite. Elle tend vers $+\infty$ à gauche, vaut 1 en zéro et tend vers 0 à droite par domination exponentielle.

### M1.3 — Tangente en zéro

> [!INDICATION]
> Exploitez la monotonie de f et le fait que sa dérivée s’annule.

#### Solution

La tangente est $y=1$. La courbe est au-dessus pour $x<0$, la rencontre en zéro puis est au-dessous pour $x>0$.

### M1.4 — Aire entre 0 et 1

> [!INDICATION]
> Intégrez deux fois par parties la contribution du terme quadratique.

#### Solution

Avec $P=1+x+x^2/2$, $\int Pe^{-x}dx=-Pe^{-x}+\int P'e^{-x}dx$. Une nouvelle intégration par parties donne $-(P+P')e^{-x}+\int P''e^{-x}dx=-(P+P'+1)e^{-x}$. L’aire vaut donc $3-11/(2e)$ cm².

### M1.5 — Graphique de la fonction

> [!INDICATION]
> Placez la tangente horizontale et l’aire de l’intervalle avant les points éloignés.

#### Solution

$f(-1)=e/2\simeq1{,}35$. La courbe décroît avec tangente horizontale à l’ordonnée 1. Elle passe près de $(1;0{,}92)$, $(2;0{,}7)$ et $(6{,}3;0{,}05)$, et tend vers l’axe des abscisses à droite.

![Graphe de la fonction et domaine d’aire A](figures/fonction.svg)

## Mathématiques 2 — Lois discrètes et approximations

### M2.1a — Loi d’un nombre de succès

> [!INDICATION]
> Modélisez les observations par des indicatrices indépendantes.

#### Solution

Pour $n$ épreuves de Bernoulli de même probabilité $p$, le nombre de succès suit $\mathcal B(n,p)$. Sa probabilité en $k$ est $\binom nk p^k(1-p)^{n-k}$, son espérance $np$ et sa variance $np(1-p)$.

### M2.1b — Probabilité cumulée

> [!INDICATION]
> Utilisez le complément pour ne sommer que trois termes.

#### Solution

$\mathbb P(X\ge3)=1-(1-p)^n-np(1-p)^{n-1}-\binom n2p^2(1-p)^{n-2}$.

### M2.2a — Approximation gaussienne

> [!INDICATION]
> Vérifiez les deux effectifs théoriques.

#### Solution

Avec $n=100$ et $p=0{,}1$, $np=10$ et $n(1-p)=90$. Une approximation normale est raisonnable, de moyenne 10 et d’écart-type $\sqrt{100(0{,}1)(0{,}9)}=3$.

### M2.2b — Utiliser la table normale

> [!INDICATION]
> Pour une variable discrète, placez le seuil entre 2 et 3.

#### Solution

Avec la correction de continuité, $\mathbb P(X\ge3)\simeq1-\Phi((2{,}5-10)/3)=\Phi(2{,}5)\simeq0{,}994$. L’approximation sans correction au seuil 3 donne environ 0,990.

### M2.3a — Approximation par Poisson

> [!INDICATION]
> Examinez simultanément la petite probabilité et la moyenne.

#### Solution

Pour 100 épreuves à $p=1/50$, le produit $np=2$ est modéré et $p$ petit. L’approximation est donc $\mathcal P(2)$, de moyenne et de variance 2.

### M2.3b — Lecture de la loi de Poisson

> [!INDICATION]
> Additionnez les probabilités des valeurs 0, 1 et 2.

#### Solution

Pour $Z\sim\mathcal P(2)$, $\mathbb P(Z\ge3)=1-e^{-2}(1+2+2^2/2)=1-5e^{-2}\simeq0{,}323$.

## Mathématiques 3 — Algèbre linéaire

### M3.1 — Matrice de l’endomorphisme

> [!INDICATION]
> Rangez les images des vecteurs de base en colonnes.

#### Solution

$A=\begin{pmatrix}1&0&1\\0&1&0\\1&0&-1\end{pmatrix}$.

### M3.2 — Produits de matrices

> [!INDICATION]
> Contrôlez les dimensions avant de multiplier les lignes par les colonnes.

#### Solution

On obtient $BC=(2,\sqrt2,0)^{\mathsf T}$ et $D^{\mathsf T}B=\begin{pmatrix}2&0&0\\1&\sqrt2&-1\end{pmatrix}$. De même $C^{\mathsf T}A=(2,1,0)$, $B^2=2I_3$, $A^2=\mathrm{diag}(2,1,2)$ et $C^{\mathsf T}AC=3$. Les produits $DB$ et $CD$ ne sont pas définis, car leurs dimensions internes sont respectivement 2 et 3, puis 1 et 3.

### M3.3 — Inverse de B

> [!INDICATION]
> Réutilisez le carré de B.

#### Solution

$B^2=2I_3$ donne $B^{-1}=B/2$.

### M3.4 — Valeurs et vecteurs propres

> [!INDICATION]
> Le deuxième vecteur canonique est déjà propre.

#### Solution

L’axe du deuxième vecteur est propre pour 1. Sur le plan engendré par le premier et le troisième vecteur canonique, les valeurs propres sont $\lambda=\pm\sqrt2$, avec vecteur propre $(1,0,\lambda-1)$. Les trois valeurs propres réelles distinctes assurent la diagonalisabilité.

## Sources

[Sujet officiel](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_maths_physique_b_2016.pdf) · [Rapport du jury](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_epreuve_de_physique-mathematiques_.pdf)
