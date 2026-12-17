# Agro-Véto Licence — Mathématiques-Physique 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## Aborder le sujet

Dans l’intégrale, vérifiez l’ordre des bornes. Pour le cycliste, distinguez systématiquement travail, puissance et rendement et convertissez les données en unités SI.

## Mathématiques — Intégrale logarithmique

### M1.1 — Continuité de deux quotients en zéro

> [!INDICATION]
> Cherchez leurs limites à droite.

#### Solution

Quand $t\to0^+$, $\ln t\to-\infty$. Ainsi $h(t)=1/\ln t\to0$ et $g(t)=t h(t)\to0$. On pose $g(0)=h(0)=0$.

### M1.2 — Prolonger la fonction à intégrer

> [!INDICATION]
> Utilisez l’équivalent du logarithme près de 1.

#### Solution

En zéro, $f=g-h\to0$. En 1, $\ln t\sim t-1$, donc $f(t)\to1$. Les valeurs du prolongement sont $f(0)=0$ et $f(1)=1$.

### M1.3 — Changer de variable

> [!INDICATION]
> Posez le carré de la variable d’intégration.

#### Solution

Pour $0<a<x<1$, le changement strictement croissant $u=t^2$ donne $du=2t\,dt$ et $\ln u=2\ln t$. Donc $\int_a^x t\,dt/\ln t=\int_{a^2}^{x^2}du/\ln u$. On passe à la limite $a\to0$ grâce aux prolongements continus.

### M1.4 — Soustraire les intégrales

> [!INDICATION]
> Utilisez la relation de Chasles.

#### Solution

En écrivant $f=g-h$ et en appliquant M1.3, on trouve $\int_0^x f(t)\,dt=\int_0^{x^2}h(u)\,du-\int_0^x h(u)\,du=\int_x^{x^2}h(u)\,du$.

### M1.5 — Encadrer une intégrale orientée

> [!INDICATION]
> Ramenez les bornes en ordre croissant et intégrez avec un poids positif.

#### Solution

Comme $x^2\le t\le x<1$, le poids $w(t)=-1/(t\ln t)$ est positif. Encadrer $t w(t)$ entre $x^2w(t)$ et $xw(t)$ et intégrer de $x^2$ à $x$ donne l’encadrement demandé, la valeur centrale étant $\int_x^{x^2}dt/\ln t$.

### M1.6 — Reconnaître une primitive

> [!INDICATION]
> Dérivez le logarithme de la valeur absolue du logarithme.

#### Solution

Sur $(0,1)$, une primitive de $1/(t\ln t)$ est $\ln(-\ln t)$. La différence aux bornes vaut $\ln(-2\ln x)-\ln(-\ln x)=\ln2$.

### M1.7 — Calculer l’intégrale totale

> [!INDICATION]
> Faites tendre la borne supérieure vers 1 dans l’encadrement.

#### Solution

Le prolongement de $f$ est continu sur $[0,1]$, donc intégrable. On a $x^2\ln2\le\int_0^xf(t)\,dt\le x\ln2$. Les deux bornes tendent vers $\ln2$. Ainsi $\int_0^1(t-1)\,dt/\ln t=\ln2$.

## Mathématiques — Diagonalisation

### M2.1 — Identifier une valeur propre

> [!INDICATION]
> Calculez le déterminant.

#### Solution

Les première et troisième lignes sont toutes deux multiples de $(0,1,0)$. Le déterminant est nul et le noyau non trivial. Zéro est donc toujours valeur propre.

### M2.2 — Diagonaliser sur les réels

> [!INDICATION]
> Étudiez la racine d’un trinôme qui dépend de la valeur du paramètre.

#### Solution

Le développement de $\det(XI-M_t)$ donne $X(X^2-2t(1-t))$. Pour $0<t<1$, il y a trois valeurs propres réelles distinctes, ce qui assure la diagonalisabilité. À $t=0,1$ la seule valeur propre est nulle mais la matrice est non nulle. Ailleurs deux racines ne sont pas réelles. L’ensemble demandé est $(0,1)$.

### M2.3 — Diagonaliser sur les complexes

> [!INDICATION]
> Distinguez les valeurs propres multiples.

#### Solution

Pour $t\notin\{0,1\}$, les trois racines du polynôme caractéristique sont distinctes dans $\mathbb C$. Aux deux bornes la même objection qu’en M2.2 subsiste. L’ensemble est $\mathbb R\setminus\{0,1\}$.

## Mathématiques — Loi géométrique

### M3.1 — Probabilité d’une valeur paire

> [!INDICATION]
> Sommez une série géométrique de raison au carré.

#### Solution

Posons $q=e^{-\lambda}\in(0,1)$. Alors $\mathbb P(X\ \mathrm{pair})=(1-q)\sum_{j\ge0}q^{2j}=(1-q)/(1-q^2)=1/(1+q)$.

### M3.2 — Limite de parité

> [!INDICATION]
> Faites tendre le paramètre de la série vers sa limite.

#### Solution

Pour $\lambda\to0^+$, $q\to1$, d’où la limite $1/2$.

### M3.3 — Probabilité d’un intervalle entier

> [!INDICATION]
> Tenez compte des deux bornes incluses.

#### Solution

$\mathbb P(a\le X\le a+b)=(1-q)\sum_{r=0}^b q^{a+r}=q^a(1-q^{b+1})$.

### M3.4 — Arcs périodiques

> [!INDICATION]
> Traduisez les arcs en intervalles d’entiers.

#### Solution

Pour $E$, les intervalles sont $[4kN,4kN+N]$ et sont disjoints. M3.3 et la somme sur $k$ donnent $P_E=(1-q^{N+1})/(1-q^{4N})$. Pour $F$, la translation de chaque intervalle de $2N$ entiers multiplie chaque probabilité par $q^{2N}$, donc $P_F=q^{2N}P_E$.

### M3.5 — Étudier le signe du produit

> [!INDICATION]
> Le produit est positif ou nul dans le premier et le troisième quadrant, axes compris.

#### Solution

L’événement est l’union disjointe de $E$ et $F$ pour l’angle considéré. Ainsi $P=P_E(1+q^{2N})=(1-q^{N+1})/(1-q^{2N})$. Le signe imprimé au dénominateur est incohérent avec M3.4. Pour vérifier le résultat, prendre $N=1$ donne $P=1$, comme il se doit puisque chaque angle est alors un multiple de $\pi/2$.

### M3.6 — Limite pour une suite de lois

> [!INDICATION]
> Substituez la valeur de lambda avant de simplifier.

#### Solution

Avec $\lambda=1/N$, $q^{2N}=e^{-2}$ et $q^{N+1}=e^{-1-1/N}\to e^{-1}$. On obtient $(1-e^{-1})/(1-e^{-2})=1/(1+e^{-1})$.

## Physique A — Énergie du cycliste

### A1 — Repérer le poids sur la pente

> [!INDICATION]
> La verticale et la normale à la route diffèrent.

#### Solution

L’axe Ox monte le long de la route. Le poids du système, appliqué au centre de masse, est vertical vers le bas et vaut $80\times10=800$ N.

![Axe de la pente et poids](figures/pente.svg)

### A2 — Projeter le poids

> [!INDICATION]
> La pente indique la tangente de l’angle.

#### Solution

$P_x=-mg\sin\alpha\simeq-80\times10\times0{,}05=-40$ N dans le sens montant choisi.

### A3 — Travail résistant

> [!INDICATION]
> Projetez le déplacement sur l’axe de la route.

#### Solution

Sur 1 000 m, $W_P=P_x\Delta x=-40\,000$ J, soit −40 kJ.

### A4 — Variation d’énergie potentielle

> [!INDICATION]
> Utilisez l’opposé du travail du poids.

#### Solution

$\Delta E_p=-W_P=+40$ kJ. Le gain d’altitude d’environ 50 m donne aussi $mg\Delta z=40$ kJ.

### A5 — Puissance du poids

> [!INDICATION]
> Convertissez d’abord la vitesse.

#### Solution

$9$ km·h⁻¹ correspondent à 2,5 m·s⁻¹. La valeur absolue de la puissance est $|P_xv|=40\times2{,}5=100$ W.

### A6 — Puissance minimale du cycliste

> [!INDICATION]
> La vitesse constante implique une énergie cinétique constante.

#### Solution

En l’absence de frottements, il faut compenser exactement les 100 W absorbés par la pesanteur. Le minimum est **100 W**. Les frottements augmenteraient la puissance requise.

### A7 — Masse de gâteaux

> [!INDICATION]
> Reliez travail sur dix kilomètres, rendement et énergie massique.

#### Solution

Il faut 400 kJ mécaniques pour 10 km. Le rendement étant 0,25, il faut 1 600 kJ alimentaires, soit **0,100 kg** avec la valeur énergétique donnée.

### A8 — Dissipation thermique

> [!INDICATION]
> Retranchez la puissance mécanique de la puissance métabolique.

#### Solution

À 100 W mécaniques correspondent $100/0{,}25=400$ W métaboliques. Les 300 W restants sont transformés en chaleur dans ce modèle.

## Physique B — Échanges thermiques

### B1 — Loi de Fourier

> [!INDICATION]
> Précisez le sens du flux.

#### Solution

La densité de flux de chaleur est $\mathbf j_Q=-\lambda\nabla T$, en W·m⁻². Elle pointe dans le sens des températures décroissantes.

### B2 — Profil stationnaire

> [!INDICATION]
> Utilisez la conservation de l’énergie sans source dans le vêtement.

#### Solution

En régime permanent plan, le flux est indépendant de la distance $x$ à la peau. Avec $\lambda$ constante, la dérivée de $T$ est constante, d’où $T(x)=T_p+(T_a-T_p)x/e$ pour $0\le x\le e$.

### B3 — Puissance par conduction

> [!INDICATION]
> Multipliez la densité de flux par la surface.

#### Solution

$\Phi=\lambda S(T_p-T_a)/e=0{,}05\times0{,}5\times20/0{,}005=100$ W, vers l’extérieur.

### B4 — Concentration de vapeur saturante

> [!INDICATION]
> Appliquez la loi des gaz parfaits à la pression partielle.

#### Solution

$C=p_{\rm sat}M/(RT_p)$ avec $T_p=303{,}15$ K. Les valeurs du sujet donnent environ $3{,}0\times10^{-2}$ kg·m⁻³.

### B5 — Débit de vapeur

> [!INDICATION]
> Convertissez la concentration ambiante dans l’unité de celle de la peau.

#### Solution

Le texte donne 0,005 g·m⁻³, soit $5\times10^{-6}$ kg·m⁻³. Alors $J=SD(C_p-C_a)/e\simeq3{,}0\times10^{-5}$ kg·s⁻¹. Avec la variante 0,005 kg·m⁻³ également acceptée par le jury, le débit vaut $2{,}5\times10^{-5}$ kg·s⁻¹.

### B6 — Refroidissement par évaporation

> [!INDICATION]
> Multipliez le débit massique par une énergie massique.

#### Solution

$\Phi_{\rm evap}=JL_v$ avec $L_v=2{,}4\times10^6$ J·kg⁻¹ donne 72 W pour les unités imprimées ou 60 W pour la variante du jury.

### B7 — Bilan de la chaleur dégagée

> [!INDICATION]
> Comparez la somme calculée aux 300 W métaboliques à évacuer.

#### Solution

Les deux transferts représentent environ 172 W (160 W pour la variante) sur la surface étudiée. D’autres parties du corps participent aux échanges. La convection et le rayonnement vers l’environnement ainsi que l’évaporation et les échanges respiratoires contribuent au bilan thermique.

## Sources

[Sujet officiel](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/maths_physique.pdf) · [Rapport de mathématiques](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/rapport_epreuve_de_maths.pdf) · [Rapport de physique](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/rapport_physique_du_concours_b_bio_2018.pdf)
