# ENS de Lyon PC — Physique-chimie 2014 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure cinq heures et autorise la calculatrice autonome. Les deux parties sont à rédiger sur des copies distinctes. La chimie étudie les propriétés électroniques, les spectres et la synthèse des polyaromatiques. La physique traite de la réponse linéaire d'un système, de la diffraction et des oscillations de charge dans un métal.

## Première partie — Chimie

## I — Structure électronique des composés polyaromatiques

## I.A — Diagramme énergétique et stabilité du benzène

### Q1

#### Solution

Les six carbones du benzène sont trigonaux et fournissent chacun un électron dans une orbitale $2p$ perpendiculaire au cycle. Le benzène possède **six électrons $\pi$**.

### Q2

#### Solution

**Michael Faraday isole le benzène en 1825** à partir d'un condensat de gaz d'éclairage. Son nom remonte au **benjoin**, par l'acide benzoïque. **Marcellin Berthelot** obtient le benzène en 1866 par cyclotrimérisation de l'acétylène. L'addition de trois alcynes ferme un cycle aromatique selon une cycloaddition formelle $[2+2+2]$.

$$
\boxed{3\,\mathrm{HC{\equiv}CH}\longrightarrow \mathrm{C_6H_6}}
$$

La formation du benzène est thermodynamiquement favorable. La barrière d'activation de la trimérisation sans catalyse rend cependant la réaction lente à température ambiante.

### Q3

#### Solution

On sépare les systèmes $\sigma$ et $\pi$. On développe les OM $\pi$ sur une orbitale $p$ par carbone. En Hückel simple, la base est supposée orthonormée.

Toutes les intégrales coulombiennes sur carbone sont prises égales à $\alpha$ et seuls les couplages entre carbones liés sont retenus, avec une valeur commune $\beta<0$. Pour le Hamiltonien effectif $\hat H$ et les OA $\phi_i$, ces paramètres sont définis par

$$
\alpha=\langle\phi_i|\hat H|\phi_i\rangle
$$

Pour deux carbones voisins,

$$
\beta=\langle\phi_i|\hat H|\phi_j\rangle
$$

La matrice est donc $\alpha I+\beta A$, où $A$ est la matrice d'adjacence du squelette conjugué. Pour chaque valeur propre $\lambda_k$ de $A$,

$$
\boxed{E_k=\alpha+\lambda_k\beta}
$$

### Q4

#### Solution

La méthode de Hückel étendue tient compte du recouvrement entre orbitales atomiques et de la géométrie moléculaire. Elle part des orbitales de valence et permet ici d'extraire les niveaux de caractère $\pi$. **La géométrie et les recouvrements sont utiles pour comparer des molécules de longueurs, de modes de fusion et de conformations différents**, notamment lorsque les cycles s'écartent de la coplanarité.

### Q5

#### Solution

On place six électrons, par énergie croissante. Le principe de Pauli autorise deux électrons de spins opposés par OM. La règle de Hund impose le remplissage simple des orbitales dégénérées avant l'appariement dans ce sous-ensemble. Le doublet d'OM à $-0{,}471$ u.a. est entièrement rempli.

| Énergie croissante (u.a.) | OM | Occupation |
| --- | --- | --- |
| −0,490 | 1 | ↑↓ |
| −0,471 | 2 et 3 | ↑↓ dans chacune |
| −0,304 | 4 et 5 | vides |
| −0,172 | 6 | vide |

**L'état fondamental est à couches fermées.**

### Q6

#### Solution

Pour les trois OM occupées de la table 1,

$$
E_\pi=2(\varepsilon_1+\varepsilon_2+\varepsilon_3)
$$

$$
\boxed{E_\pi(\text{benzène})=-2{,}864\ \mathrm{u.a.}}
$$

### Q7

#### Solution

La référence de Dewar définie en I.A est l'hex-1,3,5-triène $\mathrm{C_6H_8}$. Il possède six électrons $\pi$ répartis dans ses trois OM les plus basses. La chaîne garde sa conjugaison.

$$
E_{\pi,\text{réf}}=2(\varepsilon_1+\varepsilon_2+\varepsilon_3)_{\mathrm{C_6H_8}}
$$

$$
\boxed{E_{\pi,\text{réf}}=-2{,}846\ \mathrm{u.a.}}
$$

### Q8

#### Solution

En reprenant la convention du sujet,

$$
\Delta E_r=E_\pi(\text{benzène})-E_{\pi,\text{réf}}
$$

$$
\Delta E_r=-0{,}018\ \mathrm{u.a.}
$$

$$
\boxed{\Delta E_r\simeq-47\ \mathrm{kJ\,mol^{-1}}}
$$

Le cycle est stabilisé dans ce modèle par rapport au triène de référence.

## I.B — Comparaison de trois familles de composés aromatiques

### Q9

#### Solution

On note $uv$ l'arête de fusion et on repère les deux hexagones par les suites cycliques $(u,a,b,c,d,v)$ et $(u,e,f,g,h,v)$. Dans les trois formes de Kekulé, les doubles liaisons sont les suivantes. Toutes les autres liaisons C–C sont simples dans la forme considérée.

| Forme | Doubles liaisons |
| --- | --- |
| I | $uv$, $ab$, $cd$, $ef$, $gh$ |
| II | $ua$, $bc$, $dv$, $ef$, $gh$ |
| III | $ab$, $cd$, $ue$, $fg$, $hv$ |

Les quatre liaisons du pourtour communes à deux listes sont doubles dans deux formes sur trois. **Leur caractère double plus marqué explique qualitativement le groupe de liaisons courtes, vers $1{,}36\ \text{Å}$**, les autres étant de l'ordre de $1{,}42\ \text{Å}$.

### Q10

#### Solution

On compte 14 électrons $\pi$ pour chacun des deux premiers isomères et 22 pour les deux derniers. Chaque OM occupée intervient deux fois.

| Composé | Nombre d'OM occupées | $E_\pi$ (u.a.) |
| --- | ---: | ---: |
| Anthracène | 7 | −6,542 |
| Phénanthrène | 7 | −6,532 |
| Pentacène | 11 | −10,204 |
| Pentahélicène | 11 | −10,204 |

En prenant la différence acène moins hélicène,

$$
\Delta E_\pi(n)=E_\pi(\text{acène})-E_\pi(\text{hélicène})
$$

$$
\boxed{\Delta E_\pi(1)=-0{,}010\ \mathrm{u.a.}}
$$

$$
\boxed{\Delta E_\pi(3)\simeq 0\ \mathrm{u.a.}}
$$

Cette égalité s'entend à la précision du tableau.

Les membres de chaque paire sont des **isomères de constitution**, à fusion linéaire ou angulaire. Le modèle $\pi$ favorise l'anthracène d'environ $26\ \mathrm{kJ\,mol^{-1}}$ et ne distingue pas la paire à cinq cycles. Une comparaison des stabilités thermodynamiques demande l'énergie de la molécule entière et, à température donnée, la contribution entropique.

### Q11

#### Solution

Une **calorimétrie de combustion** mesure la variation d'énergie interne de combustion à volume constant. Pour des gaz supposés parfaits, on la convertit en enthalpie à l'aide de la variation du nombre de moles gazeuses par mole de réaction.

$$
\Delta_{\mathrm c}H^\circ\simeq\Delta_{\mathrm c}U^\circ+RT\,\Delta_{\mathrm c}\nu_{\mathrm{gaz}}
$$

On déduit ensuite l'enthalpie standard de formation par la loi de Hess avec les enthalpies de formation de $\mathrm{CO_2}$ et de $\mathrm{H_2O}$. Pour une combustion mesurée sur le solide, on ajoute l'enthalpie de sublimation à l'enthalpie de formation du solide pour obtenir la valeur en phase gaz.

La **capacité thermique molaire $c_p$** s'obtient par calorimétrie en mesurant la chaleur reçue par une quantité connue de gaz lorsqu'on augmente légèrement sa température à pression constante.

$$
c_p=\frac{1}{n}\left(\frac{\delta Q_p}{\mathrm dT}\right)
$$

### Q12

#### Solution

On prend systématiquement anthracène moins phénanthrène, en phase gaz à $298{,}15\ \mathrm K$. Les contributions des éléments de référence s'annulent dans la différence des enthalpies de formation.

$$
\Delta H^\circ=\Delta_f H^\circ(\text{anthracène})-\Delta_f H^\circ(\text{phénanthrène})
$$

$$
\boxed{\Delta H^\circ=+20{,}8\ \mathrm{kJ\,mol^{-1}}}
$$

$$
\Delta G^\circ=\Delta H^\circ-T\Delta S^\circ
$$

Les $c_p$ donnent la dérivée thermique de l'entropie standard. **La valeur de $\Delta S^\circ$ à $298{,}15\ \mathrm K$ manque, donc $\Delta G^\circ$ est indéterminée.**

Dans l'approximation d'une faible différence d'entropie, $\Delta G^\circ$ serait positive et de l'ordre de $21\ \mathrm{kJ\,mol^{-1}}$. L'enthalpie favorise le phénanthrène, alors que la somme des énergies $\pi$ de Q10 favorise l'anthracène. La dominance du terme enthalpique dans $\Delta G^\circ$ exige de justifier que $T|\Delta S^\circ|$ est petit devant $\Delta H^\circ$.

### Q13

#### Solution

Le phénanthrène possède une forme avec **un sextet aromatique dans chacun des deux cycles terminaux**. Les deux carbones restants du cycle central sont voisins et portent une liaison double. Dans l'anthracène ils sont en positions opposées du cycle central, ce qui empêche cette écriture. La règle de Clar favorise donc le phénanthrène, en accord avec l'ordre des enthalpies mesurées en Q12.

### Q14

#### Solution

Avec l'origine des énergies à séparation infinie, la courbe part de $+\infty$ lorsque $R\to0^+$ à cause de la répulsion de contact. Elle décroît, passe par **un minimum négatif** à distance finie, puis remonte vers zéro par valeurs négatives. À grande distance, l'interaction attractive tend vers zéro.

### Q15

#### Solution

Le **potentiel de Lennard-Jones 12–6** représente ces interactions non covalentes. Avec les conventions de la table 4, $A$ et $B$ sont positifs.

$$
\boxed{V_{AB}(R)=\frac{A}{R^{12}}-\frac{B}{R^6}}
$$

Le premier terme représente la répulsion de contact et le second l'attraction de dispersion.

### Q16

#### Solution

Dans l'approximation additive par paires, la somme porte sur un atome $i$ de la première molécule et un atome $j$ de la seconde, séparés de $R_{ij}$.

$$
\boxed{V_{1,2}=\sum_{i\in 1}\sum_{j\in 2}\left(\frac{A_{ij}}{R_{ij}^{12}}-\frac{B_{ij}}{R_{ij}^6}\right)}
$$

### Q17

#### Solution

Le minimum de $V$ correspond à l'annulation de sa dérivée.

$$
V'(R)=-\frac{12A}{R^{13}}+\frac{6B}{R^7}
$$

$$
R_{\min}=\left(\frac{2A}{B}\right)^{1/6}
$$

$$
\boxed{R_{\min,\mathrm{H\cdots H}}=2{,}00\ \text{Å}}
$$

$$
\boxed{R_{\min,\mathrm{C\cdots C}}=4{,}00\ \text{Å}}
$$

Ces distances non covalentes dépassent nettement les distances de liaison correspondantes. La liaison H–H mesure environ $0{,}74\ \text{Å}$ et la liaison C–C de l'ordre de $1{,}5\ \text{Å}$.

### Q18

#### Solution

On estime la distance dans la baie du phénanthrène avec trois hexagones réguliers. Si $a$ désigne le côté et $\ell$ la longueur C–H, les carbones en vis-à-vis sont distants de $2a$. La projection de chaque liaison C–H sur cette direction rapproche les H de $\ell/2$. Les deux projections perpendiculaires se compensent dans la différence des positions.

$$
R_{\mathrm{H\cdots H}}\simeq 2a-\ell
$$

Avec $a\simeq1{,}40\ \text{Å}$ et une longueur C–H usuelle de $1{,}10\ \text{Å}$, on obtient $R\simeq1{,}70\ \text{Å}$. En utilisant le potentiel de Q15 avec la table 4,

$$
\boxed{V_{\mathrm{H\cdots H}}(1{,}70\ \text{Å})\simeq +0{,}14\ \mathrm{kJ\,mol^{-1}}}
$$

Le calcul est sensible à la géométrie. Le signe devient attractif au-delà de $(A/B)^{1/6}\simeq1{,}78\ \text{Å}$ et le puits vaut seulement $0{,}084\ \mathrm{kJ\,mol^{-1}}$ en profondeur. **La géométrie idéale donne une faible répulsion et les données seules n'établissent pas une stabilisation réelle de cette paire.**

### Q19

#### Solution

Sur la figure 2, les deux C–H portées par les carbones étoilés des cycles terminaux pointent vers le même espace intérieur. Une géométrie plane place ces H en fort encombrement stérique. **Le pentahélicène se tord hors du plan**, avec les extrémités décalées selon la direction de l'axe hélicoïdal.

### Q20

#### Solution

À la distance mesurée $R=1{,}55\ \text{Å}$, on applique

$$
V_{\mathrm{H\cdots H}}(R)=\frac{A_{\mathrm{HH}}}{R^{12}}-\frac{B_{\mathrm{HH}}}{R^6}
$$

$$
\boxed{V_{\mathrm{H\cdots H}}(R)\simeq +1{,}0\ \mathrm{kJ\,mol^{-1}}}
$$

Le contact reste répulsif après déformation. Cette valeur est celle de la paire considérée dans le modèle et ne donne pas l'énergie totale de déformation.

### Q21

#### Solution

On représente les sept anneaux fusionnés successifs par leurs centres numérotés de 0 à 6 autour de l'axe. Dans une vue depuis l'extrémité $+z$, on projette les centres sur les sommets d'un hexagone et on augmente leur hauteur à chaque anneau. Pour **$P$**, le parcours de 0 vers 6 tourne dans le sens trigonométrique. Pour **$M$**, il tourne dans l'autre sens. Les anneaux 0 et 6 se superposent en projection dans ce schéma et sont à des hauteurs distinctes.

```text
P (vue depuis +z)          M (vue depuis +z)
       2   1                      4   5
     3       0/6                3       0/6
       4   5                      2   1
Les hauteurs augmentent de 0 vers 6 dans chaque vue.
```

Les deux hélices droite et gauche sont **énantiomères**. Le **dichroïsme circulaire électronique** les distingue par des signaux de signes opposés.

### Q22

#### Solution

Le recouvrement spatial de cycles aromatiques distants le long de la chaîne permet un **empilement $\pi$ intramoléculaire**. Les forces de dispersion en sont une composante attractive. La stabilisation nette dépend aussi de la répulsion de contact et de la déformation requise.

### Q23

#### Solution

On représente le polygone central par les sommets $A_i$ dans l'ordre cyclique. Le cycle benzénique associé au côté $A_iA_{i+1}$ a pour sommets successifs $(A_i,A_{i+1},B_{i+1},D_i,C_i,B_i)$. Le cycle voisin partage l'arête $A_{i+1}B_{i+1}$. Les sommets $C_i$ et $D_i$ portent chacun un H.

| $n$ | Structure | Centre | Géométrie |
| --- | --- | --- | --- |
| 3 | [5]circulène, corannulène $\mathrm{C_{20}H_{10}}$ | Pentagone entouré de cinq hexagones | Calotte incurvée |
| 4 | [6]circulène, coronène $\mathrm{C_{24}H_{12}}$ | Hexagone entouré de six hexagones | Plane |

### Q24

#### Solution

Une **cyclodéshydrogénation intramoléculaire** relie les deux carbones terminaux qui se font face, avec perte formelle de deux H.

$$
\text{hélicène}\longrightarrow\text{circulène}+\mathrm{H_2}
$$

La fermeture étend la conjugaison et supprime le contact entre les deux H terminaux, ce qui favorise a priori le produit, surtout s'il est plan. La courbure du [5]circulène et la rupture des liaisons C–H comptent dans le bilan. **Le signe de l'enthalpie libre de réaction dépend notamment de la structure et de l'accepteur d'hydrogène choisi.**

### Q25

#### Solution

Les **circulènes** offrent une surface $\pi$ étendue et, dans le cas du corannulène, une face concave propice à l'association. Un cation peut s'y fixer par **interaction cation–$\pi$**, avec une contribution électrostatique et une polarisation du nuage électronique.

## I.C — Stabilité au-delà de cinq cycles

### Q26

#### Solution

On désigne par HO l'orbitale occupée la plus haute et par BV la vacante la plus basse. Le diagramme se limite à ces deux niveaux.

| OM | $S_0$ | $S_1$ dans le modèle orbitalaire |
| --- | --- | --- |
| BV, niveau supérieur | vide | un électron |
| HO, niveau inférieur | ↑↓ | un électron |

**Une promotion HO $\to$ BV donne deux électrons non appariés dans des OM différentes, couplés en spin total nul pour $S_1$.**

### Q27

#### Solution

Les 22 électrons $\pi$ remplissent onze OM. La HO est l'OM 11 et la BV est l'OM 12. Dans l'approximation à un électron promu,

$$
\Delta E_{S_0\to S_1}\simeq\varepsilon_{12}-\varepsilon_{11}
$$

$$
\Delta E_{S_0\to S_1}\simeq 0{,}043\ \mathrm{u.a.}
$$

$$
\boxed{\Delta E_{S_0\to S_1}\simeq 1{,}17\ \mathrm{eV}}
$$

### Q28

#### Solution

On prend $S_0$ comme origine et on classe les excitations simples par écart $\varepsilon_{\mathrm{vac}}-\varepsilon_{\mathrm{occ}}$. Les trois plus petits écarts sont représentés par les trois étages au-dessus du fondamental.

| Niveau, du plus haut au plus bas | Promotion | Énergie relative (u.a.) | Énergie relative (eV) |
| --- | --- | ---: | ---: |
| $S_3$ | OM 9 $\to$ OM 12 | 0,073 | 1,99 |
| $S_2$ | OM 10 $\to$ OM 12 | 0,069 | 1,88 |
| $S_1$ | OM 11 $\to$ OM 12 | 0,043 | 1,17 |
| $S_0$ | occupations du fondamental | 0 | 0 |

La promotion 11 $\to$ 13 coûte $0{,}081$ u.a. et se trouve au-dessus de ces trois estimations. Le classement porte sur les écarts orbitalaires des excitations simples.

### Q29

#### Solution

Dans le cristal, la polarisation des voisins et le couplage entre excitations de molécules proches modifient l'énergie de l'excitation. L'excitation peut notamment se répartir sur plusieurs molécules, avec séparation des niveaux excitoniques et abaissement du bord d'absorption. **Le passage de $2{,}30$ à $1{,}83\ \mathrm{eV}$ indique que l'environnement stabilise l'excitation relativement au fondamental.**

### Q30

#### Solution

Avec un squelette conjugué plus long, les niveaux $\pi$ se resserrent autour des orbitales frontières et la promotion coûte moins d'énergie. **L'écart $S_0\to S_1$ tend à diminuer lorsque $n$ augmente.** Aux grandes tailles, un modèle de fondamental à couches fermées devient moins fiable.

### Q31

#### Solution

Dans une estimation à orbitales gelées, on enlève un électron de la HO pour ioniser et on en ajoute un dans la BV pour former l'anion.

$$
I_1\simeq-\varepsilon_{11}
$$

$$
\boxed{I_1\simeq11{,}35\ \mathrm{eV}}
$$

$$
A_e\simeq-\varepsilon_{12}
$$

$$
\boxed{A_e\simeq10{,}18\ \mathrm{eV}}
$$

Ces valeurs sont déduites directement de Hückel étendu et supposent le même ensemble d'orbitales avant et après le changement de charge.

### Q32

#### Solution

L'expérience compare des états à nombres d'électrons différents. La **relaxation électronique du cation** abaisse son énergie par rapport à la configuration à orbitales gelées. Il faut également tenir compte des limites quantitatives des énergies d'OM de Hückel étendu et de la corrélation électronique. Dans une mesure sur le solide, la polarisation du milieu stabilise en plus la charge créée et la référence au niveau du vide doit être précisée. Ces effets peuvent contribuer à l'écart entre $11{,}35$ et $4{,}85\ \mathrm{eV}$.

### Q33

#### Solution

Dans le sandwich de la figure 3, on suppose les deux squelettes superposés. Chacun des 22 carbones a un partenaire en vis-à-vis à $R=4\ \text{Å}$. On dénombre **22 paires**.

$$
V_{\mathrm{sandwich}}\simeq22\left(\frac{A_{\mathrm{CC}}}{R^{12}}-\frac{B_{\mathrm{CC}}}{R^6}\right)
$$

$$
\boxed{V_{\mathrm{sandwich}}\simeq-14\ \mathrm{kJ\,mol^{-1}}}
$$

La valeur est rapportée à une mole de dimères.

### Q34

#### Solution

On pose $\Delta_S=E(S_1)-E(S_0)$ et $\Delta_T=E(T_1)-E(S_0)$. Après absorption d'un photon, un singulet excité et une molécule au fondamental produisent deux molécules dans $T_1$. En négligeant les énergies de liaison du dimère,

$$
\Delta E_{\mathrm{fission}}=2\Delta_T-\Delta_S
$$

$$
\boxed{\Delta_S\gtrsim 2\Delta_T}
$$

C'est un critère énergétique pour une fission accessible. Les deux triplets peuvent être initialement couplés à un spin total nul, comme le singulet de départ.

### Q35

#### Solution

Le critère s'évalue avec les énergies expérimentales du cristal.

$$
\Delta E_{\mathrm{fission}}=2\Delta_T-\Delta_S
$$

$$
\boxed{\Delta E_{\mathrm{fission}}\simeq-0{,}11\ \mathrm{eV}}
$$

Avec $\Delta_T=0{,}86\ \mathrm{eV}$ et $\Delta_S=1{,}83\ \mathrm{eV}$, **la fission est énergétiquement favorable**.

### Q36

#### Solution

Il s'agit d'un **excimère**, formé par l'association d'une molécule excitée et d'une molécule identique dans l'état fondamental. Le glissement modifie les recouvrements entre OM $\pi$ des deux molécules. Le couplage des configurations excitées et une éventuelle contribution de transfert de charge peuvent abaisser l'énergie du dimère excité.

### Q37

#### Solution

On reprend la convention du diagramme de Q28 avec le niveau $2P(S_0)$ à zéro. Les niveaux connus dans l'approximation des énergies additives sont les suivants.

| État du dimère | Énergie relative (eV) |
| --- | ---: |
| $2P(S_0)$ | 0 |
| $P(S_1)+P(S_0)$ | 1,83 |
| $[P\cdots P]^*$ | $1{,}83-E_{\mathrm{stab}}$, avec $E_{\mathrm{stab}}>0$ |
| $2P(T_1)$ | 1,72 |

**L'excimère se place sous le singulet localisé.** Il se place au-dessus de la paire de triplets si la stabilisation est inférieure à $0{,}11\ \mathrm{eV}$. Sa position par rapport à la paire de triplets reste indéterminée sans énergie de liaison ou mesure supplémentaire.

## II — Signatures spectroscopiques du TIPS-pentacène

## II.A — Spectroscopie RMN

### Q38

#### Solution

On reprend les repères $C_i$ de la table 7. Les anneaux du pentacène, énumérés de gauche à droite dans l'ordre de parcours de chacun, sont

```text
1–3–8–7–5–2      1–4–9–10–6–2      9–11–13–14–12–10
13–15–17–18–16–14      17–19–21–22–20–18
```

Les sommets 11 et 12 de cette table, aux positions usuelles 6 et 13 du pentacène, portent chacun un substituant $\mathrm{{-}C{\equiv}C{-}Si[CH(CH_3)_2]_3}$ à la place du proton du pentacène. Les autres sites extérieurs portent les protons suivants.

| Groupe de déplacements (ppm) | Attribution proposée | Intégration |
| --- | --- | ---: |
| 9,10 à 9,34 | H des cycles voisins du cycle central, sur $C_4,C_6,C_{15},C_{16}$ | 4 |
| 7,96 à 7,98 | H des cycles terminaux proches des fusions, sur $C_3,C_5,C_{19},C_{20}$ | 4 |
| 7,05 à 7,42 | H les plus extérieurs, sur $C_7,C_8,C_{21},C_{22}$ | 4 |
| 1,36 à 1,60 | 6 H de méthine et 36 H de méthyle des deux groupes TIPS | 42 |

L'ordre des groupes aromatiques suit la tendance de la table 6. **Les intégrations rendent compte des 12 protons aromatiques et des 42 protons des isopropyles.** Les composantes d'un multiplet peuvent relever d'un même ensemble de protons équivalents.

### Q39

#### Solution

Le **[6]circulène** idéal possède douze protons périphériques équivalents par symétrie et donne un seul signal aromatique. Dans le **[6]hélicène** on compte seize protons. La symétrie d'ordre deux relie les deux moitiés de l'hélice et fournit huit paires de protons chimiquement équivalents. On attend donc jusqu'à huit ensembles aromatiques, souvent des multiplets qui peuvent se chevaucher. Les formes $P$ et $M$ ont le même spectre en milieu achiral.

### Q40

#### Solution

On regarde le cycle de façon que le champ appliqué $\vec B_0$ sorte de la page. Le courant induit produit un champ entrant au centre du cycle selon la loi de Lenz.

```text
Vue de face

Champ appliqué au centre       ⊙  vers l'observateur
Courant conventionnel        ↻  sens horaire
Mouvement des électrons π     ↺  sens antihoraire
Champ induit au centre        ⊗  vers l'arrière
```

À l'extérieur du cycle, les lignes de champ induit reviennent et renforcent localement le champ aux sites des H aromatiques, qui sont déblindés.

### Q41

#### Solution

Pour le pentacène, le déplacement diminue quand on s'éloigne du cycle central. Il passe de 9,57 ppm aux positions $\alpha$ à 7,67 ppm aux positions $\zeta$. Ces derniers sont proches du benzène à $7{,}71$ ppm. Les H centraux subissent un déblindage plus fort, cohérent avec la superposition des champs induits par les cycles fusionnés. Le courant de cycle et la position du proton dans le champ qu'il crée interviennent ensemble.

Pour l'anthracène, la position $\alpha$ est à 7,70 ppm. Les positions terminales $\gamma$ et $\delta$ sont davantage déblindées, à 8,18 et 8,38 ppm. **Des formes avec un sextet localisé dans un cycle terminal contribuent à la résonance, comme le permet la règle de Clar.** Les déplacements seuls ne quantifient pas les poids des formes mésomères et la règle n'autorise qu'un sextet indépendant à la fois.

## II.B — Interaction avec la lumière

### Q42

#### Solution

Le visible s'étend conventionnellement **d'environ $400$ à $780\ \mathrm{nm}$**, du violet au rouge.

### Q43

#### Solution

Le tableau donne 26 OM $\pi$, dont les 13 premières sont occupées dans le système conjugué du TIPS-pentacène. Dans le modèle des promotions simples, chaque paire occupée–vacante fournit une énergie candidate.

$$
\lambda_{i\to j}\simeq\frac{hc}{\varepsilon_j-\varepsilon_i}
$$

| Promotion | Écart (u.a.) | Longueur d'onde estimée (nm) |
| --- | ---: | ---: |
| 13 $\to$ 14 | 0,036 | 1 270 |
| 12 $\to$ 14 | 0,061 | 748 |
| 13 $\to$ 15 | 0,077 | 592 |

L'écart HO–BV tombe dans l'infrarouge avec ces données. En balayant les paires, une fenêtre instrumentale de 200 à 780 nm contient 135 promotions candidates, soit 80 écarts distincts à la précision du tableau. **Le nombre de bandes observables reste indéterminé.** Il faut les moments de transition pour écarter les transitions interdites et des informations sur les largeurs de bande pour juger de la résolution.

## III — Voie de synthèse des dérivés polyaromatiques

## III.A — Étape 1 (figure 4)

### Q44

#### Solution

Le NBS est un cycle à cinq sommets. En partant de l'azote, le parcours du cycle est $\mathrm{N(Br){-}C(=O){-}CH_2{-}CH_2{-}C(=O)}$, avec fermeture sur l'azote. N porte un doublet libre, chaque O en porte deux et Br en porte trois. Les charges formelles sont nulles.

Le NBS est une **source de brome pour la bromation radicalaire**. Il réagit notamment avec HBr formé au cours de la chaîne et renouvelle le dibrome.

$$
\mathrm{C_4H_4BrNO_2+HBr\longrightarrow C_4H_5NO_2+Br_2}
$$

### Q45

#### Solution

L'attaque benzylique par $\mathrm{Br^\bullet}$ arrache un H et forme **HBr et le radical $o$-méthylbenzyle**, stabilisé par conjugaison. Les deux méthyles sont équivalents au départ.

$$
o\text{-}\mathrm{C_6H_4(CH_3)_2}+\mathrm{Br^\bullet} \longrightarrow o\text{-}\mathrm{C_6H_4(CH_3)(CH_2^\bullet)}+\mathrm{HBr}
$$

Le radical benzylique prélève un Br sur $\mathrm{Br_2}$ et régénère $\mathrm{Br^\bullet}$. Une attaque radicalaire sur le système $\pi$ du noyau produirait formellement un radical cyclohexadiényle avec perte d'aromaticité. L'arrachement d'un H aromatique est aussi défavorisé par la force de la liaison C–H aromatique.

Après deux substitutions successives sur les chaînes latérales, on pourrait obtenir $o\text{-}\mathrm{C_6H_4(CH_2Br)_2}$ ou $o\text{-}\mathrm{C_6H_4(CH_3)(CHBr_2)}$. **La figure 4 identifie le produit final P1 comme $o\text{-}\mathrm{C_6H_4(CHBr_2)_2}$**, issu de quatre substitutions. Si le dibrome était l'unique réactif bromant, il en faudrait quatre équivalents dans le bilan usuel. Le NBS peut également fournir du brome.

### Q46

#### Solution

La bromation radicalaire est suffisamment sélective pour les positions benzyliques et produit des liaisons C–Br activables à l'étape suivante. **Le bromure est un bon groupe partant**, compatible avec une activation par $\mathrm{I^-}$. Le fluorure et le chlorure sont moins favorables pour ce départ. L'iodation radicalaire directe des C–H est peu favorable et les iodures benzyliques sont labiles.

## III.B — Étapes 2, 3 et 4 (figure 5)

### Q47

#### Solution

Le partenaire dessiné est le **7-tert-butoxynorbornadiène**, qui possède deux doubles liaisons. Par débromation de P1, on peut engendrer un $o$-quinodiméthane portant un Br sur chacune de ses extrémités méthyléniques. Il fournit un diène conjugué au moment du piégeage. Les deux doubles liaisons du norbornadiène subissent chacune une **cycloaddition de Diels–Alder $[4+2]$** avec un équivalent de ce diène. La cycloaddition restaure l'aromaticité du cycle du réactif dérivé de P1. La perte ultérieure de deux HBr sur chacun des flancs aromatise les deux cycles nouvellement formés.

Le squelette de **P2** est celui du pentacène avec les deux carbones centraux opposés saturés. Chacun porte H et est relié au même carbone pontant $\mathrm{CH(OC(CH_3)_3)}$. Les deux flancs de ce cycle central sont des motifs naphtaléniques. Le gain d'aromaticité favorise la cascade.

### Q48

#### Solution

L'iodure facilite la formation du diène transitoire. Il peut intervenir par échange nucléophile sur les bromures benzyliques et par débromation réductrice, l'iodure étant alors oxydé en $\mathrm{I_2}$. Un bilan formel de génération du diène est

$$
\mathrm{C_8H_6Br_4+2I^-\longrightarrow C_8H_6Br_2+2Br^-+I_2}
$$

Le chauffage accélère la génération puis le piégeage du diène et les éliminations d'aromatisation.

### Q49

#### Solution

Le **DMF est un solvant polaire aprotique**. Il permet la présence du sel et des réactifs organiques en solution, solvate le cation et laisse l'iodure suffisamment nucléophile. Son point d'ébullition est supérieur à $65\,^\circ\mathrm C$.

### Q50

#### Solution

Un acte élémentaire est une transformation microscopique en une seule étape, à travers un état de transition, sans intermédiaire réactionnel. **La conversion P1 $\to$ P2 est une suite d'actes élémentaires.** Elle comprend au moins la génération du diène, les deux cycloadditions et les déshydrohalogénations. Chacune des cycloadditions peut être concertée.

### Q51

#### Solution

Le groupe tert-butyle **protège l'alcool du pont sous forme d'éther** pendant l'étape précédente. En milieu acide, la rupture de la liaison O–tert-butyle est facilitée par la formation d'un carbocation tertiaire, qui peut évoluer en alcène.

### Q52

#### Solution

P3 conserve le squelette ponté de P2 et le carbone du pont porte désormais **$\mathrm{CH(OH)}$**. La transformation est une **déprotection acide de l'éther tert-butylique**, conduisant à l'alcool secondaire ponté.

### Q53

#### Solution

Le THF est un **cosolvant organique miscible à l'eau**. Il aide à solubiliser le précurseur polyaromatique dans le milieu contenant l'acide sulfurique aqueux et facilite le contact entre le substrat et l'acide.

### Q54

#### Solution

On note $\mathrm{R_2CH}$ le carbone pontant lié aux deux flancs du squelette. L'oxygène de P2 est protoné sur un doublet.

$$
\mathrm{R_2CH{-}O{-}C(CH_3)_3+H^+ \longrightarrow R_2CH{-}O^+(H){-}C(CH_3)_3}
$$

La liaison O–tert-butyle se rompt hétérolytiquement et le doublet retourne sur O.

$$
\mathrm{R_2CH{-}O^+(H){-}C(CH_3)_3 \longrightarrow R_2CH{-}OH+C^+(CH_3)_3}
$$

On obtient **P3, alcool ponté**, et le carbocation tert-butyle. Celui-ci peut capter l'eau, puis se déprotoner en tert-butanol. Il peut également se déprotoner en 2-méthylpropène.

### Q55

#### Solution

Une formule de Lewis sans charge formelle est **$\mathrm{O{=}S(=O){=}O}$**, avec deux doublets libres sur chaque O et aucun sur le soufre, à valence étendue dans cette représentation. Les trois liaisons S–O sont équivalentes et la molécule est trigonale plane. On peut aussi écrire des formes de résonance polarisées.

### Q56

#### Solution

L'azote de la pyridine donne son doublet au soufre électrophile. L'adduit s'écrit $\mathrm{C_5H_5N{\to}SO_3}$. Une représentation formelle comporte $\mathrm{N^+}$, deux liaisons $\mathrm{S{=}O}$ et une liaison $\mathrm{S{-}O^-}$. C'est une **réaction acide–base de Lewis**.

La suite cohérente avec la libération du pentacène est l'oxydation formelle du pont $\mathrm{CH(OH)}$ de P3 en pont **$\mathrm{C(=O)}$**, qui donne la cétone pontée P4. Le schéma abrégé ne précise ni un système oxydant complet ni les intermédiaires de cette oxydation.

### Q57

#### Solution

La cétone pontée P4 perd le carbone et l'oxygène de son pont sous forme de monoxyde de carbone. Les deux anciennes têtes de pont redeviennent des carbones trigonaux du pentacène.

$$
\boxed{\mathrm{C_{23}H_{14}O\longrightarrow C_{22}H_{14}+CO}}
$$

### Q58

#### Solution

On chauffe **sous atmosphère inerte et à l'abri de la lumière** pour préserver le pentacène formé. Le dégagement de CO impose de travailler sous hotte avec une évacuation adaptée.

### Q59

#### Solution

Le chauffage permet de franchir la barrière d'activation de l'**extrusion du CO**, avec rupture des deux liaisons C–C du pont et réorganisation du système $\pi$. La restauration du cycle aromatique central et le dégagement de CO favorisent les produits.

### Q60

#### Solution

On peut suivre **en IR la disparition de la bande d'élongation du carbonyle de P4**. En UV-visible, l'apparition des bandes caractéristiques du pentacène fournit un suivi de la formation du produit.

## III.C — Interprétation du rendement et existence de réactions concurrentes

### Q61

#### Solution

Après excitation d'un pentacène par absorption d'un photon, il peut s'associer à un pentacène au fondamental par **photocycloaddition formelle $[4+4]$** de deux fragments conjugués, un sur chaque cycle médian.

### Q62

#### Solution

Dans chaque pentacène, les sites opposés du cycle central sont $C_{11}$ et $C_{12}$. Dans la HO, OM 11, les modules des coefficients sur ces sites sont $0{,}37$. Dans la BV, OM 12, ils valent $0{,}38$. Ce sont les maxima des colonnes correspondantes, ce qui rend ces sites favorables à l'interaction des orbitales frontières.

**Le photodimère comporte deux nouvelles liaisons simples $C_{11}{-}C'_{11}$ et $C_{12}{-}C'_{12}$.** La permutation des deux sites sur un partenaire équivalent donne la même connectivité à renumérotation près. Les quatre carbones impliqués deviennent tétraédriques et portent chacun leur H. Chaque molécule conserve ses deux flancs naphtaléniques.

### Q63

#### Solution

**Le dimère peut redonner deux pentacènes par rétrocycloaddition thermique.** La rupture des deux liaisons intermoléculaires rétablit la conjugaison des deux cycles centraux, à l'origine du changement de couleur. On restitue les monomères en chauffant dans des conditions où ils restent stables.

### Q64

#### Solution

Le dioxygène s'ajoute sur les mêmes positions centrales $C_{11}$ et $C_{12}$, qui portent de forts coefficients d'orbitales frontières. Le produit d'addition est **l'endoperoxyde central $\mathrm{C_{22}H_{14}O_2}$**, avec un pont $\mathrm{C_{11}{-}O{-}O{-}C_{12}}$. Les deux carbones pontés deviennent tétraédriques.

### Q65

#### Solution

On travaille **à l'abri de la lumière, en atmosphère inerte et avec des solvants dégazés**, pour empêcher l'oxydation et limiter la photodimérisation.

### Q66

#### Solution

Une voie plausible met en jeu du **dioxygène singulet** formé sous irradiation, par sensibilisation à partir d'un état excité suffisamment énergétique. Le dioxygène activé joue le rôle de diénophile dans une cycloaddition $[4+2]$. Le diène est un motif de résonance du cycle central, par exemple $C_{11}{=}C_9{-}C_{10}{=}C_{12}$.

Le réarrangement des électrons $\pi$ forme simultanément une liaison de chacun des carbones extrêmes à un O et une double liaison entre les deux carbones internes du diène. La liaison O–O est conservée, ce qui donne le pont peroxyde de Q64. L'énoncé ne permet pas d'identifier la voie photochimique initiale d'activation de $\mathrm{O_2}$.

## Seconde partie — Physique

## I — Caractérisation d'un système linéaire ou d'un signal — Transformée de Fourier

## I.A — Influence d'un système sur une excitation

### Q1

#### Solution

**Modèle électrique.** On applique la tension $e$ aux bornes d'un circuit $RC$ série et on mesure $s$ aux bornes du condensateur. La loi de maille et la loi du condensateur donnent

$$
RC\,\dot s+s=e
$$

La constante de temps est $\tau=RC$.

**Modèle mécanique.** Une masse $m$ se déplace horizontalement sans frottement avec son support de guidage. Un amortisseur de coefficient $\gamma$ relie la masse à un point entraîné à la vitesse $e$ sur le même axe. On mesure la vitesse $s$ de la masse. L'amortisseur exerce la force $\gamma(e-s)$ sur celle-ci.

$$
\frac m\gamma\,\dot s+s=e
$$

La constante de temps est $\tau=m/\gamma$. Dans les deux montages, en régime harmonique,

$$
\boxed{H(j\omega)=\frac{1}{1+j\omega\tau}}
$$

### Q2

#### Solution

Avec $\omega_c=1/\tau$, les courbes exactes sont données par

$$
G_{\mathrm{dB}}(\omega)=-10\log_{10}(1+\omega^2\tau^2)
$$

$$
\varphi(\omega)=-\arctan(\omega\tau)
$$

Sur un axe des pulsations logarithmique, le gain part d'un plateau à 0 dB et passe par −3,0 dB à $\omega_c$. Il tend ensuite vers l'asymptote de pente −20 dB par décade. La phase passe de 0 à $-\pi/2$ et vaut $-\pi/4$ à la coupure.

$$
H(j\omega)\underset{\omega\tau\gg1}{\simeq}\frac{1}{j\omega\tau}
$$

**Le comportement intégrateur concerne les pulsations grandes devant $\omega_c$.**

### Q3

#### Solution

**3.a) Spectre d'entrée.** Le spectre unilatéral comprend la composante continue $E/2$ et les raies aux pulsations $(2p+1)\omega_F$. Leur amplitude est

$$
A_{2p+1}=\frac{2E}{\pi(2p+1)}
$$

Pour $T\gg\tau$, les premières raies sont sur le plateau de gain, puis les raies suffisamment éloignées de l'origine subissent l'atténuation. Pour $T\ll\tau$, toutes les raies non nulles sont sur la branche décroissante, à droite de la coupure. La composante continue est transmise dans les deux cas.

**3.b) Signaux de sortie.** À grande période, la sortie suit le créneau entre 0 et $E$, avec raccords exponentiels sur quelques $\tau$ après chaque front. À petite période, la sortie est une petite ondulation triangulaire autour de $E/2$. Elle monte pendant les demi-périodes où l'entrée vaut $E$ et descend pendant celles où elle vaut zéro. La montée et la descente sont presque rectilignes puisque $s$ varie peu dans $\dot s=(e-s)/\tau$.

**3.c) Série de Fourier pour $T\ll\tau$.** La composante continue est inchangée. L'intégration de la composante alternative introduit pour chaque sinus un retard de phase $\pi/2$ et un facteur de gain $1/[(2p+1)\omega_F\tau]$.

$$
\boxed{s(t)\simeq\frac E2-\frac{2E}{\pi\omega_F\tau}\sum_{p=0}^{\infty} \frac{\cos[(2p+1)\omega_Ft]}{(2p+1)^2}}
$$

**3.d) Mesure d'une amplitude.** On utilise un **passe-bande passif** centré sur $(2k+1)\omega_F$. Le gain sur la raie visée doit être connu et la bande passante doit être très inférieure à l'écart $2\omega_F$ séparant deux raies non nulles. On vérifie également la réjection des raies voisines, pondérée par leurs amplitudes. En sortie on mesure l'amplitude de la sinusoïde isolée en régime établi et on divise par le gain du filtre à cette pulsation.

**3.e) Choix du filtre RLC.** On applique la tension d'entrée à l'ensemble série et on prélève la tension aux bornes de $R$. La résonance est réglée à $3/T$, soit $3{,}00\ \mathrm{kHz}$.

$$
\omega_0=\frac{2\pi(2k+1)}{T}
$$

$$
C=\frac{1}{L\omega_0^2}
$$

$$
\boxed{C\simeq 2{,}8\ \mathrm{\mu F}}
$$

La largeur de bande à $-3\ \mathrm{dB}$ en pulsation est $\Delta\omega=R/L$. Il faut donc

$$
R\ll 2L\omega_F
$$

$$
2L\omega_F\simeq 13\ \mathrm{\Omega}
$$

Une résistance série totale de l'ordre de $0{,}5\ \mathrm{\Omega}$ donnerait par exemple une largeur de l'ordre de $80\ \mathrm{Hz}$ pour un espacement des raies de $2\ \mathrm{kHz}$, sous réserve des résistances de la source et de la bobine.

**3.f) Suppression de la composante continue.** Le créneau est translaté verticalement de $-E/2$.

$$
\boxed{e_F(t)=e(t)-\frac E2}
$$

Ses plateaux valent $+E/2$ et $-E/2$, et la valeur aux discontinuités est nulle selon la convention de l'énoncé.

## I.B — Diffraction et transformée de Fourier

### Q4

#### Solution

Dans l'intégrale de l'équation (10), $\psi(M)$ et $\psi^+(P)$ ont même dimension. L'exponentielle est sans dimension et $\mathrm dx$ est une longueur.

$$
\boxed{[C]=\mathrm L^{-1}}
$$

### Q5

#### Solution

Une lame transparente à épaisseur variable $h(x)$, sans absorption ni réflexion appréciable, ajoute un retard de phase local. En air, pour un indice $n$ et $k=2\pi/\lambda$,

$$
T(x)=\exp[-jk(n-1)h(x)]
$$

**Son module vaut un** et $T(x)$ est généralement complexe.

### Q6

#### Solution

Avec une source quasi ponctuelle sur l'axe au foyer objet de $L_1$, le faisceau émergent est approximativement plan et d'incidence normale. Tous les points de l'objet sont dans le même plan de phase. Il faut aussi que l'ouverture utile de l'objet soit contenue dans une zone d'éclairement d'amplitude pratiquement constante, à l'écart des bords du faisceau. **L'amplitude complexe incidente est alors uniforme.**

### Q7

#### Solution

Les rayons de l'objet arrivant en $M$ sont parallèles entre l'objet et $L_2$. Entre un plan perpendiculaire à ces rayons et leur foyer commun, le chemin est indépendant du rayon par le théorème de Malus. Dans l'air, la projection du déplacement du point émetteur sur la direction $\vec u_M=\vec k_M/k$ mesure la diminution du trajet optique jusqu'à ce plan.

$$
[PM]=[OM]-\vec u_M\cdot\overrightarrow{OP}
$$

En substituant $\psi^+(P)=T(P)\psi^-$ dans l'intégrale,

$$
\boxed{\psi(M)=C\psi^-e^{-jk[OM]}\int_{\mathrm{OD}}T(P)e^{j\vec k_M\cdot\overrightarrow{OP}}\,\mathrm dx}
$$

### Q8

#### Solution

On prolonge $T(x)$ par zéro hors de l'ouverture. Sa transformée spatiale, avec le signe du formulaire, est

$$
\widetilde T(q)=\int_{\mathbb R}T(x)e^{-j2\pi qx}\,\mathrm dx
$$

En notant $\theta$ l'angle signé du rayon avec $Oz$,

$$
q=-\frac{\sin\theta}{\lambda}
$$

$$
\boxed{q\simeq-\frac{X}{\lambda f'_2}}
$$

Le facteur de phase de Q7 a donc pour intégrale $\widetilde T(q)$.

$$
\boxed{\psi(M)=C\psi^- e^{-jk[OM]}\widetilde T(q)}
$$

La variable $q$ est une **fréquence spatiale** en $\mathrm{m^{-1}}$. Une composante de module $|q|$ correspond à une modulation de période $1/|q|$.

### Q9

#### Solution

**9.a) Chemin dans la lentille matérialisée.** Entre les plans d'entrée et de sortie de la figure 7, une traversée à hauteur $u$ comporte une épaisseur d'air égale à la flèche de la surface cylindrique.

$$
s(u)=R-\sqrt{R^2-u^2}
$$

$$
s(u)\simeq\frac{u^2}{2R}
$$

La traversée comprend $e-s(u)$ de verre et $s(u)$ d'air. Au premier ordre utile de l'approximation de lentille mince, les corrections dues à l'obliquité dans l'épaisseur $e$ sont négligées.

$$
\boxed{[AB]\simeq[A_0B_0]-\frac{(n-1)u^2}{2R}}
$$

Sur l'axe, $[A_0B_0]=ne$.

**9.b) Focale.** À incidence normale, les points $A$ et $A_0$ sont en phase. Les chemins $[AB]+[BF'_2]$ ont donc la même valeur pour toutes les hauteurs $u$. Le trajet en air après $B$ est

$$
[BF'_2]\simeq f'_2+\frac{u^2}{2f'_2}
$$

La compensation des termes quadratiques impose

$$
\frac{1}{f'_2}=\frac{n-1}{R}
$$

$$
\boxed{f'_2=\frac R{n-1}}
$$

**9.c) Rayon issu de $O$.** Le rayon dirigé vers $M$ arrive à la lentille avec une pente $\theta\simeq X/f'_2$. Comme il part de $O$, $u\simeq d\theta$.

$$
\boxed{u\simeq \alpha X}
$$

$$
[AB]\simeq [A_0B_0]-\frac{\alpha^2 X^2}{2f'_2}
$$

**9.d) Plan focal objet.** Les deux trajets en air vérifient

$$
[OA]\simeq d+\frac{u^2}{2d}
$$

$$
[BM]\simeq f'_2+\frac{(X-u)^2}{2f'_2}
$$

En sommant les trois tronçons et en utilisant $u\simeq\alpha X$,

$$
[OM]\simeq d+[A_0B_0]+f'_2+\frac{(1-\alpha)X^2}{2f'_2}
$$

Le terme quadratique s'annule pour

$$
\boxed{d=f'_2}
$$

Avec $L_0=d+[A_0B_0]+f'_2$, l'amplitude complexe devient

$$
\boxed{\psi(M)=C\psi^-e^{-jkL_0}\widetilde T\!\left(-\frac{X}{\lambda f'_2}\right)}
$$

**La lentille donne la transformée de Fourier complexe** entre ses plans focaux objet et image, à un facteur global près.

### Q10

#### Solution

L'intensité demandée est l'**éclairement énergétique** en $\mathrm{W\,m^{-2}}$, la puissance lumineuse moyenne reçue par unité de surface du détecteur. En électromagnétisme, c'est la composante normale du flux moyen de Poynting. Avec une constante positive $\kappa$ fixée par la convention d'amplitude et en approximation paraxiale,

$$
I(M)=\kappa|\psi(M)|^2
$$

$$
\boxed{I(M)=\kappa |C\psi^-|^2|\widetilde T(q)|^2}
$$

Si $\psi$ est l'amplitude crête du champ électrique dans l'air, $\kappa\simeq\varepsilon_0c/2$.

### Q11

#### Solution

La composante $q=0$ correspond à **la direction de l'onde incidente**, donc au point $F'_2$ et à l'ordre zéro. Mathématiquement,

$$
\boxed{\widetilde T(0)=\int_{\mathbb R}T(x)\,\mathrm dx}
$$

C'est la transparence intégrée, proportionnelle à la transparence moyenne sur une ouverture finie de largeur fixée.

### Q12

#### Solution

Dans le plan focal image, l'obturateur bloque l'ordre zéro et une petite bande des fréquences spatiales les plus faibles. Dans le plan conjugué de l'objet, cette suppression **réduit le fond uniforme et met en relief les contours**. Pour une modulation périodique et un masque d'ordre zéro idéal, l'amplitude d'image est celle de la modulation de transparence autour de sa moyenne. Une image réelle à distance finie suppose ici que l'objet se trouve au-delà du foyer objet.

### Q13

#### Solution

**13.a) Fente centrée.** On définit $\operatorname{sinc}(y)=\sin(y)/y$ pour $y\ne 0$, prolongée par 1 en zéro.

$$
\widetilde T_0(q)=\int_{-a/2}^{a/2}e^{-j2\pi qx}\,\mathrm dx
$$

$$
\boxed{\widetilde T_0(q)=a\,\operatorname{sinc}(\pi a q)}
$$

**13.b) Fente translatée.** En posant $x'=x-mb$ dans la transformée de $T_0(x-mb)$, on obtient

$$
\widetilde T_m(q)=[A(q)]^m\widetilde T_0(q)
$$

$$
\boxed{A(q)=e^{-j2\pi bq}}
$$

**13.c) Réseau fini.** Les transmissions s'ajoutent, puisque les fentes sont disjointes. Pour $Q=\pi bq$, le facteur de réseau est une somme géométrique symétrique.

$$
S_Z(q)=\sum_{m=-N}^{N}e^{-2jmQ}
$$

Pour $Q\notin\pi\mathbb Z$,

$$
\boxed{S_Z(q)=\frac{\sin(ZQ)}{\sin Q}}
$$

Aux points $Q\in\pi\mathbb Z$, la somme vaut $Z$. Le réseau donne des pics d'interférence pour $q=p/b$ avec $p$ entier. L'enveloppe est celle d'une fente de largeur $a$.

$$
\frac{I(q)}{I(0)}=\operatorname{sinc}^2(\pi a q)\frac{|S_Z(q)|^2}{Z^2}
$$

**13.d) Lecture de la figure 8.** L'écart des pics est $\delta(\lambda q)\simeq 0{,}005$ et le premier zéro de l'enveloppe se lit à $(\lambda q)_0\simeq 0{,}10$.

$$
b=\frac{\lambda}{\delta(\lambda q)}
$$

$$
\boxed{b\simeq 100\ \mathrm{\mu m}}
$$

$$
a=\frac{\lambda}{(\lambda q)_0}
$$

$$
\boxed{a\simeq 5{,}0\ \mathrm{\mu m}}
$$

La largeur entre les deux premiers zéros autour du pic central est $2/(Zb)$ sur l'axe $q$. Un agrandissement du voisinage d'un pic, notamment du pic central, permettrait ainsi d'obtenir $Z$, puis l'étendue $(Z-1)b+a$.

**13.e) Écart sur l'écran.** Avec la relation de Q8,

$$
|\delta X|\simeq\frac{\lambda f'_2}{b}
$$

$$
\boxed{|\delta X|\simeq 2{,}5\ \mathrm{mm}}
$$

**13.f) Photodiode.** On note $\ell$ la dimension éclairée selon $y$ et $\mathcal R$ la sensibilité en ampères par watt. L'invariance selon $y$ donne

$$
\boxed{i(X_D)=\mathcal R\ell\int_{X_D-c/2}^{X_D+c/2}I(X)\,\mathrm dX}
$$

Le détecteur réalise une intégration glissante, soit une convolution par une fenêtre rectangulaire. Pour des pics optiques très fins devant $c=|\delta X|/2$, le tracé de $i$ présente une succession de bosses presque rectangulaires, centrées sur les pics et de largeur voisine de $c$. Leurs hauteurs suivent l'aire des pics optiques successifs. La fenêtre doit laisser passer assez de flux et rester suffisamment petite devant l'écart des pics.

```text
 i(XD)
       ┌─────┐
       │     │    ┌─────┐
       │     │    │     │    ┌─────┐
 ──────┘     └────┘     └────┘     └────→ XD
          X₀         X₁         X₂
```

La mesure de la largeur intrinsèque d'un pic exige une fenêtre plus fine que ce pic.

**13.g.1) Condition de pic.** Les phases des fentes du réseau ordonné coïncident à chaque multiple entier de $\pi$ pour $Q$.

$$
\boxed{Q=p\pi}
$$

**13.g.2) Facteur de réseau au pic.** Évalué aux mêmes fréquences pour le réseau perturbé, il vaut

$$
S_Z^{\mathrm{pic}}=\sum_{m=-N}^Ne^{-2jQ\varepsilon_m}
$$

On développe chaque terme jusqu'à l'ordre deux en $Q\varepsilon_m$. Le terme linéaire s'annule par la moyenne nulle. La somme des carrés vaut $Z\Delta^2/12$, d'où

$$
\boxed{S_Z^{\mathrm{pic}}\simeq Z\left(1-\frac{Q^2\Delta^2}{6}\right)}
$$

Cette approximation s'applique pour $|Q|\Delta\ll1$.

**13.g.3) Signature du désordre.** À l'ordre deux, le rapport à l'intensité du même ordre du réseau ordonné, hors des zéros de l'enveloppe, vérifie

$$
\frac{I_{\mathrm{pert}}(p/b)}{I_{\mathrm{ord}}(p/b)}\simeq 1-\frac{\pi^2p^2\Delta^2}{3}
$$

Le pic central est inchangé et **les pics d'ordre supérieur s'atténuent davantage**. On peut mesurer $\Delta$ par la pente du rapport en fonction de $p^2$, après correction de l'enveloppe de fente. Pour un ordre non nul dont le rapport mesuré vaut $r_p$,

$$
\boxed{\Delta\simeq\frac{\sqrt{3(1-r_p)}}{\pi |p|}}
$$

## II — Réponse d'un milieu à un champ électromagnétique : exemple des métaux

## II.A — Modélisation de la réponse d'un conducteur

### Q14

#### Solution

En unités SI, avec les densités totales $\rho$ et $\vec J$,

$$
\nabla\cdot\vec E=\frac{\rho}{\varepsilon_0}
$$

$$
\nabla\cdot\vec B=0
$$

$$
\nabla\times\vec E=-\frac{\partial\vec B}{\partial t}
$$

$$
\nabla\times\vec B=\mu_0\vec J+\mu_0\varepsilon_0\frac{\partial\vec E}{\partial t}
$$

Le champ met en mouvement les charges du métal. Les charges redistribuées et les courants qui en résultent produisent à leur tour un champ. **Pour fermer le problème il faut une loi de réponse du milieu**, en plus de la conservation de la charge qui découle des équations précédentes.

### Q15

#### Solution

La densité locale s'obtient par moyenne sur un volume mésoscopique de dimension $\ell$. Il doit contenir beaucoup de porteurs, donc être grand devant l'espacement microscopique $a_{\mathrm{mic}}$, et être assez petit pour que les champs et densités varient peu sur le volume.

$$
\boxed{a_{\mathrm{mic}}\ll\ell}
$$

$$
\boxed{\ell\ll L_{\mathrm{mac}}}
$$

L'échelle $L_{\mathrm{mac}}$ est fixée par les variations les plus rapides pertinentes, par exemple la longueur d'onde dans le milieu, l'épaisseur de peau ou une dimension géométrique.

### Q16

#### Solution

On applique la dynamique au mouvement moyen des électrons de conduction d'une cellule mésoscopique autour de $M$. La vitesse moyenne de dérive est nulle à l'équilibre. On travaille au premier ordre en champs variables, en l'absence de champ magnétique statique imposé. Avec le frottement de Drude,

$$
m\frac{\partial\vec v}{\partial t}=-e\vec E-\frac m\tau\vec v
$$

$$
\widetilde{\vec J}=-ne\,\widetilde{\vec v}
$$

L'équation du mouvement harmonique donne

$$
m(j\omega+1/\tau)\widetilde{\vec v}=-e\,\widetilde{\vec E}
$$

$$
\boxed{\widetilde{\vec J}=\sigma(j\omega)\widetilde{\vec E}}
$$

$$
\boxed{\sigma(j\omega)=\frac{\sigma_0}{1+j\omega\tau}}
$$

$$
\boxed{\sigma_0=\frac{ne^2\tau}{m}}
$$

### Q17

#### Solution

Un métal à environ un électron de conduction par atome, avec des espacements atomiques de quelques dixièmes de nanomètre, a typiquement $n\sim 10^{29}\ \mathrm{m^{-3}}$. Avec la conductivité statique du cuivre,

$$
\tau=\frac{m\sigma_0}{ne^2}
$$

$$
\boxed{\tau\simeq2\times 10^{-14}\ \mathrm s}
$$

## II.B — Étude de la conductivité en régime dynamique

## II.B.a — Fréquences caractéristiques

### Q18

#### Solution

Pour des amplitudes complexes crêtes, la moyenne temporelle de $\vec J\cdot\vec E$ vaut

$$
\mathcal P(\omega)=\frac12\operatorname{Re}(\widetilde{\vec J}\cdot\widetilde{\vec E}^{\,*})
$$

$$
\boxed{\mathcal P(\omega)=\frac{\sigma_0|\widetilde{\vec E}|^2}{2(1+\omega^2\tau^2)}}
$$

À basse fréquence, $\omega\tau\ll1$, la conductivité est presque réelle, proche de $\sigma_0$. Le courant est en phase avec le champ et la puissance correspond à l'effet Joule. À haute fréquence, $\omega\tau\gg1$, le mouvement est dominé par l'inertie.

$$
\sigma(j\omega)\simeq-\frac{j\sigma_0}{\omega\tau}
$$

Le courant est quasi en quadrature retard et la puissance moyenne à champ fixé décroît en $\omega^{-2}$.

### Q19

#### Solution

**19.a) Écart à la neutralité.** La densité à faire évoluer est $\rho=\rho^- -\rho^-_{\text{équil}}$. Le réseau ionique étant fixe et l'état d'équilibre neutre, cette perturbation coïncide avec la densité totale de charge. La loi de Drude et l'équation de continuité s'écrivent

$$
\frac{\partial\vec J}{\partial t}+\frac{\vec J}{\tau}=\frac{\sigma_0}{\tau}\vec E
$$

$$
\nabla\cdot\vec J=-\frac{\partial\rho}{\partial t}
$$

En prenant la divergence de la première égalité et en utilisant Maxwell–Gauss,

$$
\frac{\partial^2\rho}{\partial t^2}+\frac{1}{\tau}\frac{\partial\rho}{\partial t}+\frac{\sigma_0}{\tau\varepsilon_0}\rho=0
$$

Avec $\omega_p=\sqrt{ne^2/(m\varepsilon_0)}$ et $Q=\tau\omega_p$, on retrouve

$$
\boxed{\frac{\partial^2\rho}{\partial t^2}+\frac{\omega_p}{Q}\frac{\partial\rho}{\partial t}+\omega_p^2\rho=0}
$$

**19.b) Échelle d'électroneutralité.** À partir de $n\simeq10^{29}\ \mathrm{m^{-3}}$,

$$
\omega_p=\sqrt{\frac{ne^2}{m\varepsilon_0}}
$$

$$
\boxed{\omega_p\simeq 1{,}8\times10^{16}\ \mathrm{rad\,s^{-1}}}
$$

$$
Q=\tau\omega_p
$$

$$
\boxed{Q\simeq 4\times10^2}
$$

Le régime libre est pseudo-périodique, de pulsation $\sqrt{\omega_p^2-1/(4\tau^2)}\simeq\omega_p$, et l'amplitude décroît suivant $e^{-t/(2\tau)}$. Pour une excitation longitudinale extérieure, on note $\widetilde\rho_{\mathrm{ext}}=\varepsilon_0\nabla\cdot\widetilde{\vec E}_{\mathrm{ext}}$ la source imposée équivalente. Le champ total voit cette source et la charge induite dans le métal. L'équation de Q19.a devient

$$
(\omega_p^2-\omega^2+j\omega/\tau)\widetilde\rho=-\omega_p^2\widetilde\rho_{\mathrm{ext}}
$$

Dans la limite basse fréquence, la charge induite compense la source et écrante le champ longitudinal. Il faut pour cela que le terme de rappel domine l'inertie et le frottement.

$$
\omega^2\ll\omega_p^2
$$

$$
\frac{\omega}{\tau}\ll\omega_p^2
$$

Comme $Q\gg1$, la première condition est la plus restrictive. **L'électroneutralité locale en volume est une bonne approximation pour $\omega\ll\omega_{\mathrm{EN}}$ avec $\omega_{\mathrm{EN}}\sim\omega_p$.** Des charges de surface restent possibles.

### Q20

#### Solution

**20.a) Équations dans l'ARQS magnétique.** Le courant de déplacement dans Maxwell–Ampère est négligeable devant le courant de conduction. Le terme d'induction dans Maxwell–Faraday est conservé.

$$
\nabla\cdot\vec E=\frac{\rho}{\varepsilon_0}
$$

$$
\nabla\cdot\vec B=0
$$

$$
\nabla\times\vec E=-\frac{\partial\vec B}{\partial t}
$$

$$
\boxed{\nabla\times\vec B\simeq\mu_0\vec J}
$$

À cet ordre, $\nabla\cdot\vec J\simeq 0$. Dans le volume du métal quasi neutre, $\nabla\cdot\vec E\simeq 0$.

**20.b) Condition harmonique.** Le rapport des modules des deux courants vaut

$$
\frac{|\widetilde{\vec J}_{\text{dépl}}|}{|\widetilde{\vec J}|} =\frac{\omega\varepsilon_0}{\sigma_0}\sqrt{1+\omega^2\tau^2}
$$

En posant $\omega^*=\sigma_0/\varepsilon_0$, $\Omega=\omega/\omega^*$ et $\beta=\tau\omega^*$, son carré doit rester petit.

$$
F(\Omega^2)=\Omega^2(1+\beta^2\Omega^2)
$$

$$
\boxed{F(\Omega^2)\ll1}
$$

**20.c) Pulsation de seuil.** On cherche où $F$ est de l'ordre de 1. Avec $\beta\gg1$, on suppose $\beta^2\Omega^4$ dominant devant $\Omega^2$.

Alors $\Omega_s$ est de l'ordre de $\beta^{-1/2}$. Le produit $\beta\Omega_s$ est bien grand, ce qui confirme le terme dominant.

$$
\omega_s\simeq\frac{\omega^*}{\sqrt\beta}
$$

$$
\boxed{\omega_s\simeq 1{,}8\times10^{16}\ \mathrm{rad\,s^{-1}}}
$$

L'ARQS est valable pour $\omega\ll\omega_s$. On a $\omega_s\simeq\omega_p$ dans le modèle de Drude. La borne de $10^{14}\ \mathrm{Hz}$ proposée ensuite est bien inférieure à $\omega_s/(2\pi)$.

## II.B.b — Condition d'existence d'une onde dans un métal

### Q21

#### Solution

En notation harmonique, $\sigma$ est uniforme. On prend le rotationnel de Maxwell–Ampère et on utilise Maxwell–Faraday, ainsi que $\nabla\cdot\widetilde{\vec B}=0$.

$$
-\nabla^2\widetilde{\vec B} =-j\omega\mu_0(\sigma+j\omega\varepsilon_0)\widetilde{\vec B}
$$

Sur une onde plane de champ magnétique non nul, le Laplacien agit par multiplication par $-k^2$.

$$
k^2=\frac{\omega^2}{c^2}-j\mu_0\sigma\omega
$$

On utilise $\sigma_0/\varepsilon_0=\omega_p^2\tau$. Avec $\Omega=\omega/\omega_p$ dans cette sous-partie et $K^2=k^2/(\omega/c)^2$,

$$
\boxed{K^2=1-\frac{jQ}{\Omega(1+jQ\Omega)}}
$$

Cette équation issue du champ magnétique ne fixe pas à elle seule la polarisation électrique.

### Q22

#### Solution

Dans le régime $\omega\tau=Q\Omega\ll1$ et pour le cuivre où $Q\gg1$, on a $Q/\Omega\gg1$.

$$
K^2\simeq-j\frac Q\Omega
$$

$$
k^2\simeq-j\omega\mu_0\sigma_0
$$

$$
\boxed{\delta=\sqrt{\frac{2}{\omega\mu_0\sigma_0}}}
$$

$$
\boxed{k(\omega)\simeq\pm\frac{1-j}{\delta}}
$$

Pour un métal occupant $z>0$, on garde la branche dont la partie imaginaire est négative avec la convention $e^{j(\omega t-kz)}$. L'amplitude décroît en $e^{-z/\delta}$. **L'épaisseur de peau est la distance sur laquelle l'amplitude est divisée par $\mathrm e$**, et l'intensité par $\mathrm e^2$.

### Q23

#### Solution

Lorsque $\omega\tau\gg1$, le terme dominant de la réponse inertielle donne, à la limite sans pertes,

$$
K^2\simeq1-\frac{\omega_p^2}{\omega^2}
$$

$$
\boxed{k^2\simeq\frac{\omega^2-\omega_p^2}{c^2}}
$$

Très près de $\omega_p$, la petite partie dissipative doit être conservée pour décrire précisément la transition.

**23.a) Sous la pulsation plasma.** Le nombre d'onde est imaginaire pur dans la limite sans pertes. Dans le demi-espace $z>0$, on garde

$$
k\simeq-\frac{j}{c}\sqrt{\omega_p^2-\omega^2}
$$

Le champ est **évanescent**, sans propagation en volume dans ce modèle.

**23.b) Au-dessus de la pulsation plasma.** La branche vers $+z$ est

$$
k(\omega)\simeq\frac{\sqrt{\omega^2-\omega_p^2}}{c}
$$

Le tracé part de $(\omega_p,0)$ avec tangente verticale, puis se rapproche par-dessous de l'asymptote $k=\omega/c$. La vitesse de groupe

$$
v_g=c\sqrt{1-\frac{\omega_p^2}{\omega^2}}
$$

varie fortement au voisinage de la coupure et tend vers $c$ loin au-dessus. La longueur d'onde dans le vide au seuil vaut

$$
\lambda_p=\frac{2\pi c}{\omega_p}
$$

$$
\boxed{\lambda_p\sim 10^{-7}\ \mathrm m}
$$

**Une onde peut se propager dans ce métal modélisé pour $\lambda_{\mathrm{vide}}<\lambda_p$** dans la limite sans pertes. Loin sous ce seuil de longueur d'onde, le milieu devient peu dispersif et proche du vide dans le modèle.

## II.C — Oscillation de charges dans un métal : plasmon

## II.C.a — Approche qualitative d'une oscillation de charge

### Q24

#### Solution

La distribution de la figure 9 est plane, invariante selon $y,z$ et symétrique autour de $x=0$. Le champ est donc colinéaire à $\vec u_x$ et sa valeur en $x=0$ est nulle par symétrie. Dans la zone centrale, la densité totale perturbée vaut $-e\delta n$. Maxwell–Gauss intégré de 0 à $u$ donne

$$
\boxed{\vec E_D=-\frac{e\,\delta n\,u}{\varepsilon_0}\vec u_x}
$$

En cas d'excès d'électrons, $\delta n>0$, le champ au bord droit est orienté vers le centre.

### Q25

#### Solution

On appelle $v$ la vitesse algébrique des électrons au bord droit, positive vers l'extérieur de la zone centrale. Le bord gauche fournit le même flux sortant par symétrie. Sur une section de surface $S$, le nombre d'électrons dans la tranche varie au premier ordre selon

$$
2uS\frac{\mathrm d\delta n}{\mathrm dt}=-2nSv
$$

$$
\boxed{v=-\frac{u}{n}\frac{\mathrm d\delta n}{\mathrm dt}}
$$

### Q26

#### Solution

On néglige le frottement sur la durée d'une oscillation. Au bord droit, le champ exerce sur un électron la force opposée au champ.

$$
m\dot v=-eE_D
$$

Avec la conservation de Q25 et la valeur de $E_D$,

$$
\boxed{\ddot{\delta n}+\frac{ne^2}{m\varepsilon_0}\delta n=0}
$$

$$
\omega_p=\sqrt{\frac{ne^2}{m\varepsilon_0}}
$$

### Q27

#### Solution

Un excès d'électrons crée un champ qui les expulse de la zone centrale. Leur inertie les fait dépasser le retour à la neutralité. Le déficit qui s'ensuit inverse le signe de la force. **L'écart oscille à la pulsation plasma**, indépendante de $u$ dans ce modèle local. La période est $2\pi/\omega_p$, soit environ $3{,}5\times10^{-16}\ \mathrm s$ pour le cuivre. Le frottement de Drude amortit lentement ces oscillations à l'échelle d'une période.

### Q28

#### Solution

Si les électrons se décalent localement de $\vec\xi$ par rapport au réseau fixe, la cellule initialement neutre acquiert un moment dipolaire. Rapporté au volume, il vaut

$$
\boxed{\vec P=-ne\,\vec\xi}
$$

Cette polarisation est oscillante comme le déplacement des électrons. En dérivant, on retrouve $\partial_t\vec P=\vec J$. Les dipôles locaux peuvent osciller même si la symétrie gauche–droite annule le moment dipolaire total.

## II.C.b — Condition d'existence d'un plasmon dans un conducteur

### Q29

#### Solution

Pour une excitation harmonique de pulsation non nulle, $\widetilde{\vec J}=j\omega\widetilde{\vec P}$. La loi de Drude donne

$$
\widetilde{\vec P}=\frac{\sigma(j\omega)}{j\omega}\widetilde{\vec E}
$$

Avec $\widetilde{\vec P}=\varepsilon_0\chi(j\omega)\widetilde{\vec E}$ et $\varepsilon_r=1+\chi$, il vient

$$
\chi(j\omega)=\frac{\sigma_0}{\varepsilon_0j\omega(1+j\omega\tau)}
$$

$$
\boxed{\varepsilon_r(j\omega)=1-\frac{\omega_p^2}{\omega^2-j\omega/\tau}}
$$

### Q30

#### Solution

La permittivité diélectrique relative est reliée à **l'indice optique complexe**. Le milieu étant supposé non magnétique,

$$
\boxed{\widetilde n_{\mathrm{opt}}^{\,2}=\varepsilon_r(j\omega)}
$$

### Q31

#### Solution

On divise Maxwell–Ampère par $\mu_0$ et on remplace le courant de conduction par $\partial_t\vec P$. Dans la région où le modèle ne comporte pas de courant imposé supplémentaire,

$$
\nabla\times\vec H=\frac{\partial\vec P}{\partial t}+\varepsilon_0\frac{\partial\vec E}{\partial t}
$$

$$
\boxed{\nabla\times\vec H=\frac{\partial\vec D}{\partial t}}
$$

### Q32

#### Solution

Sur les champs d'onde plane, $\nabla$ agit comme $-j\vec k$ et la dérivation temporelle comme $j\omega$. En appliquant Maxwell–Faraday et Q31 aux amplitudes,

$$
\vec k\times\widetilde{\vec E}=\omega\widetilde{\vec B}
$$

$$
\vec k\times\widetilde{\vec H}=-\omega\widetilde{\vec D}
$$

On utilise $\widetilde{\vec B}=\mu_0\widetilde{\vec H}$ et $\widetilde{\vec D}=\varepsilon_0\varepsilon_r\widetilde{\vec E}$. En prenant le produit vectoriel de la première relation par $\vec k$ à gauche et en développant le double produit,

$$
\boxed{\frac{\varepsilon_r\omega^2}{c^2}\widetilde{\vec E} =k^2\widetilde{\vec E}-(\vec k\cdot\widetilde{\vec E})\vec k}
$$

### Q33

#### Solution

Le produit scalaire de la relation de Q32 par $\vec k$ annule le second membre. Pour $\omega\ne0$,

$$
\boxed{\varepsilon_r\,\vec k\cdot\widetilde{\vec E}_{\parallel}=0}
$$

Le produit vectoriel par $\vec k$ élimine la composante longitudinale. Pour les modes à direction de propagation définie, on a

$$
\boxed{\left(k^2-\frac{\varepsilon_r\omega^2}{c^2}\right)\widetilde{\vec E}_{\perp}=\vec 0}
$$

**a)** Pour $\widetilde{\vec E}_\parallel\ne\vec 0$ et $k\ne0$ le long d'une direction réelle, il faut $\varepsilon_r=0$. Un mode purement longitudinal a un champ magnétique nul par Maxwell–Faraday.

**b)** Pour $\widetilde{\vec E}_\perp\ne\vec 0$, on retrouve la dispersion transverse $k^2=\varepsilon_r\omega^2/c^2$. Pour $\varepsilon_r\ne0$, le champ électrique est purement transverse et sa divergence est nulle.

### Q34

#### Solution

Pour $\omega\tau\gg1$, Q29 donne $\varepsilon_r\simeq 1-\omega_p^2/\omega^2$. La condition $\varepsilon_r=0$ pour un champ longitudinal non nul fixe, à pulsation positive,

$$
\boxed{\omega=\omega_p}
$$

Le mode longitudinal de volume n'a pas de dispersion en $k$ dans ce modèle sans pression électronique.

### Q35

#### Solution

Maxwell–Gauss relie la perturbation de charge totale à la divergence du champ électrique. La composante transverse a une divergence nulle. On obtient donc

$$
\boxed{\widetilde\rho=-j\varepsilon_0\,\vec k\cdot\widetilde{\vec E}_\parallel}
$$

Un champ longitudinal non nul variant dans sa propre direction porte ainsi une **oscillation de la densité électronique** par rapport au réseau cationique fixe.

## Bilan

Le calcul orbitalaire rend compte des tendances de conjugaison et permet d'identifier les sites réactifs du pentacène. Le bilan expérimental en phase cristalline autorise la fission de singulet. En optique, la diffraction de Fraunhofer donne le spectre spatial de l'objet et permet de distinguer la taille des fentes du pas de leur réseau. Dans le métal, le modèle de Drude conduit à un mode transverse avec une coupure plasma et à un mode longitudinal de charge à la pulsation plasma dans la limite sans dissipation.
