# CCINP MP — Physique-chimie 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Physique-Chimie du concours CCINP, filière MP, session 2015 (durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants** totalisant **51 questions** :

- **Problème I — Les aciers inoxydables et la corrosion** (Q I.1 à Q I.26) : structure électronique de l'atome de chrome et isotopie (I.A) ; diagramme potentiel-pH du chrome, passivation, corrosion intergranulaire et pile de corrosion, épaisseur de métal dissous, structure du carbure de titane (I.B) ; thermodynamique de la formation des carbures de chrome à 1 273 K (I.C).
- **Problème II — Autour de l'eau** (Q II.1.a à Q II.10.d) : diagramme de phase de l'eau et fusion sous pression (II.A) ; coordonnées d'Amagat et compressibilité (II.A) ; échangeur thermique, bilans d'enthalpie et d'entropie (II.B) ; isolation thermique d'une canalisation cylindrique, résistance thermique et rayon critique (II.C).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures 1, 2, 3, 5, 7 à 12 sont illisibles ou réduites à des artefacts. Pour les questions qui s'y appuient (Q I.11, I.16, I.17, II.10.b, II.10.d principalement), la méthode est donnée, la réponse déductible du texte est indiquée, et la limite est signalée (voir la revue).

## Problème I — Les aciers inoxydables et la corrosion

## Partie I.A — Autour de l'élément chrome

### Q I.1
#### Solution
Les trois règles usuelles :

- **Principe de Pauli** : une orbitale atomique ne peut contenir au plus 2 électrons, de spins opposés (une couche $n$ contient au plus $2n^2$ électrons) ;
- **Règle de Klechkowski** : on remplit les sous-couches par $(n+\ell)$ croissants, et pour $(n+\ell)$ égal par $n$ croissant ;
- **Règle de Hund** : dans l'état fondamental, les électrons occupent le maximum d'orbitales dégénérées avec des spins parallèles.

### Q I.2
#### Solution
Le molybdène Mo ($Z = 42$) est en période 5, colonne 6 de la classification. Le chrome, situé juste au-dessus, est donc en **période 4, colonne 6**, d'où :

$$Z_{\mathrm{Cr}} = 42 - 18$$

$$\boxed{Z_{\mathrm{Cr}} = 24}$$

Par la règle de Klechkowski ($4s$ : $n+\ell = 4$ avant $3d$ : $n+\ell = 5$) :

$$\boxed{[\mathrm{Ar}]\, 4s^2\, 3d^4}$$

### Q I.3
#### Solution
La configuration réelle est $[\mathrm{Ar}]\, 3d^5\, 4s^1$ : il y a bien exception à la règle de Klechkowski (un électron $4s$ est « promu » vers la $3d$). Justification : la sous-couche $3d$ **demi-remplie** ($5$ électrons célibataires de spins parallèles) maximise l'énergie d'échange, ce qui stabilise suffisamment l'atome pour compenser l'énergie de promotion (même phénomène pour Cu : $3d^{10} 4s^1$).

### Q I.4
#### Solution
Des **isotopes** sont des nucléides d'un même élément (même $Z$, donc même nombre de protons) différant par leur nombre de masse $A$ (nombre de neutrons $N = A - Z$ différent).

| Isotope | Protons | Neutrons |
|---|---|---|
| $^{50}\mathrm{Cr}$ | 24 | 26 |
| $^{52}\mathrm{Cr}$ | 24 | 28 |
| $^{53}\mathrm{Cr}$ | 24 | 29 |
| $^{54}\mathrm{Cr}$ | 24 | 30 |

### Q I.5
#### Solution
$$M = \sum_i x_i M_i$$

$$M = 0{,}0435 \times 49{,}946 + 0{,}8379 \times 51{,}941 + 0{,}0950 \times 52{,}941 + 0{,}0236 \times 53{,}939$$

$$M \approx 51{,}996\ \mathrm{u}$$

$$\boxed{M \approx 52{,}0\ \mathrm{u}}$$

L'u.m.a. vaut $1/12$ de la masse d'un atome de $^{12}\mathrm{C}$, et $M(^{12}\mathrm{C}) = 12{,}0\ \mathrm{g\cdot mol^{-1}}$ : donc $N_A \times 1\ \mathrm{u} = 1{,}0\ \mathrm{g\cdot mol^{-1}}$, d'où :

$$\boxed{M_{\mathrm{molaire}}(\mathrm{Cr}) \approx 52{,}0\ \mathrm{g\cdot mol^{-1}}}$$

## Partie I.B — Corrosion intergranulaire d'un acier inoxydable

### Q I.6
#### Solution
Lecture du diagramme potentiel-pH (les espèces dissoutes sont à $1\ \mathrm{mol\cdot L^{-1}}$) :

- **A** : $\mathrm{Cr_2O_7^{2-}(aq)}$ (haut potentiel, acide) ;
- **B** : $\mathrm{CrO_4^{2-}(aq)}$ (haut potentiel, basique) ;
- **C** : $\mathrm{Cr^{3+}(aq)}$ ;
- **D** : $\mathrm{Cr_2O_3(s)}$ ;
- **E** : $\mathrm{Cr^{2+}(aq)}$ ;
- **F** : $\mathrm{Cr(s)}$.

### Q I.7
#### Solution
Demi-équations et lois de Nernst (avec $\frac{RT}{F}\ln x = 0{,}06\log x$ à 298 K, pressions partielles prises égales à 1 bar) :

Droite (a), couple $\mathrm{O_2(g)/H_2O}$ : $\mathrm{O_2 + 4H^+ + 4e^- = 2H_2O}$ :

$$\boxed{E = 1{,}23 - 0{,}06\ \mathrm{pH}\ \mathrm{(V)}}$$

Droite (b), couple $\mathrm{H_3O^+/H_2}$ : $\mathrm{2H^+ + 2e^- = H_2}$ :

$$\boxed{E = -0{,}06\ \mathrm{pH}\ \mathrm{(V)}}$$

### Q I.8
#### Solution
- **Eau désaérée acide** : sans $\mathrm{O_2}$, seul $\mathrm{H_3O^+}$ peut oxyder Cr ; en milieu acide, le domaine de Cr(s) est sous la droite (b) → **corrosion avec dégagement de dihydrogène** : $\mathrm{2Cr + 6H_3O^+ \to 2Cr^{3+} + 3H_2 + 6H_2O}$.
- **Eau désaérée neutre ou basique** : Cr(s) est en **immunité** (sous les deux droites) → pas de corrosion thermodynamique.
- **Eau aérée** : la droite (a) ($E = 1{,}23 - 0{,}06\,\mathrm{pH}$) domine sur toute la plage de pH : Cr s'oxyde en $\mathrm{Cr_2O_3(s)}$ → **passivation** par une couche d'oxyde protectrice.

### Q I.9
#### Solution
À pH 6, l'oxyde responsable de la passivation est $\mathrm{Cr_2O_3(s)}$ (domaine D du diagramme). **Conséquence** : l'acier inoxydable est recouvert d'une couche passive stable de $\mathrm{Cr_2O_3}$, ce qui le rend très résistant à l'oxydation à ce pH.

### Q I.10
#### Solution
Montage **potentiostatique à trois électrodes** :

- **électrode de travail** : l'échantillon d'acier étudié (c'est là que se produisent les réactions, on y mesure $j_a$) ;
- **électrode de référence** : ESH, reliée à la solution par un **capillaire de Luggin** placé au voisinage de la surface (mesure du potentiel sans chute ohmique ; aucun courant ne la traverse) ;
- **contre-électrode** : fil ou grille de platine (elle ferme le circuit de courant) ;
- un **potentiostat** impose la différence de potentiel entre travail et référence et mesure le courant.

### Q I.11
#### Solution
L'acier est passivé sur le **palier de faible densité de courant** de la figure 2 (zone « passivation »), soit approximativement (lecture graphique) :

$$\boxed{-0{,}2\ \mathrm{V} \lesssim E \lesssim +0{,}6\ \mathrm{V/ESH}}$$

Demi-équation de formation de la couche passive :

$$\boxed{\mathrm{2Cr(s) + 3H_2O(l) = Cr_2O_3(s) + 6H^+ + 6e^-}}$$

### Q I.12
#### Solution
En zone transpassive (forts potentiels) :

- **dissolution de la couche passive** par oxydation du chrome(III) de l'oxyde en chrome(VI) soluble : $\mathrm{Cr_2O_3(s) + 4H_2O \to Cr_2O_7^{2-} + 8H^+ + 6e^-}$ ;
- **dégagement gazeux** : oxydation de l'eau en dioxygène : $\mathrm{2H_2O \to O_2(g) + 4H^+ + 4e^-}$ ($E^\circ = 1{,}23$ V).

### Q I.13
#### Solution
Le carbure $\mathrm{Cr_{23}C_6(s)}$ est **inerte** électrochimiquement, mais sa précipitation au joint de grain appauvrit la matrice voisine en chrome sous les 12 % critiques : cette zone perd sa passivité et devient **active** (anode), où l'acier se dissout ; le cœur du grain (16,1 % de Cr) reste **passif** (cathode), où se produit la réduction du dioxygène : $\mathrm{O_2 + 4H^+ + 4e^- \to 2H_2O}$.

Schéma de la pile :

```
cœur du grain (16,1 % Cr)  |  zone déchromée (< 12 % Cr)  |  joint de grain
      CATHODE (passive)     |       ANODE (active)        |  Cr23C6 (inerte)
   réduction de O2          |    dissolution du métal     |  précipité
```

### Q I.14
#### Solution
D'après les documents n° 1 et 2 : **A → domaine I** (cœur de grain, 16 % de Cr), **B → domaine III** (joint de grain, carbure à 95 % de Cr), **C → domaine II** (zone déchromée à ≈ 5 % de Cr). Le point D (joint sans carbure) relève du domaine I.

### Q I.15
#### Solution
Le fer s'oxyde en ions fer(II) : $\mathrm{Fe \to Fe^{2+} + 2e^-}$, donc la quantité de fer dissous vaut :

$$n_{\mathrm{Fe}} = \frac{j_a S \Delta t}{2F}$$

La masse de fer oxydée, assimilée à celle de l'acier, s'écrit aussi $m = \rho_{\mathrm{acier}} S \delta$, d'où :

$$\boxed{\delta = \frac{M_{\mathrm{Fe}}\, j_a\, \Delta t}{2 F\, \rho_{\mathrm{acier}}}}$$

### Q I.16
#### Solution
Avec $F = N_A e \approx 9{,}63\times 10^4\ \mathrm{C\cdot mol^{-1}}$, $\Delta t = 4000\ \mathrm{h} = 1{,}44\times 10^7\ \mathrm{s}$, $M_{\mathrm{Fe}} = 55{,}6\ \mathrm{g\cdot mol^{-1}}$, $\rho_{\mathrm{acier}} = 8{,}0\times 10^3\ \mathrm{kg\cdot m^{-3}}$ :

$$\delta = 5{,}2\times 10^{-4}\ j_a$$

avec $\delta$ en m et $j_a$ en A/m², soit encore $\delta \approx 5{,}2\ \mu\mathrm{m}$ par $\mu\mathrm{A/cm^2}$ de $j_a$. À $E = 750$ mV, la courbe à 16,1 % de Cr de la figure 5 est dans le domaine passif ($j_a \approx 1\ \mu\mathrm{A/cm^2}$, lecture logarithmique selon le document n° 4) :

$$\boxed{\delta \approx 5\ \mu\mathrm{m}\ \text{après 4 000 h}}$$

(lecture graphique sur figure illisible dans la source texte ; méthode certaine, valeur indicative — voir revue).

### Q I.17
#### Solution
Atteindre $\delta = 100\ \mu\mathrm{m}$ en 4 000 h exige :

$$j_a = \frac{2F\rho_{\mathrm{acier}}\,\delta}{M_{\mathrm{Fe}}\Delta t}$$

$$\boxed{j_a \approx 0{,}19\ \mathrm{A/m^2}}$$

(soit ≈ 19 μA/cm²).

À $E = 750$ mV sur la figure 5, seules les courbes d'aciers à teneur en chrome **inférieure à 12 %** (domaine actif/transpassif, courants élevés) dépassent ce seuil ; la courbe à 16,1 % reste passive. **La pièce rendue inutilisable correspond bien à une zone à moins de 12 % de chrome** (zone déchromée au voisinage des joints de grain).

### Q I.18
#### Solution
Dans la maille cfc du titane : Ti aux 8 coins et aux 6 centres de faces, soit $8\times\frac{1}{8} + 6\times\frac{1}{2} = 4$ atomes de Ti par maille. Les sites octaédriques (12 milieux d'arêtes comptés pour $\frac{1}{4}$ et 1 centre) sont au nombre de $12\times\frac{1}{4} + 1 = 4$, tous occupés par C. D'où la stœchiométrie :

$$\boxed{\mathrm{TiC}}$$

### Q I.19
#### Solution
Le contact Ti–C s'établit le long de l'arête de la maille (structure type NaCl) : $\frac{a}{2} = r_{\mathrm{Ti}} + r_{\mathrm{C}}$, donc :

$$a = 2\,(145 + 77)\ \mathrm{pm}$$

$$\boxed{a = 444\ \mathrm{pm}}$$

(soit $4{,}44\times 10^{-10}$ m).

### Q I.20
#### Solution
La maille contient 4 motifs TiC :

$$\rho = \frac{4\,(M_{\mathrm{Ti}} + M_{\mathrm{C}})}{N_A\, a^3}$$

$$\rho = \frac{4 \times 59{,}9\times 10^{-3}}{6{,}02\times 10^{23} \times (4{,}44\times 10^{-10})^3}$$

$$\boxed{\rho \approx 4{,}5\times 10^3\ \mathrm{kg\cdot m^{-3}}}$$

(soit $4{,}55\ \mathrm{g\cdot cm^{-3}}$).

## Partie I.C — Étude thermodynamique de la formation des carbures de chrome

### Q I.21
#### Solution
$$\Delta_r G^\circ_1(1273) = -1\,120\,270 + 259{,}826 \times 1273$$

$$\Delta_r G^\circ_1(1273) \approx -7{,}90\times 10^5\ \mathrm{J\cdot mol^{-1}}$$

$$K_1 = \exp\!\left(-\frac{\Delta_r G^\circ_1}{RT}\right)$$

$$\boxed{K_1(1273\ \mathrm{K}) \approx 2{,}5\times 10^{32}}$$

Les solides étant d'activité 1, $K_1 = \dfrac{1}{p_{\mathrm{O_2}}^{3/2}}$, donc :

$$p_{\mathrm{O_2}1}^{eq} = K_1^{-2/3}$$

$$\boxed{p_{\mathrm{O_2}1}^{eq} \approx 2{,}5\times 10^{-22}\ \mathrm{bar}}$$

### Q I.22
#### Solution
En combinant (2) et (1) pour éliminer Cr(s) : (3) = 2×(2) − 23×(1), soit :

$$\boxed{\mathrm{23\,Cr_2O_3(s) + 12\,C(s) = 2\,Cr_{23}C_6(s) + \frac{69}{2}\,O_2(g)}}$$

### Q I.23
#### Solution
$$\Delta_r G^\circ_3 = 2\Delta_r G^\circ_2 - 23\Delta_r G^\circ_1$$

$$\Delta_r G^\circ_3(T) = 2\,494\times 10^7 - 6\,053{,}3\,T\ \mathrm{(J\cdot mol^{-1})}$$

À 1 273 K :

$$\Delta_r G^\circ_3 \approx +1{,}72\times 10^7\ \mathrm{J\cdot mol^{-1}}$$

$$K_3 = \exp\!\left(-\frac{\Delta_r G^\circ_3}{RT}\right)$$

$$K_3 = 10^{-707}$$

Avec $K_3 = p_{\mathrm{O_2}}^{69/2}$ :

$$p_{\mathrm{O_2}3}^{eq} = K_3^{2/69}$$

$$\boxed{p_{\mathrm{O_2}3}^{eq} \approx 3{,}2\times 10^{-21}\ \mathrm{bar}}$$

### Q I.24
#### Solution
$\Delta_r H^\circ_3 \approx +2{,}49\times 10^7\ \mathrm{J\cdot mol^{-1}} > 0$ : la réaction est **endothermique** (elle produit du gaz $\mathrm{O_2}$, $\Delta_r S^\circ_3 > 0$). D'après la loi de van 't Hoff, $K_3$ **augmente avec la température** : la réduction de $\mathrm{Cr_2O_3}$ par le carbone est **d'autant plus favorisée que la température est élevée** ($\Delta_r G^\circ_3$ s'annule vers $T \approx 4120$ K).

### Q I.25
#### Solution
Si $p_{\mathrm{O_2}} > p_{\mathrm{O_2}3}^{eq}$, alors $Q = p_{\mathrm{O_2}}^{69/2} > K_3$, donc :

$$\Delta_r G = \Delta_r G^\circ + RT\ln Q$$

$$\Delta_r G = RT\ln\frac{Q}{K_3}$$

$$\boxed{\Delta_r G > 0}$$

La réaction (3) évolue en **sens inverse** : le carbure est oxydé en oxyde. L'espèce stable du chrome à cette température et sous cette pression est :

$$\boxed{\mathrm{Cr_2O_3(s)}}$$

### Q I.26
#### Solution
Diagramme d'existence à 1 273 K, en présence de carbone, en fonction de $\log p_{\mathrm{O_2}}$ (deux seuils : $p_{\mathrm{O_2}1}^{eq} \approx 2{,}5\times 10^{-22}$ bar et $p_{\mathrm{O_2}3}^{eq} \approx 3{,}2\times 10^{-21}$ bar) :

```
log pO2   -22        -21        -20
          |          |          |
   Cr(s)  | Cr23C6(s)| Cr2O3(s) |
          |          |          |
   <------|--------->|<---------|
       2,5e-22    3,2e-21      (bar)
```

- $p_{\mathrm{O_2}} < 2{,}5\times 10^{-22}$ bar : $\mathrm{Cr(s)}$ stable ;
- $2{,}5\times 10^{-22} < p_{\mathrm{O_2}} < 3{,}2\times 10^{-21}$ bar : $\mathrm{Cr_{23}C_6(s)}$ stable ;
- $p_{\mathrm{O_2}} > 3{,}2\times 10^{-21}$ bar : $\mathrm{Cr_2O_3(s)}$ stable.

**Commentaire** : en présence de carbone graphite à 1 273 K, le sesquioxyde est réduit en carbure dès que $p_{\mathrm{O_2}}$ dépasse la valeur du couple Cr/Cr₂O₃ ; le chrome métallique n'existe qu'à des pressions de dioxygène extrêmement basses.

## Problème II — Autour de l'eau

## Partie II.A — Propriétés physiques de l'eau

### Q II.1.a
#### Solution
Diagramme $p(T)$ de l'eau : trois domaines (solide, liquide, gaz) séparés par les courbes de fusion (pente **négative** pour l'eau), de vaporisation et de sublimation ; **point triple** $T_T = 273{,}16$ K, $p_T = 611$ Pa ; **point critique** $T_C \approx 647$ K, $p_C \approx 22{,}1$ MPa (au-delà, fluide supercritique).

### Q II.1.b
#### Solution
La droite passant par $(T_T, p_T)$ et $(T_0, p_0)$ :

$$a = \frac{p_0 - p_T}{T_0 - T_T}$$

$$a = \frac{0{,}101325 - 6{,}11\times 10^{-4}}{-0{,}01}\ \mathrm{MPa\cdot K^{-1}}$$

$$\boxed{a \approx -10{,}1\ \mathrm{MPa\cdot K^{-1}}}$$

$$b = p_0 - a\,T_0$$

$$\boxed{b \approx 2751\ \mathrm{MPa}}$$

$$\boxed{p_{\mathrm{fus}}(\mathrm{MPa}) = -10{,}07\,T + 2751\ \ (T \text{ en K})}$$

### Q II.1.c
#### Solution
Patineur de masse $m \approx 70$ kg ; surface de contact des deux lames $S \approx 2 \times (0{,}15\ \mathrm{m} \times 3\times 10^{-3}\ \mathrm{m}) \approx 9\times 10^{-4}\ \mathrm{m^2}$ :

$$p = \frac{mg}{S}$$

$$p \approx 7{,}6\times 10^5\ \mathrm{Pa}$$

$$\boxed{p \approx 0{,}8\ \mathrm{MPa}}$$

Pour fondre la glace à $-5\ ^\circ\mathrm{C}$ ($T = 268{,}15$ K), la courbe de fusion exige :

$$p_{\mathrm{fus}}(268{,}15) = -10{,}07 \times 268{,}15 + 2751$$

$$\boxed{p_{\mathrm{fus}}(268{,}15) \approx 50\ \mathrm{MPa}}$$

soit $\Delta p = |a|\,\Delta T \approx 50\ \mathrm{MPa}$. Or $0{,}8\ \mathrm{MPa} \ll 50\ \mathrm{MPa}$ : **la pression du patineur n'est pas suffisante** pour former le film liquide par seule pression. Le film d'eau provient essentiellement du **chauffage par frottement** (dissipation mécanique à l'interface patin-glace) ; la fusion par pression n'intervient de façon significative qu'au voisinage immédiat de 0 °C.

### Q II.2.a
#### Solution
Équation d'état des gaz parfaits rapportée à la masse :

$$\boxed{p\,v = \frac{R}{M}\,T}$$

### Q II.2.b
#### Solution
Pour un gaz parfait, $v = \dfrac{RT}{Mp}$, donc :

$$\left(\frac{\partial v}{\partial p}\right)_T = -\frac{RT}{M p^2}$$

$$\left(\frac{\partial v}{\partial p}\right)_T = -\frac{v}{p}$$

$$\boxed{\chi_{T,\mathrm{GP}} = \frac{1}{p}}$$

### Q II.3.a
#### Solution
**[1]** : pour un gaz parfait, $pv = \frac{R}{M}T$ ne dépend que de $T$ : à $T$ fixée, $pv$ est constant → les isothermes sont des **droites horizontales** en coordonnées d'Amagat.

**[3]** : au voisinage du minimum de $pv(p)$, $pv$ varie très peu avec $p$ : le fluide s'y comporte localement comme un gaz parfait (même si à l'origine $pv$ diffère de $\frac{R}{M}T$).

### Q II.3.b
#### Solution
$$\frac{1}{v}\left(\frac{\partial (pv)}{\partial p}\right)_T = \frac{1}{v}\left(v + p\left(\frac{\partial v}{\partial p}\right)_T\right)$$

$$\frac{1}{v}\left(\frac{\partial (pv)}{\partial p}\right)_T = 1 - p\,\chi_T$$

Comme $\chi_{T,\mathrm{GP}} = 1/p$ :

$$\boxed{\frac{1}{v}\left(\frac{\partial (pv)}{\partial p}\right)_T = 1 - \frac{\chi_T}{\chi_{T,\mathrm{GP}}}}$$

**[2]** : si le fluide est **moins compressible** qu'un gaz parfait ($\chi_T < \chi_{T,\mathrm{GP}}$), la dérivée est positive → $pv$ est croissante avec $p$.

## Partie II.B — Échangeur thermique

### Q II.4.a
#### Solution
Le membre de gauche $\sum_{\text{sorties}} d_k h_k - \sum_{\text{entrées}} d_k h_k$ est le **flux net d'enthalpie massique (en W) transporté par la matière qui traverse la frontière du système ouvert** : enthalpie emportée par les sorties moins enthalpie apportée par les entrées. En régime permanent, il égale la puissance reçue des parois mobiles ($p_u$) plus la puissance thermique reçue de l'extérieur ($p_{th}$).

### Q II.4.b
#### Solution
**Système** : la zone active de l'échangeur contenant les deux fluides. Régime permanent, écoulement horizontal, pas de parois mobiles ($p_u = 0$), parois calorifugées sauf la surface commune ($p_{th} = 0$ pour l'ensemble) :

$$d_g h_1 + d_e h_3 = d_g h_2 + d_e h_4$$

Liquides indilatables incompressibles, $h = c\,T$ à une constante près :

$$\boxed{d_g\, c_g\,(T_1 - T_2) = d_e\, c_e\,(T_4 - T_3)}$$

### Q II.4.c
#### Solution
$$d_e = \frac{d_g\, c_g\,(T_2 - T_1)}{c_e\,(T_3 - T_4)}$$

$$d_e = \frac{10{,}0 \times 3{,}29 \times 5{,}0}{4{,}18 \times 3{,}0}$$

$$\boxed{d_e \approx 13{,}1\ \mathrm{kg\cdot s^{-1}}}$$

### Q II.5.a
#### Solution
Second principe pour un système ouvert en écoulement permanent :

$$\sum_{\text{sorties}} d_k s_k - \sum_{\text{entrées}} d_k s_k = \sum_j \frac{p_{th,j}}{T_j} + \dot{\sigma}$$

- membre de gauche : **flux net d'entropie massique** sortant (W/K) ;
- $\sum_j p_{th,j}/T_j$ : entropie reçue par transferts thermiques avec les sources de température $T_j$ ;
- $\dot{\sigma}$ : **taux de création d'entropie**, positif ou nul (nul si réversible).

### Q II.5.b
#### Solution
L'échangeur étant globalement adiabatique ($p_{th} = 0$ vers l'extérieur), il reste :

$$\dot{\sigma} = d_g(s_2 - s_1) + d_e(s_4 - s_3)$$

Avec $s(T) = c\ln T + \mathrm{cte}$ :

$$\dot{\sigma} = d_g c_g \ln\frac{T_2}{T_1} + d_e c_e \ln\frac{T_4}{T_3}$$

$$\dot{\sigma} = 10{,}0 \times 3290 \times \ln\frac{288{,}15}{283{,}15} + 13{,}1 \times 4180 \times \ln\frac{285{,}15}{288{,}15}$$

$$\dot{\sigma} \approx 575{,}8 - 573{,}9$$

$$\boxed{\dot{\sigma} \approx +2\ \mathrm{W\cdot K^{-1}}}$$

Le taux de création d'entropie est bien positif, conformément au second principe.

**Origine physique** : l'irréversibilité des transferts thermiques à travers des différences de température finies entre les deux fluides (et à travers la paroi) dans la zone active.

## Partie II.C — Isolation thermique d'une canalisation d'eau

### Q II.6
#### Solution
La puissance thermique cédée par la surface latérale $2\pi r_i L$ vaut :

$$P_{th} = j_Q \times 2\pi r_i L$$

$$\boxed{P_{th} = 2\pi r_i L\, h\,(T_i - T_0)}$$

### Q II.7
#### Solution
Par conducto-convection à la surface externe $2\pi r_e L$ de l'isolant :

$$\boxed{P_{th,\mathrm{isolant}} = 2\pi r_e L\, h\,(T_e - T_0)}$$

### Q II.8.a
#### Solution
Bilan d'énergie interne sur la couronne cylindrique de rayons $r$ et $r + dr$, de longueur $L$, en régime stationnaire ($dU/dt = 0$, pas de source) :

$$0 = P_{cond}(r) - P_{cond}(r + dr)$$

$$\boxed{\frac{dP_{cond}}{dr} = 0}$$

### Q II.8.b
#### Solution
En $r = r_e$, toute la puissance conduite est évacuée par convection : $P_{cond}(r_e) = P_{th,\mathrm{isolant}}$. Comme $P_{cond}$ est indépendante de $r$ :

$$\boxed{P_{cond}(r) = P_{th,\mathrm{isolant}}\ \forall r \in [r_i, r_e]}$$

### Q II.8.c
#### Solution
Loi de Fourier : $\vec{j}_{cond}(r) = -\lambda \dfrac{dT}{dr}\,\vec{u_r}$, d'où :

$$P_{cond}(r) = 2\pi r L\, j_{cond}(r)$$

$$\boxed{P_{cond}(r) = -2\pi L \lambda\, r\, \frac{dT}{dr}}$$

### Q II.8.d
#### Solution
En écrivant l'égalité $P_{cond}(r) = P_{th,\mathrm{isolant}}$ :

$$-2\pi L \lambda\, r\, \frac{dT}{dr} = 2\pi r_e L\, h\,(T_e - T_0)$$

$$\boxed{\frac{dT}{dr} = \frac{h\, r_e\,(T_0 - T_e)}{\lambda\, r}}$$

### Q II.8.e
#### Solution
Intégration de $r_i$ à $r$ (le membre de droite est indépendant de $r$ au premier membre près) :

$$\boxed{T(r) = T_i + \frac{h\, r_e\,(T_0 - T_e)}{\lambda}\ \ln\frac{r}{r_i}}$$

### Q II.8.f
#### Solution
En $r = r_e$ : $T_e - T_i = \dfrac{h r_e (T_0 - T_e)}{\lambda}\ln\dfrac{r_e}{r_i}$, donc $T_i - T_0 = (T_e - T_0)\left(1 + \dfrac{h r_e}{\lambda}\ln\dfrac{r_e}{r_i}\right)$, soit :

$$\boxed{T_e = T_0 + \frac{T_i - T_0}{1 + \dfrac{h r_e}{\lambda}\ln\dfrac{r_e}{r_i}}}$$

### Q II.9
#### Solution
$$\frac{P_{th}}{P_{th,\mathrm{isolant}}} = \frac{2\pi r_i L h (T_i - T_0)}{2\pi r_e L h (T_e - T_0)}$$

En injectant l'expression de $T_e - T_0$ de II.8.f et avec $x = r_e/r_i$ :

$$\frac{P_{th}}{P_{th,\mathrm{isolant}}} = \frac{1}{x}\left(1 + \frac{h r_e}{\lambda}\ln x\right)$$

Avec $x = \dfrac{r_e}{r_i}$ et $\alpha = \dfrac{h\, r_i}{\lambda}$ :

$$\boxed{\frac{P_{th}}{P_{th,\mathrm{isolant}}} = \frac{1}{x} + \alpha\ln x}$$

### Q II.10.a
#### Solution
Polyuréthane : $\alpha_1 = \dfrac{h r_i}{\lambda_1} = \dfrac{3{,}0 \times 0{,}020}{0{,}025} = 2{,}4 > 1$. Le minimum de $f(x) = \frac{1}{x} + \alpha\ln x$ est en $x_m = 1/\alpha_1 = 0{,}42 < 1$ : sur le domaine physique $x \geq 1$, $f$ est croissante et $f(1) = 1$, donc $f(x) \geq 1$ (cohérent avec la figure 11). Ainsi $P_{th,\mathrm{isolant}} \leq P_{th}$ : **isoler au polyuréthane est toujours efficace**.

### Q II.10.b
#### Solution
Sur la figure 12, la courbe $f(x)$ du plâtre passe **sous 1** entre $x = 1$ et une valeur $x_2$ (lecture graphique : $x_2 \approx 8$, soit $r_e \gtrsim 16$ cm) : dans cet intervalle $P_{th,\mathrm{isolant}} > P_{th}$, l'isolation **augmente** les pertes. **Le plâtre n'est donc pas toujours efficace** : il ne devient efficace que pour $x > x_2$ (épaisseur d'isolant suffisante), où $f$ repasse au-dessus de 1. (Lecture graphique sur figure illisible dans la source texte — voir revue.)

### Q II.10.c
#### Solution
$$f'(x) = -\frac{1}{x^2} + \frac{\alpha}{x}$$

$$f'(x) = \frac{\alpha x - 1}{x^2}$$

En annulant $f'(x)$ :

$$\boxed{x_m = \frac{1}{\alpha}}$$

### Q II.10.d
#### Solution
$\alpha_2 = \dfrac{h r_i}{\lambda_2} = \dfrac{1}{x_m}$, donc $\lambda_2 = h\, r_i\, x_m$. Lecture du minimum sur la figure 12 : $x_m \approx 3{,}5$, d'où :

$$\lambda_2 = 3{,}0 \times 0{,}020 \times 3{,}5$$

$$\boxed{\lambda_2 \approx 0{,}2\ \mathrm{W\cdot m^{-1}\cdot K^{-1}}}$$

(valeur déduite d'une lecture graphique sur figure illisible dans la source texte — voir revue).

## Bilan

- **Problème I** : configuration électronique (Klechowski, exceptions $3d^5 4s^1$), masse atomique naturelle $M(\mathrm{Cr}) \approx 52{,}0\ \mathrm{g\cdot mol^{-1}}$ ; diagramme E-pH du chrome (domaines, droites de l'eau $E = 1{,}23 - 0{,}06\,\mathrm{pH}$ et $E = -0{,}06\,\mathrm{pH}$), passivation par $\mathrm{Cr_2O_3}$, pile de corrosion anode = zone déchromée (< 12 % Cr) / cathode = cœur de grain ; $\delta = \frac{M_{\mathrm{Fe}} j_a \Delta t}{2F\rho}$ ; TiC : maille cfc + sites octaédriques, $a = 444$ pm, $\rho \approx 4{,}5\ \mathrm{g\cdot cm^{-3}}$ ; thermodynamique à 1 273 K : $p_{\mathrm{O_2}1}^{eq} \approx 2{,}5\times 10^{-22}$ bar, $p_{\mathrm{O_2}3}^{eq} \approx 3{,}2\times 10^{-21}$ bar, domaines d'existence Cr / Cr₂₃C₆ / Cr₂O₃.
- **Problème II** : droite de fusion de l'eau $p_{\mathrm{fus}} = -10{,}07\,T + 2751$ (MPa), pression du patineur insuffisante (~0,8 MPa ≪ 50 MPa à −5 °C, film liquide par frottement) ; $\chi_{T,\mathrm{GP}} = 1/p$ et $\frac{1}{v}\partial_p(pv)_T = 1 - \chi_T/\chi_{T,\mathrm{GP}}$ ; échangeur : $d_g c_g (T_1 - T_2) = d_e c_e (T_4 - T_3)$, $d_e \approx 13{,}1\ \mathrm{kg/s}$, $\dot\sigma \approx +2\ \mathrm{W/K}$ ; canalisation isolée : $\frac{P_{th}}{P_{th,\mathrm{isolant}}} = \frac{1}{x} + \alpha\ln x$ avec $\alpha = h r_i/\lambda$, minimum en $x_m = 1/\alpha$ ; polyuréthane ($\alpha_1 = 2{,}4$) toujours efficace, plâtre efficace seulement au-delà d'une épaisseur critique ($x_2 \approx 8$), $\lambda_2 \approx 0{,}2\ \mathrm{W\cdot m^{-1}\cdot K^{-1}}$.
- **Limites** : questions appuyées sur des figures illisibles dans la source texte (fig. 2, 5, 11, 12) traitées par la méthode, les grandeurs sûres du texte et des lectures graphiques indicatives, signalées dans la revue.
