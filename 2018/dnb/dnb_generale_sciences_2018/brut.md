# DNB Générale — Sciences 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0fbfd1e960ca4589bfbd09beb60221efc6e21649#diff-dfeb052ad0fa9064ac5a7d9735fed159c4c9602cc656f1ec007ebb41a6ec07e7) |

## Présentation du sujet

L’épreuve dure **1 h** et vaut **50 points**. Chaque discipline compte pour 25 points et dispose de 30 minutes. Les sciences de la vie et de la Terre portent sur la prévention du tétanos après une blessure. La technologie étudie la transmission des images et l’alimentation d’un échographe portable.

Les deux disciplines se traitent sur la même copie, sans calculatrice ni dictionnaire. L’annexe de la page 8, à compléter pour les questions 1 et 4 de technologie, est à rendre avec la copie.

## Sciences de la vie et de la Terre

### Q1
#### Solution

Le carnet mentionne des injections à 2, 4 et 11 mois, puis à 6 et 13 ans. Ces cinq dates respectent le calendrier du document 1, qui prévoit la cinquième injection entre 11 et 13 ans. Le rappel suivant, prévu à 25 ans, ne figure pas dans le carnet. **À 33 ans, le patient n’est plus à jour. Il a huit ans de retard pour ce rappel.**

### Q2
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

Une seule bande se colore dans la zone de lecture. D’après le document 2, **la protection du patient contre le tétanos est absente ou insuffisante**.

### Q3a
#### Solution

Le médecin constate que la vaccination contre le tétanos n’est pas à jour. Il suit la branche « NON » du document 3 et effectue un dosage rapide des anticorps dirigés contre la toxine tétanique. Le test est négatif. **La branche « Absence d’anticorps » conduit au protocole C.**

### Q3b
#### Solution

- **La sérothérapie immédiate** apporte au patient des anticorps qui neutralisent la toxine tétanique. Ils le protègent presque aussitôt, mais seulement pendant quelques jours.
- **La vaccination immédiate** amène le patient à produire ses propres anticorps et met en jeu la mémoire immunitaire. Son effet est plus lent à apparaître. Elle prend le relais de la sérothérapie et assure, d’après le document 3, une protection de plus de dix ans.
- **Les antibiotiques** combattent les bactéries que l’outil de jardinage a pu introduire dans la plaie. Ils permettent ainsi de stopper l’infection bactérienne.

## Technologie

### Q1
#### Solution

**Tableau complété de l’annexe, page 8**

| Flèche | Signal sonore | Signal lumineux | Courant électrique | Ondes radio (sans fil) | Consigne utilisateur | Flux d’énergie | Flux d’information |
|---|---|---|---|---|---|---|---|
| ① | | | X | | | X | |
| ② | | | | | X | | X |
| ③ | | X | | | | | X |
| ④ | X | | | | | | X |
| ⑤ | | | | X | | | X |
| ⑥ | | X | | | | | X |

Le connecteur fournit de l’énergie électrique au module de gestion (①). Le médecin donne l’ordre de marche ou d’arrêt (②). Les voyants signalent la connexion (③) et l’état de l’alimentation (⑥).

Le signal sonore émis vers le patient (④) permet de recueillir un écho qui sert à former l’image. Le document 1 le représente en trait plein comme les autres flux d’information. La tablette et le module de communication échangent les consignes et les résultats par ondes radio (⑤).

### Q2
#### Solution

La vidéo d’échographie HD exige un débit de **10 Mbit/s**. Sur le graphique du document 2, les zones du NFC et du Bluetooth V2 à V4 restent entièrement sous ce seuil. Seul le **Wi-Fi (802.11g ou 802.11n)** permet de l’atteindre et de le dépasser. Il offre aussi la plus grande portée des trois solutions. Le constructeur doit donc retenir le Wi-Fi.

### Q3
#### Solution

**Augmenter l’autonomie sans alourdir l’échographe.** D’après le document 3, la batterie Li-ion stocke 170 Wh par kilogramme contre 60 Wh pour la Ni-Cd. Pour une même masse de batterie, on calcule le rapport $k$ des énergies stockées.

$$
k = \frac{E_{\text{Li-ion}}}{E_{\text{Ni-Cd}}}
$$

$$
k = \frac{170}{60}
$$

$$
\boxed{k \approx 2{,}8}
$$

À puissance consommée identique, l’autonomie est donc presque triplée. À autonomie égale, le constructeur peut aussi réduire la masse de la batterie.

**Réduire la pollution.** Le tableau classe la pollution de la batterie Li-ion comme faible et celle de la Ni-Cd comme élevée.

Les deux batteries ont la même durée de vie, de 2 à 3 ans. Le prix du Wh passe de 0,60 € à 0,70 €. Le constructeur accepte donc un surcoût.

### Q4
#### Solution

Les sept cases de l’annexe se complètent de haut en bas par **Répéter**, **Charge en cours**, **Vrai**, **orange**, **Éteindre**, **sinon** et **Vrai**.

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

Tant que la charge se poursuit sans être terminée, la LED reste une seconde allumée en orange puis une seconde éteinte. Le cycle dure deux secondes.

## Bilan

En SVT, le rappel manquant justifie le dosage. C’est le résultat négatif qui conduit au protocole C, associant protection immédiate, immunisation durable et lutte contre l’infection bactérienne.

En technologie, le Wi-Fi permet la transmission vidéo HD et la batterie Li-ion améliore l’autonomie à masse égale. Le voyant clignote en orange pendant la charge et passe au vert quand elle est terminée. Hors charge, il est rouge si la batterie est déchargée et vert dans le cas contraire.
