# DNB Professionnelle — Sciences 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/84f12cf55512323ff70dfa1f0d7e0182368a5e13#diff-95072707da7138d6954af3eca929571260b1eba51eb0db3d8b5397002424f69c) |

## Présentation du sujet

Épreuve de **Sciences** du diplôme national du brevet, **série professionnelle**, session 2025 (code 25PROSCMEAG1) : durée **1 h 00**, notée sur **50 points**. Le candidat traite les **deux disciplines sur la même copie** : la **physique-chimie** (30 minutes, 25 points, questions 1 à 6) puis la **technologie** (30 minutes, 25 points, questions 1 à 4). La page 8/8 (document réponse n°1) est à rendre avec la copie. L'usage de la calculatrice (mode examen actif, ou « type collège ») est autorisé ; le dictionnaire est interdit. En physique-chimie, les traces de recherche comptent dans la notation même si la réponse est inachevée.

- **Physique-chimie — « La pollution plastique des océans »** : composition atomique de la molécule de chlorure de vinyle (Q1) ; flottabilité du PVC dans l'eau de mer (Q2) ; produits de la combustion du PVC mis en évidence en laboratoire (Q3) ; protocole de mesure du pH de la solution obtenue (Q4) ; nature acide de cette solution (Q5) ; pictogramme de danger adapté (Q6). **Les parties 1 et 2 sont indépendantes.**
- **Technologie — « Station d'eau potable autonome »** : complémentarité des éoliennes et des panneaux solaires photovoltaïques (Q1) ; hauteur maximale de pompage en fonctionnement optimal, à partir du graphique de la figure 2 (Q2) ; tableau d'association composants / fonctions (Q3) ; programme Scratch de commande de la pompe à partir de l'algorigramme de la figure 4 (Q4).

## Physique-Chimie (30 minutes — 25 points)

**Partie 1 — Le polychlorure de vinyle** (partie indépendante de la partie 2)

### Q1
#### Solution
La formule chimique de la molécule de chlorure de vinyle est $\mathrm{C_2H_3Cl}$. D'après le document 1 (extrait de la classification périodique), la molécule contient :

- **2 atomes de carbone** (symbole C, numéro atomique 6, nom « Carbone ») ;
- **3 atomes d'hydrogène** (symbole H, numéro atomique 1, nom « Hydrogène ») ;
- **1 atome de chlore** (symbole Cl, numéro atomique 17, nom « Chlore »).

**La molécule de chlorure de vinyle contient 2 atomes de carbone, 3 atomes d'hydrogène et 1 atome de chlore.**

### Q2
#### Solution
D'après le document 2, une matière plastique **coule** dans l'eau de mer si sa masse volumique est **plus grande** que celle de l'eau de mer, dont la masse volumique moyenne vaut $1\,030\ \text{g/L}$.

Or le document 2 donne pour le PVC :

$$\rho_{\text{PVC}} = 1\,350\ \text{g/L}$$

$$1\,350\ \text{g/L} > 1\,030\ \text{g/L}$$

**Le PVC coule dans l'eau de mer**, car sa masse volumique ($1\,350\ \text{g/L}$) est supérieure à celle de l'eau de mer ($1\,030\ \text{g/L}$).

**Partie 2 — Combustion du PVC**

### Q3
#### Solution
D'après le document 4, le sulfate de cuivre anhydre qui **devient bleu** est le test positif de la présence d'**eau** ($\mathrm{H_2O}$), et l'eau de chaux qui **se trouble** est le test positif de la présence de **dioxyde de carbone** ($\mathrm{CO_2}$).

Les deux observations faites lors de la combustion du PVC (document 3) mettent donc en évidence **deux produits de la combustion** :

- **l'eau** $\mathrm{H_2O}$ (le sulfate de cuivre anhydre devient bleu) ;
- **le dioxyde de carbone** $\mathrm{CO_2}$ (l'eau de chaux se trouble).

### Q4
#### Solution
**Protocole expérimental de mesure du pH** après barbotage du gaz de combustion dans l'eau déminéralisée

Mettre des lunettes de protection et des gants adaptés. Placer la solution à tester dans un bécher propre et choisir l'une des deux méthodes.

- **Avec un pH-mètre**, prévoir de l'eau distillée et deux solutions de pH connu pour l'étalonnage (pH 7 et pH 4 par exemple).
  1. Étalonner le pH-mètre avec les solutions de pH 7 puis de pH 4 en rinçant la sonde à l'eau distillée entre les deux.
  2. Rincer à nouveau la sonde à l'eau distillée et l'égoutter sans la frotter.
  3. Plonger la sonde dans la solution aqueuse en agitant doucement.
  4. Attendre que la valeur affichée se stabilise, puis la lire.
- **Avec du papier pH**, prévoir le nuancier et une tige de verre propre.
  1. Déposer une goutte de la solution sur un morceau de papier pH à l'aide d'une tige de verre propre.
  2. Comparer la couleur obtenue avec le nuancier fourni.
  3. En déduire une valeur approchée du pH.

```text
   bécher contenant la solution aqueuse
   ┌─────────────────────┐
   │  ~~~~~~~~~~~~~~~~~  │   sonde du pH-mètre
   │  ~~~~~~~~~~~~~~~~~  │   plongée dans la solution, agitation douce
   └─────────────────────┘   lecture après stabilisation de l'affichage
```

### Q5
#### Solution
Le pH mesuré vaut 2. Or une solution aqueuse est **acide** lorsque son pH est **strictement inférieur à 7** (et basique lorsqu'il est supérieur à 7).

$$2 < 7$$

**La solution obtenue est acide**, car son pH (2) est inférieur à 7.

### Q6
#### Solution
Une solution de pH égal à 2 est **très acide**. Elle peut provoquer des brûlures de la peau et des lésions des yeux.

**Le pictogramme a) « Corrosif »** peut donc figurer sur le flacon de cette solution. Le pH seul ne permet pas de conclure que la solution est inflammable (b) ou dangereuse pour l'environnement (c).

## Technologie (30 minutes — 25 points)

### Q1
#### Solution
Les éoliennes et les panneaux solaires photovoltaïques sont deux sources d'énergie **intermittentes et complémentaires** :

- les **panneaux solaires** produisent surtout **le jour, par temps ensoleillé** ;
- les **éoliennes** produisent quand la **vitesse du vent** le permet, ce qui peut arriver **la nuit ou par temps couvert**, quand les panneaux ne produisent pas (ou peu).

Les associer permet donc de **lisser la production d'électricité** au cours de la journée et de limiter les périodes sans recharge des batteries. Quand les deux sources ne produisent rien, les batteries peuvent alimenter la pompe grâce à l'énergie stockée. Le réservoir permet à la population de se servir en eau **24 h/24**.

### Q2
#### Solution
Pour un fonctionnement **optimal**, le débit de la pompe doit être **supérieur à 4 m³/h** (énoncé). La courbe de la figure 2, hauteur de pompage en fonction du débit, est **décroissante** : plus le débit augmente, plus la hauteur de pompage possible diminue.

Sur la figure 2, on part de **4 m³/h** sur l'axe horizontal, on monte jusqu'à la droite puis on lit **30 m** sur l'axe vertical.

La **hauteur limite est donc de 30 m**. À cette hauteur, le débit maximal vaut seulement 4 m³/h. Pour dépasser ce débit, il faut une **hauteur de pompage strictement inférieure à 30 m**.

### Q3
#### Solution
D'après la figure 1 et le texte de présentation, le tableau A se complète ainsi :

| Fonctions | Composants associés |
|---|---|
| Amener l'eau au système | **Pompe d'aspiration de l'eau** (composant 1) |
| Débarrasser l'eau de ses impuretés | **Système de filtration** (composant 4) |
| Alimenter le système en énergie | **Panneaux solaires photovoltaïques** (3) et **éoliennes** (2) |
| Stocker l'eau potable | **Réservoir** (composant 5) |
| Contenir et transporter le système | **Conteneur** (composant 6) |

### Q4
#### Solution
D'après la figure 4, la pompe démarre quand le niveau bas est détecté et s'arrête quand le niveau haut est atteint. Dans les quatre cases du document réponse n°1, on inscrit de haut en bas **Bas**, **Démarrer la pompe**, **Haut** puis **Arrêter la pompe**.

```text
quand le drapeau vert est cliqué
répéter indéfiniment
    si (Niveau Réservoir = Bas) alors
        Démarrer la pompe
    fin
    si (Niveau Réservoir = Haut) alors
        Arrêter la pompe
    fin
fin
```

Entre les deux niveaux, aucun des deux tests n'est vrai. La pompe **conserve son état**. Elle continue donc à fonctionner pendant le remplissage et reste arrêtée pendant que le niveau redescend.

## Bilan

- **Physique-chimie** : la molécule de chlorure de vinyle $\mathrm{C_2H_3Cl}$ contient **2 atomes de carbone, 3 atomes d'hydrogène et 1 atome de chlore** (Q1). Le PVC **coule** dans l'eau de mer car $\rho_{\text{PVC}} = 1\,350\ \text{g/L} > 1\,030\ \text{g/L}$ (Q2). La combustion du PVC produit notamment de **l'eau** (sulfate de cuivre anhydre bleui) et du **dioxyde de carbone** (eau de chaux troublée) (Q3). Le pH se mesure au **pH-mètre étalonné** ou au **papier pH** (Q4) ; avec $\mathrm{pH} = 2 < 7$, la solution est **acide** (Q5) et le flacon peut porter le pictogramme **« Corrosif »** (Q6).
- **Technologie** : éoliennes et panneaux solaires se **complètent** pour limiter les périodes sans recharge des batteries (Q1). La hauteur de pompage doit rester **inférieure à 30 m** pour que le débit dépasse 4 m³/h (Q2). Associations du tableau A : pompe → amener l'eau, filtration → débarrasser des impuretés, panneaux solaires + éoliennes → énergie, réservoir → stocker, conteneur → contenir/transporter (Q3) ; programme Scratch : boucle infinie avec les tests « Niveau Réservoir = Bas » → démarrer la pompe et « Niveau Réservoir = Haut » → arrêter la pompe (Q4).
