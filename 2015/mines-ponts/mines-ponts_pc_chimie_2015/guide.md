# Mines-Ponts PC — Chimie 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PC, session 2015 : **4 heures**, calculatrice et tout dispositif électronique interdits, énoncé de 22 pages avec données en fin de sujet (constantes, $Z$, masses volumiques, électronégativités de Pauling, constante de Nernst $\frac{RT}{F}\ln 10 = 0{,}06$ V à 298 K). L'épreuve comporte **trois parties totalement indépendantes et 64 questions** — il faut donc répartir son temps (environ 1 h 15 par partie) et ne pas bloquer sur une question.

- **Partie I — Chimie atmosphérique (Q1–Q17)** : chimie structurale (Lewis, VSEPR, conformations, projections de Newman) appliquée à $\mathrm{O_3}$, $\mathrm{H_2O_2}$, HONO, puis cinétique formelle (AEQS, pseudo-premier ordre) pour les réactions troposphériques $\mathrm{O_3}$/éthyne et $\mathrm{O_3}$/DMS. Notions mobilisées : formes mésomères, charges formelles, stéréochimie conformationnelle, profils énergétiques, vitesse de réaction.
- **Partie II — La Bétadine (Q18–Q29)** : chimie de l'iode — configuration électronique, solubilité et règle « tel dissout tel », diagramme $E^\circ_{\mathrm{app}}$–pH, réaction de comproportionation, titrage redox (Nernst, constante d'équilibre), extraction liquide–liquide. Notions mobilisées : oxydoréduction, potentiels standard apparents, pH, titrages.
- **Partie III — Synthèse totale du (−)-FR182877 (Q30–Q64)** : chimie organique de synthèse (Evans, JACS 2003) — stéréochimie (chiralité, CIP), protections, coupure oxydante, réactifs organométalliques, transposition de Claisen, réductions, spectroscopie RMN, catalyse au palladium (Miyaura-Suzuki), réactions péricycliques (contrôle orbitalaire) et macrolactonisation. C'est la partie la plus longue : avancer question par question, les mécanismes sont classiques.

**Questions abordables à ne pas manquer** : Q1–Q5 (Lewis/VSEPR de cours), Q13–Q14 (AEQS et pseudo-ordre, formules directes), Q18–Q19, Q21–Q22, Q26–Q28 (Nernst et titrage, calculs chiffrés), Q33–Q37 (réactions de cours sur le schéma de C), Q46 (attribution RMN guidée), Q49–Q51, Q53 (mésomères). **Gestion du temps** : les mécanismes (Q38–Q39, Q44, Q47, Q54, Q56, Q61–Q64) rapportent gros mais coûtent cher en temps : les rédiger proprement, flèches courbes complètes.

**Limite de la source** : extraction textuelle sans OCR ; les figures (figures 1 à 7, schémas, diagramme $E$–pH, rétrosynthèse) sont des images illisibles. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte (tableau 1, tableau 2, spectre RMN textuel, valeurs standard) est indiquée ; les limites sont signalées et reprises dans la revue.

## Partie I — Chimie atmosphérique

Cette partie enchaîne l'étude structurale de trois polluants ($\mathrm{O_3}$, $\mathrm{H_2O_2}$, HONO, Q1–Q11) puis deux études cinétiques (Q12–Q17). **Rappels de cours** : une structure de Lewis répartit les électrons de valence en paires liantes/non liantes avec charges formelles minimisées ; la méthode VSEPR compte les domaines (liaisons simples/doubles/multiples comptent pour un domaine, chaque doublet non liant pour un) : $\mathrm{AX_2E_1}$ → coudé $\approx 120°$, $\mathrm{AX_2E_2}$ → coudé $\approx 109°$ ; en projection de Newman, l'angle de torsion $\tau$ mesure la rotation autour d'une liaison simple ; en cinétique, l'AEQS sur un intermédiaire réactif donne $v = \frac{k_1k_2}{k_{-1}+k_2}[A][B]$, et un réactif en large excès impose un pseudo-ordre.

**A) Structure (Q1–Q11)**

### Q1
> [!INDICATION]
> Compter les électrons de valence de $\mathrm{O_3}$ (18) et répartir liaisons/doublets en minimisant les charges formelles ; penser aux formes mésomères.

> [!INDICATION]
> Pour l'isomère cyclique, envisager le triangle équilateral avec des liaisons simples uniquement.

#### Solution
Ozone coudé : l'atome central porte un doublet non liant, une double liaison vers un O terminal et une simple liaison vers l'autre ; charges formelles $+1$ (O central) et $-1$ (O terminal simplement lié) ; deux formes mésomères équivalentes :

$$\mathrm{O=O-O \;\leftrightarrow\; O-O=O}$$

Ozone cyclique : triangle équilatéral, liaisons O–O simples, deux doublets non liants par O, charges formelles nulles.

> [!METHODE]
> Dès qu'une molécule admet plusieurs structures de Lewis équivalentes, les relier par une double flèche de mésomérie.

### Q2
> [!INDICATION]
> Compter les domaines autour de l'atome central (VSEPR : $\mathrm{AX_mE_n}$) pour la forme coudée.

> [!INDICATION]
> Pour la forme cyclique, comparer l'angle du cycle (60°) à l'angle prévu par VSEPR, et comparer les ordres de liaison.

#### Solution
Forme coudée : O central $\mathrm{AX_2E_1}$ → domaines en triangle, molécule coudée d'angle proche de $120°$ (observé $\approx 117°$), le doublet non liant comprimant l'angle. Forme cyclique : chaque O est $\mathrm{AX_2E_2}$ (angle attendu $\approx 109°$) mais le cycle impose $60°$ : contrainte angulaire énorme ; liaisons toutes simples (ordre 1, liaison O–O faible) et répulsion des doublets non liants → structure **fortement déstabilisée**, non observée.

> [!PIEGE]
> Ne pas oublier que dans VSEPR une double liaison compte pour un seul domaine, mais qu'elle compte double pour l'ordre de liaison et les charges formelles.

### Q3
> [!INDICATION]
> $\mathrm{H_2O_2}$ : 14 électrons de valence, chaîne $\mathrm{H-O-O-H}$.

#### Solution
Structure de Lewis $\mathrm{H-O-O-H}$, chaque oxygène portant deux doublets non liants (octet respecté partout, charges formelles nulles).

### Q4
> [!INDICATION]
> Projeter selon la liaison O–O : chaque O porte H + 2 doublets ; chercher les conformations remarquables (H anti ou gauche).

> [!INDICATION]
> Pour la chiralité : les deux conformères gauches sont-ils séparables ? Penser à la barrière de rotation autour de O–O.

#### Solution
Projection de Newman selon O–O : conformation « droite » (anti, $\mathrm{H-O-O-H} = 180°$) et « gauche » (gauche, $\approx 90°$). Les deux conformères gauches ($+g$, $-g$) sont images l'une de l'autre (hélicité) mais s'interconvertissent rapidement par rotation autour de O–O via la forme anti achirale : **pas de chiralité observable** pour $\mathrm{H_2O_2}$ (mélange racémique de conformères, non séparable à température ambiante).

> [!METHODE]
> Une molécule n'est chirale que si ses conformères chiraux ne s'interconvertissent pas rapidement (barrière de rotation élevée) : sinon, pas d'activité optique.

### Q5
> [!INDICATION]
> HONO : chaîne $\mathrm{H-O-N=O}$ ; vérifier les octets et les charges formelles ; cis/trans se joue autour de la liaison N–O simple.

#### Solution
Structure de Lewis $\mathrm{H-O-N=O}$ : un doublet non liant sur N, deux doublets sur chaque O, charges formelles nulles. Le cis/trans désigne la position de H par rapport à l'oxygène terminal autour de la liaison simple N–O.

### Q6
> [!INDICATION]
> $\tau$ est l'angle dièdre $\mathrm{H-O-N-O}$ : 0° = cis, 180° = trans. Dessiner les deux conformères avec tous les doublets non liants.

> [!INDICATION]
> VSEPR au voisinage de N (3 domaines) et de O(H) (4 domaines) : quels angles predicts-on ? Comparer aux valeurs du tableau 1 et aux longueurs R1 < R2.

#### Solution
$\tau$ = angle dièdre $\mathrm{H-O-N-O}$ (rotation autour de N–O) : $\tau = 0°$ cis, $180°$ trans. Conformité VSEPR : à N (3 domaines), angle ONO prévu $\approx 120°$, observé $110{,}7°$/$113{,}6°$ (le doublet de N comprime l'angle) ; à O(H) (4 domaines), angle NOH prévu $\approx 109{,}5°$, observé $102{,}1°$/$104{,}0°$. Longueurs : $R_1$ (N=O, $\approx 117$ pm) $< R_2$ (N–O, $\approx 143$ pm), conforme à Lewis (double liaison plus courte) ; $R_3$ (O–H) $\approx 96$ pm.

> [!PIEGE]
> Un doublet non liant repousse plus qu'une paire liante : les angles observés sont toujours inférieurs aux angles idéaux de la géométrie des domaines.

### Q7
> [!INDICATION]
> Tracer $E(\tau)$ de 0° à 360° : où sont les puits (cis 0°, trans 180°) et les bosses (éclipsés 90°, 270°) ?

#### Solution
Diagramme $E(\tau)$ : deux puits à $\tau = 0°$ (cis) et $180°$ (trans, plus bas : trans plus stable), deux maxima à $90°$ et $270°$ (conformations éclipsées). Barrière de quelques dizaines de kJ/mol.

### Q8
> [!INDICATION]
> Projection de Newman selon la liaison N–O centrale : à l'avant N ($=\mathrm{O}$ + doublet), à l'arrière O (H + 2 doublets). Comparer les répulsions en cis et en trans.

#### Solution
En trans, H est anti de l'oxygène doublement lié : répulsions minimales entre doublet de N / $\mathrm{N=O}$ et le groupe O–H. En cis, H éclipse l'O terminal : répulsion $\mathrm{H\cdots O}$ et des doublets non liants → le **trans est plus stable** que le cis.

### Q9
> [!INDICATION]
> Relire le tableau 1 : quelles liaisons s'allongent en cis (R1, R3) et laquelle se raccourcit (R2) ? Penser à la proximité H···O terminal en cis.

#### Solution
En cis, la proximité $\mathrm{H\cdots O}$ terminal (répulsion, ou très faible liaison H intramoléculaire) allonge $\mathrm{O-H}$ ($97{,}8$ vs $95{,}7$ pm) et $\mathrm{N=O}$ terminal ($118{,}5$ vs $116{,}7$ pm), ouvre $\theta_1$ et $\theta_2$ ($113{,}6°$ vs $110{,}7°$ ; $104{,}0°$ vs $102{,}1°$), et donne à N–O centrale un caractère de double liaison partiel qui la raccourcit ($139{,}1$ vs $142{,}8$ pm).

### Q10
> [!INDICATION]
> Identifier les courbes de la figure 1 par leurs valeurs aux extrémités : utiliser le tableau 1 pour calculer $\Delta\theta_1$ et $\Delta\theta_2$ à $\tau = 0°$.

#### Solution
À $\tau = 0°$ (cis) : $\Delta\theta_1 = +2{,}9°$ et $\Delta\theta_2 = +1{,}9°$ (tableau 1) ; les deux courbes sont nulles à $\tau = 180°$. La courbe de plus grande amplitude est $\Delta\theta_1$ (ONO), l'autre $\Delta\theta_2$ (NOH). Interprétation : de trans à cis, la répulsion O terminal/OH augmente et ouvre les deux angles, plus à N (doublet non liant et $\mathrm{N=O}$) qu'à O. (La figure 1 est une image non OCRisée ; l'identification repose sur le tableau 1.)

### Q11
> [!INDICATION]
> Calculer $\Delta R_1$, $\Delta R_2$, $\Delta R_3$ à $\tau = 0°$ grâce au tableau 1, puis esquisser les trois courbes ; justifier l'amplitude la plus forte.

#### Solution
À $\tau = 0°$ : $\Delta R_1 = +1{,}8$ pm, $\Delta R_2 = -3{,}7$ pm, $\Delta R_3 = +2{,}1$ pm. Les trois courbes partent de 0 à $\tau = 180°$ et atteignent ces valeurs à $0°$. La liaison centrale N–O (simple, plus souple) varie le plus : raccourcissement en cis (caractère double partiel) ; N=O terminal et O–H ne s'allongent que de $\approx 2$ pm (répulsion $\mathrm{H\cdots O}$). Amplitudes de quelques pm, faibles devant l'énergie de torsion.

**B) Études cinétiques (Q12–Q17)**

Rappel de cours : pour un mécanisme $\mathrm{A + B \rightleftharpoons I \xrightarrow{k_2} P}$ avec équilibre rapide (1), l'AEQS sur I donne $v = K_1k_2[A][B]$ ; si $k_{-1}$ et $k_2$ sont comparables, $v = \frac{k_1k_2}{k_{-1}+k_2}[A][B]$. Un réactif en large excès (DMS) impose $[\mathrm{DMS}] \approx [\mathrm{DMS}]_0$ : loi de pseudo-premier ordre.

### Q12
> [!INDICATION]
> Placer sur un axe d'enthalpie libre les quatre niveaux du tableau 2 (réactifs 1+2, intermédiaire 3, ET4, produit 5) ; calculer $\Delta_r G°_1$ et l'énergie d'activation depuis 3.

> [!INDICATION]
> Quel type de structure (ouverte/cyclique, liaisons partielles) attendre pour un état de transition noté ET4 conduisant à un trioxolène ?

#### Solution
Profil (kJ/mol) :

```
  +66,7  ─ ─ ─  ET4 (état de transition)
     0  ────  3 (intermédiaire)
  −10,8  ──   O3 + C2H2 (réactifs 1 + 2)
 −205,8  ──   5 (produit, 1,2,3-trioxolène)
```

3 est un **adduit ouvert**, minimum local du chemin réactionnel ($\Delta_rG°_1 = +10{,}8$ kJ/mol, $K_1 \approx 1{,}3\times10^{-2}$). ET4 ($+66{,}7$) est un TS **cyclique** : fermeture du cycle trioxolène, liaisons C–O partiellement formées, caractère zwitterionique/biradical. Réaction globale très exergonique ($\approx -195$ kJ/mol).

> [!METHODE]
> Sur un profil énergétique, l'intermédiaire est un minimum entre deux maxima ; l'énergie d'activation se mesure depuis le puits où l'on se trouve.

### Q13
> [!INDICATION]
> Appliquer l'AEQS à l'intermédiaire 3 : écrire $d[3]/dt = 0$ et isoler $[3]$.

> [!INDICATION]
> La vitesse de formation du produit est $v = k_2[3]$ ; discuter le cas $k_{-1} \gg k_2$ (équilibre rapide, $K_1 = k_1/k_{-1}$).

#### Solution
$$\frac{d[3]}{dt} = k_1[\mathrm{O_3}][\mathrm{C_2H_2}] - (k_{-1}+k_2)[3] \approx 0$$

$$v = k_2[3] = \frac{k_1k_2}{k_{-1}+k_2}\,[\mathrm{O_3}][\mathrm{C_2H_2}]$$

$$\boxed{v = \frac{k_1k_2}{k_{-1}+k_2}\,[\mathrm{O_3}][\mathrm{C_2H_2}] \approx K_1k_2[\mathrm{O_3}][\mathrm{C_2H_2}]}$$

Ordre 1 en $\mathrm{O_3}$ et 1 en éthyne.

### Q14
> [!INDICATION]
> Écrire la vitesse de disparition de $\mathrm{O_3}$ due à (3) et à (4) ; utiliser l'excès de DMS pour poser $[\mathrm{DMS}] = [\mathrm{DMS}]_0$.

#### Solution
$v = k_3[\mathrm{O_3}] + k_4[\mathrm{O_3}][\mathrm{DMS}] = (k_3 + k_4[\mathrm{DMS}]_0)[\mathrm{O_3}]$, d'où :

$$\boxed{-\frac{d\ln[\mathrm{O_3}]}{dt} = k_3 + k_4[\mathrm{DMS}]_0}$$

### Q15
> [!INDICATION]
> La relation de Q14 est celle d'une droite en $[\mathrm{DMS}]_0$ : quelle est l'ordonnée à l'origine, quelle est la pente ?

#### Solution
La figure 2 (image non OCRisée) est une droite : ordonnée à l'origine $k_3$ (décomposition de $\mathrm{O_3}$ seul, réaction (3)), **pente $k_4$** (réaction $\mathrm{O_3 + DMS}$). Les valeurs numériques se lisent sur le graphique.

### Q16
> [!INDICATION]
> Quels radicaux la réaction (4) produit-elle en produits secondaires, et avec quoi réagiraient-ils ? Quel composé saturé capte OH très vite sans réagir avec $\mathrm{O_3}$ ni DMS ?

#### Solution
Le cyclohexane est un **piège à radicaux OH** : $\mathrm{OH^\bullet + C_6H_{12} \rightarrow H_2O + C_6H_{11}^\bullet}$, très rapide. Les $\mathrm{OH^\bullet}$ issus de (4) réagiraient avec le DMS et perturberaient la cinétique ; le cyclohexane, saturé, ne réagit ni avec $\mathrm{O_3}$ ni avec le DMS : il capte $\mathrm{OH^\bullet}$ sans perturber (3) et (4) → **choix judicieux**. Sur la figure 3, les courbes avec cyclohexane sont linéaires (pseudo-premier ordre respecté).

> [!PIEGE]
> Un bon « scavenger » doit réagir vite avec le radical indésirable et lentement (ou pas) avec les réactifs de la réaction étudiée.

### Q17
> [!INDICATION]
> Comparer les pentes des droites de la figure 3 avec et sans cyclohexane à $[\mathrm{DMS}]_0$ fixée : l'écart relatif est la correction sur $k_4$. Quel ordre de grandeur ?

#### Solution
La correction relative sur $k_4$ est l'écart relatif des pentes de $\ln([\mathrm{O_3}]_0/[\mathrm{O_3}])$ en fonction du temps, avec et sans cyclohexane, à $[\mathrm{DMS}]_0 = 6{,}05\times10^{14}$ molécule cm$^{-3}$ : **quelques pour cent** (au plus $\sim 10\,\%$), les courbes étant quasiment superposées (figure 3, image non OCRisée).

#### Compléments de cours — Partie I (structure et cinétique)

**Formes mésomères et charges formelles.** La charge formelle d'un atome vaut $Z_{\text{valence}} - (\text{électrons non liants} + \frac{1}{2}\text{électrons liants})$ ; une bonne structure de Lewis minimise les charges formelles et respecte l'octet (C, N, O, F). Plusieurs structures équivalentes se relient par une double flèche de mésomérie (exemple de l'ozone, Q1).

**VSEPR.** Le nombre de domaines (stéricique) autour d'un atome central détermine la géométrie : $\mathrm{AX_4}$ tétraédrique ($109{,}5°$), $\mathrm{AX_3E_1}$ pyramidale, $\mathrm{AX_2E_1}$ ou $\mathrm{AX_2E_2}$ coudées ; un doublet non liant occupe plus de place qu'une paire liante et comprime les angles (Q6). Une double liaison compte pour un domaine mais pour un ordre de liaison de 2.

**Conformations et angle de torsion.** La projection de Newman représente la molécule vue selon une liaison ; l'angle de torsion $\tau$ (dièdre) caractérise la conformation (éclipsée vs décalée, anti vs gauche). La barrière de rotation autour d'une liaison simple est de quelques dizaines de kJ/mol (Q7) ; une molécule n'est chirale que si ses conformères chiraux ne s'interconvertissent pas (Q4 : $\mathrm{H_2O_2}$ n'est pas optiquement active).

**Cinétique formelle.** AEQS : pour $\mathrm{A + B \rightleftharpoons I \xrightarrow{k_2} P}$, si I est très réactif, $\frac{d[I]}{dt} \approx 0$ donne $v = \frac{k_1k_2}{k_{-1}+k_2}[A][B]$, et si l'équilibre (1) est rapide ($k_{-1} \gg k_2$), $v = K_1k_2[A][B]$ (Q13). Un réactif en large excès impose sa concentration quasi constante : loi de pseudo-premier ordre, $\ln\frac{[A]_0}{[A]} = k_{\text{app}} t$ avec $k_{\text{app}} = k_3 + k_4[\mathrm{DMS}]_0$ (Q14–Q15). Un piège à radicaux (cyclohexane + $\mathrm{OH^\bullet}$) permet de vérifier qu'une réaction parasite ne fausse pas la constante mesurée (Q16–Q17).

## Partie II — La Bétadine

Cette partie mobilise l'oxydoréduction de l'iode et les titrages. **Rappels de cours** potentiel de Nernst $E = E° + \frac{0{,}06}{n}\log\frac{[\text{oxydant}]}{[\text{réducteur}]}$ à 298 K ; potentiel standard apparent $E°_{\mathrm{app}}$ obtenu en remplaçant $[\mathrm{H_3O^+}]$ par $10^{-\mathrm{pH}}$ (activités 1 sinon) ; une droite de pente $-\frac{0{,}06\,a}{n}\,\mathrm{pH}$ avec $a$ = nombre de $\mathrm{H^+}$ échangés. Réaction entre l'oxydant d'un couple et le réducteur d'un autre : spontanée si $E°_{\text{oxydant}} > E°_{\text{réducteur}}$ ; constante d'équilibre d'un titrage redox : $\log K = \frac{n\,\Delta E°}{0{,}06}$. Comproportionation : oxydant + réducteur d'un même élément → espèce intermédiaire. Extraction liquide–liquide : un soluté neutre se partage selon sa solubilité relative (coefficient de partage).

### Q18
> [!INDICATION]
> Compter les électrons de chaque couche : cœur [Kr], puis 5s, 4d, 5p. Quel nombre d'électrons de valence ? Quel Z ?

#### Solution
$\mathrm{[Kr]}$ = 36 électrons (cœur) ; $4d^{10}$ est une sous-couche interne pleine (remplie après $5s$) ; valence = $5s^25p^5$, soit **7 électeurs de valence** (halogène, colonne 17) :

$$\boxed{Z = 36 + 2 + 10 + 5 = 53}$$

### Q19
> [!INDICATION]
> Comparer la polarité de $\mathrm{I_2}$ et celle de l'eau, et les interactions mises en jeu à la dissolution (liaisons H de l'eau vs interactions de London).

#### Solution
$\mathrm{I_2}$ est apolaire (molécule diatomique symétrique). Dissoudre $\mathrm{I_2}$ dans l'eau casserait des liaisons hydrogène sans compensation (seules de faibles interactions de London avec $\mathrm{I_2}$) → solubilité très faible ($0{,}33$ g/L). Dans les solvants organiques, les interactions de London sont du même ordre que dans l'eau : solubilité 50 à 750 fois plus grande (tableau).

> [!METHODE]
> « Tel dissolout tel » : un soluté apolaire dissolve mal dans un solvant polaire fortement auto-associé (eau), bien dans un solvant organique.

### Q20
> [!INDICATION]
> Sur un diagramme E–pH, le potentiel mesure le pouvoir oxydant : classer $\mathrm{I^-}$ (d.o. −I), $\mathrm{I_2}$ (0), $\mathrm{IO_3^-}$ (+V) du bas vers le haut.

#### Solution
Du bas vers le haut (figure 5, image non OCRisée) : $\mathrm{I^-}$ (d.o. $-\mathrm{I}$, espèce la plus réduite, stable aux faibles potentiels), $\mathrm{I_2}$ (d.o. 0, entre les deux droites pour $\mathrm{pH} < 9{,}2$), $\mathrm{IO_3^-}$ (d.o. $+\mathrm{V}$, stable aux hauts potentiels).

### Q21
> [!INDICATION]
> Équilibrer chaque demi-équation en milieu acide (H3O+/H2O, e−) ; appliquer Nernst avec activités 1 sauf H3O+ : E°app = E° − (0,06/n)·a·pH.

#### Solution
Couple $\mathrm{IO_3^-/I_2}$ :

$$2\,\mathrm{IO_3^-} + 12\,\mathrm{H_3O^+} + 10\,e^- \rightleftharpoons \mathrm{I_2} + 6\,\mathrm{H_2O}$$

$$E^\circ_{\mathrm{app},1} = E^\circ_1 - 0{,}072\,\mathrm{pH}$$

Couple $\mathrm{I_2/I^-}$ :

$$\mathrm{I_2} + 2\,e^- \rightleftharpoons 2\,\mathrm{I^-}, \qquad E^\circ_{\mathrm{app},2} = E^\circ_2$$

Couple $\mathrm{IO_3^-/I^-}$ :

$$\mathrm{IO_3^-} + 6\,\mathrm{H_3O^+} + 6\,e^- \rightleftharpoons \mathrm{I^-} + 3\,\mathrm{H_2O}, \qquad E^\circ_{\mathrm{app},3} = E^\circ_3 - 0{,}06\,\mathrm{pH}$$

> [!PIEGE]
> Ne pas oublier le coefficient stœchiométrique dans la loi de Nernst : $E = E° + \frac{0{,}06}{n}\log Q$ avec $n$ = nombre d'électrons de la demi-équation écrite (10, 2, 6 ici), et $Q$ fait intervenir $a(\mathrm{H_3O^+})^a$ au numérateur pour l'oxydant.

### Q22
> [!INDICATION]
> Combiner les enthalpies libres des deux couples (ΔG° = −nFE°) pour passer de IO3− à I− en passant par I2 : 12 e− au total.

#### Solution
$$12\,E^\circ_3 = 10\,E^\circ_1 + 2\,E^\circ_2$$

$$E^\circ_3 = \frac{5E^\circ_1 + E^\circ_2}{6}$$

Avec $E^\circ_1 = 1{,}20$ V, $E^\circ_2 = 0{,}54$ V (valeurs standard ; le diagramme est une image) :

$$\boxed{E^\circ_3 = \frac{5\times1{,}20+0{,}54}{6} \approx 1{,}09\ \mathrm{V}}$$

### Q23
> [!INDICATION]
> À pH 4, comparer E°app,1(4) et E°app,2 : qui oxyde qui ? Écrire la réaction entre l'oxydant IO3− et le réducteur I− (comproportionation) et vérifier le bilan avec 91,9 mmol et 18,4 mmol.

#### Solution
$E^\circ_{\mathrm{app},1}(4) = 1{,}20 - 0{,}288 = 0{,}912$ V $> 0{,}54$ V : $\mathrm{I_2}$ est l'espèce stable entre les droites → **comproportionation** :

$$\boxed{\mathrm{IO_3^-} + 5\,\mathrm{I^-} + 6\,\mathrm{H^+} \longrightarrow 3\,\mathrm{I_2} + 3\,\mathrm{H_2O}}$$

Bilan : $5\times18{,}4 = 92$ mmol de $\mathrm{I^-}$ consommés pour 18,4 mmol de $\mathrm{IO_3^-}$ : les iodures sont entièrement consommés (test négatif ✓) ; $n(\mathrm{I_2}) \approx 55$ mmol/L formés, complexés par la PVP (complexe rouge).

### Q24
> [!INDICATION]
> Le mélange IO3−/I− est instable tant que la droite IO3−/I2 domine la droite I2/I− : écrire E°app,1(pH) = E°app,2 et résoudre en pH.

#### Solution
Seuil : $E^\circ_1 - 0{,}072\,\mathrm{pH} = E^\circ_2$, soit

$$\boxed{\mathrm{pH}_{\mathrm{seuil}} = \frac{E^\circ_1 - E^\circ_2}{0{,}072} = \frac{0{,}66}{0{,}072} \approx 9{,}2}$$

Le mélange est instable (comproportionation en $\mathrm{I_2}$) pour $\mathrm{pH} < 9{,}2$ ; au-delà, $\mathrm{I^-}$ et $\mathrm{IO_3^-}$ coexistent. Le protocole (pH 4) est bien dans le domaine instable.

### Q25
> [!INDICATION]
> Quelles espèces faut-il apporter pour obtenir PVPH+ (protonation de la PVP) et I3− (I2 + I− ⇌ I3−) ?

#### Solution
Il faut **acidifier** ($\mathrm{PVP + H^+ \rightleftharpoons PVPH^+}$) et apporter des **ions iodure** ($\mathrm{I_2 + I^- \rightleftharpoons I_3^-}$) : opérations = ajout d'acide (HCl) et d'iodure de potassium (KI) en milieu aqueux.

### Q26
> [!INDICATION]
> Rôle de l'amidon (complexe d'inclusion bleu avec I2, indicateur de fin de titrage) ; demi-équation de S2O3 2− en S4O6 2− (2 e−) ; K = 10^(nΔE°/0,06).

#### Solution
L'amylose de l'empois d'amidon forme avec $\mathrm{I_2}$ un complexe d'inclusion **bleu** : indicateur de fin de réaction, ajouté vers la fin (solution jaune pâle) ; l'équivalence est à la disparition du bleu. Équation :

$$\boxed{\mathrm{I_2} + 2\,\mathrm{S_2O_3^{2-}} \longrightarrow 2\,\mathrm{I^-} + \mathrm{S_4O_6^{2-}}}$$

$\log K = \frac{2\times(0{,}54-0{,}08)}{0{,}06} \approx 15{,}3$, d'où $\boxed{K \approx 2\times10^{15}}$ : titrage très quantitatif.

### Q27
> [!INDICATION]
> À l'équivalence, n(I2) = c2·V2/2 (stœchiométrie 1:2) ; diviser par V1 = 10,0 mL.

#### Solution
$$[\mathrm{I_2}] = \frac{c_2V_2}{2V_1} = \frac{5{,}00\times10^{-2}\times16{,}4\times10^{-3}}{2\times10{,}0\times10^{-3}}$$

$$\boxed{[\mathrm{I_2}] = 4{,}10\times10^{-2}\ \mathrm{mol\cdot L^{-1}}}$$

### Q28
> [!INDICATION]
> Dans 100 mL : calculer n(I2), en déduire la masse de I2, puis la masse de PVP dans les 10,0 g de PVP-I ; diviser par 111 g/mol (monomère) et rapporter à n(I2).

#### Solution
Dans 100 mL : $n(\mathrm{I_2}) = 4{,}10\times10^{-3}$ mol, $m(\mathrm{I_2}) \approx 1{,}04$ g ; $m(\mathrm{PVP}) \approx 8{,}96$ g ; $n(\text{monomère}) = 8{,}96/111 = 8{,}07\times10^{-2}$ mol ;

$$\boxed{\frac{n(\text{monomère})}{n(\mathrm{I_2})} \approx 19{,}7 \approx 20\ \text{unités monomères par } \mathrm{I_2}}$$

### Q29
> [!INDICATION]
> Utiliser le tableau de solubilité : quel solvant organique, non miscible à l'eau, dissout bien I2 (et pas la PVP) ? Décrire l'ampoule à décanter.

#### Solution
Extraction liquide–liquide par le **cyclohexane** (27 g/L, contre 0,33 g/L dans l'eau ; l'éther marche aussi, 250 g/L) ou le dichlorométhane : agitation en ampoule à décanter, décantation — $\mathrm{I_2}$ passe dans la phase organique violette, la PVP hydrosoluble et les sels restent en phase aqueuse ; répéter, sécher ($\mathrm{Na_2SO_4}$), évaporer → $\mathrm{I_2}$ solide. Sélectivité = différence de solubilité de $\mathrm{I_2}$ (facteur $\approx 80$) et caractère hydrosoluble du complexe polymère.

#### Compléments de cours — Partie II (oxydoréduction de l'iode et titrage)

**Loi de Nernst et potentiel standard apparent.** Pour $\mathrm{Ox} + n e^- \rightleftharpoons \mathrm{Red}$, $E = E° + \frac{0{,}06}{n}\log\frac{a_{\mathrm{Ox}}}{a_{\mathrm{Red}}}$ à 298 K. En fixant les activités à 1 sauf celle de $\mathrm{H_3O^+}$, on obtient $E°_{\mathrm{app}}(\mathrm{pH}) = E° - \frac{0{,}06\,a}{n}\,\mathrm{pH}$, où $a$ est le nombre de protons échangés : droite de pente $-0{,}06\,a/n$ (Q21). Combinaison de couples : les $\Delta_r G° = -nFE°$ s'ajoutent, donc les $E°$ se combinent pondérées par les $n$ (Q22 : $E°_3 = \frac{10E°_1 + 2E°_2}{12}$).

**Diagramme $E$–pH et comproportionation.** Deux espèces d'un même élément sont en présence ; la réaction entre l'oxydant du couple supérieur et le réducteur du couple inférieur est spontanée si $E_{\text{sup}} > E_{\text{inf}}$. Si les deux droites se croisent (ici en $\mathrm{pH} \approx 9{,}2$), l'espèce intermédiaire ($\mathrm{I_2}$) n'est stable que d'un côté du point de croisement : en dessous, $\mathrm{IO_3^-}$ et $\mathrm{I^-}$ comproportionnent en $\mathrm{I_2}$ (Q23–Q24).

**Titrage redox.** À l'équivalence, les équivalents d'oxydant et de réducteur sont égaux ; la constante d'équilibre du titrage vaut $\log K = \frac{n\,\Delta E°}{0{,}06}$ ($n$ = nombre d'électrons échangés) : ici $K \approx 2\times10^{15}$, titrage net (Q26). L'indicateur (amidon + $\mathrm{I_2}$ → complexe bleu) repère la disparition de $\mathrm{I_2}$.

**Extraction liquide–liquide.** Un soluté neutre se répartit entre deux solvants non miscibles selon son coefficient de partage (rapport des solubilités) : $\mathrm{I_2}$, apolaire, passe quasi totalement dans le solvant organique (Q19, Q29).

## Partie III — Synthèse totale du (−)-FR182877

Cette partie suit la rétrosynthèse d'Evans (JACS 2003) : A (macrocycle) ← B1 + B2 (couplage de Miyaura-Suzuki) ← C. **Rappels de cours** : protection d'un alcool par un éther de silyle (TBSCl/imidazole) ; coupure oxydante d'un alcène par $\mathrm{OsO_4/NaIO_4}$ (diol → deux carbonyles) ; réactifs de Grignard (nucléophiles, sensibles à l'eau et à $\mathrm{O_2}$) ; orthoesters et transposition de Claisen [3,3] (TS chaise à 6 centres, contrôle cinétique) ; DIBAL-H (hydrure, polarité $\mathrm{Al^{\delta+}-H^{\delta-}}$) réduit un ester en aldéhyde à basse température ; RMN $^1$H : déplacement chimique, intégration, multiplicité ($^3J \approx 7$ Hz) ; aldol à l'énoate de bore (TS de Zimmerman–Traxler) ; oxydation de Dess-Martin ($\mathrm{I(V) \rightarrow I(III)}$) ; cycle catalytique de Suzuki (addition oxydante, transmétallation, élimination réductrice ; Pd 0/II) ; réactions péricycliques sous contrôle orbitalaire (recouvrement maximal entre atomes de plus grands coefficients HO/BV) ; macrolactonisation de Mukaiyama (ester activé $N$-acyloxypyridinium).

**A) Préliminaires (Q30–Q32)**

### Q30
> [!INDICATION]
> Un objet est chiral s'il n'est pas superposable à son image dans un miroir : chercher des atomes de carbone à 4 substituants différents et l'absence de plan de symétrie.

#### Solution
**Oui** : le (−)-FR182877 possède des atomes de carbone asymétriques (4 substituants différents, figure 6) et aucun élément de symétrie ; l'existence de l'énantiomère (−) le confirme.

### Q31
> [!INDICATION]
> Le signe (−) qualifie le sens de rotation du plan de polarisation (raie D du sodium) : quel appareil mesure cette rotation ?

#### Solution
(−) = **lévogyre** : rotation du plan de polarisation vers la gauche (angle négatif), à la raie D du sodium ($589$ nm), mesurée au **polarimètre** ; rotation spécifique $[\alpha]_D = \alpha/(l\cdot c) < 0$.

### Q32
> [!INDICATION]
> Méthode CIP : classer les 4 substituants de C1 (Z décroissant, puis rangs suivants), mettre le n°4 (H) derrière, lire 1→2→3 (horaire = R, antihoraire = S).

#### Solution
Raisonnement détaillé : priorités par numéro atomique du premier atome de chaque substituant, comparaisons récursives au rang suivant (liaisons multiples dédoublées) ; le substituant 4 (H) placé à l'arrière ; sens 1→2→3 horaire → $R$, antihoraire → $S$. La lecture des priorités et du sens sur la représentation 3D de la figure 6 (image non OCRisée) donne le descripteur de C1.

**B) Synthèse de C (Q33–Q46)**

### Q33
> [!INDICATION]
> Quel réactif transforme l'alcool 1 en éther silylé 2 ? Pourquoi protéger OH avant OsO4/NaIO4 et le magnésien ?

> [!INDICATION]
> Autres protections classiques d'un alcool : éther de THP (DHP/H+), éther benzylique (BnBr/NaH), ester (Ac2O).

#### Solution
1 → 2 = **protection de l'alcool** en éther de TBS ($\mathrm{TBSO-CH_2CH_2CH=CH_2}$) : l'oxygène devient inerte vis-à-vis de $\mathrm{OsO_4/NaIO_4}$ et du Grignard. Autres réactifs : DHP + acide (THP), $\mathrm{BnBr/NaH}$, $\mathrm{Ac_2O}$/pyridine.

### Q34
> [!INDICATION]
> OsO4 dihydroxyle l'alcène, NaIO4 coupe le diol en deux carbonyles : quel aldéhyde obtient-on à partir de TBSO-CH2-CH2-CH=CH2 ?

#### Solution
Coupure oxydante de la double liaison terminale :

$$\boxed{\text{3} = \mathrm{OHC-CH_2-CH_2-OTBS}}$$

Bande IR à $1720\ \mathrm{cm^{-1}}$ = $\nu(\mathrm{C=O})$ aldéhyde.

### Q35
> [!INDICATION]
> Le magnésien $\mathrm{CH_2=C(CH_3)MgBr}$ s'additionne sur le carbone carbonyle de 3 : quel alcool secondaire obtient-on ?

#### Solution
$$\boxed{\text{4} = \mathrm{CH_2=C(CH_3)-CH(OH)-CH_2-CH_2-OTBS}}$$

Bande IR large à $3400\ \mathrm{cm^{-1}}$ = $\nu(\mathrm{O-H})$.

### Q36
> [!INDICATION]
> Que fait l'eau (ou O2) sur un réactif de Grignard RMgX ?

#### Solution
$\mathrm{RMgX + H_2O \rightarrow RH + Mg(OH)X}$ (et oxydation par $\mathrm{O_2}$) : le magnésien est détruit. L'**argon** (atmosphère inerte) exclut l'humidité et le dioxygène, protégeant le réactif et le rendement.

### Q37
> [!INDICATION]
> Mécanisme : attaque du carbone δ− du C–Mg sur le carbone δ+ du carbonyle, intermédiaire alcoolate, hydrolyse. Le carbonyle est plan et les réactifs achiraux : stéréosélectivité ?

#### Solution
Attaque nucléophile du carbone magnésien sur le carbone carbonyle de 3 → alcoolate de magnésium → hydrolyse → 4. **Pas de stéréosélectivité** : carbonyle plan, deux faces équivalentes, réactifs achiraux → 4 **racémique**.

> [!PIEGE]
> L'addition d'un organomagnésien achiral sur un aldéhyde achiral donne toujours un mélange racémique (sauf auxiliaire chiral).

### Q38
> [!INDICATION]
> Catalyse acide : protonation d'un OEt de l'orthoester CH3C(OEt)3, départ d'EtOH → ion oxocarbénium, attaque de l'alcool 4. Quel est le produit 5 ?

#### Solution
Protonation d'un groupe éthoxy, départ d'éthanol → ion oxocarbénium stabilisé $\mathrm{CH_3C(OEt)=O^+}$ ; attaque de 4 → **orthoester mixte** :

$$\boxed{\text{5} = \mathrm{CH_3C(OEt)_2-O-CH(C(CH_3)=CH_2)(CH_2CH_2OTBS)}}$$

Le reflux déplace l'équilibre (élimination d'EtOH) ; l'acide est régénéré.

### Q39
> [!INDICATION]
> Après élimination d'EtOH, on a le cétène acétal CH2=C(OEt)-O-CH(R)-C(CH3)=CH2 : transposition [3,3] sigmatropique, un seul acte, TS cyclique à 6 centres en chaise. Quelles flèches tirer ?

#### Solution
Trois flèches courbes : $\pi(\mathrm{C=CH_2}) \rightarrow \mathrm{C=O}$ ; $\sigma(\mathrm{O-C_\alpha}) \rightarrow \pi(\mathrm{C_\alpha=C_\beta})$ ; $\pi(\mathrm{C_\beta=C_\gamma}) \rightarrow \sigma(\mathrm{C_\gamma-C_1})$. Produit :

$$\boxed{\text{6} = \mathrm{EtOOC-CH_2-CH_2-C(CH_3)=CH-CH_2-CH_2-OTBS}}$$

> [!METHODE]
> Transposition [3,3] (Claisen) : 6 électrons, TS chaise à 6 centres, trois flèches cycliques ; le nouveau C–C se forme entre les deux extrémités du système, la double liaison « glisse » d'une position.

### Q40
> [!INDICATION]
> Pour (R)-5, dessiner les deux TS chaises possibles (chaise et chaise retourné) : quelles positions (axiale/équatoriale) occupent R = CH2CH2OTBS et CH3 ?

#### Solution
Deux TS chaises : dans l'un, R et $\mathrm{CH_3}$ sont **équatoriaux** ; dans l'autre (retourné), ils sont axiaux.

### Q41
> [!INDICATION]
> Chaque TS chaise conduit à un isomère de la double liaison C=C de 6 : lesquels, et quelle relation stéréochimique entre eux ?

#### Solution
Les deux TS conduisent aux isomères géométriques **$(E)$ et $(Z)$** de la double liaison de 6 : ce sont des **diastéréoisomères** (de configuration).

### Q42
> [!INDICATION]
> Contrôle cinétique → le produit majoritaire vient du TS le plus bas en énergie : quelle chaise (positions des substituants) minimise les interactions 1,3-diaxiales ?

#### Solution
Le TS chaise avec **R et $\mathrm{CH_3}$ équatoriaux** est le moins encombré (pas d'interaction 1,3-diaxiale) → sous contrôle cinétique, le produit majoritaire est l'isomère où **R et $\mathrm{CH_3}$ sont en trans** sur la double liaison formée (isomère $(Z)$ au sens CIP, la chaîne $\mathrm{-CH_2CO_2Et}$ étant prioritaire sur $\mathrm{CH_3}$).

> [!PIEGE]
> Sous contrôle cinétique, ce n'est pas la stabilité du produit qui compte mais celle de l'état de transition (postulat de Hammond).

### Q43
> [!INDICATION]
> Comparer χ(Al) = 1,61 et χ(H) = 2,20 : quelle est la polarité de Al–H ? Conséquence sur le rôle de DIBAL-H ?

#### Solution
$\mathrm{Al^{\delta+}-H^{\delta-}}$ : l'hydrogène est hydrure. Le DIBAL-H est un **donneur d'hydrure (réducteur nucléophile)** ; à $-78\ °C$ et 1 éq., il réduit l'ester 6 en aldéhyde (l'intermédiaire 6' ne livre l'aldéhyde qu'à l'hydrolyse).

### Q44
> [!INDICATION]
> Mécanisme : H− attaque le carbone carbonyle de l'ester, les électrons π vont sur O qui coordonne Al. Décrire l'intermédiaire 6' (3 O + 1 Al).

#### Solution
Attaque de $\mathrm{H^-}$ sur $\mathrm{C=O}$ de 6, électrons $\pi$ sur O qui se lie à Al → intermédiaire tétraédrique neutre **6'** = $\mathrm{R-CH(OAl(iBu)_2)(OEt)}$, chélaté par les 3 oxygènes (carbonyle réduit, ester, éther silylé) et l'Al ; stable à $-78\ °C$.

### Q45
> [!INDICATION]
> À quoi sert une solution aqueuse de tartrate (sel de Seignette) lors du traitement d'un intermédiaire aluminié ?

#### Solution
Le tartrate **chélate $\mathrm{Al^{3+}}$** (complexes solubles) : hydrolyse douce des liaisons Al–O (libération de l'aldéhyde C), destruction de l'excès de DIBAL-H, et pas de précipité d'$\mathrm{Al(OH)_3}$.

### Q46
> [!INDICATION]
> C = ester 6 réduit en aldéhyde : structure OHC-CH2-CH2-C(CH3)=CH-CH2-CH2-OTBS. Attribuer chaque signal RMN (9,76 ; 5,18 ; 3,57 ; 2,52 ; 2,33 ; 2,22 ; 1,64 ; 0,89 ; 0,05 ppm) en suivant la chaîne et les couplages 3J ≈ 7 Hz.

#### Solution
$\mathrm{C} = \mathrm{OHC-CH_2-CH_2-C(CH_3)=CH-CH_2-CH_2-OTBS}$ ; attribution :

| $\delta$ (ppm) | multiplicité | intégration | attribution |
|---|---|---|---|
| 9,76 | s | 1H | $\mathrm{H-C=O}$ |
| 5,18 | t, $J=7{,}6$ Hz | 1H | $\mathrm{=CH-}$ |
| 3,57 | t, $J=7{,}3$ Hz | 2H | $\mathrm{CH_2-OTBS}$ |
| 2,52 | t, $J=7{,}3$ Hz | 2H | $\mathrm{CH_2-CHO}$ |
| 2,33 | t, $J=7{,}3$ Hz | 2H | $\mathrm{CH_2-C(CH_3)=}$ |
| 2,22 | dt, $J=7{,}3;7{,}6$ Hz | 2H | $\mathrm{CH_2}$ allylique ($\mathrm{=CH-CH_2-CH_2O}$) |
| 1,64 | s | 3H | $\mathrm{CH_3-C=}$ |
| 0,89 | s | 9H | $\mathrm{C(CH_3)_3}$ (TBS) |
| 0,05 | s | 6H | $\mathrm{Si(CH_3)_2}$ (TBS) |

IR : $2929$ et $1727\ \mathrm{cm^{-1}}$ = $\nu(\mathrm{C-H})$ et $\nu(\mathrm{C=O})$.

> [!METHODE]
> En RMN, commencer par les signaux « signatures » (aldéhyde ~9–10 ppm, vinylique ~5 ppm, CH2-O ~3,5 ppm, TBS 0,9/0,05 ppm), puis dérouler la chaîne par les couplages.

**C) Synthèse de B2 (Q47–Q51)**

### Q47
> [!INDICATION]
> Bu2BOTf + Et3N sur 7 → énoate de bore (Z) ; ajout de l'aldéhyde C à −78 °C : addition aldol via TS de Zimmerman–Traxler (chaise à 6 centres). Rôle de Bu2BOTf ?

#### Solution
Formation de l'**énoate de bore** de 7 (géométrie $Z$) ; addition sur C via le TS de Zimmerman–Traxler → alcoolate de bore → hydrolyse (pH 7) → 8, β-hydroxycarbonylé (IR $3500\ \mathrm{cm^{-1}}$), stéréoisomériquement pur. Rôle de $\mathrm{Bu_2BOTf}$ : acide de Lewis formant l'énolate de bore (géométrie fixée, TS organisé).

### Q48
> [!INDICATION]
> Pourquoi former l'énolate complètement (Bu2BOTf puis Et3N à 0 °C) avant d'ajouter l'aldéhyde, et pourquoi refroidir à −78 °C ensuite ?

#### Solution
L'énolate est formé quantitativement à $0\ °C$ **avant** l'ajout de l'aldéhyde C (évite l'autocondensation de 7 et les réactions parasites) ; le refroidissement à $-78\ °C$ fige ensuite la sélectivité (TS chaise organisé, peu de réactions secondaires).

### Q49
> [!INDICATION]
> Compter les liaisons de l'iode dans le périodinane (DMP) et dans sa forme réduite : degrés d'oxydation ?

#### Solution
DMP : iode **$+$V** (périodinane hypervalent) ; DMPr (forme réduite) : **$+$III**.

### Q50
> [!INDICATION]
> Quel type de fonction le DMP oxyde-t-il, sélectivement et à froid ?

#### Solution
Oxydant doux et sélectif : il oxyde l'alcool primaire 9 en **aldéhyde 10** ($\mathrm{I(V) \rightarrow I(III)}$, 2 e−), sans toucher aux autres fonctions.

### Q51
> [!INDICATION]
> Bilan : 9 + DMP → 10 + DMPr ; préciser les conditions.

#### Solution
$$\boxed{\mathrm{R-CH_2OH} + \mathrm{DMP} \longrightarrow \mathrm{R-CHO} + \mathrm{DMPr}}$$

($\mathrm{CH_2Cl_2}$, $0\ °C$, atmosphère inerte ; acide acétique libéré.)

**D) Synthèse de A (Q52–Q56)**

### Q52
> [!INDICATION]
> Type de catalyse (métal de transition en solution = homogène) ; suivre le degré d'oxydation du Pd dans le cycle : 0 → +II (addition oxydante) → +II (transmétallation) → 0 (élimination réductrice).

#### Solution
**Catalyse homogène au palladium**. Int.1 = $\mathrm{Pd(0)L_2}$ ($d^{10}$) ; addition oxydante de Ar–X → Int.2 = $\mathrm{Pd(II)}$ ($d^8$) ; transmétallation (boronate + base) → Int.3 = $\mathrm{Pd(II)}$ diaryle ; élimination réductrice → Ar–Ar' + $\mathrm{Pd(0)}$ régénéré. Étapes : **addition oxydante, transmétallation, élimination réductrice**.

### Q53
> [!INDICATION]
> Écrire les deux formes mésomères du diazoacétate : diazo (N=N) et carbénique (C−/N+≡N).

#### Solution
$$\mathrm{EtOOC-CH=N^+=N^- \;\leftrightarrow\; EtOOC-CH^--N^+ \equiv N}$$

### Q54
> [!INDICATION]
> Deux étapes : (1) SnCl2 (acide de Lewis) active l'aldéhyde, le carbone diazo attaque → alcoolate diazonium ; (2) migration 1,2 de H + départ de N2 (gaz) → β-cétoester. Rôle de SnCl2 ?

#### Solution
(1) $\mathrm{SnCl_2}$ coordonne l'aldéhyde ; attaque du carbone diazo → $\mathrm{R-CH(O^-)-CH(N_2^+)COOEt}$ ; (2) migration 1,2 de H avec départ de $\mathrm{N_2}$ (le gaz) → β-cétoester :

$$\boxed{\mathrm{R-CHO + N_2CHCOOEt \xrightarrow{SnCl_2} R-CO-CH_2-COOEt + N_2\uparrow}}$$

$\mathrm{SnCl_2}$ = catalyseur acide de Lewis (régénéré).

### Q55
> [!INDICATION]
> 12 = 11 déprotégé (OH libéré) puis oxydé par Sarett (CrO3/pyridine : alcool primaire → aldéhyde) : quelles fonctions porte 12 ?

#### Solution
$$\boxed{\text{12} = \mathrm{OHC-(fragment)-CO-CH_2-COOEt}\ \text{(aldéhyde + β-cétoester)}}$$

(structure détaillée sur le schéma de l'énoncé, image non OCRisée.)

### Q56
> [!INDICATION]
> Cs2CO3 déprotonne le CH2 actif du β-cétoester ; l'énolate attaque l'aldéhyde intramoléculairement (aldol) puis déshydratation → énone macrocyclique. Pourquoi tant de THF ? Et le gaz après HCl ?

#### Solution
Énolate du β-cétoester → **aldol intramoléculaire** → β-hydroxy-ester → déshydratation ($E_{1cb}$) → énone conjuguée macrocyclique **A**. La **haute dilution** (grand volume de THF) favorise la cyclisation intramoléculaire sur l'oligomérisation intermoléculaire. Le gaz après HCl est $\mathrm{CO_2}$ ($\mathrm{Cs_2CO_3 + 2HCl \rightarrow 2CsCl + CO_2\uparrow + H_2O}$). A, non isolable, → 13 spontanément.

> [!METHODE]
> Cyclisation intramoléculaire d'une molécule « flexible » : toujours travailler en haute dilution pour défavoriser les réactions intermoléculaires (polymérisation).

**E) Synthèse du (−)-FR182877 (Q57–Q64)**

### Q57
> [!INDICATION]
> A → 13 : transformation spontanée d'un système π conjugué en polycycle, impliquant les orbitales frontières (tableau de coefficients HO/BV) : quel type de réaction ?

#### Solution
**Réaction péricyclique** (cyclisation intramoléculaire : électrocyclisation/cycloaddition) du système $\pi$ de A → polycycle 13, sous contrôle orbitalaire.

### Q58
> [!INDICATION]
> Sous contrôle orbitalaire, la liaison se forme là où |c_HO × c_BV| est maximal : calculer les produits pour C12/C9 (HO) × C3/C5 (BV) avec le tableau de coefficients.

#### Solution
HO max en C12 ($-0{,}48$) et C9 ($0{,}38$) ; BV max en C3 ($-0{,}56$) et C5 ($0{,}51$). Produit max pour **C12–C3** ($0{,}27$) : le premier cycle formé est celui de la **liaison C3–C12** (seconde liaison C5–C9) : cycle à 6 centres entre l'énone ($\mathrm{O_1-C_3=C_4-C_5}$) et le diène ($\mathrm{C_9\dots C_{12}\dots C_{14},C_{15}}$).

### Q59
> [!INDICATION]
> Ce résultat était-il prévisible ? Penser à la théorie des orbitales frontières (recouvrement maximal aux atomes de plus grands coefficients) et aux règles de Woodward–Hoffmann.

#### Solution
**Oui** : la théorie des orbitales frontières prévoit la liaison là où le recouvrement HO–BV est maximal — précisément C3/C12 d'après les coefficients Hückel fournis — et la réaction thermique est autorisée (voie suprafaciale, Woodward–Hoffmann). Le calcul suffisait à prédire le premier cycle formé.

### Q60
> [!INDICATION]
> 14 + KOH (THF) puis hydrolyse : saponification d'une lactone → quelle forme ouverte obtient-on (15) ?

#### Solution
15 = **hydroxy-acide** (forme ouverte de la lactone 14) : $\mathrm{HOOC-(fragment)-OH}$, utilisé sans purification. (Structure sur la figure de l'énoncé, image non OCRisée.)

### Q61
> [!INDICATION]
> Mécanisme de saponification d'une lactone : attaque de OH− sur le carbonyle, ouverture du cycle (clivage de la liaison acyle C–O), protonation après hydrolyse.

#### Solution
$\mathrm{OH^-}$ attaque le carbone carbonyle de la lactone 14 → intermédiaire tétraédrique → **ouverture du cycle** (clivage $\mathrm{C_{acyle}-O}$) → carboxylate + alcoolate ; hydrolyse acide → **hydroxy-acide 15**.

### Q62
> [!INDICATION]
> Le carboxylate RCOO− attaque le C2 du 2-chloro-1-méthylpyridinium (réactif de Mukaiyama) : intermédiaire de Meisenheimer, départ de Cl− → paire d'ions. Formule du cation ?

#### Solution
$\mathrm{HCO_3^-}$ déprotonne $\mathrm{RCOOH}$ ; $\mathrm{RCOO^-}$ attaque le C2 du 2-chloro-1-méthylpyridinium → intermédiaire de Meisenheimer → départ de $\mathrm{Cl^-}$ → paire d'ions : cation **$N$-acyloxy-1-méthylpyridinium** $\mathrm{R-C(=O)-O-N^+(CH_3)(C_5H_4)}$, de formule $\mathrm{RC_7O_2H_7N^+}$, et $\mathrm{Cl^-}$.

### Q63
> [!INDICATION]
> À quoi sert d'activer RCOOH en sel de N-acyloxypyridinium avant la cyclisation ?

#### Solution
Le réactif de Mukaiyama **active l'acide carboxylique** (ester activé) : la 1-méthyl-2-pyridone est un excellent groupe partant, ce qui permet la **macrolactonisation intramoléculaire** en conditions douces ($\mathrm{KHCO_3}$, $\mathrm{CH_2Cl_2}$ dégazé, 24 h) → macrolactone (−)-FR182877.

### Q64
> [!INDICATION]
> Dernier mécanisme : l'alcool de 15 attaque le carbonyle de l'ester activé (ion N-acyloxypyridinium) → intermédiaire tétraédrique → départ de la 1-méthyl-2-pyridone → macrolactone.

#### Solution
L'alcool de 15 (alcoolate formé par $\mathrm{HCO_3^-}$) attaque le carbonyle de l'ester activé → intermédiaire tétraédrique → départ de la **1-méthyl-2-pyridone** → fermeture de la macrolactone :

$$\boxed{\text{15} + \text{Mukaiyama} \longrightarrow \text{(-)-FR182877} + \text{1-méthyl-2-pyridone}}$$

#### Compléments de cours — Partie III (chimie organique de synthèse)

**Protection des alcools.** Un alcool est protégé en éther de silyle (TBSCl + imidazole) pour survivre à une coupure oxydante ou à un organométallique ; il est déprotégé par $\mathrm{F^-}$ (TBAF). Autres groupes protecteurs usuels : THP (DHP/H+), benzyle (BnBr/NaH), acétate (Q33).

**Coupure oxydante et organomagnésiens.** $\mathrm{OsO_4}$ dihydroxyle un alcène, $\mathrm{NaIO_4}$ coupe le 1,2-diol en deux carbonyles (Q34). Les réactifs de Grignard $\mathrm{RMgX}$ sont des nucléophiles carbonés puissants, détruits par l'eau et $\mathrm{O_2}$ (d'où l'argon) ; leur addition sur un aldéhyde donne un alcool secondaire, racémique si tout est achiral (Q35–Q37).

**Transposition de Claisen [3,3].** Un orthoester d'alcool allylique est transformé en cétène acétal (perte d'alcool), qui se réarrange en un seul acte élémentaire via un TS chaise à 6 centres : trois flèches cycliques, nouvelle liaison C–C aux extrémités, la double liaison glisse d'une position (Q38–Q39). Deux TS chaises diastéréoisomères conduisent à deux produits diastéréoisomères (E/Z ici) ; sous contrôle cinétique, le TS le moins encombré (substituants équatoriaux) l'emporte (Q40–Q42).

**Réductions et oxydations douces.** DIBAL-H (liaison $\mathrm{Al^{\delta+}-H^{\delta-}}$, hydrure) réduit un ester en aldéhyde à $-78\ °C$ et 1 éq. (intermédiaire aluminié hydrolysé par une solution de tartrate, sel de Seignette) (Q43–Q45). Le périodinane de Dess-Martin ($\mathrm{I(V) \rightarrow I(III)}$) oxyde sélectivement un alcool primaire en aldéhyde (Q49–Q51).

**Spectroscopie RMN $^1$H.** Le déplacement chimique renseigne sur l'environnement (aldéhyde 9–10 ppm, vinylique 5–6, CH2–O 3,5–4, TMS/TBS 0–1) ; l'intégration donne le nombre de H ; la multiplicité résulte des couplages $^3J \approx 6$–8 Hz entre voisins (singulet, doublet, triplet, doublet de triplets…) (Q46).

**Catalyse au palladium (Miyaura-Suzuki).** Cycle : $\mathrm{Pd(0)L_2}$ → addition oxydante de Ar–X ($\mathrm{Pd(II)}$) → transmétallation avec $\mathrm{Ar'B(OH)_2}$ activé par la base ($\mathrm{Pd(II)}$ diaryle) → élimination réductrice → Ar–Ar' + $\mathrm{Pd(0)}$ (Q52).

**Réactions péricycliques et contrôle orbitalaire.** Une réaction péricyclique (cycloaddition, électrocyclisation, transposition sigmatropique) passe par un TS cyclique où les orbitales frontières interagissent ; les nouvelles liaisons se forment préférentiellement entre atomes de plus grands coefficients $|c_{\mathrm{HO}} \cdot c_{\mathrm{BV}}|$ (Q57–Q59). Règles de Woodward–Hoffmann : la voie thermique suprafaciale est autorisée.

**Macrocyclisations.** Aldol intramoléculaire en haute dilution (Q56) ; macrolactonisation de Mukaiyama : l'acide est activé en sel de $N$-acyloxypyridinium (réactif de Mukaiyama = 2-chloro-1-méthylpyridinium), l'alcool attaque le carbonyle activé et la 1-méthyl-2-pyridone part (Q62–Q64).

## Bilan

**Méthodes à retenir** :

- **Structure et stéréochimie** : Lewis + charges formelles + mésomérie ; VSEPR ($\mathrm{AX_mE_n}$, le doublet non liant comprime les angles) ; projections de Newman et angle de torsion ; chiralité = conformères chiraux non interconvertibles (Q1–Q11).
- **Cinétique formelle** : AEQS sur un intermédiaire ($v = \frac{k_1k_2}{k_{-1}+k_2}[A][B]$), pseudo-premier ordre en présence d'un large excès ($-d\ln[O_3]/dt = k_3 + k_4[\mathrm{DMS}]_0$), droite ordonnée $k_3$ / pente $k_4$ ; piège à radicaux (cyclohexane) pour valider une constante cinétique (Q12–Q17).
- **Oxydoréduction de l'iode** : demi-équations, $E^\circ_{\mathrm{app}} = E° - \frac{0{,}06\,a}{n}\mathrm{pH}$, combinaison des $E°$ ($E°_3 = \frac{5E°_1+E°_2}{6}$), comproportionation pour $\mathrm{pH} < 9{,}2$, titrage au thiosulfate ($K = 10^{n\Delta E°/0{,}06} \approx 2\times10^{15}$), extraction liquide–liquide par différence de solubilité (Q18–Q29).
- **Chimie organique de synthèse** : protection (TBS), coupure oxydante $\mathrm{OsO_4/NaIO_4}$, Grignard (argon, racémique sur aldéhyde), orthoester + Claisen [3,3] (TS chaise, contrôle cinétique → substituants équatoriaux), DIBAL-H (hydrure, ester → aldéhyde à −78 °C), RMN (signatures puis couplages), aldol au bore (Zimmerman–Traxler), Dess-Martin ($\mathrm{I(V)\rightarrow III}$), Suzuki (Pd 0/II : AO/TM/ER), diazoacétate + SnCl2 (N2), aldol intramoléculaire en haute dilution, réaction péricyclique sous contrôle orbitalaire (liaison entre atomes de plus grands coefficients HO/BV), macrolactonisation de Mukaiyama (Q30–Q64).

**Pré-requis à revoir** : VSEPR et mésomérie ; Nernst et diagrammes E–pH ; mécanismes réactionnels (additions nucléophiles, [3,3], saponification) ; spectroscopie RMN $^1$H ; catalyse organométallique ; orbitales frontières.

**Questions classiques transposables** : Q2 (VSEPR de l'ozone), Q4 (chiralité conformationnelle), Q13 (AEQS), Q14 (pseudo-ordre), Q22–Q24 (E–pH de l'iode), Q26–Q27 (titrage redox), Q34–Q37 (coupure oxydante + Grignard), Q39–Q42 (Claisen), Q46 (RMN), Q52 (cycle de Suzuki), Q58 (contrôle orbitalaire), Q62–Q64 (Mukaiyama).

**Limites** : les questions appuyées sur des documents images non OCRisés (figures 1, 2, 3, 5, 6, 7, schémas réactionnels, modèle A') ont été traitées par la méthode, avec les valeurs déduites du texte (tableau 1, tableau 2, spectre RMN textuel, potentiels standard usuels) ; les lectures graphiques et descripteurs dépendant des schémas sont signalés dans la revue.
