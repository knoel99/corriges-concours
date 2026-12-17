# Mines-Ponts PSI — Chimie 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de chimie du concours Mines-Ponts, filière PSI, session 2015 (durée 1 h 30 ; ordinateur et calculatrice interdits ; énoncé de 6 pages). Le sujet, intitulé « Métallurgie du lithium », s'appuie sur un article des *Techniques de l'ingénieur* (Blazy et El-Aïd, 2011) dont il reprend des extraits en trois documents. **Les trois parties sont indépendantes** : on peut les traiter dans l'ordre de son choix, et une partie n'utilise pas les résultats des autres.

**Découpage et notions mobilisées** — 23 questions au total :

- **Partie A — Généralités (Q1–Q10)** : structure électronique de l'atome (règles de remplissage), place dans la classification, énergie d'ionisation et rayon atomique, potentiel d'électrode standard et application aux accumulateurs, isotopes et masse atomique, cristallographie (maille cubique centrée, coordinence, paramètre de maille), oxydoréduction en solution aqueuse (équation, constante d'équilibre, courbes courant-potentiel) ;
- **Partie B — Voie humide (Q11–Q17)** : stœchiométrie et concentration d'une solution d'acide, précipitation sélective par produit de solubilité (pH de début et de fin de précipitation), solubilité d'un sel peu soluble et thermochimie (loi de van't Hoff) ;
- **Partie C — Électrolyse ignée (Q18–Q23)** : réactions d'électrolyse d'un sel fondu, tension minimale et surtensions, loi de Faraday et densité de courant, bilan de matière et bilan énergétique (consommation électrique).

**Difficulté et gestion du temps** : 1 h 30 pour 23 questions, soit environ 4 minutes par question — c'est un sujet de cours plus que de calcul. **Questions abordables à ne pas manquer** : Q1, Q3, Q5, Q7, Q13, Q14, Q18 (cours direct), Q4, Q6, Q8, Q11, Q12, Q21, Q22 (calculs courts et guidés). Les questions un peu plus délicates sont Q9–Q10 (interprétation cinétique et courbes i–E), Q15–Q17 (van't Hoff) et Q20, Q23 (interprétation des écarts). Les données numériques utiles (potentiels standard, Ks, masses molaires, constantes) sont toutes regroupées en fin d'énoncé.

**Limite de la source** : l'énoncé fourni est une extraction texte dont certains passages sont illisibles (symboles des deux isotopes en Q4, schéma de l'électrolyseur en Q19, bloc d'approximations numériques). Pour ces points, la méthode est donnée et la réponse déductible du texte est indiquée ; la limite est signalée dans la revue.

## Partie A — Généralités

Cette partie balaye les propriétés de l'élément lithium : structure électronique (Q1–Q2), électrochimie (Q3, Q7–Q10) et structure du métal solide (Q5–Q6). **Rappel de cours** : règle de Klechkowski, principe de Pauli, règle de Hund ; dans une colonne, le rayon augmente et l'énergie d'ionisation diminue vers le bas ; à l'équilibre électrochimique, $E = E^\circ + \frac{0{,}06}{n}\log Q_r$ (à 298 K) et $\log K = \frac{n(E^\circ_{\text{oxydant}} - E^\circ_{\text{réducteur}})}{0{,}06}$ ; en cristallographie, le contact atome–atome dans une maille cubique centrée a lieu suivant la diagonale du cube.

### Q1
> [!INDICATION]
> Énoncer les trois règles de remplissage de l'état fondamental (ordre énergétique des orbitales, Pauli, Hund), puis les appliquer à Z = 3.

#### Solution
Règles générales :

- principe de stabilité énergétique : les électrons occupent les orbitales par énergie croissante (règle de Klechkowski : remplissage par (n + l) croissant et, à (n + l) égal, par n croissant) ;
- principe de Pauli : deux électrons au maximum par orbitale, de spins antiparallèles ;
- règle de Hund : les orbitales dégénérées se remplissent d'abord avec des électrons de spins parallèles.

Lithium (Z = 3) :

$$\boxed{1s^2\,2s^1}$$

Configuration de valence $ns^1$ : le lithium appartient à la famille des **alcalins** (première colonne de la classification périodique).

### Q2
> [!INDICATION]
> Comparer le lithium aux autres métaux de sa colonne : que deviennent le rayon atomique, l'écrantage et la distance noyau–électron de valence quand on descend dans la colonne ?

> [!INDICATION]
> Le document 1 donne le rayon métallique de Li (155 pm) : c'est le plus petit de la colonne. Conclure sur l'énergie d'ionisation.

#### Solution
Dans une colonne, chaque période ajoute une nouvelle couche électronique : le rayon atomique augmente et l'écrantage du noyau par les couches internes augmente. L'électron de valence est donc de plus en plus éloigné du noyau et de moins en moins attiré : l'énergie d'ionisation diminue du haut vers le bas de la colonne. Le lithium, en haut de colonne (rayon métallique 155 pm, le plus petit de la colonne, écrantage limité à la couche 1s²), a l'énergie d'ionisation la plus élevée des métaux de sa colonne (5,39 eV).

### Q3
> [!INDICATION]
> Un potentiel d'électrode très bas signifie un réducteur très fort : quelle application électrochimique tire profit d'un métal à la fois très réducteur et très léger ?

#### Solution
$E^\circ(\mathrm{Li^+/Li}) = -3{,}0\ \mathrm{V}$, potentiel standard le plus bas : Li est le **réducteur le plus fort** de la table des potentiels. Application : **électrode négative (anode) des piles et accumulateurs au lithium** (piles bouton, batteries Li-ion). La faible masse molaire (6,951 g/mol) confère de plus une grande capacité spécifique théorique : 1 mol de Li cède 1 mol d'électrons, soit $F = 96\,500$ C $\approx 26{,}8$ Ah pour 6,951 g, soit environ 3 860 mAh/g.

### Q4
> [!INDICATION]
> Les deux isotopes stables du lithium ont pour nombres de masse 6 et 7. La masse atomique (6,951 g/mol) est la moyenne des nombres de masse pondérée par les abondances relatives.

> [!INDICATION]
> Poser x l'abondance de l'isotope de nombre de masse 7 et écrire 6(1−x) + 7x = 6,951.

#### Solution
Notons $x$ l'abondance relative de $^{7}\mathrm{Li}$ (on néglige tout autre isotope) :

$$6(1-x) + 7x = 6{,}951$$

$$\boxed{x = 0{,}951 \ \Rightarrow\ ^{7}\mathrm{Li} \approx 95{,}1\ \% \ \text{et}\ ^{6}\mathrm{Li} \approx 4{,}9\ \%}$$

> [!PIEGE]
> Ne pas confondre masse atomique de l'élément (moyenne pondérée, 6,951) et nombre de masse d'un isotope (entier, 6 ou 7).

### Q5
> [!INDICATION]
> Représenter le cube avec un atome à chaque sommet et un au centre. Pour le nombre d'atomes par maille, compter la fraction d'atome aux sommets (8 × 1/8) et l'atome central (1).

> [!INDICATION]
> La coordinence est le nombre de plus proches voisins d'un atome du cristal. Quels sommets sont les plus proches de l'atome central, et à quelle distance ?

#### Solution
Maille cubique centrée (cc) :

```text
        ●────────●
       /│       /│
      ●────────● │
      │ │      │ │
      │ ●──────│─●     ● = atome de Li (sommets et centre)
      │/       │/
      ●────────●
```

- nombre d'atomes par maille : $Z = 8 \times \frac{1}{8} + 1 = 2$ ;
- **coordinence** : nombre d'atomes plus proches voisins d'un atome donné dans le cristal. L'atome central a pour plus proches voisins les 8 atomes des sommets, situés à la distance $\frac{\sqrt{3}}{2}a$ (contact suivant la diagonale du cube) :

$$\boxed{\text{coordinence} = 8, \qquad Z = 2\ \text{atomes par maille}}$$

> [!METHODE]
> Dans une maille cc, le contact atome–atome a lieu suivant la diagonale du cube : c'est la clé de Q5 et Q6.

### Q6
> [!INDICATION]
> Écrire la relation géométrique entre le paramètre a et le rayon métallique r le long de la diagonale du cube (les atomes se touchent), puis utiliser r = 155 pm.

#### Solution
Contact suivant la diagonale du cube : $\sqrt{3}\,a = 4r$, d'où :

$$\boxed{a = \frac{4r}{\sqrt{3}} = \frac{4 \times 155}{\sqrt{3}} \approx 358\ \mathrm{pm} \approx 3{,}6\times 10^{-10}\ \mathrm{m}}$$

(Cohérence : la masse volumique donne $a^3 = \frac{ZM}{\rho N_A} = \frac{2 \times 6{,}951}{0{,}53 \times 6{,}0\times 10^{23}}$ cm³, soit $a \approx 352$ pm, même ordre de grandeur.)

### Q7
> [!INDICATION]
> En milieu acide, quel est l'oxydant ? Écrire la demi-équation de réduction de ce couple, celle d'oxydation de Li, puis les combiner avec un coefficient 1 pour Li.

#### Solution
L'oxydant en milieu acide est $\mathrm{H^+}$ ; avec un coefficient stœchiométrique de 1 pour le lithium :

$$\mathrm{Li(s)} + \mathrm{H^+(aq)} \rightarrow \mathrm{Li^+(aq)} + \frac{1}{2}\,\mathrm{H_2(g)}$$

### Q8
> [!INDICATION]
> Combien d'électrons sont échangés ? À l'équilibre, les potentiels des deux couples sont égaux : écrire E = 0 avec la relation de Nernst, ou directement log K = n ΔE°/0,06.

#### Solution
Un seul électron est échangé ($n = 1$). À l'équilibre, $E = E^\circ(\mathrm{H^+/H_2}) - E^\circ(\mathrm{Li^+/Li}) = \frac{0{,}06}{n}\log K$ :

$$\log K = \frac{0 - (-3{,}0)}{0{,}06} = 50$$

$$\boxed{K = 10^{50} \gg 1 \ \Rightarrow\ \text{la réaction est totale}}$$

> [!METHODE]
> Relation-clé : $\log K = \frac{n\,(E^\circ_{\text{couple de l'oxydant}} - E^\circ_{\text{couple du réducteur}})}{0{,}06}$ à 298 K. Une différence de 3 V avec n = 1 donne log K = 50 : une réaction quasi-totale.

### Q9
> [!INDICATION]
> La constante K trouvée en Q8 dit que la réaction est favorisée : le « peu » ne peut pas être thermodynamique. Où intervient la cinétique ? Penser à la concentration de l'oxydant dans l'eau neutre (pH 7).

#### Solution
L'assertion « le lithium réagit peu avec l'eau » est d'ordre **cinétique** : la réaction (1) est thermodynamiquement très favorisée (Q8), mais avec l'eau pure l'oxydant $\mathrm{H_3O^+}$ n'est présent qu'à $10^{-7}$ mol/L et la réduction de l'eau est lente (courant cathodique faible), alors qu'en milieu acide la concentration élevée en $\mathrm{H^+}$ rend la réaction rapide. À pH 7, la force motrice reste d'ailleurs grande : $E^\circ(\mathrm{H_2O/H_2}) = -0{,}42$ V, très supérieur à $-3{,}0$ V.

> [!PIEGE]
> Ne pas conclure que la réaction avec l'eau est défavorisée thermodynamiquement : à pH 7, E°(H₂O/H₂) = −0,42 V, le couple Li⁺/Li est toujours bien plus réducteur.

### Q10
> [!INDICATION]
> Tracer i = f(E) pour chaque demi-réaction : branche anodique du couple Li⁺/Li (i > 0, partant de E° = −3,0 V) et branche cathodique du couple H⁺/H₂ (i < 0, partant de E° = 0 V). Que vaut la somme des deux courants à leur intersection ?

#### Solution
Allure des courbes $i = f(E)$ : branche **anodique** du couple $\mathrm{Li^+/Li}$ (oxydation $\mathrm{Li} \rightarrow \mathrm{Li^+} + e^-$, allure de Tafel croissante à partir de $E^\circ = -3{,}0$ V) et branche **cathodique** du couple $\mathrm{H^+/H_2}$ (allure de Tafel décroissante à partir de $E^\circ = 0$ V). Leur intersection définit le **potentiel mixte** $E_m$ et le courant $i_m$ de la réaction globale (1) :

```text
  i
  ↑       /  branche anodique Li/Li⁺ (E° = −3,0 V)
  │      /
──┼─────┼──────────────→ E
  │   E_m│\
  │      │ \  branche cathodique H⁺/H₂ (E° = 0 V)
  ↓      ↓  ↘
```

La courbe résultante $i = i_a + i_c$ s'annule en $E_m$ : au-delà, la dissolution du lithium domine ($i > 0$) ; en-deçà, le dégagement de $\mathrm{H_2}$ domine ($i < 0$).

#### Compléments de cours — Partie A (structure électronique, métal, oxydoréduction en solution)

**Configuration électronique.** Règles de Klechkowski (ordre (n+l), puis n), de Pauli (2 électrons max par orbitale, spins antiparallèles) et de Hund (remplissage parallèle des orbitales dégénérées). Dans une colonne, le rayon atomique croît et l'écrantage augmente vers le bas : l'énergie d'ionisation décroît (Li : 5,39 eV, la plus élevée des alcalins).

**Maille cubique centrée.** $Z = 2$ atomes par maille, coordinence 8, contact suivant la diagonale du cube ($\sqrt{3}a = 4r$), d'où $a = 4r/\sqrt{3}$. Cohérence possible avec la masse volumique : $a^3 = ZM/(\rho N_A)$.

**Oxydoréduction en solution.** À 298 K, $E = E^\circ + \frac{0{,}06}{n}\log Q_r$ ; à l'équilibre $E = 0$ donc $\log K = \frac{n\Delta E^\circ}{0{,}06}$. Ici $\Delta E^\circ = 3{,}0$ V et $n = 1$ : $\log K = 50$. La réaction est totale, mais sa vitesse dépend des concentrations (cinétique) : d'où « réagit peu avec l'eau » à pH 7. Les courbes $i$–$E$ de la réaction globale s'obtiennent par superposition de la branche anodique (oxydation du métal) et de la branche cathodique (réduction de H⁺) ; leur intersection est le potentiel mixte (comportement de type « corrosion »).

## Partie B — Élaboration du lithium à partir du minerai : passage par des composés intermédiaires

Cette partie enchaîne une lixiviation acide du spodumène (Q11), une précipitation sélective de l'aluminium (Q12) et l'étude thermodynamique de la solubilité du carbonate de lithium précipité (Q13–Q17). **Rappel de cours** : produit de solubilité $K_s = [\mathrm{Al^{3+}}][\mathrm{HO^-}]^3$ pour $\mathrm{Al(OH)_3}$ ; début de précipitation quand $Q_r = K_s$ ; pH = 14 − pOH à 25 °C ; loi de van't Hoff $\frac{d\ln K_s}{dT} = \frac{\Delta_r H^\circ}{RT^2}$, qui donne le signe de $\Delta_r H^\circ$ par le sens de variation de la solubilité avec T.

### Q11
> [!INDICATION]
> Compter les H⁺ consommés par mole de spodumène dans la réaction (2) ; H₂SO₄ étant un diacide fort, en déduire les moles de H₂SO₄ nécessaires pour 1 mole de minerai.

> [!INDICATION]
> Passer des moles de H₂SO₄ pur à la masse, puis au volume de solution à 93 % en masse (masse = volume × masse volumique ≈ 2 donnée en fin d'énoncé).

#### Solution
La réaction (2) consomme 8 mol de $\mathrm{H^+}$ par mole de spodumène ; il faut donc 4 mol de $\mathrm{H_2SO_4}$ :

$$m(\mathrm{H_2SO_4\ pur}) = 4 \times 98 = 392\ \mathrm{g}$$

Avec une solution à 93 % en masse et une masse volumique $\rho \approx 2$ :

$$\boxed{V_{min} = \frac{392}{0{,}93 \times 2} \approx 2{,}1\times 10^{2}\ \mathrm{mL} \approx 0{,}21\ \mathrm{L}}$$

> [!PIEGE]
> Le 93 % est une fraction massique : la masse de solution vaut m(pur)/0,93, et c'est la masse volumique (et non la densité relative seule) qui convertit masse en volume.

### Q12
> [!INDICATION]
> Écrire Ks(Al(OH)₃) = [Al³⁺][HO⁻]³. La concentration initiale en Al³⁺ vaut 1 % de celle de Li⁺ (0,1 mol/L).

> [!INDICATION]
> Le début de précipitation correspond à Qr = Ks avec [Al³⁺] initiale ; pour 99,9 % précipités, [Al³⁺] est divisée par 10³. Dans les deux cas, en déduire [HO⁻] puis le pH.

#### Solution
$K_s = [\mathrm{Al^{3+}}][\mathrm{HO^-}]^3 = 10^{-33}$, avec $[\mathrm{Al^{3+}}]_0 = 0{,}01 \times 0{,}1 = 10^{-3}$ mol/L.

Début de précipitation :

$$[\mathrm{HO^-}] = \left(\frac{10^{-33}}{10^{-3}}\right)^{1/3} = 10^{-10}\ \mathrm{mol/L} \ \Rightarrow\ \mathrm{pH} = 4$$

99,9 % précipités ($[\mathrm{Al^{3+}}] = 10^{-6}$ mol/L) :

$$[\mathrm{HO^-}] = \left(\frac{10^{-33}}{10^{-6}}\right)^{1/3} = 10^{-9}\ \mathrm{mol/L} \ \Rightarrow\ \mathrm{pH} = 5$$

$$\boxed{\text{début de précipitation : } \mathrm{pH} \approx 4 \ ;\ \text{99,9\% précipités : } \mathrm{pH} \approx 5}$$

($\mathrm{Li^+}$ ne précipite pas : $\mathrm{LiOH}$ est très soluble.)

> [!METHODE]
> Précipitation sélective : pour chaque cation, le pH de début de précipitation se lit dans Ks = [M^{n+}][HO⁻]^n. Ici la fenêtre pH 4–5 précipite Al³⁺ en laissant Li⁺ en solution.

### Q13
> [!INDICATION]
> Comparer les solubilités : Na₂CO₃ est un sel très soluble (plusieurs mol/L), Li₂CO₃ est à 0,2 mol/L. Justifier par la compétition énergie réticulaire / énergie d'hydratation, et par la taille de Li⁺ face à l'anion doublement chargé CO₃²⁻.

#### Solution
$\mathrm{Li_2CO_3}$ est **beaucoup moins soluble** que $\mathrm{Na_2CO_3}$. Justification : la dissolution résulte de la compétition entre l'énergie réticulaire (retient les ions dans le solide) et l'énergie d'hydratation (solubilise). $\mathrm{Li^+}$, petit et de forte densité de charge, forme avec $\mathrm{CO_3^{2-}}$ un réseau de grande énergie réticulaire ($U \propto \frac{z_+ z_-}{r_+ + r_-}$), que l'hydratation ne compense pas ; pour $\mathrm{Na^+}$, plus gros, l'énergie réticulaire diminue plus que l'hydratation. La solubilité des carbonates alcalins croît du Li vers Cs : le lithium fait exception.

### Q14
> [!INDICATION]
> Écrire l'équation de dissolution du solide ionique en ses ions constitutifs, avec les états physiques.

#### Solution
Réaction de dissolution (3) :

$$\mathrm{Li_2CO_3(s)} \rightleftharpoons 2\,\mathrm{Li^+(aq)} + \mathrm{CO_3^{2-}(aq)}$$

### Q15
> [!INDICATION]
> Lire le sens de variation de la solubilité avec la température (0,2 mol/L à 20 °C, 0,1 mol/L à 100 °C) et appliquer le principe de Le Chatelier.

#### Solution
La solubilité diminue quand la température augmente. Chauffer déplace l'équilibre dans le sens endothermique, c'est-à-dire ici vers le solide : la réaction (3) est **exothermique**.

### Q16
> [!INDICATION]
> Nommer la grandeur thermodynamique qui gouverne la variation de Ks avec T (loi de van't Hoff) et donner son signe.

#### Solution
La loi de van't Hoff $\frac{d\ln K_s}{dT} = \frac{\Delta_r H^\circ}{RT^2}$ fait intervenir l'**enthalpie standard de réaction** $\Delta_r H^\circ$ de (3). Comme $K_s$ décroît quand $T$ augmente :

$$\boxed{\Delta_r H^\circ(3) < 0 \ \text{(réaction exothermique)}}$$

### Q17
> [!INDICATION]
> Intégrer la loi de van't Hoff entre 20 °C et 100 °C. Attention : Ks = [Li⁺]²[CO₃²⁻] = 4s³, donc ln(Ks2/Ks1) = 3 ln(s2/s1).

> [!INDICATION]
> Application numérique : T₁ = 293 K, T₂ = 373 K, R = 8,3 J/(K·mol), ln 2 ≈ 0,7 (lu sur la courbe ln fournie). Exprimer ΔrH° et conclure sur le signe.

#### Solution
Forme intégrée de van't Hoff :

$$\ln\frac{K_{s,2}}{K_{s,1}} = -\frac{\Delta_r H^\circ}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right)$$

Avec $K_s = 4s^3$, $s_1 = 0{,}2$ et $s_2 = 0{,}1$ mol/L :

$$\ln\frac{K_{s,2}}{K_{s,1}} = 3\ln\frac{0{,}1}{0{,}2} = -3\ln 2 \approx -2{,}1$$

$$\frac{1}{T_2} - \frac{1}{T_1} = \frac{1}{373} - \frac{1}{293} \approx -7{,}3\times 10^{-4}\ \mathrm{K^{-1}}$$

$$\boxed{\Delta_r H^\circ(3) = -\frac{R\ln(K_{s,2}/K_{s,1})}{\frac{1}{T_2}-\frac{1}{T_1}} \approx -2{,}4\times 10^{4}\ \mathrm{J/mol} \approx -24\ \mathrm{kJ/mol}}$$

(signe négatif cohérent avec Q15–Q16).

> [!PIEGE]
> Ne pas confondre s (solubilité) et Ks : Ks = 4s³ ici. Heureusement, le facteur 4 disparaît dans le rapport Ks2/Ks1 ; ln(Ks2/Ks1) = 3 ln(s2/s1).

#### Compléments de cours — Partie B (lixiviation, précipitation, solubilité)

**Lixiviation acide.** La réaction (2) consomme 8 H⁺ par mole de spodumène ; H₂SO₄ étant diacide fort, 4 mol d'acide par mole de minerai. Le passage solution à 93 % → volume utilise la fraction massique (m(solution) = m(pur)/0,93) puis la masse volumique.

**Précipitation sélective.** Pour $\mathrm{Al(OH)_3(s)} \rightleftharpoons \mathrm{Al^{3+}} + 3\,\mathrm{HO^-}$, $K_s = [\mathrm{Al^{3+}}][\mathrm{HO^-}]^3$. Le pH de début de précipitation se calcule avec la concentration initiale du cation ; à 99,9 % précipités, la concentration résiduelle est divisée par 10³, soit un pH supérieur d'une unité (car [HO⁻]³ varie en sens inverse de [Al³⁺] : diviser [Al³⁺] par 10³ multiplie [HO⁻] par 10).

**Solubilité et température.** La solubilité d'un sel peu soluble est mesurée par $K_s$ de sa réaction de dissolution. La loi de van't Hoff relie la pente de ln Ks en fonction de 1/T à $\Delta_r H^\circ$ : solubilité décroissante avec T ⇔ dissolution exothermique (ΔrH° < 0). Ici, entre 293 K et 373 K, $K_s$ est divisé par 8, d'où $\Delta_r H^\circ \approx -24$ kJ/mol.

## Partie C — Élaboration du lithium à partir du minerai : électrolyse

Dernière partie : la cellule de type Downs électrolyse le chlorure de lithium fondu (400–460 °C, milieu anhydre). **Rappel de cours** : à la cathode, réduction du cation ; à l'anode, oxydation de l'anion ; tension minimale $U_{min} = E^\circ_{\text{anode}} - E^\circ_{\text{cathode}}$, à laquelle s'ajoutent les surtensions et la chute ohmique ; loi de Faraday : $n(e^-) = Q/F$ avec $I = Q/\Delta t$ ; densité de courant $j = I/S$ ; énergie électrique $W = UIt$.

### Q18
> [!INDICATION]
> Dans le bain fondu anhydre, quelles sont les seules espèces présentes ? À la cathode, quelle espèce est réduite ? À l'anode, quelle espèce est oxydée ?

> [!INDICATION]
> Justifier avec les potentiels standard donnés (Li⁺/Li : −3,0 V ; Cl₂/Cl⁻ : +1,4 V) : le cation est réduit à la cathode, l'anion oxydé à l'anode. Équilibrer les demi-équations (1 électron pour Li, 2 pour Cl₂) puis le bilan.

#### Solution
Milieu anhydre, $\mathrm{LiCl}$ totalement dissocié en $\mathrm{Li^+, Cl^-}$ : seules ces espèces sont électroactives.

Réduction à la cathode :

$$\mathrm{Li^+} + e^- \rightarrow \mathrm{Li(l)}$$

Oxydation à l'anode :

$$2\,\mathrm{Cl^-} \rightarrow \mathrm{Cl_2(g)} + 2\,e^-$$

Bilan :

$$2\,\mathrm{LiCl(l)} \rightarrow 2\,\mathrm{Li(l)} + \mathrm{Cl_2(g)}$$

### Q19
> [!INDICATION]
> Relire la description de la cellule : anodes en graphite, cathode annulaire les entourant, cloche au-dessus des anodes qui recueille séparément Li et Cl₂, diaphragmes en toile métallique. Le dichlore se dégage à l'anode, le lithium liquide se forme à la cathode.

#### Solution
D'après la description (cellule type Downs) : électrode a = **anode** en graphite, où se dégage $\mathrm{Cl_2(g)}$ (espèce 1), recueilli sous la cloche ; électrode b = **cathode annulaire**, où se forme le **lithium liquide** (espèce 2) ; espèce 3 = bain fondu de $\mathrm{LiCl}$ ; espèce 4 = diaphragmes en toile métallique. (Schéma non lisible dans l'extraction texte : affectation déduite du texte, limite signalée dans la revue.)

### Q20
> [!INDICATION]
> La tension minimale réversible est la différence des potentiels standard des deux couples (anode − cathode). Quels phénomènes expliquent que la tension réelle (6–7,5 V) soit supérieure ?

#### Solution
$$\boxed{U_{min} = E^\circ(\mathrm{Cl_2/Cl^-}) - E^\circ(\mathrm{Li^+/Li}) = 1{,}4 - (-3{,}0) = 4{,}4\ \mathrm{V}}$$

L'écart avec les 6–7,5 V indiqués s'explique par les **surtensions** aux électrodes (activation, dégagement gazeux de $\mathrm{Cl_2}$) et par la **chute ohmique** ($RI$) dans l'électrolyte, les électrodes et les contacts : $U = U_{min} + \eta_a + |\eta_c| + RI$.

> [!METHODE]
> En électrolyse, la tension appliquée U = U_min + surtensions + chute ohmique. L'écart entre U mesurée et U_min n'est pas une erreur de mesure : il traduit les irréversibilités (cinétique des électrodes) et la résistance du milieu.

### Q21
> [!INDICATION]
> Le bilan de l'électrolyse donne une relation simple entre n(Li) et n(Cl₂). Calculer chaque quantité de matière à partir des masses produites par jour (M(Li) = 6,951 g/mol ; M(Cl₂) = 2 × 35,5 g/mol) et comparer.

#### Solution
Le bilan impose $n(\mathrm{Li}) = 2\,n(\mathrm{Cl_2})$ :

$$n(\mathrm{Li}) = \frac{275\times 10^{3}}{6{,}951} \approx 3{,}96\times 10^{4}\ \mathrm{mol}$$

$$n(\mathrm{Cl_2}) = \frac{1400\times 10^{3}}{2\times 35{,}5} \approx 1{,}97\times 10^{4}\ \mathrm{mol}$$

$$\boxed{\frac{n(\mathrm{Li})}{n(\mathrm{Cl_2})} \approx 2{,}0 \ \Rightarrow\ \text{masses cohérentes}}$$

(écart de 0,3 % dû aux arrondis des masses du document 3).

### Q22
> [!INDICATION]
> Loi de Faraday : 1 mol de Li formée = 1 mol d'électrons. Calculer n(Li) par jour, puis Q = nF, puis I = Q/Δt avec Δt = 86 400 s.

> [!INDICATION]
> La densité de courant j = 6–7 kA/m² est donnée pour la cathode (électrode où apparaît Li) : poser j = I/S et en déduire S.

#### Solution
$$I = \frac{nF}{\Delta t} = \frac{3{,}96\times 10^{4} \times 96\,500}{86\,400} \approx 4{,}4\times 10^{4}\ \mathrm{A}$$

$$\boxed{S = \frac{I}{j} \approx \frac{4{,}4\times 10^{4}}{6\ \text{à}\ 7\times 10^{3}} \approx 6{,}3\ \text{à}\ 7{,}4\ \mathrm{m^2}}$$

> [!PIEGE]
> Ne pas oublier la conversion jour → secondes (86 400 s) et ne pas confondre densité de courant (A/m²) et intensité (A) : S = I/j.

### Q23
> [!INDICATION]
> L'énergie électrique consommée par l'électrolyse seule par jour vaut W = UIt ; la rapporter à la masse de Li produite (275 kg). Convertir en kWh/kg (1 kWh = 3,6×10⁶ J).

> [!INDICATION]
> Comparer au 30–35 kWh/kg indiqué et relire la phrase du document 3 : la consommation indiquée inclut-elle autre chose que U·I ?

#### Solution
$$w = \frac{U I \Delta t}{m} = \frac{U \times 4{,}4\times 10^{4} \times 86\,400}{275}\ \mathrm{J/kg}$$

Pour $U = 6$ à $7{,}5$ V :

$$\boxed{w \approx 23\ \text{à}\ 29\ \mathrm{kWh/kg}}$$

Cette valeur, calculée à partir de $UI$ seul, est légèrement **sous-estimée** par rapport aux 30–35 kWh/kg indiqués : la consommation indiquée prend aussi en compte le **chauffage de la cellule** (maintien entre 400 et 460 °C) et les pertes diverses, non comptés dans $UI$.

#### Compléments de cours — Partie C (électrolyse ignée d'un sel fondu)

**Réactions aux électrodes.** Dans un bain fondu de $\mathrm{LiCl}$ anhydre, seules existent les espèces $\mathrm{Li^+}$ et $\mathrm{Cl^-}$ : à la cathode, $\mathrm{Li^+} + e^- \rightarrow \mathrm{Li(l)}$ ; à l'anode, $2\,\mathrm{Cl^-} \rightarrow \mathrm{Cl_2(g)} + 2\,e^-$ ; bilan $2\,\mathrm{LiCl(l)} \rightarrow 2\,\mathrm{Li(l)} + \mathrm{Cl_2(g)}$. Les diaphragmes évitent la recombinaison de Li et $\mathrm{Cl_2}$.

**Tension d'électrolyse.** $U_{min} = E^\circ_{\text{anode}} - E^\circ_{\text{cathode}} = 1{,}4 - (-3{,}0) = 4{,}4$ V. La tension réelle (6–7,5 V) ajoute les surtensions d'activation (surtout au dégagement de $\mathrm{Cl_2}$) et la chute ohmique : $U = U_{min} + \eta_a + |\eta_c| + RI$.

**Loi de Faraday et densité de courant.** $n(e^-) = Q/F$, $I = Q/\Delta t$, $j = I/S$. Pour 275 kg de Li par jour : $n(\mathrm{Li}) \approx 3{,}96\times 10^4$ mol, $I \approx 4{,}4\times 10^4$ A, et avec $j = 6$–7 kA/m², $S \approx 6{,}3$–7,4 m².

**Bilan énergétique.** L'électrolyse seule consomme $w = UI\Delta t/m \approx 23$–29 kWh/kg ; les 30–35 kWh/kg annoncés incluent en plus le chauffage de la cellule (400–460 °C) et les pertes, d'où une valeur calculée légèrement sous-estimée.

## Bilan

**Méthodes à retenir** :

- Structure électronique (Klechkowski, Pauli, Hund) et tendances de colonne (rayon croissant, énergie d'ionisation décroissante vers le bas) — Q1–Q2.
- Isotopie : la masse atomique est la moyenne pondérée des nombres de masse — Q4.
- Cristallographie : en maille cc, $Z = 2$, coordinence 8, contact suivant la diagonale du cube ($a = 4r/\sqrt{3}$) — Q5–Q6.
- Oxydoréduction en solution : $\log K = n\Delta E^\circ/0{,}06$ à 298 K ; réaction totale si K très grand ; la cinétique (concentration de l'oxydant) explique les vitesses observées ; courbes $i$–$E$ = superposition d'une branche anodique et d'une branche cathodique, intersection au potentiel mixte — Q7–Q10.
- Lixiviation acide : compter les H⁺ consommés, passer par la stœchiométrie puis par la fraction massique et la masse volumique — Q11.
- Précipitation sélective : pH de début et de fin via $K_s = [\mathrm{M^{n+}}][\mathrm{HO^-}]^n$ — Q12.
- Solubilité et van't Hoff : solubilité décroissante avec T ⇔ dissolution exothermique, $\Delta_r H^\circ = -R\frac{\ln(K_{s,2}/K_{s,1})}{1/T_2 - 1/T_1}$ — Q13–Q17.
- Électrolyse ignée : réactions aux électrodes, $U_{min} = \Delta E^\circ$, surtensions et chute ohmique, loi de Faraday ($I = nF/\Delta t$), $S = I/j$, bilan énergétique $w = UI\Delta t/m$ — Q18–Q23.

**Pré-requis à revoir** : règles de remplissage et classification périodique, maille cubique centrée, potentiels standard et relation $\log K = n\Delta E^\circ/0{,}06$, courbes courant-potentiel, produits de solubilité et pH de précipitation, loi de van't Hoff, loi de Faraday et électrolyse (surtensions, chute ohmique).

**Questions classiques transposables à d'autres sujets** : Q4 (abondance isotopique), Q6 (paramètre de maille cc), Q8 (constante d'équilibre d'une réaction redox), Q12 (pH de précipitation sélective), Q17 (van't Hoff), Q21 (cohérence d'un bilan de matière), Q22 (loi de Faraday et surface d'électrode), Q23 (bilan énergétique d'une électrolyse industrielle).

**Limites de la source** : symboles des isotopes (Q4), schéma de l'électrolyseur (Q19) et bloc d'approximations numériques partiellement illisibles dans l'extraction texte ; la masse volumique de l'acide à 93 % y est lue « ≈ 2 ». Pour ces points, méthode donnée et réponse déductible du texte ; les limites sont détaillées dans la revue.
