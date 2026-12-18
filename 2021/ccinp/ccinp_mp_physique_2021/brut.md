# CCINP MP — Physique 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/42f390faf14b2f509bd98fd55d57620fd31f872d#diff-d5ba0bd6be19d405ad0b8c79fd98e734208ebdfa8eba79e9e7dc65904bb6eafa) |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière MP, session 2021 (épreuve spécifique MP, durée 4 h, calculatrices interdites). Le sujet comporte **sept parties indépendantes et 42 questions** (Q1 à Q42), articulées autour du thème de la **photographie** :

- **Partie I — Optique de l'appareil photo** (Q1–Q11) : lentille mince et conditions de Gauss, formation de l'image sur le capteur, téléobjectif à deux lentilles, exploitation d'une photo (Mont Saint-Michel), réfraction dans une lentille plan-convexe ;
- **Partie II — La lumière** (Q12–Q14) : triangle d'exposition (ISO, vitesse, ouverture), modèle corpusculaire et énergie du photon ;
- **Partie III — Le capteur** (Q15–Q16) : effet photoélectrique et capteur CCD ;
- **Partie IV — Le flash** (Q17–Q21) : nombre guide et portée, énergie stockée dans un condensateur, décharge dans le tube à xénon ;
- **Partie V — Le stabilisateur d'image** (Q22–Q30) : oscillateur mécanique amorti (accéléromètre), condensateur plan, mesure capacitive d'une accélération ;
- **Partie VI — Le filtre polarisant** (Q31–Q38) : dipôle oscillant, puissance rayonnée, diffusion Rayleigh, polarisation de la lumière diffusée ;
- **Partie VII — Traitement numérique des images** (Q39–Q42) : Python et bibliothèque PIL, création d'un négatif, histogramme d'une image.

**Documents et figures** : les réponses qui exploitent la photo et les documents du sujet (Q8, Q12, Q26, Q42) citent les valeurs qu'on y lit ; les schémas demandés (Q2a, Q20a) et l'allure de Q20c sont décrits en texte. Deux coquilles de l'énoncé sont signalées là où elles apparaissent (Q11a, Q25a).

## Partie I — Optique de l'appareil photo

**I.1 — Objet et image.**

### Q1
#### Solution
a) Les **conditions de Gauss** : la lentille mince est utilisée avec des rayons **paraxiaux** (peu inclinés par rapport à l'axe optique et peu éloignés de celui-ci). Elles assurent le **stigmatisme approché** (tout objet ponctuel a une image ponctuelle) et l'**aplanétisme** ; l'image est alors nette et géométriquement fidèle.

b) C'est le **diaphragme (D)**, placé devant la lentille, qui sélectionne les rayons paraxiaux en éliminant les rayons marginaux.

### Q2
#### Solution
a) Schéma : axe optique horizontal ; lentille (L) de centre O ; foyer objet F à gauche de O, foyer image F' à droite ; objet AB vertical réel à gauche (A sur l'axe, B au-dessus) ; image A'B' réelle, renversée (B' sous l'axe), formée à droite de F' sur le capteur. Trois rayons issus de B justifient B' : le rayon passant par O (non dévié) ; le rayon parallèle à l'axe avant (L), qui passe par F' après (L) ; le rayon passant par F avant (L), qui ressort parallèle à l'axe.

b) Les mesures sont algébriques (axe optique orienté dans le sens de la lumière, AB orienté vers le haut) : $\overline{OA} = -L$ et $\overline{AB} = h$. Grandissement transversal :

$$
\frac{\overline{A'B'}}{\overline{AB}} = \frac{\overline{OA'}}{\overline{OA}}
$$

La relation de conjugaison $\dfrac{1}{\overline{OA'}} - \dfrac{1}{\overline{OA}} = \dfrac{1}{f'}$ donne la position de l'image :

$$
\frac{1}{\overline{OA'}} = \frac{1}{f'} - \frac{1}{L} = \frac{L - f'}{f' L}
$$

d'où :

$$
\boxed{\overline{A'B'} = h\,\frac{\overline{OA'}}{\overline{OA}} = -\frac{h f'}{L - f'}}
$$

Comme $L \gg f'$ (20 m contre 50 mm), l'image se forme pratiquement dans le plan focal image ($\overline{OA'} \approx f'$) et :

$$
\overline{A'B'} \approx -\frac{h f'}{L} = -\frac{5 \times 0{,}050}{20}\ \text{m} = -1{,}25\times 10^{-2}\ \text{m}
$$

L'image est renversée, de taille **12,5 mm** (l'expression exacte donne 12,53 mm : l'approximation est valable à 0,25 % près).

### Q3
#### Solution
a) Objet à l'infini : l'image se forme dans le plan focal image, donc $d = OF' = f'$.

b) Avec $\overline{OA} = -L$ et $\overline{OA'} = d$ :

$$
\frac{1}{d} = \frac{1}{f'} - \frac{1}{L}
\quad\Rightarrow\quad
d = \frac{f' L}{L - f'}
$$

Pour $L > f'$ (image réelle), $d(L)$ est décroissante : $d \to +\infty$ quand $L \to f'^{+}$ et $d \to f'$ quand $L \to \infty$. La condition $d \le d_{max}$ impose donc $L \ge L_{min}$, où $L_{min}$ est défini par $d(L_{min}) = d_{max}$. En dessous de $L_{min}$, $d > d_{max}$ : aucune image nette n'est possible sur le capteur. Au-dessus, $f' < d \le d_{max}$ : la mise au point reste toujours possible (pourvu que $d_{min} \le f'$, ce que suppose déjà la mise au point à l'infini de Q3a).

c)

$$
\boxed{L_{min} = \frac{f'\, d_{max}}{d_{max} - f'}}
$$

d)

$$
L_{min} = \frac{50 \times 55}{55 - 50}\ \text{mm} = \boxed{550\ \text{mm} = 0{,}55\ \text{m}}
$$

**I.2 — Influence de la focale.**

### Q4
#### Solution
a) Taille de l'image avec $f_1' = 100$ mm :

$$
|\overline{A'B'}| \approx \frac{h f_1'}{L} = \frac{5 \times 0{,}100}{20}\ \text{m} = \boxed{25\ \text{mm}}
$$

b) Le capteur mesure 24 mm × 36 mm. En orientation usuelle (hauteur 24 mm), l'image de 25 mm **dépasse** : on ne voit pas l'arbre en entier. En tournant l'appareil de 90° (hauteur 36 mm), 25 mm < 36 mm : l'arbre tient en entier. **Réponse : non en paysage (25 > 24), oui en portrait (25 < 36).**

### Q5
#### Solution
Pour un objet lointain ($L \gg f'$, approximation de Q2), la taille de l'image vaut $h f'/L$ : elle est proportionnelle à la focale. Avec $f_1' = 100$ mm au lieu de $f' = 50$ mm, l'image est donc deux fois plus grande. La même image (25 mm) serait obtenue avec l'objectif de 50 mm en se plaçant à :

$$
L' = \frac{h f'}{|\overline{A'B'}|} = \frac{L f'}{f_1'} = \frac{L}{2} = 10\ \text{m}
$$

**Commentaire** : le téléobjectif ne rapproche pas physiquement l'objet (L inchangé) ; il agrandit l'image d'un facteur $f_1'/f' = 2$, ce qui équivaut à une photo prise deux fois plus près. La phrase est vraie au sens de l'image obtenue (l'objet « paraît » deux fois plus proche), inexacte si on la prend au sens d'un déplacement réel.

### Q6
#### Solution
a) L'objet étant très éloigné ($L = 20$ m $\gg f_1'$), l'image intermédiaire A₁B₁ se forme pratiquement dans le plan focal image de (L₁) : $\overline{O_1A_1} \approx f_1'$. Avec $\overline{O_2O_1} = -e$ :

$$
\boxed{\overline{O_2A_1} = \overline{O_2O_1} + \overline{O_1A_1} \approx f_1' - e}
$$

b) L'image finale A'B' est réelle si elle se forme après (L₂) : $\overline{O_2A'} > 0$. La relation de conjugaison pour (L₂) s'écrit :

$$
\frac{1}{\overline{O_2A'}} = \frac{1}{f_2'} + \frac{1}{\overline{O_2A_1}}
$$

Comme $f_2' < 0$, le second membre n'est positif que si $\dfrac{1}{\overline{O_2A_1}} > -\dfrac{1}{f_2'} > 0$, c'est-à-dire $0 < \overline{O_2A_1} < -f_2'$. A₁B₁ doit donc être un objet **virtuel** pour (L₂), situé entre O₂ et le foyer objet F₂ de (L₂), qui se trouve après la lentille à la distance $|f_2'|$. Avec $\overline{O_2A_1} \approx f_1' - e$, on obtient la double inégalité :

$$
\boxed{f_1' + f_2' < e < f_1'}
$$

c) Avec $f_1' = 10$ cm, $f_2' = -5$ cm, $e = 8$ cm : $f_1' + f_2' = 5$ cm $< e = 8$ cm $< f_1' = 10$ cm → **condition vérifiée**.

### Q7
#### Solution
a) Le capteur doit se trouver dans le plan de l'image finale : $d = \overline{O_2A'}$ est la distance de (L₂) au capteur. Avec $\overline{O_2A_1} = f_1' - e = 2$ cm, la conjugaison pour (L₂) donne :

$$
\frac{1}{d} = \frac{1}{f_2'} + \frac{1}{\overline{O_2A_1}} = \frac{1}{-5} + \frac{1}{2} = \frac{3}{10}\ \text{cm}^{-1}
$$

$$
\boxed{d = \frac{10}{3}\ \text{cm} \approx 3{,}3\ \text{cm}}
$$

Le capteur est donc à $e + d \approx 11{,}3$ cm de la lentille d'entrée (L₁).

b) Image intermédiaire (Q4) : $\overline{A_1B_1} \approx -h f_1'/L = -2{,}5\times 10^{-2}$ m. Grandissement de (L₂) : $\gamma_2 = \overline{O_2A'}/\overline{O_2A_1} = (10/3)/2 = 5/3$. D'où :

$$
\boxed{|\overline{A'B'}| = \gamma_2\,|\overline{A_1B_1}| = \frac{5}{3} \times 25\ \text{mm} \approx 42\ \text{mm}}
$$

L'image finale reste renversée ($\overline{A'B'} \approx -4{,}2$ cm).

c) L'objectif de Q4 ($f_1' = 100$ mm) donnait une image de 25 mm ; le doublet en donne une de 42 mm : **non, ce téléobjectif n'est pas équivalent à l'objectif de Q4**. D'après Q2, une lentille unique donnant la même image aurait une focale $f_{\text{eq}}$ telle que $|\overline{A'B'}| = h f_{\text{eq}}/L$ :

$$
f_{\text{eq}} = \gamma_2\, f_1' = \frac{5}{3} \times 100\ \text{mm} \approx 167\ \text{mm}
$$

Le doublet équivaut à un objectif de 167 mm, alors que son capteur n'est qu'à 11,3 cm de la lentille d'entrée : c'est l'intérêt du montage (longue focale, encombrement réduit).

**I.3 — Exploitation d'une photo.**

### Q8
#### Solution
**Hypothèses et modélisation.**

- L'objectif est assimilé à une lentille mince convergente de focale $f' = 18$ mm (document 2).
- Le Mont Saint-Michel (point C) est à la distance $L = BC = 1{,}46$ km $\gg f'$ : son image se forme dans le plan focal image, où se trouve le capteur ($d \approx f'$). La visée est quasi horizontale : le Mont est assimilé à un objet de hauteur $h$ perpendiculaire à l'axe optique.
- La photo reproduit tout le capteur, sans recadrage. D'après le document 1, le capteur du Canon G10 (standard 1/1,7") mesure 5,7 mm × 7,6 mm. La photo est au format paysage et a le même rapport largeur/hauteur (4/3) : sa hauteur correspond au petit côté du capteur, $H_c = 5{,}7$ mm.

Schéma : le rayon issu du sommet de la flèche et passant par le centre optique O n'est pas dévié ; il fait le même angle avec l'axe de part et d'autre de la lentille. Le pied du Mont étant pris sur l'axe, la hauteur $h_{\text{img}}$ de l'image sur le capteur, situé à la distance $f'$ de O, vérifie (comme en Q2) :

$$
\frac{h_{\text{img}}}{f'} = \frac{h}{L}
$$

**Mesure sur la photo.** Sur la photo du sujet, haute d'environ 10,3 cm, le Mont mesure environ 3,5 cm de la ligne de rivage au sommet de la flèche (ces longueurs dépendent de l'échelle d'impression, seul leur rapport compte). Il occupe donc la fraction $3{,}5/10{,}3 \approx 0{,}34$ de la hauteur de l'image. Sur le capteur :

$$
h_{\text{img}} \approx 0{,}34 \times 5{,}7\ \text{mm} \approx 1{,}94\ \text{mm}
$$

**Calcul.**

$$
h = \frac{L}{f'}\, h_{\text{img}} \approx \frac{1{,}46\times 10^{3}\ \text{m}}{18\ \text{mm}} \times 1{,}94\ \text{mm}
$$

$$
\boxed{h \approx 1{,}6\times 10^{2}\ \text{m}}
$$

La mesure à la règle se fait à 1 mm près sur 3,5 cm, soit 3 % : $h$ est compris entre 150 et 165 m. C'est bien la hauteur du Mont Saint-Michel, flèche comprise (environ 160 m au-dessus de la baie).

**I.4 — Comment expliquer les propriétés des lentilles ?**

### Q9
#### Solution
a) À l'interface verre → air au point B, la normale est (CB). Loi de Snell-Descartes :

$$
\boxed{n \sin i = \sin r}
$$

b) Géométrie : le rayon incident, parallèle à l'axe, traverse la face plane sans déviation (incidence normale en A). Il fait en B l'angle $i$ avec la normale (CB), qui fait donc aussi l'angle $i$ avec l'axe. Dans le triangle rectangle CKB, $KB = h = R\sin i$ et $CK = R\cos i$. Le rayon émergent fait l'angle $r$ avec la normale, donc l'angle $r - i$ avec l'axe ; dans le triangle rectangle KBF' :

$$
KF' = \frac{KB}{\tan(r - i)} = \frac{R\sin i}{\tan(r - i)}
$$

De plus, C est à la distance $CO = R - e$ en avant de O (car $CS = R$ et $OS = e$), donc $OK = CK - CO = R\cos i - (R - e) = e - R(1 - \cos i)$. Enfin $OF' = OK + KF'$, d'où :

$$
\boxed{OF' = e - R\bigl[1 - \cos(i)\bigr] + \frac{R\sin(i)}{\tan(r - i)}}
$$

### Q10
#### Solution
a) **Non** : $OF'$ dépend de $i$ (donc de $h$) — aberration de sphéricité ; le système n'est pas rigoureusement stigmatique.

b) **Oui**, approximativement : si la lentille est mince ($e \ll R$) et les rayons paraxiaux ($i, r$ petits), $OF'$ devient indépendant de $h$ au premier ordre → stigmatisme approché.

c) Paraxialement : $\sin i \approx i$, $\tan(r-i) \approx r - i$, et $r \approx n i$ (Snell) donc $r - i \approx (n-1)i$ ; le terme $e - R(1-\cos i) \approx e - R i^2/2$ est négligeable devant $R$. Il vient :

$$
OF' \approx \frac{R\, i}{(n-1)i} = \boxed{\frac{R}{n-1}}
$$

### Q11
#### Solution
a) Le rayon axial n'est pas dévié. Le chemin optique de O à F' en passant par S vaut (OS dans le verre d'indice $n$, SF' dans l'air) :

$$
(OSF') = n\, OS + 1\cdot SF' = n e + (OF' - e)
$$

soit, pour les rayons paraxiaux, avec $SF' = OF' - e \approx R/(n-1)$ (expression de Q9b quand $i \to 0$) :

$$
\boxed{(OSF') \approx n e + \frac{R}{n-1}}
$$

L'énoncé demande une expression « en fonction de $e$, $n$ et $r$ » : il s'agit du rayon $R$ de la face sphérique (coquille probable, l'angle $r$ est nul pour ce rayon). En prenant $OF' \approx R/(n-1)$ comme en Q10c, on écrirait $(n-1)e + R/(n-1)$ : l'écart, égal à $e$, est négligeable devant $R/(n-1)$ pour une lentille mince.

b) **Théorème de Malus** : les rayons lumineux issus d'un point source sont orthogonaux aux surfaces d'onde, et le chemin optique entre deux surfaces d'onde est le même le long de tous les rayons. Le faisceau incident, parallèle à l'axe, provient d'un point à l'infini sur l'axe : ses surfaces d'onde sont des plans orthogonaux à l'axe, en particulier la face plane d'entrée, qui contient A et O. La lentille étant supposée stigmatique pour ce point et son image F', tous les rayons se rejoignent en F' : les chemins optiques comptés depuis ce plan d'onde jusqu'à F' sont **égaux**.

$$
\boxed{(ABF') = (OSF')}
$$

## Partie II — La lumière

**II.1 — Réglage de différents paramètres lors d'une prise de vue.**

### Q12
#### Solution
a) D'après le document 4, on divise par 2 la surface d'ouverture en passant d'une valeur à la suivante dans la suite f/2,8 – f/4 – f/5,8 – f/8 – f/11 – f/16. De f/8 à f/4, on remonte de **deux** valeurs (f/8 → f/5,8 → f/4) : la surface du diaphragme est multipliée par $2 \times 2 = 4$ (le diamètre, inversement proportionnel au nombre d'ouverture, double). Le capteur reçoit 4 fois plus de lumière par unité de temps. À sensibilité inchangée, l'exposition (aire du triangle du document 5) est conservée si la durée d'ouverture est divisée par 4, soit deux graduations sur l'axe « vitesse » du document 5 (1/250 → 1/500 → 1/1000) :

$$
\boxed{\Delta t = \frac{1}{1000}\ \text{s}}
$$

b) f/4 est une ouverture **plus grande** (moins fermée) que f/8 : d'après le document 4 (une plus faible ouverture donne une plus grande profondeur de champ), la profondeur de champ **diminue**.

c) La durée d'exposition est quatre fois plus courte (1/1000 s au lieu de 1/250 s) : le déplacement de la personne pendant la pose est quatre fois plus faible. Le risque de flou de « bougé » (document 4) est donc **plus faible** qu'avec le premier réglage. Seule réserve : la profondeur de champ étant réduite (b), la personne sort plus facilement de la zone de netteté si elle avance ou recule.

**II.2 — Modèle corpusculaire.**

### Q13
#### Solution
L'énergie d'un photon de fréquence $\nu$ est :

$$
\boxed{E = h\nu}
$$

$h = 6{,}63\times 10^{-34}$ J·s (constante de Planck) ; $\nu$ en hertz (s⁻¹) ; $E$ s'exprime en joules (J).

### Q14
#### Solution
Surface du diaphragme (diamètre $D = 5$ mm pour f/8) :

$$
S = \frac{\pi D^2}{4} = \frac{\pi \times (5\times 10^{-3})^2}{4} \approx 1{,}96\times 10^{-5}\ \text{m}^2
$$

Puissance reçue (éclairement solaire $\mathcal{E} = 700$ W·m⁻²) :

$$
P = \mathcal{E} S \approx 700 \times 1{,}96\times 10^{-5} \approx 1{,}37\times 10^{-2}\ \text{W}
$$

Énergie reçue pendant $\Delta t = 1/500$ s :

$$
E_{\text{reçue}} = P\Delta t \approx 1{,}37\times 10^{-2} \times \frac{1}{500} \approx 2{,}75\times 10^{-5}\ \text{J}
$$

Énergie d'un photon ($\nu = 5{,}0\times 10^{14}$ Hz) :

$$
E_{\text{photon}} = h\nu = 6{,}63\times 10^{-34} \times 5{,}0\times 10^{14} \approx 3{,}32\times 10^{-19}\ \text{J}
$$

$$
\boxed{N = \frac{E_{\text{reçue}}}{E_{\text{photon}}} \approx \frac{2{,}75\times 10^{-5}}{3{,}32\times 10^{-19}} \approx 8{,}3\times 10^{13}\ \text{photons}}
$$

## Partie III — Le capteur

### Q15
#### Solution
C'est l'**effet photoélectrique**. Son interprétation (quantification de l'énergie lumineuse en photons d'énergie $h\nu$) a été proposée par **Albert Einstein en 1905**.

### Q16
#### Solution
Énergie de seuil du silicium : $W = 1{,}12$ eV $= 1{,}12 \times 1{,}6\times 10^{-19} = 1{,}79\times 10^{-19}$ J. Longueur d'onde seuil :

$$
\lambda_{max} = \frac{hc}{W} = \frac{6{,}63\times 10^{-34} \times 3{,}0\times 10^{8}}{1{,}79\times 10^{-19}} \approx 1{,}11\times 10^{-6}\ \text{m} = 1{,}11\ \mu\text{m}
$$

Le visible s'étend de 400 nm à 800 nm, donc $\lambda < \lambda_{max}$ : chaque photon visible a une énergie $E = hc/\lambda \ge hc/(800\ \text{nm}) \approx 2{,}5\times 10^{-19}$ J $\approx 1{,}55$ eV $> 1{,}12$ eV. **La lumière visible peut donc déclencher l'effet photoélectrique dans le silicium : la valeur 1,12 eV est compatible avec la photographie en lumière visible.**

## Partie IV — Le flash

**IV.1 — Utilisation d'un flash.**

### Q17
#### Solution
Document 7 : portée $= \dfrac{NG \times \text{facteur de sensibilité}}{\text{nombre d'ouverture}}$. À 400 ISO, le facteur vaut 2 ; nombre d'ouverture de f/11 = 11 :

$$
\text{portée} = \frac{12 \times 2}{11} \approx \boxed{2{,}2\ \text{m} \approx 2\ \text{m}}
$$

### Q18
#### Solution
C'est la **seconde interprétation** qui est correcte : le flux lumineux reçu par un objet à la distance $d$ décroît avec $d$. L'éclairement reçu vaut, pour une émission répartie sur une sphère de rayon $d$ :

$$
\mathcal{E}(d) = \frac{P}{4\pi d^2} \propto \frac{1}{d^2}
$$

La **première interprétation est inexacte** : pendant l'ouverture de l'obturateur (au moins 1/250 s d'après le document 4), la lumière parcourt au moins

$$
d = c\,\Delta t = \frac{3{,}0\times 10^{8}}{250} = 1{,}2\times 10^{6}\ \text{m}
$$

et pendant un éclair de 1/880 s (document 7) : $3{,}4\times 10^{5}$ m — toujours très supérieur à la portée (≈ 2 m). Ordre de grandeur : un éclair de ~10 J (Q19) en 1/880 s correspond à $P \sim 9\times 10^{3}$ W ; à $d = 2$ m, $\mathcal{E} \approx 180$ W·m⁻² ; à $d = 4$ m, $\mathcal{E} \approx 45$ W·m⁻² (4 fois moins) : au-delà de quelques mètres, l'éclairement devient insuffisant, d'où la portée limitée.

Le document 7 confirme la seconde interprétation. La portée y est inversement proportionnelle au nombre d'ouverture $x$, et le facteur de sensibilité double quand la sensibilité est multipliée par 4. Or la lumière captée est proportionnelle à la surface du diaphragme (en $1/x^2$) et à l'éclairement de l'objet (en $1/d^2$) : elle reste la même si $d \propto 1/x$, et un capteur 4 fois plus sensible se contente d'un éclairement 4 fois plus faible, donc d'une distance double. La formule de la portée traduit ainsi la décroissance en $1/d^2$, alors qu'une portée fixée par $c\,\Delta t$ ne dépendrait ni de l'ouverture ni de la sensibilité.

**IV.2 — Principe de fonctionnement d'un flash.**

### Q19
#### Solution
Énergie stockée : $E = \frac{1}{2} C U_0^2$, d'où :

$$
U_0 = \sqrt{\frac{2E}{C}} = \sqrt{\frac{2 \times 10}{200\times 10^{-6}}} = \sqrt{10^{5}} \approx \boxed{3{,}2\times 10^{2}\ \text{V} \approx 316\ \text{V}}
$$

**Commentaire** : cette tension est très supérieure à la f.e.m. de la pile (9 V) ; il faut donc un circuit élévateur de tension (hacheur + transformateur) pour charger le condensateur. C'est une tension dangereuse.

### Q20
#### Solution
a) Schéma de la décharge (on ferme l'interrupteur K à $t = 0$) :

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

$u(t)$ est la tension aux bornes du condensateur (flèche pointant vers l'armature de charge $+q = Cu$) ; le courant $i(t)$ sort de cette armature et traverse le tube. La résistance est en convention récepteur, le condensateur en convention générateur : $u = Ri$ et $i = -\dfrac{dq}{dt} = -C\,\dfrac{du}{dt}$. D'où :

$$
\boxed{RC\,\frac{du}{dt} + u = 0}
$$

b) La tension aux bornes du condensateur est continue, donc $u(0) = U_0$ et $u(t) = U_0 e^{-t/(RC)}$. Puissance reçue par le tube : $p(t) = u i = \dfrac{u^2}{R}$, soit :

$$
\boxed{p(t) = \frac{U_0^2}{R}\, e^{-2t/(RC)}}
$$

c) Allure : $p$ est nulle avant la fermeture de K, vaut $p(0^+) = U_0^2/R \approx 10^{5}$ W juste après, puis décroît exponentiellement vers 0 avec la constante de temps $RC/2 = 10^{-4}$ s (la tangente à l'origine coupe l'axe des temps en $t = RC/2$ ; $p$ est négligeable au bout de 0,5 ms environ).

### Q21
#### Solution
Fraction de l'énergie reçue pendant $\Delta t = 1/200$ s :

$$
\frac{E(\Delta t)}{E_{tot}} = \frac{\int_0^{\Delta t} p(t)\,dt}{\frac{1}{2}C U_0^2} = 1 - e^{-2\Delta t/(RC)}
$$

Avec $RC = 200\times 10^{-6} \times 1 = 2\times 10^{-4}$ s et $\Delta t = 5\times 10^{-3}$ s : $\dfrac{2\Delta t}{RC} = 50$, donc :

$$
\boxed{\frac{E(\Delta t)}{E_{tot}} = 1 - e^{-50} \approx 1}
$$

**≈ 100 %** de l'énergie est reçue pendant la durée de l'éclair (la constante de temps $RC = 0{,}2$ ms est très inférieure à 5 ms).

## Partie V — Le stabilisateur d'image

**V.1 — Étude d'un oscillateur mécanique.**

### Q22
#### Solution
La longueur du ressort est $x$ (son extrémité supérieure est en O). À l'équilibre (boîte et plaque immobiles dans le référentiel terrestre galiléen), le poids $mg\,\vec{e_x}$ est compensé par la force de rappel du ressort $-k(x_{eq} - \ell_0)\,\vec{e_x}$ :

$$
k(x_{eq} - \ell_0) = mg
$$

$$
\boxed{x_{eq} = \ell_0 + \frac{mg}{k}}
$$

### Q23
#### Solution
a) **Non** : la boîte est accélérée ($a(t) \ne 0$) par rapport au référentiel terrestre supposé galiléen ; c'est un référentiel **non galiléen**.

b) Deuxième loi de Newton dans le référentiel de la boîte, avec la force d'inertie d'entraînement $\vec{F}_{ie} = -m\vec{a}$ :

$$
\boxed{m\frac{d^2x}{dt^2} = mg - k(x - \ell_0) - \alpha\frac{dx}{dt} - m\,a(t)}
$$

### Q24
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

### Q25
#### Solution
a) L'énoncé donne $X_m = \dfrac{A_m}{\sqrt{(\omega^2 - \omega_0^2)^2 + (\omega_0\omega/Q)^2}}$ (il écrit $\omega_0$ sans carré dans la première parenthèse : coquille, l'homogénéité impose $\omega_0^2$). Aux basses fréquences, $\omega \ll \omega_0$ (et $\omega \ll Q\omega_0$), les termes en $\omega$ sont négligeables devant $\omega_0^4$ sous la racine :

$$
X_m \approx \frac{A_m}{\omega_0^2}
$$

Pour la phase, on écrit l'équation en $X$ de Q24 en notation complexe :

$$
\left(\omega_0^2 - \omega^2 + j\,\frac{\omega_0\omega}{Q}\right) X_m\, e^{j\varphi} = -A_m
$$

Dans le même domaine, la parenthèse se réduit à $\omega_0^2$ : $X_m e^{j\varphi} \approx -A_m/\omega_0^2$, donc $\varphi \approx \pi$. La réponse est alors :

$$
X(t) = X_m\cos(\omega t + \varphi) \approx -\frac{A_m}{\omega_0^2}\cos(\omega t)
$$

Elle est **proportionnelle à l'accélération** $a(t) = A_m\cos(\omega t)$ dans le domaine des basses fréquences $f \ll f_0 = \omega_0/(2\pi)$.

b)

$$
\boxed{X(t) \approx -\frac{a(t)}{\omega_0^2} = -\frac{m}{k}\, a(t)}
$$

Le signe traduit l'inertie de la plaque : quand la boîte accélère vers le bas ($a > 0$), la plaque « reste en arrière » et le ressort se raccourcit ($X < 0$). C'est ce que donne directement l'équation de Q24 quand $X$ varie lentement : les termes en $\ddot X$ et $\dot X$ sont négligeables devant $\omega_0^2 X$.

### Q26
#### Solution
Fréquence propre : $f_0 = \dfrac{\omega_0}{2\pi} = \dfrac{5\times 10^{3}}{2\pi} \approx 8{,}0\times 10^{2}\ \text{Hz}$. D'après le document 8, le spectre du tremblement de la main est entièrement contenu entre 0 et 30 Hz : maximum très marqué vers 1 à 2 Hz (mouvements « volontaires », résonance du bras), bosse secondaire vers 10 Hz (résonance du poignet), amplitude très faible de 15 à 30 Hz (résonance des doigts).

Toutes ces fréquences vérifient $f \le 30\ \text{Hz} \ll f_0$ : le rapport $\omega/\omega_0$ ne dépasse pas $30/800 \approx 0{,}038$, donc $(\omega/\omega_0)^2 \le 1{,}5\times 10^{-3}$. Comme $Q = 5 > 1$, le terme d'amortissement est lui aussi négligeable : $\omega/(Q\omega_0) \le 8\times 10^{-3}$. **La condition de Q25 est remplie** : pour le tremblement de la main, $X(t) \approx -a(t)/\omega_0^2$ à mieux que 1 % près.

**V.2 — Étude d'un condensateur plan.**

### Q27
#### Solution
a) Soit M un point quelconque. Les plans $(M, \vec{e_x}, \vec{e_y})$ et $(M, \vec{e_x}, \vec{e_z})$, orthogonaux au plan chargé, sont des plans de symétrie de la distribution de charges : $\vec{E}(M)$ appartient à chacun d'eux, donc à leur intersection. Le champ est porté par $\vec{e_x}$ : il est **orthogonal au plan chargé**.

La distribution est invariante par toute translation parallèle à $(Oy)$ ou à $(Oz)$ : le champ ne dépend que de la variable **$x$**, soit $\vec{E}(M) = E(x)\,\vec{e_x}$. Le plan chargé $yOz$ est lui-même plan de symétrie, donc $E(-x) = -E(x)$.

Sens : comme $\sigma > 0$, le champ **s'éloigne du plan** (selon $+\vec{e_x}$ pour $x > 0$, selon $-\vec{e_x}$ pour $x < 0$), ce que confirme le calcul de b).

b) Surface de Gauss : cylindre fermé de génératrices parallèles à $(Ox)$, de section $S$, dont les bases sont aux abscisses $x > 0$ et $-x$. Le flux est nul à travers la surface latérale ($\vec{E}$ y est tangent) et vaut $E(x)\,S$ à travers chacune des deux bases (normales sortantes $\pm\vec{e_x}$, $E$ impaire). La charge intérieure est $\sigma S$ :

$$
2 E(x)\, S = \frac{\sigma S}{\varepsilon_0}
$$

$$
\boxed{\vec{E}(M) = \frac{\sigma}{2\varepsilon_0}\,\mathrm{signe}(x)\,\vec{e_x}}
$$

(pour $x > 0$ : $\vec{E} = \dfrac{\sigma}{2\varepsilon_0}\vec{e_x}$.)

### Q28
#### Solution
a) Superposition des champs des deux plans. Entre les plaques ($0 < x < e$), les deux champs sont selon $+\vec{e_x}$ ; à l'extérieur, ils s'opposent :

$$
\boxed{\vec{E} = \frac{\sigma}{\varepsilon_0}\vec{e_x}\ \text{entre les plaques}, \qquad \vec{E} = \vec{0}\ \text{à l'extérieur}}
$$

b) $U_{AB} = V_A - V_B = \displaystyle\int_{0}^{e} E\,dx$ :

$$
\boxed{U_{AB} = \frac{\sigma e}{\varepsilon_0}}
$$

### Q29
#### Solution
a) Par définition $C = Q/U$. Avec $Q = \sigma S$ et $U = \sigma e/\varepsilon_0$ :

$$
U = \frac{Q e}{\varepsilon_0 S}
\quad\Rightarrow\quad
\boxed{C = \frac{\varepsilon_0 S}{e}}
$$

b) La capacité s'exprime en **farads (F)**.

**V.3 — Application à la mesure d'une accélération.**

### Q30
#### Solution
Les armatures portent des charges $\pm Q$ fixées : la densité surfacique $\sigma = Q/S$, donc le champ entre les armatures $E = \sigma/\varepsilon_0 = Q/(\varepsilon_0 S)$ (Q28), ne dépendent pas de leur distance. L'énoncé ne précise pas de quel côté de la plaque se trouve l'armature fixe ; on la suppose au-dessus (côté O) : quand la plaque descend de $X(t) = x(t) - x_{eq}$, la distance entre armatures devient $e + X(t)$. D'après Q28b :

$$
\boxed{U = \frac{Q}{\varepsilon_0 S}\bigl(e + X(t)\bigr)}
$$

(Si l'armature fixe était sous la plaque, il suffirait de changer $X$ en $-X$ dans la suite.)

D'après Q25, aux basses fréquences ($\omega \ll \omega_0$), $X(t) = -\dfrac{m}{k}\,a(t)$, d'où :

$$
U(t) = \frac{Q}{\varepsilon_0 S}\left(e - \frac{m}{k}\,a(t)\right)
$$

$$
\boxed{a(t) = \frac{k}{m}\left(e - \frac{\varepsilon_0 S\, U(t)}{Q}\right)}
$$

$U$ est une fonction affine de $a(t)$ : **la mesure de $U$ donne accès à l'accélération $a(t)$ du boîtier**, pour les fréquences très inférieures à $f_0$, ce qui est le cas du tremblement de la main (Q26).

## Partie VI — Le filtre polarisant

**VI.1 — Rayonnement d'un dipôle oscillant.**

### Q31
#### Solution
a) Moment dipolaire du doublet : $\vec{p} = q\,\overrightarrow{AB}$, dirigé de la charge $-q$ vers la charge $+q$ ; unité SI : le **coulomb-mètre (C·m)**.

b) À l'échelle atomique, $d \sim 0{,}1$ nm, donc $p \sim e \times 10^{-10}$ m :

$$
\boxed{p \sim 1{,}6\times 10^{-19} \times 10^{-10} \approx 10^{-29}\ \text{C·m}}
$$

### Q32
#### Solution
Les trois échelles de longueur sont : $d$ (taille du dipôle), $\lambda = 2\pi c/\omega$ (longueur d'onde du rayonnement) et $r$ (distance d'observation).

- **Approximation dipolaire** : le dipôle est observé de loin, $d \ll r$ (les deux charges sont pratiquement à la même distance de M).
- **Hypothèse non relativiste** : la vitesse de la charge mobile, de l'ordre de $\omega d$, est très inférieure à $c$. Avec $\omega = 2\pi c/\lambda$, cela s'écrit $d \ll \lambda$ : le temps de propagation à l'échelle du dipôle est négligeable devant la période.
- **Zone de rayonnement** : $r \gg \lambda$ (soit $kr \gg 1$) ; seuls subsistent les termes de champ en $1/r$ et l'onde a localement la structure d'une onde plane progressive.

Ces trois inégalités se résument par :

$$
\boxed{d \ll \lambda \ll r}
$$

### Q33
#### Solution
a) Vecteur de Poynting : $\vec{\Pi} = \dfrac{\vec{E}\wedge\vec{B}}{\mu_0}$. $\vec{E}$ et $\vec{B}$ sont perpendiculaires, en phase, avec $E = cB$, et dirigés selon $\vec{e_\theta}$ et $\vec{e_\varphi}$ ; $\vec{\Pi}$ est donc selon $\vec{e_r}$. En moyenne ($\langle\cos^2\rangle = 1/2$) :

$$
\langle\Pi_r\rangle = \frac{\langle E B\rangle}{\mu_0} = \frac{E_{max}^2}{2\mu_0 c}
$$

avec $E_{max} = \dfrac{\mu_0 \omega^2 p_0 \sin\theta}{4\pi r}$ :

$$
P_s = \langle\Pi_r\rangle = \frac{\mu_0\omega^4 p_0^2\sin^2\theta}{32\pi^2 c\, r^2} = K\frac{\omega^4\sin^2\theta}{r^2}
$$

b)

$$
\boxed{K = \frac{\mu_0 p_0^2}{32\pi^2 c}}
$$

### Q34
#### Solution
**Non**, le rayonnement n'est pas isotrope : il dépend de $\theta$ via $\sin^2\theta$. Il est **maximal dans le plan $\theta = \pi/2$** (plan perpendiculaire au dipôle, ici le plan $xOy$) et nul sur l'axe du dipôle ($\theta = 0$).

### Q35
#### Solution
a) Puissance totale = flux de $\vec{\Pi}$ à travers une sphère de rayon $r$ :

$$
P_{tot} = \int_0^{2\pi}\!\!\int_0^{\pi} P_s\, r^2\sin\theta\, d\theta\, d\varphi = 2\pi K\omega^4 \int_0^{\pi}\sin^3\theta\, d\theta
$$

Avec $\int_0^{\pi}\sin^3\theta\,d\theta = 4/3$ :

$$
\boxed{P_{tot} = \frac{8\pi}{3}K\omega^4 = \frac{\mu_0 p_0^2 \omega^4}{12\pi c}}
$$

b) Elle ne dépend pas de $r$ parce que **l'énergie se conserve** : en l'absence d'absorption, toute la puissance émise traverse chaque sphère centrée sur le dipôle ; $P_{tot}$ est la puissance totale rayonnée par le dipôle.

### Q36
#### Solution
Taille d'une molécule de diazote ou de dioxygène : $a \sim 0{,}3$ nm $= 3\times 10^{-10}$ m. Longueur d'onde de la lumière visible : $\lambda \sim 400$–$800$ nm $\sim 5\times 10^{-7}$ m. D'où :

$$
\frac{a}{\lambda} \sim \frac{3\times 10^{-10}}{5\times 10^{-7}} \approx 6\times 10^{-4} \ll 1
$$

**La condition $a \ll \lambda$ est vérifiée pour la diffusion de la lumière visible par les molécules de l'atmosphère.**

**VI.2 — Utilisation d'un filtre polarisant pour augmenter la saturation du bleu du ciel.**

### Q37
#### Solution
Le photographe vise le personnage, dans une direction perpendiculaire aux rayons du soleil : la lumière qu'il reçoit du ciel n'est pas la lumière solaire directe, mais celle que **diffusent** les molécules de l'atmosphère. Chaque molécule se comporte comme un dipôle induit, dont le rayonnement n'est pas isotrope mais part dans toutes les directions autres que son axe (Q34), donc aussi vers le photographe.

À amplitude du champ incident donnée, la puissance rayonnée par un tel dipôle varie en $\omega^4$ (Q33, Q35), donc en $1/\lambda^4$ (diffusion Rayleigh). Rapport entre le bleu ($\lambda_b \approx 450$ nm) et le rouge ($\lambda_r \approx 700$ nm) diffusés :

$$
\frac{P(\lambda_b)}{P(\lambda_r)} = \left(\frac{\lambda_r}{\lambda_b}\right)^4 = \left(\frac{700}{450}\right)^4 \approx 5{,}9
$$

Les courtes longueurs d'onde (bleu) sont environ 6 fois plus diffusées que les longues (rouge). La lumière diffusée que le photographe reçoit du ciel est donc dominée par le bleu → **le ciel paraît bleu**.

### Q38
#### Solution
a) La lumière reçue par le photographe en O provient de la diffusion par les molécules situées vers le ciel, à ~90° de la direction des rayons solaires. Chaque molécule acquiert un moment dipolaire induit $\vec{p_i} = \alpha\vec{E}$ selon le champ incident. D'après Q34, un dipôle ne rayonne pas dans sa propre direction ($\sin\theta = 0$) : seule la composante de $\vec{p_i}$ perpendiculaire à la direction d'observation contribue au rayonnement reçu en O. À 90° des rayons solaires, la composante de $\vec{E}$ située dans le plan de diffusion est parallèle à la direction d'observation (elle ne rayonne pas vers O), tandis que la composante perpendiculaire au plan de diffusion rayonne vers O avec l'amplitude maximale. La lumière diffusée reçue en O est donc **polarisée rectilignement**, perpendiculairement au plan de diffusion (plan contenant le rayon solaire et la direction d'observation).

Avec les axes de la figure 7 : la lumière solaire se propage selon $\vec{e_x}$ et le photographe vise selon $\vec{e_y}$. Le champ incident, transverse, est dans le plan $(yOz)$ ; la composante du dipôle induit selon $\vec{e_y}$ ne rayonne pas vers O, sa composante selon $\vec{e_z}$ rayonne au maximum. La lumière du ciel reçue en O est polarisée selon $\vec{e_z}$ (direction verticale).

b) Le polariseur ne transmet que la projection du champ sur son axe. En alignant son axe sur la polarisation de la lumière du ciel, on transmet toute la lumière bleue polarisée du ciel, tandis que la lumière non polarisée (personnage, voile atmosphérique, reflets diffus) est atténuée de moitié en moyenne (loi de Malus). La proportion de bleu dans l'image augmente → **la saturation du bleu du ciel est renforcée**.

c) C'est à 90° de la direction des rayons solaires que la polarisation de la lumière diffusée est **totale** (Q38a) : l'effet sélectif du filtre y est maximal. Dans les autres directions, elle n'est que partielle ; vers l'avant (0°) ou l'arrière (180°), la lumière diffusée n'est pas polarisée et le filtre n'a aucun effet sélectif.

d) Le polariseur ne transmet que la projection du champ sur son axe : la composante perpendiculaire est absorbée. Pour une lumière non polarisée (celle du personnage et du paysage), la direction du champ est aléatoire et l'intensité transmise vaut en moyenne $I = I_0\langle\cos^2\theta\rangle = I_0/2$ (loi de Malus) : **la moitié de cette lumière est perdue**, quelle que soit l'orientation du filtre (un filtre réel en absorbe un peu plus). Le capteur reçoit moins de lumière : il faut le compenser sur le réglage de l'exposition (durée, ouverture ou sensibilité).

## Partie VII — Traitement numérique des images

### Q39
#### Solution
`img.size` renvoie (largeur, hauteur) = (2592, 1936). Nombre de pixels :

$$
2592 \times 1936 = 5\,018\,112 \approx 5{,}0\times 10^{6}\ \text{pixels}
$$

Chaque pixel étant codé sur un octet :

$$
\boxed{\text{taille} \approx 5{,}0\times 10^{6}\ \text{octets} \approx 5\ \text{Mo}}
$$

### Q40
#### Solution
La boucle doit parcourir toutes les lignes ($i$) et toutes les colonnes ($j$), et le négatif transforme chaque valeur $v$ en $255 - v$ :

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

### Q41
#### Solution
Il faut incrémenter le compteur correspondant à la valeur du pixel lu. **expression 5** (une seule instruction, sans bibliothèque) :

```python
liste_y[p] += 1
```

### Q42
#### Solution
Le négatif applique la transformation $v \mapsto 255 - v$ à chaque pixel : les pixels qui ont la valeur $v$ dans le négatif sont ceux qui avaient la valeur $255 - v$ dans l'image d'origine. L'histogramme du négatif vérifie donc :

$$
\boxed{h_{\text{négatif}}(v) = h_{\text{original}}(255 - v)}
$$

C'est le **symétrique de l'histogramme de la figure 11 par rapport à la valeur 127,5** (miroir gauche-droite), avec les mêmes ordonnées. La figure 11 présente un pic vers 20, son maximum (environ 45 000 pixels) vers 70, un second palier jusque vers 150, un niveau très bas autour de 200 et une remontée en 255. Son symétrique présente une remontée en 0, un niveau très bas autour de 50, un palier, un maximum d'environ 45 000 pixels vers 185 et un pic vers 235 : c'est l'histogramme de la **figure 12b**.

Les autres figures sont à écarter : 12d a la forme de la figure 11 non retournée (avec des ordonnées divisées par 2) ; 12c et 12a sont les figures 11 et 12b retournées de haut en bas (des creux à la place des pics).

## Bilan

- **Partie I (optique géométrique)** : conditions de Gauss (diaphragme) ; conjugaison et grandissement d'une lentille mince, $\overline{A'B'} = -h f'/(L-f') \approx -h f'/L$ ; $d = f'L/(L-f')$ et $L_{min} = f'd_{max}/(d_{max}-f') = 0{,}55$ m ; téléobjectif : image ×2 avec 100 mm (équivalent L/2 = 10 m) ; doublet convergent-divergent : $f_1'+f_2' < e < f_1'$, $d = 3{,}3$ cm, image ≈ 42 mm, équivalent à une focale de 167 mm ; hauteur du Mont Saint-Michel ≈ 1,6×10² m (image de 1,94 mm sur un capteur de 5,7 mm, Q8) ; réfraction plan-convexe : $n\sin i = \sin r$, $OF' \approx R/(n-1)$ ; théorème de Malus.
- **Partie II (lumière)** : triangle d'exposition (de f/8 à f/4, deux crans : surface ×4 → 1/1000 s) ; photon $E = h\nu$ ; N ≈ 8,3×10¹³ photons à travers un diaphragme de 5 mm (1/500 s, 700 W/m², ν = 5×10¹⁴ Hz).
- **Partie III (capteur)** : effet photoélectrique (Einstein, 1905) ; seuil du silicium 1,12 eV ↔ λ_max ≈ 1,11 µm > visible → compatible.
- **Partie IV (flash)** : portée = NG×facteur/ouverture ≈ 2 m ; la portée est limitée par la décroissance en 1/d² de l'éclairement (pas par le trajet de la lumière : cΔt ~ 10⁶ m) ; $U_0 = \sqrt{2E/C} \approx 316$ V ; décharge RC (τ = 0,2 ms), $p(t) = (U_0^2/R)e^{-2t/RC}$, ~100 % de l'énergie en 1/200 s.
- **Partie V (stabilisateur)** : $x_{eq} = \ell_0 + mg/k$ ; référentiel non galiléen (force d'inertie $-ma$) ; oscillateur amorti $\ddot x + (\omega_0/Q)\dot x + \omega_0^2 x = \omega_0^2 x_{eq} - a(t)$, soit $\ddot X + (\omega_0/Q)\dot X + \omega_0^2 X = -a(t)$ ; pour $\omega \ll \omega_0$ : $X = -a/\omega_0^2 = -(m/k)a$ (f₀ ≈ 800 Hz ≫ tremblement, contenu entre 0 et 30 Hz) ; condensateur plan : $E = \sigma/(2\varepsilon_0)$ (un plan), $E = \sigma/\varepsilon_0$ entre les plaques, $C = \varepsilon_0 S/e$ (farad) ; mesure : $U = Q(e+X)/(\varepsilon_0 S)$ donc $a = (k/m)(e - \varepsilon_0 S U/Q)$.
- **Partie VI (polarisation)** : dipôle $p = qd$ (~10⁻²⁹ C·m) ; $d \ll \lambda \ll r$ ; $P_s = K\omega^4\sin^2\theta/r^2$ avec $K = \mu_0 p_0^2/(32\pi^2 c)$, max à θ = π/2 ; $P_{tot} = \mu_0 p_0^2\omega^4/(12\pi c)$ ; Rayleigh : $P \propto 1/\lambda^4$ (bleu ≫ rouge, rapport ~6), molécules ~0,3 nm ≪ λ ; lumière diffusée à 90° polarisée rectilignement ⊥ plan de diffusion ; polariseur = projection sur l'axe, la moitié de la lumière non polarisée est perdue (loi de Malus).
- **Partie VII (Python/PIL)** : 2592×1936 ≈ 5,0×10⁶ octets ; négatif v → 255−v ; histogramme du négatif = symétrique de l'original par rapport à 127,5, soit la figure 12b.
- **Remarques sur l'énoncé** : en Q11a, « r » désigne le rayon $R$ de la face sphérique ; en Q25, il faut lire $\omega_0^2$ dans la première parenthèse de $X_m$ ; en Q30, la position de l'armature fixe n'est pas précisée (hypothèse retenue : au-dessus de la plaque).
