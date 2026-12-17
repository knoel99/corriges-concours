# Mines-Ponts PSI — Chimie 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de chimie du concours Mines-Ponts, filière PSI, session 2015 (durée 1 h 30 ; ordinateur et calculatrice interdits ; énoncé de 6 pages). Le sujet, intitulé « Métallurgie du lithium », s'appuie sur un article des *Techniques de l'ingénieur* (Blazy et El-Aïd, 2011) et comporte **trois parties indépendantes et 23 questions** :

- **Partie A — Généralités** (Q1–Q10) : configuration électronique de Li et famille chimique, énergie d'ionisation, potentiel d'électrode et application, abondance des deux isotopes, maille cubique centrée (paramètre de maille), réaction avec l'eau en milieu acide (équation, constante d'équilibre, interprétation, courbes courant-potentiel) ;
- **Partie B — Élaboration du lithium à partir du minerai : passage par des composés intermédiaires** (Q11–Q17) : volume d'acide sulfurique pour la lixiviation du spodumène, précipitation sélective de Al(OH)₃ (pH de début de précipitation et de précipitation à 99,9 %), solubilité du carbonate de lithium (comparaison avec Na₂CO₃, signe puis valeur de l'enthalpie standard de dissolution) ;
- **Partie C — Élaboration du lithium à partir du minerai : électrolyse** (Q18–Q23) : réactions aux électrodes de la cellule de type Downs, tension minimale et surtensions, cohérence des productions de Li et de Cl₂, surface de la cathode, consommation électrique.

Notions mobilisées : structure électronique de l'atome, cristallographie (maille cubique centrée), thermochimie (van't Hoff), produits de solubilité et précipitation sélective, oxydoréduction (potentiels standard, constante d'équilibre, courbes i–E), électrolyse ignée (loi de Faraday, surtensions, bilan énergétique). 23 questions en 1 h 30, soit environ 4 minutes par question : les questions de cours (Q1, Q3, Q5, Q7, Q13, Q14, Q18) rapportent directement des points.

**Limite de la source** : l'énoncé fourni est une extraction texte dont certains passages sont illisibles (symboles des deux isotopes, schéma de l'électrolyseur, bloc d'approximations numériques). Pour ces points, la méthode est donnée et la réponse déductible du texte est indiquée ; la limite est signalée dans la revue.

## Partie A — Généralités

### Q1
#### Solution
Règles générales d'établissement de la configuration électronique dans l'état fondamental :

- principe de stabilité énergétique : les électrons occupent les orbitales par énergie croissante (règle de Klechkowski : remplissage par (n + l) croissant et, à (n + l) égal, par n croissant) ;
- principe de Pauli : deux électrons au maximum par orbitale, de spins antiparallèles ;
- règle de Hund : les orbitales dégénérées se remplissent d'abord avec des électrons de spins parallèles.

Lithium (Z = 3) :

$$\boxed{1s^2\,2s^1}$$

Configuration de valence $ns^1$ : le lithium appartient à la famille des **alcalins** (première colonne de la classification périodique).

### Q2
#### Solution
Dans une colonne de la classification, chaque période ajoute une nouvelle couche électronique : le rayon atomique augmente et l'écrantage du noyau par les couches internes augmente. L'électron de valence est donc de plus en plus éloigné du noyau et de moins en moins attiré : l'énergie d'ionisation diminue du haut vers le bas de la colonne. Le lithium, en haut de colonne (rayon métallique 155 pm, le plus petit de la colonne, écrantage limité à la couche 1s²), a donc l'énergie d'ionisation la plus élevée des métaux de sa colonne (5,39 eV).

### Q3
#### Solution
$E^\circ(\mathrm{Li^+/Li}) = -3{,}0\ \mathrm{V}$, potentiel standard le plus bas : Li est le **réducteur le plus fort** de la table des potentiels. Application : **électrode négative (anode) des piles et accumulateurs au lithium** (piles bouton, batteries Li-ion). La faible masse molaire (6,951 g/mol) confère de plus une grande capacité spécifique théorique : 1 mol de Li cède 1 mol d'électrons, soit $F = 96\,500$ C $\approx 26{,}8$ Ah pour 6,951 g, soit environ 3 860 mAh/g.

### Q4
#### Solution
Les deux isotopes stables du lithium sont $^{6}\mathrm{Li}$ et $^{7}\mathrm{Li}$ (on néglige tout autre isotope). Notons $x$ l'abondance relative de $^{7}\mathrm{Li}$ ; la masse atomique est la moyenne des nombres de masse pondérée par les abondances :

$$6(1-x) + 7x = 6{,}951$$

$$\boxed{x = 0{,}951 \ \Rightarrow\ ^{7}\mathrm{Li} \approx 95{,}1\ \% \ \text{et}\ ^{6}\mathrm{Li} \approx 4{,}9\ \%}$$

### Q5
#### Solution
Maille cubique centrée (cc) : atomes aux 8 sommets du cube et au centre du cube.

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
- **coordinence** : nombre d'atomes plus proches voisins d'un atome donné dans le cristal. Ici, l'atome central a pour plus proches voisins les 8 atomes des sommets, situés à la distance $\frac{\sqrt{3}}{2}a$ (contact suivant la diagonale du cube) :

$$\boxed{\text{coordinence} = 8, \qquad Z = 2\ \text{atomes par maille}}$$

### Q6
#### Solution
Dans la maille cc, le contact atome–atome a lieu suivant la diagonale du cube : $\sqrt{3}\,a = 4r$, avec $r = 155$ pm (rayon métallique) :

$$\boxed{a = \frac{4r}{\sqrt{3}} = \frac{4 \times 155}{\sqrt{3}} \approx 358\ \mathrm{pm} \approx 3{,}6\times 10^{-10}\ \mathrm{m}}$$

(Cohérence : la masse volumique donne $a^3 = \frac{ZM}{\rho N_A} = \frac{2 \times 6{,}951}{0{,}53 \times 6{,}0\times 10^{23}}$ cm³, soit $a \approx 352$ pm, même ordre de grandeur.)

### Q7
#### Solution
En milieu acide, l'oxydant est l'ion $\mathrm{H^+}$ ; avec un coefficient 1 pour le lithium :

$$\mathrm{Li(s)} + \mathrm{H^+(aq)} \rightarrow \mathrm{Li^+(aq)} + \frac{1}{2}\,\mathrm{H_2(g)}$$

### Q8
#### Solution
Un seul électron est échangé ($n = 1$). À l'équilibre, les potentiels des deux couples sont égaux, ce qui relie la constante d'équilibre aux potentiels standard (constante de Nernst 0,06 V à 298 K) :

$$\log K = \frac{E^\circ(\mathrm{H^+/H_2}) - E^\circ(\mathrm{Li^+/Li})}{0{,}06}$$

$$\log K = \frac{0 - (-3{,}0)}{0{,}06} = 50$$

$$\boxed{K = 10^{50} \gg 1 \ \Rightarrow\ \text{la réaction est totale}}$$

### Q9
#### Solution
L'assertion « le lithium réagit peu avec l'eau » est d'ordre **cinétique**, et non thermodynamique : la réaction (1) est thermodynamiquement très favorisée (Q8), mais avec l'eau pure l'oxydant $\mathrm{H_3O^+}$ n'est présent qu'à $10^{-7}$ mol/L et la réduction de l'eau est lente (courant cathodique faible), alors qu'en milieu acide la concentration élevée en $\mathrm{H^+}$ rend la réaction rapide. À pH 7, la force motrice reste d'ailleurs grande : $E^\circ(\mathrm{H_2O/H_2}) = -0{,}42$ V, très supérieur à $-3{,}0$ V.

### Q10
#### Solution
Allure des courbes $i = f(E)$ décrivant la réaction (1) : branche **anodique** du couple $\mathrm{Li^+/Li}$ (oxydation $\mathrm{Li} \rightarrow \mathrm{Li^+} + e^-$, $i > 0$, allure de Tafel croissante à partir de $E^\circ = -3{,}0$ V) et branche **cathodique** du couple $\mathrm{H^+/H_2}$ (réduction, $i < 0$, allure de Tafel décroissante à partir de $E^\circ = 0$ V). Leur intersection définit le **potentiel mixte** $E_m$ et le courant $i_m$ de la réaction globale :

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

## Partie B — Élaboration du lithium à partir du minerai : passage par des composés intermédiaires

### Q11
#### Solution
La réaction (2) consomme 8 mol de $\mathrm{H^+}$ par mole de spodumène ; les deux acidités de $\mathrm{H_2SO_4}$ étant fortes, il faut 4 mol de $\mathrm{H_2SO_4}$ :

$$m(\mathrm{H_2SO_4\ pur}) = 4 \times 98 = 392\ \mathrm{g}$$

La solution à 93 % en masse contient 0,93 g de $\mathrm{H_2SO_4}$ par gramme de solution ; avec la masse volumique $\rho \approx 2$ donnée par l'énoncé :

$$\boxed{V_{min} = \frac{392}{0{,}93 \times 2} \approx 2{,}1\times 10^{2}\ \mathrm{mL} \approx 0{,}21\ \mathrm{L}}$$

### Q12
#### Solution
$\mathrm{Al(OH)_3(s)} \rightleftharpoons \mathrm{Al^{3+}(aq)} + 3\,\mathrm{HO^-(aq)}$, avec $K_s = [\mathrm{Al^{3+}}][\mathrm{HO^-}]^3 = 10^{-33}$.

Concentration initiale en aluminium : 1 % de la quantité de matière de $\mathrm{Li^+}$ à 0,1 mol/L, donc $[\mathrm{Al^{3+}}]_0 = 10^{-3}$ mol/L.

Début de précipitation (apparition du solide) :

$$[\mathrm{HO^-}] = \left(\frac{10^{-33}}{10^{-3}}\right)^{1/3} = 10^{-10}\ \mathrm{mol/L} \ \Rightarrow\ \mathrm{pH} = 14 - 10 = 4$$

99,9 % des ions $\mathrm{Al^{3+}}$ précipités : $[\mathrm{Al^{3+}}] = 10^{-3} \times 10^{-3} = 10^{-6}$ mol/L :

$$[\mathrm{HO^-}] = \left(\frac{10^{-33}}{10^{-6}}\right)^{1/3} = 10^{-9}\ \mathrm{mol/L} \ \Rightarrow\ \mathrm{pH} = 5$$

$$\boxed{\text{début de précipitation : } \mathrm{pH} \approx 4 \ ;\ \text{99,9\% précipités : } \mathrm{pH} \approx 5}$$

($\mathrm{Li^+}$ ne précipite pas : $\mathrm{LiOH}$ est très soluble.)

### Q13
#### Solution
$\mathrm{Li_2CO_3}$ est **beaucoup moins soluble** que $\mathrm{Na_2CO_3}$ (carbonate de sodium très soluble, plusieurs mol/L). Justification énergétique : la dissolution résulte de la compétition entre l'énergie réticulaire (qui retient les ions dans le solide) et l'énergie d'hydratation (qui les solubilise). $\mathrm{Li^+}$, petit et de forte densité de charge, forme avec l'anion doublement chargé $\mathrm{CO_3^{2-}}$ un réseau de grande énergie réticulaire ($U \propto \frac{z_+ z_-}{r_+ + r_-}$), que l'hydratation ne compense pas ; pour $\mathrm{Na^+}$, plus gros, l'énergie réticulaire diminue plus que l'énergie d'hydratation. La solubilité des carbonates alcalins croît du Li vers Cs : le lithium fait exception.

### Q14
#### Solution
Réaction de dissolution (3) :

$$\mathrm{Li_2CO_3(s)} \rightleftharpoons 2\,\mathrm{Li^+(aq)} + \mathrm{CO_3^{2-}(aq)}$$

### Q15
#### Solution
La solubilité diminue quand la température augmente (0,2 mol/L à 20 °C, 0,1 mol/L à 100 °C). D'après le principe de Le Chatelier, chauffer déplace l'équilibre dans le sens endothermique, c'est-à-dire ici vers le solide : la réaction (3) est **exothermique**.

### Q16
#### Solution
La loi de van't Hoff $\frac{d\ln K_s}{dT} = \frac{\Delta_r H^\circ}{RT^2}$ relie la variation de $K_s$ avec la température à l'**enthalpie standard de réaction** $\Delta_r H^\circ$ de (3). Comme $K_s$ décroît quand $T$ augmente :

$$\boxed{\Delta_r H^\circ(3) < 0 \ \text{(réaction exothermique)}}$$

### Q17
#### Solution
Forme intégrée de la loi de van't Hoff, avec $K_s = [\mathrm{Li^+}]^2[\mathrm{CO_3^{2-}}] = 4s^3$ :

$$\ln\frac{K_{s,2}}{K_{s,1}} = -\frac{\Delta_r H^\circ}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right)$$

Application numérique ($s_1 = 0{,}2$ et $s_2 = 0{,}1$ mol/L, $T_1 = 293$ K, $T_2 = 373$ K, $R = 8{,}3$ J/(K·mol)) :

$$\ln\frac{K_{s,2}}{K_{s,1}} = 3\ln\frac{0{,}1}{0{,}2} = -3\ln 2 \approx -2{,}1$$

$$\frac{1}{T_2} - \frac{1}{T_1} = \frac{1}{373} - \frac{1}{293} \approx -7{,}3\times 10^{-4}\ \mathrm{K^{-1}}$$

$$\boxed{\Delta_r H^\circ(3) = -\frac{R\ln(K_{s,2}/K_{s,1})}{\frac{1}{T_2}-\frac{1}{T_1}} \approx -2{,}4\times 10^{4}\ \mathrm{J/mol} \approx -24\ \mathrm{kJ/mol}}$$

(signe négatif cohérent avec Q15–Q16).

## Partie C — Élaboration du lithium à partir du minerai : électrolyse

### Q18
#### Solution
Dans le sel fondu, milieu anhydre et totalement dissocié en $\mathrm{Li^+, Cl^-}$, les seules espèces électroactives sont celles des couples $\mathrm{Li^+/Li}$ ($E^\circ = -3{,}0$ V) et $\mathrm{Cl_2/Cl^-}$ ($E^\circ = +1{,}4$ V). À la **cathode** a lieu la réduction de $\mathrm{Li^+}$ ; à l'**anode**, l'oxydation de $\mathrm{Cl^-}$ :

Réduction à la cathode :

$$\mathrm{Li^+} + e^- \rightarrow \mathrm{Li(l)}$$

Oxydation à l'anode :

$$2\,\mathrm{Cl^-} \rightarrow \mathrm{Cl_2(g)} + 2\,e^-$$

Bilan de l'électrolyse :

$$2\,\mathrm{LiCl(l)} \rightarrow 2\,\mathrm{Li(l)} + \mathrm{Cl_2(g)}$$

### Q19
#### Solution
D'après la description de la cellule (type Downs) : les électrodes en graphite sont les **anodes** (électrode a), où se dégage le **dichlore** $\mathrm{Cl_2(g)}$ (espèce 1), recueilli sous la cloche ; l'électrode **annulaire** est la **cathode** (électrode b), où se forme le **lithium liquide** (espèce 2) ; le bain fondu de $\mathrm{LiCl}$ est l'espèce 3 et les diaphragmes en toile métallique l'espèce 4. (Schéma non lisible dans l'extraction texte : affectation déduite du texte, limite signalée dans la revue.)

### Q20
#### Solution
Tension minimale (réversible) de l'électrolyse :

$$\boxed{U_{min} = E^\circ(\mathrm{Cl_2/Cl^-}) - E^\circ(\mathrm{Li^+/Li}) = 1{,}4 - (-3{,}0) = 4{,}4\ \mathrm{V}}$$

L'écart entre cette valeur et les 6–7,5 V indiqués s'explique par les **surtensions** aux deux électrodes (phénomènes d'activation, notamment au dégagement de $\mathrm{Cl_2}$) et par la **chute ohmique** dans l'électrolyte, les électrodes et les contacts : $U = U_{min} + \eta_a + |\eta_c| + RI$.

### Q21
#### Solution
Le bilan de la réaction d'électrolyse impose $n(\mathrm{Li}) = 2\,n(\mathrm{Cl_2})$ :

$$n(\mathrm{Li}) = \frac{275\times 10^{3}}{6{,}951} \approx 3{,}96\times 10^{4}\ \mathrm{mol}$$

$$n(\mathrm{Cl_2}) = \frac{1400\times 10^{3}}{2\times 35{,}5} \approx 1{,}97\times 10^{4}\ \mathrm{mol}$$

$$\boxed{\frac{n(\mathrm{Li})}{n(\mathrm{Cl_2})} \approx \frac{3{,}96\times 10^{4}}{1{,}97\times 10^{4}} \approx 2{,}0 \ \Rightarrow\ \text{les masses indiquées sont cohérentes}}$$

(écart relatif de 0,3 %, dû aux arrondis des masses du document 3).

### Q22
#### Solution
La formation d'une mole de Li exige une mole d'électrons ($\mathrm{Li^+} + e^- \rightarrow \mathrm{Li}$). Production journalière : $n = 3{,}96\times 10^{4}$ mol en $\Delta t = 86\,400$ s, d'où l'intensité :

$$I = \frac{nF}{\Delta t} = \frac{3{,}96\times 10^{4} \times 96\,500}{86\,400} \approx 4{,}4\times 10^{4}\ \mathrm{A}$$

La densité de courant étant donnée pour l'électrode où apparaît le lithium (cathode), $j = 6$ à $7$ kA/m² :

$$\boxed{S = \frac{I}{j} \approx \frac{4{,}4\times 10^{4}}{6\ \text{à}\ 7\times 10^{3}} \approx 6{,}3\ \text{à}\ 7{,}4\ \mathrm{m^2} \ \text{(quelques m²)}}$$

### Q23
#### Solution
Énergie électrique consommée par l'électrolyse seule, rapportée au kilogramme de lithium produit :

$$w = \frac{U I \Delta t}{m} = \frac{U \times 4{,}4\times 10^{4} \times 86\,400}{275}\ \mathrm{J/kg}$$

Pour $U = 6$ à $7{,}5$ V (1 kWh = 3,6×10⁶ J) :

$$\boxed{w \approx 23\ \text{à}\ 29\ \mathrm{kWh/kg}}$$

Cette valeur, calculée à partir de $UI$ seul, est légèrement **sous-estimée** par rapport aux 30–35 kWh/kg indiqués : la consommation indiquée prend aussi en compte le **chauffage de la cellule** (maintien entre 400 et 460 °C) et les pertes diverses, non comptés dans $UI$.

## Bilan

- **Partie A** : Li : $1s^2\,2s^1$, alcalin ; énergie d'ionisation la plus élevée de la colonne (plus petit rayon, écrantage minimal) ; $E^\circ = -3{,}0$ V → anode des accumulateurs (capacité spécifique théorique ≈ 3 860 mAh/g) ; isotopes $^{7}\mathrm{Li}$ ≈ 95,1 % et $^{6}\mathrm{Li}$ ≈ 4,9 % ; maille cc : $Z = 2$, coordinence 8, $a = 4r/\sqrt{3} \approx 358$ pm ; réaction (1) : $\log K = \Delta E^\circ/0{,}06 = 50$, totale ; « réagit peu avec l'eau » = interprétation cinétique ; courbes $i$–$E$ : deux branches de Tafel et potentiel mixte.
- **Partie B** : 4 mol de $\mathrm{H_2SO_4}$ par mole de spodumène → $V \approx 0{,}21$ L d'acide à 93 % ; précipitation de $\mathrm{Al(OH)_3}$ : pH ≈ 4 (début) à ≈ 5 (99,9 %) ; $\mathrm{Li_2CO_3}$ moins soluble que $\mathrm{Na_2CO_3}$ (énergie réticulaire) ; dissolution (3) exothermique, $\Delta_r H^\circ \approx -24$ kJ/mol (van't Hoff).
- **Partie C** : cathode $\mathrm{Li^+} + e^- \rightarrow \mathrm{Li}$, anode $2\,\mathrm{Cl^-} \rightarrow \mathrm{Cl_2} + 2\,e^-$ ; $U_{min} = 4{,}4$ V, l'écart avec 6–7,5 V vient des surtensions et de la chute ohmique ; $n(\mathrm{Li}) = 2\,n(\mathrm{Cl_2})$ vérifié ; $I \approx 44$ kA → $S \approx 7$ m² ; consommation calculée 23–29 kWh/kg, inférieure aux 30–35 kWh/kg indiqués (chauffage de la cellule non compté dans $UI$).
- **Limites de la source** : symboles des isotopes, schéma de l'électrolyseur et bloc d'approximations numériques partiellement illisibles dans l'extraction texte → méthodes données, réponses déductibles du texte, limites signalées dans la revue.
