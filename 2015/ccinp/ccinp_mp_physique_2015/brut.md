# CCINP MP — Physique 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière MP, session 2015 (durée 4 h, calculatrices interdites, applications numériques approchées). Le sujet comporte **deux problèmes indépendants** :

- **Problème I — « Une autre voie vers la fusion thermonucléaire : les Z machines »** (36 questions, de I.1.a à I.10.d) : inductance propre d'un câble coaxial (symétries, théorème d'Ampère, flux, coefficient d'auto-inductance) ; étude de trois extraits de thèses en annexes sur les hautes puissances pulsées (striction magnétique, Z-pinch, fusion thermonucléaire) ; conservation du flux magnétique dans un circuit inductif indéformable puis déformable, amplification de courant ; optimisation géométrique et énergétique d'un dispositif de compression de flux.
- **Problème II — Caractérisation d'une lame de verre d'épaisseur e et d'indice n** (37 questions, de II.1 à II.18) : optique géométrique en conditions de Gauss (lame à faces parallèles, viseur à frontale fixe, dispositif d'autocollimation à miroirs, lame semi-réfléchissante et lentilles) puis interférences à deux ondes (franges d'égale inclinaison, spectre cannelé).

**Limite de la source** : le fichier texte est une extraction sans OCR des figures 1 à 10 ni des documents réponse A1–F. Les questions de tracé (II.3, II.4, II.9, II.11.a, II.15.a) sont traitées par la méthode de tracé ; les figures E et F (interfrange, spectre cannelé) ne sont pas lisibles : les relations sont établies mais aucune valeur graphique n'est inventée. La géométrie de la figure 4 est interprétée par cohérence avec I.7.c et I.8.a (détail dans la revue).

## Problème I — Une autre voie vers la fusion thermonucléaire : les Z machines

**Données** : $\varepsilon_0 = \dfrac{1}{36\pi\times 10^{9}}\ \text{F}\cdot\text{m}^{-1}$ ; $\mu_0 = 4\pi\times 10^{-7}\ \text{H}\cdot\text{m}^{-1}$ ; $\ln 1{,}1 \cong 0{,}13$ ; $\ln 3 \cong 1{,}1$ ; $\ln 7{,}1 \cong 2{,}0$ ; $\ln 40 \cong 3{,}7$.

## Partie I — Inductance dans une configuration coaxiale

### I.1.a
#### Solution
La distribution de courant est invariante par rotation autour de l'axe $z'z$ et par translation selon $z'z$ : le champ ne dépend que de $\rho$. Tout plan méridien (plan contenant l'axe et le point M) est un plan de symétrie de la distribution de courant pour les composantes radiale et axiale, et un plan d'antisymétrie pour la composante orthoradiale : le champ magnétique est donc orthoradial :

$$\vec{B}(M) = B(\rho)\,\vec{e_\varphi}$$

### I.1.b
#### Solution
Théorème d'Ampère appliqué à un cercle de rayon $\rho$ centré sur l'axe, dans le milieu de perméabilité $\mu_0$ :

$$\oint \vec{B}\cdot\vec{dl} = \mu_0 I_{\text{enlacé}}$$

Pour $\rho < a$ : aucun courant n'est enlacé ($I_{\text{enlacé}} = 0$), donc :

$$\boxed{\vec{B}(M) = \vec{0} \quad (\rho < a)}$$

Pour $\rho > b$ : le courant $+I$ de l'âme et le courant $-I$ de la gaine se compensent ($I_{\text{enlacé}} = 0$), donc :

$$\boxed{\vec{B}(M) = \vec{0} \quad (\rho > b)}$$

### I.1.c
#### Solution
Pour $a < \rho < b$, le courant enlacé vaut $I$ :

$$2\pi\rho\, B(\rho) = \mu_0 I$$

$$\boxed{\vec{B}(M) = \frac{\mu_0 I}{2\pi\rho}\,\vec{e_\varphi} \quad (a < \rho < b)}$$

### I.2.a
#### Solution
La surface rectangulaire (PQRS), de longueur $l$ selon $z$ et de largeur $b-a$ selon $\rho$, est orientée selon $+\vec{e_\varphi}$. Le flux de $\vec{B}$ à travers cette surface vaut :

$$\Phi = \int_0^l\!\!\int_a^b B(\rho)\,d\rho\,dz = l\int_a^b \frac{\mu_0 I}{2\pi\rho}\,d\rho$$

$$\boxed{\Phi = \frac{\mu_0 I l}{2\pi}\,\ln\frac{b}{a}}$$

### I.2.b
#### Solution
Par définition du coefficient d'auto-inductance (inductance propre), $\Phi = L I$, donc :

$$\boxed{L = \frac{\mu_0 l}{2\pi}\,\ln\frac{b}{a}}$$

### I.2.c
#### Solution
Avec $l = 1\ \text{m}$, $a = 1\ \text{mm}$, $b = 3\ \text{mm}$ ($b/a = 3$, $\ln 3 \cong 1{,}1$) :

$$L = 2\times 10^{-7} \times 1 \times 1{,}1$$

$$\boxed{L = 2{,}2\times 10^{-7}\ \text{H} = 0{,}22\ \mu\text{H}}$$

### I.2.d
#### Solution
Avec $l = 66\ \text{mm} = 0{,}066\ \text{m}$, $a = 1{,}0\ \text{mm}$, $b = 40\ \text{mm}$ ($b/a = 40$, $\ln 40 \cong 3{,}7$) :

$$L = 2\times 10^{-7} \times 0{,}066 \times 3{,}7$$

$$\boxed{L \approx 4{,}9\times 10^{-8}\ \text{H} \approx 49\ \text{nH}}$$

## Partie II — Contexte des hautes puissances pulsées (annexes 1, 2 et 3)

### I.3.a
#### Solution
**Striction magnétique** : un courant circulant dans un conducteur cylindrique y induit un champ magnétique orthoradial qui se couple au courant par la force de Lorentz volumique $\vec{j}\wedge\vec{B}$, dirigée vers l'axe du cylindre. Le conducteur est donc comprimé radialement, « étranglé » sur lui-même.

### I.3.b
#### Solution
**Z-pinch** : si le courant est une impulsion très intense (des millions d'ampères) et très brève (environ 100 ns), le conducteur passe à l'état de plasma ; les forces de Lorentz implose ce plasma vers l'axe (phase d'implosion), puis, lors de la stagnation sur l'axe, l'énergie cinétique est convertie brutalement en énergie interne et rayonnée (émission intense de rayonnement X). Le « Z » rappelle que le courant circule selon l'axe $z$ de la colonne de plasma (par opposition au $\theta$-pinch, où il circule azimutalement).

### I.3.c
#### Solution
Lors de l'implosion puis de la stagnation, le plasma est porté à très haute température et comprimé à très haute densité : on se rapproche ainsi des conditions du critère de Lawson ($n\,T\,\tau$ suffisant) pour la fusion thermonucléaire contrôlée (réaction D-T), le confinement étant assuré magnétiquement par le champ propre du courant (c'est le principe du confinement magnétique, ici transitoire).

### I.4.a
#### Solution
Les deux actions nécessaires au fonctionnement optimal d'une machine à hautes puissances pulsées sont : (1) **stocker l'énergie lentement**, en régime quasi statique, dans des condensateurs ou des machines tournantes ; (2) **la restituer à la charge en un temps très bref**, en comprimant temporellement le transfert d'énergie, ce qui crée la forte puissance.

### I.4.b
#### Solution
$$P = \frac{E}{\tau} = \frac{1\times 10^{6}\ \text{J}}{100\times 10^{-9}\ \text{s}}$$

$$\boxed{P = 10^{13}\ \text{W} = 10\ \text{TW}}$$

Un réacteur nucléaire conventionnel de centrale délivre une puissance moyenne d'environ $1\ \text{GW} = 10^{9}\ \text{W}$ (électrique) : la puissance pulsée est environ $10^{4}$ fois plus grande.

## Partie III — Conservation du flux magnétique et amplification en courant

### I.5.a
#### Solution
Après la fermeture de K (générateur déconnecté), la maille du circuit série $(L, r)$ s'écrit :

$$\boxed{L\frac{di}{dt} + r\,i = 0}$$

### I.5.b
#### Solution
Équation du premier ordre, de condition initiale $i(0) = I_0$ :

$$\boxed{i(t) = I_0\,e^{-rt/L}}$$

### I.5.c
#### Solution
Allure : exponentielle décroissante de $I_0$ vers 0.

```
i
I0 |*
   |  *
   |    * .........  tend vers 0
   +--------------------> t
        tau = L/r
```

Le temps caractéristique est la constante de temps :

$$\boxed{\tau = \frac{L}{r}}$$

(c'est le temps au bout duquel $i = I_0/e \approx 0{,}37\,I_0$).

### I.5.d
#### Solution
Si $r \to 0$, l'équation devient $L\,di/dt = 0$ : on peut légitimement considérer que **l'intensité est conservée**, $i(t) = I_0$ constante.

### I.5.e
#### Solution
Le flux magnétique à travers le circuit vaut $\Phi = L\,i$. Le circuit étant indéformable, $L$ est constant ; comme $i$ est constant (I.5.d), on en déduit la conservation du flux :

$$\boxed{\Phi = L\,I_0 = \text{constante}}$$

### I.5.f
#### Solution
La force électromotrice d'induction vaut $e_i = -d\Phi/dt$ ; le flux étant conservé :

$$\boxed{e_i(t) = 0}$$

### I.6.a
#### Solution
Pour un circuit déformable de résistance négligeable ($r \approx 0$), la loi des mailles généralisée s'écrit $d(Li)/dt + r\,i = 0$, soit $d\Phi/dt = 0$ puisque $r = 0$. La force électromotrice d'induction est donc nulle à tout instant :

$$\boxed{e_i(t) = -\frac{d\Phi}{dt} = 0}$$

### I.6.b
#### Solution
Puisque $d\Phi/dt = 0$, le flux magnétique est conservé au cours du temps :

$$\boxed{\Phi(t) = L(t)\,i(t) = L_0 I_0 = \text{constante}}$$

### I.6.c
#### Solution
De $\Phi = L(t)\,i(t) = L_0 I_0$, on tire $i(t) = L_0 I_0 / L(t)$ : **l'intensité augmente quand l'inductance diminue**. D'après I.2.b, $L = \frac{\mu_0 l}{2\pi}\ln\frac{b}{a}$ : il faut diminuer $\ln(b/a)$, c'est-à-dire rapprocher la gaine de l'âme (diminuer $b$ ou augmenter $a$, soit $b/a \to 1$) — une **compression radiale** du dispositif (écrasement de l'isolant entre âme et gaine) élève donc le courant bien au-delà de $I_0$.

## Partie IV — Optimisation du dispositif de compression

### I.7.a
#### Solution
Pendant la phase de compression, la boucle de courant $I(t)$ est modélisée par l'association en série de l'inductance morte $L_f$ (partie « pinch ») et de l'inductance de compression $L$ (variable avec la position $R$ du liner) :

```
   ┌───── Lf ────── L(R) ──────┐
   │                            │
   └────────── I(t) ────────────┘
```

### I.7.b
#### Solution
Deux inductances en série s'ajoutent :

$$\boxed{L_{\text{eq}} = L_f + L}$$

On note $L_{\text{eq}0}$ sa valeur au début de la compression ($R = R_0$) et $L_{\text{eq}f}$ sa valeur finale.

### I.7.c
#### Solution
Les deux inductances sont du type coaxial de la partie I. La partie de compression (hauteur $H-h$, rayons intérieur $r_b$ et extérieur $R_0$) et la partie morte (hauteur $h$, rayons $r_b$ et $r$) donnent :

$$L_{\text{eq}0} = \frac{\mu_0 (H-h)}{2\pi}\ln\frac{R_0}{r_b} + \frac{\mu_0 h}{2\pi}\ln\frac{r}{r_b}$$

$$\boxed{L_{\text{eq}0} = \frac{\mu_0}{2\pi}\left[(H-h)\ln\frac{R_0}{r_b} + h\ln\frac{r}{r_b}\right]}$$

### I.7.d
#### Solution
Le flux piégé à la fermeture de l'orifice d'injection secondaire ($I = I_0$) vaut $\Phi_0 = L_{\text{eq}0}\,I_0$ :

$$\boxed{\Phi_0 = \frac{\mu_0 I_0}{2\pi}\left[(H-h)\ln\frac{R_0}{r_b} + h\ln\frac{r}{r_b}\right]}$$

### I.8.a
#### Solution
La compression optimale s'achève quand le liner atteint $R = r_b$, ce qui annule l'inductance de compression ($\ln(r_b/r_b) = 0$) :

$$\boxed{L_{\text{eq}f} = L_f = \frac{\mu_0 h}{2\pi}\ln\frac{r}{r_b}}$$

La conservation du flux ($L_{\text{eq}0} I_0 = L_{\text{eq}f} I_{\max}$) donne :

$$\boxed{\frac{I_{\max}}{I_0} = \frac{L_{\text{eq}0}}{L_{\text{eq}f}} = \frac{(H-h)\ln\dfrac{R_0}{r_b} + h\ln\dfrac{r}{r_b}}{h\ln\dfrac{r}{r_b}}}$$

### I.8.b
#### Solution
Le gain vaut $1 + \frac{H-h}{h}\cdot\frac{\ln(R_0/r_b)}{\ln(r/r_b)}$ : pour une compression optimale, il faut **maximiser $H/h$**, c'est-à-dire prendre $H \gg h$ (partie compressible la plus longue possible devant la partie morte).

### I.8.c
#### Solution
Il faut maximiser $\ln(R_0/r_b)$ et minimiser $\ln(r/r_b)$ : choisir **$R_0$ aussi grand que possible, $r_b$ aussi petit que possible, et $r$ aussi proche que possible de $r_b$** (partie morte de faible section et de faible gap, $r \to r_b$).

### I.8.d
#### Solution
Avec $H = 0{,}15\ \text{m}$, $h = 0{,}020\ \text{m}$, $r_b = 0{,}0070\ \text{m}$, $r = 0{,}0080\ \text{m}$, $R_0 = 0{,}050\ \text{m}$ : $\ln(R_0/r_b) = \ln 7{,}1 \cong 2{,}0$ et $\ln(r/r_b) = \ln 1{,}14 \cong 0{,}13$.

$$\frac{I_{\max}}{I_0} = \frac{0{,}13 \times 2{,}0 + 0{,}020 \times 0{,}13}{0{,}020 \times 0{,}13} = \frac{0{,}2626}{0{,}0026}$$

$$\boxed{\frac{I_{\max}}{I_0} \approx 1{,}0\times 10^{2}}$$

$$\boxed{I_{\max} \approx 101 \times 1{,}2\times 10^{6}\ \text{A} \approx 1{,}2\times 10^{8}\ \text{A} \approx 120\ \text{MA}}$$

### I.9.a
#### Solution
L'énergie stockée dans une bobine d'inductance $L$ parcourue par un courant $I$ vaut :

$$\boxed{E = \frac{1}{2} L I^{2}}$$

### I.9.b
#### Solution
À l'instant initial et à l'instant final :

$$\boxed{E_0 = \frac{1}{2} L_{\text{eq}0}\,I_0^{2}}$$

$$\boxed{E_f = \frac{1}{2} L_{\text{eq}f}\,I_{\max}^{2}}$$

### I.9.c
#### Solution
Avec $I_{\max} = \frac{L_{\text{eq}0}}{L_{\text{eq}f}} I_0$ (flux conservé) :

$$E_f = \frac{1}{2}L_{\text{eq}f}\left(\frac{L_{\text{eq}0} I_0}{L_{\text{eq}f}}\right)^{2} = \frac{L_{\text{eq}0}}{L_{\text{eq}f}}\,E_0$$

Le coût énergétique de la compression est $\Delta E = E_f - E_0$, soit :

$$\boxed{\Delta E = \alpha E_0 \quad\text{avec}\quad \alpha = \frac{L_{\text{eq}0} - L_{\text{eq}f}}{L_{\text{eq}f}} = \frac{L_{\text{eq}0}}{L_{\text{eq}f}} - 1}$$

### I.10.a
#### Solution
L'énergie disponible étant bornée ($\Delta E_{\text{disp}}$ constante), la compression ne peut atteindre le gain maximal que si son coût $\Delta E = \alpha E_0$ reste inférieur à $\Delta E_{\text{disp}}$. Comme $\alpha$ est fixé par la géométrie, **il convient de minimiser $E_0$** pour que la compression puisse aller jusqu'au bout avec l'énergie disponible.

### I.10.b
#### Solution
On a $E_0 = \frac{1}{2} L_{\text{eq}0}\,I_0^{2}$ et le gain en courant vaut $L_{\text{eq}0}/L_{\text{eq}f}$ : pour un gain maximal, $L_{\text{eq}0}$ doit être **la plus élevée possible** ; pour que $E_0$ reste minimale (I.10.a), il faut alors que $I_0$ soit **le plus faible possible**. Le point de fonctionnement optimum est donc : courant injecté $I_0$ minimal dans une inductance initiale $L_{\text{eq}0}$ maximale.

### I.10.c
#### Solution
À l'optimum, toute l'énergie disponible est consommée : $\Delta E_{\text{disp}} = \alpha E_0 = \frac{L_{\text{eq}0}-L_{\text{eq}f}}{L_{\text{eq}f}}\cdot\frac{1}{2}L_{\text{eq}0}\,I_{0\text{opt}}^{2}$, d'où :

$$\boxed{I_{0\text{opt}} = \sqrt{\frac{2\,\Delta E_{\text{disp}}\,L_{\text{eq}f}}{L_{\text{eq}0}\,(L_{\text{eq}0} - L_{\text{eq}f})}}}$$

### I.10.d
#### Solution
Avec la configuration de I.8.d : $L_{\text{eq}0} = 2\times 10^{-7} \times 0{,}2626 \approx 5{,}25\times 10^{-8}\ \text{H}$ et $L_{\text{eq}f} = 2\times 10^{-7} \times 0{,}0026 = 5{,}2\times 10^{-10}\ \text{H}$, donc $L_{\text{eq}0} - L_{\text{eq}f} \approx 5{,}2\times 10^{-8}\ \text{H}$. Avec $\Delta E_{\text{disp}} = 2\ \text{MJ} = 2\times 10^{6}\ \text{J}$ :

$$I_{0\text{opt}}^{2} = \frac{2 \times 2\times 10^{6} \times 5{,}2\times 10^{-10}}{5{,}25\times 10^{-8} \times 5{,}2\times 10^{-8}} \approx 7{,}6\times 10^{11}\ \text{A}^{2}$$

$$\boxed{I_{0\text{opt}} \approx 8{,}7\times 10^{5}\ \text{A} \approx 0{,}87\ \text{MA}}$$

## Problème II — Caractérisation d'une lame de verre d'épaisseur e et d'indice n

## Partie I — Lame de verre

### II.1
#### Solution
L'indice du verre usuel est de l'ordre de :

$$\boxed{n \approx 1{,}5 \quad (1{,}4\ \text{à}\ 1{,}8\ \text{selon les verres})}$$

### II.2
#### Solution
**Réflexion** (même milieu de part et d'autre) : le rayon réfléchi est le symétrique du rayon incident par rapport à la normale : $i' = -i$. **Réfraction** (loi de Snell-Descartes) : à l'interface entre deux milieux d'indices $n_1$ et $n_2$,

$$\boxed{n_1\sin i_1 = n_2\sin i_2}$$

### II.3
#### Solution
Tracé sur la figure A1 (objet réel A à gauche de la lame) : tracer (i) le rayon issu de A confondu avec l'axe, qui traverse la lame sans déviation ; (ii) un rayon oblique issu de A frappant la face d'entrée : il est réfracté vers la normale ($n>1$), se propage dans la lame, puis est réfracté à la sortie en s'éloignant de la normale ; le rayon émergent est **parallèle au rayon incident** mais décalé latéralement. Le prolongement en arrière du rayon émergent coupe l'axe en A', situé entre A et la lame, avec $\overline{AA'} = e(1-1/n)$ (démontré en II.5). Tous les rayons issus de A semblant provenir de A' (image virtuelle) : A' est l'image de A par la lame.

### II.4
#### Solution
Tracé sur la figure A2 (objet virtuel A à droite de la lame : les rayons incidents convergent vers A mais frappent la lame avant) : même construction — réfraction à chaque face, rayon émergent parallèle au rayon incident — et les rayons émergents convergent cette fois réellement en A', image réelle de A, avec la même relation algébrique :

$$\boxed{\overline{AA'} = e\left(1 - \frac{1}{n}\right)}$$

(A' est décalée par rapport à A dans le sens de propagation de la lumière).

### II.5
#### Solution
Considérons un rayon issu de A faisant un petit angle $i$ avec l'axe (conditions de Gauss). Soit $d$ la distance de A à la face d'entrée. À la face d'entrée (point I), la cote est $y_1 = d\tan i \approx d\,i$. À l'intérieur, l'angle de réfraction $r$ vérifie $i = n r$ (petits angles). À la face de sortie, la cote vaut :

$$y_2 = y_1 + e\tan r \approx d\,i + \frac{e\,i}{n}$$

Le rayon émergent est parallèle au rayon incident (mêmes milieux extrêmes) ; son prolongement coupe l'axe en A' à la distance $d'$ de la face de sortie telle que $y_2 = d'\tan i \approx d'\,i$, soit $d' = d + e/n$. Comme A est à la distance $d + e$ de la face de sortie :

$$\overline{AA'} = (d+e) - d' = e - \frac{e}{n}$$

$$\boxed{\overline{AA'} = e\left(1 - \frac{1}{n}\right)}$$

L'image est déplacée vers la lame de $e(1-1/n)$, indépendamment de la position de l'objet.

## Partie II — Viseur

### II.6
#### Solution
On règle l'oculaire pour que le **réticule soit dans son plan focal objet** : Roc placé en $F_1$, avec $\overline{O_1\text{Roc}} = f_1' = 50\ \text{mm}$. L'image finale est alors à l'infini : l'œil au repos voit net.

### II.7
#### Solution
On utilise $\gamma_{\text{ob}} = \overline{O_2A'}/\overline{O_2A} = -2$ et la relation de Descartes $\frac{1}{\overline{O_2A'}} - \frac{1}{\overline{O_2A}} = \frac{1}{f_2'}$, d'où $\overline{O_2A} = f_2'\frac{1-\gamma_{\text{ob}}}{\gamma_{\text{ob}}} = -75\ \text{mm}$. Alors :

$$\overline{F_2A} = \overline{O_2A} - \overline{O_2F_2} = \frac{f_2'}{\gamma_{\text{ob}}}$$

$$\boxed{\overline{F_2A} = \frac{f_2'}{\gamma_{\text{ob}}} = \frac{50}{-2} = -25\ \text{mm}}$$

L'objet visé est à 25 mm avant le foyer objet $F_2$.

### II.8
#### Solution
Pour que l'image intermédiaire $A'B'$ soit nette dans le viseur, elle doit se former dans le plan du réticule (plan $F_1$) : $\overline{O_2\text{Roc}} = \overline{O_2A'} = f_2'(1-\gamma_{\text{ob}}) = 150\ \text{mm}$. L'encombrement vaut donc :

$$\overline{O_2O_1} = \overline{O_2\text{Roc}} + f_1' = f_2'(1-\gamma_{\text{ob}}) + f_1'$$

$$\boxed{\overline{O_2O_1} = 50 \times (1+2) + 50 = 200\ \text{mm} = 20\ \text{cm}}$$

### II.9
#### Solution
Tracé de validation sur la figure B (méthode) : depuis l'extrémité B de l'objet, tracer (i) le rayon passant par $O_2$, non dévié ; (ii) le rayon parallèle à l'axe, qui émerge en passant par $F_2'$ ; (iii) le rayon passant par $F_2$, qui émerge parallèle à l'axe. Les trois rayons émergents se coupent en $B'$, avec $\overline{O_2A'} = 150\ \text{mm}$ et $\gamma = A'B'/AB = -2$ (image inversée, deux fois plus grande). On place le réticule Roc dans ce même plan ($150\ \text{mm}$ de $O_2$) et l'oculaire $\mathcal{L}_1$ à $200\ \text{mm}$ de $O_2$ : les rayons issus de $A'B'$ (plan focal objet de $\mathcal{L}_1$) émergent de l'oculaire parallèles : l'œil voit simultanément Roc et l'image de l'objet, nets.

### II.10
#### Solution
C'est le principe des **viseurs et lunettes de visée** : lunette de tir (fusil), viseur d'appareil photo, théodolite, ou lunette astronomique munie d'un réticule.

## Partie III — Description du dispositif expérimental

### II.11.a
#### Solution
Tracé sur la figure C (méthode) : les rayons issus d'un point de R traversent $\mathcal{L}_3$ ; le système ($\mathcal{L}_3$, $\mathcal{M}_i$, $\mathcal{L}_s$, $\mathcal{L}_2$) étant afocal, le faisceau qui en sort converge vers l'image $R'$ située au voisinage du foyer de $\mathcal{L}_2$ ; après réflexion sur le miroir plan $\mathcal{M}_0$ (orthogonal à l'axe), la lumière repasse par $\mathcal{L}_2$, puis traverse le réticule Roc et l'oculaire $\mathcal{L}_1$ d'où elle émerge sous forme de faisceaux parallèles vers l'œil. (Figure C = document réponse.)

### II.11.b
#### Solution
**Système afocal** : système dont les foyers sont rejetés à l'infini — un objet ponctuel à l'infini a une image ponctuelle à l'infini ; réciproquement, un objet placé dans le plan focal objet a son image dans le plan focal image, avec un grandissement angulaire constant.

Ici, la condition d'afocalité est que le foyer image $F_3'$ de $\mathcal{L}_3$ soit confondu, une fois le trajet déplié par les deux miroirs à 45°, avec le foyer objet de $\mathcal{L}_2$ situé à la distance $f_2'$ de $O_2$ côté $\mathcal{L}_s$. Le chemin optique de $O_3$ à ce plan vaut $\overline{M_iO_3} + M_iL_s + O_2L_s - f_2'$ et doit égaler $f_3'$ :

$$\boxed{\overline{M_iO_3} = f_3' + f_2' - O_2L_s - M_iL_s = 150 + 50 - 50 - 100 = 50\ \text{mm}}$$

### II.11.c
#### Solution
Le système ($\mathcal{L}_3$, $\mathcal{M}_i$, $\mathcal{L}_s$, $\mathcal{L}_2$) est afocal : le foyer image $F_3'$ de $\mathcal{L}_3$ est confondu avec le foyer objet $F_2$ de $\mathcal{L}_2$. En appliquant la relation de Newton à $\mathcal{L}_3$ (image intermédiaire $R_1$ dans le plan commun) puis à $\mathcal{L}_2$ :

$$\overline{F_3R}\,\overline{F_3'R_1} = -f_3'^{\,2} \quad\text{et}\quad \overline{F_2R_1}\,\overline{F_2'R'} = -f_2'^{\,2}$$

avec $\overline{F_2R_1} = \overline{F_3'R_1}$, d'où $\overline{F_2'R'} = \left(\frac{f_2'}{f_3'}\right)^{2}\overline{F_3R}$. Comme $\overline{F_3R} = 2f_3' + \overline{F_3'R}$ et $\overline{F_2R'} = 2f_2' + \overline{F_2'R'}$ :

$$\boxed{\overline{F_2R'} = 2f_2' + \left(\frac{f_2'}{f_3'}\right)^{2}\left(2f_3' + \overline{F_3'R}\right)}$$

soit numériquement $\overline{F_2R'} = 100 + \dfrac{\overline{F_3'R} + 300}{9}$ (en mm).

### II.11.d
#### Solution
$O_3R = 150\ \text{mm} = f_3'$ : l'objet R est au foyer objet $F_3$ de $\mathcal{L}_3$, donc $\overline{F_3R} = 0$ et $\overline{F_2'R'} = 0$ : l'image $R'$ est en $F_2'$, soit à 50 mm de $O_2$ du côté du miroir $\mathcal{M}_0$ :

$$\boxed{\overline{O_2R'} = -50\ \text{mm}}$$

($R'$ est confondu avec $F_2$ et avec le miroir $\mathcal{M}_0$.)

### II.11.e
#### Solution
Le grandissement transversal d'un système afocal est constant, égal à l'inverse de son grandissement angulaire :

$$\boxed{\gamma = -\frac{f_2'}{f_3'} = -\frac{50}{150} = -\frac{1}{3}}$$

### II.12.a
#### Solution
Le miroir $\mathcal{M}_0$ est placé en $F_2$ ($\overline{O_2M_0} = -50\ \text{mm}$). L'aller-retour (miroir + $\mathcal{L}_2$) image $R'$ (position $p$) en $R''$ (position $p''$) : l'image de $R'$ par le miroir est en $2\overline{O_2M_0} - p = -100 - p$, puis $\mathcal{L}_2$ en donne l'image $p''$ :

$$\frac{1}{p''} = \frac{1}{f_2'} + \frac{1}{-100 - p}$$

On veut $R''$ superposé au réticule Roc, c'est-à-dire $p'' = \overline{O_2A'} = +150\ \text{mm}$ (plan de Roc). On en tire $p = -25\ \text{mm}$, soit $\overline{F_2R'} = +25\ \text{mm} = -\overline{F_2A}$. Avec la relation de II.11.c ($\overline{F_2'R'} = \overline{F_2R'} - 2f_2' = -75\ \text{mm}$) :

$$\overline{F_3'R} = \left(\frac{f_3'}{f_2'}\right)^{2}\overline{F_2'R'} - 2f_3' = 9\times(-75) - 300$$

$$\boxed{d_0 = \overline{F_3'R} = -975\ \text{mm} \approx -0{,}98\ \text{m}}$$

(exprimé avec les notations de l'énoncé : $d_0 = \left(\frac{f_3'}{f_2'}\right)^{2}(-\overline{F_2A} - 2f_2') - 2f_3'$).

### II.12.b
#### Solution
Le miroir est déplacé de $e$ vers l'arrière ($\overline{O_2M_{01}} = -50 - e\ \text{mm}$) : la position de $R'$ assurant $R''$ sur Roc devient $p = -25 - 2e\ \text{mm}$ (le déplacement du miroir agit en double, à l'aller et au retour). Il faut donc déplacer R de :

$$\varepsilon_1 = \left(\frac{f_3'}{f_2'}\right)^{2}\Delta(\overline{F_2R'}) = 9 \times (-2e)$$

$$\boxed{\varepsilon_1 = -2\left(\frac{f_3'}{f_2'}\right)^{2} e = -18\,e}$$

### II.12.c
#### Solution
**Intérêt** : le système amplifie les petits déplacements : un déplacement $e$ du miroir $\mathcal{M}_0$ se traduit par un déplacement $\varepsilon_1 = 2(f_3'/f_2')^2 e = 18\,e$ du réticule R, beaucoup plus facile à mesurer précisément. C'est un capteur de petits déplacements (et, via II.13, de petites épaisseurs optiques).

### II.12.d
#### Solution
Le grandissement global de R à $R''$ vaut $\gamma = \gamma_{\text{afocal}} \times \gamma_{\text{aller-retour}} = \left(-\frac{f_2'}{f_3'}\right)\times\frac{p''}{p_m}$ avec $p_m = -75\ \text{mm}$ (image de $R'$ par le miroir) et $p'' = +150\ \text{mm}$ :

$$\boxed{\gamma = \left(-\frac{1}{3}\right)\times\left(\frac{150}{-75}\right) = +\frac{2}{3}}$$

Les deux réticules ont des échelles dans le rapport $2/3$ : l'image $R''$ superposée à Roc a les deux tiers de la taille de R.

## Partie IV — Application à la caractérisation d'une lame d'épaisseur e et d'indice n

### II.13.a
#### Solution
Schéma synoptique de la composition optique :

```
R → L3 → Mi → Ls → L2 → lame → M0 → lame → L2 → Ls → L1 → œil
                          ↑ Roc (entre L2 et L1) ; R'' se superpose à Roc
```

### II.13.b
#### Solution
**La position de la lame n'a aucune influence** : en conditions de Gauss, le décalage $e(1-1/n)$ de l'image à travers la lame (II.5) ne dépend pas de la position de la lame le long de l'axe.

### II.13.c
#### Solution
Oui : en intercalant la lame entre $\mathcal{M}_0$ et $\mathcal{L}_2$, l'image $R''$ se décale ; déplacer le réticule R d'une valeur $\varepsilon_2$ (position $d_2 = d_0 + \varepsilon_2$) compense ce décalage et rétablit une image nette ($R''$ de nouveau superposé à Roc).

### II.13.d
#### Solution
La lame intercalée entre $\mathcal{M}_0$ et $\mathcal{L}_2$ équivaut, d'après II.5, à rapprocher le miroir de $e(1-1/n)$ (l'image du miroir à travers la lame est déplacée de $e(1-1/n)$). D'après II.12.b, un déplacement du miroir de $\delta$ entraîne $\varepsilon = 2(f_3'/f_2')^2\delta$ ; ici $\delta = e(1-1/n)$ :

$$\boxed{\varepsilon_2 = 2\left(\frac{f_3'}{f_2'}\right)^{2} e\left(1-\frac{1}{n}\right) = 18\,e\left(1-\frac{1}{n}\right)}$$

### II.13.e
#### Solution
Avec $e = 0{,}1\ \text{mm}$ et $\varepsilon_2 = 0{,}6\ \text{mm}$ :

$$1 - \frac{1}{n} = \frac{0{,}6}{18\times 0{,}1} = \frac{1}{3}$$

$$\boxed{n = \frac{3}{2} = 1{,}5}$$

### II.14
#### Solution
**Autre méthode avec le même système** : incliner la lame d'un angle d'incidence $i$ connu dans le faisceau et mesurer le déplacement latéral $\delta$ de l'image $R''$ : la lame dévie latéralement le faisceau de

$$\delta = e\,\frac{\sin(i-r)}{\cos r} \quad\text{avec}\quad \sin i = n\sin r$$

ce qui fournit une seconde équation liant $n$ et $e$, indépendante de II.13.d ; la mesure de $\varepsilon_2$ (II.13.d) et de $\delta$ permet alors de déterminer $e$ et $n$ séparément.

## Partie V — Approche interférentielle

### II.15.a
#### Solution
Sur les figures D1 (lame d'air) et D2 (lame de verre), issues d'un même rayon incident : le rayon 1 est réfléchi sur la face supérieure (point A) ; le rayon 2 est réfracté en A, réfléchi sur la face inférieure (point B), puis émergé en C. Les deux rayons émergents sont parallèles et interfèrent ; la différence de marche géométrique est la différence des chemins optiques parcourus entre le front d'onde incident commun et le front d'onde émergent commun :

$$\delta_{\text{géo}} = n\,(AB + BC) - AD$$

où D est le pied de la perpendiculaire abaissée de A sur le rayon 1 réfléchi. La géométrie donne $AB = BC = e/\cos r$ et $AD = 2e\tan r\sin i$, d'où, avec $\sin i = n\sin r$ :

$$\delta_{\text{géo}} = 2ne\cos r = 2e\sqrt{n^{2}-\sin^{2}i}$$

### II.15.b
#### Solution
Pour la lame d'air ($n=1$, donc $r=i$) :

$$\boxed{\delta_{\text{géo}} = 2e\cos i}$$

et dans le cas général d'un milieu d'indice $n$ :

$$\boxed{\delta_{\text{géo}} = 2e\sqrt{n^{2}-\sin^{2}i}}$$

### II.15.c
#### Solution
Pour $n=1$, la formule (3) donne $\delta = 2e\cos i + \lambda/2$. Le terme $\lambda/2$ traduit le **saut de phase de $\pi$ à la réflexion sur un milieu plus réfringent** : sur les deux réflexions, l'une se fait sur un milieu plus dense (saut de $\pi$), l'autre sur un milieu moins dense (pas de saut) ; la différence de marche totale comporte donc un demi-longueur d'onde supplémentaire, $\lambda/2$.

### II.15.d
#### Solution
Deux ondes cohérentes de même amplitude $E_0$, déphasées de $\varphi = \frac{2\pi}{\lambda}\delta$, donnent une amplitude résultante $2E_0\cos(\varphi/2)$ et un éclairement (formule de Fresnel) :

$$\boxed{I = 4I_0\cos^{2}\frac{\varphi}{2} = 2I_0\left(1 + \cos\frac{2\pi\delta}{\lambda}\right)}$$

Le cadre d'application est celui de deux ondes cohérentes (même fréquence, déphasage constant) et de même amplitude. Les interférences sont **constructives** lorsque $\delta = p\lambda$ ($p$ entier), **destructives** lorsque $\delta = (p+\frac{1}{2})\lambda$.

### II.16.a
#### Solution
Dans le plan focal image d'une lentille de focale $f' = 1\ \text{m}$, on observe des **anneaux concentriques centrés sur l'axe** (franges d'égale inclinaison, dites de Haidinger). Justification : la différence de marche $\delta$ ne dépend que de l'incidence $i$ ; la lentille envoie chaque direction $i$ vers le point du plan focal situé à $x = f'\tan i$ de l'axe : chaque valeur de $i$ correspond à un cercle, avec alternance d'anneaux brillants ($\delta = p\lambda$) et sombres. Les anneaux sont de plus en plus serrés vers l'extérieur.

### II.16.b
#### Solution
En dérivant la formule (3) à $\lambda$ constant, avec $i = \frac{\pi}{4} + \alpha$ :

$$\frac{d\delta}{di} = -\frac{2e\sin i\cos i}{\sqrt{n^{2}-\sin^{2}i}}$$

À la limite $\alpha \to 0$ ($i = \pi/4$, $\sin i\cos i = 1/2$, $\sin^{2}i = 1/2$) :

$$\boxed{d\delta = -\frac{e}{\sqrt{n^{2}-\tfrac{1}{2}}}\,d\alpha}$$

### II.16.c
#### Solution
**Interfrange** : distance $\Delta x$ séparant deux franges consécutives de même nature (deux brillantes ou deux sombres) ; entre elles, la différence de marche varie de $\lambda$ : $\Delta\delta = \lambda$.

### II.16.d
#### Solution
Dans le plan focal, $x = f'\tan i$, donc $dx = \frac{f'}{\cos^{2}i}\,di = 2f'\,d\alpha$ à $i = 45°$. En combinant avec II.16.b et la condition d'une interfrange $|d\delta| = \lambda$ :

$$\frac{e}{2f'\sqrt{n^{2}-\tfrac{1}{2}}}\,\Delta x = \lambda$$

$$\boxed{\Delta x = \frac{2\lambda f'\sqrt{n^{2}-\tfrac{1}{2}}}{e}}$$

(la relation imprimée au II.16.d est partiellement illisible dans l'extraction texte ; elle a été reconstruite par le calcul ci-dessus à partir de la formule (3) — voir la revue).

### II.16.e
#### Solution
Sur la figure E (non lisible dans l'extraction), on mesure l'interfrange $\Delta x$ entre anneaux voisins et l'ordre $p_0$ de la frange centrale. L'interfrange donne (II.16.d) :

$$e\sqrt{n^{2}-\tfrac{1}{2}} = \frac{2\lambda f'}{\Delta x}$$

et l'ordre au centre ($i=0$, $\delta = 2en + \lambda/2 = p_0\lambda$) donne la **première relation entre $e$ et $n$** :

$$\boxed{2en + \frac{\lambda}{2} = p_0\lambda \quad\text{soit}\quad en = \left(p_0 - \frac{1}{2}\right)\frac{\lambda}{2}}$$

### II.17.a
#### Solution
À incidence fixe $i_0 = 45°$, les longueurs d'onde éteintes $\lambda_p$ correspondent aux interférences destructives : $\delta = (p+\frac{1}{2})\lambda_p$ avec $\delta = 2e\sqrt{n^{2}-\tfrac{1}{2}} + \frac{\lambda_p}{2}$, d'où :

$$2e\sqrt{n^{2}-\tfrac{1}{2}} = p\,\lambda_p$$

En notant $C = 2e\sqrt{n^{2}-\frac{1}{2}}$, on a $\frac{1}{\lambda_p} = \frac{p}{C}$. Entre la première longueur d'onde éteinte $\lambda_1$ (ordre 1) et la $p$-ième $\lambda_p$ (ordre $p$) :

$$\frac{1}{\lambda_p} - \frac{1}{\lambda_1} = \frac{p-1}{C}$$

$$\boxed{2e\sqrt{n^{2}-\tfrac{1}{2}} = \frac{(p-1)\,\lambda_1\lambda_p}{\lambda_1 - \lambda_p}}$$

### II.17.b
#### Solution
Sur la figure F (spectre cannelé, non lisible dans l'extraction), on relève les longueurs d'onde éteintes $\lambda_p$ ; la relation $\frac{1}{\lambda_p} = \frac{p}{C}$ montre que le graphe de $\frac{1}{\lambda}$ en fonction de l'ordre $p$ est une droite de pente $\frac{1}{C}$ passant par l'origine. La pente mesurée sur F donne $C$, d'où la **seconde relation entre $e$ et $n$** :

$$\boxed{e\sqrt{n^{2}-\tfrac{1}{2}} = \frac{C}{2} = \frac{1}{2\times\text{pente}}}$$

### II.18
#### Solution
On dispose de deux relations indépendantes : $en = (p_0-\frac{1}{2})\frac{\lambda}{2}$ (expérience 1, figure E) et $e\sqrt{n^{2}-\frac{1}{2}} = \frac{C}{2}$ (expérience 2, figure F). En les combinant :

$$(en)^{2} - \left(e\sqrt{n^{2}-\tfrac{1}{2}}\right)^{2} = e^{2}n^{2} - e^{2}\left(n^{2}-\tfrac{1}{2}\right) = \frac{e^{2}}{2}$$

$$\boxed{e = \sqrt{2\left[(en)^{2} - \left(\frac{C}{2}\right)^{2}\right]} \quad\text{puis}\quad n = \frac{en}{e}}$$

Aucun calcul numérique n'est demandé.

## Bilan

- **Problème I (Z machines)** : théorème d'Ampère et symétries cylindriques ($\vec{B} = \frac{\mu_0 I}{2\pi\rho}\vec{e_\varphi}$ entre les armatures, nul ailleurs) ; inductance coaxiale $L = \frac{\mu_0 l}{2\pi}\ln\frac{b}{a}$ ($0{,}22\ \mu$H pour le câble standard, $\approx 49$ nH pour le dispositif de compression) ; hautes puissances pulsées (stockage lent, restitution brève : $1\ \text{MJ}$ en $100\ \text{ns}$ = $10\ \text{TW}$, soit $10^4$ fois un réacteur nucléaire) ; circuit RL ($i = I_0 e^{-rt/L}$, $\tau = L/r$), conservation du flux $\Phi = L i$ quand $r \to 0$ (circuit indéformable ou déformable), amplification de courant par diminution de $L$ (compression radiale, $b/a \to 1$) ; optimisation : $L_{\text{eq}} = L_f + L$, gain $I_{\max}/I_0 = L_{\text{eq}0}/L_{\text{eq}f} \approx 101$ ($I_{\max} \approx 120\ \text{MA}$), $H \gg h$, $R_0 \gg r_b$, $r \approx r_b$ ; coût énergétique $\Delta E = \alpha E_0$ avec $\alpha = L_{\text{eq}0}/L_{\text{eq}f} - 1$, d'où $I_{0\text{opt}} = \sqrt{2\Delta E_{\text{disp}} L_{\text{eq}f}/(L_{\text{eq}0}(L_{\text{eq}0}-L_{\text{eq}f}))} \approx 0{,}87\ \text{MA}$ pour $\Delta E_{\text{disp}} = 2\ \text{MJ}$.
- **Problème II (lame de verre)** : lame à faces parallèles en conditions de Gauss : image déplacée vers la lame de $AA' = e(1-1/n)$ ; viseur à frontale fixe ($\overline{F_2A} = f_2'/\gamma_{\text{ob}} = -25\ \text{mm}$, encombrement $O_2O_1 = f_1' + f_2'(1-\gamma_{\text{ob}}) = 200\ \text{mm}$) ; système afocal ($\overline{M_iO_3} = f_3'+f_2'-O_2L_s-M_iL_s = 50\ \text{mm}$, $\gamma = -f_2'/f_3' = -1/3$, relation $\overline{F_2R'} = 2f_2' + (f_2'/f_3')^2(2f_3'+\overline{F_3'R})$) ; autocollimation ($d_0 \approx -0{,}98\ \text{m}$, amplification $\varepsilon_1 = -2(f_3'/f_2')^2 e = -18e$, rapport d'échelles $2/3$) ; mesure de la lame : $\varepsilon_2 = 2(f_3'/f_2')^2 e(1-1/n) = 18e(1-1/n)$, d'où $n = 1{,}5$ pour $e = 0{,}1\ \text{mm}$, $\varepsilon_2 = 0{,}6\ \text{mm}$ ; interférences à deux ondes : $\delta = 2e\sqrt{n^2-\sin^2 i} + \lambda/2$, $I = 4I_0\cos^2(\pi\delta/\lambda)$, anneaux de Haidinger, interfrange $\Delta x = 2\lambda f'\sqrt{n^2-1/2}/e$, cannelures $2e\sqrt{n^2-1/2} = p\lambda_p$, d'où $e$ et $n$ par combinaison avec l'ordre central $2en + \lambda/2 = p_0\lambda$.
- **Limites** : figures et documents réponse non OCRisés (méthodes de tracé données) ; figures E et F illisibles (relations établies, valeurs non inventées) ; relation II.16.d reconstruite par dérivation de la formule (3) ; géométrie de la figure 4 déduite de I.7.c/I.8.a — voir la revue.
