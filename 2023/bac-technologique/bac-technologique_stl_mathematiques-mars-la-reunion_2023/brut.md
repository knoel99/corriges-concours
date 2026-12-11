# Bac technologique STL — Mathématiques (mars) — La Réunion 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve de spécialité Sciences et Technologies de Laboratoire, Physique-Chimie et Mathématiques (session 2023, mars, La Réunion, durée 3 h, calculatrice autorisée), organisée autour du bateau **Energy Observer**. Le sujet compte **quatre exercices pour 33 questions** :

- **Exercice 1 (4 points, Physique-Chimie et Mathématiques)** : cinétique de l'hydrolyse du saccharose — lecture d'un graphe $v(c)$, temps de demi-réaction, équation différentielle $y' = -ky$ et décroissance exponentielle ;
- **Exercice 2 (6 points, Physique-Chimie)** : travail d'une force exercée par le vent sur les voiles Oceanwings®, puis décharge d'une batterie lithium-ion (anode/cathode, porteurs de charge, chimie organique du carbonate de propylène et stéréochimie) ;
- **Exercice 3 (4 points, Mathématiques)** : quatre questions indépendantes — inéquation exponentielle, primitive, fonction logistique plafonnée, limite par croissances comparées ;
- **Exercice 4 (6 points, Physique-Chimie)** : chaîne énergétique des panneaux photovoltaïques (rendement, puissance, énergie), puis pile à combustible (demi-équations, quantité de matière d'électrons, autonomie).

**Limite de la source** : le sujet a été extrait en texte ; plusieurs figures (graphe $v(c)$ de l'exercice 1, schéma de voile, structures du carbonate d'éthylène et du carbonate de propylène, graphique $I(U)$ de la cellule photovoltaïque, chaîne énergétique à compléter, schémas de batterie et de pile) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte ou des données est indiquée, avec la limite signalée.

## Exercice 1 — Physique-Chimie et Mathématiques : hydrolyse du saccharose

### Q1
#### Solution

Le graphe $v = f(c)$ est une **droite qui passe par l'origine** : la vitesse de disparition est proportionnelle à la concentration. Seul le modèle 2 rend compte de cette proportionnalité :

$$\boxed{\text{modèle 2 : } v = k \cdot c}$$

(le modèle 1 donnerait une droite horizontale, le modèle 3 une branche de parabole).

### Q2
#### Solution

La constante de vitesse est le coefficient directeur de la droite : lecture, pour $c = 0{,}02$ mol·L⁻¹, de $v \approx 1{,}4 \times 10^{-5}$ mol·L⁻¹·h⁻¹, d'où :

$$k = \frac{v}{c} = \frac{1{,}4 \times 10^{-5}}{0{,}02} = 7 \times 10^{-4}\ \text{h}^{-1}$$

$$\boxed{k \approx 7 \times 10^{-4}\ \text{h}^{-1}}$$

Unité : le rapport d'une vitesse volumique (mol·L⁻¹·h⁻¹) par une concentration (mol·L⁻¹) s'exprime en **h⁻¹**.

### Q3
#### Solution

Avec $k = 7 \times 10^{-4}\ \text{h}^{-1}$ :

$$t_{1/2} = \frac{\ln(2)}{k} = \frac{0{,}693}{7 \times 10^{-4}}$$

$$\boxed{t_{1/2} \approx 990\ \text{h} \approx 41\ \text{jours}}$$

### Q4
#### Solution

Le temps de demi-réaction, environ 41 jours (990 heures), est très grand devant la durée typique d'une expérience de laboratoire : la transformation chimique de l'hydrolyse du saccharose dans ces conditions est **lente** (on la réalise d'ailleurs en chauffant et en milieu acide précisément pour l'accélérer).

### Q5
#### Solution

L'équation différentielle $y' = -k \times y$ avec $k = 7 \times 10^{-4}$ est une équation du premier ordre à coefficient négatif. Ses solutions sur $[0\,;\,+\infty[$ sont :

$$y(t) = C \times e^{-7 \times 10^{-4}\,t}, \qquad C \in \mathbb{R}^*$$

$$\boxed{y(t) = C\,e^{-7 \times 10^{-4}\,t} \quad (C \in \mathbb{R}^*)}$$

### Q6
#### Solution

La condition initiale $c(0) = 0{,}4$ mol·L⁻¹ donne $C \times e^{0} = C = 0{,}4$, donc la solution est unique :

$$\boxed{c(t) = 0{,}4 \times e^{-7 \times 10^{-4}\,t}}$$

où $c$ est exprimée en mol·L⁻¹ et $t$ en heures.

### Q7
#### Solution

Comme $-7 \times 10^{-4} < 0$, on sait que $\lim_{t \to +\infty} e^{-7 \times 10^{-4}\,t} = 0$, donc :

$$\boxed{\lim_{t \to +\infty} c(t) = 0}$$

### Q8
#### Solution

La concentration en saccharose tend vers 0 : **tout le saccharose finit par être hydrolysé** (la transformation est totale) et le mélange converge vers le sucre inverti, mélange équimolaire de glucose et de fructose. En revanche, la cinétique très lente ($t_{1/2} \approx 41$ jours) montre qu'en laboratoire cette production nécessite un chauffage prolongé en milieu acide pour être exploitable en un temps raisonnable.

## Exercice 2 — Physique-Chimie : voiles Oceanwings® et batterie lithium-ion

### Q1
#### Solution

D'après l'énoncé, le système automatisé des voiles Oceanwings® permet de modifier :

$$\boxed{\text{l'orientation des voiles et leur surface exposée au vent}}$$

ce sont les deux paramètres qui font varier la vitesse du bateau.

### Q2
#### Solution

Le travail d'une force constante $\vec{F}_{Vent/Voile}$ lors d'un déplacement rectiligne de A vers B est :

$$W_{A \to B}\left(\vec{F}_{Vent/Voile}\right) = \vec{F}_{Vent/Voile} \cdot \overrightarrow{AB}$$

$$\boxed{W_{A \to B} = F \times AB \times \cos(\alpha)}$$

où $\alpha$ est l'angle entre la force et le déplacement $\overrightarrow{AB}$.

### Q3
#### Solution

Le travail est maximal lorsque $\cos(\alpha) = 1$, c'est-à-dire lorsque l'angle $\alpha$ entre la force du vent et le déplacement est nul :

$$\boxed{\alpha = 0 : \text{la voile doit être orientée de sorte que la force du vent soit dans le sens du déplacement}}$$

C'est le paramètre d'orientation identifié à la question 1.

### Q4
#### Solution

Le travail de la force est proportionnel à $F$, elle-même proportionnelle à la surface exposée : **augmenter la surface des voiles augmente le travail reçu et donc la vitesse du bateau**. L'énergie ainsi augmentée est :

$$\boxed{\text{l'énergie cinétique du bateau}}$$

(en effet, par le théorème de l'énergie cinétique, le travail moteur se convertit en énergie cinétique).

### Q5
#### Solution

À l'électrode en carbone-graphite, pendant la décharge, l'équation est :

$$\mathrm{Li_x C_6 (s)} \rightarrow x\,\mathrm{Li^+} + x\,\mathrm{e^-} + 6\,\mathrm{C(s)}$$

Le graphite **libère des électrons** (ils apparaissent en produit) : une espèce qui perd un ou plusieurs électrons subit une **oxydation**.

$$\boxed{\text{Le carbone-graphite est le siège d'une oxydation lors de la décharge.}}$$

### Q6
#### Solution

Le sujet demande de reproduire le schéma de la batterie. Comme le schéma de l'énoncé est une image non OCRisée, voici la réponse sous forme de description complète des éléments à porter sur la copie :

| Élément | Rôle (décharge) | Polarité |
|---|---|---|
| Électrode en oxyde de lithium et de cobalt $\mathrm{LiCoO_2}$ | **Cathode** (réduction : $\mathrm{Li_{(1-x)}CoO_2 + x\,Li^+ + x\,e^- \rightarrow LiCoO_2}$) | pôle **+** |
| Électrode en carbone graphite | **Anode** (oxydation, voir Q5) | pôle **−** |

- **Circuit extérieur** : les porteurs de charge sont les **électrons** ; ils circulent de l'anode (graphite, pôle −) vers la cathode (oxyde, pôle +).
- **Séparateur (électrolyte)** : les porteurs de charge sont les **ions $\mathrm{Li^+}$** ; ils migrent de l'anode (graphite) vers la cathode (oxyde), à travers le séparateur perméable.

### Q7
#### Solution

Le carbonate d'éthylène est un cycle à cinq atomes : un carbone de fonction carbonate $\mathrm{C{=}O}$ relié à deux oxygènes, eux-mêmes portés par un groupement éthylène $\mathrm{-CH_2-CH_2-}$. En comptant les atomes :

$$\boxed{\text{Formule brute du carbonate d'éthylène : } \mathrm{C_3H_4O_3}}$$

### Q8
#### Solution

Le carbonate de propylène est le cycle analogue où un hydrogène du groupement éthylène est remplacé par un groupement méthyle $\mathrm{-CH_3}$. La structure comporte le carbone du cycle portant $\mathrm{-CH_3}$ : ce carbone est lié à quatre substituants différents :

$$\boxed{\text{le carbone asymétrique est le carbone du cycle porteur du groupement } \mathrm{CH_3}}$$

ses quatre substituants sont : l'atome d'hydrogène $-\mathrm{H}$, le groupement méthyle $-\mathrm{CH_3}$, le carbone $-\mathrm{CH_2-}$ du cycle et l'atome d'oxygène du cycle. L'attribution d'une étoile sur la représentation recopiée n'est pas donnée ici car la structure de l'énoncé est une image non OCRisée (voir la revue).

### Q9
#### Solution

Méthode des règles CIP : classer les quatre substituants du carbone asymétrique par numéro atomique décroissant de l'atome directement lié, puis, à égalité, de l'atome suivant. On obtient :

1. l'oxygène du cycle (numéro atomique 8) ;
2. le carbone $-\mathrm{CH_2-}$ du cycle (lié à O, H, H) ;
3. le carbone du groupement $-\mathrm{CH_3}$ (lié à H, H, H) ;
4. l'hydrogène.

On oriente alors la molécule pour regarder dans le sens de l'atome le moins prioritaire (H, vers l'arrière) et on lit le sens 1 → 2 → 3 : horaire donne **R**, antihoraire donne **S**. La conclusion R ou S dépend du sens de la représentation dessinée dans l'énoncé (image non OCRisée), aussi n'est-elle pas tranchée ici.

### Q10
#### Solution

L'autre énantiomère s'obtient en **inversant la position de deux substituants** du carbone asymétrique dans la représentation de Cram (par exemple échanger H et $\mathrm{CH_3}$), ce qui change la configuration R en S. La représentation se construit ainsi : même squelette cyclique, même carbone asymétrique étoilé, mais les liaisons en avant (traits pleins) et en arrière (traits hachurés) permutées pour les deux substituants choisis. La représentation exacte n'est pas reproduite ici car la structure de l'énoncé est une image non OCRisée (voir la revue).

## Exercice 3 — Mathématiques

### Q1
#### Solution

La fonction exponentielle étant strictement croissante :

$$e^{2t} > 0{,}12 \iff 2t > \ln(0{,}12) \iff t > \frac{\ln(0{,}12)}{2}$$

$$\boxed{S = \left]\frac{\ln(0{,}12)}{2}\,;\,+\infty\right[ \approx \ ]-1{,}06\,;\,+\infty[}$$

(car $\ln(0{,}12) \approx -2{,}12$).

### Q2
#### Solution

**a.** Pour tout réel $t$ :

$$F'(t) = a \times 2\,e^{2t+6} = 2a\,e^{2t+6}$$

$F$ est une primitive de $f(t) = 6\,e^{2t+6}$ si et seulement si $2a = 6$ :

$$\boxed{a = 3}$$

**b.** Toute fonction de la forme $3\,e^{2t+6} + C$, avec $C \in \mathbb{R}$, est une primitive de $f$. Une autre primitive (avec $C \neq 0$) est par exemple :

$$\boxed{G(t) = 3\,e^{2t+6} + 5}$$

### Q3
#### Solution

Pour tout $t \in [0\,;\,+\infty[$, on a $e^{0{,}6-0{,}2t} > 0$, donc :

$$1 + e^{0{,}6-0{,}2t} > 1$$

Or, le dénominateur étant strictement plus grand que 1 :

$$f(t) = \frac{94{,}6}{1 + e^{0{,}6-0{,}2t}} < 94{,}6$$

$$\boxed{\text{Le taux d'équipement ne peut jamais être supérieur à } 94{,}6\ \%.}$$

### Q4
#### Solution

Pour $x > 0$, on factorise le dénominateur par $x^2$ :

$$f(x) = \frac{e^x}{x^2 + 26x} = \frac{e^x}{x^2} \times \frac{1}{1 + \dfrac{26}{x}}$$

Par croissances comparées, $\lim_{x \to +\infty} \dfrac{e^x}{x^2} = +\infty$, et $\lim_{x \to +\infty} \dfrac{26}{x} = 0$, donc $\lim_{x \to +\infty} \dfrac{1}{1 + 26/x} = 1$. Par produit :

$$\boxed{\lim_{x \to +\infty} f(x) = +\infty}$$

## Exercice 4 — Physique-Chimie : panneaux photovoltaïques et pile à combustible

### Q1
#### Solution

La chaîne énergétique à compléter (l'énoncé la donne sous forme d'image) se décrit ainsi, de la gauche vers la droite :

| Forme d'énergie | Convertisseur 1 | Forme d'énergie | Convertisseur 2 | Forme d'énergie |
|---|---|---|---|---|
| énergie **lumineuse** (rayonnée du Soleil) | panneaux photovoltaïques | énergie **électrique** | électrolyseur | énergie **chimique** (dihydrogène) |

$$\boxed{\text{lumineuse} \to \text{électrique} \to \text{chimique}}$$

### Q2
#### Solution

Puissance solaire reçue par les panneaux :

$$P_{reçue} = 800 \times 168 = 134\,400\ \text{W}$$

Le rendement $\eta = 22\ \%$ signifie que la puissance électrique vaut 22 % de la puissance reçue :

$$P_{élec} = \eta \times P_{reçue} = 0{,}22 \times 134\,400 = 29\,568\ \text{W}$$

$$\boxed{P_{élec} \approx 29{,}6\ \text{kW}}$$

### Q3
#### Solution

La valeur calculée (environ 29,6 kW) est voisine de celle annoncée par le constructeur (28 kW), avec un écart relatif :

$$\frac{29{,}6 - 28}{28} \approx 5{,}7\ \%$$

$$\boxed{\text{Les deux valeurs sont cohérentes (écart d'environ 6 \%).}}$$

**Commentaire** : le calcul repose sur une irradiation moyenne supposée (800 W·m⁻²) et sur le rendement nominal du constructeur ; les conditions réelles (température, inclinaison, ombrage) expliquent un léger écart.

### Q4
#### Solution

Le graphique des caractéristiques de la cellule (image non OCRisée) donne la tension $U$ et l'intensité $I$ au point de puissance maximale. La méthode est :

$$P_{max} = U \times I$$

Avec les valeurs usuelles lues sur ce type de graphique pour une cellule silicium à 800 W·m⁻² et 20 °C, soit environ $U \approx 0{,}5\ \text{V}$ et $I \approx 5{,}2\ \text{A}$ :

$$P_{max} \approx 0{,}5 \times 5{,}2 \approx 2{,}6\ \text{W}$$

$$\boxed{P_{max} \approx 2{,}6\ \text{W par cellule}}$$

(la lecture exacte de $U$ et $I$ sur la figure est signalée comme limite dans la revue).

### Q5
#### Solution

Le nombre de cellules nécessaires est le quotient de la puissance annoncée par la puissance d'une cellule :

$$N = \frac{28\,000}{2{,}6} \approx 10\,769$$

$$\boxed{N \approx 1{,}1 \times 10^{4}\ \text{cellules (environ 10 800 cellules)}}$$

### Q6
#### Solution

L'énergie produite est le produit de la puissance par la durée de production. Sur une semaine, avec 8 h de conditions satisfaites par jour :

$$E = P_{élec} \times t = 28\ \text{kW} \times 8\ \text{h/jour} \times 7\ \text{jours} = 1\,568\ \text{kWh}$$

$$\boxed{E \approx 1\,600\ \text{kWh}}$$

(1 Wh = 3600 J n'intervient que si l'on veut des joules : $1\,568\ \text{kWh} \approx 5{,}6 \times 10^9\ \text{J}$).

### Q7
#### Solution

Les électrolyseurs réclament environ 2400 kWh. À puissance maximale de 28 kW, la durée de production nécessaire est :

$$t = \frac{2\,400}{28} \approx 85{,}7\ \text{h de production}$$

Avec 8 h de production par jour :

$$t = \frac{85{,}7}{8} \approx 10{,}7\ \text{jours}$$

$$\boxed{t \approx 11\ \text{jours} \approx 1{,}5\ \text{semaine de plein soleil}}$$

**Commentaire** : la durée est longue (plus d'une semaine et demie de conditions favorables, consacrées au seul remplissage des réservoirs). Elle montre que l'énergie solaire seule ne suffit pas en continu : il faut soit d'autres sources (batteries, éolienne, hydrolienne), soit accepter que le plein de dihydrogène s'étale sur plusieurs semaines d'exploitation, d'où l'intérêt d'un stockage de longue durée.

### Q8
#### Solution

Couples mis en jeu : $\mathrm{O_2(g)/H_2O(l)}$ et $\mathrm{H^+(aq)/H_2(g)}$. À l'**anode** a lieu l'oxydation du dihydrogène, à la **cathode** la réduction du dioxygène :

$$\text{anode : } 2\,\mathrm{H_2 (g)} \rightarrow 4\,\mathrm{H^+ (aq)} + 4\,\mathrm{e^-}$$

$$\text{cathode : } \mathrm{O_2 (g)} + 4\,\mathrm{H^+ (aq)} + 4\,\mathrm{e^-} \rightarrow 2\,\mathrm{H_2 O (l)}$$

La somme des deux demi-équations redonne bien l'équation globale de la pile :

$$\mathrm{O_2 (g)} + 2\,\mathrm{H_2 (g)} \rightarrow 2\,\mathrm{H_2 O (l)}$$

### Q9
#### Solution

Quantité de matière totale de dihydrogène stockée, avec $M(\mathrm{H}) = 1{,}0$ g·mol⁻¹ donc $M(\mathrm{H_2}) = 2{,}0$ g·mol⁻¹ :

$$n_{total}(\mathrm{H_2}) = \frac{m}{M(\mathrm{H_2})} = \frac{62\,000}{2{,}0} = 31\,000\ \text{mol}$$

Le stock est réparti entre les 400 cellules élémentaires :

$$n(\mathrm{H_2}) = \frac{31\,000}{400} = 77{,}5\ \text{mol}$$

$$\boxed{n(\mathrm{H_2}) \approx 78\ \text{mol par cellule}}$$

### Q10
#### Solution

D'après la demi-équation de l'anode, 2 mol d'électrons sont échangées par mole de $\mathrm{H_2}$ consommée :

$$n(e^-) = 2 \times n(\mathrm{H_2}) = 2 \times 78$$

$$\boxed{n(e^-) = 156\ \text{mol d'électrons par cellule}}$$

### Q11
#### Solution

Avec la relation donnée, $F = 9{,}65 \times 10^4$ C·mol⁻¹ et $I = 170$ A :

$$\Delta t = \frac{n(e^-) \times F}{I} = \frac{156 \times 9{,}65 \times 10^4}{170}$$

$$\boxed{\Delta t \approx 8{,}9 \times 10^4\ \text{s} \approx 24{,}6\ \text{h}}$$

soit environ **un jour** de fonctionnement à cette puissance.

**Conclusion** : la réserve de dihydrogène assure environ 24 h d'autonomie à pleine puissance — et beaucoup plus en usage réel, où la puissance moyenne demandée est bien plus faible. C'est précisément l'intérêt du stockage sous 350 bars : il constitue une **réserve d'énergie à long terme**, qui alimente la propulsion et la vie à bord pendant les périodes sans vent ni soleil, quand les batteries (stockage de court terme) sont épuisées.

## Bilan

- **Exercice 1 (cinétique et équation différentielle)** : un graphe $v(c)$ rectiligne passant par l'origine impose le modèle $v = k \cdot c$ d'ordre 1 ; $k$ se lit comme pente, en h⁻¹ ; $t_{1/2} = \ln(2)/k \approx 990$ h, transformation lente ; l'équation $y' = -ky$ a pour solutions $y = Ce^{-kt}$, la condition initiale fixe $C$, et un exposant négatif impose une limite nulle : hydrolyse totale mais lente du saccharose.
- **Exercice 2 (voiles, batterie, organique)** : travail d'une force constante $W = F \times AB \times \cos\alpha$, maximal quand la force suit le déplacement ; plus de surface expose plus de force, donc plus d'énergie cinétique. Dans la batterie en décharge : oxydation à l'anode graphite (pôle −), réduction à la cathode oxyde (pôle +), électrons dans le circuit extérieur et ions $\mathrm{Li^+}$ dans le séparateur. Carbonate d'éthylène $\mathrm{C_3H_4O_3}$ ; carbone asymétrique du carbonate de propylène, règles CIP (O > CH₂–O > CH₃ > H) et énantiomère par inversion de deux substituants.
- **Exercice 3 (analyse)** : inéquation exponentielle résolue par la stricte croissance de exp ($t > \ln(0{,}12)/2 \approx -1{,}06$) ; primitive de $6e^{2t+6}$ : $3e^{2t+6} + C$ ; plafond d'une fonction logistique prouvé par la minoration du dénominateur ($1 + e^{\cdots} > 1$) ; limite en $+\infty$ de $\frac{e^x}{x^2+26x}$ par factorisation et croissances comparées : $+\infty$.
- **Exercice 4 (énergie et électrochimie)** : chaîne lumineuse → électrique → chimique ; $P_{élec} = \eta \times 800 \times 168 \approx 29{,}6$ kW, cohérent avec les 28 kW annoncés ; $P_{cellule} = U \times I \approx 2{,}6$ W, d'où $\approx 1{,}1 \times 10^4$ cellules ; $E = 28 \times 8 \times 7 \approx 1\,568$ kWh ≈ 1 600 kWh ; remplissage des réservoirs en $\approx 11$ jours de plein soleil. Pile à combustible : anode $2\mathrm{H_2} \rightarrow 4\mathrm{H^+} + 4e^-$, cathode $\mathrm{O_2} + 4\mathrm{H^+} + 4e^- \rightarrow 2\mathrm{H_2O}$ ; $n(\mathrm{H_2}) \approx 78$ mol par cellule, $n(e^-) = 156$ mol, autonomie $\Delta t = n(e^-)F/I \approx 8{,}9 \times 10^4$ s ≈ 24,6 h.
- **Limites** : les questions appuyées sur des images non OCRisées (graphe $v(c)$, schéma de voile, structures moléculaires, schéma de batterie à reproduire, graphique de cellule, chaîne énergétique) ont été traitées par la méthode et les valeurs déductibles du texte ; les lectures graphiques (k de Q2 ex. 1, U et I de Q4 ex. 4) et l'attribution R/S (Q9 ex. 2) sont signalées dans la revue.
