# DNB Générale — Sciences 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0fbfd1e960ca4589bfbd09beb60221efc6e21649#diff-2edcab28205b5d868b8259627b6f20dbd381dc774dbd664ac491634c7e7a3abe) |

## Présentation du sujet

L’épreuve dure **1 h** et vaut **50 points**, soit 30 minutes et 25 points par discipline. Les deux parties se traitent sur la même copie, sans calculatrice ni dictionnaire.

- **Sciences de la vie et de la Terre.** Un patient de 33 ans s’est blessé avec un outil de jardinage. La lecture du calendrier et le schéma du test sont accessibles d’emblée. Réserver dix minutes pour justifier les trois traitements en Q3b.
- **Technologie.** Le constructeur d’un échographe veut transmettre une vidéo HD et améliorer l’autonomie de l’appareil. Le point délicat est l’emboîtement des conditions en Q4. Garder dix minutes pour compléter et vérifier le programme.

**Compléter l’annexe de la page 8** pour les Q1 et Q4 de technologie et la rendre avec la copie.

## Sciences de la vie et de la Terre

Le médecin s’appuie d’abord sur le carnet de santé pour connaître les vaccinations reçues, puis sur un test sanguin pour évaluer la protection du patient.

### Q1
> [!INDICATION]
> Suivre la ligne du calendrier qui contient le mot « Tétanos ». S’arrêter à l’âge actuel du patient.

> [!INDICATION]
> Associer chaque date du carnet à une croix. Pour une tranche d’âges, les deux âges limites sont inclus.

#### Solution

Chaque croix du document 1 correspond à une injection.

| Période | Calendrier du document 1 | Carnet du patient |
|---|---|---|
| Première année | 2, 4 et 11 mois | Trois injections aux âges prévus |
| Enfance et adolescence | 6 ans puis entre 11 et 13 ans | Injections à 6 et 13 ans |
| Âge adulte jusqu’à 33 ans | Rappel à 25 ans | Aucune injection inscrite |

À 33 ans, le patient a reçu cinq des six injections prévues à son âge. **Il n’est plus à jour car le rappel de 25 ans manque depuis huit ans.**

> [!PIEGE]
> La mention « Tous les 10 ans » ne s’applique qu’après 65 ans.

### Q2
> [!INDICATION]
> Repérer sur la plaquette l’endroit où le sang est déposé et celui où l’on observe le résultat.

> [!INDICATION]
> Relever dans le document 2 le nombre de bandes qui correspond à un test négatif.

#### Solution

**Plaquette-test après dix minutes — résultat négatif**

```text
  ┌───────────────────────────────────────┐
  │              ┌────────────────────┐   │
  │     ○        │         █          │   │
  │              └────────────────────┘   │
  └───────────────────────────────────────┘
        ↑                  ↑
  Zone de dépôt      Zone de lecture
 (sang et diluant)  (une bande colorée)
```

Le cercle indique le dépôt d’une goutte de sang et du diluant. Après dix minutes, **une seule bande colorée** apparaît dans la fenêtre rectangulaire. D’après le document 2, la protection contre le tétanos est **insuffisante ou absente**.

> [!METHODE]
> Cacher la conclusion. Le titre, les légendes et le dessin doivent suffire à reconnaître le test et à lire son résultat.

### Q3a
> [!INDICATION]
> Partir du premier losange du document 3 et relever la branche suivie à chaque décision.

#### Solution

1. Le médecin vérifie si la vaccination contre le tétanos est à jour. Comme le rappel manque, il suit la branche **« NON »**.
2. Il réalise le **test de dosage rapide des anticorps dirigés contre la toxine tétanique**.
3. Le résultat négatif de la Q2 correspond, dans l’arbre, à la branche **« Absence d’anticorps »**. Elle aboutit au **protocole C**.

> [!PIEGE]
> Le carnet seul ne permet pas de choisir entre B et C. Si le dosage révélait la présence d’anticorps, il faudrait suivre la branche qui mène à B.

### Q3b
> [!INDICATION]
> D’après l’introduction, quelle substance provoque le tétanos et quel organisme la produit ?

> [!INDICATION]
> Pour chaque élément du protocole, chercher ce sur quoi il agit. Quand deux traitements visent le même danger, comparer le délai et la durée de leur action.

#### Solution

La bactérie *Clostridium tetani* produit la toxine responsable du tétanos. Le patient est insuffisamment protégé contre cette toxine et la plaie peut aussi contenir d’autres bactéries provenant de l’outil.

- **La sérothérapie immédiate** fournit des anticorps déjà formés qui neutralisent la toxine. Ils agissent presque immédiatement, ce qui répond à l’urgence. D’après la note 2 du document 3, cette protection ne dure que quelques jours.
- **La vaccination immédiate** stimule les lymphocytes du patient, qui produisent des anticorps spécifiques. Cette réponse prend du temps, d’où l’intérêt de vacciner dès la consultation. Grâce à la mémoire immunitaire, la protection prend le relais de la sérothérapie et dure plus de dix ans selon la note 3.
- **Les antibiotiques** agissent sur les bactéries introduites dans la plaie par l’outil. Ils permettent de stopper l’infection décrite dans la note 1.

> [!METHODE]
> **Rappel de cours.** La protection est *passive* quand le patient reçoit des anticorps déjà formés. Elle est *active* quand son organisme apprend à les produire en réponse au vaccin.

## Technologie

Après avoir identifié les échanges sur le schéma de l’échographe, on choisit une liaison sans fil et une batterie, puis on programme le voyant.

### Q1
> [!INDICATION]
> Prendre la ligne ⑥ comme modèle. Suivre chaque flèche de son origine à sa destination et placer une croix par groupe de colonnes.

> [!INDICATION]
> Dans le document 1, quel tracé (pointillés ou trait plein) relie les éléments qui se transmettent de l'énergie électrique ? Comparer la flèche ① à la flèche ⑥.

#### Solution

**Rappel de cours.** La nature décrit ce qui circule ou l’action effectuée. Le type de flux dépend du rôle de la liaison. Elle peut fournir de l’énergie à un composant ou transmettre une information, telle qu’une commande.

| Flèche | Signal sonore | Signal lumineux | Courant électrique | Ondes radio (sans fil) | Consigne utilisateur | Flux d’énergie | Flux d’information |
|---|---|---|---|---|---|---|---|
| ① | | | X | | | X | |
| ② | | | | | X | | X |
| ③ | | X | | | | | X |
| ④ | X | | | | | | X |
| ⑤ | | | | X | | | X |
| ⑥ | | X | | | | | X |

- **①** Le connecteur alimente le module de gestion en courant électrique. La flèche est en pointillés.
- **②** En appuyant sur le bouton marche/arrêt, le médecin donne un ordre.
- **③ et ⑥** Les voyants signalent au médecin la connexion à la tablette et l’état de l’alimentation.
- **④** Les ultrasons servent à obtenir un écho pour former l’image. Le signal sonore est en trait plein, comme les autres flux d’information. Une autre flèche, en pointillés, représente l’alimentation électrique de l’émetteur par la carte.
- **⑤** La tablette envoie les consignes et reçoit les résultats par la même liaison radio.

### Q2
> [!INDICATION]
> Quelle ligne sous le graphique décrit l’usage demandé ? Quelle grandeur figure sur l’axe vertical ?

> [!INDICATION]
> Suivre horizontalement la graduation du débit nécessaire. Écarter les technologies dont toute la zone se trouve en dessous.

#### Solution

Le **débit** mesure la quantité de données transmise par seconde. La **portée** indique la distance à laquelle les appareils peuvent communiquer.

Le document 2 donne un débit nécessaire de **10 Mbit/s** pour une vidéo d’échographie HD. Les zones du NFC et du Bluetooth V2 à V4 restent sous cette graduation. La zone du Wi-Fi s’étend au-dessus et offre aussi la plus grande portée des trois solutions.

Le constructeur doit choisir le **Wi-Fi (802.11g ou 802.11n)**. Le débit suffit à trancher, puisque le sujet ne fixe aucune distance minimale entre la tablette et l’échographe.

> [!PIEGE]
> Les 128 kbit/s concernent l’envoi d’une seule image en une seconde.

### Q3
> [!INDICATION]
> Comparer les deux batteries ligne par ligne. Quelles caractéristiques s’améliorent, restent identiques ou se dégradent ?

> [!INDICATION]
> Imaginer que les deux batteries ont la même masse et alimentent le même appareil. Que permet alors de comparer la première ligne du tableau ?

#### Solution

**Rappel de cours.** Le wattheure (Wh) est une unité d’énergie. La valeur en Wh/kg donne l’énergie que peut stocker un kilogramme de batterie. À puissance consommée constante, la durée de fonctionnement entre deux charges est proportionnelle à l’énergie disponible.

**Autonomie et masse.** Le document 3 indique 170 Wh/kg pour la Li-ion et 60 Wh/kg pour la Ni-Cd. Pour des batteries de même masse, on note $k$ le rapport des énergies stockées.

$$
k = \frac{E_{\text{Li-ion}}}{E_{\text{Ni-Cd}}}
$$

Pour un kilogramme de chaque batterie, les énergies se lisent directement en Wh.

$$
k = \frac{170}{60}
$$

$$
\boxed{k \approx 2{,}8}
$$

Sans calculatrice, on vérifie l’ordre de grandeur en remarquant que le triple de 60 Wh vaut 180 Wh, un peu plus que 170 Wh. À puissance identique, **l’autonomie est donc presque triplée sans augmenter la masse**. Inversement, pour conserver la même autonomie, une batterie Li-ion plus légère suffit.

**Pollution.** Le tableau indique une pollution élevée pour la Ni-Cd et **faible pour la Li-ion**. La Ni-Mh est aussi classée « faible », mais ses 85 Wh/kg représentent la moitié des 170 Wh/kg de la Li-ion.

En passant de la Ni-Cd à la Li-ion, le constructeur accepte de payer 0,70 € par Wh contre 0,60 € auparavant. La durée de vie annoncée reste de 2 à 3 ans.

> [!PIEGE]
> L’autonomie se mesure entre deux charges. La durée de vie indique au bout de combien d’années il faut remplacer la batterie.

### Q4
> [!INDICATION]
> Repérer dans le document 4 les mots qui indiquent combien de fois le programme doit examiner l’état de la batterie.

> [!INDICATION]
> Suivre le contour du premier « si ». Quel test sépare la branche qui contient les deux attentes de celle qui peut allumer le voyant rouge ?

> [!INDICATION]
> Pendant une attente, la LED conserve son état. Quelle action placer entre les deux attentes pour obtenir un clignotement ?

#### Solution

Une information **booléenne** prend deux valeurs possibles, *Vrai* ou *Faux*. Chaque bloc « si » teste une information de ce type.

Les sept cases à remplir, de haut en bas, sont **Répéter**, **Charge en cours**, **Vrai**, **orange**, **Éteindre**, **sinon** et **Vrai**.

```text
Répéter indéfiniment
    si Charge en cours = Vrai alors
        si Batterie chargée = Vrai alors
            Allumer la LED Alimentation en vert
        sinon
            Allumer la LED Alimentation en orange
            Attendre 1 seconde
            Éteindre la LED Alimentation
            Attendre 1 seconde
        fin si
    sinon
        si Batterie déchargée = Vrai alors
            Allumer la LED Alimentation en rouge
        sinon
            Allumer la LED Alimentation en vert
        fin si
    fin si
```

Le **sinon** à compléter se rattache au premier test, « Charge en cours ». On peut vérifier le programme en suivant les quatre chemins possibles.

| Charge en cours | Résultat du deuxième test rencontré | État du voyant |
|---|---|---|
| Oui | La batterie est chargée | Vert fixe |
| Oui | La batterie n’a pas fini de charger | Orange pendant 1 s, puis éteint pendant 1 s, en boucle |
| Non | La batterie est déchargée | Rouge fixe |
| Non | La batterie n’est pas déchargée | Vert fixe, déjà indiqué dans l’annexe |

> [!METHODE]
> Suivre deux tours de boucle. La LED orange s’éteint au bout d’une seconde. Une seconde plus tard, le programme vérifie de nouveau l’état de la batterie. La LED se rallume en orange si la charge se poursuit.

## Bilan

- **Lire un arbre de décision.** Justifier chaque branche par un renseignement précis, ici le rappel manquant puis le résultat du test.
- **Justifier un choix technique.** Comparer les débits au seuil demandé. Pour les autonomies, préciser ce qu’on garde constant, ici la masse de la batterie et la puissance de l’appareil.
- **Vérifier un programme.** Associer chaque « sinon » à son « si », parcourir toutes les branches et suivre le voyant pendant les attentes.
