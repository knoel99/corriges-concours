# Bac général Terminale — Physique-chimie (spécialité) — jour 2 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bf896200f38a3f835d4751545758e575ec6045bf#diff-2ad40fff2689f965bfb401cada19621145a8d6aee192936ef93c9f058a908fbd) |

## Présentation du sujet

L’épreuve du 17 juin 2026 dure 3 h 30, calculatrice autorisée dans les conditions indiquées par le sujet. Elle compte 34 questions réparties en trois exercices indépendants. Le kéfir de fruit (9 points) fait travailler le titrage conductimétrique, une loi de vitesse d’ordre 1, la spectroscopie infrarouge et la CCM. La yaourtière (5,5 points) relie énergie, puissance et décroissance exponentielle de la température. TESS (5,5 points) associe dynamique orbitale, loi de Kepler et exploitation d’un transit.

Les calculs directs de durée, de flux et de période sont abordables si les unités sont posées dès le départ. Le titrage expérimental et le dernier calcul sur le transit demandent de construire une démarche à partir des figures. On peut réserver 1 h 30 au kéfir, 50 min à chacun des deux autres exercices et 20 min à la relecture, à la vérification des unités et à l’annexe à rendre. En cas de blocage, lire une indication, reprendre la recherche et déplier ensuite la solution.

## Exercice 1 — Le kéfir de fruit (9 points)

## 1. Détermination de la concentration des ions chlorure présents dans l’eau du robinet

**Rappel de cours.** Un titrage relie une quantité initiale inconnue à la quantité de réactif titrant versée à l’équivalence. En conductimétrie, il faut suivre l’ensemble des ions dissous, y compris les ions spectateurs. Une courbe de quantité de matière permet de les recenser. Pour passer à leur concentration, on tient compte du volume du mélange.

### Q1

> [!INDICATION]
> Repérer la solution que l’on ajoute progressivement et placer l’appareil de mesure de la conductivité là où a lieu le mélange.

#### Solution

```text
Support à pince ── Burette graduée
                   Solution titrante de nitrate d’argent
                         Robinet
                            ↓        ┌──── Conductimètre
               ┌                     │         ┐
               │ Eau du robinet      │         │  Bécher
               │ (solution titrée) Cellule     │
               │       Barreau aimanté         │
               └───────────────────────────────┘
                     Agitateur magnétique
```

Le bécher contient **250,0 mL de solution titrée**, ici l’eau du robinet. La burette graduée, fixée à un support, contient la **solution titrante de nitrate d’argent** de concentration connue. La cellule conductimétrique est reliée au conductimètre et immergée dans le bécher. Le barreau aimanté homogénéise le mélange entre les ajouts.

### Q2

> [!INDICATION]
> Relever le volume d’eau prélevé et la concentration du titrant. Les commentaires du programme donnent les unités attendues.

#### Solution

```python
V1 = 250.0
C = 1.00e-2
```

`V1` est le volume de solution titrée, en millilitres. `C` est la concentration de la solution titrante, en moles par litre. Le programme utilise `C1` pour la concentration choisie pour la simulation de l’eau du robinet.

### Q3

> [!INDICATION]
> Utiliser les coefficients de l’équation de précipitation pour relier les quantités réagissantes à l’équivalence.

> [!INDICATION]
> Exprimer chaque quantité de matière par le produit d’une concentration et d’un volume. Les deux volumes du programme sont exprimés dans la même unité.

#### Solution

Un ion argent réagit avec un ion chlorure pour former une entité de chlorure d’argent solide. À l’équivalence, la quantité d’ions argent versée correspond donc à la quantité initiale d’ions chlorure. Après simplification du facteur de conversion commun en litres, on obtient

$$
C V_E = C_1 V_1
$$

La ligne 7 s’écrit donc

```python
VE = C1 * V1 / C
```

Le rapport des concentrations est sans dimension. Le calcul conserve l’unité de `V1`, le millilitre.

### Q4

> [!INDICATION]
> Pour chacun des trois volumes, déterminer combien d’ions argent ont effectivement réagi. Repérer le réactif limitant après l’équivalence.

#### Solution

Un ion argent consommé forme une entité de précipité. À l’origine, aucun ion argent n’a été versé et la quantité de précipité est nulle. À l’équivalence, tous les ions argent ajoutés ont réagi et la quantité de précipité vaut $C V_E$ avec $V_E$ en litres. Après l’équivalence, les ions argent sont en excès et les ions chlorure sont épuisés. Il s’est donc formé la même quantité de précipité à $V_E$ et à $V_{\max}$.

La ligne 15 reprend le facteur de conversion `0.001` des lignes 11 et 13.

```python
nproduit = [0, C * VE * 0.001, C * VE * 0.001]
```

> [!PIEGE]
> À $V_{\max}$, une partie des ions argent versés reste en solution. La quantité calculée avec le volume total versé correspond alors à la quantité totale d’ions argent apportée.

### Q5

> [!INDICATION]
> Compter les ions nitrate apportés à chaque ajout et chercher ce que la réaction de précipitation change à cette quantité.

#### Solution

Dans la simulation, on suppose que le bécher ne contient initialement aucun ion nitrate. La solution de la burette apporte un ion nitrate par ion argent. La réaction ne consomme aucun ion nitrate, donc, pour $V$ en litres,

$$
\boxed{n(\mathrm{NO_3^-}) = C V}
$$

Au bord droit de l’annexe, pour $V=25\ \mathrm{mL}$, la quantité d’ions nitrate vaut $2{,}5\times10^{-4}\ \mathrm{mol}$. **Relier ce point à l’origine par une droite.** Elle suit le segment croissant du chlorure d’argent jusqu’à $V_E$ car, dans cette phase, une mole de nitrate est ajoutée pour chaque mole de précipité formée. Elle conserve sa pente quand la courbe du précipité devient horizontale.

### Q6

> [!INDICATION]
> Suivre les ions dissous de l’annexe et ceux de la Q5 de part et d’autre de l’équivalence.

> [!INDICATION]
> Avant l’équivalence, comparer les conductivités molaires des deux ions qui se remplacent. Après l’équivalence, repérer quels ions s’accumulent.

#### Solution

Dans le modèle des solutions diluées, la conductivité est la somme des contributions des ions dissous.

$$
\sigma = \sum_i \lambda_i c_i
$$

On utilise des concentrations en $\mathrm{mol\cdot m^{-3}}$ avec des conductivités molaires en $\mathrm{S\cdot m^2\cdot mol^{-1}}$ pour obtenir $\sigma$ en $\mathrm{S\cdot m^{-1}}$. Le chlorure d’argent solide est exclu de cette somme. Les quantités des autres ions présents initialement et spectateurs restent constantes, alors que leurs concentrations diminuent par dilution.

- **Avant l’équivalence, la conductivité baisse.** Un ion nitrate apporté compense en quantité de matière un ion chlorure qui précipite. La conductivité molaire ionique du nitrate est légèrement inférieure à celle du chlorure. L’augmentation du volume total contribue elle aussi à la baisse.
- **Après l’équivalence, la conductivité augmente.** Chaque ajout apporte à présent en solution les deux ions, argent et nitrate. Dans le modèle additif, on mélange alors la solution à l’équivalence avec le titrant, de conductivité voisine de $0{,}13\ \mathrm{S\cdot m^{-1}}$. Elle est supérieure à celle du mélange à l’équivalence, voisine de $0{,}036\ \mathrm{S\cdot m^{-1}}$ sur la figure 2.

La transition entre les deux régimes donne **le minimum de conductivité**.

### Q7

> [!INDICATION]
> Repérer sur la figure 2 le changement de pente entre les deux régimes décrits en Q6. Lire l’abscisse de leur intersection.

> [!INDICATION]
> Reprendre l’égalité des quantités à l’équivalence et utiliser la masse molaire pour convertir le résultat en grammes par litre.

#### Solution

On prolonge les deux portions quasi rectilignes de la figure 2 jusqu’à leur intersection. Le changement de pente se produit vers **$V_E\simeq 11\ \mathrm{mL}$**. Dans le prélèvement, la quantité initiale d’ions chlorure égale celle des ions argent versés à l’équivalence.

$$
C_{\mathrm{Cl^-}} V_1 = C V_E
$$

Le rapport $V_E/V_1$ peut être calculé avec les deux volumes en millilitres.

$$
C_{\mathrm{Cl^-}} = \frac{C V_E}{V_1}
$$

$$
C_{\mathrm{Cl^-}}\simeq 4{,}4\times10^{-4}\ \mathrm{mol\cdot L^{-1}}
$$

$$
C_m = M(\mathrm{Cl}) C_{\mathrm{Cl^-}}
$$

$$
\boxed{C_m \simeq 1{,}6\times10^{-2}\ \mathrm{g\cdot L^{-1}}}
$$

L’eau contient environ 16 mg d’ions chlorure par litre, bien en dessous des $2\ \mathrm{g\cdot L^{-1}}$ admissibles. **Elle convient à la fermentation sur ce critère.**

> [!PIEGE]
> L’annexe est issue d’une simulation fondée sur la valeur de `C1` du programme. C’est la figure 2 qui sert à mesurer la concentration de l’eau effectivement titrée.

## 2. Évolution de la cinétique de la réaction de fermentation

**Rappel de cours.** L’avancement relie les quantités formées et consommées par les coefficients stœchiométriques. Quand la vitesse de disparition est proportionnelle à la concentration du réactif, la concentration décroît exponentiellement. Le logarithme permet de vérifier cette loi à partir d’un ajustement affine.

### Q8

> [!INDICATION]
> Repérer dans l’équation de fermentation un autre produit que l’éthanol. Quelle grandeur peut-on mesurer à intervalles réguliers pour suivre sa formation ?

#### Solution

Le dioxyde de carbone est le produit gazeux de la fermentation. On peut **suivre le volume de dioxyde de carbone recueilli** au cours du temps à l’aide d’une seringue à gaz graduée. À température et pression constantes, le volume recueilli croît avec la quantité de gaz recueillie. Pour un suivi quantitatif de la production totale, il faudrait tenir compte de la part de dioxyde de carbone dissoute dans la boisson.

### Q9

> [!INDICATION]
> Écrire les quantités de glucose et d’éthanol en fonction d’un même avancement, puis remplacer la quantité d’éthanol par une expression issue de la mesure.

#### Solution

Dans le modèle de l’énoncé, l’éthanol est initialement absent. Le tableau d’avancement, limité aux espèces utiles pour le calcul, s’écrit comme suit.

$$
\begin{array}{lcc}
\text{État} & \text{Glucose} & \text{Éthanol} \\
\hline
\text{Initial} & n_{\mathrm{glu}}(t_0) & 0 \\
\text{Variation à la date }t & -x(t) & +2x(t) \\
\text{À la date }t & n_{\mathrm{glu}}(t_0)-x(t) & 2x(t)
\end{array}
$$

Comme le volume $V_{\mathrm{Boisson}}$ est considéré constant, la concentration mesurée permet d’obtenir l’avancement.

$$
x(t)=\frac{n_{\text{éth}}(t)}{2}
$$

$$
x(t)=\frac{C_{\text{éth}}(t)V_{\mathrm{Boisson}}}{2}
$$

En reportant dans la quantité de glucose à la date $t$, on obtient

$$
\boxed{n_{\mathrm{glu}}(t)=n_{\mathrm{glu}}(t_0)-\frac{C_{\text{éth}}(t)V_{\mathrm{Boisson}}}{2}}
$$

La division par le volume de boisson donne ensuite la concentration en glucose nécessaire au tracé.

### Q10

> [!INDICATION]
> Écrire deux expressions de la même vitesse de disparition, l’une à partir de la dérivée temporelle et l’autre à partir de l’ordre de la loi.

#### Solution

La concentration du réactif diminue au cours du temps. On prend l’opposé de sa dérivée pour que la vitesse de disparition soit positive.

$$
v_{\mathrm{disp}}(t)=-\frac{\mathrm dC_{\mathrm{glu}}}{\mathrm dt}(t)
$$

Une loi d’ordre 1 signifie que la vitesse est proportionnelle à la concentration du réactif, avec une constante $k$ positive.

$$
v_{\mathrm{disp}}(t)=k C_{\mathrm{glu}}(t)
$$

En identifiant les deux expressions, on obtient

$$
\boxed{\frac{\mathrm dC_{\mathrm{glu}}}{\mathrm dt}(t)+k C_{\mathrm{glu}}(t)=0}
$$

### Q11

> [!INDICATION]
> Dériver la fonction proposée, la substituer dans l’équation et vérifier la valeur qu’elle prend à l’instant initial.

#### Solution

Le facteur $C_{\mathrm{glu}}(0)$ est constant. La dérivée de l’exponentielle fait apparaître le coefficient $-k$.

$$
\frac{\mathrm d}{\mathrm dt}\bigl(C_{\mathrm{glu}}(0)\,\mathrm e^{-kt}\bigr) = -k C_{\mathrm{glu}}(0)\,\mathrm e^{-kt}
$$

Dans l’équation de la Q10, le terme dérivé annule donc le terme $k C_{\mathrm{glu}}(t)$. À $t=0$, l’exponentielle vaut 1 et on retrouve la concentration initiale. **La fonction proposée satisfait les deux conditions.**

$$
\boxed{C_{\mathrm{glu}}(t)=C_{\mathrm{glu}}(0)\,\mathrm e^{-kt}}
$$

### Q12

> [!INDICATION]
> Appliquer à l’expression de la Q11 la même opération qu’aux concentrations mesurées sur la figure 3. Comparer la forme obtenue à celle du tracé.

#### Solution

Pour les valeurs numériques de $C_{\mathrm{glu}}$ exprimées en $\mathrm{mol\cdot L^{-1}}$, le logarithme de la solution de la Q11 s’écrit

$$
\ln C_{\mathrm{glu}}(t)=\ln C_{\mathrm{glu}}(0)-kt
$$

C’est une fonction affine de $t$. La figure montre que **les points expérimentaux sont sensiblement alignés sur une droite décroissante**. Cela confirme la compatibilité des mesures avec une loi d’ordre 1 sur la fenêtre d’observation. L’ordonnée à l’origine renseigne sur la concentration initiale et le coefficient directeur donne $-k$, en $\mathrm{s^{-1}}$.

### Q13

> [!INDICATION]
> Identifier ce que représente l’ordonnée à l’origine. Retrouver la concentration initiale par l’opération inverse du logarithme, puis utiliser le volume et la masse molaire.

#### Solution

Dans la modélisation, l’ordonnée à l’origine est $-2{,}22$. En appliquant la fonction exponentielle, on retrouve une concentration positive.

$$
C_{\mathrm{glu}}(0)=\mathrm e^{-2{,}22}\ \mathrm{mol\cdot L^{-1}}
$$

La concentration initiale vaut environ $0{,}1086\ \mathrm{mol\cdot L^{-1}}$. La quantité de matière initiale est le produit de cette concentration par le volume de boisson. On en déduit la masse.

$$
m_{\mathrm{glu},0}=C_{\mathrm{glu}}(0)V_{\mathrm{Boisson}}M(\mathrm{C_6H_{12}O_6})
$$

$$
\boxed{m_{\mathrm{glu},0}\simeq 19{,}5\ \mathrm g}
$$

Cette estimation est proche de **20 g**, la masse de glucose introduite dans l’expérience. L’écart est de l’ordre de 2 %.

### Q14

> [!INDICATION]
> Lire $k$ dans l’équation de la droite. Convertir le temps de demi-réaction en heures pour le comparer à la durée minimale de la recette.

> [!INDICATION]
> Utiliser la signification du temps de demi-réaction ou le rapport de deux concentrations dans le modèle d’ordre 1.

#### Solution

La pente est négative et vaut $-k$. La constante de vitesse vaut donc $5{,}34\times10^{-6}\ \mathrm{s^{-1}}$. L’expression donnée conduit à

$$
t_{1/2}=\frac{\ln 2}{k}
$$

$$
t_{1/2}\simeq 1{,}30\times10^5\ \mathrm s
$$

$$
\boxed{t_{1/2}\simeq 36{,}1\ \mathrm h}
$$

La recette prévoit au moins 24 h. Si la loi ajustée reste valable jusque-là, à 24 h il reste plus de la moitié du glucose, puisque cette durée est inférieure au temps de demi-réaction. On peut chiffrer la fraction restante.

$$
\frac{C_{\mathrm{glu}}(t)}{C_{\mathrm{glu}}(0)}=\mathrm e^{-kt}
$$

$$
\frac{C_{\mathrm{glu}}(24\ \mathrm h)}{C_{\mathrm{glu}}(0)}\simeq 0{,}63
$$

On a évalué l’exponentielle pour $t=86\,400\ \mathrm s$. **Dans ce modèle, à 24 h la boisson contient encore du sucre.** La valeur de 63 % extrapole l’ajustement de la figure 3 au-delà de la durée mesurée, avec le glucose utilisé dans l’expérience.

## 3. Arôme de la boisson végétale de kéfir

**Rappel de cours.** Dans un spectre infrarouge en transmittance, une absorption se traduit par un creux. Pour une extraction liquide-liquide, la faible miscibilité des solvants permet de séparer les phases. En chromatographie sur couche mince, les taches sont comparées sur une même plaque et avec le même éluant.

### Q15

> [!INDICATION]
> Comparer les liaisons de la figure 4. Chercher une bande qui distingue les molécules et examiner sa largeur sur les deux spectres.

#### Solution

Le citral contient un groupe aldéhyde, avec une liaison C=O, et des doubles liaisons C=C. L’acide citrique contient des groupes carboxyle et un groupe hydroxyle. Il possède donc des liaisons C=O et O–H. Les deux spectres ont une bande forte de carbonyle autour de $1\,700\ \mathrm{cm^{-1}}$.

Le spectre B présente en plus une large absorption à grand nombre d’onde, dans le domaine des liaisons O–H. Il correspond donc à l’acide citrique. Les creux proches de $3\,000\ \mathrm{cm^{-1}}$ dans A sont associés à des liaisons C–H. La large bande caractéristique des liaisons O–H manque dans ce spectre, ce qui correspond à la structure du citral.

**A correspond au citral et B à l’acide citrique.**

### Q16

> [!INDICATION]
> Utiliser à la fois le tableau de solubilité des espèces et le tableau de miscibilité des solvants avec l’eau. Il faut pouvoir séparer la phase d’extraction du kéfir.

#### Solution

Le kéfir est un milieu aqueux. Pour extraire les trois espèces ensemble, on cherche un solvant dans lequel chacune est suffisamment soluble et qui forme une phase séparable de l’eau.

- **Eau** — Le limonène y est peu soluble et le citral très peu soluble.
- **Cyclohexane** — Il forme une phase séparée de l’eau et dissout bien le citral et le limonène. La solubilité de l’acide citrique y est nulle.
- **Acétate d’éthyle** — Sa miscibilité avec l’eau est faible. Le citral et le limonène y ont une solubilité convenable, et l’acide citrique y est très soluble selon le tableau.

**On choisit l’acétate d’éthyle pour l’extraction simultanée.**

### Q17

> [!INDICATION]
> Comparer la hauteur de la tache de la piste K à celles des taches obtenues avec les références C, L et A.

#### Solution

Sur une plaque de CCM, le rapport frontal est

$$
R_f=\frac{\text{distance entre le dépôt et la tache}}{\text{distance entre le dépôt et le front de l’éluant}}
$$

Sur la figure 6, la tache de K est alignée sur celle du dépôt A, près de la ligne de dépôt. Leurs rapports frontaux sont égaux dans les conditions de l’expérience. Les références citral et limonène migrent plus haut. **Parmi les espèces de référence, on identifie l’acide citrique dans l’extrait.** Son caractère acide permet d’expliquer le goût acidulé du kéfir.

## Exercice 2 — La yaourtière (5,5 points)

## 1. Fabrication des yaourts dans la yaourtière

**Rappel de cours.** La capacité thermique d’un système donne l’énergie nécessaire pour augmenter sa température d’un kelvin. Une puissance moyenne multipliée par une durée donne une énergie. Watt et seconde donnent le joule, alors que kilowatt et heure donnent le kilowattheure.

### Q1

> [!INDICATION]
> Utiliser la capacité thermique du système et la différence entre ses températures finale et initiale.

#### Solution

Toute la préparation et la yaourtière sont modélisées par un seul système de capacité thermique $C$. L’élévation de température entre 20 °C et 43 °C vaut 23 K. En l’absence de changement d’état, l’augmentation d’énergie interne due au chauffage se calcule par

$$
Q_{\mathrm{chauffage}} = C(\theta_{\mathrm{fab}}-\theta_{\mathrm{amb}})
$$

$$
\boxed{Q_{\mathrm{chauffage}}\simeq 9{,}2\times10^4\ \mathrm J}
$$

On multiplie $4{,}0\times10^3\ \mathrm{J\cdot K^{-1}}$ par $23\ \mathrm K$. Le transfert thermique utile est positif pour le système qui se réchauffe.

### Q2

> [!INDICATION]
> Exprimer l’énergie électrique consommée pendant A. Le pourcentage donné relie cette énergie au transfert utile calculé à la question précédente.

#### Solution

Pendant A, l’énergie électrique consommée est $P_A\Delta t_A$. Le coefficient $0{,}85$ donne la part utile transférée au système.

$$
Q_{\mathrm{chauffage}}=0{,}85 P_A\Delta t_A
$$

$$
\Delta t_A=\frac{Q_{\mathrm{chauffage}}}{0{,}85P_A}
$$

$$
\boxed{\Delta t_A\simeq 7{,}2\times10^2\ \mathrm s}
$$

Cela correspond à environ 12 min. L’étape de maintien dure le temps restant sur les 8 h de fonctionnement.

$$
\Delta t_B=8\ \mathrm h-\Delta t_A
$$

$$
\boxed{\Delta t_B\simeq 7\ \mathrm h\,48\ \mathrm{min}}
$$

Cette durée est de l’ordre de **7 h 50 min**. Durant B, la température est constante et l’apport d’énergie compense les transferts thermiques vers le milieu extérieur.

### Q3

> [!INDICATION]
> Additionner les énergies consommées pendant A et B en employant les unités du tarif. Identifier ensuite les dépenses communes à la préparation des sept pots.

#### Solution

On calcule séparément les énergies des deux étapes et on les additionne.

$$
E_{\text{élec}}=P_A\Delta t_A+P_B\Delta t_B
$$

Avec $P_A$ en kilowatts et $\Delta t_A$ en heures, on obtient environ $0{,}030\ \mathrm{kWh}$ pour A. Pour B, avec le même choix d’unités, on obtient environ $0{,}156\ \mathrm{kWh}$.

$$
E_{\text{élec}}\simeq 0{,}186\ \mathrm{kWh}
$$

**Dépenses pour sept pots**

- **Électricité de la yaourtière** — $0{,}186\times 0{,}20\simeq 0{,}037$ €.
- **Lait** — $0{,}700\times 1{,}05=0{,}735$ €.
- **Ferments lactiques** — 0,64 € pour un sachet de 2 g.

Le lot coûte environ 1,41 €. En divisant par sept, on trouve **environ 0,20 € par pot**, soit environ 0,15 € de moins que le produit comparable du commerce. Ce chiffrage porte sur le lait, les ferments et l’électricité consommée par la yaourtière durant les deux étapes de chauffage.

> [!METHODE]
> Pour comparer un coût de fabrication par lot à un prix unitaire, comparer les coûts pour le même nombre de pots. Ici, le tarif en euros par kilowattheure s’applique à l’énergie électrique consommée pendant chacune des deux étapes.

## 2. Refroidissement des yaourts dans le réfrigérateur

**Rappel de cours.** Dans le modèle de Newton, le flux sortant est proportionnel à l’écart entre la température du système et celle du milieu. Quand la température du milieu est constante, cet écart décroît exponentiellement. Le temps caractéristique $\tau$ indique la vitesse de cette évolution.

### Q4

> [!INDICATION]
> Penser aux échanges à travers un matériau, au mouvement de l’air autour du pot et aux échanges avec les parois à travers l’espace.

#### Solution

Il y a **conduction** dans le verre et aux contacts, **convection** entre la surface du pot et l’air du réfrigérateur, et **rayonnement thermique** échangé entre le pot et son environnement. Le flux de la loi de Newton fournie modélise la puissance thermique cédée par l’ensemble du système.

### Q5

> [!INDICATION]
> Appliquer la loi de Newton à la température d’entrée dans le réfrigérateur, puis étudier ce que devient l’écart de température.

#### Solution

À l’instant initial, le pot est à 30 °C. L’air du réfrigérateur est à 4,0 °C. La loi fournie donne

$$
\Phi_0=hS(\theta_0-\theta_{\text{réfri}})
$$

$$
\boxed{\Phi_0\simeq 4{,}9\ \mathrm W}
$$

On a multiplié $hS$, qui vaut $0{,}19\ \mathrm{W\cdot K^{-1}}$, par l’écart initial de 26 K. En se refroidissant, le pot se rapproche de la température du réfrigérateur. À $h$ et $S$ constants, **le flux sortant diminue avec l’écart de température et tend vers zéro**.

### Q6

> [!INDICATION]
> Identifier l’état d’équilibre entre le pot et l’air. Utiliser la capacité thermique du pot rempli et distinguer l’énergie perdue de la variation d’énergie interne.

#### Solution

Au bout d’un temps très long, le pot est en équilibre thermique avec l’air et sa température tend vers **$4{,}0\ ^\circ\mathrm C$**. Sa capacité thermique totale est

$$
C_P=m c_Y
$$

La valeur nominale de $C_P$ est $475\ \mathrm{J\cdot K^{-1}}$. L’énergie perdue est positive et vaut l’opposé de la variation d’énergie interne.

$$
E_{\mathrm{perdue}}=m c_Y(\theta_0-\theta_{\text{réfri}})
$$

$$
\boxed{E_{\mathrm{perdue}}\simeq 12\ \mathrm{kJ}}
$$

Le produit $475\times 26$ donne $12\,350\ \mathrm J$ avant arrondi.

### Q7

> [!INDICATION]
> Quelle durée correspond à une énergie imposée si la puissance thermique reste constante ? Utiliser les joules et les watts.

#### Solution

Pendant un transfert à la puissance constante $\Phi_0$, l’énergie cédée est $\Phi_0\Delta t_0$. La durée nécessaire pour céder une énergie $E$ s’écrit

$$
\Delta t_0 = \frac{E}{\Phi_0}
$$

Pour $E=12\ \mathrm{kJ}$, on obtient

$$
\boxed{\Delta t_0\simeq 2{,}4\times10^3\ \mathrm s}
$$

On obtient ainsi **environ 40 min**. Ce calcul applique le flux initial, le plus élevé du refroidissement, à toute la durée.

### Q8

> [!INDICATION]
> Évaluer la température initiale et la limite de l’exponentielle lorsque le temps devient grand. Dessiner la forme de la courbe entre ces deux niveaux.

> [!INDICATION]
> Calculer l’écart à l’asymptote pour $t=\tau$ et utiliser l’ordonnée ainsi obtenue ou la tangente initiale.

#### Solution

La température initiale est **$30\ ^\circ\mathrm C$**. La courbe décroît de moins en moins vite et se rapproche de l’asymptote à **$4{,}0\ ^\circ\mathrm C$**. Après une durée $\tau$, il reste une fraction $1/\mathrm e$ de l’écart de température initial.

$$
\theta(\tau)=\theta_{\text{réfri}}+\frac{\theta_0-\theta_{\text{réfri}}}{\mathrm e}
$$

$$
\theta(\tau)\simeq 13{,}6\ ^\circ\mathrm C
$$

L’horizontale à cette température coupe la courbe en un point d’abscisse **$\tau$**.

```text
θ (°C) ↑
  30   ●
       │╲
       │ ╲
       │   ╲
  13,6 ├·····●
       │     ┆ ╲__
       │     ┆    ╲______
   4,0 ├┄┄┄┄┄┼┄┄┄┄┄┄┄┄┄┄┄┄┄┄ asymptote
       │     ┆
       └─────┴──────────────────→ t
       0     τ
```

On peut aussi tracer la tangente à l’origine. Sa pente initiale est

$$
\theta'(0)=-\frac{\theta_0-\theta_{\text{réfri}}}{\tau}
$$

L’intersection de cette tangente avec l’asymptote horizontale a également pour abscisse $\tau$.

### Q9

> [!INDICATION]
> Calculer $\tau$ à partir des données. Pour comparer les deux durées, remplacer l’énergie perdue et le flux initial dans le quotient de la Q7 par leurs expressions littérales.

> [!INDICATION]
> Utiliser la température obtenue en Q8 pour interpréter physiquement l’état du pot au bout de $\tau$.

#### Solution

Le rapport entre la capacité thermique et le coefficient d’échange global donne le temps caractéristique.

$$
\tau=\frac{m c_Y}{hS}
$$

$$
\boxed{\tau=2{,}5\times10^3\ \mathrm s}
$$

La valeur correspond à environ 42 min, proche des 40 min de la Q7. L’énergie perdue avant arrondi vaut $m c_Y(\theta_0-\theta_{\text{réfri}})$. Le flux initial vaut $hS(\theta_0-\theta_{\text{réfri}})$. L’écart initial se simplifie quand on calcule leur rapport.

$$
\frac{E_{\mathrm{perdue}}}{\Phi_0}=\frac{m c_Y}{hS}
$$

Le flux réel du modèle diminue. Au bout d’une constante de temps, le pot est encore à environ $13{,}6\ ^\circ\mathrm C$ et il a perdu une fraction $1-\mathrm e^{-1}$ de l’énergie qu’il céderait jusqu’à l’équilibre, soit environ 63 %. **La valeur de $\tau$ mesure la rapidité de la décroissance. L’équilibre à 4,0 °C est atteint asymptotiquement dans le modèle.**

## Exercice 3 — Le satellite TESS (5,5 points)

## 1. Étude du système « TOI 270 »

**Rappel de cours.** Dans le repère de Frenet, le vecteur tangent est orienté selon le mouvement et le vecteur normal vers le centre de courbure. Pour un mouvement circulaire uniforme, le vecteur accélération pointe vers le centre du cercle et sa norme vaut $v^2/R$. La distance parcourue en une période est la circonférence de l’orbite.

### Q1

> [!INDICATION]
> Identifier l’astre qui attire la planète et comparer le sens de la force avec celui du vecteur normal de Frenet.

#### Solution

La gravitation exercée par E sur l’exoplanète 2 est attractive. La force est donc dirigée du point P vers E, comme $\vec u_N$. La distance entre les centres est $R_2$ et la norme de la force suit la loi de gravitation universelle.

$$
\boxed{\vec F=\frac{G M_E M_2}{R_2^2}\,\vec u_N}
$$

### Q2

> [!INDICATION]
> Faire le bilan des forces dans le référentiel donné. Projeter la deuxième loi de Newton sur la direction où agit la force.

#### Solution

Dans le référentiel centré sur l’étoile, supposé galiléen, l’exoplanète 2 est soumise à la seule force de gravitation exercée par E selon les hypothèses du sujet. La deuxième loi de Newton donne

$$
M_2\vec a=\vec F
$$

Le mouvement circulaire est uniforme, donc la composante tangentielle de l’accélération est nulle. La composante normale vaut $v_2^2/R_2$ et l’on obtient

$$
M_2\frac{v_2^2}{R_2}=\frac{G M_E M_2}{R_2^2}
$$

La masse de l’exoplanète se simplifie. En prenant la racine positive pour la norme de la vitesse,

$$
\boxed{v_2=\sqrt{\frac{G M_E}{R_2}}}
$$

### Q3

> [!INDICATION]
> Relier la vitesse à la longueur parcourue durant une révolution. Combiner cette expression avec celle de la Q2.

#### Solution

En une période $T_2$, la planète parcourt la circonférence de l’orbite, $2\pi R_2$.

$$
v_2=\frac{2\pi R_2}{T_2}
$$

On élève au carré et on identifie avec le carré de la vitesse fournie par la dynamique.

$$
\frac{4\pi^2 R_2^2}{T_2^2}=\frac{G M_E}{R_2}
$$

La multiplication par $R_2/G$ donne la masse de l’étoile.

$$
\boxed{M_E=\frac{4\pi^2 R_2^3}{G T_2^2}}
$$

### Q4

> [!INDICATION]
> La valeur de $G$ est en unités SI. Convertir le rayon et la période avant de prendre leurs puissances.

#### Solution

Le rayon de l’orbite vaut $1{,}08\times10^{10}\ \mathrm m$. La période $T_2$ vaut $984\,960\ \mathrm s$ après multiplication de 11,4 par les $86\,400\ \mathrm s$ d’une journée. En remplaçant ces valeurs dans

$$
M_E=\frac{4\pi^2 R_2^3}{G T_2^2}
$$

on obtient

$$
\boxed{M_E\simeq 7{,}69\times10^{29}\ \mathrm{kg}}
$$

La masse calculée est très proche des $7{,}68\times10^{29}\ \mathrm{kg}$ du tableau. L’écart relatif est inférieur à 1 %.

### Q5

> [!INDICATION]
> Les deux orbites sont décrites autour de la même étoile. Écrire la relation de Kepler pour les deux planètes, puis isoler la période inconnue.

#### Solution

Pour des orbites circulaires autour du même astre, le rapport entre le carré de la période et le cube du rayon orbital est commun aux deux planètes.

$$
\frac{T_1^2}{R_1^3}=\frac{T_2^2}{R_2^3}
$$

$$
T_1=T_2\left(\frac{R_1}{R_2}\right)^{3/2}
$$

Avec les deux rayons orbitaux en kilomètres, leur rapport est sans dimension. En prenant $T_2$ en jours, la période cherchée est directement obtenue en jours.

$$
\boxed{T_1\simeq 5{,}66\ \mathrm{jours}}
$$

La planète 1, plus proche de l’étoile, met moins de temps à faire un tour, conformément à la loi de Kepler.

## 2. Mesure expérimentale de la période de révolution $T_1$ de l’exoplanète 1

**Rappel de cours.** La profondeur du transit renseigne sur la part du disque stellaire occultée. Dans le modèle du sujet, la durée du transit correspond au temps que l’exoplanète met à parcourir le petit arc compris entre les deux contacts externes. Pour un mouvement uniforme, la fraction du temps orbital passée sur cet arc est égale à la fraction d’angle balayée.

### Q6

> [!INDICATION]
> Considérer la relation fournie en gardant le même rayon pour l’étoile. Examiner l’effet d’une augmentation du rayon de la planète.

#### Solution

Le rapport des aires des disques projetés est le carré du rapport de leurs rayons.

$$
\Delta P_{\mathrm{lum}}=\left(\frac{r_1}{r_E}\right)^2
$$

**Plus la planète est grande, plus la baisse de puissance relative pendant le transit est marquée.** Pour une même étoile, doubler le rayon de la planète multiplie la diminution de puissance par quatre.

### Q7

> [!INDICATION]
> Lire la puissance relative hors transit, puis la puissance relative minimale. En déduire la profondeur du transit et isoler le rayon dans la relation donnée.

#### Solution

Le niveau hors transit est voisin de $1{,}000$ et le fond du creux est voisin de $0{,}996$ sur la figure 3. La diminution est la différence entre ces deux lectures.

$$
\Delta P_{\mathrm{lum}}\simeq 4{,}0\times10^{-3}
$$

Cela représente environ $0{,}4\,\%$ du niveau hors transit. La relation donnée s’inverse en prenant la racine positive.

$$
r_1=r_E\sqrt{\Delta P_{\mathrm{lum}}}
$$

Avec $r_E=2{,}63\times10^5\ \mathrm{km}$, on trouve

$$
\boxed{r_1\simeq 1{,}7\times10^4\ \mathrm{km}}
$$

### Q8

> [!INDICATION]
> Relever sur la figure 3 les dates marquées par les deux traits verticaux. Sur la figure 2, étudier la distance projetée entre les centres des deux disques quand ils se touchent.

> [!INDICATION]
> Construire le triangle rectangle permettant d’exprimer $\sin\alpha$. Rapporter ensuite l’angle parcouru pendant le transit à celui d’un tour complet.

#### Solution

On lit sur la figure 3 un début de transit vers $-0{,}8\ \mathrm h$ et une fin vers $+0{,}8\ \mathrm h$. Le temps écoulé entre les deux contacts est donc d’environ $1{,}6\ \mathrm h$.

Sur la figure 2, à chacun de ces contacts, le bord de la planète est tangent au bord du disque de l’étoile. La séparation des centres, projetée perpendiculairement à la direction étoile-caméra, vaut alors $r_E+r_1$. Dans le triangle rectangle défini par la projection du rayon orbital, cette séparation est le côté opposé à $\alpha$ et $R_1$ est l’hypoténuse.

$$
\sin\alpha=\frac{r_E+r_1}{R_1}
$$

$$
\alpha\simeq\frac{r_E+r_1}{R_1}
$$

On trouve $\alpha\simeq 4{,}1\times10^{-2}\ \mathrm{rad}$, ce qui justifie l’approximation des petits angles. L’arc de transit est symétrique autour de la direction de la caméra. Son angle au centre est $2\alpha$. La vitesse angulaire étant constante, on a

$$
\frac{t_f-t_i}{T_1}=\frac{2\alpha}{2\pi}
$$

$$
T_1\simeq\frac{\pi R_1(t_f-t_i)}{r_E+r_1}
$$

Avec la durée lue en heures, on obtient environ $1{,}2\times10^2\ \mathrm h$.

$$
\boxed{T_1\simeq 5{,}1\ \mathrm{jours}}
$$

La période mesurée par cette méthode est du même ordre que celle calculée par la loi de Kepler en Q5, $5{,}66\ \mathrm{jours}$, avec un écart d’environ 10 %. Le résultat dépend du chronométrage graphique des contacts et du modèle de transit centré représenté par la figure 2.

> [!PIEGE]
> Les traits verticaux marquent des contacts entre les bords des disques. La séparation projetée des centres à ces contacts tient donc compte des deux rayons. L’angle balayé entre ces positions couvre les deux côtés de l’axe de visée.

## Bilan

- Pour un **titrage conductimétrique**, établir la stœchiométrie de l’équivalence, repérer la rupture de pente et distinguer les quantités suivies sur l’annexe des concentrations qui fixent la conductivité.
- Pour une **cinétique d’ordre 1**, prendre le logarithme de la concentration. Lire la concentration initiale à partir de l’ordonnée à l’origine et la constante de vitesse à partir de la pente. En analyse, croiser la structure des molécules avec les bandes IR, puis comparer les taches de CCM sur une même plaque.
- Pour un **bilan thermique**, calculer les énergies avec des unités compatibles, puis interpréter $\tau$ comme le délai au bout duquel l’écart à la température finale est divisé par $\mathrm e$.
- Pour un **transit**, la profondeur du creux donne un rapport d’aires. La largeur en temps, associée à la géométrie de l’orbite, donne une période à comparer à celle de Kepler.
