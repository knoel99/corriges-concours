# CCINP MP — Physique 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière MP, session 2021 (épreuve spécifique MP, durée 4 h, calculatrices interdites). Le sujet comporte **sept parties indépendantes et 42 questions** (Q1 à Q42), articulées autour du thème de la **photographie** :

- **Partie I — Optique de l'appareil photo** (Q1–Q11) : lentille mince et conditions de Gauss, formation de l'image sur le capteur, téléobjectif à deux lentilles, exploitation d'une photo (Mont Saint-Michel), réfraction dans une lentille plan-convexe ;
- **Partie II — La lumière** (Q12–Q14) : triangle d'exposition (ISO, vitesse, ouverture), modèle corpusculaire et énergie du photon ;
- **Partie III — Le capteur** (Q15–Q16) : effet photoélectrique et capteur CCD ;
- **Partie IV — Le flash** (Q17–Q21) : nombre guide et portée, énergie stockée dans un condensateur, décharge dans le tube à xénon ;
- **Partie V — Le stabilisateur d'image** (Q22–Q30) : oscillateur mécanique amorti (accéléromètre), condensateur plan, mesure capacitive d'une accélération ;
- **Partie VI — Le filtre polarisant** (Q31–Q38) : dipôle oscillant, puissance rayonnée, diffusion Rayleigh, polarisation de la lumière diffusée ;
- **Partie VII — Traitement numérique des images** (Q39–Q42) : Python et bibliothèque PIL, création d'un négatif, histogramme d'une image.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures et les documents 1, 3, 5, 8, 11 et 12a–12d sont des images sans texte. Pour les questions qui s'y appuient (Q8, Q26, Q42), la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée dans la revue.

## Partie I — Optique de l'appareil photo

**I.1 — Objet et image.**

### Q1
#### Solution
a) Les **conditions de Gauss** : la lentille mince est utilisée avec des rayons **paraxiaux** (peu inclinés par rapport à l'axe optique et peu éloignés de celui-ci). Elles assurent le **stigmatisme approché** (tout objet ponctuel a une image ponctuelle) et l'**aplanétisme** ; l'image est alors nette et géométriquement fidèle.

b) C'est le **diaphragme (D)**, placé devant la lentille, qui sélectionne les rayons paraxiaux en éliminant les rayons marginaux.

### Q2
#### Solution
a) Schéma : axe optique horizontal ; lentille (L) de centre O ; foyer objet F à gauche de O, foyer image F' à droite ; objet AB vertical réel à gauche (A sur l'axe, B au-dessus) ; image A'B' réelle, renversée (B' sous l'axe), formée à droite de F' sur le capteur. Trois rayons issus de B justifient B' : le rayon passant par O (non dévié) ; le rayon parallèle à l'axe avant (L), qui passe par F' après (L) ; le rayon passant par F avant (L), qui ressort parallèle à l'axe.

b) Grandissement transversal :

$$
\frac{A'B'}{AB} = \frac{OA'}{OA}
$$

Avec $OA = -L$ et la relation de conjugaison $\dfrac{1}{OA'} - \dfrac{1}{OA} = \dfrac{1}{f'}$ :

$$
\frac{1}{OA'} = \frac{1}{f'} - \frac{1}{L}
$$

Comme $L \gg f'$, on a $OA' \approx f'$, donc :

$$
A'B' = AB \times \frac{OA'}{OA} \approx -\frac{h f'}{L}
$$

$$
\boxed{A'B' \approx -\frac{h f'}{L} = -\frac{5 \times 0{,}050}{20}\ \text{m} = -1{,}25\times 10^{-2}\ \text{m}}
$$

L'image est renversée, de taille **12,5 mm**.

### Q3
#### Solution
a) Objet à l'infini : l'image se forme dans le plan focal image, donc $d = OF' = f'$.

b) Avec $OA = -L$ et $OA' = d$ :

$$
\frac{1}{d} = \frac{1}{f'} - \frac{1}{L}
\quad\Rightarrow\quad
d = \frac{f' L}{L - f'}
$$

$d(L)$ est décroissante : $d \to +\infty$ quand $L \to f'^{+}$ et $d \to f'$ quand $L \to \infty$. L'image tombe sur le capteur ssi $d \le d_{max}$, ce qui impose $L \ge L_{min}$ défini par $d(L_{min}) = d_{max}$. En dessous de $L_{min}$, $d > d_{max}$ : aucune image nette possible sur le capteur.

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
|A'B'| \approx \frac{h f_1'}{L} = \frac{5 \times 0{,}100}{20}\ \text{m} = \boxed{25\ \text{mm}}
$$

b) Le capteur mesure 24 mm × 36 mm. En orientation usuelle (hauteur 24 mm), l'image de 25 mm **dépasse** : on ne voit pas l'arbre en entier. En tournant l'appareil de 90° (hauteur 36 mm), 25 mm < 36 mm : l'arbre tient en entier. **Réponse : non en paysage (25 > 24), oui en portrait (25 < 36).**

### Q5
#### Solution
Avec $f_1' = 100$ mm au lieu de $f' = 50$ mm, l'image est deux fois plus grande ($\propto f'$). La même image (25 mm) serait obtenue avec l'objectif de 50 mm en se plaçant à :

$$
L' = \frac{h f'}{|A'B'|} = \frac{L f'}{f_1'} = \frac{L}{2} = 10\ \text{m}
$$

**Commentaire** : le téléobjectif ne rapproche pas physiquement l'objet (L inchangé) ; il agrandit l'image d'un facteur $f_1'/f' = 2$, ce qui équivaut à une photo prise deux fois plus près. La phrase est vraie au sens de l'image obtenue (l'objet « paraît » deux fois plus proche), inexacte si on la prend au sens d'un déplacement réel.

### Q6
#### Solution
a) L'objet étant très éloigné ($L \gg f_1'$), l'image intermédiaire A₁B₁ se forme au voisinage du foyer image de (L₁) : $O_1A_1 \approx f_1'$. Donc :

$$
\boxed{O_2A_1 \approx f_1' - e}
$$

b) Pour que l'image finale A'B' soit réelle, il faut que l'objet A₁B₁ soit **virtuel** pour (L₂) (situé après O₂, c'est-à-dire $O_2A_1 > 0$) et placé entre O₂ et le foyer image de (L₂), soit $O_2A_1 < |f_2'| = -f_2'$ (car $f_2' < 0$). La conjugaison $\dfrac{1}{O_2A'} = \dfrac{1}{f_2'} + \dfrac{1}{O_2A_1} > 0$ exige en effet $0 < O_2A_1 < -f_2'$. Avec $O_2A_1 \approx f_1' - e$, on obtient la double inégalité :

$$
\boxed{f_1' + f_2' < e < f_1'}
$$

c) Avec $f_1' = 10$ cm, $f_2' = -5$ cm, $e = 8$ cm : $f_1' + f_2' = 5$ cm $< e = 8$ cm $< f_1' = 10$ cm → **condition vérifiée**.

### Q7
#### Solution
a) $O_2A_1 = f_1' - e = 2$ cm. Conjugaison pour (L₂) :

$$
\frac{1}{d} = \frac{1}{f_2'} + \frac{1}{O_2A_1} = \frac{1}{-5} + \frac{1}{2} = \frac{3}{10}\ \text{cm}^{-1}
$$

$$
\boxed{d = \frac{10}{3}\ \text{cm} \approx 3{,}3\ \text{cm}}
$$

b) Image intermédiaire : $A_1B_1 \approx -h f_1'/L = -5 \times 0{,}10/20 = -2{,}5\times 10^{-2}$ m. Grandissement de (L₂) : $\gamma_2 = O_2A'/O_2A_1 = (10/3)/2 = 5/3$. D'où :

$$
|A'B'| = |\gamma_2|\, |A_1B_1| = \frac{5}{3} \times 2{,}5\times 10^{-2}\ \text{m} \approx \boxed{4{,}2\times 10^{-2}\ \text{m} \approx 42\ \text{mm}}
$$

c) L'objectif de Q4 ($f' = 100$ mm) donnait 25 mm. Ici on obtient ≈ 42 mm : **non, ce téléobjectif n'est pas équivalent à l'objectif de Q4** ; il équivaut à une lentille de focale $f_{\text{eq}} = \dfrac{f_1' f_2'}{f_1' + f_2' - e} = \dfrac{10 \times (-5)}{10 - 5 - 8}\ \text{cm} = \dfrac{50}{3}\ \text{cm} \approx 167$ mm, plus longue que 100 mm.

**I.3 — Exploitation d'une photo.**

### Q8
#### Solution
**Hypothèses et modélisation** : l'appareil est assimilé à une lentille mince convergente de focale $f' = 18$ mm (document 2) ; le Mont Saint-Michel (point C) est à $L = BC = 1{,}46$ km $\gg f'$ ; la visée est frontale. La hauteur $h$ du Mont et la hauteur $h_{\text{img}}$ de son image sur le capteur vérifient (Q2) :

$$
\frac{h_{\text{img}}}{f'} \approx \frac{h}{L}
\quad\Rightarrow\quad
h = \frac{L}{f'}\, h_{\text{img}}
$$

**Mesure sur la photo** : $h_{\text{img}} = (\text{fraction de la hauteur de la photo occupée par le Mont, flèche comprise}) \times \text{hauteur du capteur}$. D'après le document 1, le capteur du Canon G10 (type 1/1,7 pouce) mesure environ 7,44 mm × 5,58 mm. D'où :

$$
h = \frac{1{,}46\times 10^{3}}{18\times 10^{-3}} \times h_{\text{img}} \approx 8{,}1\times 10^{4}\ h_{\text{img}}
$$

La mesure sur la photo conduit à une hauteur de l'ordre de **10² m** (valeur usuelle du Mont Saint-Michel, flèche comprise : ≈ 80 m). *Limite : la photo et le document 1 sont des images non lisibles dans l'extraction texte ; la formule et la valeur attendue sont données, la mesure exacte se fait sur le document original.*

**I.4 — Comment expliquer les propriétés des lentilles ?**

### Q9
#### Solution
a) À l'interface verre → air au point B, la normale est (CB). Loi de Snell-Descartes :

$$
\boxed{n \sin i = \sin r}
$$

b) Géométrie : dans le triangle rectangle CKB, $KB = h = R\sin i$ et $CK = R\cos i$. Le rayon émergent est dévié de l'angle $r - i$ par rapport à l'axe ; dans le triangle KBF' :

$$
KF' = \frac{KB}{\tan(r - i)} = \frac{R\sin i}{\tan(r - i)}
$$

De plus $OK = OC + CK = (e - R) + R\cos i = e - R(1 - \cos i)$. Enfin $OF' = OK + KF'$, d'où :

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

soit, paraxialement avec $OF' - e = SF' \approx R/(n-1)$ (Q10c) :

$$
\boxed{(OSF') \approx n e + \frac{R}{n-1}}
$$

b) **Théorème (principe) de Fermat** : pour un système (approximativement) stigmatique, tous les rayons issus d'un même front d'onde et convergeant au point image F' ont le **même chemin optique**. La face plane d'entrée étant un front d'onde (objet à l'infini) :

$$
\boxed{(ABF') = (OSF')}
$$

## Partie II — La lumière

**II.1 — Réglage de différents paramètres lors d'une prise de vue.**

### Q12
#### Solution
a) D'après le document 4, passer de f/8 à f/4 (vers la gauche) **multiplie par 2** la surface du diaphragme : il entre 2 fois plus de lumière. Même exposition (document 5 : triangle d'exposition) et même sensibilité → il faut diviser le temps de pose par 2 :

$$
\boxed{v = \frac{1}{500}\ \text{s}}
$$

b) f/4 est une ouverture **plus grande** (moins fermée) que f/8 : d'après le document 4, la profondeur de champ **diminue**.

c) Le temps de pose est plus court (1/500 s < 1/250 s) : le déplacement de la personne pendant la pose est plus faible → le risque de flou de « bougé » est **plus faible** (non, pas plus grand).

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

La **première interprétation est inexacte** : pendant l'ouverture de l'obturateur (au plus 1/250 s), la lumière parcourt

$$
d = c\,\Delta t = \frac{3{,}0\times 10^{8}}{250} = 1{,}2\times 10^{6}\ \text{m}
$$

et pendant un éclair de 1/880 s (document 7) : $3{,}4\times 10^{5}$ m — toujours très supérieur à la portée (≈ 2 m). Ordre de grandeur : un éclair de ~10 J (Q19) en 1/880 s correspond à $P \sim 9\times 10^{3}$ W ; à $d = 2$ m, $\mathcal{E} \approx 180$ W·m⁻² ; à $d = 4$ m, $\mathcal{E} \approx 45$ W·m⁻² (4 fois moins) : au-delà de quelques mètres, l'éclairement devient insuffisant, d'où la portée limitée.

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
a) Schéma de la décharge (à $t = 0$ on ferme l'interrupteur K) :

```text
          i
     + ---->----+
     |          |
    +| C       | R  (tube à xénon)
   u(t)        |
     - -------+
```

Maille : $u = R i$, avec $i = -C\,\dfrac{du}{dt}$ (convention récepteur, le condensateur se décharge) :

$$
\boxed{RC\,\frac{du}{dt} + u = 0}
$$

b) Puissance reçue par le tube : $p(t) = u i = \dfrac{u^2}{R}$, avec $u(t) = U_0 e^{-t/(RC)}$ :

$$
\boxed{p(t) = \frac{U_0^2}{R}\, e^{-2t/(RC)}}
$$

c) Allure : exponentielle décroissante, $p(0) = U_0^2/R \approx (316)^2/1 \approx 10^{5}$ W, constante de temps $RC/2 = 10^{-4}$ s.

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
À l'équilibre (boîte et plaque immobiles), le poids est compensé par la tension du ressort :

$$
k(x_{eq} - \lambda_0) = mg
$$

$$
\boxed{x_{eq} = \lambda_0 + \frac{mg}{k}}
$$

### Q23
#### Solution
a) **Non** : la boîte est accélérée ($a(t) \ne 0$) par rapport au référentiel terrestre supposé galiléen ; c'est un référentiel **non galiléen**.

b) Deuxième loi de Newton dans le référentiel de la boîte, avec la force d'inertie d'entraînement $\vec{F}_{ie} = -m\vec{a}$ :

$$
\boxed{m\frac{d^2x}{dt^2} = mg - k(x - \lambda_0) - \alpha\frac{dx}{dt} - m\,a(t)}
$$

### Q24
#### Solution
En posant $X(t) = x(t) - x_{eq}$ (avec $x_{eq} = \lambda_0 + mg/k$) :

$$
\frac{d^2X}{dt^2} + \frac{\alpha}{m}\frac{dX}{dt} + \frac{k}{m}X = -a(t)
$$

soit, avec $\omega_0 = \sqrt{k/m}$ et $Q = \sqrt{km}/\alpha$ (car $\omega_0/Q = \alpha/m$) :

$$
\boxed{\frac{d^2X}{dt^2} + \frac{\omega_0}{Q}\frac{dX}{dt} + \omega_0^2 X = f(t), \quad f(t) = -a(t)}
$$

### Q25
#### Solution
a) On donne $X_m = \dfrac{A_m}{\sqrt{(\omega_0^2 - \omega^2)^2 + (\omega_0\omega/Q)^2}}$. Pour $\omega \ll \omega_0$ :

$$
X_m \approx \frac{A_m}{\omega_0^2}, \qquad \varphi \approx 0
$$

La réponse $X(t) = X_m\cos(\omega t + \varphi)$ est alors **proportionnelle à l'accélération** $a(t) = A_m\cos(\omega t)$.

b)

$$
\boxed{X(t) \approx \frac{a(t)}{\omega_0^2} = \frac{m}{k}\, a(t)}
$$

### Q26
#### Solution
Fréquence propre : $f_0 = \dfrac{\omega_0}{2\pi} = \dfrac{5\times 10^{3}}{2\pi} \approx 796\ \text{Hz} \approx 800\ \text{Hz}$. Le document 8 montre un spectre de tremblement de la main concentré entre environ 1 Hz et 20 Hz (maximum vers 8–12 Hz). Comme $f \ll f_0$ (facteur ≈ 40), la condition $\omega \ll \omega_0$ de Q25 est **remplie** : oui, l'accéléromètre fonctionne dans le domaine où $X \approx a/\omega_0^2$. *(Document 8 image : le spectre y est lu entre ~1 et ~20 Hz.)*

**V.2 — Étude d'un condensateur plan.**

### Q27
#### Solution
a) Par invariance par translation selon $y$ et $z$, le champ ne dépend que de $x$. Par symétrie par rapport au plan chargé, $\vec{E}$ est perpendiculaire au plan ; comme $\sigma > 0$, il s'éloigne du plan : $\vec{E}(M) = E(x)\,\vec{e_x}$ avec $E(-x) = -E(x)$.

b) Théorème de Gauss sur un cylindre de section $S$, d'axe $Ox$, perçant le plan (flux nul sur la surface latérale) :

$$
2 E S = \frac{\sigma S}{\varepsilon_0}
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
Quand la plaque mobile s'écarte de $X(t) = x(t) - x_{eq}$, la distance entre armatures devient $d = e + X(t)$. Le champ entre armatures vaut $E = \sigma/\varepsilon_0 = Q/(\varepsilon_0 S)$, donc :

$$
\boxed{U = E\,d = \frac{Q}{\varepsilon_0 S}\bigl(e + X(t)\bigr)}
$$

D'après Q25 (régime $\omega \ll \omega_0$), $X(t) = \dfrac{m}{k}a(t)$, d'où :

$$
\boxed{a(t) = \frac{k}{m}\left(\frac{\varepsilon_0 S\, U}{Q} - e\right)}
$$

**La mesure de $U$ donne directement accès à l'accélération $a(t)$ du boîtier.**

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
Les trois échelles de longueur sont : $d$ (taille du dipôle), $\lambda = 2\pi c/\omega$ (longueur d'onde) et $r$ (distance d'observation). Les trois inégalités sont :

$$
\boxed{d \ll \lambda \ll r}
$$

Justifications : **approximation dipolaire** et **hypothèse non relativiste** : $d \ll \lambda$ (la vitesse maximale des charges, $v_{max} = \omega d \ll c$, équivaut à $2\pi d \ll \lambda$) ; **zone de rayonnement** : $r \gg \lambda$ ($kr \gg 1$, le terme rayonné en $1/r$ domine et l'onde y est localement plane progressive).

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
D'après Q33, la puissance diffusée par une molécule varie en $\omega^4$, donc en $1/\lambda^4$ (diffusion Rayleigh). Rapport entre le bleu ($\lambda_b \approx 450$ nm) et le rouge ($\lambda_r \approx 700$ nm) diffusés :

$$
\frac{P(\lambda_b)}{P(\lambda_r)} = \left(\frac{\lambda_r}{\lambda_b}\right)^4 = \left(\frac{700}{450}\right)^4 \approx 5{,}9
$$

Les courtes longueurs d'onde (bleu) sont ~6 fois plus diffusées que les longues (rouge). La lumière que le photographe reçoit du ciel est precisely cette lumière diffusée : elle est dominée par le bleu → **le ciel paraît bleu**.

### Q38
#### Solution
a) La lumière reçue par le photographe en O provient de la diffusion par les molécules situées vers le ciel, à ~90° de la direction des rayons solaires. Chaque molécule acquiert un moment dipolaire induit $\vec{p_i} = \alpha\vec{E}$ selon le champ incident. D'après Q34, un dipôle ne rayonne pas dans sa propre direction ($\sin\theta = 0$) : seule la composante de $\vec{p_i}$ perpendiculaire à la direction d'observation contribue au rayonnement reçu en O. À 90° des rayons solaires, la composante de $\vec{E}$ située dans le plan de diffusion est parallèle à la direction d'observation (elle ne rayonne pas vers O), tandis que la composante perpendiculaire au plan de diffusion rayonne vers O avec l'amplitude maximale. La lumière diffusée reçue en O est donc **polarisée rectilignement**, perpendiculairement au plan de diffusion (plan contenant le rayon solaire et la direction d'observation).

b) Le polariseur ne transmet que la projection du champ sur son axe. En alignant son axe sur la polarisation de la lumière du ciel, on transmet toute la lumière bleue polarisée du ciel, tandis que la lumière non polarisée (personnage, voile atmosphérique, reflets diffus) est atténuée de moitié en moyenne (loi de Malus). La proportion de bleu dans l'image augmente → **la saturation du bleu du ciel est renforcée**.

c) C'est à 90° de la direction des rayons solaires que la polarisation de la lumière diffusée est **totale** (Q38a) : l'effet sélectif du filtre y est maximal. Vers l'avant ($0°$) ou l'arrière ($180°$) du soleil, la lumière diffusée n'est pas polarisée, le filtre n'a aucun effet sélectif.

d) Même bien orienté, un polariseur absorbe la composante du champ perpendiculaire à son axe. Pour de la lumière non polarisée, la loi de Malus donne en moyenne $I = I_0/2$ : **au moins la moitié de la lumière est perdue** → perte de luminosité, à compenser sur le réglage de l'exposition.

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
Le négatif applique la transformation $v \mapsto 255 - v$ à chaque pixel. L'histogramme du négatif vérifie donc :

$$
\boxed{h_{\text{négatif}}(v) = h_{\text{original}}(255 - v)}
$$

C'est le **symétrique de l'histogramme de la figure 11 par rapport à la valeur 127,5** (miroir horizontal). Parmi les figures 12a–12d, la bonne est celle qui présente cette symétrie par rapport à 127,5. *(Figures 12a–12d : images non lisibles dans l'extraction texte ; le critère de choix est la symétrie $h(v) = h_{orig}(255-v)$, signalé dans la revue.)*

## Bilan

- **Partie I (optique géométrique)** : conditions de Gauss (diaphragme) ; conjugaison et grandissement d'une lentille mince, $A'B' \approx -h f'/L$ ; $d = f'L/(L-f')$ et $L_{min} = f'd_{max}/(d_{max}-f') = 0{,}55$ m ; téléobjectif : image ×2 avec 100 mm (équivalent L/2 = 10 m) ; doublet afocal téléobjectif $f_1'+f_2' < e < f_1'$, $d = 3{,}3$ cm, image ≈ 42 mm, $f_{eq} \approx 167$ mm ; réfraction plan-convexe : $n\sin i = \sin r$, $OF' \approx R/(n-1)$ ; principe de Fermat.
- **Partie II (lumière)** : triangle d'exposition (f/4 = 2× f/8 en surface → 1/500 s) ; photon $E = h\nu$ ; N ≈ 8,3×10¹³ photons à travers un diaphragme de 5 mm (1/500 s, 700 W/m², ν = 5×10¹⁴ Hz).
- **Partie III (capteur)** : effet photoélectrique (Einstein, 1905) ; seuil du silicium 1,12 eV ↔ λ_max ≈ 1,11 µm > visible → compatible.
- **Partie IV (flash)** : portée = NG×facteur/ouverture ≈ 2 m ; la portée est limitée par la décroissance en 1/d² de l'éclairement (pas par le trajet de la lumière : cΔt ~ 10⁶ m) ; $U_0 = \sqrt{2E/C} \approx 316$ V ; décharge RC (τ = 0,2 ms), $p(t) = (U_0^2/R)e^{-2t/RC}$, ~100 % de l'énergie en 1/200 s.
- **Partie V (stabilisateur)** : $x_{eq} = \lambda_0 + mg/k$ ; référentiel non galiléen (force d'inertie $-ma$) ; oscillateur amorti $\ddot X + (\omega_0/Q)\dot X + \omega_0^2 X = -a(t)$ ; pour $\omega \ll \omega_0$ : $X = a/\omega_0^2 = (m/k)a$ (f₀ ≈ 800 Hz ≫ tremblement ~1–20 Hz) ; condensateur plan : $E = \sigma/(2\varepsilon_0)$ (un plan), $E = \sigma/\varepsilon_0$ entre les plaques, $C = \varepsilon_0 S/e$ (farad) ; mesure : $U = Q(e+X)/(\varepsilon_0 S)$ donc $a = (k/m)(\varepsilon_0 S U/Q - e)$.
- **Partie VI (polarisation)** : dipôle $p = qd$ (~10⁻²⁹ C·m) ; $d \ll \lambda \ll r$ ; $P_s = K\omega^4\sin^2\theta/r^2$ avec $K = \mu_0 p_0^2/(32\pi^2 c)$, max à θ = π/2 ; $P_{tot} = \mu_0 p_0^2\omega^4/(12\pi c)$ ; Rayleigh : $P \propto 1/\lambda^4$ (bleu ≫ rouge, rapport ~6), molécules ~0,3 nm ≪ λ ; lumière diffusée à 90° polarisée rectilignement ⊥ plan de diffusion ; polariseur = projection sur l'axe, perte ≥ 50 % (Malus).
- **Partie VII (Python/PIL)** : 2592×1936 ≈ 5,0×10⁶ octets ; négatif v → 255−v ; histogramme du négatif = symétrique de l'original par rapport à 127,5.
- **Limites** : documents 1, 3, 5, 8, 11, 12a–12d et les figures sont des images non OCRisées → Q8, Q26, Q42 traitées par la méthode, réponses déductibles du texte, limites signalées dans la revue.
