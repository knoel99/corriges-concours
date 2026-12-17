# Agro-Véto TB — Biotechnologies 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

**Couverture partielle.** Quatre réponses complètes (Q12 à Q15) et trois réponses partielles (Q17 à Q19, définitions et calcul général) sur les 24 questions. Les Q1 à Q11, Q16 et Q20 à Q24 sont hors de cette édition.

Le rapport relève une confusion fréquente entre liaison hydrogène et liaison de coordination à la question 13. Pour les questions de cinétique, préciser à chaque fois les unités et les conditions de concentration en substrat.

## Question 12 — Décoder un motif protéique

> [!INDICATION]
> Utiliser la ligne des codes à une lettre du document 6, puis lire sa note sur X. Compter les positions, y compris les deux positions variables.

### Solution

Le motif HXHXDH décrit six résidus successifs dans une chaîne polypeptidique. En toutes lettres, il se lit **histidine, acide aminé non spécifié, histidine, acide aminé non spécifié, aspartate, histidine**. H désigne l’histidine et D l’acide aspartique, présent surtout sous forme aspartate au pH physiologique. Chacun des deux X peut correspondre à un résidu quelconque, sans obligation qu’ils soient identiques.

## Question 13 — Expliquer une liaison métal–protéine

> [!INDICATION]
> Identifier une paire d’électrons disponible sur une chaîne latérale. Quelle espèce fournit cette paire et laquelle la reçoit ?

### Solution

Il s’agit de **liaisons de coordination**, aussi dites datives. Un azote du cycle imidazole d’une histidine peut donner un doublet électronique au cation métallique. Un oxygène du carboxylate d’un aspartate peut aussi servir de donneur. Le cation est l’accepteur des doublets. Plusieurs atomes donneurs contribuent ainsi à fixer l’ion dans son environnement protéique.

## Question 14 — Distinguer les fonctions d’un cofacteur métallique

> [!INDICATION]
> Envisager successivement le repliement de la protéine, la fixation d’un substrat et la transformation chimique. Ces fonctions peuvent coexister.

### Solution

Un ion métallique peut **stabiliser la structure** en coordonnant plusieurs chaînes latérales. Il peut aussi **fixer et orienter un substrat**, par exemple en interagissant avec un groupement chargé. Enfin, il peut **participer à la catalyse** en polarisant une liaison, en stabilisant une charge de l’état de transition ou en facilitant l’activation d’une molécule d’eau. Quand une métalloenzyme dépend de ce cofacteur, sa perte peut rendre l’enzyme inactive.

## Question 15 — Interpréter l’action de l’EDTA

> [!INDICATION]
> Le document 7 donne une constante de dissociation. Demander de quel côté de l’équilibre se trouve le métal lorsque cette constante est très petite.

### Solution

L’EDTA est un **chélateur**. Ses atomes donneurs peuvent se coordonner à un même ion métallique et former un complexe stable. Pour la dissociation du complexe $ML$ en métal $M$ et ligand $L$, $K_d=[M][L]/[ML]$. La très petite valeur citée dans le document 7 pour certains ions traduit une forte affinité du ligand pour le métal. En captant les ions accessibles, l’EDTA diminue la fraction de cofacteur disponible. La proportion de métalloenzyme fonctionnelle, et donc l’activité mesurée, peut diminuer. Ce raisonnement ne suffit pas à conclure à une dénaturation permanente de la protéine.

## Question 17 — Définir la constante catalytique (réponse partielle)

> [!INDICATION]
> Partir d’une vitesse maximale en quantité par volume et par seconde. Quelle division donne une quantité par site actif et par seconde ?

### Solution

Dans le modèle de Michaelis et Menten, $k_{\mathrm{cat}}=V_{\max}/[E]_T$, où $[E]_T$ désigne la concentration totale en sites catalytiques actifs. En conditions saturantes, c’est le nombre de molécules de substrat transformées par site et par unité de temps. Il s’exprime en $\mathrm{s}^{-1}$ si la vitesse est mesurée par seconde. À concentration identique d’enzyme et à saturation, le $k_{\mathrm{cat}}$ le plus élevé correspond à la vitesse maximale la plus élevée.

## Question 18 — Définir la constante de Michaelis (réponse partielle)

> [!INDICATION]
> Écrire la relation de Michaelis et Menten et chercher la concentration pour laquelle la vitesse initiale est la moitié de la vitesse maximale.

### Solution

La loi $v_0=V_{\max}[S]/(K_m+[S])$ donne $v_0=V_{\max}/2$ lorsque $[S]=K_m$. Le $K_m$ est donc une **concentration**. Un petit $K_m$ signifie que la demi-vitesse maximale est atteinte à faible concentration de substrat. L’assimilation de $K_m$ à une constante de dissociation du complexe enzyme–substrat nécessite des hypothèses supplémentaires.

## Question 19 — Comparer l’efficacité catalytique (réponse partielle)

> [!INDICATION]
> À très faible concentration en substrat, simplifier le dénominateur de la loi de vitesse. Regrouper les deux constantes qui figurent dans la pente.

### Solution

Quand $[S]\ll K_m$, la vitesse initiale vérifie $v_0\simeq(k_{\mathrm{cat}}/K_m)[E]_T[S]$. On compare donc les **efficacités catalytiques** en divisant chaque $k_{\mathrm{cat}}$ par le $K_m$ correspondant. Pour les exprimer en $\mathrm{M}^{-1}\,\mathrm{s}^{-1}$, convertir au préalable les concentrations en mol·L⁻¹ et les durées en secondes. À concentrations faibles et égales de substrat et à concentration égale d’enzyme, le rapport le plus élevé donne la plus grande vitesse initiale. Cette comparaison porte sur le régime dilué.

## Sources

[Sujet officiel](https://concours-agro-veto.fr/sites/default/files/media/2025-10/sujet_biotechnologies_atb_principal_2022_scav.pdf) · [Rapport du jury](https://concours-agro-veto.fr/sites/default/files/media/2025-10/rapport_concours_tb_biotechnologies_ecrit_2022.pdf)
