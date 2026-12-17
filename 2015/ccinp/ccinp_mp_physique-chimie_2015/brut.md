# CCINP MP — Physique-chimie 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/69bd4da7790dc10bc5f769788fe7df1ce2f6da08#diff-9d81e5b5b5808c86b072727a45bf3f0c063a234283378e036f5548a2cf734143) |

## Présentation du sujet

Épreuve spécifique de Physique-Chimie du concours CCINP, filière MP, session 2015 (durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants** totalisant **51 questions** :

- **Problème I — Les aciers inoxydables et la corrosion** (Q I.1 à Q I.26) : structure électronique de l'atome de chrome et isotopie (I.A) ; diagramme potentiel-pH du chrome, passivation, corrosion intergranulaire et pile de corrosion, épaisseur de métal dissous, structure du carbure de titane (I.B) ; thermodynamique de la formation des carbures de chrome à 1 273 K (I.C).
- **Problème II — Autour de l'eau** (Q II.1.a à Q II.10.d) : diagramme de phase de l'eau et fusion sous pression (II.A) ; coordonnées d'Amagat et compressibilité (II.A) ; échangeur thermique, bilans d'enthalpie et d'entropie (II.B) ; isolation thermique d'une canalisation cylindrique, résistance thermique et rayon critique (II.C).

**Lectures graphiques** : les questions Q I.11, I.16, I.17, II.10.b et II.10.d s'appuient sur les figures 2, 5 et 12 du sujet ; les valeurs lues ont la précision d'une lecture sur graphe (échelle logarithmique pour la figure 5).

## Problème I — Les aciers inoxydables et la corrosion

## Partie I.A — Autour de l'élément chrome

### Q I.1
#### Solution
Les trois règles usuelles :

- **Principe de Pauli** : une orbitale atomique contient au plus 2 électrons, de spins opposés (une couche $n$ contient au plus $2n^2$ électrons) ;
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
Le domaine F de Cr(s) est entièrement situé **sous la droite (b)** : le chrome métallique et l'eau n'ont aucun domaine de stabilité commun, le chrome est donc oxydé par l'eau à tout pH (il n'y a pas d'immunité).

- **Eau désaérée** (seul oxydant : $\mathrm{H^+}$, droite (b)) : pour $\mathrm{pH} \lesssim 2{,}7$, la droite (b) traverse le domaine C : Cr est oxydé jusqu'à $\mathrm{Cr^{3+}}$ (en passant par $\mathrm{Cr^{2+}}$, dont le domaine E est lui aussi sous la droite (b)) avec dégagement de dihydrogène, $\mathrm{2Cr + 6H^+ \to 2Cr^{3+} + 3H_2}$ : **corrosion**. Pour $\mathrm{pH} \gtrsim 2{,}7$, la droite (b) traverse le domaine D : $\mathrm{2Cr + 3H_2O \to Cr_2O_3 + 3H_2}$, le métal se couvre d'oxyde : **passivation**.
- **Eau aérée** (oxydant : $\mathrm{O_2}$ dissous, droite (a)) : le chrome est a fortiori oxydé. Pour $\mathrm{pH} \lesssim 1{,}3$, la droite (a) est dans le domaine C : **corrosion** en $\mathrm{Cr^{3+}}$. Au-delà, la droite (a) passe dans les domaines A puis B : thermodynamiquement, l'oxydation peut se poursuivre jusqu'au chrome(VI) ($\mathrm{Cr_2O_7^{2-}}$, puis $\mathrm{CrO_4^{2-}}$ pour $\mathrm{pH} \gtrsim 7$). En pratique, pour $\mathrm{pH} \gtrsim 2{,}7$, il se forme d'abord la couche de $\mathrm{Cr_2O_3(s)}$, dont l'oxydation par le dioxygène est très lente (blocage cinétique) : le métal reste **passivé**.

### Q I.9
#### Solution
À pH 6, l'oxyde responsable de la passivation est $\mathrm{Cr_2O_3(s)}$ (domaine D du diagramme). **Conséquence** : l'acier inoxydable est recouvert d'une couche passive stable de $\mathrm{Cr_2O_3}$, ce qui le rend très résistant à l'oxydation à ce pH.

### Q I.10
#### Solution
Montage **potentiostatique à trois électrodes** :

- **électrode de travail** : l'échantillon d'acier étudié (c'est là que se produisent les réactions, on y mesure $j_a$) ;
- **électrode de référence** : électrode de potentiel fixe (en pratique au calomel saturé, les potentiels étant ensuite rapportés à l'ESH), placée près de l'électrode de travail ; un voltmètre mesure $E$ entre travail et référence, aucun courant ne la traverse ;
- **contre-électrode** : fil ou grille de platine (elle ferme le circuit de courant) ;
- un **potentiostat** impose la différence de potentiel entre travail et référence et mesure le courant.

Schéma :

```
   +------ générateur réglable ------(mA)------+
   |                                           |
   |        +---(V)---+                        |
   |        |         |                        |
  travail (acier)   référence        contre-électrode (Pt)
  ~~~~~~~~~~~~~~~~ solution acide ~~~~~~~~~~~~~~~~~
```

### Q I.11
#### Solution
L'acier est passivé sur le **palier de densité de courant quasi nulle** de la figure 2, entre le pic d'activité (corrosion, de −250 à 0 mV environ) et la remontée transpassive (au-delà de 1 100 mV environ), soit par lecture graphique :

$$\boxed{0\ \mathrm{V} \lesssim E \lesssim 1{,}1\ \mathrm{V/ESH}}$$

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

avec $\delta$ en m et $j_a$ en A/m², soit encore $\delta \approx 5{,}2\ \mu\mathrm{m}$ par $\mu\mathrm{A/cm^2}$ de $j_a$. À $E = 750$ mV, l'acier étudié est dans son domaine passif : sur la figure 5, sa courbe (tirets) se lit entre les graduations 0,1 et 1, soit $j_a \approx 0{,}4\ \mu\mathrm{A/cm^2}$ à un facteur 2 près (lecture logarithmique selon le document n° 4) :

$$\boxed{\delta \approx 2\ \mu\mathrm{m}\ \text{après 4 000 h}}$$

L'attaque reste de l'ordre du micromètre, très en dessous du seuil de 100 μm de la question suivante.

### Q I.17
#### Solution
Atteindre $\delta = 100\ \mu\mathrm{m}$ en 4 000 h exige :

$$j_a = \frac{2F\rho_{\mathrm{acier}}\,\delta}{M_{\mathrm{Fe}}\Delta t}$$

$$\boxed{j_a \approx 0{,}19\ \mathrm{A/m^2}}$$

(soit ≈ 19 μA/cm²).

À $E = 750$ mV sur la figure 5, cette densité de courant est celle de la courbe à **11,7 % de Cr** (≈ 20 μA/cm²) ; les courbes à 7,4 % et 3,5 % de Cr sont encore plus haut (quelques centaines de μA/cm²), alors que les aciers plus riches en chrome restent sous 1 μA/cm². **Une couche attaquée de l'ordre de 100 μm correspond donc bien à une teneur en chrome inférieure à 12 %** (zone déchromée au voisinage des joints de grain).

### Q I.18
#### Solution
Dans la maille cfc du titane : Ti aux 8 coins et aux 6 centres de faces, soit $8\times\frac{1}{8} + 6\times\frac{1}{2} = 4$ atomes de Ti par maille. Les sites octaédriques (12 milieux d'arêtes comptés pour $\frac{1}{4}$ et 1 centre) sont au nombre de $12\times\frac{1}{4} + 1 = 4$, tous occupés par C. D'où la stœchiométrie :

$$\boxed{\mathrm{TiC}}$$

### Q I.19
#### Solution
Le contact Ti–C s'établit le long de l'arête de la maille (structure type NaCl ; le carbone, plus gros que le site octaédrique d'un cfc compact de titane, de rayon $(\sqrt{2}-1)\,r_{\mathrm{Ti}} \approx 60$ pm, écarte les atomes de titane, qui ne sont plus tangents) : $\frac{a}{2} = r_{\mathrm{Ti}} + r_{\mathrm{C}}$, donc :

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

$$K_3 \approx 10^{-707{,}4}$$

Avec $K_3 = p_{\mathrm{O_2}}^{69/2}$ :

$$p_{\mathrm{O_2}3}^{eq} = K_3^{2/69}$$

$$\boxed{p_{\mathrm{O_2}3}^{eq} \approx 3{,}1\times 10^{-21}\ \mathrm{bar}}$$

(Avec l'écriture rapportée à une mole de carbure, $\frac{23}{2}\,\mathrm{Cr_2O_3} + 6\,\mathrm{C} = \mathrm{Cr_{23}C_6} + \frac{69}{4}\,\mathrm{O_2}$, $\Delta_r G^\circ_3$ est divisée par 2 et $K_3$ remplacée par sa racine carrée : la pression d'équilibre est la même.)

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
En présence de carbone graphite (activité 1), la réaction (2) ne met en jeu que des solides : $\Delta_r G_2 = \Delta_r G^\circ_2(1273) \approx -4{,}6\times 10^5\ \mathrm{J\cdot mol^{-1}} < 0$ quelle que soit $p_{\mathrm{O_2}}$. Le chrome métallique est donc totalement transformé en carbure : **Cr(s) n'a pas de domaine d'existence en présence de graphite**. Il ne reste que la frontière carbure/oxyde, $p_{\mathrm{O_2}3}^{eq} \approx 3{,}1\times 10^{-21}$ bar (Q I.25 : oxyde stable au-dessus, carbure au-dessous) :

```
pO2 (bar)      2,5e-22             3,1e-21
                  :                   |
     Cr23C6(s)    :    Cr23C6(s)      |     Cr2O3(s)
                  :                   |
   ---------------:-------------------|------------------>
     (seuil Cr/Cr2O3,               seuil (3)
      sans graphite)
```

- $p_{\mathrm{O_2}} < 3{,}1\times 10^{-21}$ bar : $\mathrm{Cr_{23}C_6(s)}$ stable ;
- $p_{\mathrm{O_2}} > 3{,}1\times 10^{-21}$ bar : $\mathrm{Cr_2O_3(s)}$ stable ;
- $\mathrm{Cr(s)}$ : jamais stable en présence de graphite. Le seuil $p_{\mathrm{O_2}1}^{eq} \approx 2{,}5\times 10^{-22}$ bar du couple $\mathrm{Cr_2O_3/Cr}$ tombe dans le domaine du carbure : il ne séparerait l'oxyde du métal qu'en l'absence de carbone.

**Commentaire** : en présence de carbone graphite à 1 273 K, on ne peut pas obtenir de chrome métallique à partir de $\mathrm{Cr_2O_3}$ : comme $p_{\mathrm{O_2}3}^{eq} > p_{\mathrm{O_2}1}^{eq}$, l'oxyde est réduit en carbure avant que sa réduction en métal ne devienne possible, et tout chrome formé serait carburé. C'est ce qui explique la précipitation de $\mathrm{Cr_{23}C_6}$ dans les aciers. Les pressions en jeu (de l'ordre de $10^{-21}$ bar) sont par ailleurs inaccessibles en pratique.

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

$$b = \frac{p_T\,T_0 - p_0\,T_T}{T_0 - T_T}$$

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

**[3]** : au voisinage du minimum de $pv(p)$, $pv$ varie très peu avec $p$ : le fluide s'y comporte localement comme un gaz parfait (même si $pv$ y diffère de $\frac{R}{M}T$) ; d'après II.3.b, la tangente horizontale donne d'ailleurs $\chi_T = \chi_{T,\mathrm{GP}}$ en ce point.

### Q II.3.b
#### Solution
$$\frac{1}{v}\left(\frac{\partial (pv)}{\partial p}\right)_T = \frac{1}{v}\left(v + p\left(\frac{\partial v}{\partial p}\right)_T\right)$$

$$\frac{1}{v}\left(\frac{\partial (pv)}{\partial p}\right)_T = 1 - p\,\chi_T$$

Comme $\chi_{T,\mathrm{GP}} = 1/p$ :

$$\boxed{\frac{1}{v}\left(\frac{\partial (pv)}{\partial p}\right)_T = 1 - \frac{\chi_T}{\chi_{T,\mathrm{GP}}}}$$

**[2]** : à très haute température, $pv$ croît avec $p$ : la dérivée est positive, donc $\chi_T < \chi_{T,\mathrm{GP}}$ ; le fluide est bien **moins compressible** qu'un gaz parfait.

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

$$\dot{\sigma} = 10{,}0 \times 3290 \times \ln\frac{288{,}15}{283{,}15} + 13{,}12 \times 4180 \times \ln\frac{285{,}15}{288{,}15}$$

$$\dot{\sigma} \approx 575{,}9 - 573{,}9$$

$$\boxed{\dot{\sigma} \approx +2\ \mathrm{W\cdot K^{-1}}}$$

Le taux de création d'entropie est bien positif, conformément au second principe. Le résultat est la différence de deux termes voisins : il faut garder $d_e = 13{,}12\ \mathrm{kg\cdot s^{-1}}$ sans l'arrondir davantage (avec 13,1 on trouverait 2,8).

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
Intégration de $r_i$ à $r$ (le préfacteur $\frac{h\, r_e\,(T_0 - T_e)}{\lambda}$ est constant) :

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
Sur la figure 12, la courbe $f(x)$ du plâtre passe **sous 1** entre $x = 1$ et une valeur $x_2$ (lecture graphique : $x_2 \approx 60$) : dans cet intervalle $P_{th,\mathrm{isolant}} > P_{th}$, l'isolation **augmente** les pertes. **Le plâtre n'est donc pas toujours efficace** : il ne devient efficace que pour $x > x_2$ (épaisseur d'isolant suffisante), où $f$ repasse au-dessus de 1, soit :

$$\boxed{r_e \gtrsim 60\, r_i \approx 1{,}2\ \mathrm{m}}$$

**Commentaire** : une telle épaisseur est irréaliste pour un tuyau de 2 cm de rayon. En pratique, entourer la canalisation de plâtre augmente les pertes (jusqu'à environ 70 % de plus près du minimum, où $f \approx 0{,}6$) : la surface d'échange avec l'air croît plus vite que la résistance de conduction.

### Q II.10.c
#### Solution
$$f'(x) = -\frac{1}{x^2} + \frac{\alpha}{x}$$

$$f'(x) = \frac{\alpha x - 1}{x^2}$$

En annulant $f'(x)$ :

$$\boxed{x_m = \frac{1}{\alpha}}$$

### Q II.10.d
#### Solution
$\alpha_2 = \dfrac{h r_i}{\lambda_2} = \dfrac{1}{x_m}$, donc $\lambda_2 = h\, r_i\, x_m$. Lecture du minimum sur l'encart de la figure 12 : $x_m \approx 4$, d'où :

$$\lambda_2 = 3{,}0 \times 0{,}020 \times 4$$

$$\boxed{\lambda_2 \approx 0{,}24\ \mathrm{W\cdot m^{-1}\cdot K^{-1}}}$$

(contrôle : avec $\alpha_2 = 0{,}25$, $f(x_m) = \alpha_2(1 - \ln\alpha_2) \approx 0{,}60$ et $f(x) = 1$ vers $x \approx 50$, en accord avec la figure à la précision de lecture).

## Bilan

- **Problème I** : configuration électronique (Klechkowski, exceptions $3d^5 4s^1$), masse atomique naturelle $M(\mathrm{Cr}) \approx 52{,}0\ \mathrm{g\cdot mol^{-1}}$ ; diagramme E-pH du chrome (domaines, droites de l'eau $E = 1{,}23 - 0{,}06\,\mathrm{pH}$ et $E = -0{,}06\,\mathrm{pH}$), passivation par $\mathrm{Cr_2O_3}$, pile de corrosion anode = zone déchromée (< 12 % Cr) / cathode = cœur de grain ; $\delta = \frac{M_{\mathrm{Fe}} j_a \Delta t}{2F\rho}$ ; TiC : maille cfc + sites octaédriques, $a = 444$ pm, $\rho \approx 4{,}5\ \mathrm{g\cdot cm^{-3}}$ ; thermodynamique à 1 273 K : $p_{\mathrm{O_2}1}^{eq} \approx 2{,}5\times 10^{-22}$ bar, $p_{\mathrm{O_2}3}^{eq} \approx 3{,}1\times 10^{-21}$ bar ; en présence de graphite, domaines d'existence Cr₂₃C₆ / Cr₂O₃ seulement (Cr jamais stable).
- **Problème II** : droite de fusion de l'eau $p_{\mathrm{fus}} = -10{,}07\,T + 2751$ (MPa), pression du patineur insuffisante (~0,8 MPa ≪ 50 MPa à −5 °C, film liquide par frottement) ; $\chi_{T,\mathrm{GP}} = 1/p$ et $\frac{1}{v}\partial_p(pv)_T = 1 - \chi_T/\chi_{T,\mathrm{GP}}$ ; échangeur : $d_g c_g (T_1 - T_2) = d_e c_e (T_4 - T_3)$, $d_e \approx 13{,}1\ \mathrm{kg/s}$, $\dot\sigma \approx +2\ \mathrm{W/K}$ ; canalisation isolée : $\frac{P_{th}}{P_{th,\mathrm{isolant}}} = \frac{1}{x} + \alpha\ln x$ avec $\alpha = h r_i/\lambda$, minimum en $x_m = 1/\alpha$ ; polyuréthane ($\alpha_1 = 2{,}4$) toujours efficace, plâtre efficace seulement au-delà de $x_2 \approx 60$ ($r_e \approx 1{,}2$ m, irréaliste), $\lambda_2 \approx 0{,}24\ \mathrm{W\cdot m^{-1}\cdot K^{-1}}$.
- **Lectures graphiques** : palier de passivation de 0 à 1,1 V/ESH environ (fig. 2) ; $j_a \approx 0{,}4\ \mu\mathrm{A/cm^2}$ à 750 mV pour l'acier étudié, soit $\delta \approx 2\ \mu\mathrm{m}$, et seuil de 19 μA/cm² atteint par la courbe à 11,7 % de Cr (fig. 5) ; $x_m \approx 4$ et $x_2 \approx 60$ (fig. 12).
