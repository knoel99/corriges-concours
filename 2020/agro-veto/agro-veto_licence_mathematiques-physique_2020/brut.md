# Agro-Véto Licence — Mathématiques-Physique 2020 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## Mathématiques, exercice 1 — Une dérivée discontinue

### 1.1 — Encadrement

Pour $x\ne0$, $1/2\le1+\sin(1/x)/2\le3/2$. En multipliant par $-x^2$ puis en ajoutant 1, on obtient $1-3x^2/2\le f(x)\le 1-x^2/2$.

### 1.2 — Continuité à l’origine

Les deux bornes de 1.1 tendent vers 1. Par encadrement, $\lim_{x\to0} f(x)=1=f(0)$.

### 1.3 — Dérivabilité à l’origine

Pour $x\ne0$, $|(f(x)-f(0))/x|\le3|x|/2$. Cette borne tend vers zéro. La dérivée existe en 0 et **$f'(0)=0$**.

### 1.4 — Dérivée hors de zéro

La règle du produit donne $f'(x)=-2x-x\sin(1/x)+\tfrac12\cos(1/x)$ pour $x\ne0$.

### 1.5 — Continuité de la dérivée à l’origine

Pour $x_n=1/(2n\pi)$, $f'(x_n)=1/2-2x_n\to1/2$, tandis que $f'(0)=0$. Ainsi $f'$ est discontinue en 0.

### 1.6 — Continuité hors de l’origine

Sur chacun des deux intervalles ouverts séparés par zéro, $x\mapsto1/x$, les fonctions trigonométriques, leurs produits et leur somme sont continus. Ainsi $f'$ est continue sur $\mathbb R\setminus\{0\}$.

### 1.7 — Signe sur une suite

On a $f'(x_n)=1/2-1/(n\pi)\ge1/2-1/\pi>0$ pour tout entier $n\ge1$.

### 1.8 — Monotonie locale

Pour tout $\varepsilon>0$, un $x_n$ appartient à $]0,\varepsilon[$ et vérifie $f'(x_n)>0$. Une fonction décroissante et dérivable y aurait une dérivée négative ou nulle. Il n’existe donc aucun intervalle demandé.

## Mathématiques, exercice 2 — Matrices à trois paramètres

### 2.1 — Inversibilité

La somme des trois lignes est nulle. Elles sont liées et le déterminant vaut zéro pour tout triplet. La matrice n’est jamais inversible.

### 2.2 — Cube pour le premier triplet

En développant $\det(\lambda I-M)$, on trouve $\lambda^3+(ab+bc+ca)\lambda$. Le théorème de Cayley-Hamilton donne $M^3=-\delta M$. Pour $(1,1,-1/2)$, $\delta=1-1/2-1/2=0$ et **$M^3=0$**.

### 2.3 — Diagonalisation du premier exemple

Toutes les valeurs propres d’une matrice nilpotente sont nulles. Si cette matrice était diagonalisable, elle serait semblable à la matrice nulle et serait donc elle-même nulle. Elle contient des coefficients non nuls : elle n’est pas diagonalisable.

### 2.4 — Espaces propres du deuxième exemple

Avec $(1,1,-1)$, $\delta=-1$ et les valeurs propres sont $-1,0,1$. En résolvant les systèmes ou par substitution directe, on obtient
$$E_{-1}=\operatorname{Vect}(0,-1,1),\quad E_0=\operatorname{Vect}(-1,-1,1),\quad E_1=\operatorname{Vect}(-1,0,1).$$
Chacun est de dimension 1 car les trois racines sont simples.

### 2.5 — Diagonalisation du deuxième exemple

Les vecteurs propres des trois espaces ci-dessus forment une base de $\mathbb R^3$. La matrice est diagonalisable sur $\mathbb R$, avec diagonale $(-1,0,1)$ dans cette base.

### 2.6 — Spectre réel général

Le polynôme est $\lambda(\lambda^2+\delta)$. Pour $\delta=0$, zéro est la seule racine, de multiplicité 3. Pour $\delta>0$, zéro est la seule valeur propre réelle. Pour $\delta<0$, le spectre réel est $\{0,-\sqrt{-\delta},\sqrt{-\delta}\}$.

### 2.7 — Critère sur le triplet

Pour $\delta<0$, trois racines réelles distinctes assurent la diagonalisation. Pour $\delta>0$, le polynôme caractéristique ne se scinde pas sur $\mathbb R$. Pour $\delta=0$, une matrice diagonalisable avec zéro pour seule valeur propre doit être nulle, impossible ici puisque $a,b,c$ sont non nuls. Ainsi **$M$ est diagonalisable sur $\mathbb R$ si et seulement si $\delta<0$**.

## Mathématiques, exercice 3 — Maximum de variables de Cauchy

### 3.1 — Primitive de la densité

Une primitive est $x\mapsto\arctan(x)/\pi$. La fonction de répartition de la loi de Cauchy standard est donc $G(x)=1/2+\arctan(x)/\pi$.

### 3.2 — Signe du maximum

L’indépendance donne $\mathbb P(M_n\le0)=G(0)^n=(1/2)^n$.

### 3.3 — Premier encadrement

Pour $t\le0$, l’événement $\{n/M_n\le t\}$ implique $M_n<0$, hormis un ensemble de probabilité nulle. En effet, $\mathbb P(M_n=0)=0$ par continuité de la loi. Ainsi $\mathbb P(n/M_n\le t)\le\mathbb P(M_n\le0)$.

### 3.4 — Limite pour $t\le0$

Elle est comprise entre zéro et $2^{-n}$. Sa limite est donc zéro.

### 3.5 — Décomposition pour $t>0$

Si $M_n<0$ l’inégalité est automatique. Si $M_n>0$, elle équivaut à $M_n\ge n/t$. Ces événements sont disjoints et $\mathbb P(M_n=0)=0$. D’où $\mathbb P(n/M_n\le t)=2^{-n}+\mathbb P(M_n\ge n/t)$.

### 3.6 — Approximation de la queue

Pour $t>0$ fixé, $G(n/t)=1-t/(n\pi)+o(1/n)$. La répartition du maximum étant $G^n$ et sa loi continue, $\mathbb P(M_n\ge n/t)=1-(1-t/(n\pi)+o(1/n))^n$.

### 3.7 — Limite pour tout réel

Pour $t>0$, $n\ln(1-t/(n\pi)+o(1/n))\to -t/\pi$. En utilisant 3.5 et $2^{-n}\to0$, la limite vaut $1-e^{-t/\pi}$. Pour $t\le0$, elle vaut zéro d’après 3.4.

### 3.8 — Reconnaître la loi limite

La fonction obtenue est la fonction de répartition d’une **loi exponentielle de taux $1/\pi$** (d’espérance $\pi$). On a donc la convergence en loi de $n/M_n$ vers cette loi.

## Physique — Voiturette à air comprimé

### P1 — Isotherme du gaz parfait

$pV=p_0V_0$ donne $V\,\mathrm dp+p\,\mathrm dV=0$, donc $\mathrm dp=-(p/V)\,\mathrm dV$.

### P2 — Déplacement du piston

Pour une section constante, $\mathrm dV=S\,\mathrm dx$, soit $\mathrm dx=\mathrm dV/S$.

### P3 — Force disponible

La pression intérieure pousse dans le sens sortant et la pression atmosphérique dans le sens opposé. En l’absence de frottements, la force fournie dans la détente quasistatique est $F=(p-p_\mathrm{atm})S$.

### P4 — Travail élémentaire utile

Lorsque $p$ diminue de $|\mathrm dp|$, $\mathrm dV=(p_0V_0/p^2)|\mathrm dp|$. Le travail positif fourni à la tige est donc $\delta W=(p-p_\mathrm{atm})p_0V_0|\mathrm dp|/p^2$.

### P5 — Travail total récupérable

La pression finale est $p_\mathrm{atm}$ et $V_f=p_0V_0/p_\mathrm{atm}$. En intégrant $(p-p_\mathrm{atm})\,\mathrm dV$, on obtient **$W=p_0V_0\ln(p_0/p_\mathrm{atm})-(p_0-p_\mathrm{atm})V_0$**. Le second terme correspond au travail contre l’atmosphère.

### P6 — Échange thermique

L’énergie interne du gaz parfait ne varie pas dans une détente isotherme. Il faut donc fournir au gaz la chaleur correspondant à tout le travail qu’il cède : $Q=\int_{V_0}^{V_f}p\,\mathrm dV=p_0V_0\ln(p_0/p_\mathrm{atm})>0$. Le cylindre doit recevoir de la chaleur.

### P7 — Ordre de grandeur énergétique

$100$ L valent $0{,}100\ \mathrm{m^3}$ et $150$ bar valent $1{,}5\times10^7$ Pa. Avec $\ln(150)\simeq5$, $W\simeq1{,}5\times10^6\times5-1{,}49\times10^6\simeq\mathbf{6{,}0\times10^6\ J}$, soit environ 6 000 kJ.

### P8 — Masse d’air initiale

Avec les approximations de l’énoncé, $n=p_0V_0/(RT_0)\simeq1{,}5\times10^6/(10\times300)=500$ mol. La masse vaut environ $500\times0{,}030=\mathbf{15\ kg}$. La valeur plus précise avec $R=8{,}314$ est d’environ 18 kg.

### P9 — Force motrice en montée

La force motrice doit équilibrer $mg\sin\alpha\simeq mg\times0{,}05$. Avec 500 kg et $g\simeq10\ \mathrm{m\,s^{-2}}$, on trouve **250 N** vers le haut de la route.

### P10 — Travail de montée

La force est parallèle au déplacement. Son travail est $250\times1000=\mathbf{250\ kJ}$.

### P11 — Bilan par énergie potentielle

Le gain d’altitude vaut environ $1000\times0{,}05=50$ m. L’énergie potentielle augmente de $mg\Delta h=500\times10\times50=250$ kJ. L’énergie cinétique est constante, ce qui retrouve le travail moteur.

### P12 — Relance après un arrêt

À 36 km/h, $v=10\ \mathrm{m\,s^{-1}}$. Chaque relance demande $\Delta E_c=mv^2/2=\mathbf{25\ kJ}$.

### P13 — Nombre de cycles

La dépense par cycle est $250+10\times25=500$ kJ. La descente à vitesse constante n’exige pas de travail moteur positif. L’énergie disponible autorise environ **12 cycles**, donc **36 km** puisque chaque cycle couvre 3 km.

### P14 — Échauffement des quatre disques

Les quatre disques reçoivent ensemble 250 kJ au cours de la descente. Leur capacité thermique totale vaut $4\times2{,}5\times500=5000\ \mathrm{J\,K^{-1}}$. On obtient **$\Delta T=50$ K**, soit une élévation de 50 °C.

### P15 — Augmenter l’autonomie

Alléger la voiture réduit les coûts $mg\Delta h$ et $mv^2/2$ de chaque cycle. Une récupération d’énergie pendant le freinage ou la descente pourrait en restituer une partie aux relances. Le réservoir initial peut alors assurer un parcours plus long à pression et volume initiaux fixés.

## Sources

[Sujet officiel](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/b-mp_20_sujet_principal-scav.pdf) · [Rapport de mathématiques](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/rapport_conc_b_2020_mathematiques.pdf) · [Rapport de physique](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/rapport_conc_b_2020_physique.pdf)
