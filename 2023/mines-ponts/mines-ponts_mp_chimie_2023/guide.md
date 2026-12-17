# Mines-Ponts MP — Chimie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1c0d51c7ae5031f3848153239f8010a373de2861#diff-5c4b3e8f5f65e7b6276826e1f9f4804af2ff8131ccab6c45dda71392ccfe3ee3) |

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts (concours Mines-Télécom, cycle international Centrale-Supélec), filière MP, session 2023 : **durée 1 h 30**, calculatrice et tout dispositif électronique interdits, énoncé de 5 pages avec 6 annexes (approximations de calcul, constantes d'acidité, numéros atomiques, longueurs de liaisons, potentiels standard, cercle chromatique). Un seul problème, « Étude du complexe de chrome CrO5 », en **trois parties indépendantes et 22 questions** :

- **Partie I — Études structurales (Q1–Q10)** : nombres d'oxydation, formules de Lewis (H2O, H2O2, O2, H2CrO4), dismutation de H2O2 et constante d'équilibre via les potentiels standard, structure de CrO5 et de son adduit CrO5·pyridine (distances de liaison), couleur de la solution (cercle chromatique) ;
- **Partie II — Mesure de la constante de formation de CrO5 en milieu modérément acide (Q11–Q18)** : diagramme de prédominance de H2CrO4, équation de formation de CrO5, dosage spectrophotométrique à 580 nm (loi de Beer-Lambert), tableau d'avancement, exploitation de deux droites log–log (figure 3), loi de Van't Hoff (ΔrH°, ΔrS°) ;
- **Partie III — Évolution des solutions acides aqueuses de CrO5 (Q19–Q22)** : bilan redox de la décomposition, loi de vitesse formelle d'ordre 1 avec la forme protonée CrO5H+, temps de demi-réaction à pH 2.

**Notions du programme mobilisées** : nombres d'oxydation et règles usuelles ; structures de Lewis ; oxydoréduction (E°, ΔrG° = −nFE°, log K = nE°/0,059 V à 298 K) ; acido-basicité (pKa, diagramme de prédominance) ; équilibres en solution aqueuse diluée (activités, K°) ; spectrophotométrie (Beer-Lambert) ; cinétique formelle (loi de vitesse d'ordre 1, t1/2 = ln2/k) ; loi de Van't Hoff.

**Difficulté et gestion du temps** : 1 h 30 pour 22 questions, soit environ 4 minutes par question. Questions rapides à ne pas manquer : Q1–Q3, Q6, Q9, Q11, Q19, Q22. Tous les calculs numériques sont conçus pour être faits sans calculatrice (annexe 1 : log(0,02) = −1,7 et ln 2 = 0,7 ; 2,303 RT/F ≈ 0,059 V à 298 K). Lire avec soin les données portées par les figures 2 et 3 et par le cercle chromatique (distances, équations des droites, [H3O+] de chaque série).

## Partie I — Études structurales

Cette partie enchaîne des questions de cours sur les nombres d'oxydation et les structures de Lewis (Q1–Q3, Q6, Q10), une application de la thermochimie redox à la dismutation de H2O2 (Q4–Q5), puis la structure de CrO5 (Q7–Q9). **Rappels de cours** : dans une liaison, le doublet liant est attribué à l'atome le plus électronégatif (échelle de Pauling) ; le nombre d'oxydation vaut (électrons de valence de l'atome isolé) − (électrons attribués dans la structure de Lewis) ; règles usuelles : H à +I (hors hydrures métalliques), O à −II (sauf peroxydes, où O vaut −I, et OF2) ; une liaison est d'autant plus courte que son ordre de liaison est élevé ; la couleur perçue d'une solution est la complémentaire de la couleur absorbée ; pour une réaction redox, ΔrG° = −nFE°cell = −RT ln K, d'où log K = nE°cell/0,059 V à 298 K.

### Q1
> [!INDICATION]
> Appliquer la règle d'attribution des doublets liants : à l'atome le plus électronégatif de la liaison — comparer χ(O) et χ(H) sur l'échelle de Pauling.

> [!INDICATION]
> Le nombre d'oxydation se calcule à partir de la structure de Lewis : électrons de valence de l'atome isolé moins électrons attribués. Vérifier que la somme des NO dans la molécule neutre est nulle.

#### Solution
L'oxygène est plus électronégatif que l'hydrogène (χ(O) ≈ 3,4 > χ(H) ≈ 2,2) : dans chaque liaison O–H, le doublet liant est entièrement attribué à O.

$$
\boxed{\mathrm{NO(H) = +I}}
$$

$$
\boxed{\mathrm{NO(O) = -II}}
$$

(2×(+I) + (−II) = 0 : la somme des NO est bien nulle.)

> [!METHODE]
> Règles usuelles à retenir pour toute l'épreuve : H = +I et O = −II dans la plupart des composés ; O = −I dans les peroxydes (H2O2 et groupes O2²⁻) — c'est le cas particulier exploité en Q2 et Q7.

### Q2
> [!INDICATION]
> Tracer la formule de Lewis de H2O2 : deux O tétraédriques reliés par une liaison simple, chacun portant deux doublets non liants et une liaison O–H.

> [!INDICATION]
> Pour le NO de O, compter les électrons attribués : les doublets non liants appartiennent à O, la liaison O–O (atomes identiques) est partagée également, la liaison O–H est entièrement attribuée à O.

> [!INDICATION]
> Pour la distance O–O : écrire la formule de Lewis de O2 (double liaison), puis relier ordre de liaison et longueur de liaison, et confronter aux valeurs de l'annexe 4.

#### Solution
Formule de Lewis de H2O2 :

```text
       ••  ••
   H — O — O — H
       ••  ••
```

Chaque O « possède » 4 (deux doublets non liants) + 1 (moitié de la liaison O–O) + 2 (liaison O–H entièrement attribuée à O) = 7 électrons, contre 6 électrons de valence :

$$
\boxed{\mathrm{NO(O) = -I \ \text{dans } H_2O_2}}
$$

et NO(H) = +I. Le dioxygène O2 a pour formule de Lewis :O=O: (double liaison, deux doublets non liants par O), d'où NO(O) = 0 dans O2. La distance O–O passe de l(O=O) = 121 pm dans O2 à l(O–O) = 147 pm dans H2O2 : elle **augmente** quand l'ordre de liaison diminue (double → simple), la liaison simple étant plus longue que la double.

> [!PIEGE]
> Ne pas attribuer −II à l'oxygène de H2O2 : la liaison O–O est entre deux atomes identiques, elle ne compte pas dans le NO. Dans un peroxyde, O vaut −I.

### Q3
> [!INDICATION]
> « Dismutation » : H2O2 est à la fois oxydé et réduit. Le bilan ne fait intervenir que H2O2 comme réactif, et donne de l'eau et du dioxygène comme produits.

#### Solution
$$
\boxed{\mathrm{2\,H_2O_2(aq) \rightarrow 2\,H_2O(l) + O_2(g)}}
$$

### Q4
> [!INDICATION]
> Construire la dismutation à partir des deux couples de l'annexe 5 (H2O2/H2O, E° = 1,77 V et O2/H2O2, E° = 0,69 V) : écrire les deux demi-équations, compter les électrons échangés n, en déduire E° de la réaction globale.

> [!INDICATION]
> Relier K et E° par ΔrG° = −nFE° = −RT ln K ; à 298 K, log K = nE°/0,059 V. Conclure sur la stabilité thermodynamique de H2O2.

#### Solution
H2O2 intervient comme oxydant (couple H2O2/H2O, E° = 1,77 V) et comme réducteur (couple O2/H2O2, E° = 0,69 V) : la dismutation de Q3 échange n = 2 électrons, avec E° = 1,77 − 0,69 = 1,08 V. D'où à 298 K :

$$
\log K = \frac{2 \times 1{,}08}{0{,}059} \approx 36{,}6
$$

$$
\boxed{K \approx 10^{36{,}6} \approx 4\times 10^{36}}
$$

K >> 1 : la dismutation est quasi totale à l'équilibre — H2O2 est **thermodynamiquement instable** en solution aqueuse.

> [!METHODE]
> Pour toute dismutation : log K = n(E°couple oxydant − E°couple réducteur)/0,059. Une valeur de K très grande traduit une réaction totale à l'équilibre, même si elle est lente cinétiquement.

### Q5
> [!INDICATION]
> La lumière et la température agissent-elles sur K (thermodynamique) ou sur la vitesse (cinétique) ? Penser à la rupture homolytique de la liaison O–O sous l'effet de la lumière, et à la loi d'Arrhenius pour la température.

#### Solution
La lumière et la température agissent sur la **cinétique** de la dismutation (très favorable, mais lente : Q4). La lumière (UV) peut rompre homolytiquement la liaison O–O et amorcer la décomposition par des radicaux HO• ; une température plus élevée accélère la réaction (loi d'Arrhenius). La constante d'équilibre dépend aussi de la température, mais elle reste si grande que la dismutation demeure quasi totale. D'où les conseils de conservation : **flacon opaque** (contre la lumière) et **basse température** (pour ralentir la dismutation).

### Q6
> [!INDICATION]
> 4e ligne, 6e colonne de la classification → groupe 6 : écrire la configuration de valence de Cr. Le NO maximal s'obtient en cédant tous les électrons de valence.

#### Solution
Configuration de valence [Ar] 3d⁵ 4s¹ :

$$
\boxed{\text{6 électrons de valence}}
$$

$$
\boxed{\mathrm{NO_{max}(Cr) = +VI}}
$$

(exemples : CrO3, CrO4²⁻, H2CrO4).

### Q7
> [!INDICATION]
> Sur la figure 1 (pyramide à base carrée) : un O apical oxo et deux groupes peroxo O–O. Appliquer la neutralité de la molécule avec NO(O oxo) = −II et NO(O peroxo) = −I (règle des peroxydes, Q2).

#### Solution
$$
\mathrm{NO(Cr)} + (-II) + 4\times(-I) = 0
$$

$$
\boxed{\mathrm{NO(Cr) = +VI}}
$$

Le chrome est au degré +VI dans CrO5, comme dans l'acide chromique de départ : la formation de CrO5 n'est pas une oxydoréduction (on le retrouve en Q12).

### Q8
> [!INDICATION]
> Comparer l(O–O) de la figure 2 aux longueurs de l'annexe 4 (O2 : 121 pm ; H2O2 : 147 pm) pour reconnaître des groupes peroxo. Comparer l(Cr=O) et l(Cr–O) : une liaison double est plus courte qu'une liaison simple entre les mêmes atomes.

> [!INDICATION]
> L'attente sur l'écart l(Cr–O) − l(Cr=O) vient du modèle des rayons covalents : l(simple) ≈ r(Cr) + r(O simple) et l(double) ≈ r(Cr) + r(O double), avec r(O double) < r(O simple). Les rayons covalents de O se lisent dans l'annexe 4 : moitié de la distance O–O dans H2O2 (liaison simple) et dans O2 (liaison double).

#### Solution
Distances lues sur la figure 2 : l(O–O) = 144 pm, l(Cr=O) = 164 pm, l(Cr–O) = 180 pm.

- l(O–O) = 144 pm est très proche de la liaison simple O–O de H2O2 (147 pm) et nettement supérieure à la double liaison de O2 (121 pm) : les quatre oxygènes équatoriaux forment **deux groupes peroxo** (liaison O–O simple, O au NO −I) ;
- l(Cr=O) = 164 pm < l(Cr–O) = 180 pm : la liaison double Cr=O est plus courte que les liaisons simples Cr–O(peroxo). L'écart Δl = 180 − 164 = 16 pm était **attendu**, comme le montre le modèle des rayons covalents.

Une longueur de liaison est voisine de la somme des rayons covalents des deux atomes liés. L'annexe 4 donne le rayon covalent de l'oxygène, moitié de la distance O–O : 147/2 = 73,5 pm en liaison simple (H2O2) et 121/2 = 60,5 pm en liaison double (O2). Du seul fait de l'oxygène, on attend donc :

$$
l_{\mathrm{Cr-O}} - l_{\mathrm{Cr=O}} \approx 73{,}5 - 60{,}5 = 13\ \mathrm{pm}
$$

L'écart mesuré (16 pm) est bien de cet ordre de grandeur. Le petit surplus peut venir du chrome, dont le rayon covalent diminue aussi en liaison double.

> [!PIEGE]
> Bien lire les flèches de la figure 2, dont l'attribution est cohérente avec la chimie : O–O peroxo ≈ 144 pm (cf. 147 pm dans H2O2), Cr=O ≈ 164 pm, Cr–O simple ≈ 180 pm.

### Q9
> [!INDICATION]
> Placer 580 nm sur le cercle chromatique (annexe 6) pour nommer la couleur absorbée, puis prendre la couleur complémentaire pour la couleur perçue.

#### Solution
580 nm se situe dans le **jaune** du cercle chromatique (jaune repéré à 575 nm, orange à 610 nm). La couleur perçue est la complémentaire, diamétralement opposée sur le cercle : l'indigo (440 nm) fait face au jaune et le bleu (475 nm) à l'orange, soit un bleu tirant sur l'indigo :

$$
\boxed{\text{la solution de } \mathrm{CrO_5} \text{ est bleue}}
$$

(cohérent avec le « complexe de chrome bleu » de l'énoncé).

### Q10
> [!INDICATION]
> Chrome au NO +VI, lié à quatre O au total : répartir deux doubles liaisons Cr=O et deux liaisons simples Cr–OH (les H portant les deux autres liaisons de O).

#### Solution
Formule de Lewis de H2CrO4 (deux liaisons Cr=O et deux liaisons Cr–OH ; chaque O porte deux doublets non liants, le chrome n'en porte aucun) :

```text
          O
          ‖
     HO — Cr — OH
          ‖
          O
```

#### Compléments de cours — Partie I (NO, Lewis, redox, couleur)

**Nombres d'oxydation.** Dans une liaison entre atomes différents, le doublet est attribué à l'atome le plus électronégatif ; entre atomes identiques, il est partagé. NO = électrons de valence − électrons attribués. Règles usuelles : H = +I (sauf hydrures), O = −II (sauf peroxydes −I et OF2 +II), somme des NO = charge de l'édifice. C'est ce qui fait qu'un peroxyde (O–O simple) a O à −I, différent de O2 (O=O, NO 0) et de l'eau (O −II).

**Longueur de liaison et ordre de liaison.** Plus l'ordre de liaison entre deux atomes est élevé, plus la liaison est courte et forte : l(O=O) = 121 pm < l(O–O) = 147 pm. Pour Cr(VI) : l(Cr=O) ≈ 164 pm < l(Cr–O) ≈ 180 pm. Le modèle des rayons covalents prédit l(simple) ≈ r(A) + r(B) et une longueur double inférieure, le rayon covalent diminuant avec l'ordre de liaison.

**Thermochimie redox.** Pour une réaction échangeant n électrons, ΔrG° = −nFE°cell et à l'équilibre ΔrG° = −RT ln K, d'où log K = nE°cell/0,059 V à 298 K (E°cell = E°cathode − E°anode). Une dismutation est favorable si le même corps est oxydant dans un couple de E° élevé et réducteur dans un couple de E° plus faible.

**Couleur et absorption.** La couleur perçue est la complémentaire de la couleur absorbée (cercle chromatique) : une absorption vers 580 nm (jaune) donne une solution bleue.

## Partie II — Mesure de la constante de formation de CrO5 en milieu modérément acide

Cette partie forme une chaîne cohérente : espèce chromée prédominante à pH fixé (Q11), équation de formation de CrO5 (Q12), loi de Beer-Lambert pour doser CrO5 à 580 nm (Q13), tableau d'avancement (Q14), puis trois questions d'exploitation algébrique (Q15–Q17) aboutissant à la constante d'équilibre, et enfin la thermodynamique (Q18). **Rappels de cours** : pour un couple acide AH/A−, à pH = pKa les deux formes sont égales, l'acide prédomine en dessous ; en solution diluée, a(soluté) ≈ [X]/c° et a(solvant eau) ≈ 1 ; Beer-Lambert A = εℓC ; taux de conversion = avancement final/avancement maximal ; loi de Van't Hoff ln K° = −ΔrH°/(RT) + ΔrS°/R.

### Q11
> [!INDICATION]
> Placer les deux pKa (−0,8 et 5,9) sur un axe de pH : la forme acide d'un couple prédomine en dessous de son pKa. Où se situe pH = 1,50 par rapport aux deux frontières ?

#### Solution
Diagramme de prédominance (à pH = pKa, les deux formes du couple sont en concentrations égales) :

```text
      H2CrO4             HCrO4−           CrO4²⁻
  ───────────────┬─────────────────────┬───────────  pH
            pKa1 = −0,8           pKa2 = 5,9
```

À pH = 1,50, on a pKa1 < 1,50 < pKa2 :

$$
\boxed{\text{à pH 1,50, l'acide chromique prédomine sous la forme } \mathrm{HCrO_4^-}}
$$

### Q12
> [!INDICATION]
> Partir de l'espèce de Q11 (HCrO4−) et construire CrO5 en ajoutant H2O2 et H3O+, avec de l'eau pour équilibrer : vérifier Cr, O, H et la charge. Compter les NO de Cr et de O des deux côtés pour dire si c'est une redox.

> [!INDICATION]
> K° s'exprime avec les activités des participants ; en solution diluée, remplacer a(X) par [X]/c° et a(eau) par 1.

#### Solution
Équilibrage (Cr, O, H, charge) :

$$
\boxed{\mathrm{HCrO_4^- + 2\,H_2O_2 + H_3O^+ \rightleftharpoons CrO_5 + 4\,H_2O}}
$$

Ce n'est **pas** une réaction d'oxydoréduction : Cr reste au NO +VI, et les O de H2O2 (−I) restent au NO −I dans les groupes peroxo de CrO5 (substitution de ligands : deux O²⁻ remplacés par deux O2²⁻). Constante d'équilibre standard :

$$
K^\circ = \frac{a(\mathrm{CrO_5})\,a(\mathrm{H_2O})^4}{a(\mathrm{HCrO_4^-})\,a(\mathrm{H_2O_2})^2\,a(\mathrm{H_3O^+})}
$$

En solution diluée :

$$
K^\circ = \frac{[\mathrm{CrO_5}]/c^\circ}{\left([\mathrm{HCrO_4^-}]/c^\circ\right)\left([\mathrm{H_2O_2}]/c^\circ\right)^2\left([\mathrm{H_3O^+}]/c^\circ\right)}
$$

> [!PIEGE]
> Ne pas chercher de demi-équations ici : aucun NO ne change. La réaction « ajoute » deux peroxo à la place de deux oxo, à NO constant.

### Q13
> [!INDICATION]
> A = log10(I0/I) ; relier absorbance, concentration, épaisseur de cuve et coefficient d'absorption molaire à λ fixée. Préciser les unités de chaque terme et le domaine de validité (dilution, monochromaticité, additivité).

#### Solution
Loi de Beer-Lambert, à longueur d'onde fixée :

$$
A = \varepsilon\, \ell\, C
$$

A = log10(I0/I) : absorbance (sans unité), I0 intensité incidente, I intensité transmise ; ε : coefficient d'absorption molaire (L·mol⁻¹·cm⁻¹), propre à l'espèce et à λ ; ℓ : épaisseur de solution traversée (cm) ; C : concentration (mol·L⁻¹). Valable en solution diluée, milieu non diffusant, lumière monochromatique ; à une même longueur d'onde, les absorbances de plusieurs espèces sont additives.

### Q14
> [!INDICATION]
> Dresser le tableau d'avancement de la réaction de Q12 avec x = avancement par litre. Le chrome (C_Cr = 8,00×10⁻⁵ mol·L⁻¹) est en défaut : quel est l'avancement maximal ? Que devient le taux de conversion x_eq/C_Cr quand l'excès de H2O2 augmente ?

#### Solution
Tableau d'avancement (H3O+ en excès à pH fixé, H2O solvant) :

| espèce | $\mathrm{HCrO_4^-}$ | $\mathrm{2\,H_2O_2}$ | $\mathrm{H_3O^+}$ | $\mathrm{CrO_5}$ |
|---|---|---|---|---|
| état initial | $C_{Cr}$ | $C^0_{\mathrm{H_2O_2}}$ | excès (pH fixé) | 0 |
| en cours | $C_{Cr} - x$ | $C^0_{\mathrm{H_2O_2}} - 2x$ | ≈ constante | $x$ |
| à l'équilibre | $C_{Cr} - x_{eq}$ | $C^0_{\mathrm{H_2O_2}} - 2x_{eq}$ | ≈ constante | $x_{eq}$ |

La concentration initiale en peroxyde d'hydrogène, notée ici C⁰(H2O2), est celle que l'énoncé note $C_{\mathrm{H_2O_2}}$. Le chrome est le réactif en défaut : x_max = C_Cr. À l'équilibre, x_eq/(C_Cr − x_eq) = K°[H3O+][H2O2]² (Q12) : ce rapport croît avec la concentration en peroxyde d'hydrogène. Quand C⁰(H2O2) augmente, x_eq → C_Cr :

$$
\boxed{\text{le taux de conversion } \frac{x_{eq}}{C_{Cr}} \text{ augmente et tend vers } 1}
$$

### Q15
> [!INDICATION]
> À 580 nm, seul CrO5 absorbe : A = ℓ ε(CrO5)[CrO5]. Exprimer ε* = A/(ℓ C_Cr) en fonction du rapport [CrO5]/C_Cr. Quand H2O2 est en grand excès, [CrO5]eq → C_Cr : identifier la limite ε∞.

> [!INDICATION]
> Pour la relation demandée, écrire le bilan de chrome C_Cr = [CrO5] + [HCrO4−] (l'autre espèce chromée est celle de Q11) et combiner avec l'expression de ε*.

#### Solution
A = ℓ ε(CrO5) [CrO5] et A = ℓ ε* C_Cr, donc ε* = ε(CrO5)·[CrO5]/C_Cr. Quand C⁰(H2O2) croît, [CrO5]eq → C_Cr :

$$
\boxed{\varepsilon^* \xrightarrow[C^0_{\mathrm{H_2O_2}} \to \infty]{} \varepsilon_\infty = \varepsilon(\mathrm{CrO_5})}
$$

Bilan de chrome : C_Cr = [CrO5] + [HCrO4−], d'où ε∞ − ε* = ε∞(1 − [CrO5]/C_Cr) :

$$
\varepsilon_\infty - \varepsilon^* = \frac{\varepsilon_\infty}{C_{Cr}}\,[\mathrm{HCrO_4^-}]
$$

En divisant ε* = ε∞[CrO5]/C_Cr par cette relation, on obtient la relation demandée, où [Cr] désigne [HCrO4−] :

$$
\boxed{\frac{\varepsilon^*}{\varepsilon_\infty - \varepsilon^*} = \frac{[\mathrm{CrO_5}]}{[\mathrm{HCrO_4^-}]}}
$$

### Q16
> [!INDICATION]
> Relire la stœchiométrie du tableau d'avancement : [H2O2] = C⁰(H2O2) − 2 x_eq. Exprimer x_eq = [CrO5]eq à l'aide du rapport ε*/ε∞ (Q15).

#### Solution
[H2O2] = C⁰(H2O2) − 2 x_eq et x_eq = [CrO5]eq = C_Cr ε*/ε∞, donc :

$$
\boxed{[\mathrm{H_2O_2}] = C^0_{\mathrm{H_2O_2}} - 2\,C_{Cr}\,\frac{\varepsilon^*}{\varepsilon_\infty}}
$$

### Q17
> [!INDICATION]
> Q15 donne ε*/(ε∞ − ε*) = [CrO5]/[HCrO4−] ; Q12 (loi d'action des masses) donne [CrO5]/[HCrO4−] = K°[H2O2]²[H3O+]. En passant au log, quelle droite obtient-on en fonction de log[H2O2] ? Quelle est sa pente, quelle est son ordonnée à l'origine ?

> [!INDICATION]
> La pente mesure le coefficient stœchiométrique de H2O2. L'ordonnée à l'origine vaut log K° − pH : deux pH différents donnent deux droites parallèles ; en déduire K° par log K° = b + pH. Comparer les pentes expérimentales (2,06 et 2,09) à la valeur attendue.

#### Solution
$$
\frac{\varepsilon^*}{\varepsilon_\infty - \varepsilon^*} = \frac{[\mathrm{CrO_5}]}{[\mathrm{HCrO_4^-}]}
$$

$$
\frac{[\mathrm{CrO_5}]}{[\mathrm{HCrO_4^-}]} = K^\circ [\mathrm{H_2O_2}]^2 [\mathrm{H_3O^+}]
$$

$$
\boxed{\log\frac{\varepsilon^*}{\varepsilon_\infty - \varepsilon^*} = 2\log[\mathrm{H_2O_2}] - \mathrm{pH} + \log K^\circ}
$$

Les droites de la figure 3 ont pour pentes 2,06 et 2,09 ≈ **2** : la stœchiométrie de Q12 (deux H2O2) est confirmée. Effet du pH : H3O+ étant réactif, quand le pH augmente, l'ordonnée à l'origine log K° − pH diminue. Quand [H3O+] double (de 0,01 à 0,02 mol·L⁻¹, soit pH 2,0 puis 1,7), la droite doit monter de log 2 ≈ 0,3. C'est le sens observé sur la figure 3 : la droite [H3O+] = 0,02 mol·L⁻¹ est au-dessus de l'autre, de 0,18 à l'origine (5,74 − 5,56) et d'environ 0,26 au milieu du domaine de mesure (log[H2O2] = −2,7). Cet écart est compatible, aux incertitudes près, avec un seul H3O+ dans l'équation.

Deux estimations de K° : log K° = b − log[H3O+] pour chaque droite, d'ordonnée à l'origine b. Pour [H3O+] = 0,02 mol·L⁻¹, avec log(0,02) = −1,7 (annexe 1), puis pour [H3O+] = 0,01 mol·L⁻¹ (pH = 2) :

$$
\log K^\circ \approx 5{,}74 + 1{,}7 = 7{,}44
$$

$$
\log K^\circ \approx 5{,}56 + 2{,}0 = 7{,}56
$$

$$
\boxed{K^\circ \approx 10^{7{,}5} \approx 3\times 10^{7} \ \text{(deux estimations concordantes)}}
$$

> [!METHODE]
> Méthode de la droite log–log en chimie des équilibres : la pente redonne le coefficient stœchiométrique ; l'ordonnée à l'origine regroupe K° et les concentrations des autres réactifs (ici [H3O+], d'où le rôle du pH).

### Q18
> [!INDICATION]
> Loi de Van't Hoff intégrée : ln K° = −ΔrH°/(RT) + ΔrS°/R. Sur le tracé de ln K° en fonction de 1/T, identifier la pente à −ΔrH°/R et l'ordonnée à l'origine à ΔrS°/R, puis conclure sur le signe de ΔrH°.

#### Solution
Le tracé étant une droite, l'enthalpie et l'entropie standard de réaction sont indépendantes de la température sur l'intervalle étudié (approximation d'Ellingham). L'énoncé donne la pente en K⁻¹ ; une pente en fonction de 1/T s'exprime en K. La droite ln K° = f(1/T) a pour pente a = −ΔrH°/R = 7,6×10³ K et pour ordonnée à l'origine b = ΔrS°/R = −8,7 :

$$
\Delta_r H^\circ = -7{,}6\times10^{3}\times 8{,}314 \approx -63\ \mathrm{kJ\cdot mol^{-1}}
$$

$$
\Delta_r S^\circ = -8{,}7\times 8{,}314 \approx -72\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}
$$

$$
\boxed{\Delta_r H^\circ < 0 \ \text{: la réaction de formation de } \mathrm{CrO_5} \text{ est exothermique}}
$$

(Cohérence : à 298 K, ln K° = 7,6×10³/298 − 8,7 ≈ 16,8, soit K° ≈ 2×10⁷, du même ordre de grandeur que les deux estimations de Q17.)

#### Compléments de cours — Partie II (acido-basicité, dosage, équilibre, Van't Hoff)

**Diagramme de prédominance.** Pour un couple AH/A− de pKa, à pH = pKa on a [AH] = [A−] ; l'acide prédomine pour pH < pKa, la base pour pH > pKa. Pour un polyacide (H2CrO4 : pKa1 = −0,8, pKa2 = 5,9), on lit directement l'espèce majoritaire sur l'axe des pH.

**Loi de Beer-Lambert et dosage spectrophotométrique.** A = εℓC ; si une seule espèce absorbe à la longueur d'onde de travail, l'absorbance mesure directement sa concentration. L'absorptivité molaire apparente ε* = A/(ℓ C_tot) tend vers l'absorptivité molaire de l'espèce formée quand le réactif en défaut est totalement consommé.

**Tableau d'avancement et taux de conversion.** x_max est imposé par le réactif en défaut ; le taux de conversion x_eq/x_max croît avec l'excès des autres réactifs et tend vers 1.

**Loi de Van't Hoff.** ln K° = −ΔrH°/(RT) + ΔrS°/R : le tracé de ln K° en fonction de 1/T est une droite de pente −ΔrH°/R et d'ordonnée à l'origine ΔrS°/R. Pente positive → ΔrH° < 0 → réaction exothermique.

## Partie III — Évolution des solutions acides aqueuses de CrO5

Dernière partie, plus courte : un bilan redox à écrire à partir des équivalents donnés (Q19), puis une cinétique formelle d'ordre 1 où intervient la forme protonée CrO5H+ (Q20–Q22). **Rappels de cours** : dans une réaction redox, l'oxydant est l'espèce dont un atome voit son NO diminuer (il capte des électrons), le réducteur celle dont un atome voit son NO augmenter ; loi de vitesse d'ordre 1 : r = k[C], et t1/2 = ln2/k ; pour un équilibre acido-basique rapide (Ka = [H3O+][A−]/[AH]), la fraction de chaque forme s'exprime en fonction de [H3O+] et Ka.

### Q19
> [!INDICATION]
> Écrire le bilan avec les produits annoncés (Cr³⁺, 1,5 équivalent de O2 et 0,5 équivalent de H2O2 par équivalent de CrO5), en équilibrant en milieu acide (H+ et H2O). Multiplier par 2 pour éviter les demi-équivalents.

> [!INDICATION]
> Calculer les NO de Cr et de O dans CrO5 (Q7) et dans les produits : identifier l'oxydant et le réducteur, et vérifier le bilan d'électrons.

#### Solution
$$
\boxed{\mathrm{2\,CrO_5 + 6\,H^+ \rightarrow 2\,Cr^{3+} + 3\,O_2 + H_2O_2 + 2\,H_2O}}
$$

C'est une réaction d'oxydoréduction : Cr passe de +VI (dans CrO5) à +III (Cr³⁺), donc **CrO5 est l'oxydant** ; les oxygènes peroxo (−I) de CrO5 sont oxydés en O2 (NO 0), donc **le ligand peroxo est le réducteur**. Par mole de CrO5 : 3 e⁻ gagnés par Cr, 3 e⁻ perdus par les 3 O (−I → 0) formant 1,5 O2 — le bilan d'électrons est bouclé.

### Q20
> [!INDICATION]
> Exprimer [CrO5] et [CrO5H+] en fonction de [CrO5]tot, de [H3O+] et de Ka, grâce à Ka = [H3O+][CrO5]/[CrO5H+] et à [CrO5]tot = [CrO5] + [CrO5H+]. Sommer les deux vitesses partielles et identifier k_d.

#### Solution
[CrO5] = [CrO5]tot·Ka/([H3O+] + Ka) et [CrO5H+] = [CrO5]tot·[H3O+]/([H3O+] + Ka). En injectant dans r = k1[CrO5][H3O+] + k2[CrO5H+][H3O+] = k_d[CrO5]tot :

$$
\boxed{k_d = \frac{[\mathrm{H_3O^+}]\,\left(k_1 K_a + k_2[\mathrm{H_3O^+}]\right)}{[\mathrm{H_3O^+}] + K_a}}
$$

### Q21
> [!INDICATION]
> Réarranger l'expression de k_d pour obtenir une relation affine en [H3O+] : poser Y = k_d(1 + Ka/[H3O+]) et X = [H3O+]. Quel tracé (Y en fonction de X, pour des pH variés) permet de vérifier la loi, et quelles sont la pente et l'ordonnée à l'origine ?

#### Solution
$$
\frac{k_d\left([\mathrm{H_3O^+}] + K_a\right)}{[\mathrm{H_3O^+}]} = k_1 K_a + k_2 [\mathrm{H_3O^+}]
$$

On trace Y = k_d(1 + Ka/[H3O+]) en fonction de X = [H3O+] pour les différentes conditions opératoires : si la loi est suivie, les points sont alignés sur une droite de **pente k2** et d'**ordonnée à l'origine k1 Ka** ; Ka étant connue (annexe 2), on en déduit k2 = pente et k1 = (ordonnée à l'origine)/Ka.

> [!METHODE]
> Pour vérifier une loi de vitesse faisant intervenir plusieurs constantes et un équilibre rapide : mettre l'expression sous forme affine d'une variable bien choisie, tracer, lire pente et ordonnée à l'origine.

### Q22
> [!INDICATION]
> pH = 2 donne [H3O+] = 10⁻² mol·L⁻¹. Calculer k_d avec Ka = 8, k1 = 0,13 L·mol⁻¹·s⁻¹ et k2 = 1,1 L·mol⁻¹·s⁻¹ (unités SI). La réaction étant d'ordre 1 en [CrO5]tot, appliquer t1/2 = ln2/k_d avec ln2 = 0,7 (annexe 1).

#### Solution
$$
k_d = \frac{10^{-2}\left(0{,}13\times 8 + 1{,}1\times 10^{-2}\right)}{10^{-2} + 8} \approx 1{,}31\times 10^{-3}\ \mathrm{s^{-1}}
$$

$$
\boxed{t_{1/2} = \frac{\ln 2}{k_d}}
$$

$$
t_{1/2} = \frac{0{,}7}{1{,}31\times10^{-3}} \approx 5{,}3\times10^{2}\ \mathrm{s}
$$

(soit ≈ 8,9 min).

> [!PIEGE]
> Ka = 8 (annexe 2) est en mol·L⁻¹ : à pH 2 ([H3O+] = 10⁻² mol·L⁻¹), on a Ka >> [H3O+], donc la forme déprotonée CrO5 domine et k_d ≈ k1[H3O+] ; le terme k2[H3O+] au numérateur reste néanmoins présent (il contribue ici pour environ 1 %).

#### Compléments de cours — Partie III (bilan redox, cinétique formelle)

**Bilan redox d'une décomposition.** On écrit le bilan à partir des produits observés, on équilibre atomes et charge (H+ et H2O en milieu acide), puis on identifie oxydant (NO qui diminue) et réducteur (NO qui augmente) par les NO de départ et d'arrivée. Ici CrO5 est à la fois le siège de la réduction (Cr +VI → +III) et de l'oxydation (peroxo −I → O2, 0) : c'est une oxydoréduction interne à CrO5 (et non une dismutation, car deux éléments différents changent de nombre d'oxydation).

**Cinétique formelle avec équilibre rapide.** Quand une espèce existe sous deux formes (CrO5 et CrO5H+) en équilibre rapide (Ka), et que chaque forme réagit avec sa propre constante de vitesse, la vitesse globale s'écrit r = k_d[C]tot avec un k_d apparent qui dépend de [H3O+] et de Ka. La forme affine k_d(1 + Ka/[H3O+]) = k1Ka + k2[H3O+] permet de vérifier la loi et de remonter à k1 et k2.

**Ordre 1 et temps de demi-réaction.** r = −d[C]/dt = k[C] → [C](t) = [C]0 e^{−kt} et t1/2 = ln2/k, indépendant de la concentration initiale.

## Bilan

**Méthodes à retenir** :

- Nombres d'oxydation : règle d'attribution des doublets à l'atome le plus électronégatif ; O = −I dans les peroxydes (Q1–Q2, Q7). Lewis et longueur de liaison : ordre de liaison ↑ → longueur ↓ (Q2, Q8). Couleur = complémentaire de la couleur absorbée (Q9).
- Thermochimie redox : log K = nE°cell/0,059 V à 298 K ; une dismutation est favorable (K > 1), et ici quasi totale, quand E°(oxydant) > E°(réducteur) (Q4). La lumière et la température jouent sur la cinétique ; K dépend de T mais reste très grand (Q5).
- Acido-basicité : diagramme de prédominance à partir des pKa (Q11). Équilibres en solution diluée : K° en activités, a ≈ [X]/c° (Q12). Beer-Lambert A = εℓC, une seule espèce absorbante à 580 nm (Q13–Q15).
- Exploitation log–log : pente = coefficient stœchiométrique, ordonnée à l'origine = log K° − pH (Q17). Van't Hoff : pente de ln K° = f(1/T) = −ΔrH°/R, ordonnée = ΔrS°/R (Q18).
- Cinétique formelle : équilibre rapide + deux chemins réactionnels → k_d apparent fonction de [H3O+] (Q20–Q21) ; ordre 1 → t1/2 = ln2/k (Q22).

**Pré-requis à revoir** : règles des nombres d'oxydation et peroxydes ; structures de Lewis ; potentiels standard et relation E°–K ; diagrammes de prédominance acido-basique ; loi de Beer-Lambert ; tableaux d'avancement et taux de conversion ; loi de Van't Hoff ; lois de vitesse d'ordre 1 et temps de demi-réaction.

**Questions classiques transposables à d'autres sujets** : Q4 (K d'une dismutation à partir de deux E°), Q11 (lecture d'un diagramme de prédominance), Q15–Q17 (dosage d'un équilibre par spectrophotométrie et tracé log–log), Q18 (exploitation de Van't Hoff), Q20–Q22 (cinétique formelle avec forme protonée et t1/2).