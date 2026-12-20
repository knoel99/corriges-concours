# BTS CIM — e51 bts cim juin — complet e51 2015 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8401c42cd4e0a821407d301e660e1edb374e1a49#diff-e1d010740423ee8e1131f49d287ba8c8cea9d1536e0ee6e3114d1b35efe08e69) |

## Présentation du sujet

Le lecteur-éditeur doit garder la ligne magnétique CMC7 du chèque face à la tête de lecture, puis imprimer le montant. Une bavure sur un galet peut déplacer le chèque. Une trace sous le clip peut endommager la nappe qui alimente la tête d’impression. Un défaut de pliage peut mettre de travers l’axe d’un galet presseur. Telles sont les conséquences concrètes des défauts de fabrication étudiés en E51.

L’épreuve de **conception détaillée et pré-industrialisation** dure **4 h**, coefficient 2, avec calculatrice autonome autorisée. Les trois études peuvent se traiter séparément. Les quinze premières minutes peuvent servir à associer les dessins de définition du dossier technique (DT) aux cinq documents-réponse (DR).

| Étude | Travail à prévoir | Temps indicatif |
|---|---|---|
| 1. Contre-galet, Q1.1 à Q1.3 | Lire les coûts, comparer trois moules et remplir le DR 1 | 35 min |
| 2. Clip, Q2.1 à Q2.4 | Construire la liaison, vérifier le remplissage puis dessiner le moule et modifier la pièce sur les DR 2 et 4 | 85 min |
| 3. Lame, Q3.1 à Q3.6 | Dessiner les portées, choisir le fibrage et le jeu de découpe, organiser l’outil sur les DR 3 et 5 | 95 min |

Il reste dix minutes pour contrôler les vues, les cotes et les renvois. Les lectures de Q1.1 et Q2.2 sont rapides. Les questions les plus longues sont Q2.3 et Q3.6, qui imposent de représenter des organes mobiles en coupe. Les croquis qui suivent sont des schémas de principe. Les dimensions sont en millimètres, sauf indication contraire.

## 1. Étude de l’industrialisation du contre-galet

Le PA 6.6 est imposé. La comparaison porte sur le coût à série égale puis sur la capacité du procédé à former une piste de roulement régulière et centrée sur les deux tourillons.

### Q1.1

> [!INDICATION]
> Chercher dans les DT 1 et 2 le nombre de lecteurs fabriqués sur toute la durée du programme et le nombre de contre-galets par lecteur.

> [!INDICATION]
> Sur les deux courbes, se placer à la même abscisse et lire les étiquettes des points. Vérifier les échelles avant de comparer les hauteurs.

#### Solution

La figure 3 du DT 2/13 montre un seul contre-galet en face de la tête magnétique. Les trois galets presseurs servent à l’entraînement. Pour une production annuelle $n$ et une durée $a$, le nombre de contre-galets à fournir est donc

$$
\begin{aligned}
N &= n a \\
  &= 200\,000\times 5 \\
  &= 10^6 .
\end{aligned}
$$

À la graduation un million, les deux indices de coût sont déjà proches de leur palier. On lit les valeurs suivantes.

| Procédé | Indice unitaire à un million de pièces | Coût correspondant pour le programme |
|---|---:|---:|
| Injection, DT 3/13 | 0,174 € | environ 174 000 € |
| Usinage, DT 4/13 | 0,319 € | environ 319 000 € |

L’économie par pièce puis sur l’ensemble de la série se déduit directement des indices.

$$
\begin{aligned}
g &= c_{\text{usinage}}-c_{\text{injection}} \\
  &= 0{,}319-0{,}174 \\
  &= 0{,}145\ \mathrm{EUR} \\
G &= N g \\
  &\approx 145\,000\ \mathrm{EUR}
\end{aligned}
$$

**L’injection économise environ 45 % du coût de l’usinage.** Le coût initial du moule est réparti sur suffisamment de pièces pour que la baisse du coût unitaire devienne déterminante.

> [!METHODE]
> **Rappel de cours.** Pour un outillage de coût fixe $F$ et un coût variable par pièce $v$, le coût moyen suit le modèle $c(N)=F/N+v$. À grande série, le terme fixe par pièce diminue. Ici, les courbes donnent directement ce coût moyen.

### Q1.2

> [!INDICATION]
> Sur la coupe du DT 11/13, suivre avec un crayon la surface qui touche le chèque. Reporter sur cette surface les lignes de séparation des empreintes et le point d’entrée de la matière de chaque solution du DT 4/13.

> [!INDICATION]
> Pour chaque tourillon et pour la piste, identifier le bloc d’acier qui le forme. Imaginer un léger décalage entre les blocs à la fermeture, puis examiner séparément les quatre lignes du DR 1/5.

#### Solution

**Rappel de cours.** Une spécification de taille concerne le diamètre mesuré. Une spécification de forme concerne toute la surface. Une spécification de position compare ici l’axe du cylindre à un axe de référence. Un cylindre peut donc avoir le bon diamètre tout en tournant excentré.

Sur le DT 11/13, les deux tourillons de Ø 1,5 constituent la référence commune A-B. La piste D de longueur 9,5 doit respecter quatre exigences.

| Indication | Ce qu’il faut contrôler |
|---|---|
| Cylindricité 0,02 | Toute la piste tient entre deux cylindres coaxiaux dont les rayons diffèrent de 0,02 au maximum. |
| Coaxialité Ø 0,02 A-B | L’axe de la piste tient dans un cylindre de rayon 0,01 centré sur A-B. |
| Ø 7 ± 0,1 | Les diamètres doivent rester dans l’intervalle de 6,9 à 7,1. |
| Absence de bavures | Aucun relief de matière parasite ne doit gêner le roulement sur le chèque. |

**Réponse au DR 1/5.** « Oui » signale une disposition favorable au respect du critère. « Non » signale un risque particulier créé par le principe du moule. Le dossier ne fournit aucune série de mesures de pièces.

| Spécification du DR 1/5 | Solution 1 | Solution 2 | Solution 3 |
|---|---|---|---|
| Cylindricité de D, 0,02 mm | Non | Non | Oui, dépouille très limitée |
| Coaxialité du Ø 7, zone Ø 0,02 mm par rapport à A-B | Non | Non | Oui, sous réserve du centrage précis de B |
| Ø 7 ± 0,1 mm | Non, risque à la fermeture | Non, risque au seuil | Oui |
| Absence de bavures sur D | Non | Non | Oui, surveiller l’arête |
| Solution retenue pour l’étude du moule | Non | Non | **Oui, sous conditions** |

**Solution 1, ouverture perpendiculaire à l’axe.** Le plan de joint contient l’axe. Il coupe la piste suivant deux droites. Si les deux moitiés sont décalées, une section présente deux demi-cercles mal raccordés. Si le moule s’entrouvre, la dimension prise dans le sens de fermeture augmente et la matière peut filer dans le joint. Pour une empreinte déjà réglée au nominal après retrait, une surépaisseur de plus de 0,1 mm suffirait à dépasser 7,1 mm. Le seuil en bout libère la piste de toute marque d’alimentation, mais les deux tiroirs qui réalisent les extrémités doivent se repositionner par rapport aux deux demi-empreintes. Ces défauts s’ajoutent dans le contrôle sur A-B.

**Solution 2, ouverture axiale et joint au milieu.** Chaque empreinte réalise un tronçon de piste et un tourillon. Les deux tronçons peuvent être au bon diamètre et pourtant décalés. Le raccord crée alors une marche sur la circonférence. Une bavure annulaire ou un reste de seuil au milieu de D modifie localement le contact et peut aussi mettre la mesure sur le relief hors de la tolérance du diamètre. Le « non » est une appréciation du risque avant finition. C’est la disposition la plus défavorable pour l’emplacement du seuil.

**Solution 3, ouverture axiale et joint en bout.** Une même empreinte mobile forme la totalité de D et le tourillon A. Le joint est reporté sur l’arête et le seuil débouche sur le flanc annulaire. Il faut araser le seuil sans déborder sur la piste. Le tourillon B est réalisé dans la partie fixe. Un défaut de centrage à la fermeture reste donc critique pour la référence commune. Une empreinte monobloc pour D améliore la forme sans garantir à elle seule la coaxialité.

La profondeur d’empreinte pose une autre difficulté. Une dépouille d’angle $\alpha$ sur la longueur $\ell$ donne une variation de rayon

$$
\Delta r=\ell\tan\alpha .
$$

Si la dépouille consomme à elle seule toute la tolérance de cylindricité, on obtient la borne théorique

$$
\begin{aligned}
\alpha_{\max} &= \arctan\left(\frac{0{,}02}{\ell}\right) \\
              &= \arctan\left(\frac{0{,}02}{9{,}5}\right) \\
              &\approx 0{,}12^\circ .
\end{aligned}
$$

Il faut en pratique garder une marge pour le retrait et les déformations. **Écarter 1 et 2, qualifier 3 avec un centrage précis et une très faible dépouille sur D.** La piste doit également satisfaire à la rugosité $R_a$ de 1,6 µm. Les faces d’épaulement repérées sans trace doivent rester libres de marques de seuil ou d’éjection.

> [!PIEGE]
> Le même nombre 0,02 apparaît deux fois sur le DR. Le signe Ø devant la valeur de coaxialité impose de la diviser par deux pour raisonner en écart radial. Pour la cylindricité, la valeur donnée est déjà l’écart entre les rayons.

### Q1.3

> [!INDICATION]
> Reprendre le gain unitaire calculé et préciser ce qui doit être vérifié avant de lancer le programme. Envisager l’effet d’une opération de finition supplémentaire.

#### Solution

**Je choisis le PA 6.6 injecté suivant la solution 3, sous condition de qualification.** L’empreinte continue évite une ligne de joint sur la largeur utile de la piste et l’économie théorique atteint 0,145 € par pièce. Une empreinte polie et un centrage précis de la partie fixe sur la partie mobile sont nécessaires.

La décision de série se prend sur des pièces stabilisées. Contrôler le diamètre sur plusieurs sections, relever la cylindricité, établir l’axe commun des tourillons pour contrôler la coaxialité, puis examiner les arêtes, la rugosité et les épaulements. Un contrôle du seul diamètre ne permettrait pas de déceler le défaut d’axe.

**Si le moule ne tient pas ces exigences, le tournage en une prise des tourillons et de D est le choix de repli.** Les trois portées partagent alors le même axe de rotation. Si l’on envisage une reprise du galet injecté, son coût additionnel, rebuts compris, doit rester inférieur au gain de 0,145 € par pièce pour conserver l’avantage économique.

> [!METHODE]
> Une courbe de coût permet de classer deux procédés pour une même quantité de pièces conformes. Si l’un des procédés exige une opération supplémentaire, inclure cette opération avant de comparer les deux fabrications.

## 2. Étude de l’industrialisation du clip

Les deux clips appliquent la nappe souple sur le support de tête d’impression. Il faut d’abord comprendre comment un clip se monte et se démonte. Sa face de contact doit ensuite rester intacte lors de l’injection et de l’éjection.

### Q2.1

> [!INDICATION]
> Sur le DT 5/13, repérer le plan 1, le petit pion 2 et le flanc 3. Après chaque appui, chercher les déplacements que le clip peut encore effectuer.

> [!INDICATION]
> Sur la coupe du DR 2/5, suivre un bec depuis son premier contact avec le support jusqu’à son retour élastique. Chercher où laisser de la place et où conserver de la matière.

#### Solution

**Rappel de cours.** La mise en position définit la place de la pièce. Le maintien en position s’oppose à la perte de contact. Un clip détachable peut utiliser la déformation élastique de ses tiges pour cette seconde fonction.

Prenons comme direction longitudinale la droite qui relie les axes des trois plots. Elle est verticale sur la vue de face du DR 2/5. Les axes des plots sont normaux à la nappe.

| Repère | Forme à réaliser | Mobilités bloquées |
|---|---|---|
| 1 | Plage plane du support, nappe interposée et appliquée à plat | Translation normale et basculements autour des deux axes du plan |
| 2 | Trou rond à portée courte pour recevoir le pion central, fond dégagé | Les deux translations dans le plan |
| 3 | Sur une tige excentrée, contact avec un flanc localisé de lumière | Rotation autour de la normale à la nappe |

Les trois appuis réalisent donc la répartition **3 + 2 + 1**. Le trou médian centre le clip. La tige excentrée a un bras de levier par rapport à ce centre. Un bossage localement bombé sur le flanc de la lumière donne la butée ponctuelle transversale nécessaire à l’orientation. Une lumière allongée suivant l’entraxe absorbe les variations de distance entre le pion et la tige. L’autre tige traverse une ouverture dégagée.

**Tracé des deux vues.** Sur la vue de face, reporter le trou rond au centre, une lumière longitudinale pour la tige 3 et une ouverture de passage pour la seconde tige. Sur la coupe, prolonger le support hachuré et la nappe de part et d’autre des passages. Au centre, le pion doit pénétrer jusqu’à sa partie cylindrique sans toucher le fond.

```text
Vue de face, barrette verticale        Détail du crochet supérieur
        bord de retenue                     ←────── H ──────→
           ╭───╮                        1   nappe   support
           │ 3 ◄── butée latérale       │     ▒    █████████┌╲   ↑
           │ ↕ │   liberté Jl           │     ▒    █████████│ ╲  R
           ╰───╯                        │     ▒    █████████│  ╲ ↓
             │                          ├───────────────────┘   ╲
            (2)  centrage, jeu J2       ├───────────────────────┘
             │                          │           ↕ Jm
           ╭───╮                        │     ▒    █████████
           │   │   passage libre
           ╰───╯
        bord de retenue

Coupe longitudinale, barrette et deux becs en prise
        dos  1  nappe  support   arrière
         ┌───┐
         │   │▒▒██████████████┌╲
         │   ├────────────────┘ ╲
         │   ├──────────────────┘
         │   │      ↕ Jm
         │   │▒▒██████████████
         │   ├────────╮     ██
         │   │   2    │↔ Jf ██
         │   ├────────╯     ██
         │   │▒▒██████████████
         │   │      ↕
         │   ├──────────────────┐
         │   ├────────────────┐ ╱
         │   │▒▒██████████████└╱
         └───┘
```

Dans la nappe, ouvrir les passages correspondants en dehors des pistes conductrices. Le pion central peut servir au repérage de la nappe. Les ouvertures des tiges laissent passer les becs pendant la flexion. Les chanfreins d’entrée ramènent les deux tiges vers le centre. Une fois les bords franchis, les becs s’écartent et recouvrent la face arrière du support. Pour démonter le clip, il faut pouvoir les rapprocher depuis l’arrière, puis retirer la barrette.

**Conditions fonctionnelles à placer sur le DR, sans valeurs numériques.**

| Repère proposé | Entre quelles surfaces tracer la cote | Condition à satisfaire |
|---|---|---|
| $J_2$ | Flanc du pion 2 et paroi du trou rond | Centrage court, faible jeu de montage |
| $J_f$ | Sommet du pion et fond du logement | Garde positive pour que 1 atteigne l’appui |
| $J_l$ | Tige 3 et extrémité de la lumière dans le sens de la longueur | Liberté d’entraxe, contact seulement dans le sens transversal |
| $J_m$ | Face intérieure de la tige et bord intérieur de l’ouverture | Course disponible pour escamoter le bec |
| $R$ | Bord extérieur de l’ouverture et bord du bec au repos | Recouvrement positif après retour élastique |
| $H$ | Face 1 et dessous du bec | Hauteur compatible avec l’épaisseur serrée du support et de la nappe |

Pour la dernière condition, la hauteur doit permettre au crochet de ressortir et de revenir en place. Une fois l’ensemble encliqueté, prévoir un contact d’appui avec une faible précharge élastique compatible avec la nappe. **La dépose doit rester possible sans déformation permanente.**

> [!PIEGE]
> Si les trois passages sont ajustés dans toutes les directions, un petit défaut d’entraxe suffit à empêcher le montage. Si l’on agrandit excessivement les ouvertures pour y remédier, les becs risquent de perdre leur recouvrement. Il faut dessiner le jeu du côté de la flexion.

### Q2.2

> [!INDICATION]
> Repérer les unités des deux légendes du DT 6/13. L’un des critères porte sur un maximum, l’autre sur un écart.

> [!INDICATION]
> Chercher si les bornes des échelles suffisent pour conclure, même sans attribuer une température précise à chaque couleur du clip.

#### Solution

Le point d’alimentation est au milieu du chant long de la barrette. Chaque paire de vues du DT 6/13 représente le même remplissage observé sous deux angles.

**Température du front.** L’échelle va de 212,6 à 215,4 °C. La plus grande différence compatible avec ces bornes est l’étendue de l’échelle.

$$
\begin{aligned}
\Delta T_{\text{échelle}} &= T_{\text{haut}}-T_{\text{bas}} \\
                          &= (215{,}4-212{,}6)\,{}^\circ\mathrm C \\
                          &= 2{,}8\,{}^\circ\mathrm C .
\end{aligned}
$$

La différence maximale est donc inférieure à 5 °C, avec au moins 2,2 °C de marge.

**Gaine solide.** La matière au contact des parois froides se solidifie pendant l’écoulement. La fraction solidifiée indiquée sur la carte doit rester assez faible pour que le cœur puisse encore alimenter la pièce. La borne supérieure de la légende est **21,2 %**. Elle reste sous le maximum admissible de 50 %, avec 28,8 points de marge.

**Les deux critères sont satisfaits pour le seuil étudié.** Ce résultat justifie de reprendre cet emplacement sur le dessin du moule. Il reste à respecter l’interdiction de marques sur la face d’appui.

> [!METHODE]
> Lorsque toute l’échelle tient dans la limite, on peut conclure par majoration. Le point qui matérialise le seuil sur la vue ne constitue pas à lui seul une mesure de température ou de gaine solide.

### Q2.3

> [!INDICATION]
> En coupe A-A, essayer de sortir le clip en déplaçant seulement les parties fixe et mobile selon les flèches MVM du DT 12/13. Repérer les zones d’acier qui resteraient prisonnières.

> [!INDICATION]
> Reporter l’axe d’alimentation de la vue sans partie fixe sur B-B. Pour choisir l’emplacement des poussoirs, relire la note (1) du dessin de définition.

#### Solution

**Rappel de cours.** Une contre-dépouille est une forme qui s’oppose à l’extraction dans la direction d’ouverture retenue. Un tiroir porte la partie de l’empreinte qui la réalise. Il doit pouvoir s’effacer avant que la pièce soit chassée du moule.

Sur le DR 4/5, la barrette est verticale en vue de face. Dans la coupe A-A, les plots pointent vers la gauche, du côté de l’éjection. La partie mobile (PM) est à gauche, la partie fixe (PF) à droite. Le mouvement principal MVM est parallèle aux axes des plots. Les deux becs débordent chacun vers l’extrémité la plus proche. **Il faut dégager leurs dessous par deux tiroirs de mouvements opposés**, parallèles à la longueur de la barrette.

```text
Vue sans PF                        Coupe A-A, mouvement du moule ← →
           ↑ MVT                            PM                 PJ  PF
        ┌───────┐                                     ↑ MVT     ┆
        │   T   │                                  ┌─────┐      ┆
        └──╮ ╭──┘                     éjection     │  T  │    ┌─┬─┐
         ╭─┴─┴─╮                                ╭──┤     │    │ ┆ │
         │ (E) │                    E ────────► │  └─────┴────┤ ┆ │
         │     │                                ╰─────────────┤ ┆ │
         │     │                                      ╭───────┤ ┆ │
         │ (o) ├─s══════⊕           E ──────────────► o       │ ┆ │
         │     │        axe                           ╰───────┤ ┆ │
         │     │                                ╭─────────────┤ ┆ │
         │ (E) │                    E ────────► │  ┌─────┬────┤ ┆ │
         ╰─┬─┬─╯                                ╰──┤     │    │ ┆ │
        ┌──╯ ╰──┐                                  │  T  │    └─┴─┘
        │   T   │                                  └─────┘      ┆
        └───────┘                                     ↓ MVT     ┆
           ↓ MVT

Coupe B-B, axe de la carotte déporté à droite du clip
          dos du clip                      buse
PF        ┌────────┐                       ╱ ╲
PJ ───────┤        ├─s══════ canal ═══════╱   ╲─────
PM        └──┐  ┌──┘                      └─┬─┘
             ╰──╯                           Z
              ↑ E                           ↑ arrache-carotte
```

PJ est le plan de joint, T un tiroir, E un éjecteur, o le pion central et s le seuil. Le Z désigne l’accrochage de l’arrache-carotte. Le même éjecteur central est projeté sur les deux coupes.

**1. Vue partielle sans la partie fixe.** Conserver le contour arrondi de la barrette. Faire arriver le plan de joint sur le chant à hauteur du seuil. Reporter l’empreinte des plots en traits cachés, puis les axes des trois éjecteurs. Dessiner les deux tiroirs en position fermée, les nez tournés vers les tiges, et les flèches de sortie vers le haut et le bas. À droite, joindre l’axe d’alimentation au milieu du chant long par un canal rectiligne se terminant par une section réduite. C’est le seuil testé en Q2.2.

**2. Coupe A-A.** Répartir les surfaces moulantes de façon à laisser la pièce sur la PM à l’ouverture.

- La PF forme le dos de la barrette et une partie du chant.
- La PM forme en une seule surface l’appui 1 au pied des plots. Elle porte les empreintes du pion central et des tiges. Les tiroirs ne doivent pas couper la plage d’appui.
- Le nez de chaque tiroir vient contre la tige, juste sous le débord du bec. Le contact acier sur acier ferme le volume à remplir. Les flèches MVT sortent vers les extrémités.
- Les éjecteurs ont leurs têtes retenues entre les plaques d’éjection. Les tiges traversent la contre-plaque et la partie mobile. Leurs extrémités affleurent les fonds d’empreinte, sur les plats terminaux des plots. Les deux poussoirs extrêmes équilibrent l’effort sur la barrette. Les poussoirs restent hors du trajet des tiroirs.

**3. Coupe B-B.** Le plan de coupe passe par le pion médian et l’axe d’alimentation. Dans la PF, tracer la carotte à petit diamètre côté buse, évasée côté joint. Dessiner le canal au joint, puis le seuil débouchant sur le chant. Dans la PM, prolonger la carotte par un puits muni d’un arrache-carotte à extrémité en Z. Celui-ci entraîne la grappe côté mobile et participe à son éjection. L’axe de carotte est déporté hors de A-A.

**4. Tiroir et guidage à agrandir dans les cadres du DR.**

```text
Perspective d’un tiroir                 Coupe normale à sa course
             __________                       corps mobile
            /_________/│                       ┌──────┐
           │         │ │                bride  │      │  bride
       ____│ corps   │ /               ┌──────┐│      │┌──────┐
      /  ∪  /________│/                └───┐  └┴──────┴┘  ┌───┘
     /_____/   nez évidé                   │  patin en T  │
       vers la tige                      ──┴──────────────┴──
                                               semelle PM
```

La perspective montre un bloc prismatique et une langue en saillie. Évider le bout de la langue en berceau ouvert vers la tige. La face de la langue tournée vers la tête forme l’épaulement de retenue. Au recul, le berceau doit s’éloigner de la tige sans l’enserrer. Les deux tiroirs sont montés en miroir.

Sur la coupe transversale, faire apparaître le fond plat qui porte le patin, les flancs de guidage et deux brides recouvrant les talons. Le jeu de glissement laisse libre la translation MVT. Les brides s’opposent au soulèvement. Les organes d’entraînement et de verrouillage ne sont pas demandés.

**Contrôle du cycle.** À l’ouverture, la carotte sort de la PF. Les tiroirs libèrent les deux becs. Une fois la voie libre, l’éjection pousse la pièce et la grappe. Les éjecteurs rentrent avant refermeture. Contrôler la dépouille générale de 1°30′ sauf spécification contraire, la limite de 0,15 mm en creux pour les traces d’éjection autorisées et surtout **l’absence de toute bavure ou trace sur la face 1**.

> [!PIEGE]
> Une petite marque d’éjecteur sur le plat d’un plot peut être admise. La même marque sur la plage en contact avec la nappe enfreint la note (1), même si elle est très peu profonde.

### Q2.4

> [!INDICATION]
> Observer chaque bec depuis l’arrière de la barrette, dans la direction d’ouverture. Quelle partie de la pièce masque la surface qui accroche le support ?

> [!INDICATION]
> Sur les deux perspectives du DR 2/5, reporter la projection du seul débord du bec. Conserver assez de matière à l’attache de la tige.

#### Solution

**a) Modification de la pièce.** Une solution consiste à donner à un élément de la partie fixe un accès direct au dessous de chaque bec, à travers la barrette.

```text
Côté des plots       Côté du dos       Coupe sous un bec
  ┌─┐  ┌─┐            ┌─┐  ┌─┐             bec
  │ ╰∩─╯ │            │ ╰──╯ │             ╱───┐
  │      │            │      │            └─┐  │
  │  o   │            │      │              │  │ tige
  │      │            │      │             ↑│  └──────
  │ ╭∪─╮ │            │ ╭──╮ │             ↑└─────────
  └─┘  └─┘            └─┘  └─┘        acier venant du dos
```

Sur la perspective côté plots, ouvrir au bout de la barrette une encoche traversante dont le fond suit le contour extérieur de la tige. La découpe doit découvrir toute l’ombre du bec en projection suivant MVM, y compris ses bords arrondis. Conserver le pied de la tige sur le reste de sa section. Répéter symétriquement à l’autre extrémité. Sur la perspective du dos apparaissent deux échancrures, au droit des deux becs. Le pion central et les plages d’appui utiles restent en place.

Chaque échancrure accueille une lame d’acier de la PF. En fermeture, son extrémité forme le dessous du bec. À l’ouverture elle se retire par le même passage. **Les deux tiroirs deviennent inutiles et les crochets conservent leur fonction démontable.**

**b) Avantages et inconvénients de la conception ajourée.**

| Point de vue | Avantage | Inconvénient ou vérification |
|---|---|---|
| Économie de l’outillage | Suppression des deux tiroirs, de leur guidage et de leur commande | Usinage et ajustement précis de lames étroites, remplacement si elles cassent |
| Économie en série | Moins de mouvements et d’entretien, cycle potentiellement plus court | Des bavures aux fermetures des lames peuvent provoquer des rebuts |
| Fonction d’accrochage | Retour élastique et démontage conservés, disparition du jeu de repositionnement des tiroirs | Moins de matière au pied des tiges, risque de fissuration ou de diminution de l’effort de maintien |
| Fonction d’appui | Les plages conservées peuvent être moulées sans poussoir sur la face 1 | Surface d’appui réduite, arêtes à garder sans bavure pour protéger la nappe |

> [!METHODE]
> Vérifier le démoulage en suivant une droite parallèle à MVM par plusieurs points du dessous du bec. Chacune doit atteindre l’extérieur par l’ouverture prévue. Vérifier ensuite le fonctionnement en reprenant le recouvrement et la garde de flexion de Q2.1.

## 3. Étude de l’industrialisation de la lame

La lame en acier de 0,3 mm assure deux fonctions. Ses joues guident l’axe du galet et ses branches fléchissent pour appliquer l’effort presseur. Le trou de fixation appartient à la partie immobilisée par la vis. Cette distinction permet de choisir où placer les appuis sur la platine.

### Q3.1

> [!INDICATION]
> Sur le détail B du DR 3/5, colorier la longueur de tôle réellement en contact avec l’axe. Chercher à la prolonger sans épaissir toute la lame.

> [!INDICATION]
> Repérer, dans la coupe A-A, le côté des joues où une saillie laisserait libre l’espace nécessaire au galet.

#### Solution

L’axe est porté par deux trous de Ø 1,5 percés dans les joues. Sur une joue plane, la longueur de contact ne peut guère dépasser les 0,3 mm de tôle. Doubler l’épaisseur de toute la bande modifierait fortement la raideur du ressort.

**Je propose deux collets obtenus par relevage des bords vers l’extérieur.** Sur la coupe A-A, dessiner deux petits tubes alignés sur le même axe. Sur le détail B, raccorder chaque tube à sa joue par un rayon, en conservant la continuité de la matière.

```text
 extérieur     joue      galet      joue     extérieur
                 │                    │
             ────╯                    ╰────
 axe     ─ · ─ · ─ · ─ · ─ · ─ · ─ · ─ · ─ · ─
             ────╮                    ╭────
                 │                    │
          ← collerette            collerette →
```

À plat, préparer un avant-trou de diamètre inférieur au diamètre final. Repousser la matière autour du trou puis calibrer le collet pour obtenir une portée intérieure lisse de Ø 1,5. Après pliage, les deux portées doivent être coaxiales. Contrôler l’absence de bavure dans les paliers, la place du galet entre les joues et la longueur disponible aux extrémités de l’axe.

**Rappel de cours.** À effort radial donné, une portée plus longue offre une aire projetée plus grande. Pour un axe de diamètre $d$, une longueur de contact $l$ et une charge $F$ sur une joue, l’ordre de grandeur de la pression moyenne est

$$
p_{\text{moy}}\simeq\frac{F}{d\,l}.
$$

L’augmentation de longueur réduit donc la pression moyenne et limite l’usure, à condition de conserver l’alignement.

### Q3.2

> [!INDICATION]
> Aligner les axes A du DR 3/5 et faire coïncider le centre du trou de fixation avec celui du bossage. Repérer ensuite les interruptions du tracé dans la découpe en U.

> [!INDICATION]
> Séparer les surfaces qui portent verticalement la lame, celles qui l’arrêtent latéralement et celles qui ont besoin d’un dégagement.

#### Solution

**a) Les trois gorges dégagent les pieds des plots.** Sur une platine moulée, un raccordement arrondi peut subsister entre un plot et son embase. Sans dégagement, l’arête de la lame peut buter sur ce rayon et laisser un jour sous la portée. Chaque gorge reporte le raccordement sous le plan d’appui et ménage de la place pour les irrégularités locales. La lame peut ainsi porter à plat.

**b) Surfaces à colorier.** Sur la perspective de la platine du DR 3/5, employer par exemple les deux couleurs suivantes.

| Couleur | Où la placer | Fonction |
|---|---|---|
| Bleu | Face supérieure plane de l’embase circulaire Ø D, hors trou et gorges | Appui de la face P, qui bloque le déplacement normal et les deux basculements |
| Rouge | Parties des flancs des trois plots au contact de la languette, à la hauteur de la tôle | Position dans le plan et arrêt en rotation |

Les chanfreins facilitent l’engagement. Les sommets des plots, les fonds des gorges et les parois du trou de vissage restent sans couleur.

**c) Contour à compléter.** Sur la vue de droite, le galet est à gauche et A est horizontal. La zone à fixer est la languette centrale qui entoure le Ø 2,2. Les deux bras extérieurs doivent rester libres de fléchir.

```text
                 encoche dans le bord supérieur de la languette
                                 ∪
vers galet  ←  axe A ─────────── ○ ───── (─) ───→ fond de la lame
                                 ∩        ouverture selon A
                       encoche symétrique
                      ○ = passage de la vis
```

Raccorder les traits interrompus de la lumière en U. Creuser dans les deux bords de la languette des encoches à fond arrondi, aux emplacements des deux plots de part et d’autre de A. Face au troisième plot, à droite du trou de vis, réaliser un passage oblong dans la direction A.

Choisir sur les encoches deux flancs d’appui de normales non parallèles pour fixer les deux translations dans le plan. La troisième normale doit éviter leur point d’intersection. La lumière, plus longue que le plot, absorbe l’écart d’entraxe et arrête la rotation par un appui transversal. Dégager les flancs qui feraient double emploi. Conserver de la matière entre la lumière et le trou de vis. **La vis ST 1,8 serre la languette contre la platine.**

> [!METHODE]
> Imaginer le montage avant serrage. La lame doit trouver sa position sur les plots en reposant sur le plan. Lorsque la vis est serrée, une pression sur le galet doit encore faire fléchir les branches.

### Q3.3

> [!INDICATION]
> Revenir au développé. Tracer les lignes qui deviendront les racines des deux joues puis les retours de leurs extrémités. Dans quel sens s’étirent les fibres à l’extérieur d’un pli ?

> [!INDICATION]
> Comparer la direction favorable au pliage à celle des contraintes de flexion dans les longues branches du ressort. Examiner en particulier le plus petit rayon du DT 13/13.

#### Solution

**Rappel de cours.** Le laminage crée une direction privilégiée dans la tôle. Pour un pli serré, on cherche à placer sa ligne de pliage perpendiculairement aux fibres. Sur l’extrados, l’allongement s’exerce alors dans le sens du fibrage. Une ligne de pli parallèle aux fibres favorise l’ouverture de fissures le long du pli.

Sur le développé du DR 3/5, les deux paliers se trouvent sur la barre horizontale du bas. De chaque côté, la ligne D sépare une joue du fond de la fourche. La ligne C coupe l’extrémité de cette joue. Ces lignes sont verticales et parallèles.

```text
              branches du ressort
                  ╲     ╱
                   ╲ ○ ╱
                    ╲ ╱
         C      D         D      C
         │  o   │         │   o  │
         └───────────────────────┘
         ←──── sens de laminage ────→
```

**Je trace une double flèche horizontale parallèle à la droite des deux paliers.** La priorité retenue est de former les quatre plis sans amorce de crique. Le rayon intérieur indicatif de D est de 0,1 mm pour une épaisseur de 0,3 mm. Ce pli à 90° est particulièrement sévère.

En service, la flexion répétée sollicite les branches dans leur longueur. Après pliage, cette longueur est la hauteur des joues, perpendiculaire aux plis : sur le développé, elle est horizontale. Le fibrage horizontal retenu leur est donc aussi favorable, sans compromis à chercher. Le dossier ne donne pas de courbe de fatigue : seul un essai de pliage et d’endurance permettrait de confirmer ce choix.

> [!PIEGE]
> Reporter la flèche sur la vue dépliée de Q3.3. La vue de Q3.2 présente la pièce sous une autre orientation. Copier une direction horizontale d’une vue sur l’autre changerait la direction matérielle retenue.

### Q3.4

> [!INDICATION]
> Décoder le premier nombre de la désignation de l’acier. Dans les tableaux du DT 8/13, choisir séparément une ligne pour le matériau et une colonne pour la qualité de la découpe.

> [!INDICATION]
> Comparer le trou de fixation au diamètre de la vis. Relire aussi la première ligne des choix de mise en bande de Q3.6 avant de décider de la qualité de bord utile.

> [!INDICATION]
> Repérer la partie conservée après poinçonnage. La légende du tableau 2 indique si le pourcentage donne l’écart sur le rayon ou sur le diamètre.

#### Solution

**a) Famille de matériau.** Pour cette désignation symbolique d’acier, le premier nombre représente approximativement cent fois la teneur massique en carbone exprimée en pourcentage. Pour 75 Mn Si 21,

$$
\begin{aligned}
w_{\mathrm C} &\simeq \frac{75}{100}\,\% \\
              &\simeq 0{,}75\,\%.
\end{aligned}
$$

Le seuil du tableau 2 est à 0,5 %. La ligne à sélectionner est **acier dur**.

**b) Fonction du trou et choix du cas.** La vis ST 1,8 traverse la lame et forme son filet dans la platine. Le jeu diamétral nominal de passage se calcule avec le diamètre extérieur nominal de la vis.

$$
\begin{aligned}
J_{\text{vis}} &= d_{\text{trou}}-d_{\text{vis}} \\
               &= 2{,}2-1{,}8 \\
               &= 0{,}4\ \mathrm{mm}
\end{aligned}
$$

Ce jeu explique pourquoi les plots de Q3.2 sont utiles au positionnement. En fabrication, le trou doit en outre accepter le pilote à chaque pas de bande.

Le tableau 1 du DT 8/13 distingue le bombé d’entrée, la partie lisse cisaillée, la zone de rupture et la bavure de sortie. Deux de ses lignes départagent les choix.

| Caractéristique, en % de l’épaisseur | Cas 1 | Cas 2 | Cas 3 | Cas 4 | Cas 5 |
|---|---:|---:|---:|---:|---:|
| Partie lisse E | 10 à 20 | 15 à 25 | 25 à 40 | 35 à 55 | 50 à 70 |
| Bavure B | 12 à 16 | 6 à 10 | **3 à 6** | 7 à 10 | 10 à 15 |

**Je retiens le cas 3.** Il offre le plus faible intervalle de hauteur de bavure et une zone lisse utile au guidage. Avec 0,3 mm de tôle, sa bavure est de l’ordre de 0,009 à 0,018 mm. Même faible, elle doit être orientée du côté autorisé. Les cas 4 et 5 augmentent la proportion de bord lisse, mais exigent un jeu plus serré, donc un réglage plus délicat. Le simple passage de vis ne justifie pas ce surcroît de précision. En grande série, limiter les retouches et l’usure des arêtes est un avantage économique.

**c) Jeu poinçon-matrice.** Pour la ligne « acier dur » et la colonne « cas 3 », le tableau 2 prescrit de 14 à 16 % de l’épaisseur. En notant $k$ la fraction choisie et $e$ l’épaisseur de tôle, on a

$$
\begin{aligned}
J_d &= k e \\
J_{d,\min} &= 0{,}14\times 0{,}30 \\
           &= 0{,}042\ \mathrm{mm} \\
J_{d,\max} &= 0{,}16\times 0{,}30 \\
           &= 0{,}048\ \mathrm{mm}.
\end{aligned}
$$

On peut viser le milieu de cette plage.

$$
\begin{aligned}
J_d &= 0{,}15\times 0{,}30 \\
    &= 0{,}045\ \mathrm{mm} \\
j &= \frac{J_d}{2} \\
  &= 0{,}0225\ \mathrm{mm}
\end{aligned}
$$

**Le jeu diamétral choisi est de 45 µm, soit 22,5 µm par côté.**

**d) Dimensions actives.** Le poinçon pénètre d’abord dans la matière, laisse dans la tôle un trou proche de son diamètre et expulse la débouchure dans une matrice plus grande.

$$
\begin{aligned}
d_p &= d_{\text{trou}} \\
    &= 2{,}200\ \mathrm{mm} \\
D_m &= d_p+J_d \\
    &= 2{,}200+0{,}045 \\
    &= 2{,}245\ \mathrm{mm}
\end{aligned}
$$

On obtient **Ø 2,20 mm pour le poinçon et Ø 2,245 mm pour la matrice**. Pour un autre choix à l’intérieur de la plage du cas 3, le diamètre théorique de matrice irait de 2,242 à 2,248 mm.

> [!PIEGE]
> En poinçonnage, on conserve la tôle percée. En découpage d’une rondelle dont on veut maîtriser le diamètre extérieur, on conserverait le flan qui entre dans la matrice. Ici, ajouter deux fois le jeu du tableau conduirait à une ouverture trop grande.

### Q3.5

> [!INDICATION]
> Sur le DT 13/13, repérer P par rapport au galet. Retrouver ce même côté de la matière sur le DR 3/5, en suivant les joues.

> [!INDICATION]
> Sur la coupe du DT 8/13, distinguer le bord du trou et celui de la débouchure. Repérer la face qui porte la bavure sur la partie conservée.

> [!INDICATION]
> Déplier mentalement les joues en gardant les retours d’extrémité déjà formés. Vérifier ensuite l’accès d’un outil de pliage à chaque retour.

#### Solution

**a) Sens de la bavure.** La face P porte sur la platine. Elle se trouve du même côté de la lame que le galet et doit rester sans bavure de découpage. Le poinçon entre donc par P. La matière s’arrondit légèrement à l’entrée, se cisaille, se rompt puis laisse une petite lèvre à la sortie, côté matrice.

**b) Position de la matrice.** Le dessus de matrice supporte la face de sortie. Il est tangent au plat de tôle de ce côté et s’interrompt à l’ouverture de coupe. Faire dépasser deux petites pointes de bavure dans cette ouverture.

```text
DR 3/5, joues vers le bas, détail du trou de fixation
               matrice │             │ matrice
                       │ ▲         ▲ │   bavures, côté sortie
plan supérieur ────────┘╱│         │╲└────────────
                  tôle   ╲         ╱   tôle
face P         ──────────╯         ╰──────────────
                              ↑
                       entrée du poinçon
```

Les vues du DT 13/13 et du DR 3/5 présentent la pièce en sens opposés. Le repère suivant lève l’ambiguïté.

| Ce que l’on suit | Sur le DR 3/5, joues pendantes | Dans une presse avec poinçon descendant |
|---|---|---|
| P, côté d’entrée | Dessous | Dessus |
| Bavure du trou et contact de matrice | Dessus | Dessous |
| Sens de C à partir du flan à plat | Vers le haut | Vers le bas |
| Sens de D à partir du flan à plat | Vers le bas | Vers le haut |

**c) Sens des deux plis.** D relève les joues à 90° vers P. Après ce relevage, les extrémités s’écartent pour faciliter l’introduction du galet. C est donc un retour de 30° de sens opposé à D, vers la face qui porte la bavure lorsque la bande est encore à plat.

**d) Chronologie.** Faire d’abord les deux **plis C** symétriques lorsque les extrémités sont accessibles. Former ensuite les deux **plis D** en ménageant le dégagement des retours déjà faits. Avec D en premier, les petits plis se trouveraient en bout de parois dressées et demanderaient un accès latéral. Une fois formées, les joues doivent laisser les deux trous de palier alignés et les retours orientés vers l’extérieur.

> [!METHODE]
> Pour vérifier le sens de C, poser le flan à plat avec P vers le haut. Rabattre légèrement les deux bouts vers le bas. En relevant les joues à angle droit, les bouts s’écartent. Si les bouts se rapprochent, le premier pli est inversé.

### Q3.6

> [!INDICATION]
> Sur chaque fiche, suivre l’exemple de commande. Sur le dessin du pilote, distinguer le diamètre du corps, le diamètre actif et les trois repères de longueur à l’extrémité.

> [!INDICATION]
> Construire la coupe en remontant depuis la bande. Avant le début de la coupe, quelle partie du pilote doit déjà traverser le trou pour centrer la tôle ?

> [!INDICATION]
> Pour trouver le sens d’avance, suivre un même trou pendant deux coups successifs sur les deux axes déjà tracés au DR 5/5.

#### Solution

**a) Choix des composants.**

**Pilote, DT 10/13.** La série MTP porte le numéro 2007. La cote L de 50 est imposée. Le diamètre $D_1$ désigne le corps fixé dans le porte-poinçons. C’est la petite portée de diamètre $P$ qui doit entrer dans le trou. La colonne du corps de 5 couvre les portées de 0,99 à 4,99 mm et accepte la longueur demandée.

Le pas de commande de $P$ est de 0,01 mm et sa tolérance va de 0 à +0,01 mm. Je propose **2,18 mm nominal**. La portée peut donc atteindre 2,19 mm. Pour un trou effectivement poinçonné à 2,20 mm, les jeux diamétraux extrêmes sont

$$
\begin{aligned}
J_{\min} &= d_{\text{trou}}-P_{\max} \\
         &= 2{,}20-2{,}19 \\
         &= 0{,}01\ \mathrm{mm} \\
J_{\max} &= d_{\text{trou}}-P_{\min} \\
         &= 2{,}20-2{,}18 \\
         &= 0{,}02\ \mathrm{mm}.
\end{aligned}
$$

Avec l’acier M2 proposé par la fiche, je retiens le pilote **2007-5-50-2,18-M2**. La tête a un diamètre de 8 et la longueur utile LU vaut 7. Le choix reste à vérifier sur le diamètre minimal réellement obtenu à la découpe. La tolérance générale de la pièce finie, à elle seule, ne garantit pas le passage d’un pilote aussi proche du nominal.

**Poinçon, DT 9/13.** La série 713 est un poinçon en acier rapide à tête cylindrique. La progression des diamètres de 0,1 en 0,1 permet de choisir exactement le Ø 2,2. La ligne 2,1 à 2,5 donne une tête de diamètre 4 et d’épaisseur nominale 4. La longueur 80 est repérée par un astérisque pour ce diamètre.

Je retiens la référence **713-2,2-80** sur demande, avec mise à longueur de la partie active. La longueur de commande et la longueur utile de montage ont ici des rôles différents.

**b) Coupe des postes, outil fermé.** Sur le DR 5/5, la tôle de 0,3 est déjà dessinée à l’échelle 2:1. Conserver les deux axes. Le pilote à gauche traverse un trou existant. À droite, le poinçon vient de séparer une débouchure. La coupe suivante détaille l’empilage.

```text
        PILOTAGE                       POINÇONNAGE
═════════════════════════════════════════════════════  plaque de choc, 3 mm
──────┬────────┬───────────────────────┬──────┬──────
      │  tête  │                       │ tête │        porte-poinçons
      └─┐    ┌─┘                       └─┐  ┌─┘
───────A│    │A─────────────────────────A│  │A───────
        │    │                           │  │
        ╰┐  ┌╯                           │  │
────────G│  │G──────────────────────────G│  │G───────  dévêtisseur
─────────│  │────────────────────────────│  │────────
═════════│  │══════════ ← bande ═════════│  │════════  tôle, 0,3 mm
───────┐ │  │ ┌─────┬────────────┬──────┐│  │┌───────  plan de matrice
       │ │  │ │     │            ↕ 0,30 │└──┘│
       │ │  │ │     │ 1 mm              │    │         arête de coupe
       │ │  │ │     ↓                   │    │
       │ ╲  ╱ │                        ╱      ╲        dépouille
       │  ╰╯  │                       ╱   ↓    ╲
        passage libre                 évacuation

A  portée ajustée dans la plaque       G  guidage avec jeu de glissement
```

| Organe à légender | Construction de la coupe et jeux |
|---|---|
| Matrice | Sa face supérieure coïncide avec le dessous de la tôle. À gauche, passage libre assez profond pour le nez. À droite, arête vive, courte portée de coupe au Ø 2,245, puis dégagement de la débouchure. |
| Dévêtisseur | Face inférieure en appui sur la bande. Alésages de guidage avec faible jeu de coulissement sur les parties droites. Dégager les raccordements et prévoir la course relative à l’ouverture. |
| Plaque porte-poinçons | Corps ajustés sur une hauteur suffisante pour assurer la position des axes. Prévoir des lamages pour les deux têtes, un jeu périphérique et le dégagement des rayons sous tête. |
| Plaque de choc | Épaisseur **3 mm**, juste au-dessus des deux têtes. Leurs faces arrière sont en appui pour transmettre l’effort de coupe. |

Sur le dessin à l’échelle 2:1, la plaque de choc occupe 6 mm sur le papier. La valeur de la cote inscrite est 3. De même, les profondeurs se cotent en grandeurs réelles.

**Réglage de la course.** L’origine des profondeurs est le dessus de la matrice. On interprète le millimètre de pénétration du pilote comme l’engagement de sa portée cylindrique au-delà de ce plan. C’est la portion capable de centrer la bande. L’ogive s’engage plus profondément dans un dégagement libre.

Je choisis une pénétration du poinçon égale à l’épaisseur de la bande, soit **0,30 mm**. Le tranchant dépasse ainsi le plan de coupe pour chasser la débouchure, sans prolonger inutilement le frottement dans la matrice. On peut vérifier l’ordre d’intervention par le calcul de l’avance de la portée du pilote sur le poinçon.

$$
\begin{aligned}
a &= p_{\text{pilote}}-p_{\text{poinçon}} \\
  &= 1{,}00-0{,}30 \\
  &= 0{,}70\ \mathrm{mm}
\end{aligned}
$$

Quand le poinçon touche le dessus de la bande, la portée a donc déjà traversé les 0,30 mm de tôle et dépassé le dessous de **0,40 mm**. Le pilote a bien corrigé la position de la bande avant le cisaillement.

**Vérification des longueurs à partir du DT 10/13.** Depuis la face de tête en appui sur la plaque de choc, la cote L s’arrête à un repère de la portée. Le départ du nez arrondi se trouve 2,3 mm plus loin et la pointe 6,3 mm plus loin. Les positions nominales sont donc les suivantes.

$$
\begin{aligned}
L_{\text{fin de portée}} &= L+2{,}3 \\
                         &= 52{,}3\ \mathrm{mm} \\
L_{\text{pointe}} &= L+6{,}3 \\
                   &= 56{,}3\ \mathrm{mm}
\end{aligned}
$$

Les deux têtes étant en appui sous la même plaque, on détermine la hauteur fermée $H$ depuis cette face commune jusqu’au plan de matrice, puis la longueur totale finie $L_p$ du poinçon.

$$
\begin{aligned}
H &= L_{\text{fin de portée}}-p_{\text{pilote}} \\
  &= 52{,}3-1 \\
  &= 51{,}3\ \mathrm{mm} \\
L_p &= H+p_{\text{poinçon}} \\
    &= 51{,}3+0{,}30 \\
    &= 51{,}6\ \mathrm{mm}
\end{aligned}
$$

L’ogive descend à 5 mm sous le plan de matrice. Le passage du pilote doit dépasser cette profondeur. La rectification du poinçon se fait après mesure du pilote réel pour tenir compte des tolérances de longueur.

**c) Sens de défilement.** Au premier coup, le poinçon de droite perce le trou. Après une avance d’un pas, ce même trou reçoit le pilote de gauche. À la remontée, le dévêtisseur retient la bande pendant le retrait du poinçon. L’avance peut reprendre lorsque les parties actives sont dégagées. Inscrire sur le DR la flèche **de droite vers la gauche**.

> [!PIEGE]
> Le nez arrondi facilite l’entrée, tandis que le cylindre assure le centrage. Avec le seul bout de l’ogive engagé de 1 mm dans la matrice, la portée du pilote représenté au DT 10/13 resterait au-dessus de la tôle.

## Bilan

Trois vérifications permettent de relire efficacement la copie.

- **Suivre les surfaces utiles.** Pour le contre-galet, retrouver la piste D et les deux tourillons A et B. Pour le clip, suivre la face 1 depuis l’empreinte jusqu’à la nappe. Pour la lame, repérer P du même côté que les joues, même quand le dessin est retourné.
- **Rejouer chaque mouvement.** Pour le clip, vérifier l’entrée, le retour des becs et le démontage. Pour le moule, suivre la sortie des tiroirs avant éjection. Pour l’outil progressif, suivre un trou du poinçon au pilote puis former C avant D.
- **Contrôler ce que mesure chaque cote.** Distinguer les deux tolérances de 0,02 du galet, le jeu diamétral de 0,045 et le jeu par côté de 0,0225 pour le découpage, enfin la longueur catalogue du pilote et la profondeur utile d’engagement.

Les notions à revoir en priorité sont la lecture des spécifications géométriques, la mise en position par six appuis élémentaires, les contre-dépouilles et la formation du bord de coupe. Pour s’entraîner, refaire de mémoire la coupe B-B du moule et la coupe de l’outil fermé, puis contrôler où passent la matière, la grappe et la débouchure.
