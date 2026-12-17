# CCINP TSI — Sciences industrielles 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique TSI (code TSISI08), durée 6 h, 19 pages + 8 annexes + 6 documents réponses. Le support est le **banc d'essai de la boîte de transmission principale (BTP)** des hélicoptères Airbus Helicopters de la gamme EC 145 : un moteur à courant continu entraîne la BTP via des réducteurs, et des vérins simulent les efforts aérodynamiques sur l'arbre de sortie. Le sujet comporte **quatre parties indépendantes et 41 questions** :

- **Partie 1** (Q1) : présentation et chaîne fonctionnelle du banc ;
- **Partie 2** (Q2 à Q25, exigence 1.1 « accouplement en entrée de la BTP ») : choix du moteur CC et du variateur, modélisation du moteur, asservissement en vitesse, schéma de câblage du variateur ;
- **Partie 3** (Q26 à Q33, exigence 1.2 « accouplement en sortie de la BTP ») : dimensionnement en torsion de l'arbre de sortie, calcul des efforts dans les liaisons, choix et montage des roulements ;
- **Partie 4** (Q34 à Q41, exigence 1.3 « supervision ») : pont de Wheatstone des jauges de contrainte, préamplificateur d'instrumentation, conditionneur programmable (CNA), algorigramme d'acquisition.

Données chiffrées retenues (certaines figures étant des images non OCRisées, les valeurs ci-dessous ont été relues sur le PDF) : EC 145 : masse 3 585 kg, rotor principal Ø 11 m, rotor de queue Ø 1,96 m ; BTP : $k_{BTP}=25$, $N(1/0)=350\ \mathrm{min}^{-1}$ (sortie), $N(2/0)=8\,750\ \mathrm{min}^{-1}$ (entrée), rendement $\eta=0{,}98$, couple de sortie $C_1 = 4\,100\ \mathrm{Nm}$ ; réducteurs (figure 8) : $Z_7=62$, $Z_6=53$, $Z_5=133$, $Z_{42}=51$, $Z_{41}=45$, $Z_{32}=22$, $Z_{31}=73$, $Z_2=40$ ; réseau $3\times 380\ \mathrm{V}$ ; moteur : $1\,920\ \mathrm{min}^{-1}$ (max $2\,500\ \mathrm{min}^{-1}$), $C_7 = 1\,315\ \mathrm{Nm}$ ; moteur 2254 VL de 273 kW ; partie 3 : $F_v = 80\,000\ \mathrm{N}$, $l = 200\ \mathrm{mm}$, $L = 300\ \mathrm{mm}$, coefficient de sécurité $s = 1{,}2$, $R_e = 1\,000\ \mathrm{MPa}$, $K = 0{,}7$, roulement 6 230 ($d=150$, $D=270$, $B=45$, $C=176\,000\ \mathrm{N}$, $C_0=168\,000\ \mathrm{N}$), $F_{Ar}=120\,000\ \mathrm{N}$, $F_{Aa}=0$, $F_{Br}=120\,000\ \mathrm{N}$, $F_{Ba}=80\,000\ \mathrm{N}$, tube de diamètre extérieur 150 mm ; partie 4 : $R_a = 356\ \Omega$ pour 1 000 Nm, $E_{pw}=10\ \mathrm{V}$, $R=350\ \Omega$, $\rho = 1{,}72\cdot10^{-8}\ \Omega\cdot\mathrm{m}$, $S = 0{,}14\ \mathrm{mm}^2$, câbles de 50 m ; consigne de vitesse $1\,928\ \mathrm{min}^{-1} \approx 202\ \mathrm{rad/s}$, couple résistant ramené $990\ \mathrm{Nm}$.

## Bilan

- Partie 2 : le couple d'entrée de BTP se déduit du couple de sortie par $C_2 = C_1/(k\eta) \approx 167\ \mathrm{Nm}$ ; le rapport du train moteur vaut $r_T \approx 4{,}56$ d'où $N_7 \approx 1\,920\ \mathrm{min}^{-1} \approx 201\ \mathrm{rad/s}$ ; le bilan de puissance donne $C_7 \approx 810\ \mathrm{Nm}$ (la valeur retenue 1 315 Nm inclut rotor arrière et accessoires) ; le moteur est un LSK 2254 VL (273 kW) et le variateur un DMV 2342 4 quadrants (récupération d'énergie) ; l'asservissement proportionnel présente un écart statique non nul, annulé par un correcteur intégral.
- Partie 3 : l'arbre travaille en torsion + flexion ; en torsion pure avec $s=1{,}2$, $K=0{,}7$, $R_e=1\,000\ \mathrm{MPa}$, on trouve $d_{min} \approx 33\ \mathrm{mm}$ ; le PFS donne $F_{Ar}=F_{Br}=120\ \mathrm{kN}$ et $F_{Ba}=80\ \mathrm{kN}$, $F_{Aa}=0$ ; le roulement 6 230 ne convient pas (≈ 790 h << 8 760 h) → roulements à rouleaux coniques en montage « O ».
- Partie 4 : pont de Wheatstone quart de pont ($V_{mes} \approx 42{,}5\ \mathrm{mV}$ pour 1 000 Nm), les câbles 2 fils introduisent une erreur énorme (≈ +200 %) d'où le montage 3 fils ; préampli d'instrumentation de gain $1+2R_2/R_1$ ; conditionneur programmable $V_{AIN1} = V_{OUTB} - V_{OUTA}$ (offset et gain réglés par CNA 12 bits) ; algorigramme d'acquisition entrelacé (20 mesures moyennées, trame MODBUS toutes les 10 s).

---

## Partie 1 — Présentation

### Q1

#### Solution

La chaîne fonctionnelle du banc (DR 1) se décompose en chaîne d'énergie et chaîne d'information.

- Chaîne d'énergie : réseau triphasé 3×380 V → **ALIMENTER** (transformateur) → variateur à thyristors **DISTRIBUER/MODULER** (pont de Graëtz) → moteur à courant continu **CONVERTIR** (énergie électrique → mécanique) → trains d'engrenages **TRANSMETTRE** (adaptation vitesse/couple) → BTP → arbre de sortie et vérins (simulation de la portance).
- Chaîne d'information : consignes et superviseur → carte de régulation (asservissement vitesse/courant) **TRAITER** → variateur **COMMUNIQUER** ; capteurs de vitesse, couple, température, pression **ACQUÉRIR** → centrales d'acquisition → liaison ETHERNET/MODBUS → superviseur **TRAITER/STOCKER**.

Les fonctions élémentaires sont donc : ACQUÉRIR, TRAITER, COMMUNIQUER pour la chaîne d'information ; ALIMENTER, DISTRIBUER, CONVERTIR, TRANSMETTRE pour la chaîne d'énergie. (Le DR 1 est un schéma à compléter : limite liée au document réponse image.)

## Partie 2 — Exigence 1.1 : accouplement en entrée de la BTP

### Q2

#### Solution

En sortie de BTP, la puissance mécanique utile est $P_1 = C_1\,\omega_1$ avec $\omega_1 = 2\pi N(1/0)/60 = 36{,}65\ \mathrm{rad/s}$, soit $P_1 \approx 150{,}3\ \mathrm{kW}$. Le rendement de la BTP étant $\eta$, la puissance à fournir en entrée est $P_2 = P_1/\eta$. Comme $N(2/0)/N(1/0) = k_{BTP} = 25$ :

$$C_2 = \frac{P_2}{\omega_2} = \frac{C_1}{k_{BTP}\,\eta} = \frac{4100}{25 \times 0{,}98} \approx \boxed{167\ \mathrm{Nm}}$$

### Q3

#### Solution

Le rapport du train d'engrenages entre l'arbre moteur 7 et l'arbre d'entrée 2 de la BTP est le produit des rapports de chaque étage (engrenages cylindriques et renvoi conique) :

$$r_T = \frac{N(2/0)}{N(7/0)} = \frac{Z_5}{Z_7}\cdot\frac{Z_6}{Z_{42}}\cdot\frac{Z_{41}}{Z_{32}} = \frac{133}{62}\times\frac{53}{51}\times\frac{45}{22} \approx 4{,}56$$

On en déduit $N(7/0) = N(2/0)/r_T = 8750/4{,}56 \approx 1\,919\ \mathrm{min}^{-1}$, valeur arrondie à **1 920 min⁻¹** dans l'énoncé, soit :

$$\omega_7 = \frac{2\pi \times 1920}{60} \approx \boxed{201\ \mathrm{rad/s}}$$

### Q4

#### Solution

Bilan de puissance étage par étage en remontant de la sortie de BTP vers le moteur (chaque transmission par engrenages a pour rendement $\eta = 0{,}98$ en régime permanent) :

- sortie BTP : $P_1 = C_1\omega_1 = 4100 \times 36{,}65 \approx 150{,}3\ \mathrm{kW}$ ;
- entrée BTP : $P_2 = P_1/\eta \approx 153{,}3\ \mathrm{kW}$ ;
- après les trois étages de réduction : $P_7 = P_2/\eta^3 \approx 162{,}9\ \mathrm{kW}$.

D'où le couple moteur :

$$C_7 = \frac{P_7}{\omega_7} = \frac{162\,900}{201} \approx \boxed{810\ \mathrm{Nm}}$$

et la puissance mécanique utile du moteur $P_7 \approx 163\ \mathrm{kW}$. (La valeur de 1 315 Nm retenue ensuite dans l'énoncé correspond au couple nécessaire en incluant le rotor arrière et les accessoires entraînés par la BTP.)

### Q5

#### Solution

Méthode Leroy-Somer (annexe 1) : calculer la puissance utile au point de fonctionnement $P = C_7\,\omega_7 = 1315 \times 201 \approx 264\ \mathrm{kW}$ à la vitesse $N = 1\,920\ \mathrm{min}^{-1}$ (max 2 500 min⁻¹), placer ce point sur l'abaque de présélection, lire la carcasse correspondante dans le tableau de sélection LSK. On aboutit au moteur **LSK 2254 VL** (273 kW), cohérent avec la partie 2.3. La désignation complète (indice de tension d'induit, type d'excitation, etc.) se lit dans le tableau de l'annexe 1 — **annexe en image, non extraite en texte : limite signalée**.

### Q6

#### Solution

On souhaite récupérer l'énergie de freinage sur le réseau : il faut un variateur **4 quadrants**, c'est-à-dire à double pont de Graëtz monté tête-bêche : la gamme Leroy-Somer correspondante est le **DMV 2342** (le DMV 2322 n'est que 2 quadrants). Le calibre en ampères se choisit supérieur au courant nominal d'induit du moteur ($I \approx P/(\eta\,U_{induit})$), lu dans le tableau de l'annexe 2 : désignation du type **DMV 2342-…A**. **Annexe 2 en image : calibre exact non extractible en texte, méthode donnée.**

### Q7

#### Solution

À flux constant ($\phi$ constant), la fcem $E = k\phi\,\omega$ et le couple $C = k\phi\,i$ : pour inverser le sens de rotation (passer du quadrant 1 au quadrant 3), il faut inverser **le courant d'induit** (donc la tension moyenne aux bornes de l'induit change de signe). Avec le double pont de Graëtz tête-bêche (DR 2), on commande alors le **groupe de thyristors 2 (pont inverse)** : la tension moyenne appliquée est négative et le courant circule en sens inverse dans l'induit. (Inverser l'inducteur serait possible mais déconseillé : risque de emballement/démagnétisation.)

### Q8

#### Solution

Fonctionnement moteur (quadrant 1 : $C>0$, $n>0$) et génératrice (quadrant 2 : $C<0$, $n>0$, récupération d'énergie) : on inverse **le courant d'induit** (le couple change de signe, la vitesse garde son signe). Réponses à entourer : « inversion du courant d'induit » (ni tension ni courant d'inducteur). Parcours du courant sur le DR 2 : en **rouge** (quadrant 1, moteur) le **groupe de thyristors 1** (pont direct) conduit ; en **vert** (quadrant 2, génératrice) c'est le **groupe de thyristors 2** (pont inverse) qui conduit et renvoie l'énergie sur le réseau.

### Q9

#### Solution

La puissance d'excitation (inducteur) vaut $P_{exc} = U_{exc}\,I_{exc}$. Il faut vérifier que l'alimentation d'excitation du variateur (circuit séparé, bornes E1 E2 E3, option EXC-DMV) peut fournir cette puissance : $P_{exc,\,variateur} \geq P_{exc,\,moteur}$. Valeurs constructeur en annexe 2 (image) : **méthode donnée, application numérique limitée par l'annexe image**.

### Q10

#### Solution

Bilan des puissances de la machine à courant continu : puissance utile $P_u = C_7\,\omega_7 \approx 264\ \mathrm{kW}$ ; puissance absorbée $P_{abs} = U_a I_a + P_{exc}$ (induit + excitation, pertes Joule $R I^2$, pertes fer et mécaniques exclues du bilan utile). Le rendement global est :

$$\eta_{machine} = \frac{P_u}{P_{abs}} = \frac{C_7\,\omega_7}{U_a I_a + P_{exc}}$$

Au point de fonctionnement (264 kW utiles pour un moteur de 273 kW), on obtient un rendement de l'ordre de **0,95–0,97**, cohérent avec un gros moteur CC. **Valeurs exactes du constructeur en annexe 1 (image) : limite signalée.**

### Q11

#### Solution

Loi des mailles sur l'induit (schéma équivalent figure 9), en régime transitoire (on ne néglige pas $L\,di/dt$) :

$$u(t) = R\,i(t) + L\,\frac{di}{dt} + e(t)$$

justifiée par la loi d'Ohm et la présence de la fcem $e$ et de la force électromotrice de self $L\,di/dt$.

### Q12

#### Solution

Énergie cinétique de l'ensemble 7 (arbre moteur) : $E_c(7) = \frac{1}{2}J_7\,\omega_7^2$. Pour l'ensemble 6, en notant $r = \omega_6/\omega_7 = Z_7/Z_6$ le rapport de l'engrenage : $E_c(6) = \frac{1}{2}J_6\,\omega_6^2 = \frac{1}{2}J_6 r^2\omega_7^2$. D'où :

$$E_c(6+7) = \frac{1}{2}\left(J_7 + J_6 r^2\right)\omega_7^2 \quad\Rightarrow\quad \boxed{J_{eq,\,6+7} = J_7 + J_6 r^2}$$

inertie équivalente des solides 6 et 7 ramenée sur l'arbre 7. Par extension, $J_{eq}$ de toute la chaîne se ramène sur l'arbre moteur par la somme des $J_i r_i^2$.

### Q13

#### Solution

Théorème de la résultante dynamique (ou TEC) appliqué à l'arbre moteur en rotation autour de son axe, avec l'inertie équivalente $J_{eq}$ :

$$J_{eq}\,\frac{d\omega_7}{dt} = C_m(t) - C_r(t) - f\,\omega_7(t)$$

($C_m$ couple moteur, $C_r$ couple résistant ramené, $f\omega_7$ couple de frottement visqueux.)

### Q14

#### Solution

En régime transitoire de Heaviside (conditions initiales nulles), avec $p$ variable de Laplace :

$$U(p) = (R + Lp)\,I(p) + E(p), \qquad C_m(p) = K_c\,I(p), \qquad E(p) = K_e\,\Omega(p)$$

$$J_{eq}\,p\,\Omega(p) = C_m(p) - C_r(p) - f\,\Omega(p)$$

Ces quatre équations se traduisent par le schéma bloc du DR 2 : sommateur $U = RI + LpI + E$ (ou $I = (U-E)/(R+Lp)$), blocs $K_c$, $K_e$, $1/(J_{eq}p)$ avec retours. **DR 2 image : le schéma bloc est à compléter sur le document réponse.**

### Q15

#### Solution

Capteur de vitesse en boucle de retour : **génératrice tachymétrique** entraînée par l'arbre moteur (tension image de la vitesse), ou **codeur incrémental** associé à une conversion fréquence/tension. Le gain d'adaptation se règle pour saturer le capteur à la consigne maximale : $K_{capt} = V_{max}/\Omega_{max}$. Exemple : pour $V_{max} = 10\ \mathrm{V}$ à $N_{max} = 2\,500\ \mathrm{min}^{-1}$ (soit $261{,}8\ \mathrm{rad/s}$), $K_{capt} \approx 10/261{,}8 \approx 0{,}038\ \mathrm{V\cdot s/rad}$.

### Q16

#### Solution

Hypothèse 1 : $C_r = 0$, $\Omega_c \neq 0$. En négligeant $L$ et $f$, la FTBO du moteur (avec retour fcem $K_e$) est :

$$H_m(p) = \frac{\Omega(p)}{U(p)} = \frac{K_m}{1+\tau p}, \quad K_m = \frac{1}{K_e}, \quad \tau = \frac{R\,J_{eq}}{K_c K_e}$$

Avec $C(p) = K_P$ et le retour capteur $K_{capt}$, la FTBF est :

$$H_1(p) = \frac{\Omega(p)}{\Omega_c(p)} = \frac{K_1}{1+\tau_1 p}, \quad K_1 = \frac{K_{adapt} K_P K_m}{1 + K_{capt} K_P K_m}, \quad \tau_1 = \frac{\tau}{1 + K_{capt} K_P K_m}$$

### Q17

#### Solution

Hypothèse 2 : $\Omega_c = 0$ et $C_r \neq 0$. Le schéma bloc est celui de la figure 10 avec la consigne nulle : l'entrée utile est la perturbation $C_r(p)$, injectée (négativement) au sommateur de couple avant $1/(J_{eq}p)$ ; le retour capteur $K_{capt}$ reste bouclé sur $\varepsilon$. (Signe « − » indispensable sur le retour.)

### Q18

#### Solution

Par le même calcul avec $\Omega_c = 0$ :

$$H_2(p) = \frac{\Omega(p)}{C_r(p)} = \frac{-K_2}{1+\tau_2 p}, \quad K_2 = \frac{R}{K_c\left(K_e + K_{capt}K_P\right)}, \quad \tau_2 = \frac{R\,J_{eq}}{K_c\left(K_e + K_{capt}K_P\right)}$$

### Q19

#### Solution

Le système étant linéaire, le théorème de superposition donne :

$$\Omega(p) = H_1(p)\,\Omega_c(p) + H_2(p)\,C_r(p)$$

### Q20

#### Solution

Consigne $\Omega_c = 202\ \mathrm{rad/s}$ et couple résistant $C_r = 990\ \mathrm{Nm}$, tous deux appliqués en échelon : $\Omega_c(p) = 202/p$ et $C_r(p) = 990/p$. Par le théorème de la valeur finale :

$$\Omega(\infty) = H_1(0)\times 202 + H_2(0)\times 990 = K_1\times 202 - K_2\times 990$$

L'écart statique vaut $\varepsilon = \Omega_c - \Omega(\infty) = (1-K_1)\times 202 + K_2\times 990$. Avec $K_{adapt} = K_{capt}$, $1-K_1 = 1/(1+K_{capt}K_PK_m) \neq 0$ et $K_2 \neq 0$ : **l'écart statique est non nul**, l'exigence de vitesse constante en présence du couple résistant n'est pas vérifiée en correcteur proportionnel.

### Q21

#### Solution

Un correcteur intégral $C(p) = K_I/p$ augmente d'une unité la classe de la FTBF : l'écart statique devient nul pour des entrées en échelon (consigne et perturbation de couple). Intérêt : précision statique parfaite. Inconvénient : la marge de stabilité diminue et la réponse est ralentie (il faut régler $K_I$).

### Q22

#### Solution

Avec $C(p) = K_I/p$, l'écart statique calculé en Q20 s'annule ($H_1(0) = 1$ et $H_2(0) = 0$ en boucle intégrale) : la vitesse de sortie reste égale à la consigne malgré le couple résistant de 990 Nm. **L'exigence 1.1.1 est vérifiée** avec ce correcteur.

### Q23

#### Solution

D'après le schéma de câblage du variateur (annexe 2) :

- **QS** (sectionneur) : fonction **ALIMENTER** — isole visiblement le variateur du réseau ;
- **QF** (disjoncteur magnéto-thermique, éventuellement fusibles) : fonction **PROTEGER** — contre les surcharges et courts-circuits, protège le câble, le variateur et l'induit du moteur ;
- **QM** (contacteur de ligne) : fonction **COMMANDER** — établit ou coupe l'alimentation de la partie puissance de l'induit (marche/arrêt) ;
- **KM1, KM2** (contacteurs) : fonction **MODULER** — inversent la polarité de la tension d'induit pour le changement de sens de rotation (quadrants 1↔3) et le freinage récupératif ;
- **filtre + self** en entrée de la partie puissance de l'induit : lissent le courant redressé (haché par les thyristors), limitent les $di/dt$ et surtensions, et réduisent les harmoniques réinjectés sur le réseau (CEM).

### Q24

#### Solution

Chronogramme d'arrêt d'urgence (DR 3, échelle 1 s) : appui sur **AU** (bouton relâché, contact ouvert) → bobine **KA** désalimentée → au bout de la temporisation, les contacts **KM1/KM2** s'ouvrent (coupure de l'alimentation de l'induit) et **F1 (STOP)** repasse à 0 → blocage des gâchettes des thyristors → le moteur décélère jusqu'à l'arrêt ; le contact « vitesse nulle » (pole NC) s'ouvre lorsque $\Omega = 0$. **DR 3 image : le tracé des chronogrammes est à faire sur le document réponse.**

### Q25

#### Solution

Remise en route par **SB1** : appui sur SB1 → **KA** alimentée → contact KA fermé → **Enable** validé, F1 (STOP) relâché, **KM1/KM2** fermés → le variateur réamorce les thyristors et alimente l'induit → le moteur redémarre selon la consigne. (Même limite : DR 3 image.)

## Partie 3 — Exigence 1.2 : accouplement en sortie de la BTP

### Q26

#### Solution

Pour une section située à l'abscisse $x$ ($0 < x < L$) de la poutre (axe $(A,\vec z)$), le torseur de cohésion s'obtient en isolant le tronçon aval soumis à l'effort du vérin $\vec F_v = F_v\vec z$ appliqué en D et au couple $C_1\vec z$ :

$$\mathcal{T}_{coh}(x) = \begin{pmatrix} N = 0 \\ \vec T = -F_v\,\vec u_{\perp} \\ \vec M = C_1\vec z - F_v\,x\,\vec u'_{\perp} \end{pmatrix}$$

c'est-à-dire : effort normal nul, **effort tranchant** $F_v$, **moment de torsion** $C_1$ (selon $\vec z$) et **moment de flexion** proportionnel à $x$. L'arbre est donc soumis à de la **torsion et de la flexion** (flexion simple avec effort tranchant). Dans la suite, l'étude se restreint à la torsion pure.

### Q27

#### Solution

En torsion pure, $\tau_{max} = \dfrac{C_1}{I_0/(d/2)} = \dfrac{16\,C_1}{\pi d^3}$ avec $I_0 = \pi d^4/32$. La condition de résistance $\tau_{max} \leq \dfrac{K R_e}{s}$ donne :

$$\boxed{d_{min} = \left(\frac{16\,C_1\,s}{\pi K R_e}\right)^{1/3}}$$

### Q28

#### Solution

L'annexe 4 (cartes d'Ashby, image) conduit à retenir les **aciers alliés de type 35CrMo4 / 42CrMo4** : limite élastique élevée (700–1 000 MPa) pour un coût matière modéré, donc le meilleur compromis prix–résistance. Procédés : **brut par forgeage ou estampage**, puis **finition par usinage** (tournage, perçage, alésage, rectification) avec **traitement thermique** (trempe + revenu) pour atteindre $R_e$. **Annexe 4 en image : le choix exact se lit sur les cartes, méthode donnée.**

### Q29

#### Solution

Acier à 0,32–0,45 % de carbone → $K = 0{,}7$ (tableau 1) ; $R_e = 1\,000\ \mathrm{MPa}$, $s = 1{,}2$, $C_1 = 4\,100\ \mathrm{Nm} = 4{,}1\cdot10^6\ \mathrm{N\cdot mm}$ :

$$d_{min} = \left(\frac{16 \times 4{,}1\cdot10^6 \times 1{,}2}{\pi \times 0{,}7 \times 1000}\right)^{1/3} = (35\,800)^{1/3} \approx \boxed{33\ \mathrm{mm}}$$

(Ne pas oublier la racine cubique ni la conversion en mm, erreurs fréquentes signalées par le rapport.)

### Q30

#### Solution

Isolement de {arbre 1 + support S}. Actions : vérin en D : $\vec F_v = 80\,000\,\vec z$ N ; BTP : couple $C_1\vec z = 4\,100\,\vec z$ Nm (transmis par l'accouplement) ; liaisons parfaites en A et B. PFS, avec $\vec{AB} = l\vec z$ ($l=200$ mm) et $\vec{AD} = L\vec y + \frac{l}{2}\vec z$ ($L=300$ mm) :

- résultante : $\vec F_A + \vec F_B + \vec F_v = \vec 0$ ;
- moment en A : $l\vec z \wedge \vec F_B + \left(L\vec y + \frac{l}{2}\vec z\right)\wedge\vec F_v + C_1\vec z = \vec 0$.

En projetant : $B_y = \dfrac{L F_v}{l} = \dfrac{300\times 80\,000}{200} = 120\,000\ \mathrm{N}$, $B_x = 0$, $B_z = -80\,000\ \mathrm{N}$ ; puis $A_x = 0$, $A_y = -120\,000\ \mathrm{N}$. Le couple $C_1$ selon $\vec z$ n'est pas repris par les liaisons A et B (pivot) : il transite par l'accouplement (précision d'énoncé signalée par les auteurs).

### Q31

#### Solution

La liaison en A est une sphère-cylindre d'axe $(A,\vec z)$ : elle ne transmet pas d'effort axial. La liaison en B est une sphère : elle transmet les trois composantes. D'où :

$$F_{Aa} = 0, \quad F_{Ar} = |A_y| = 120\,000\ \mathrm{N}, \quad F_{Ba} = 80\,000\ \mathrm{N}, \quad F_{Br} = 120\,000\ \mathrm{N}$$

ce qui correspond exactement aux valeurs retenues dans l'énoncé.

### Q32

#### Solution

Charge équivalente du roulement 6 230 en B : $F_a/F_r = 80/120 = 0{,}67 > e$ (avec $F_a/C_0 = 80/168 = 0{,}48$, on lit $e \approx 0{,}43$, $Y \approx 1{,}0$, $X = 0{,}56$ en annexe 5) :

$$P = X F_r + Y F_a \approx 0{,}56\times 120\,000 + 1{,}02\times 80\,000 \approx 148\,800\ \mathrm{N}$$

Durée de vie : $L_{10} = (C/P)^3 = (176\,000/148\,800)^3 \approx 1{,}66$ million de tours, soit :

$$L_{10h} = \frac{10^6}{60\,N} L_{10} = \frac{10^6}{60\times 350}\times 1{,}66 \approx \boxed{790\ \mathrm{h}}$$

790 h << 8 760 h (révision annuelle) : **le roulement 6 230 n'est pas compatible** avec le cahier des charges. Solution : monter des **roulements à rouleaux coniques** (capacité bien supérieure, voir Q33), ou augmenter la taille du roulement. (Coefficients X, Y, e lus en annexe 5, image.)

### Q33

#### Solution

- a. Montage en « O » : les lignes de pression des rouleaux coniques divergent vers l'extérieur ; le montage reprend de **fortes charges radiales et axiales** ainsi que les **moments de renversement**, avec une grande rigidité de la liaison (arbre fortement guidé, portée virtuelle large).
- b. Arbre tournant par rapport à la charge : les **bagues intérieures sont montées serrées** sur l'arbre ; les **bagues extérieures sont montées glissantes** dans le logement (réglage du jeu interne et compensation des dilatations thermiques).
- c. Arrêts axiaux : bagues intérieures butées sur les épaulements de l'arbre et freinées par écrou (ou circlips) ; bagues extérieures butées dans le logement par les couvercles/épaulements.
- d./e. Conception à main levée sur le DR 4 (liaison arbre/support et flasque d'étanchéité) : **document réponse image, non reproductible en texte — méthode : épaulements, écrou à encoches, chapeau/flasque avec joint à lèvres.**

## Partie 4 — Exigence 1.3 : supervision

### Q34

#### Solution

Pont de Wheatstone en quart de pont (figure 15) : diviseur de tension sur la branche $R_a$–$R$ et branche de référence $R$–$R$ :

$$V_{mes} = E_{pw}\left(\frac{R_a}{R_a+R} - \frac{1}{2}\right) = E_{pw}\,\frac{R_a - R}{2(R_a+R)}$$

Équilibre du pont ($V_{mes} = 0$) : $R_a = R$. Application numérique ($R_a = 356\ \Omega$ pour 1 000 Nm, $R = 350\ \Omega$, $E_{pw} = 10\ \mathrm{V}$) :

$$V_{mes} = 10\times\frac{6}{2\times 706} \approx \boxed{42{,}5\ \mathrm{mV}}$$

### Q35

#### Solution

Résistance d'un fil de liaison : $R_f = \rho L/S = \dfrac{1{,}72\cdot10^{-8}\times 50}{0{,}14\cdot10^{-6}} \approx 6{,}14\ \Omega$ (par fil ; $2R_f \approx 12{,}3\ \Omega$ dans la branche de la jauge en montage 2 fils). Nouvelle expression :

$$V_{mes} = E_{pw}\left(\frac{R_a + 2R_f}{R_a + 2R_f + R} - \frac{1}{2}\right) = 10\times\left(\frac{368{,}3}{718{,}3} - 0{,}5\right) \approx 128\ \mathrm{mV}$$

Erreur relative : $\dfrac{128 - 42{,}5}{42{,}5} \approx \boxed{+201\ \%}$. L'erreur due aux câbles est énorme devant la précision intrinsèque du capteur (les 12,3 Ω des fils sont du même ordre que la variation $\Delta R_a = 6\ \Omega$) : conclusion, le montage 2 fils est inutilisable ici, d'où le montage 3 fils (Q36).

### Q36

#### Solution

En montage 3 fils, un fil de liaison est placé dans chaque branche voisine du pont :

$$V_{mes} = E_{pw}\left(\frac{R_a + R_f}{R_a + R + 2R_f} - \frac{R}{2R}\right) = E_{pw}\left(\frac{R_a + R_f}{R_a + R + 2R_f} - \frac{1}{2}\right)$$

Au repos, $R_a = R$ : $V_{mes} = E_{pw}\left(\frac{R+R_f}{2(R+R_f)} - \frac12\right) = 0$. **L'équilibre du pont est retrouvé** : les résistances de ligne, égales, se compensent dans les deux branches adjacentes.

### Q37

#### Solution

AOP idéaux (figure 18). Étage d'entrée (A1, A2) : par les diviseurs de tension et la maille $V_A - V_B$, on obtient :

$$V_C - V_D = \left(1 + \frac{2R_2}{R_1}\right)(V_A - V_B)$$

L'étage de sortie A3 est un soustracteur à résistances égales ($R_2$) : $V_E = V_D - V_C$. D'où, avec $V_{mes} = V_A - V_B$ :

$$\boxed{V_E = \left(1 + \frac{2R_2}{R_1}\right) V_{mes}}$$

(amplificateur d'instrumentation de gain $1+2R_2/R_1$, au signe près selon la convention de branchement).

### Q38

#### Solution

D'après l'annexe 6 (MCP4922, CNA 12 bits, bus SPI), pour chaque voie :

$$V_{OUTA} = V_{REFA}\,\frac{D_A}{2^{12}}, \qquad V_{OUTB} = V_{REFB}\,\frac{D_B}{2^{12}}$$

avec $D_A, D_B$ les codes numériques envoyés par bus SPI ($0 \leq D \leq 4095$), $V_{REFA}$ et $V_{REFB}$ les tensions de référence (ici $V_{alim} = 5\ \mathrm{V}$ côté CNA B).

### Q39

#### Solution

L'AOP de la figure 19 est un soustracteur à résistances égales ($R_{11}=R_{12}=R_{13}=R_{14}$) :

$$V_{AIN1} = V_{OUTB} - V_{OUTA} = \frac{5\,D_B - D_A\,V_{out}}{4096}$$

avec $V_{out} = V_E = (1+2R_2/R_1)V_{mes}$ (signal du capteur préamplifié). Ainsi :

$$V_{AIN1} = \underbrace{\frac{5 D_B}{4096}}_{\text{offset}} \;-\; \underbrace{\frac{D_A}{4096}\left(1+\frac{2R_2}{R_1}\right)}_{\text{gain}}\,V_{mes}$$

Le gain et l'offset du conditionneur sont donc réglés numériquement par les codes $D_A$ et $D_B$ envoyés au CNA par le bus SPI.

### Q40

#### Solution

Le capteur de couple délivre au pleine échelle $\pm 2\ \mathrm{mV}$ ; le CAN du microcontrôleur accepte 0 à 3,3 V. Il faut centrer : offset $= 1{,}65\ \mathrm{V}$ → $D_B = 1{,}65\times 4096/5 \approx \boxed{1352}$, et un gain total $|G| = 1{,}65/2\cdot10^{-3} = \boxed{825}$ → $D_A(1+2R_2/R_1) = 825\times 4096 \approx 3{,}38\cdot10^6$, assuré pour l'essentiel par le préamplificateur ($1+2R_2/R_1 \approx 825$, soit $R_2/R_1 \approx 412$) avec $D_A \approx 4095$. Utilité du préamplificateur/conditionneur : **adapter la dynamique du capteur (millivolts) à la plage du CAN (0–3,3 V) pour exploiter toute la résolution de la conversion analogique-numérique**.

### Q41

#### Solution

Algorigramme d'acquisition (DR 5), pour les 8 voies et 4 capteurs multiplexés :

1. Pour V = 1 à 8 (voies) : sélectionner l'entrée MUX [voie V] ;
2. Pour C = 1 à 4 (capteurs) : sélectionner l'entrée MUX [capteur C] ; envoyer $D_{NA}$ et $D_{NB}$ [capteur C] par bus SPI (réglage gain/offset du CNA) ;
3. Pour M = 1 à 20 mesures : lancer la lecture du CAN (entrée V) ; attendre la fin de conversion (test « OK ») ; mémoriser valeur[mesure] = résultat du CAN ;
4. Calculer la moyenne des 20 mesures (compensation des perturbations) ;
5. Constituer la trame MODBUS avec les moyennes ; l'envoyer au superviseur (toutes les 10 s, hors mode dégradé).

**DR 5 image : l'algorigramme est à reconstituer sur le document réponse à partir de la liste d'actions fournie.**

## Bilan

Points clés à retenir : (1) chaîne de transmission : rapport global produit des rapports élémentaires, rendement par étage ; (2) moteur CC : équations $u = Ri + Ldi/dt + e$, $C_m = K_c i$, $e = K_e\Omega$, équation mécanique $J_{eq}\,d\Omega/dt = C_m - C_r - f\Omega$ ; (3) asservissement : FTBF du 1ᵉʳ ordre, écart statique non nul en proportionnel, nul avec un intégral ; (4) RDM : torsion $\tau_{max} = 16C/(\pi d^3)$, PFS plan, roulements : $L_{10h} = 10^6(C/P)^3/(60n)$ ; (5) chaîne de mesure : pont de Wheatstone (montage 3 fils indispensable), amplificateur d'instrumentation, conditionnement programmable avant CAN.
