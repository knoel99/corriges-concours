# CCINP MP — Physique 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/42f390faf14b2f509bd98fd55d57620fd31f872d#diff-6a3d0f56583af97891b751cb6cb399eb7dbd81c9bd564780fcc7648f4310ed68) |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière MP, session 2021 : épreuve spécifique MP, **durée 4 h, calculatrices interdites**. Le sujet (19 pages, 9 documents) comporte **sept parties indépendantes et 42 questions** (Q1 à Q42), autour d'un fil conducteur : **la photographie**, de la formation de l'image (optique) jusqu'à son traitement numérique.

**Découpage et notions mobilisées** :

- **Partie I — Optique de l'appareil photo (Q1–Q11)** : optique géométrique — lentille mince, conditions de Gauss, conjugaison et grandissement, téléobjectif à deux lentilles (association convergente + divergente), réfraction à travers une lentille plan-convexe, théorème de Malus ;
- **Partie II — La lumière (Q12–Q14)** : réglages de l'exposition (ISO, vitesse, ouverture, triangle d'exposition) et modèle corpusculaire (photon d'énergie $h\nu$) ;
- **Partie III — Le capteur (Q15–Q16)** : effet photoélectrique, énergie de seuil d'un semi-conducteur ;
- **Partie IV — Le flash (Q17–Q21)** : nombre guide, énergie d'un condensateur, décharge RC dans un tube ;
- **Partie V — Le stabilisateur d'image (Q22–Q30)** : mécanique — oscillateur harmonique amorti dans un référentiel non galiléen, régime sinusoïdal forcé ; électrostatique — théorème de Gauss, condensateur plan ; couplage électromécanique (accéléromètre capacitif) ;
- **Partie VI — Le filtre polarisant (Q31–Q38)** : électromagnétisme — rayonnement du dipôle oscillant, puissance rayonnée, diffusion Rayleigh ($\propto 1/\lambda^4$), polarisation de la lumière diffusée ;
- **Partie VII — Traitement numérique (Q39–Q42)** : informatique Python/PIL — parcours de pixels, négatif, histogramme.

**Difficulté et gestion du temps** : 4 h pour 42 questions, soit moins de 6 minutes par question en moyenne — les parties étant indépendantes, il ne faut pas rester bloqué : les questions de calcul direct (Q2b, Q3d, Q4, Q14, Q17, Q19, Q21, Q39) rapportent vite des points, et les questions « méthode » (Q18, Q25, Q30, Q38) demandent surtout du recul. **Questions abordables à ne pas laisser passer** : Q1, Q9a, Q13, Q15 (définitions), Q3, Q4, Q12, Q17, Q19, Q22, Q27–Q29 (formules directes), Q33–Q35 (calculs guidés), Q39–Q41 (code simple). Les questions de synthèse (Q5, Q18, Q25, Q30, Q37, Q38) demandent surtout de la méthode et des ordres de grandeur.

**Temps indicatif** : environ 35–40 min pour la partie I (optique, la plus longue), 20 min pour II–III, 30 min pour IV, 50 min pour V (mécanique + électrostatique), 40 min pour VI (rayonnement), 15 min pour VII (Python). En cas de blocage sur une question, la signaler et poursuivre : les parties sont indépendantes.

**Documents et figures** : quatre questions demandent une lecture directe du sujet — la photo et le document 1 (Q8), les documents 4 et 5 (Q12), le document 8 (Q26), les figures 11 et 12 (Q42) ; les valeurs lues sont rappelées dans les solutions. Les schémas demandés (Q2a, Q20a) sont décrits en texte. Deux coquilles de l'énoncé sont signalées en Q11a et Q25.

## Partie I — Optique de l'appareil photo

Cette partie passe de la formation de l'image sur le capteur (lentille mince) à la justification des propriétés de la lentille par la réfraction (lentille plan-convexe). **Rappels de cours** : conditions de Gauss (rayons paraxiaux, lentille mince → stigmatisme approché) ; conjugaison d'une lentille mince $\dfrac{1}{\overline{OA'}} - \dfrac{1}{\overline{OA}} = \dfrac{1}{f'}$ ; grandissement $\gamma = \dfrac{\overline{A'B'}}{\overline{AB}} = \dfrac{\overline{OA'}}{\overline{OA}}$ (mesures algébriques) ; objet à l'infini → image dans le plan focal image. Pour la fin de partie : loi de Snell-Descartes $n_1\sin i_1 = n_2\sin i_2$, théorème de Malus (rayons orthogonaux aux surfaces d'onde ; chemins optiques égaux entre deux surfaces d'onde, donc entre un point objet et son image par un système stigmatique).

**I.1 — Objet et image.**

### Q1
> [!INDICATION]
> Quelles sont les deux hypothèses caractéristiques de l'optique de Gauss (rayons, lentille) ? Quelles propriétés de l'image en résultent ?

> [!INDICATION]
> Quel élément de l'appareil, placé devant la lentille, élimine les rayons marginaux et ne laisse passer que les rayons paraxiaux ?

#### Solution
a) Les **conditions de Gauss** : lentille mince traversée par des rayons **paraxiaux** (peu inclinés sur l'axe optique et peu éloignés de lui). Conséquences : **stigmatisme approché** (image ponctuelle d'un objet ponctuel) et **aplanétisme** — l'image est nette et fidèle.

b) C'est le **diaphragme (D)** placé devant la lentille.

> [!METHODE]
> En optique de Gauss, deux objets de l'appareil jouent un rôle clé : la lentille (mise au point, focale) et le diaphragme (sélection des rayons paraxiaux, profondeur de champ).

### Q2
> [!INDICATION]
> Quels rayons issus de B peut-on tracer pour trouver B' (passant par O, par F, parallèle à l'axe) ?

> [!INDICATION]
> Exprimer le grandissement transversal avec les relations données, puis utiliser la conjugaison ; que vaut OA' quand L ≫ f' ?

#### Solution
a) Schéma : axe optique horizontal, lentille (L) en O, F à gauche, F' à droite ; objet AB vertical réel à gauche (A sur l'axe) ; image A'B' réelle renversée à droite de F', sur le capteur. Trois rayons issus de B : passant par O (non dévié) ; parallèle à l'axe avant (L) → passe par F' après ; passant par F avant → parallèle à l'axe après. Ils se coupent en B'.

b) Mesures algébriques : $\overline{OA} = -L$ et $\overline{AB} = h$. Grandissement :

$$
\frac{\overline{A'B'}}{\overline{AB}} = \frac{\overline{OA'}}{\overline{OA}}
$$

Conjugaison :

$$
\frac{1}{\overline{OA'}} = \frac{1}{f'} - \frac{1}{L} = \frac{L - f'}{f' L}
$$

d'où l'expression exacte :

$$
\boxed{\overline{A'B'} = h\,\frac{\overline{OA'}}{\overline{OA}} = -\frac{h f'}{L - f'}}
$$

Pour $L \gg f'$ (20 m contre 50 mm), $\overline{OA'} \approx f'$ : l'image est pratiquement dans le plan focal image, et

$$
\overline{A'B'} \approx -\frac{h f'}{L} = -\frac{5 \times 0{,}050}{20}\ \text{m} = -1{,}25\times 10^{-2}\ \text{m}
$$

Image renversée, de taille **12,5 mm** (12,53 mm avec l'expression exacte : l'approximation est valable à 0,25 % près).

> [!PIEGE]
> Le grandissement est négatif (image renversée) ; ne donner que la taille absolue si la question ne porte que sur la taille.

> [!METHODE]
> Dès qu'un objet est très éloigné (L ≫ f'), retenir le réflexe $\overline{OA'} \approx f'$ et $|\overline{A'B'}| \approx h f'/L$ : l'image se forme dans le plan focal image et sa taille est proportionnelle à la focale.

### Q3
> [!INDICATION]
> Où se forme l'image d'un objet à l'infini ?

> [!INDICATION]
> Exprimer d en fonction de L par la conjugaison ; étudier le sens de variation de d(L) ; la condition d ≤ d_max se traduit par quelle condition sur L ?

#### Solution
a) Objet à l'infini → image au foyer image : $d = f'$.

b) Avec $\overline{OA} = -L$ et $\overline{OA'} = d$, la conjugaison $\dfrac{1}{d} = \dfrac{1}{f'} - \dfrac{1}{L}$ donne :

$$
d = \frac{f'L}{L - f'}
$$

Pour $L > f'$, $d(L)$ est décroissante ($d \to \infty$ quand $L \to f'^+$ ; $d \to f'$ quand $L \to \infty$). La condition $d \le d_{max}$ équivaut donc à $L \ge L_{min}$, avec $d(L_{min}) = d_{max}$ : en dessous de $L_{min}$, pas d'image nette sur le capteur ; au-dessus, $f' < d \le d_{max}$ et la mise au point reste possible.

c)

$$
\boxed{L_{min} = \frac{f' d_{max}}{d_{max} - f'}}
$$

d)

$$
L_{min} = \frac{50 \times 55}{55-50}\ \text{mm} = \boxed{0{,}55\ \text{m}}
$$

> [!PIEGE]
> Ne pas écrire d = f'L/(L + f') : avec OA = −L, la conjugaison donne 1/d = 1/f' − 1/L, pas 1/f' + 1/L. D'autre part, d doit rester ≥ f' (limite quand L → ∞) : le capteur doit pouvoir atteindre d = f'.

> [!METHODE]
> Mise au point d'un appareil photo : la distance lentille–capteur d varie entre f' (objet à l'infini) et d_max ; la distance minimale de mise au point est L_min = f'd_max/(d_max − f').

**I.2 — Influence de la focale.**

### Q4
> [!INDICATION]
> La taille de l'image est proportionnelle à la focale : que vaut |A'B'| avec f₁' = 100 mm ?

> [!INDICATION]
> Comparer 25 mm aux deux dimensions du capteur 24 mm × 36 mm, selon l'orientation de l'appareil.

#### Solution
a)

$$
|\overline{A'B'}| \approx \frac{h f_1'}{L} = \frac{5 \times 0{,}100}{20}\ \text{m} = \boxed{25\ \text{mm}}
$$

b) En orientation paysage (hauteur du capteur 24 mm) : 25 mm > 24 mm, l'arbre **dépasse** → on ne le voit pas en entier. En tournant l'appareil de 90° (hauteur 36 mm) : 25 mm < 36 mm → il tient en entier. **Non en paysage, oui en portrait.**

> [!PIEGE]
> Une photo « paysage » usuelle a pour hauteur 24 mm (et non 36 mm) : c'est la dimension verticale qui compte pour un arbre.

### Q5
> [!INDICATION]
> Comparer les tailles d'image pour f' = 50 mm et f₁' = 100 mm : quel facteur ? À quelle distance L' l'objectif de 50 mm donnerait-il la même image ?

#### Solution
Pour un objet lointain ($L \gg f'$, approximation de Q2), la taille de l'image vaut $h f'/L$ : elle est proportionnelle à la focale, et le rapport des tailles est $f_1'/f' = 2$. La même image (25 mm) serait obtenue avec $f' = 50$ mm à la distance :

$$
L' = L\frac{f'}{f_1'} = \frac{L}{2} = 10\ \text{m}
$$

**Commentaire** : « rapprocher les objets » est vrai au sens de l'image (agrandie d'un facteur 2, comme si l'on était deux fois plus près), inexact au sens physique (aucun déplacement ; c'est la focale qui a changé).

> [!METHODE]
> Un téléobjectif « rapproche » d'un facteur f₁'/f' : tout se passe comme si la distance à l'objet était divisée par ce facteur, l'image étant simplement plus grande.

### Q6
> [!INDICATION]
> L'objet étant très éloigné, où se forme l'image intermédiaire A₁B₁ par (L₁) ? En déduire O₂A₁.

> [!INDICATION]
> (L₂) est divergente : à quelle condition sur l'objet (réel ou virtuel, et où) l'image d'une lentille divergente est-elle réelle ? Traduire avec O₂A₁ ≈ f₁' − e.

#### Solution
a) $L \gg f_1'$ : l'image intermédiaire est pratiquement dans le plan focal image de (L₁), $\overline{O_1A_1} \approx f_1'$. Avec $\overline{O_2O_1} = -e$ :

$$
\boxed{\overline{O_2A_1} = \overline{O_2O_1} + \overline{O_1A_1} \approx f_1' - e}
$$

b) Conjugaison de (L₂) :

$$
\frac{1}{\overline{O_2A'}} = \frac{1}{f_2'} + \frac{1}{\overline{O_2A_1}}
$$

L'image est réelle si $\overline{O_2A'} > 0$. Comme $f_2' < 0$, il faut $\dfrac{1}{\overline{O_2A_1}} > -\dfrac{1}{f_2'} > 0$, soit $0 < \overline{O_2A_1} < -f_2'$ : A₁B₁ est un objet virtuel pour (L₂), situé entre O₂ et son foyer objet. Avec $\overline{O_2A_1} \approx f_1' - e$, on obtient la double inégalité :

$$
\boxed{f_1' + f_2' < e < f_1'}
$$

c) $f_1' + f_2' = 10 - 5 = 5$ cm $< 8$ cm $< 10$ cm : **condition réalisée**.

> [!PIEGE]
> Une lentille divergente ne donne une image réelle que d'un objet virtuel (A₁B₁ situé après O₂), et seulement si cet objet virtuel est à moins de |f₂'| de la lentille. C'est le principe du téléobjectif : la lentille divergente « rallonge » artificiellement la focale.

> [!METHODE]
> Pour un objet lointain, le doublet donne la même image qu'une lentille unique de focale $f_{eq} = \gamma_2 f_1'$, où $\gamma_2$ est le grandissement de (L₂) (calcul en Q7). Plus e est proche de f₁' + f₂', plus γ₂ est grand : on obtient une longue focale équivalente avec un objectif court.

### Q7
> [!INDICATION]
> Appliquer la conjugaison de (L₂) avec O₂A₁ = f₁' − e = 2 cm et f₂' = −5 cm pour trouver d = O₂A'.

> [!INDICATION]
> Taille de l'image : grandissement de (L₁) (A₁B₁ ≈ −h f₁'/L) fois grandissement de (L₂) (γ₂ = O₂A'/O₂A₁). Pour la question c), comparer à 25 mm (Q4) ou calculer la focale équivalente du doublet.

#### Solution
a) Le capteur est dans le plan de l'image finale : $d = \overline{O_2A'}$ (distance de (L₂) au capteur). Avec $\overline{O_2A_1} = f_1' - e = 2$ cm :

$$
\frac{1}{d} = \frac{1}{f_2'} + \frac{1}{\overline{O_2A_1}} = \frac{1}{-5} + \frac{1}{2} = \frac{3}{10}\ \text{cm}^{-1}
$$

$$
\boxed{d = \frac{10}{3}\ \text{cm} \approx 3{,}3\ \text{cm}}
$$

Le capteur est donc à $e + d \approx 11{,}3$ cm de la lentille d'entrée (L₁).

b) $\overline{A_1B_1} \approx -h f_1'/L = -2{,}5\times 10^{-2}$ m (Q4) ; $\gamma_2 = \dfrac{\overline{O_2A'}}{\overline{O_2A_1}} = \dfrac{10/3}{2} = \dfrac{5}{3}$ ; d'où :

$$
\boxed{|\overline{A'B'}| = \gamma_2\,|\overline{A_1B_1}| = \frac{5}{3} \times 25\ \text{mm} \approx 42\ \text{mm}}
$$

L'image finale reste renversée.

c) Non : l'objectif de Q4 donnait 25 mm, le doublet donne 42 mm. Une lentille unique donnant cette image aurait une focale $f_{eq}$ telle que $|\overline{A'B'}| = h f_{eq}/L$ (Q2) :

$$
f_{eq} = \gamma_2\, f_1' = \frac{5}{3} \times 100\ \text{mm} \approx 167\ \text{mm}
$$

Le doublet « rapproche » davantage que l'objectif de Q4, alors que son capteur n'est qu'à 11,3 cm de la lentille d'entrée.

**I.3 — Exploitation d'une photo.**

### Q8
> [!INDICATION]
> Modéliser l'appareil par une lentille mince de focale f' = 18 mm (document 2) ; le Mont est à L = BC = 1,46 km. Quelle relation entre la hauteur h du Mont et la hauteur h_img de son image sur le capteur ?

> [!INDICATION]
> h_img ne se lit pas directement : mesurer à la règle, sur la photo, la hauteur du Mont (flèche comprise) et la hauteur de la photo entière. À quelle dimension du capteur du Canon G10 (document 1) la hauteur de la photo correspond-elle ?

#### Solution
**Hypothèses.**

- Objectif assimilé à une lentille mince de focale $f' = 18$ mm (document 2).
- Mont à la distance $L = BC = 1{,}46$ km $\gg f'$ : image dans le plan focal image, où se trouve le capteur. Visée quasi horizontale : le Mont est un objet de hauteur $h$ perpendiculaire à l'axe optique.
- Photo non recadrée. Le capteur du Canon G10 mesure 5,7 mm × 7,6 mm (document 1, ligne 1/1,7"). La photo, au format paysage, a le même rapport 4/3 : sa hauteur correspond au petit côté du capteur, $H_c = 5{,}7$ mm.

**Modèle.** Le rayon issu du sommet de la flèche et passant par le centre optique O n'est pas dévié. Comme en Q2, avec le pied du Mont sur l'axe :

$$
\frac{h_{img}}{f'} = \frac{h}{L}
$$

**Mesure.** Sur la photo du sujet (haute d'environ 10,3 cm), le Mont mesure environ 3,5 cm de la ligne de rivage au sommet de la flèche. Il occupe la fraction $3{,}5/10{,}3 \approx 0{,}34$ de la hauteur de l'image ; seul ce rapport compte, il ne dépend pas de l'échelle d'impression. Sur le capteur :

$$
h_{img} \approx 0{,}34 \times 5{,}7\ \text{mm} \approx 1{,}94\ \text{mm}
$$

**Calcul.**

$$
h = \frac{L}{f'}\,h_{img} \approx \frac{1{,}46\times 10^3\ \text{m}}{18\ \text{mm}} \times 1{,}94\ \text{mm}
$$

$$
\boxed{h \approx 1{,}6\times 10^{2}\ \text{m}}
$$

Avec une mesure à 1 mm près sur 3,5 cm (3 %), $h$ est compris entre 150 et 165 m : c'est bien la hauteur du Mont Saint-Michel, flèche comprise (environ 160 m au-dessus de la baie).

> [!METHODE]
> Exploiter une photo : relier l'objet à son image par h_img/f' = h/L (objet lointain, image dans le plan focal) ; convertir une longueur mesurée sur le tirage en longueur sur le capteur par une règle de trois avec la dimension du capteur ; annoncer les hypothèses (photo non recadrée, visée horizontale).

> [!PIEGE]
> La hauteur d'une photo au format paysage correspond au petit côté du capteur (5,7 mm), pas à son grand côté (7,6 mm) ni à sa diagonale (9,5 mm).

**I.4 — Comment expliquer les propriétés des lentilles ?**

### Q9
> [!INDICATION]
> En B, le rayon passe du verre (indice n) dans l'air : écrire la loi de Snell-Descartes avec les angles i et r comptés par rapport à la normale (CB).

> [!INDICATION]
> Géométrie : exprimer KB = h et CK en fonction de R et i ; dans le triangle KBF', quel angle le rayon émergent fait-il avec l'axe ? En déduire KF' puis OF' = OK + KF'.

#### Solution
a) Loi de Snell-Descartes en B (verre → air) :

$$
\boxed{n\sin i = \sin r}
$$

b) Le rayon incident, parallèle à l'axe, traverse la face plane sans déviation ; il fait l'angle $i$ avec la normale (CB), qui fait donc l'angle $i$ avec l'axe. Triangle rectangle CKB : $KB = h = R\sin i$ et $CK = R\cos i$.

Le rayon émergent fait l'angle $r$ avec la normale, donc $r - i$ avec l'axe. Triangle rectangle KBF' :

$$
KF' = \frac{KB}{\tan(r-i)} = \frac{R\sin i}{\tan(r-i)}
$$

C est à la distance $CO = R - e$ en avant de O (car $CS = R$ et $OS = e$), donc $OK = CK - CO = e - R(1-\cos i)$. Enfin, avec $OF' = OK + KF'$ :

$$
\boxed{OF' = e - R\bigl[1-\cos(i)\bigr] + \frac{R\sin(i)}{\tan(r-i)}}
$$

### Q10
> [!INDICATION]
> OF' dépend-il de i (donc de h) ? Que se passe-t-il si e ≪ R et si les rayons sont paraxiaux ?

> [!INDICATION]
> En paraxial : sin i ≈ i, tan(r−i) ≈ r−i, et r ≈ ni (Snell) ; simplifier chaque terme de l'expression de OF'.

#### Solution
a) **Non** : $OF'$ dépend de $i$ (aberration de sphéricité) → pas de stigmatisme rigoureux.

b) **Oui**, approché : lentille mince ($e \ll R$) + rayons paraxiaux → $OF'$ indépendant de $h$ au premier ordre → stigmatisme approché.

c) Paraxialement : $R\sin i/\tan(r-i) \approx R i/((n-1)i) = R/(n-1)$, et $e - R(1-\cos i) \approx e - R i^2/2$ négligeable devant $R$ :

$$
\boxed{OF' \approx \frac{R}{n-1}}
$$

> [!METHODE]
> C'est la formule de la lentille plan-convexe mince : f' = R/(n−1), à retrouver rapidement en paraxial.

### Q11
> [!INDICATION]
> Le chemin optique (OSF') se décompose en OS (dans le verre, indice n) et SF' (dans l'air) : l'exprimer avec e et OF'.

> [!INDICATION]
> Quel théorème relie les chemins optiques de deux rayons issus d'un même front d'onde et convergeant au même point image ?

#### Solution
a) $(OSF') = n\,OS + SF' = ne + (OF' - e)$. Pour les rayons paraxiaux, $SF' = OF' - e \approx R/(n-1)$ (expression de Q9b quand $i \to 0$) :

$$
\boxed{(OSF') \approx ne + \frac{R}{n-1}}
$$

L'énoncé écrit « en fonction de e, n et r » : il s'agit du rayon $R$ de la face sphérique (coquille probable, l'angle $r$ est nul pour ce rayon). En prenant $OF' \approx R/(n-1)$ comme en Q10c, on écrirait $(n-1)e + R/(n-1)$ : l'écart, égal à $e$, est négligeable pour une lentille mince.

b) **Théorème de Malus** : les rayons issus d'un point source sont orthogonaux aux surfaces d'onde, et le chemin optique entre deux surfaces d'onde est le même le long de tous les rayons. Le faisceau incident, parallèle à l'axe, vient d'un point à l'infini : ses surfaces d'onde sont des plans orthogonaux à l'axe, dont la face plane d'entrée, qui contient A et O. La lentille étant supposée stigmatique, tous les rayons convergent en F', image de ce point : les chemins optiques comptés depuis ce plan d'onde jusqu'à F' sont égaux.

$$
\boxed{(ABF') = (OSF')}
$$

> [!PIEGE]
> Ne pas confondre le théorème de Malus (surfaces d'onde et chemins optiques, utilisé ici) et la loi de Malus (intensité transmise par un polariseur, partie VI).

## Partie II — La lumière

Cette partie couple les réglages pratiques de la prise de vue (documents 4 et 5) et le modèle corpusculaire de la lumière. **Rappels de cours** : l'exposition dépend de la sensibilité ISO, du temps de pose et de la surface du diaphragme (chaque cran f/x → f/x' voisin divise ou multiplie la surface par 2) ; énergie du photon $E = h\nu = hc/\lambda$ ; puissance reçue = éclairement × surface.

**II.1 — Réglage de différents paramètres.**

### Q12
> [!INDICATION]
> Document 4 : combien de valeurs séparent f/8 de f/4 dans la suite des ouvertures ? Par combien la surface du diaphragme est-elle multipliée ? Même exposition et même ISO : que devient le temps de pose ?

> [!INDICATION]
> Document 4 : une ouverture plus grande (f/4) donne une profondeur de champ plus faible ou plus grande ? Et un temps de pose plus court réduit-il le flou de bougé ?

#### Solution
a) Document 4 : chaque valeur de la suite f/2,8 – f/4 – f/5,8 – f/8 – f/11 – f/16 divise par 2 la surface d'ouverture. De f/8 à f/4, on remonte de **deux** valeurs (f/8 → f/5,8 → f/4) : la surface est multipliée par $2 \times 2 = 4$ (le diamètre double). Il entre 4 fois plus de lumière par unité de temps. Même exposition (aire du triangle du document 5) et même ISO → durée d'ouverture divisée par 4, soit deux graduations sur l'axe « vitesse » (1/250 → 1/500 → 1/1000) :

$$
\boxed{\Delta t = \frac{1}{1000}\ \text{s}}
$$

b) Ouverture plus grande → profondeur de champ **plus faible** (document 4 : une plus faible ouverture donne une plus grande profondeur de champ).

c) Durée d'exposition 4 fois plus courte → déplacement 4 fois plus faible pendant la pose → risque de flou de bougé **plus faible** qu'à 1/250 s. Seule réserve : la profondeur de champ étant réduite, la personne sort plus facilement de la zone de netteté si elle avance ou recule.

> [!METHODE]
> Le « triangle d'exposition » (document 5) : à exposition constante et ISO fixé, le produit (durée d'ouverture × surface du diaphragme) est constant. Compter les crans : f/8 → f/5,6 → f/4 fait deux crans, donc une surface × 4 et une durée ÷ 4 (1/250 → 1/500 → 1/1000).

> [!PIEGE]
> f/8 → f/4 n'est pas « un cran » : le nombre d'ouverture est divisé par 2, donc le diamètre est doublé et la surface quadruplée. Un cran correspond à un facteur √2 sur le nombre d'ouverture (4 – 5,6 – 8 – 11 – 16).

**II.2 — Modèle corpusculaire.**

### Q13
> [!INDICATION]
> Dans le modèle corpusculaire, quelle est l'énergie d'un photon de fréquence ν ? Quelles sont les unités de chaque terme ?

#### Solution

$$
\boxed{E = h\nu}
$$

$h = 6{,}63\times 10^{-34}$ J·s (constante de Planck), $\nu$ en Hz (s⁻¹), $E$ en joules.

> [!METHODE]
> On peut aussi écrire E = hc/λ avec λ = c/ν : utile quand la longueur d'onde est donnée plutôt que la fréquence (voir Q16).

### Q14
> [!INDICATION]
> Enchaîner les conversions : surface du diaphragme (D = 5 mm), puissance reçue (éclairement 700 W/m²), énergie pendant 1/500 s, énergie d'un photon (ν = 5×10¹⁴ Hz), puis quotient.

#### Solution
Surface : $S = \pi D^2/4 = \pi(5\times10^{-3})^2/4 \approx 1{,}96\times10^{-5}$ m². Puissance : $P = 700S \approx 1{,}37\times10^{-2}$ W. Énergie reçue en $\Delta t = 1/500$ s : $E_{\text{reçue}} = P\Delta t \approx 2{,}75\times10^{-5}$ J. Énergie du photon : $h\nu = 6{,}63\times10^{-34}\times5{,}0\times10^{14} \approx 3{,}32\times10^{-19}$ J. D'où :

$$
\boxed{N = \frac{E_{\text{reçue}}}{h\nu} \approx \frac{2{,}75\times10^{-5}}{3{,}32\times10^{-19}} \approx 8{,}3\times10^{13}\ \text{photons}}
$$

> [!PIEGE]
> Ne pas oublier de convertir le diamètre en mètres et le temps de pose en secondes ; le nombre de photons est un quotient d'énergies (pas de puissances). L'hypothèse « lumière monochromatique à 5×10¹⁴ Hz » remplace le spectre solaire réel par un photon moyen (énergie ~2 eV, visible).

> [!METHODE]
> Bilan de photons : N = (éclairement × surface × durée)/(hν) — toujours poser les unités en SI avant d'appliquer.

## Partie III — Le capteur

**Rappel de cours** : effet photoélectrique (émission d'électrons par un matériau soumis à un rayonnement) interprété par Einstein en 1905 (photon d'énergie $h\nu$) ; un semi-conducteur possède une énergie de seuil (gap) $W$ : il faut $h\nu \ge W$, soit $\lambda \le hc/W$.

### Q15
> [!INDICATION]
> Quel nom porte l'arrachement d'un électron à un métal par la lumière ? Qui en a proposé l'interprétation (quantum d'énergie hν) en 1905 ?

#### Solution
**Effet photoélectrique** ; interprétation par **Albert Einstein (1905)**.

### Q16
> [!INDICATION]
> Convertir 1,12 eV en joules, en déduire la longueur d'onde seuil λ_max = hc/W, et comparer au domaine visible (400–800 nm).

#### Solution
$W = 1{,}12 \times 1{,}6\times10^{-19} = 1{,}79\times10^{-19}$ J. Longueur d'onde seuil :

$$
\lambda_{max} = \frac{hc}{W} = \frac{6{,}63\times10^{-34}\times3{,}0\times10^{8}}{1{,}79\times10^{-19}} \approx 1{,}11\ \mu\text{m}
$$

Tout le visible ($\lambda \le 800$ nm) vérifie $\lambda < \lambda_{max}$ ; même le rouge (800 nm) fournit $E \approx 1{,}55$ eV $> 1{,}12$ eV. **Compatible avec la photographie en lumière visible.**

> [!METHODE]
> Pour un semi-conducteur, le critère est toujours le même : comparer l'énergie du photon hc/λ à l'énergie de gap W, ou de façon équivalente comparer λ à λ_max = hc/W. Le silicium (1,12 eV → 1,11 µm) détecte donc le visible et le proche infrarouge.

## Partie IV — Le flash

Cette partie relie la portée du flash (nombre guide, document 7) à la physique de la décharge d'un condensateur. **Rappels de cours** : portée $= NG \times$ facteur ISO / nombre d'ouverture ; éclairement d'une source isotrope à distance $d$ : $\mathcal{E} = P/(4\pi d^2)$ ; énergie d'un condensateur $E = \frac12 C U^2$ ; décharge d'un condensateur dans une résistance : $u(t) = U_0 e^{-t/RC}$, $p(t) = u^2/R$.

**IV.1 — Utilisation d'un flash.**

### Q17
> [!INDICATION]
> Appliquer la formule du document 7 avec le facteur de sensibilité de 400 ISO (vaut 2) et le nombre d'ouverture 11.

#### Solution

$$
\text{portée} = \frac{12 \times 2}{11} \approx \boxed{2{,}2\ \text{m} \ (\text{ordre de grandeur } 2\ \text{m})}
$$

> [!PIEGE]
> f/11 signifie nombre d'ouverture x = 11 (et non un diamètre) ; le facteur de sensibilité à 400 ISO vaut 2 d'après le tableau du document 7.

### Q18
> [!INDICATION]
> Tester l'interprétation 1 par un calcul d'ordre de grandeur : quelle distance la lumière parcourt-elle pendant 1/250 s (obturateur) ou 1/880 s (éclair, document 7) ?

> [!INDICATION]
> Pour l'interprétation 2 : un flash émet une puissance P répartie sur quelle surface à la distance d ? Comment varie l'éclairement reçu avec d ?

#### Solution
**Interprétation 2 correcte** : l'éclairement reçu par un objet à la distance $d$ vaut $\mathcal{E}(d) = P/(4\pi d^2) \propto 1/d^2$, fonction décroissante de $d$ → portée limitée. **Interprétation 1 inexacte** : pendant 1/250 s, la lumière parcourt $c\Delta t = 3{,}0\times10^{8}/250 = 1{,}2\times10^{6}$ m (et $3{,}4\times10^{5}$ m pendant 1/880 s), très supérieur à la portée ≈ 2 m. Ordre de grandeur : ~10 J en 1/880 s → $P \sim 9\times10^{3}$ W ; à 2 m, $\mathcal{E} \approx 180$ W·m⁻² ; à 4 m, $\mathcal{E} \approx 45$ W·m⁻² (4× moins) → portée de quelques mètres.

Le document 7 confirme la seconde interprétation : la portée y est inversement proportionnelle au nombre d'ouverture $x$, et le facteur de sensibilité double quand la sensibilité est multipliée par 4. Or la lumière captée est proportionnelle à la surface du diaphragme (en $1/x^2$) et à l'éclairement de l'objet (en $1/d^2$) : elle reste la même si $d \propto 1/x$, et un capteur 4 fois plus sensible se contente d'un éclairement 4 fois plus faible, donc d'une distance double. Une portée fixée par $c\,\Delta t$ ne dépendrait ni de l'ouverture ni de la sensibilité.

> [!METHODE]
> Pour décider quelle interprétation est bonne, toujours ramener chaque proposition à un calcul d'ordre de grandeur : ici le trajet de la lumière pendant la pose (~10⁶ m) invalide la proposition 1, et la loi en 1/d² confirme la proposition 2.

**IV.2 — Principe de fonctionnement d'un flash.**

### Q19
> [!INDICATION]
> Écrire l'énergie stockée E = ½CU² et isoler U₀ = √(2E/C) ; comparer à la f.e.m. de la pile (9 V).

#### Solution

$$
U_0 = \sqrt{\frac{2E}{C}} = \sqrt{\frac{2\times10}{200\times10^{-6}}} = \sqrt{10^5} \approx \boxed{316\ \text{V} \approx 3{,}2\times10^2\ \text{V}}
$$

Très supérieure à 9 V : il faut un **élévateur de tension** pour charger le condensateur (et c'est dangereux).

> [!PIEGE]
> Ne pas confondre énergie E (en J) et f.e.m. de la pile (9 V) : l'énergie du condensateur dépend de la tension au carré, d'où une tension de quelques centaines de volts pour ~10 J sous 200 µF.

### Q20
> [!INDICATION]
> Schéma : condensateur chargé (u(0) = U₀) en série avec le tube modélisé par R ; fermer K à t = 0. Orienter le courant, puis écrire la loi d'Ohm pour R et la relation courant-tension du condensateur : attention à la convention (générateur ou récepteur) de chaque dipôle.

> [!INDICATION]
> p(t) = ui = u²/R avec u(t) = U₀e^(−t/RC) : quelle allure pour p(t) (valeur initiale, constante de temps) ?

#### Solution
a) Schéma (on ferme l'interrupteur K à $t = 0$) :

```text
         K     i(t)
      +--/ ----->----+
      |              |
   +q |             +-+
    -----           | |
  C        u(t)     | |  R (tube à xénon)
    -----           | |
   -q |             +-+
      |              |
      +--------------+
```

$u(t)$ est la tension aux bornes du condensateur (flèche pointant vers l'armature de charge $+q = Cu$) ; le courant $i(t)$ sort de cette armature et traverse le tube. La résistance est en convention récepteur, le condensateur en convention générateur : $u = Ri$ et $i = -\dfrac{dq}{dt} = -C\dfrac{du}{dt}$. D'où :

$$
\boxed{RC\frac{du}{dt} + u = 0}
$$

b) La tension aux bornes du condensateur est continue : $u(0) = U_0$, donc $u(t) = U_0 e^{-t/(RC)}$. Puissance reçue par le tube, $p = ui = u^2/R$ :

$$
\boxed{p(t) = \frac{U_0^2}{R}\,e^{-2t/(RC)}}
$$

c) Allure : $p$ est nulle avant la fermeture de K, vaut $p(0^+) = U_0^2/R \approx 10^5$ W juste après, puis décroît exponentiellement vers 0 avec la constante de temps $RC/2 = 10^{-4}$ s (la tangente à l'origine coupe l'axe des temps en $t = RC/2$).

> [!METHODE]
> Dans la décharge d'un condensateur dans une résistance, la tension décroît avec la constante τ = RC, mais la puissance p = u²/R décroît avec τ/2 : ne pas confondre les deux constantes de temps.

### Q21
> [!INDICATION]
> Fraction d'énergie = ∫₀^Δt p dt / E_tot ; avec p(t) exponentielle, cette fraction vaut 1 − e^(−2Δt/RC). Évaluer 2Δt/RC avec Δt = 1/200 s et RC = 2×10⁻⁴ s.

#### Solution

$$
\frac{E(\Delta t)}{E_{tot}} = 1 - e^{-2\Delta t/(RC)} = 1 - e^{-50} \approx \boxed{1}
$$

**≈ 100 %** de l'énergie est reçue pendant l'éclair (RC = 0,2 ms ≪ 5 ms).

> [!PIEGE]
> La fraction vaut 1 − e^(−2Δt/RC), pas 1 − e^(−Δt/RC) : c'est la puissance (en u²) qui s'intègre, pas la tension.

## Partie V — Le stabilisateur d'image

Cette partie construit un accéléromètre : oscillateur mécanique (ressort + masse) dans le référentiel non galiléen du boîtier, puis mesure capacitive du déplacement. **Rappels de cours** : équilibre d'un ressort ($k\Delta l = mg$) ; PFD dans un référentiel non galiléen (force d'inertie d'entraînement $-m\vec a_e$) ; oscillateur amorti $\ddot X + (\omega_0/Q)\dot X + \omega_0^2 X = f(t)$ ; régime sinusoïdal forcé ; théorème de Gauss (plan chargé : $E = \sigma/(2\varepsilon_0)$ ; condensateur plan : $E = \sigma/\varepsilon_0$, $C = \varepsilon_0 S/e$).

**V.1 — Oscillateur mécanique.**

### Q22
> [!INDICATION]
> À l'équilibre, quelles forces s'exercent sur la plaque ? Écrire l'équilibre selon x.

#### Solution
La longueur du ressort est $x$ (son extrémité supérieure est en O). À l'équilibre, dans le référentiel terrestre galiléen, le poids $mg\,\vec{e_x}$ (vers le bas) est compensé par la force de rappel $-k(x_{eq} - \ell_0)\,\vec{e_x}$ (vers le haut) :

$$
k(x_{eq} - \ell_0) = mg
$$

$$
\boxed{x_{eq} = \ell_0 + \frac{mg}{k}}
$$

> [!METHODE]
> L'allongement à l'équilibre, mg/k, fixe l'origine commode pour la suite : en posant X = x − x_eq, le poids disparaît de l'équation du mouvement (Q24, Q25).

### Q23
> [!INDICATION]
> La boîte est-elle accélérée par rapport au référentiel terrestre galiléen ? Dans un référentiel non galiléen, quelle force supplémentaire apparaît dans le PFD ?

#### Solution
a) **Non** : la boîte est en translation accélérée ($a(t) \ne 0$) par rapport au référentiel terrestre supposé galiléen ; c'est un référentiel non galiléen.

b) PFD avec la force d'inertie d'entraînement $-m\vec a$ :

$$
\boxed{m\frac{d^2x}{dt^2} = mg - k(x-\ell_0) - \alpha\frac{dx}{dt} - m\,a(t)}
$$

> [!PIEGE]
> Dans un référentiel non galiléen, la deuxième loi de Newton s'applique avec les forces d'inertie : ne pas oublier la force d'inertie d'entraînement −m a(t) e_x.

### Q24
> [!INDICATION]
> Diviser l'équation de Q23 par m, puis identifier les coefficients de x et de dx/dt à ω₀² et ω₀/Q. Le second membre f(t) regroupe tout ce qui ne contient pas x : peut-on y reconnaître x_eq ?

#### Solution
En divisant l'équation de Q23 par $m$ :

$$
\frac{d^2x}{dt^2} + \frac{\alpha}{m}\frac{dx}{dt} + \frac{k}{m}\,x = g + \frac{k}{m}\,\ell_0 - a(t)
$$

On pose $\omega_0 = \sqrt{k/m}$ et $\dfrac{\omega_0}{Q} = \dfrac{\alpha}{m}$, soit $Q = \dfrac{m\omega_0}{\alpha} = \dfrac{\sqrt{km}}{\alpha}$ : ce sont les expressions de l'énoncé. L'équation prend la forme demandée :

$$
\frac{d^2x}{dt^2} + \frac{\omega_0}{Q}\frac{dx}{dt} + \omega_0^2\,x = f(t)
$$

$$
\boxed{f(t) = g + \omega_0^2\,\ell_0 - a(t) = \omega_0^2\,x_{eq} - a(t)}
$$

(la seconde écriture utilise $x_{eq} = \ell_0 + mg/k$, Q22). Pour l'écart à l'équilibre $X(t) = x(t) - x_{eq}$, le terme constant disparaît :

$$
\frac{d^2X}{dt^2} + \frac{\omega_0}{Q}\frac{dX}{dt} + \omega_0^2 X = -a(t)
$$

> [!METHODE]
> Pour mettre une équation d'oscillateur amorti sous forme canonique, diviser par m et identifier ω₀² = k/m et ω₀/Q = α/m ; poser ensuite X = x − x_eq élimine le poids et la longueur à vide du second membre.

> [!PIEGE]
> La question porte sur l'équation en x(t) : son second membre n'est pas −a(t) seul, il contient aussi le terme constant ω₀² x_eq. C'est l'équation en X(t) qui a pour second membre −a(t).

### Q25
> [!INDICATION]
> Dans l'expression de X_m, quel terme domine sous la racine quand ω ≪ ω₀ ? Pour la phase φ, revenir à l'équation en X de Q24 écrite en notation complexe.

> [!INDICATION]
> Dans ce domaine, quels termes de l'équation différentielle en X deviennent négligeables ? En déduire X(t) en fonction de a(t), puis de k et m, signe compris.

#### Solution
a) L'énoncé donne $X_m = \dfrac{A_m}{\sqrt{(\omega^2 - \omega_0^2)^2 + (\omega_0\omega/Q)^2}}$ (il écrit $\omega_0$ sans carré dans la première parenthèse : coquille, l'homogénéité impose $\omega_0^2$). Aux basses fréquences, $\omega \ll \omega_0$ (et $\omega \ll Q\omega_0$), les termes en $\omega$ sont négligeables devant $\omega_0^4$ sous la racine :

$$
X_m \approx \frac{A_m}{\omega_0^2}
$$

Pour la phase, l'équation en $X$ de Q24 s'écrit en notation complexe :

$$
\left(\omega_0^2 - \omega^2 + j\,\frac{\omega_0\omega}{Q}\right) X_m\, e^{j\varphi} = -A_m
$$

Dans le même domaine, la parenthèse se réduit à $\omega_0^2$ : $X_m e^{j\varphi} \approx -A_m/\omega_0^2$, donc $\varphi \approx \pi$. Alors :

$$
X(t) = X_m\cos(\omega t + \varphi) \approx -\frac{A_m}{\omega_0^2}\cos(\omega t)
$$

La réponse est **proportionnelle à** $a(t) = A_m\cos(\omega t)$ dans le domaine des basses fréquences, $f \ll f_0 = \omega_0/(2\pi)$.

b)

$$
\boxed{X(t) \approx -\frac{a(t)}{\omega_0^2} = -\frac{m}{k}\,a(t)}
$$

Le signe traduit l'inertie de la plaque : quand la boîte accélère vers le bas ($a > 0$), la plaque « reste en arrière » et le ressort se raccourcit ($X < 0$). On le retrouve directement sur l'équation de Q24 : quand $X$ varie lentement, les termes en $\ddot X$ et $\dot X$ sont négligeables devant $\omega_0^2 X$.

> [!METHODE]
> Accéléromètre à basses fréquences : en dessous de la résonance (ω ≪ ω₀), le déplacement relatif est proportionnel à l'accélération du boîtier, en opposition de phase, avec la sensibilité m/k. Au voisinage de la résonance (ω ≈ ω₀), la réponse est amplifiée (facteur Q) et déphasée : c'est le domaine à éviter pour la mesure.

> [!PIEGE]
> La condition « proportionnel à l'accélération » exige ω ≪ ω₀, pas seulement ω < ω₀ : près de la résonance, l'amplitude X_m ≈ Q A_m/ω₀² dépend de Q et X(t) est en quadrature avec a(t). Ne pas oublier non plus le signe : le second membre de l'équation en X est −a(t).

### Q26
> [!INDICATION]
> Calculer f₀ = ω₀/2π avec ω₀ = 5×10³ rad/s. Lire le document 8 : dans quelle plage de fréquences se situe le tremblement de la main ? Comparer à f₀.

#### Solution
$f_0 = \dfrac{\omega_0}{2\pi} = \dfrac{5\times10^3}{2\pi} \approx 8{,}0\times10^2$ Hz. D'après le document 8, le spectre du tremblement de la main est entièrement contenu entre 0 et 30 Hz : maximum très marqué vers 1 à 2 Hz (mouvements « volontaires », résonance du bras), bosse secondaire vers 10 Hz (résonance du poignet), amplitude très faible de 15 à 30 Hz (résonance des doigts).

Toutes ces fréquences vérifient $f \le 30\ \text{Hz} \ll f_0$ : le rapport $\omega/\omega_0$ ne dépasse pas $30/800 \approx 0{,}038$, donc $(\omega/\omega_0)^2 \le 1{,}5\times10^{-3}$. Comme $Q = 5 > 1$, le terme d'amortissement est lui aussi négligeable : $\omega/(Q\omega_0) \le 8\times10^{-3}$. **La condition de Q25 est remplie** : pour le tremblement de la main, $X(t) \approx -a(t)/\omega_0^2$ à mieux que 1 % près.

> [!METHODE]
> Pour qu'un accéléromètre de ce type soit fidèle, toutes les fréquences du signal à mesurer doivent être très inférieures à sa fréquence propre : c'est le cas ici (tremblement en dessous de 30 Hz, f₀ ≈ 800 Hz), ce qui justifie le choix d'une pulsation propre ω₀ élevée. La valeur de Q intervient aussi : avec Q < 1, il faudrait en plus ω ≪ Qω₀.

**V.2 — Condensateur plan.**

### Q27
> [!INDICATION]
> Quelles symétries (translations, plan de symétrie) imposent la direction de E et la variable dont il dépend ?

> [!INDICATION]
> Appliquer le théorème de Gauss à un cylindre de section S perçant le plan ; attention au flux à travers les deux faces.

#### Solution
a) Soit M un point quelconque. Les plans $(M, \vec{e_x}, \vec{e_y})$ et $(M, \vec{e_x}, \vec{e_z})$, orthogonaux au plan chargé, sont des plans de symétrie de la distribution de charges : $\vec{E}(M)$ appartient à chacun d'eux, donc à leur intersection. Le champ est porté par $\vec{e_x}$ : il est **orthogonal au plan chargé**.

La distribution est invariante par toute translation parallèle à $(Oy)$ ou à $(Oz)$ : le champ ne dépend que de **$x$**, soit $\vec{E}(M) = E(x)\,\vec{e_x}$. Le plan chargé $yOz$ est lui-même plan de symétrie, donc $E(-x) = -E(x)$.

Sens : comme $\sigma > 0$, le champ **s'éloigne du plan** (selon $+\vec{e_x}$ pour $x > 0$, selon $-\vec{e_x}$ pour $x < 0$), ce que confirme le calcul de b).

b) Surface de Gauss : cylindre fermé de génératrices parallèles à $(Ox)$, de section $S$, dont les bases sont aux abscisses $x > 0$ et $-x$. Le flux est nul à travers la surface latérale ($\vec{E}$ y est tangent) et vaut $E(x)\,S$ à travers chacune des deux bases (normales sortantes $\pm\vec{e_x}$, $E$ impaire). La charge intérieure est $\sigma S$, d'où $2E(x)\,S = \sigma S/\varepsilon_0$ :

$$
\boxed{\vec{E}(M) = \frac{\sigma}{2\varepsilon_0}\,\mathrm{signe}(x)\,\vec{e_x}}
$$

> [!METHODE]
> Champ créé par un plan infini chargé : le chercher par symétrie (E ⊥ plan, ne dépend que de x) puis Gauss sur un cylindre symétrique par rapport au plan — le flux sort par les deux bases, d'où le facteur 2.

> [!PIEGE]
> La direction du champ se déduit des plans de symétrie passant par M (le champ leur appartient), pas du plan chargé lui-même : celui-ci ne passe pas par M et donne seulement l'imparité E(−x) = −E(x).

### Q28
> [!INDICATION]
> Superposer les champs des deux plans (résultat Q27) : entre les plaques, dans quel sens est chaque champ ? Et à l'extérieur ?

> [!INDICATION]
> U_AB = V_A − V_B = ∫ E·dl de A vers B le long de x.

#### Solution
a) Théorème de superposition. D'après Q27, le plan A ($+\sigma$, en $x = 0$) crée le champ $\dfrac{\sigma}{2\varepsilon_0}\vec{e_x}$ pour $x > 0$ et son opposé pour $x < 0$. Le plan B ($-\sigma$, en $x = e$) crée $\dfrac{\sigma}{2\varepsilon_0}\vec{e_x}$ pour $x < e$ et son opposé pour $x > e$. Entre les plaques, les deux champs s'ajoutent ; à l'extérieur, ils se compensent :

$$
\boxed{\vec{E} = \frac{\sigma}{\varepsilon_0}\vec{e_x}\ \text{entre les plaques},\quad \vec{E}=\vec{0}\ \text{ailleurs}}
$$

b) Circulation du champ de A à B le long de $(Ox)$, avec $E = \sigma/\varepsilon_0$ uniforme : $V_A - V_B = \displaystyle\int_0^e E\,dx$, soit :

$$
\boxed{U_{AB} = V_A - V_B = \frac{\sigma e}{\varepsilon_0}}
$$

> [!METHODE]
> Condensateur plan (plaques infinies) : champ nul à l'extérieur, uniforme σ/ε₀ entre les plaques, U = σe/ε₀, C = ε₀S/e — trois résultats à retenir, obtenus par superposition de deux plans chargés.

### Q29
> [!INDICATION]
> C = Q/U ; exprimer σ en fonction de Q et S (σ = Q/S), puis U avec le résultat de Q28b.

> [!INDICATION]
> L'unité de capacité dans le SI ?

#### Solution
a) $U = \dfrac{Qe}{\varepsilon_0 S}$ donc :

$$
\boxed{C = \frac{\varepsilon_0 S}{e}}
$$

b) Le **farad (F)**.

> [!PIEGE]
> 1 F est une unité énorme : les capacités usuelles s'expriment en µF, nF, pF (ici C = ε₀S/e avec ε₀ ≈ 8,85×10⁻¹² F·m⁻¹).

**V.3 — Application à la mesure d'une accélération.**

### Q30
> [!INDICATION]
> Quand la plaque s'écarte de X(t), que devient la distance entre les armatures (préciser de quel côté on place l'armature fixe) ? La charge Q étant fixée, le champ entre les armatures dépend-il de cette distance (Q28a) ? En déduire U.

> [!INDICATION]
> Remplacer X(t) par son expression en fonction de a(t) (Q25, signe compris), puis inverser la relation.

#### Solution
Les armatures portent des charges $\pm Q$ fixées : $\sigma = Q/S$ et le champ entre les armatures, $E = \sigma/\varepsilon_0 = Q/(\varepsilon_0 S)$ (Q28), ne dépendent pas de leur distance. L'énoncé ne précise pas de quel côté de la plaque se trouve l'armature fixe ; on la suppose au-dessus (côté O) : quand la plaque descend de $X(t)$, la distance entre armatures devient $e + X(t)$. D'après Q28b :

$$
\boxed{U = \frac{Q}{\varepsilon_0 S}\bigl(e + X(t)\bigr)}
$$

(Si l'armature fixe était sous la plaque, il suffirait de changer $X$ en $-X$ dans la suite.)

Aux basses fréquences ($\omega \ll \omega_0$), $X(t) = -\dfrac{m}{k}\,a(t)$ (Q25), d'où :

$$
U(t) = \frac{Q}{\varepsilon_0 S}\left(e - \frac{m}{k}\,a(t)\right)
$$

$$
\boxed{a(t) = \frac{k}{m}\left(e - \frac{\varepsilon_0 S\,U(t)}{Q}\right)}
$$

$U$ est une fonction affine de $a(t)$ : **la mesure de U donne accès à a(t)**, pour les fréquences très inférieures à $f_0$ (cas du tremblement de la main, Q26).

> [!METHODE]
> Chaîne de mesure complète de l'accéléromètre capacitif : accélération a → déplacement X = −(m/k)a (oscillateur, ω ≪ ω₀) → distance entre armatures e + X → tension U = Q(e+X)/(ε₀S) → mesure de U. C'est le principe des accéléromètres MEMS des appareils photo.

## Partie VI — Le filtre polarisant

Cette partie justifie la polarisation de la lumière du ciel par le rayonnement du dipôle oscillant (diffusion Rayleigh). **Rappels de cours** : moment dipolaire $\vec p = q\vec d$ (C·m) ; rayonnement d'un dipôle en $d \ll \lambda \ll r$ ; vecteur de Poynting $\vec\Pi = \vec E\wedge\vec B/\mu_0$, $\langle\Pi\rangle = E_{max}^2/(2\mu_0 c)$ pour une onde plane ; un dipôle ne rayonne pas dans sa direction ($\propto\sin\theta$) ; polariseur = projection du champ sur son axe (loi de Malus $I = I_0\cos^2\theta$).

**VI.1 — Rayonnement d'un dipôle oscillant.**

### Q31
> [!INDICATION]
> Définition du moment dipolaire d'un doublet (−q, +q) : norme, direction, unité SI.

> [!INDICATION]
> Ordre de grandeur : p ~ e × (taille atomique ~ 0,1 nm).

#### Solution
a) $\vec p = q\,\overrightarrow{AB}$ (de $-q$ vers $+q$) ; unité : **C·m**.

b) $p \sim e\times10^{-10}\ \text{m} \approx \boxed{10^{-29}\ \text{C·m}}$.

> [!METHODE]
> Repère utile : le debye, unité usuelle des moments dipolaires moléculaires, vaut 1 D ≈ 3,34×10⁻³⁰ C·m. Les moments moléculaires sont de l'ordre du debye, soit 10⁻³⁰ à 10⁻²⁹ C·m.

### Q32
> [!INDICATION]
> Quelles sont les trois échelles de longueur du problème (d, λ, r) ? Traduire « approximation dipolaire », « non relativiste » et « zone de rayonnement » en inégalités.

#### Solution
Les trois échelles de longueur sont $d$ (taille du dipôle), $\lambda = 2\pi c/\omega$ (longueur d'onde du rayonnement) et $r$ (distance d'observation).

- **Approximation dipolaire** : le dipôle est observé de loin, $d \ll r$ (les deux charges sont pratiquement à la même distance de M).
- **Hypothèse non relativiste** : la vitesse de la charge mobile, de l'ordre de $\omega d$, est très inférieure à $c$. Avec $\omega = 2\pi c/\lambda$, cela s'écrit $d \ll \lambda$.
- **Zone de rayonnement** : $r \gg \lambda$ (soit $kr \gg 1$) ; seuls subsistent les termes de champ en $1/r$.

Ces trois inégalités se résument par :

$$
\boxed{d \ll \lambda \ll r}
$$

> [!PIEGE]
> Chaque approximation a son inégalité : l'approximation dipolaire compare d à r (et non à λ), l'hypothèse non relativiste compare d à λ. Ne pas confondre non plus la zone de champ proche (r ≪ λ) et la zone de rayonnement (r ≫ λ) : les formules données pour E et B ne valent que dans la seconde.

### Q33
> [!INDICATION]
> Calculer le vecteur de Poynting moyen : E et B sont-ils perpendiculaires, en phase, quel rapport E/B ? Quelle direction pour Π ? Quelle moyenne de cos² ?

> [!INDICATION]
> Rassembler les puissances de ω, p₀, sinθ, r pour identifier K.

#### Solution
a) $\vec\Pi = (\vec E\wedge\vec B)/\mu_0$ selon $\vec e_r$ (car $\vec e_\theta\wedge\vec e_\varphi = \vec e_r$), $E = cB$, $\langle\cos^2\rangle = 1/2$ :

$$
P_s = \langle\Pi_r\rangle = \frac{E_{max}^2}{2\mu_0 c} = \frac{\mu_0\omega^4 p_0^2\sin^2\theta}{32\pi^2 c\,r^2} = K\frac{\omega^4\sin^2\theta}{r^2}
$$

b)

$$
\boxed{K = \frac{\mu_0 p_0^2}{32\pi^2 c}}
$$

> [!METHODE]
> Puissance surfacique moyenne d'une onde électromagnétique plane progressive : $\langle\Pi\rangle = \dfrac{E_{max}^2}{2\mu_0 c}\vec u$ (le facteur 1/2 vient de la moyenne de cos²). Ici E et B donnés sont en phase et E = cB, comme pour une onde plane.

### Q34
> [!INDICATION]
> La puissance surfacique dépend-elle de la direction d'observation ? Lire le facteur sin²θ.

#### Solution
**Non isotrope** : dépend de $\theta$ via $\sin^2\theta$. Maximal dans le plan $\theta = \pi/2$ (perpendiculaire au dipôle) ; nul sur l'axe ($\theta = 0$).

> [!METHODE]
> C'est le diagramme de rayonnement « en tore » du dipôle : nul le long de l'axe d'oscillation, maximal dans le plan équatorial. C'est cette anisotropie qui polarise la lumière diffusée (Q38).

### Q35
> [!INDICATION]
> Intégrer P_s sur la sphère de rayon r (élément de surface r² sinθ dθ dφ) ; utiliser ∫₀^π sin³θ dθ = 4/3.

> [!INDICATION]
> Pourquoi le résultat ne dépend-il pas de r ?

#### Solution
a)

$$
P_{tot} = 2\pi K\omega^4 \times \frac{4}{3} = \boxed{\frac{\mu_0 p_0^2\omega^4}{12\pi c}}
$$

b) Conservation de l'énergie : pas d'absorption, toute la puissance émise traverse chaque sphère centrée sur le dipôle.

> [!METHODE]
> Puissance totale rayonnée = flux du vecteur de Poynting à travers n'importe quelle sphère centrée sur la source : l'indépendance en r est un test de cohérence (conservation de l'énergie).

### Q36
> [!INDICATION]
> Comparer la taille d'une molécule (N₂, O₂ : ~0,3 nm) à la longueur d'onde visible (~400–800 nm) : le rapport a/λ est-il ≪ 1 ?

#### Solution
$a \sim 3\times10^{-10}$ m, $\lambda \sim 5\times10^{-7}$ m → $a/\lambda \sim 6\times10^{-4} \ll 1$ : **condition vérifiée**.

> [!PIEGE]
> La diffusion Rayleigh exige a ≪ λ ; si les particules diffusantes avaient une taille comparable à λ (gouttelettes, poussières), on aurait la diffusion de Mie, peu dépendante de λ (d'où le ciel blanc nuageux).

**VI.2 — Filtre polarisant et bleu du ciel.**

### Q37
> [!INDICATION]
> Le photographe ne regarde pas vers le soleil : d'où vient la lumière qu'il reçoit du ciel, et pourquoi un dipôle induit en envoie-t-il dans sa direction (Q34) ?

> [!INDICATION]
> D'après Q33, la puissance diffusée par une molécule varie comment avec ω, donc avec λ ? Comparer le bleu (450 nm) et le rouge (700 nm).

#### Solution
Le photographe vise le personnage, dans une direction perpendiculaire aux rayons du soleil : la lumière qu'il reçoit du ciel n'est pas la lumière solaire directe, mais celle que **diffusent** les molécules de l'atmosphère. Chaque molécule se comporte comme un dipôle induit, dont le rayonnement n'est pas isotrope mais part dans toutes les directions autres que son axe (Q34), donc aussi vers le photographe.

À amplitude du champ incident donnée, la puissance rayonnée varie en $\omega^4$ (Q33, Q35), donc en $1/\lambda^4$ (diffusion Rayleigh). Rapport bleu/rouge :

$$
\frac{P(\lambda_b)}{P(\lambda_r)} = \left(\frac{\lambda_r}{\lambda_b}\right)^4 = \left(\frac{700}{450}\right)^4 \approx 5{,}9
$$

Le bleu est environ 6 fois plus diffusé que le rouge ; la lumière diffusée reçue du ciel est dominée par le bleu → **le ciel paraît bleu**.

> [!METHODE]
> La loi en 1/λ⁴ explique aussi le soleil rouge au couchant : quand le soleil est bas, la lumière traverse une grande épaisseur d'atmosphère, le bleu est diffusé hors de la ligne de visée et il ne reste que le rouge.

### Q38
> [!INDICATION]
> En O, on reçoit la lumière diffusée à ~90° des rayons solaires. Le dipôle induit p_i = αE rayonne vers O seulement par sa composante perpendiculaire à la direction d'observation (Q34) : quelle composante de E contribue ?

> [!INDICATION]
> Le polariseur transmet la projection sur son axe : aligné sur la polarisation du ciel, que transmet-il et que coupe-t-il ? Pourquoi l'effet est-il maximal à 90° ? Pourquoi « perte de lumière » (Malus) ?

#### Solution
a) Chaque molécule acquiert un moment dipolaire induit $\vec{p_i} = \alpha\vec E$, parallèle au champ incident. D'après Q34, un dipôle ne rayonne pas le long de son axe : seule la composante de $\vec{p_i}$ perpendiculaire à la direction d'observation envoie de la lumière vers O.

Avec les axes de la figure 7 : la lumière solaire se propage selon $\vec{e_x}$ et le photographe vise selon $\vec{e_y}$, à 90° des rayons solaires. Le champ incident, transverse et non polarisé, est dans le plan $(yOz)$. La composante du dipôle selon $\vec{e_y}$ est parallèle à la direction d'observation : elle ne rayonne pas vers O. La composante selon $\vec{e_z}$ rayonne au maximum, avec un champ parallèle à $\vec{e_z}$. La lumière diffusée reçue en O est donc **polarisée rectilignement** selon $\vec{e_z}$ (verticale), c'est-à-dire perpendiculairement au plan de diffusion (plan contenant le rayon solaire et la direction d'observation).

b) Aligné sur cette polarisation, le filtre transmet toute la lumière bleue polarisée du ciel et atténue de moitié la lumière non polarisée (personnage, voile atmosphérique) → la proportion de bleu augmente → **saturation du bleu renforcée**.

c) La polarisation de la lumière diffusée est **totale à 90°** des rayons solaires (Q38a) → effet maximal du filtre ; dans les autres directions elle n'est que partielle, et vers 0° ou 180° la lumière diffusée n'est pas polarisée : le filtre n'a plus d'effet sélectif.

d) Le polariseur ne transmet que la projection du champ sur son axe. Pour une lumière non polarisée (personnage, paysage), l'intensité transmise vaut en moyenne $I = I_0\langle\cos^2\theta\rangle = I_0/2$ (loi de Malus) : **la moitié de cette lumière est perdue**, quelle que soit l'orientation du filtre (un filtre réel en absorbe un peu plus). Il faut le compenser sur l'exposition (durée, ouverture ou sensibilité).

> [!METHODE]
> Règle pratique du polariseur : il transmet la composante du champ suivant son axe. Une lumière polarisée rectilignement est transmise selon la loi de Malus I = I₀cos²θ, de la totalité (axe parallèle à la polarisation) à rien (axe perpendiculaire) ; une lumière naturelle est transmise à moitié, quelle que soit l'orientation du filtre.

## Partie VII — Traitement numérique des images

Dernière partie (Informatique Pour Tous) : manipulation d'une image en niveaux de gris avec Python/PIL. **Rappels** : `img.size` renvoie (largeur, hauteur) ; `img.getpixel((x,y))` lit le pixel de coordonnées (colonne x, ligne y) ; `img.putpixel((x,y),p)` écrit la valeur p (0 = noir, 255 = blanc) ; l'histogramme compte, pour chaque valeur v de 0 à 255, le nombre de pixels de valeur v.

### Q39
> [!INDICATION]
> Multiplier largeur × hauteur (2592 × 1936) ; chaque pixel vaut un octet. Ordre de grandeur en octets ?

#### Solution
$2592 \times 1936 = 5\,018\,112 \approx 5{,}0\times10^6$ pixels, soit :

$$
\boxed{\approx 5{,}0\times10^{6}\ \text{octets} \approx 5\ \text{Mo}}
$$

> [!METHODE]
> Sans calculatrice, l'ordre de grandeur suffit : 2592 × 1936 ≈ 2,6×10³ × 1,9×10³ ≈ 5×10⁶, et un octet par pixel en niveaux de gris.

### Q40
> [!INDICATION]
> Les boucles parcourent-elles les lignes ou les colonnes ? (i est la ligne, j la colonne, et getpixel prend (j,i)). Le négatif transforme v en quelle valeur ?

#### Solution
- **expression 1** : `ligne`
- **expression 2** : `colonne`
- **expression 3** : `p = 255 - pixel`
- **expression 4** : `nouvelleImage.putpixel((j,i), p)`

```python
colonne, ligne = img.size
nouvelleImage = Image.new(img.mode, img.size)
for i in range(ligne):
    for j in range(colonne):
        pixel = img.getpixel((j,i))
        p = 255 - pixel
        nouvelleImage.putpixel((j,i), p)
```

> [!PIEGE]
> `img.size` renvoie (largeur, hauteur), soit (nombre de colonnes, nombre de lignes), et `getpixel((j,i))` attend (x, y) = (numéro de colonne, numéro de ligne) : j parcourt donc range(colonne) et i range(ligne). Inverser les deux bornes fait sortir de l'image dès qu'elle n'est pas carrée.

### Q41
> [!INDICATION]
> Une seule instruction, sans bibliothèque, qui incrémente le compteur de la valeur p lue : quelle instruction sur liste_y ?

#### Solution

```python
liste_y[p] += 1
```

### Q42
> [!INDICATION]
> Le négatif applique v → 255 − v à chaque pixel : comment l'histogramme de l'original se transforme-t-il (symétrie par rapport à quelle valeur) ?

> [!INDICATION]
> Repérer sur la figure 11 l'abscisse et la hauteur du maximum et des pics secondaires : où doivent-ils se trouver, et avec quelle hauteur, sur l'histogramme du négatif ?

#### Solution
Les pixels qui ont la valeur $v$ dans le négatif sont ceux qui avaient la valeur $255 - v$ dans l'image d'origine :

$$
\boxed{h_{\text{négatif}}(v) = h_{\text{original}}(255 - v)}
$$

L'histogramme du négatif est le **symétrique de la figure 11 par rapport à 127,5** (miroir gauche-droite), avec les mêmes ordonnées. La figure 11 présente un pic vers 20, son maximum (environ 45 000 pixels) vers 70, un second palier jusque vers 150, un niveau très bas autour de 200 et une remontée en 255. Son symétrique présente une remontée en 0, un niveau très bas autour de 50, un palier, un maximum d'environ 45 000 pixels vers 185 et un pic vers 235 : c'est la **figure 12b**.

Les autres figures sont à écarter : 12d a la forme de la figure 11 non retournée (avec des ordonnées divisées par 2) ; 12c et 12a sont les figures 11 et 12b retournées de haut en bas (des creux à la place des pics).

> [!METHODE]
> Toute transformation ponctuelle des niveaux de gris v → f(v) transforme l'histogramme par h'(f(v)) = h(v) : pour le négatif f(v) = 255 − v, c'est une symétrie d'axe 127,5. Plus généralement, un histogramme étalé = image contrastée, un histogramme tassé à gauche = image sombre.

## Bilan

**Méthodes à retenir** :

- **Optique géométrique** : conjugaison et grandissement d'une lentille mince ; objet lointain → image dans le plan focal image, $|\overline{A'B'}| \approx h f'/L$ ; $L_{min} = f'd_{max}/(d_{max}-f')$ ; téléobjectif à deux lentilles : image réelle seulement si $f_1'+f_2' < e < f_1'$ (objet virtuel pour la lentille divergente) ; exploitation d'une photo : $h = L\,h_{img}/f'$, la taille de l'image se déduisant de celle du capteur (Q8) ; réfraction plan-convexe : $n\sin i = \sin r$, $f' = R/(n-1)$ en paraxial ; théorème de Malus (chemins optiques égaux d'un plan d'onde jusqu'à l'image) — Q1–Q11.
- **Lumière** : triangle d'exposition (de f/8 à f/4, deux crans : surface × 4 → durée ÷ 4) ; photon $E = h\nu$ ; bilan de photons N = énergie reçue / hν — Q12–Q14.
- **Capteur** : effet photoélectrique (Einstein 1905) ; seuil d'un semi-conducteur : $\lambda_{max} = hc/W$ (1,12 eV → 1,11 µm, compatible visible) — Q15–Q16.
- **Flash** : portée = NG × facteur ISO / ouverture ; la portée vient de la loi en $1/d^2$ de l'éclairement (pas du trajet de la lumière, cΔt ~ 10⁶ m) ; $U_0 = \sqrt{2E/C}$, décharge RC, ~100 % de l'énergie en 1/200 s — Q17–Q21.
- **Stabilisateur** : référentiel non galiléen (force d'inertie −ma) ; oscillateur amorti $\ddot X + (\omega_0/Q)\dot X + \omega_0^2X = -a$ ; pour ω ≪ ω₀ : $X = -(m/k)a$ (accéléromètre) ; Gauss : plan chargé $E = \sigma/2\varepsilon_0$, condensateur $E = \sigma/\varepsilon_0$, $C = \varepsilon_0 S/e$ (F) ; couplage : $U = Q(e+X)/(\varepsilon_0 S)$ → mesure de a — Q22–Q30.
- **Polarisation** : dipôle $p = qd$ ; conditions $d \ll \lambda \ll r$ ; $P_s = K\omega^4\sin^2\theta/r^2$, $K = \mu_0 p_0^2/(32\pi^2 c)$, max à θ = π/2 ; $P_{tot} = \mu_0 p_0^2\omega^4/(12\pi c)$ ; Rayleigh en $1/\lambda^4$ (bleu/rouge ~6) ; lumière diffusée à 90° polarisée ⊥ plan de diffusion ; polariseur = projection (loi de Malus ; la moitié de la lumière non polarisée est perdue) — Q31–Q38.
- **Python/PIL** : taille = largeur × hauteur octets ; négatif v → 255−v ; histogramme du négatif = symétrique de l'original par rapport à 127,5 (figure 12b) — Q39–Q42.

**Pré-requis à revoir** : conjugaison et grandissement (lentille mince), Snell-Descartes et paraxial, théorème de Malus, photon et effet photoélectrique, énergie de condensateur et décharge RC, PFD en référentiel non galiléen et oscillateur amorti, théorème de Gauss et condensateur plan, rayonnement du dipôle et vecteur de Poynting, loi de Malus, bases de Python/PIL (parcours de pixels).

**Questions classiques transposables** : Q2–Q3 (formation d'image, mise au point), Q6–Q7 (association de deux lentilles), Q12 (triangle d'exposition), Q14 (bilan de photons), Q19–Q21 (condensateur, flash), Q23–Q25 (accéléromètre), Q27–Q29 (Gauss, condensateur), Q33–Q35 (puissance rayonnée), Q37–Q38 (Rayleigh, polarisation), Q40–Q42 (négatif, histogramme).

**Grandeurs numériques de référence du sujet** (à vérifier dans vos calculs) : $|\overline{A'B'}| = 12{,}5$ mm (Q2), $L_{min} = 0{,}55$ m (Q3), image 25 mm avec 100 mm (Q4, Q5 : équivalent L/2 = 10 m), $f_1'+f_2' < e < f_1'$ et $d = 3{,}3$ cm, image ≈ 42 mm, $f_{eq} \approx 167$ mm (Q6–Q7), hauteur du Mont ≈ 1,6×10² m (Q8), $OF' \approx R/(n-1)$ (Q10), 1/1000 s à f/4 (Q12), N ≈ 8,3×10¹³ photons (Q14), λ_max ≈ 1,11 µm (Q16), portée ≈ 2 m (Q17), $U_0 \approx 316$ V (Q19), ~100 % de l'énergie en 1/200 s (Q21), $x_{eq} = \ell_0 + mg/k$ (Q22), $X = -(m/k)a$ pour ω ≪ ω₀, f₀ ≈ 800 Hz (Q24–Q26), $E = \sigma/(2\varepsilon_0)$ puis $\sigma/\varepsilon_0$, $C = \varepsilon_0 S/e$ (Q27–Q29), $U = Q(e+X)/(\varepsilon_0 S)$ (Q30), $K = \mu_0 p_0^2/(32\pi^2 c)$, $P_{tot} = \mu_0 p_0^2\omega^4/(12\pi c)$ (Q33–Q35), rapport bleu/rouge ≈ 6 (Q37), 5,0×10⁶ octets (Q39), négatif v → 255−v, histogramme symétrique par rapport à 127,5 : figure 12b (Q40–Q42).

**Remarques sur l'énoncé** : en Q11a, « r » désigne le rayon R de la face sphérique ; en Q25, il faut lire ω₀² dans la première parenthèse de X_m ; en Q30, la position de l'armature fixe n'est pas précisée (hypothèse retenue : au-dessus de la plaque).
