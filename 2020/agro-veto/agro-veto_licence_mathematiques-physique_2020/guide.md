# Agro-Véto Licence — Mathématiques-Physique 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## Aborder le sujet

Les parties sont indépendantes. En mathématiques, distinguez systématiquement les cas où un dénominateur peut changer de signe. En physique, faites le bilan du gaz puis celui de la tige, car leurs travaux diffèrent.

## Mathématiques, exercice 1 — Une dérivée discontinue

### 1.1 — Encadrement

> [!INDICATION]
> Commencer par encadrer le sinus, puis tenir compte du signe du facteur qui le multiplie.

#### Solution

Pour $x\ne0$, $1/2\le1+\sin(1/x)/2\le3/2$. En multipliant par $-x^2$ puis en ajoutant 1, on obtient $1-3x^2/2\le f(x)\le 1-x^2/2$.

### 1.2 — Continuité à l’origine

> [!INDICATION]
> Que deviennent les deux bornes lorsque $x$ tend vers zéro ?

#### Solution

Les deux bornes de 1.1 tendent vers 1. Par encadrement, $\lim_{x\to0} f(x)=1=f(0)$.

### 1.3 — Dérivabilité à l’origine

> [!INDICATION]
> Majorer en valeur absolue le taux d’accroissement.

#### Solution

Pour $x\ne0$, $|(f(x)-f(0))/x|\le3|x|/2$. Cette borne tend vers zéro. La dérivée existe en 0 et **$f'(0)=0$**.

### 1.4 — Dérivée hors de zéro

> [!INDICATION]
> Dériver le sinus composé en conservant le facteur issu de $1/x$.

#### Solution

La règle du produit donne $f'(x)=-2x-x\sin(1/x)+\tfrac12\cos(1/x)$ pour $x\ne0$.

### 1.5 — Continuité de la dérivée à l’origine

> [!INDICATION]
> Choisir les inverses de multiples de $2\pi$.

#### Solution

Pour $x_n=1/(2n\pi)$, $f'(x_n)=1/2-2x_n\to1/2$, tandis que $f'(0)=0$. Ainsi $f'$ est discontinue en 0.

### 1.6 — Continuité hors de l’origine

> [!INDICATION]
> Examiner chaque terme de la formule obtenue en 1.4.

#### Solution

Sur chacun des deux intervalles ouverts séparés par zéro, $x\mapsto1/x$, les fonctions trigonométriques, leurs produits et leur somme sont continus. Ainsi $f'$ est continue sur $\mathbb R\setminus\{0\}$.

### 1.7 — Signe sur une suite

> [!INDICATION]
> Remplacer $1/x_n$ par $2n\pi$.

#### Solution

On a $f'(x_n)=1/2-1/(n\pi)\ge1/2-1/\pi>0$ pour tout entier $n\ge1$.

### 1.8 — Monotonie locale

> [!INDICATION]
> Que devrait vérifier la dérivée d’une fonction décroissante aux points intérieurs ?

#### Solution

Pour tout $\varepsilon>0$, un $x_n$ appartient à $]0,\varepsilon[$ et vérifie $f'(x_n)>0$. Une fonction décroissante et dérivable y aurait une dérivée négative ou nulle. Il n’existe donc aucun intervalle demandé.

## Mathématiques, exercice 2 — Matrices à trois paramètres

### 2.1 — Inversibilité

> [!INDICATION]
> Additionner les lignes avant d’entamer tout calcul de déterminant.

#### Solution

La somme des trois lignes est nulle. Elles sont liées et le déterminant vaut zéro pour tout triplet. La matrice n’est jamais inversible.

### 2.2 — Cube pour le premier triplet

> [!INDICATION]
> Tester si la matrice vérifie une identité polynomiale courte.

#### Solution

En développant $\det(\lambda I-M)$, on trouve $\lambda^3+(ab+bc+ca)\lambda$. Le théorème de Cayley-Hamilton donne $M^3=-\delta M$. Pour $(1,1,-1/2)$, $\delta=1-1/2-1/2=0$ et **$M^3=0$**.

### 2.3 — Diagonalisation du premier exemple

> [!INDICATION]
> Quelle matrice diagonale peut avoir un cube nul ?

#### Solution

Toutes les valeurs propres d’une matrice nilpotente sont nulles. Si cette matrice était diagonalisable, elle serait semblable à la matrice nulle et serait donc elle-même nulle. Elle contient des coefficients non nuls : elle n’est pas diagonalisable.

### 2.4 — Espaces propres du deuxième exemple

> [!INDICATION]
> Résoudre $(M-\lambda I)v=0$ pour les trois racines du polynôme.

#### Solution

Avec $(1,1,-1)$, $\delta=-1$ et les valeurs propres sont $-1,0,1$. En résolvant les systèmes ou par substitution directe, on obtient
$$E_{-1}=\operatorname{Vect}(0,-1,1),\quad E_0=\operatorname{Vect}(-1,-1,1),\quad E_1=\operatorname{Vect}(-1,0,1).$$
Chacun est de dimension 1 car les trois racines sont simples.

### 2.5 — Diagonalisation du deuxième exemple

> [!INDICATION]
> Compter les valeurs propres distinctes dans un espace de dimension trois.

#### Solution

Les vecteurs propres des trois espaces ci-dessus forment une base de $\mathbb R^3$. La matrice est diagonalisable sur $\mathbb R$, avec diagonale $(-1,0,1)$ dans cette base.

### 2.6 — Spectre réel général

> [!INDICATION]
> Factoriser le polynôme caractéristique avant de distinguer les signes.

#### Solution

Le polynôme est $\lambda(\lambda^2+\delta)$. Pour $\delta=0$, zéro est la seule racine, de multiplicité 3. Pour $\delta>0$, zéro est la seule valeur propre réelle. Pour $\delta<0$, le spectre réel est $\{0,-\sqrt{-\delta},\sqrt{-\delta}\}$.

### 2.7 — Critère sur le triplet

> [!INDICATION]
> Examiner séparément trois racines simples, une racine triple et deux racines non réelles.

#### Solution

Pour $\delta<0$, trois racines réelles distinctes assurent la diagonalisation. Pour $\delta>0$, le polynôme caractéristique ne se scinde pas sur $\mathbb R$. Pour $\delta=0$, une matrice diagonalisable avec zéro pour seule valeur propre doit être nulle, impossible ici puisque $a,b,c$ sont non nuls. Ainsi **$M$ est diagonalisable sur $\mathbb R$ si et seulement si $\delta<0$**.

## Mathématiques, exercice 3 — Maximum de variables de Cauchy

### 3.1 — Primitive de la densité

> [!INDICATION]
> Utiliser la dérivée de l’arctangente donnée dans l’énoncé.

#### Solution

Une primitive est $x\mapsto\arctan(x)/\pi$. La fonction de répartition de la loi de Cauchy standard est donc $G(x)=1/2+\arctan(x)/\pi$.

### 3.2 — Signe du maximum

> [!INDICATION]
> Le maximum est négatif ou nul exactement lorsque toutes les observations le sont.

#### Solution

L’indépendance donne $\mathbb P(M_n\le0)=G(0)^n=(1/2)^n$.

### 3.3 — Premier encadrement

> [!INDICATION]
> Quel signe de $M_n$ peut rendre $n/M_n$ négatif ?

#### Solution

Pour $t\le0$, l’événement $\{n/M_n\le t\}$ implique $M_n<0$, hormis un ensemble de probabilité nulle. En effet, $\mathbb P(M_n=0)=0$ par continuité de la loi. Ainsi $\mathbb P(n/M_n\le t)\le\mathbb P(M_n\le0)$.

### 3.4 — Limite pour $t\le0$

> [!INDICATION]
> Encadrer la probabilité par deux suites de même limite.

#### Solution

Elle est comprise entre zéro et $2^{-n}$. Sa limite est donc zéro.

### 3.5 — Décomposition pour $t>0$

> [!INDICATION]
> Séparer les signes du dénominateur avant de multiplier l’inégalité.

#### Solution

Si $M_n<0$ l’inégalité est automatique. Si $M_n>0$, elle équivaut à $M_n\ge n/t$. Ces événements sont disjoints et $\mathbb P(M_n=0)=0$. D’où $\mathbb P(n/M_n\le t)=2^{-n}+\mathbb P(M_n\ge n/t)$.

### 3.6 — Approximation de la queue

> [!INDICATION]
> Évaluer $G(n/t)$ à l’aide du développement de l’arctangente.

#### Solution

Pour $t>0$ fixé, $G(n/t)=1-t/(n\pi)+o(1/n)$. La répartition du maximum étant $G^n$ et sa loi continue, $\mathbb P(M_n\ge n/t)=1-(1-t/(n\pi)+o(1/n))^n$.

### 3.7 — Limite pour tout réel

> [!INDICATION]
> Prendre le logarithme du terme élevé à la puissance $n$.

#### Solution

Pour $t>0$, $n\ln(1-t/(n\pi)+o(1/n))\to -t/\pi$. En utilisant 3.5 et $2^{-n}\to0$, la limite vaut $1-e^{-t/\pi}$. Pour $t\le0$, elle vaut zéro d’après 3.4.

### 3.8 — Reconnaître la loi limite

> [!INDICATION]
> Comparer $F$ avec $1-e^{-\lambda t}$ sur la demi-droite positive.

#### Solution

La fonction obtenue est la fonction de répartition d’une **loi exponentielle de taux $1/\pi$** (d’espérance $\pi$). On a donc la convergence en loi de $n/M_n$ vers cette loi.

## Physique — Voiturette à air comprimé

### P1 — Isotherme du gaz parfait

> [!INDICATION]
> Différencier $pV$ à quantité de gaz et température constantes.

#### Solution

$pV=p_0V_0$ donne $V\,\mathrm dp+p\,\mathrm dV=0$, donc $\mathrm dp=-(p/V)\,\mathrm dV$.

### P2 — Déplacement du piston

> [!INDICATION]
> Quel volume une section $S$ balaie-t-elle ?

#### Solution

Pour une section constante, $\mathrm dV=S\,\mathrm dx$, soit $\mathrm dx=\mathrm dV/S$.

### P3 — Force disponible

> [!INDICATION]
> Faire le bilan des forces de pression sur les deux faces du piston.

#### Solution

La pression intérieure pousse dans le sens sortant et la pression atmosphérique dans le sens opposé. En l’absence de frottements, la force fournie dans la détente quasistatique est $F=(p-p_\mathrm{atm})S$.

### P4 — Travail élémentaire utile

> [!INDICATION]
> Substituer $V=p_0V_0/p$ dans la différentielle de volume.

#### Solution

Lorsque $p$ diminue de $|\mathrm dp|$, $\mathrm dV=(p_0V_0/p^2)|\mathrm dp|$. Le travail positif fourni à la tige est donc $\delta W=(p-p_\mathrm{atm})p_0V_0|\mathrm dp|/p^2$.

### P5 — Travail total récupérable

> [!INDICATION]
> Intégrer jusqu’à ce que la différence de pression devienne nulle.

#### Solution

La pression finale est $p_\mathrm{atm}$ et $V_f=p_0V_0/p_\mathrm{atm}$. En intégrant $(p-p_\mathrm{atm})\,\mathrm dV$, on obtient **$W=p_0V_0\ln(p_0/p_\mathrm{atm})-(p_0-p_\mathrm{atm})V_0$**. Le second terme correspond au travail contre l’atmosphère.

### P6 — Échange thermique

> [!INDICATION]
> Distinguer travail total du gaz et travail utile reçu par la tige.

#### Solution

L’énergie interne du gaz parfait ne varie pas dans une détente isotherme. Il faut donc fournir au gaz la chaleur correspondant à tout le travail qu’il cède : $Q=\int_{V_0}^{V_f}p\,\mathrm dV=p_0V_0\ln(p_0/p_\mathrm{atm})>0$. Le cylindre doit recevoir de la chaleur.

### P7 — Ordre de grandeur énergétique

> [!INDICATION]
> Convertir les litres et les bars avant de remplacer les valeurs.

#### Solution

$100$ L valent $0{,}100\ \mathrm{m^3}$ et $150$ bar valent $1{,}5\times10^7$ Pa. Avec $\ln(150)\simeq5$, $W\simeq1{,}5\times10^6\times5-1{,}49\times10^6\simeq\mathbf{6{,}0\times10^6\ J}$, soit environ 6 000 kJ.

### P8 — Masse d’air initiale

> [!INDICATION]
> Appliquer l’équation d’état au réservoir entier à 300 K.

#### Solution

Avec les approximations de l’énoncé, $n=p_0V_0/(RT_0)\simeq1{,}5\times10^6/(10\times300)=500$ mol. La masse vaut environ $500\times0{,}030=\mathbf{15\ kg}$. La valeur plus précise avec $R=8{,}314$ est d’environ 18 kg.

### P9 — Force motrice en montée

> [!INDICATION]
> À vitesse constante, projeter le poids selon la route.

#### Solution

La force motrice doit équilibrer $mg\sin\alpha\simeq mg\times0{,}05$. Avec 500 kg et $g\simeq10\ \mathrm{m\,s^{-2}}$, on trouve **250 N** vers le haut de la route.

### P10 — Travail de montée

> [!INDICATION]
> Utiliser la longueur de route parcourue.

#### Solution

La force est parallèle au déplacement. Son travail est $250\times1000=\mathbf{250\ kJ}$.

### P11 — Bilan par énergie potentielle

> [!INDICATION]
> Déduire le dénivelé de la pente.

#### Solution

Le gain d’altitude vaut environ $1000\times0{,}05=50$ m. L’énergie potentielle augmente de $mg\Delta h=500\times10\times50=250$ kJ. L’énergie cinétique est constante, ce qui retrouve le travail moteur.

### P12 — Relance après un arrêt

> [!INDICATION]
> Convertir la vitesse en mètres par seconde.

#### Solution

À 36 km/h, $v=10\ \mathrm{m\,s^{-1}}$. Chaque relance demande $\Delta E_c=mv^2/2=\mathbf{25\ kJ}$.

### P13 — Nombre de cycles

> [!INDICATION]
> Additionner le coût de la montée et celui des dix relances.

#### Solution

La dépense par cycle est $250+10\times25=500$ kJ. La descente à vitesse constante n’exige pas de travail moteur positif. L’énergie disponible autorise environ **12 cycles**, donc **36 km** puisque chaque cycle couvre 3 km.

### P14 — Échauffement des quatre disques

> [!INDICATION]
> La descente libère le même écart d’énergie potentielle que la montée absorbe.

#### Solution

Les quatre disques reçoivent ensemble 250 kJ au cours de la descente. Leur capacité thermique totale vaut $4\times2{,}5\times500=5000\ \mathrm{J\,K^{-1}}$. On obtient **$\Delta T=50$ K**, soit une élévation de 50 °C.

### P15 — Augmenter l’autonomie

> [!INDICATION]
> Examiner les termes qui dépendent de la masse ou sont dissipés.

#### Solution

Alléger la voiture réduit les coûts $mg\Delta h$ et $mv^2/2$ de chaque cycle. Une récupération d’énergie pendant le freinage ou la descente pourrait en restituer une partie aux relances. Le réservoir initial peut alors assurer un parcours plus long à pression et volume initiaux fixés.

## Sources

[Sujet officiel](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/b-mp_20_sujet_principal-scav.pdf) · [Rapport de mathématiques](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/rapport_conc_b_2020_mathematiques.pdf) · [Rapport de physique](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/rapport_conc_b_2020_physique.pdf)
