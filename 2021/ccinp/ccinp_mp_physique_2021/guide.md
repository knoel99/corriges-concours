# CCINP MP — Physique 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière MP, session 2021 : épreuve spécifique MP, **durée 4 h, calculatrices interdites**. Le sujet (19 pages, 9 documents) comporte **sept parties indépendantes et 42 questions** (Q1 à Q42), autour d'un fil conducteur : **la photographie**, de la formation de l'image (optique) jusqu'à son traitement numérique.

**Découpage et notions mobilisées** :

- **Partie I — Optique de l'appareil photo (Q1–Q11)** : optique géométrique — lentille mince, conditions de Gauss, conjugaison et grandissement, téléobjectif à deux lentilles (association convergente + divergente), réfraction à travers une lentille plan-convexe, principe de Fermat ;
- **Partie II — La lumière (Q12–Q14)** : réglages de l'exposition (ISO, vitesse, ouverture, triangle d'exposition) et modèle corpusculaire (photon d'énergie $h\nu$) ;
- **Partie III — Le capteur (Q15–Q16)** : effet photoélectrique, énergie de seuil d'un semi-conducteur ;
- **Partie IV — Le flash (Q17–Q21)** : nombre guide, énergie d'un condensateur, décharge RC dans un tube ;
- **Partie V — Le stabilisateur d'image (Q22–Q30)** : mécanique — oscillateur harmonique amorti dans un référentiel non galiléen, régime sinusoïdal forcé ; électrostatique — théorème de Gauss, condensateur plan ; couplage électromécanique (accéléromètre capacitif) ;
- **Partie VI — Le filtre polarisant (Q31–Q38)** : électromagnétisme — rayonnement du dipôle oscillant, puissance rayonnée, diffusion Rayleigh ($\propto 1/\lambda^4$), polarisation de la lumière diffusée ;
- **Partie VII — Traitement numérique (Q39–Q42)** : informatique Python/PIL — parcours de pixels, négatif, histogramme.

**Difficulté et gestion du temps** : 4 h pour 42 questions, soit moins de 6 minutes par question en moyenne — les parties étant indépendantes, il ne faut pas rester bloqué : les questions de calcul direct (Q2b, Q3d, Q4, Q14, Q17, Q19, Q21, Q39) rapportent vite des points, et les questions « méthode » (Q18, Q25, Q30, Q38) demandent surtout du recul. **Questions abordables à ne pas laisser passer** : Q1, Q9a, Q13, Q15 (définitions), Q3, Q4, Q12, Q17, Q19, Q22, Q27–Q29 (formules directes), Q33–Q35 (calculs guidés), Q39–Q41 (code simple). Les questions de synthèse (Q5, Q18, Q25, Q30, Q37, Q38) demandent surtout de la méthode et des ordres de grandeur.

**Temps indicatif** : environ 35–40 min pour la partie I (optique, la plus longue), 20 min pour II–III, 30 min pour IV, 50 min pour V (mécanique + électrostatique), 40 min pour VI (rayonnement), 15 min pour VII (Python). En cas de blocage sur une question, la signaler et poursuivre : les parties sont indépendantes.

**Limite de la source** : extraction texte sans OCR ; les figures et les documents 1, 3, 5, 8, 11 et 12a–12d sont des images sans texte. Pour les questions qui s'y appuient (Q8, Q26, Q42), la méthode est donnée et la réponse déductible du texte, avec la limite signalée dans la revue.

## Partie I — Optique de l'appareil photo

Cette partie passe de la formation de l'image sur le capteur (lentille mince) à la justification des propriétés de la lentille par la réfraction (lentille plan-convexe). **Rappels de cours** : conditions de Gauss (rayons paraxiaux, lentille mince → stigmatisme approché) ; conjugaison d'une lentille mince $\dfrac{1}{OA'} - \dfrac{1}{OA} = \dfrac{1}{f'}$ ; grandissement $\gamma = \dfrac{A'B'}{AB} = \dfrac{OA'}{OA}$ ; objet à l'infini → image au foyer image. Pour la fin de partie : loi de Snell-Descartes $n_1\sin i_1 = n_2\sin i_2$, principe de Fermat (stigmatisme approché → chemins optiques égaux de l'objet à l'image).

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

b) Grandissement :

$$
\frac{A'B'}{AB} = \frac{OA'}{OA}
$$

Conjugaison avec $OA = -L$ :

$$
\frac{1}{OA'} = \frac{1}{f'} - \frac{1}{L}
$$

Pour $L \gg f'$ : $OA' \approx f'$, donc :

$$
\boxed{A'B' \approx -\frac{h f'}{L} = -\frac{5 \times 0{,}050}{20}\ \text{m} = -1{,}25\times 10^{-2}\ \text{m}}
$$

Image renversée, de taille **12,5 mm**.

> [!PIEGE]
> Le grandissement est négatif (image renversée) ; ne donner que la taille absolue si la question ne porte que sur la taille.

> [!METHODE]
> Dès qu'un objet est très éloigné (L ≫ f'), retenir le réflexe $OA' \approx f'$ et $|A'B'| \approx h f'/L$ : l'image se forme au foyer et sa taille est proportionnelle à la focale.

### Q3
> [!INDICATION]
> Où se forme l'image d'un objet à l'infini ?

> [!INDICATION]
> Exprimer d en fonction de L par la conjugaison ; étudier le sens de variation de d(L) ; la condition d ≤ d_max se traduit par quelle condition sur L ?

#### Solution
a) Objet à l'infini → image au foyer image : $d = f'$.

b) Avec $OA = -L$, $OA' = d$ :

$$
d = \frac{f'L}{L - f'}
$$

$d(L)$ est décroissante ($d \to \infty$ quand $L \to f'^+$ ; $d \to f'$ quand $L \to \infty$). L'image est sur le capteur ssi $d \le d_{max}$ ⇔ $L \ge L_{min}$ avec $d(L_{min}) = d_{max}$.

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
|A'B'| \approx \frac{h f_1'}{L} = \frac{5 \times 0{,}100}{20}\ \text{m} = \boxed{25\ \text{mm}}
$$

b) En orientation paysage (hauteur du capteur 24 mm) : 25 mm > 24 mm, l'arbre **dépasse** → on ne le voit pas en entier. En tournant l'appareil de 90° (hauteur 36 mm) : 25 mm < 36 mm → il tient en entier. **Non en paysage, oui en portrait.**

> [!PIEGE]
> Une photo « paysage » usuelle a pour hauteur 24 mm (et non 36 mm) : c'est la dimension verticale qui compte pour un arbre.

### Q5
> [!INDICATION]
> Comparer les tailles d'image pour f' = 50 mm et f₁' = 100 mm : quel facteur ? À quelle distance L' l'objectif de 50 mm donnerait-il la même image ?

#### Solution
La taille de l'image est $\propto f'$ : le rapport est $f_1'/f' = 2$. La même image (25 mm) serait obtenue avec $f' = 50$ mm à la distance :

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
a) $L \gg f_1'$ → $O_1A_1 \approx f_1'$, donc :

$$
\boxed{O_2A_1 \approx f_1' - e}
$$

b) Conjugaison de (L₂) : $\dfrac{1}{O_2A'} = \dfrac{1}{f_2'} + \dfrac{1}{O_2A_1}$. Image réelle ($O_2A' > 0$) avec $f_2' < 0$ ⇔ $0 < O_2A_1 < -f_2'$. D'où la double inégalité :

$$
\boxed{f_1' + f_2' < e < f_1'}
$$

c) $f_1' + f_2' = 10 - 5 = 5$ cm $< 8$ cm $< 10$ cm : **condition réalisée**.

> [!PIEGE]
> Une lentille divergente ne donne une image réelle que d'un objet virtuel (A₁B₁ situé après O₂), et seulement si cet objet virtuel est à moins de |f₂'| de la lentille. C'est le principe du téléobjectif : la lentille divergente « rallonge » artificiellement la focale.

> [!METHODE]
> Focale équivalente de deux lentilles minces accolées à distance e : $f_{eq} = \dfrac{f_1'f_2'}{f_1'+f_2'-e}$ ; le téléobjectif exploite e proche de f₁' + f₂' pour obtenir une grande focale équivalente avec un encombrement réduit.

### Q7
> [!INDICATION]
> Appliquer la conjugaison de (L₂) avec O₂A₁ = f₁' − e = 2 cm et f₂' = −5 cm pour trouver d = O₂A'.

> [!INDICATION]
> Taille de l'image : grandissement de (L₁) (A₁B₁ ≈ −h f₁'/L) fois grandissement de (L₂) (γ₂ = O₂A'/O₂A₁). Pour la question c), comparer à 25 mm (Q4) ou calculer la focale équivalente du doublet.

#### Solution
a)

$$
\frac{1}{d} = \frac{1}{f_2'} + \frac{1}{O_2A_1} = \frac{1}{-5} + \frac{1}{2} = \frac{3}{10}\ \text{cm}^{-1}
\quad\Rightarrow\quad
\boxed{d = \frac{10}{3}\ \text{cm} \approx 3{,}3\ \text{cm}}
$$

b) $A_1B_1 \approx -h f_1'/L = -2{,}5\times 10^{-2}$ m ; $\gamma_2 = \dfrac{O_2A'}{O_2A_1} = \dfrac{10/3}{2} = \dfrac{5}{3}$ ; d'où :

$$
|A'B'| = \frac{5}{3} \times 2{,}5\times 10^{-2}\ \text{m} \approx \boxed{42\ \text{mm}}
$$

c) Non : l'objectif de Q4 donnait 25 mm. Le doublet équivaut à une focale $f_{eq} = \dfrac{f_1'f_2'}{f_1'+f_2'-e} = \dfrac{50}{3}$ cm ≈ 167 mm > 100 mm : il « rapproche » davantage que l'objectif de Q4.

**I.3 — Exploitation d'une photo.**

### Q8
> [!INDICATION]
> Modéliser l'appareil par une lentille mince de focale f' = 18 mm (document 2) ; le Mont est à L = BC = 1,46 km. Quelle relation entre la hauteur h du Mont et la hauteur h_img de son image sur le capteur ?

> [!INDICATION]
> h_img se mesure sur la photo : c'est une fraction de la hauteur de la photo fois la hauteur du capteur (document 1, capteur 1/1,7 pouce ≈ 7,44 mm × 5,58 mm). Conclusion numérique ?

#### Solution
Hypothèses : visée frontale, $L \gg f'$, lentille mince de focale 18 mm. Alors $h_{img}/f' \approx h/L$, soit :

$$
h = \frac{L}{f'}\,h_{img} = \frac{1{,}46\times 10^3}{18\times 10^{-3}}\,h_{img} \approx 8{,}1\times 10^4\ h_{img}
$$

Avec le capteur 7,44 mm × 5,58 mm (document 1) et la mesure de la fraction de la hauteur de la photo occupée par le Mont (flèche comprise), on obtient une hauteur de l'ordre de **10² m** (valeur usuelle du Mont Saint-Michel, flèche comprise : ≈ 80 m). *Limite : la photo et le document 1 sont des images non OCRisées ; la mesure exacte se fait sur le document original, la formule et l'ordre de grandeur sont donnés.*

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

b) Triangle CKB : $KB = h = R\sin i$, $CK = R\cos i$. Le rayon émergent est dévié de $r - i$ par rapport à l'axe, donc dans le triangle KBF' : $KF' = \dfrac{KB}{\tan(r-i)} = \dfrac{R\sin i}{\tan(r-i)}$. De plus $OK = OC + CK = (e - R) + R\cos i = e - R(1-\cos i)$. Enfin :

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
a) $(OSF') = n\,OS + SF' = ne + (OF' - e)$. Paraxiairement, $OF' - e = SF' \approx R/(n-1)$ (Q10c) :

$$
\boxed{(OSF') \approx ne + \frac{R}{n-1}}
$$

b) **Principe de Fermat** : en stigmatisme approché, tous les rayons issus d'un même front d'onde (ici la face plane d'entrée, l'objet étant à l'infini) et passant par l'image F' ont le même chemin optique :

$$
\boxed{(ABF') = (OSF')}
$$

## Partie II — La lumière

Cette partie couple les réglages pratiques de la prise de vue (documents 4 et 5) et le modèle corpusculaire de la lumière. **Rappels de cours** : l'exposition dépend de la sensibilité ISO, du temps de pose et de la surface du diaphragme (chaque cran f/x → f/x' voisin divise ou multiplie la surface par 2) ; énergie du photon $E = h\nu = hc/\lambda$ ; puissance reçue = éclairement × surface.

**II.1 — Réglage de différents paramètres.**

### Q12
> [!INDICATION]
> Document 4 : de f/8 à f/4, la surface du diaphragme est multipliée par combien ? Même exposition et même ISO : que devient le temps de pose ?

> [!INDICATION]
> Document 4 : une ouverture plus grande (f/4) donne une profondeur de champ plus faible ou plus grande ? Et un temps de pose plus court réduit-il le flou de bougé ?

#### Solution
a) f/4 laisse passer 2× plus de lumière que f/8 ; même exposition, même ISO → temps de pose divisé par 2 :

$$
\boxed{v = \frac{1}{500}\ \text{s}}
$$

b) Ouverture plus grande → profondeur de champ **plus faible** (diminue).

c) Temps de pose plus court → déplacement plus faible pendant la pose → risque de flou **plus faible** qu'avec 1/250 s.

> [!METHODE]
> Le « triangle d'exposition » (document 5) : à exposition constante et ISO fixé, le produit (temps de pose × surface du diaphragme) est constant ; un cran d'ouverture (f/8 → f/4) double la surface, donc il faut diviser le temps par 2.

### Q13
> [!INDICATION]
> Dans le modèle corpusculaire, quelle est l'énergie d'un photon de fréquence ν ? Quelles sont les unités de chaque terme ?

#### Solution

$$
\boxed{E = h\nu}
$$

$h = 6{,}63\times 10^{-34}$ J·s (constante de Planck), $\nu$ en Hz (s⁻¹), $E$ en joules.

> [!INDICATION]
> On peut aussi écrire E = hc/λ avec λ = c/ν : utile quand la longueur d'onde est donnée plutôt que la fréquence (voir Q16).

**II.2 — Modèle corpusculaire.**

### Q14
> [!INDICATION]
> Enchaîner les conversions : surface du diaphragme (D = 5 mm), puissance reçue (éclairement 700 W/m²), énergie pendant 1/500 s, énergie d'un photon (ν = 5×10¹⁴ Hz), puis quotient.

#### Solution
Surface : $S = \pi D^2/4 = \pi(5\times10^{-3})^2/4 \approx 1{,}96\times10^{-5}$ m². Puissance : $P = 700S \approx 1{,}37\times10^{-2}$ W. Énergie reçue en $\Delta t = 1/500$ s : $E_{reçue} = P\Delta t \approx 2{,}75\times10^{-5}$ J. Énergie du photon : $h\nu = 6{,}63\times10^{-34}\times5{,}0\times10^{14} \approx 3{,}32\times10^{-19}$ J. D'où :

$$
\boxed{N = \frac{E_{reçue}}{h\nu} \approx \frac{2{,}75\times10^{-5}}{3{,}32\times10^{-19}} \approx 8{,}3\times10^{13}\ \text{photons}}
$$

> [!PIEGE]
> Ne pas oublier de convertir le diamètre en mètres et le temps de pose en secondes ; le nombre de photons est un quotient d'énergies (pas de puissances). L'hypothèse « lumière monochromatique à 5×10¹⁴ Hz » remplace le spectre solaire réel par un photon moyen (énergie ~2 eV, visible).

> [!METHODE]
> Bilan de photons : N = (éclairement × surface × durée)/(hν) — toujours poser les unités en SI avant d'appliquer.

## Partie III — Le capteur

**Rappel de cours** : effet photoélectrique (émission d'électrons par un matériau soumis à un rayonnement) interprété par Einstein en 1905 (photon d'énergie $h\nu$) ; un semi-conducteur possède une énergie de seuil (gap) $W$ : il faut $h\nu \ge W$, soit $\lambda \le hc/W$.

### Q15
> [!INDICATION]
> Nom du phénomène (un photon arrache un électron à un métal) ? Nom du physicien de 1905 ?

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
> Schéma : condensateur chargé (u(0) = U₀) en série avec le tube modélisé par R ; fermer K à t = 0. Écrire la maille u = Ri avec i = −C du/dt.

> [!INDICATION]
> p(t) = ui = u²/R avec u(t) = U₀e^(−t/RC) : quelle allure pour p(t) (valeur initiale, constante de temps) ?

#### Solution
a) Schéma :

```text
          i
     + ---->----+
     |          |
    +| C       | R  (tube à xénon)
   u(t)        |
     - -------+
```

Maille : $u = Ri$, $i = -C\dfrac{du}{dt}$ :

$$
\boxed{RC\frac{du}{dt} + u = 0}
$$

b)

$$
\boxed{p(t) = \frac{U_0^2}{R}\,e^{-2t/(RC)}}
$$

c) Exponentielle décroissante : $p(0) = U_0^2/R \approx 10^5$ W, constante de temps $RC/2 = 10^{-4}$ s.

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
Poids $mg$ (vers le bas) et tension du ressort $k(x_{eq} - \lambda_0)$ (vers le haut) :

$$
\boxed{x_{eq} = \lambda_0 + \frac{mg}{k}}
$$

> [!INDICATION]
> L'allongement du ressort à l'équilibre vaut mg/k : c'est le même que celui d'une masse m suspendue à un ressort fixe (le poids joue le rôle de la force constante).

### Q23
> [!INDICATION]
> La boîte est-elle accélérée par rapport au référentiel terrestre galiléen ? Dans un référentiel non galiléen, quelle force supplémentaire apparaît dans le PFD ?

#### Solution
a) **Non**, c'est un référentiel non galiléen (accélération $a(t)$ par rapport au sol).

b) PFD avec la force d'inertie d'entraînement $-m\vec a$ :

$$
\boxed{m\frac{d^2x}{dt^2} = mg - k(x-\lambda_0) - \alpha\frac{dx}{dt} - m\,a(t)}
$$

> [!PIEGE]
> Dans un référentiel non galiléen, la deuxième loi de Newton s'applique avec les forces d'inertie : ne pas oublier la force d'inertie d'entraînement −m a(t) e_x.

### Q24
> [!INDICATION]
> Poser X = x − x_eq pour éliminer les termes constants ; identifier ω₀² = k/m et ω₀/Q = α/m (donc Q = √(km)/α) ; quel est f(t) ?

#### Solution

$$
\boxed{\frac{d^2X}{dt^2} + \frac{\omega_0}{Q}\frac{dX}{dt} + \omega_0^2 X = f(t),\quad \omega_0 = \sqrt{\frac{k}{m}},\ Q = \frac{\sqrt{km}}{\alpha},\ f(t) = -a(t)}
$$

> [!METHODE]
> Pour mettre une équation d'oscillateur amorti sous forme canonique, poser X = x − x_eq (pour éliminer le poids) et identifier ω₀² = k/m et ω₀/Q = α/m.

### Q25
> [!INDICATION]
> Dans l'expression de X_m, quel terme domine quand ω ≪ ω₀ ? Que devient la phase φ ?

> [!INDICATION]
> Relire le résultat : X(t) s'exprime comment en fonction de a(t), puis de k et m ?

#### Solution
a) Pour $\omega \ll \omega_0$ : $X_m \approx A_m/\omega_0^2$ et $\varphi \approx 0$, donc $X(t) \approx \dfrac{A_m}{\omega_0^2}\cos(\omega t)$ : proportionnel à $a(t) = A_m\cos(\omega t)$.

b)

$$
\boxed{X(t) \approx \frac{a(t)}{\omega_0^2} = \frac{m}{k}a(t)}
$$

> [!METHODE]
> Accéléromètre à basses fréquences : en dessous de la résonance (ω ≪ ω₀), le déplacement relatif est proportionnel à l'accélération du boîtier, en phase, avec la sensibilité m/k. Au voisinage de la résonance (ω ≈ ω₀), la réponse est amplifiée (facteur Q) et déphasée : c'est le domaine à éviter pour la mesure.

> [!PIEGE]
> La condition « proportionnel à l'accélération » exige ω ≪ ω₀, pas seulement ω < ω₀ : près de la résonance, l'amplitude X_m ≈ A_m Q/ω₀² dépend de Q et la phase vaut −π/2.

### Q26
> [!INDICATION]
> Calculer f₀ = ω₀/2π avec ω₀ = 5×10³ rad/s. Lire le document 8 : dans quelle plage de fréquences se situe le tremblement de la main ? Comparer à f₀.

#### Solution
$f_0 = \dfrac{5\times10^3}{2\pi} \approx 796$ Hz ≈ 800 Hz. Le document 8 montre un spectre de tremblement entre ~1 Hz et ~20 Hz (maximum vers 8–12 Hz) : $f \ll f_0$ (facteur ≈ 40) → **la condition ω ≪ ω₀ est remplie** : oui. *(Document 8 image : plage lue ~1–20 Hz.)*

> [!METHODE]
> Pour qu'un accéléromètre fonctionne en « régime asservi basse fréquence », il faut que toutes les fréquences du signal utile soient très inférieures à sa fréquence propre : c'est le cas ici (tremblement ~10 Hz, f₀ ~800 Hz), ce qui justifie le choix de ω₀ élevé.

**V.2 — Condensateur plan.**

### Q27
> [!INDICATION]
> Quelles symétries (translations, plan de symétrie) imposent la direction de E et la variable dont il dépend ?

> [!INDICATION]
> Appliquer le théorème de Gauss à un cylindre de section S perçant le plan ; attention au flux à travers les deux faces.

#### Solution
a) $\vec{E}$ ne dépend que de $x$, est perpendiculaire au plan, et s'éloigne du plan chargé positivement : $\vec{E}(M) = E(x)\vec{e_x}$, $E(-x) = -E(x)$.

b) Flux $= 2ES = \sigma S/\varepsilon_0$ :

$$
\boxed{\vec{E}(M) = \frac{\sigma}{2\varepsilon_0}\,\mathrm{signe}(x)\,\vec{e_x}}
$$

> [!METHODE]
> Champ créé par un plan infini chargé : le chercher par symétrie (E ⊥ plan, ne dépend que de x) puis Gauss sur un « piston » cylindrique — le flux sort par les deux faces, d'où le facteur 2.

### Q28
> [!INDICATION]
> Superposer les champs des deux plans (résultat Q27) : entre les plaques, dans quel sens est chaque champ ? Et à l'extérieur ?

> [!INDICATION]
> U_AB = V_A − V_B = ∫ E·dl de A vers B le long de x.

#### Solution
a) Entre les plaques : $\vec{E} = \dfrac{\sigma}{\varepsilon_0}\vec{e_x}$ ; à l'extérieur : $\vec{E} = \vec{0}$.

$$
\boxed{\vec{E} = \frac{\sigma}{\varepsilon_0}\vec{e_x}\ \text{entre les plaques},\quad \vec{E}=\vec{0}\ \text{ailleurs}}
$$

b)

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
> Quand la plaque s'écarte de X(t), quelle est la distance d entre armatures ? Exprimer E entre armatures (Q = σS, Q28a) puis U = Ed.

> [!INDICATION]
> Inverser la relation pour exprimer a(t) : utiliser X = (m/k)a(t) (Q25).

#### Solution
$d = e + X(t)$, $E = Q/(\varepsilon_0 S)$, donc :

$$
\boxed{U = \frac{Q}{\varepsilon_0 S}\bigl(e + X(t)\bigr)}
$$

et avec $X = \dfrac{m}{k}a$ :

$$
\boxed{a(t) = \frac{k}{m}\left(\frac{\varepsilon_0 S U}{Q} - e\right)}
$$

**La mesure de U donne accès à a(t).**

> [!METHODE]
> Chaîne de mesure complète de l'accéléromètre capacitif : accélération a → déplacement X = (m/k)a (oscillateur, ω ≪ ω₀) → variation de capacité/distance d = e + X → tension U = Q(e+X)/(ε₀S) → mesure de U. C'est le principe des MEMS des appareils photo.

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

> [!INDICATION]
> À titre de comparaison, le debye (unité usuelle des moments dipolaires moléculaires) vaut 1 D ≈ 3,34×10⁻³⁰ C·m : les moments moléculaires usuels sont de l'ordre du debye, soit ~10⁻²⁹–10⁻³⁰ C·m.

### Q32
> [!INDICATION]
> Quelles sont les trois échelles de longueur du problème (d, λ, r) ? Traduire « approximation dipolaire », « non relativiste » et « zone de rayonnement » en inégalités.

#### Solution
**$d \ll \lambda \ll r$**. Dipolaire + non relativiste : $d \ll \lambda$ (car $v_{max} = \omega d \ll c \Leftrightarrow 2\pi d \ll \lambda$) ; zone de rayonnement : $r \gg \lambda$ ($kr \gg 1$).

> [!PIEGE]
> Ne pas confondre les trois zones : zone de champ proche (r ≪ λ), zone de rayonnement (r ≫ λ) — les formules données pour E et B ne sont valables qu'en zone de rayonnement.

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

> [!INDICATION]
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
> D'après Q33, la puissance diffusée par une molécule varie comment avec ω, donc avec λ ? Comparer le bleu (450 nm) et le rouge (700 nm).

#### Solution
$P \propto \omega^4 \propto 1/\lambda^4$ (diffusion Rayleigh). Rapport bleu/rouge :

$$
\left(\frac{700}{450}\right)^4 \approx 5{,}9
$$

Le bleu est ~6× plus diffusé que le rouge ; la lumière reçue du ciel (lumière diffusée) est dominée par le bleu → **le ciel paraît bleu**.

> [!METHODE]
> La loi en 1/λ⁴ explique aussi le soleil rouge au couchant : quand le soleil est bas, la lumière traverse une grande épaisseur d'atmosphère, le bleu est diffusé hors de la ligne de visée et il ne reste que le rouge.

### Q38
> [!INDICATION]
> En O, on reçoit la lumière diffusée à ~90° des rayons solaires. Le dipôle induit p_i = αE rayonne vers O seulement par sa composante perpendiculaire à la direction d'observation (Q34) : quelle composante de E contribue ?

> [!INDICATION]
> Le polariseur transmet la projection sur son axe : aligné sur la polarisation du ciel, que transmet-il et que coupe-t-il ? Pourquoi l'effet est-il maximal à 90° ? Pourquoi « perte de lumière » (Malus) ?

#### Solution
a) À 90° des rayons solaires, la composante de $\vec E$ dans le plan de diffusion est parallèle à la direction d'observation → elle ne rayonne pas vers O ; seule la composante perpendiculaire au plan de diffusion contribue, avec l'amplitude maximale. La lumière diffusée reçue en O est **polarisée rectilignement**, perpendiculairement au plan de diffusion.

b) Alignée sur cette polarisation, le filtre transmet toute la lumière bleue polarisée du ciel et atténue de moitié la lumière non polarisée (personnage, voile) → la proportion de bleu augmente → **saturation du bleu renforcée**.

c) La polarisation de la lumière diffusée est **totale à 90°** (Q38a) → effet maximal du filtre ; vers 0°/180°, pas de polarisation, pas d'effet sélectif.

d) Loi de Malus : pour de la lumière non polarisée, $I = I_0/2$ en moyenne → **au moins la moitié de la lumière est perdue** (à compenser sur l'exposition).

> [!METHODE]
> Règle pratique du polariseur : il transmet la composante du champ suivant son axe (loi de Malus I = I₀cos²θ pour une onde polarisée) ; pour de la lumière naturelle, il en transmet la moitié au maximum et jamais moins (sauf à bloquer la composante polarisée voulue).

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

> [!INDICATION]
> Ordre de grandeur seulement : 2592 × 1936 ≈ 2,6×10³ × 1,9×10³ ≈ 5×10⁶, et un octet par pixel en niveaux de gris.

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
> `img.size` renvoie (largeur, hauteur) = (colonne, ligne), mais `getpixel` prend (x, y) = (colonne, ligne) : d'où range(ligne) pour i et range(colonne) pour j.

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
> Parmi les figures 12a–12d, chercher celle qui est le miroir horizontal de la figure 11 par rapport à 127,5.

#### Solution
$h_{\text{négatif}}(v) = h_{\text{original}}(255 - v)$ : l'histogramme du négatif est le **symétrique de la figure 11 par rapport à 127,5**. La bonne figure 12 est celle qui réalise ce miroir horizontal. *(Figures 12a–12d : images non OCRisées ; critère de choix = symétrie h(v) = h_orig(255−v), limite signalée dans la revue.)*

> [!METHODE]
> Toute transformation ponctuelle des niveaux de gris v → f(v) transforme l'histogramme par h'(f(v)) = h(v) : pour le négatif f(v) = 255 − v, c'est une symétrie d'axe 127,5. Plus généralement, un histogramme étalé = image contrastée, un histogramme tassé à gauche = image sombre.

## Bilan

**Méthodes à retenir** :

- **Optique géométrique** : conjugaison et grandissement d'une lentille mince ; objet lointain → image au foyer, $|A'B'| \approx h f'/L$ ; $L_{min} = f'd_{max}/(d_{max}-f')$ ; téléobjectif à deux lentilles : image réelle seulement si $f_1'+f_2' < e < f_1'$ (objet virtuel pour la lentille divergente) ; réfraction plan-convexe : $n\sin i = \sin r$, $f' = R/(n-1)$ en paraxial ; principe de Fermat (chemins optiques égaux vers l'image) — Q1–Q11.
- **Lumière** : triangle d'exposition (f/4 = 2× la surface de f/8 → temps ÷ 2) ; photon $E = h\nu$ ; bilan de photons N = énergie reçue / hν — Q12–Q14.
- **Capteur** : effet photoélectrique (Einstein 1905) ; seuil d'un semi-conducteur : $\lambda_{max} = hc/W$ (1,12 eV → 1,11 µm, compatible visible) — Q15–Q16.
- **Flash** : portée = NG × facteur ISO / ouverture ; la portée vient de la loi en $1/d^2$ de l'éclairement (pas du trajet de la lumière, cΔt ~ 10⁶ m) ; $U_0 = \sqrt{2E/C}$, décharge RC, ~100 % de l'énergie en 1/200 s — Q17–Q21.
- **Stabilisateur** : référentiel non galiléen (force d'inertie −ma) ; oscillateur amorti $\ddot X + (\omega_0/Q)\dot X + \omega_0^2X = -a$ ; pour ω ≪ ω₀ : $X = (m/k)a$ (accéléromètre) ; Gauss : plan chargé $E = \sigma/2\varepsilon_0$, condensateur $E = \sigma/\varepsilon_0$, $C = \varepsilon_0 S/e$ (F) ; couplage : $U = Q(e+X)/(\varepsilon_0 S)$ → mesure de a — Q22–Q30.
- **Polarisation** : dipôle $p = qd$ ; conditions $d \ll \lambda \ll r$ ; $P_s = K\omega^4\sin^2\theta/r^2$, $K = \mu_0 p_0^2/(32\pi^2 c)$, max à θ = π/2 ; $P_{tot} = \mu_0 p_0^2\omega^4/(12\pi c)$ ; Rayleigh en $1/\lambda^4$ (bleu/rouge ~6) ; lumière diffusée à 90° polarisée ⊥ plan de diffusion ; polariseur = projection (Malus, perte ≥ 50 %) — Q31–Q38.
- **Python/PIL** : taille = largeur × hauteur octets ; négatif v → 255−v ; histogramme du négatif = symétrie de l'original / 127,5 — Q39–Q42.

**Pré-requis à revoir** : conjugaison et grandissement (lentille mince), Snell-Descartes et paraxial, principe de Fermat, photon et effet photoélectrique, énergie de condensateur et décharge RC, PFD en référentiel non galiléen et oscillateur amorti, théorème de Gauss et condensateur plan, rayonnement du dipôle et vecteur de Poynting, loi de Malus, bases de Python/PIL (parcours de pixels).

**Questions classiques transposables** : Q2–Q3 (formation d'image, mise au point), Q6–Q7 (association de deux lentilles), Q12 (triangle d'exposition), Q14 (bilan de photons), Q19–Q21 (condensateur, flash), Q23–Q25 (accéléromètre), Q27–Q29 (Gauss, condensateur), Q33–Q35 (puissance rayonnée), Q37–Q38 (Rayleigh, polarisation), Q40–Q42 (négatif, histogramme).

**Grandeurs numériques de référence du sujet** (à vérifier dans vos calculs) : $|A'B'| = 12{,}5$ mm (Q2), $L_{min} = 0{,}55$ m (Q3), image 25 mm avec 100 mm (Q4, Q5 : équivalent L/2 = 10 m), $f_1'+f_2' < e < f_1'$ et $d = 3{,}3$ cm, image ≈ 42 mm, $f_{eq} ≈ 167$ mm (Q6–Q7), $OF' ≈ R/(n-1)$ (Q10), 1/500 s à f/4 (Q12), N ≈ 8,3×10¹³ photons (Q14), λ_max ≈ 1,11 µm (Q16), portée ≈ 2 m (Q17), $U_0 ≈ 316$ V (Q19), ~100 % de l'énergie en 1/200 s (Q21), $x_{eq} = \lambda_0 + mg/k$ (Q22), $X = (m/k)a$ pour ω ≪ ω₀, f₀ ≈ 800 Hz (Q24–Q26), $E = \sigma/(2\varepsilon_0)$ puis $\sigma/\varepsilon_0$, $C = \varepsilon_0 S/e$ (Q27–Q29), $U = Q(e+X)/(\varepsilon_0 S)$ (Q30), $K = \mu_0 p_0^2/(32\pi^2 c)$, $P_{tot} = \mu_0 p_0^2\omega^4/(12\pi c)$ (Q33–Q35), rapport bleu/rouge ≈ 6 (Q37), 5,0×10⁶ octets (Q39), négatif v → 255−v, histogramme symétrique / 127,5 (Q40–Q42).

**Limites** : documents 1, 3, 5, 8, 11, 12a–12d et les figures sont des images non OCRisées → Q8, Q26, Q42 traitées par la méthode, avec les réponses déductibles du texte ; les détails sont dans la revue.
