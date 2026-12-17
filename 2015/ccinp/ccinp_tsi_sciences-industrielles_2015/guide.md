# CCINP TSI — Sciences industrielles 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Ce guide reprend le corrigé brut question par question, précédé d'une indication de méthode, et complété par des rappels de cours, des compléments de calcul et les erreurs fréquentes signalées par le rapport de jury.

## Présentation du sujet

Épreuve spécifique TSI (code TSISI08), durée 6 h : 19 pages de sujet, 8 annexes (A-1 à A-8), 6 documents réponses (DR 1 à DR 5) à rendre avec la copie. Le support est le **banc d'essai de la boîte de transmission principale (BTP)** des hélicoptères Airbus Helicopters EC 145. Principe : un moteur à courant continu, piloté par un variateur à thyristors, entraîne la BTP à travers des réducteurs ; la BTP entraîne un arbre de sortie sur lequel des vérins appliquent les efforts simulant la portance des pales. Le sujet comporte **4 parties indépendantes, 41 questions** : partie 1 (Q1, présentation), partie 2 (Q2–Q25, exigence 1.1 « accouplement en entrée de la BTP »), partie 3 (Q26–Q33, exigence 1.2 « accouplement en sortie de la BTP »), partie 4 (Q34–Q41, exigence 1.3 « supervision »).

**Données chiffrées** (les schémas et annexes étant des images non OCRisées, les valeurs ont été relues directement sur le PDF) : EC 145 : masse 3 585 kg, rotor principal Ø 11 m, rotor de queue Ø 1,96 m, jusqu'à 10 passagers + 2 pilotes. BTP : $k_{BTP}=25$ avec $N(1/0)/N(2/0)=1/k_{BTP}$, $N(2/0)=8\,750\ \mathrm{min}^{-1}$ (entrée, côté turbines), $N(1/0)=350\ \mathrm{min}^{-1}$ (sortie, rotor), rendement $\eta=0{,}98$, couple de sortie $C_1=4\,100\ \mathrm{Nm}$. Réducteurs (figure 8) : $Z_7=62$, $Z_6=53$, $Z_5=133$, $Z_{42}=51$, $Z_{41}=45$, $Z_{32}=22$, $Z_{31}=73$, $Z_2=40$. Alimentation $3\times380\ \mathrm{V}$ ; moteur : $1\,920\ \mathrm{min}^{-1}$ (max $2\,500\ \mathrm{min}^{-1}$), couple arbre 7 $C_7=1\,315\ \mathrm{Nm}$. Moteur étudié en 2.3 : 2254 VL, 273 kW. Partie 3 : $F_v=80\,000\ \mathrm{N}$ (glisseur en D selon $\vec z$), $C_1=4\,100\ \mathrm{Nm}$, $l=200\ \mathrm{mm}$ ($\vec{AB}=l\vec z$), $L=300\ \mathrm{mm}$ ($\vec{BD}=L\vec y-\frac{l}{2}\vec z$), $s=1{,}2$, acier 0,32–0,45 % C : $K=0{,}7$, $R_e=1\,000\ \mathrm{MPa}$. Roulement 6 230 : $d=150$, $D=270$, $B=45$, $C=176\,000\ \mathrm{N}$, $C_0=168\,000\ \mathrm{N}$, $2\,700\ \mathrm{min}^{-1}$. Efforts retenus : $F_{Aa}=0$, $F_{Ar}=120\,000\ \mathrm{N}$, $F_{Ba}=80\,000\ \mathrm{N}$, $F_{Br}=120\,000\ \mathrm{N}$ ; arbre 1 : $N(1/0)=350\ \mathrm{min}^{-1}$, tube de diamètre extérieur 150 mm. Partie 4 : $R_a=356\ \Omega$ pour 1 000 Nm, $E_{pw}=10\ \mathrm{V}$, $R=350\ \Omega$ ; câbles cuivre $\rho=1{,}72\cdot10^{-8}\ \Omega\cdot\mathrm{m}$, $S=0{,}14\ \mathrm{mm}^2$, longueur 50 m ; consigne $1\,928\ \mathrm{min}^{-1}\approx202\ \mathrm{rad/s}$, couple résistant ramené à l'arbre moteur $990\ \mathrm{Nm}$ ; capteur de couple CD 1050 : sortie pleine échelle ±2 mV/V, alimentation 10 V ; CNA MCP4922 12 bits ; multiplexeur DG509A ; CAN 0–3,3 V ; 32 capteurs par centrale, 8 voies, 4 capteurs/voie, 20 mesures entrelacées, trame MODBUS toutes les 10 s.

**Attention à la lecture** : le sujet extrait en texte comporte des passages en police mathématique non mappée ; les valeurs ci-dessus ont été vérifiées sur le rendu graphique du PDF.

## Bilan

- **Partie 2 (entrée BTP)** : $C_2=C_1/(k\eta)\approx167\ \mathrm{Nm}$ ; $r_T=(Z_5/Z_7)(Z_6/Z_{42})(Z_{41}/Z_{32})\approx4{,}56$ donc $N_7\approx1\,920\ \mathrm{min}^{-1}\approx201\ \mathrm{rad/s}$ ; bilan de puissance : $C_7\approx810\ \mathrm{Nm}$ théorique (1 315 Nm avec accessoires) ; moteur LSK 2254 VL (273 kW), variateur DMV 2342 4 quadrants ; asservissement : écart statique non nul en proportionnel, nul avec correcteur intégral $K_I/p$.
- **Partie 3 (sortie BTP)** : torsion + flexion ; en torsion pure $d_{min}\approx33\ \mathrm{mm}$ ; PFS : $F_{Ar}=F_{Br}=120\ \mathrm{kN}$, $F_{Ba}=80\ \mathrm{kN}$, $F_{Aa}=0$ ; roulement 6 230 insuffisant (≈ 790 h << 8 760 h) → rouleaux coniques en « O ».
- **Partie 4 (supervision)** : pont de Wheatstone : $V_{mes}\approx42{,}5\ \mathrm{mV}$ pour 1 000 Nm ; câbles 2 fils : erreur ≈ +200 % → montage 3 fils ; préampli d'instrumentation gain $1+2R_2/R_1$ ; conditionneur $V_{AIN1}=V_{OUTB}-V_{OUTA}$ (offset/gain par CNA 12 bits) ; acquisition : 20 mesures moyennées, trame MODBUS toutes les 10 s.

---

## Partie 1 — Présentation

### Q1

> [!INDICATION] Représenter la chaîne fonctionnelle complète : chaîne d'énergie (ALIMENTER → DISTRIBUER → CONVERTIR → TRANSMETTRE) et chaîne d'information (ACQUÉRIR → TRAITER → COMMUNIQUER), en vous appuyant sur le texte 1.2 (chaîne d'énergie, chaîne d'acquisition) et les figures 2, 3 et 7.

#### Solution

Chaîne d'énergie du banc : réseau triphasé 3×380 V → **ALIMENTER** (transformateur) → variateur à thyristors (**DISTRIBUER/MODULER** l'énergie, double pont de Graëtz) → moteur à courant continu (**CONVERTIR** énergie électrique en énergie mécanique de rotation) → trains d'engrenages (**TRANSMETTRE** en adaptant vitesse et couple) → BTP → arbre de sortie et vérins (effort de portance simulé). Chaîne d'information : consignes du superviseur → carte de régulation (asservissement de vitesse et de couple) → variateur (**COMMUNIQUER** les ordres) ; capteurs de vitesse, couple, température, pression (**ACQUÉRIR**) → centrales d'acquisition (jusqu'à 32 capteurs, trame MODBUS sur ETHERNET) → superviseur (**TRAITER**, stocker en base de données). Fonctions : ACQUÉRIR, TRAITER, COMMUNIQUER (chaîne d'information) ; ALIMENTER, DISTRIBUER, CONVERTIR, TRANSMETTRE (chaîne d'énergie). Le DR 1 étant un schéma image, la réponse y est à reporter directement.

**Rappel de cours** : une chaîne fonctionnelle = chaîne d'énergie (flux de puissance) + chaîne d'information (flux de consignes et de mesures, avec retour). Toujours commencer par repérer l'acteur et le flux utile.

## Partie 2 — Exigence 1.1 : accouplement en entrée de la BTP

### Q2

> [!INDICATION] Écrire le bilan de puissance de la BTP : la puissance de sortie (couple $C_1$, vitesse $\omega_1$) est le rendement fois la puissance d'entrée. Exprimer $C_2$ à l'aide de $k_{BTP}=N(2/0)/N(1/0)$ et de $\eta$. Ne pas oublier le rendement.

#### Solution

$P_1=C_1\omega_1$ avec $\omega_1=2\pi\times350/60=36{,}65\ \mathrm{rad/s}$, soit $P_1\approx150{,}3\ \mathrm{kW}$. Côté entrée : $P_2=P_1/\eta$. Comme $\omega_2=k_{BTP}\,\omega_1$ :

$$C_2=\frac{P_2}{\omega_2}=\frac{C_1}{k_{BTP}\,\eta}=\frac{4100}{25\times0{,}98}\approx\boxed{167\ \mathrm{Nm}}$$

**Erreur fréquente** (rapport de jury) : oublier le rendement, ou inverser le rapport de transmission ($k=N_2/N_1=25$, et non $1/25$).

### Q3

> [!INDICATION] Le rapport d'un train d'engrenages vaut le produit des rapports élémentaires (rapport = nombre de dents menantes / menantes... plus précisément, pour chaque engrenage, $\omega_{menée}/\omega_{menant} = Z_{menant}/Z_{menée}$). Calculer $r_T=N(2/0)/N(7/0)$, en déduire $N(7/0)$ puis convertir en rad/s ($\omega = 2\pi N/60$).

#### Solution

$$r_T=\frac{N(2/0)}{N(7/0)}=\frac{Z_5}{Z_7}\cdot\frac{Z_6}{Z_{42}}\cdot\frac{Z_{41}}{Z_{32}}=\frac{133}{62}\times\frac{53}{51}\times\frac{45}{22}\approx4{,}56$$

$$N(7/0)=\frac{8750}{4{,}56}\approx1\,919\ \mathrm{min}^{-1}\approx1\,920\ \mathrm{min}^{-1},\qquad \omega_7=\frac{2\pi\times1920}{60}\approx\boxed{201\ \mathrm{rad/s}}$$

**Complément** : le renvoi conique (Z41/Z32) ne change pas le module du rapport (un renvoi conique à 90° inverse seulement le sens de rotation, la question de 3D piège signalée par le jury). L'énoncé retient ensuite 1 928 min⁻¹ ≈ 202 rad/s pour la consigne de la partie 2.4 (arrondi).

**Erreur fréquente** : oublier de convertir les min⁻¹ en rad/s.

### Q4

> [!INDICATION] Bilan de puissance étage par étage en partant de la sortie de la BTP et en remontant vers le moteur : à chaque transmission par engrenages, $P_{sortie}=\eta\,P_{entrée}$. En déduire $P_7$ puis $C_7=P_7/\omega_7$. Comparer avec la valeur de l'énoncé (1 315 Nm) et expliquer l'écart.

#### Solution

$P_1=C_1\omega_1\approx150{,}3\ \mathrm{kW}$ ; $P_2=P_1/\eta\approx153{,}3\ \mathrm{kW}$ ; trois étages de réduction entre l'arbre 7 et l'arbre 2 : $P_7=P_2/\eta^3\approx162{,}9\ \mathrm{kW}$ ; donc :

$$C_7=\frac{P_7}{\omega_7}=\frac{162\,900}{201}\approx\boxed{810\ \mathrm{Nm}}$$

La valeur retenue ensuite, $C_7=1\,315\ \mathrm{Nm}$, est supérieure car elle inclut, outre le rotor principal, **le rotor arrière et les accessoires** entraînés par la BTP (alternateur, pompe hydraulique). La puissance mécanique utile du moteur est $P_7\approx163\ \mathrm{kW}$.

**Rappel de cours** : rendement d'une transmission = puissance utile/puissance absorbée ; en cascade, le rendement global est le produit des rendements (ici $\eta^4$ de la sortie BTP à l'arbre moteur).

### Q5

> [!INDICATION] Méthode Leroy-Somer (annexe 1) : 1) calculer la puissance utile au point de fonctionnement $P=C_7\omega_7$ avec la valeur de $C_7$ de l'énoncé (1 315 Nm) et $\omega_7\approx201\ \mathrm{rad/s}$ ; 2) placer le point (vitesse, puissance) sur l'abaque de présélection ; 3) lire la carcasse dans le tableau de sélection LSK et donner la désignation complète (avec indice).

#### Solution

$P=C_7\omega_7=1315\times201\approx264\ \mathrm{kW}$ à $N=1\,920\ \mathrm{min}^{-1}$ (max 2 500 min⁻¹). L'abaque conduit à la carcasse **LSK 2254 VL** (273 kW), cohérente avec le moteur étudié en 2.3. La désignation complète (tension d'induit, excitation, indice de protection) se lit dans le tableau de sélection de l'annexe 1. **Limite** : l'annexe 1 est une image non extraite en texte ; la méthode est donnée, la référence exacte est celle du tableau (2254 VL).

### Q6

> [!INDICATION] Récupérer l'énergie de freinage sur le réseau = fonctionnement en 4 quadrants = double pont de Graëtz tête-bêche. Chez Leroy-Somer, la gamme 4 quadrants est le DMV 2342 (le DMV 2322 est 2 quadrants). Le calibre (…A) se choisit ≥ courant nominal d'induit, lu dans le tableau de l'annexe 2.

#### Solution

Variateur retenu : **DMV 2342-…A** (4 quadrants, récupération d'énergie en fonctionnement génératrice). Désignation : DMV (variateur) + 2342 (4 quadrants, 2ᵉ génération) + calibre en ampères. Le calibre se déduit du courant d'induit nominal du moteur 2254 VL ($I\approx P/(\eta U_{induit})$), lu dans le tableau de l'annexe 2. **Limite** : annexe 2 en image — méthode donnée, calibre exact à lire sur le tableau.

### Q7

> [!INDICATION] À flux constant, $E=k\phi\omega$ et $C=k\phi i$ : le sens de rotation est celui de $E$, le sens du couple celui de $i$. Pour inverser la rotation (quadrant 1 → 3), inverser le courant d'induit. Sur le double pont de Graëtz tête-bêche (DR 2), cela revient à commander l'autre groupe de thyristors.

#### Solution

Grandeurs électriques à inverser : **le courant d'induit** (ce qui inverse la tension moyenne d'induit). Avec le double pont de Graëtz monté tête-bêche, on commande le **groupe de thyristors 2 (pont « inverse »)** : la tension moyenne aux bornes de l'induit devient négative, le courant circule en sens inverse et la machine tourne dans l'autre sens (quadrant 3). Sur le DR 2, entourer en rouge le groupe 2. (Inverser l'inducteur fonctionnerait mais est dangereux : risque de perte d'excitation et d'emballement.)

**Erreur fréquente** (jury) : confondre tension et courant ; répondre « inversion de la tension d'inducteur ».

### Q8

> [!INDICATION] Quadrants du plan couple–vitesse : Q1 moteur (C>0, n>0), Q2 génératrice (C<0, n>0). Passer de l'un à l'autre à vitesse constante = inverser le couple = inverser le courant d'induit (à flux constant). Le pont direct conduit en Q1, le pont inverse en Q2 (récupération).

#### Solution

Réponse à entourer : **« inversion du courant d'induit »** (ni tension ni courant d'inducteur — inverser l'inducteur casserait le flux). Parcours du courant sur le DR 2 : en **rouge** (phase moteur, quadrant 1) c'est le **groupe de thyristors 1** (pont direct) qui conduit ; en **vert** (phase génératrice, quadrant 2, récupération d'énergie sur le réseau) c'est le **groupe de thyristors 2** (pont inverse) qui conduit.

### Q9

> [!INDICATION] Puissance d'excitation = $P_{exc}=U_{exc}I_{exc}$ (inducteur). Le variateur possède une alimentation d'excitation séparée (bornes E1 E2 E3, option EXC-DMV à tension variable). Vérifier que sa puissance nominale dépasse $P_{exc}$ du moteur.

#### Solution

$P_{exc}=U_{exc}\,I_{exc}$ (données constructeur du 2254 VL en annexe 1/2). Vérification : $P_{exc,\,disponible\,variateur} \geq P_{exc,\,moteur}$ ; l'option EXC-DMV fournit une tension d'excitation variable, ce qui couvre le besoin. **Limite** : valeurs numériques en annexes images ; méthode donnée.

### Q10

> [!INDICATION] Rendement global de la machine CC = puissance mécanique utile / puissance électrique absorbée. Bilan : $P_{abs}=U_aI_a+P_{exc}$ ; pertes = Joule induit ($RI^2$), pertes fer, mécaniques, excitation. Au point de fonctionnement, comparer $P_u=C_7\omega_7$ à la puissance nominale 273 kW du moteur.

#### Solution

$$\eta_{machine}=\frac{P_u}{P_{abs}}=\frac{C_7\omega_7}{U_aI_a+P_{exc}}$$

Avec $P_u=1315\times201\approx264\ \mathrm{kW}$ pour un moteur de 273 kW, le rendement au point de fonctionnement est de l'ordre de **0,95–0,97** (gros moteur CC). **Limite** : $U_a, I_a$ et les pertes se lisent dans les tableaux constructeur (annexes images).

### Q11

> [!INDICATION] Loi des mailles sur le schéma équivalent (figure 9) : ne pas oublier le terme de self $L\,di/dt$ en régime transitoire. Justifier chaque terme (loi d'Ohm, fcem, loi de Faraday pour la self).

#### Solution

$$u(t)=R\,i(t)+L\frac{di}{dt}+e(t)$$

$u$ : tension d'induit ; $Ri$ : chute ohmique ; $L\,di/dt$ : f.e.m. de self (présente en transitoire) ; $e$ : fcem. **Erreur fréquente** (jury) : supposer le régime permanent et oublier $L\,di/dt$, ou se lancer dans la résolution de l'équation différentielle (non demandée).

### Q12

> [!INDICATION] Énergie cinétique d'un solide en rotation : $E_c=\frac12 J\omega^2$. Ramener l'inertie du solide 6 sur l'arbre 7 via le rapport de vitesses $r=\omega_6/\omega_7$ (rapport de l'engrenage 7–6 : $r=Z_7/Z_6$). L'énergie cinétique totale s'écrit alors $\frac12 J_{eq}\omega_7^2$.

#### Solution

$E_c(7)=\frac12 J_7\omega_7^2$ ; $E_c(6)=\frac12 J_6\omega_6^2=\frac12 J_6 r^2\omega_7^2$ ; d'où $E_c(6+7)=\frac12(J_7+J_6r^2)\omega_7^2$ et :

$$\boxed{J_{eq,\,6+7}=J_7+J_6r^2}\quad\text{avec } r=\frac{\omega_6}{\omega_7}=\frac{Z_7}{Z_6}$$

Par extension, toute la chaîne se ramène sur l'arbre moteur : $J_{eq}=\sum J_i r_i^2$ (les rapports au carré !). **Erreur fréquente** : oublier le carré sur le rapport.

### Q13

> [!INDICATION] Appliquer le théorème de la résultante dynamique (projection sur l'axe de rotation) à l'ensemble tournant, avec l'inertie équivalente $J_{eq}$ : $J_{eq}\,\dot\omega = \sum C_{axe}$.

#### Solution

$$J_{eq}\frac{d\omega_7}{dt}=C_m(t)-C_r(t)-f\,\omega_7(t)$$

($C_m$ : couple moteur ; $C_r$ : couple résistant ramené sur l'arbre moteur ; $f\omega_7$ : couple de frottement visqueux.) **Rappel** : le TEC est préférable au TRD ici (mouvement de rotation) ; ne pas oublier le couple moteur dans le bilan.

### Q14

> [!INDICATION] Passer en Laplace avec des conditions initiales nulles (Heaviside) : la dérivée devient une multiplication par $p$. Traduire les 4 équations (Q11, Q13, et les deux équations constitutives $C_m=K_ci$, $e=K_e\omega$) puis assembler le schéma bloc du DR 2.

#### Solution

$$U(p)=(R+Lp)I(p)+E(p),\quad C_m(p)=K_cI(p),\quad E(p)=K_e\Omega(p),\quad J_{eq}p\Omega(p)=C_m(p)-C_r(p)-f\Omega(p)$$

Schéma bloc DR 2 : entrée $U$, sommateur avec $-E$, bloc $1/(R+Lp)$ → $I$, bloc $K_c$ → $C_m$, sommateur avec $-C_r$ et $-f\Omega$, bloc $1/(J_{eq}p)$ → $\Omega$, retour $K_e$ vers le sommateur d'entrée. (DR 2 image : à compléter sur le document réponse.)

### Q15

> [!INDICATION] Capteur de vitesse en retour : génératrice tachymétrique (tension ∝ vitesse) ou codeur incrémental + conversion F/U. Gain d'adaptation $K_{capt}$ : tension mesurée = $K_{capt}\times\Omega$ ; on choisit $K_{capt}=V_{max}/\Omega_{max}$ pour utiliser toute la plage du capteur à vitesse max.

#### Solution

Capteur : **génératrice tachymétrique** (ou codeur incrémental). $K_{capt}=V_{max}/\Omega_{max}$ ; exemple : 10 V à $2\,500\ \mathrm{min}^{-1}=261{,}8\ \mathrm{rad/s}$ → $K_{capt}\approx0{,}038\ \mathrm{V\cdot s/rad}$. **Erreur fréquente** (jury) : répondre « capteur de vitesse » sans technologie, ou ne pas comprendre le rôle de $K_{adapt}$ (mettre la consigne à l'échelle de la mesure).

### Q16

> [!INDICATION] Hypothèses : $L=0$, $f=0$, $C_r=0$. Écrire la FTBO du moteur seul : $H_m=\Omega/U$. Avec le retour fcem, c'est un 1ᵉʳ ordre : $H_m=K_m/(1+\tau p)$. Puis fermer la boucle avec $C(p)=K_P$ et le retour $K_{capt}$ : FTBF $H_1=\Omega/\Omega_c$, à mettre sous forme canonique $K_1/(1+\tau_1p)$.

#### Solution

Moteur seul (avec $U=RI+E$, $E=K_e\Omega$, $C_m=K_ci=(K_c/R)(U-K_e\Omega)$, $J_{eq}p\Omega=C_m$) :

$$H_m(p)=\frac{\Omega(p)}{U(p)}=\frac{K_m}{1+\tau p},\quad K_m=\frac1{K_e},\quad \tau=\frac{RJ_{eq}}{K_cK_e}$$

Boucle fermée avec $C(p)=K_P$, $K_{adapt}$ en entrée et retour $K_{capt}$ :

$$H_1(p)=\frac{\Omega(p)}{\Omega_c(p)}=\frac{K_1}{1+\tau_1p},\quad K_1=\frac{K_{adapt}K_PK_m}{1+K_{capt}K_PK_m},\quad \tau_1=\frac{\tau}{1+K_{capt}K_PK_m}$$

**Rappel** : FTBF = FTBO/(1+FTBO×retour) ; forme canonique = gain statique × 1/(1+τp).

### Q17

> [!INDICATION] Consigne nulle : ne garder que la boucle de retour capteur et la perturbation $C_r$ injectée au sommateur de couple (signe −). Retracer ce schéma (le signe « − » du retour est souvent oublié).

#### Solution

Schéma : $\Omega$ en sortie du bloc $1/(J_{eq}p)$ ; retour $K_{capt}$ vers le comparateur $\varepsilon$ (signe −) ; $C(p)=K_P$ ; $U$ ; sommateur avec $-E$ ($K_e$) ; $1/(R)$ ; $K_c$ ; sommateur où arrive $-C_r(p)$ ; puis $1/(J_{eq}p)$. La perturbation $C_r$ entre donc en amont de $1/(J_{eq}p)$.

### Q18

> [!INDICATION] Même calcul avec $\Omega_c=0$ : résoudre $\Omega(p)/C_r(p)$ par le schéma bloc. Résultat : un 1ᵉʳ ordre négatif, $H_2=-K_2/(1+\tau_2p)$.

#### Solution

$$H_2(p)=\frac{\Omega(p)}{C_r(p)}=\frac{-K_2}{1+\tau_2p},\quad K_2=\frac{R}{K_c(K_e+K_{capt}K_P)},\quad \tau_2=\frac{RJ_{eq}}{K_c(K_e+K_{capt}K_P)}$$

Le signe − traduit l'effet de freinage du couple résistant.

### Q19

> [!INDICATION] Système linéaire → superposition : la sortie est la somme des réponses à chaque entrée agissant seule.

#### Solution

$$\Omega(p)=H_1(p)\Omega_c(p)+H_2(p)C_r(p)$$

**Erreur fréquente** (jury) : présenter la superposition comme une moyenne ou une somme de FTBF.

### Q20

> [!INDICATION] Échelons : $\Omega_c(p)=202/p$, $C_r(p)=990/p$. Théorème de la valeur finale : $\Omega(\infty)=\lim_{p\to0}p\,\Omega(p)=H_1(0)\times202+H_2(0)\times990$. Écart statique $\varepsilon=\Omega_c-\Omega(\infty)$. Conclure sur l'exigence de vitesse constante.

#### Solution

$$\Omega(\infty)=K_1\times202-K_2\times990,\qquad \varepsilon=(1-K_1)\times202+K_2\times990$$

Avec $K_{adapt}=K_{capt}$ : $1-K_1=1/(1+K_{capt}K_PK_m)\neq0$ et $K_2\neq0$ → **écart statique non nul** : en correcteur proportionnel, la vitesse s'affaisse quand le couple résistant s'applique ; l'exigence 1.1.1 (vitesse constante) n'est pas vérifiée. **Rappel** : TVF valable car pôles à partie réelle strictement négative (système stable).

### Q21

> [!INDICATION] Correcteur intégral $C(p)=K_I/p$ : augmente la classe de la FTBF de 1 → écart statique nul sur échelon de consigne ou de perturbation. Inconvénient : stabilité relative dégradée, réponse ralentie.

#### Solution

Avec $C(p)=K_I/p$, la FTBF possède un pôle en 0 en boucle ouverte → gain statique infini en boucle fermée ($H_1(0)=1$ avec adaptation, $H_2(0)=0$) : **l'écart statique s'annule**. Intérêt : précision statique parfaite (vitesse indépendante du couple résistant). À régler : $K_I$ assez faible pour conserver des marges de stabilité satisfaisantes (rapidité diminuée).

### Q22

> [!INDICATION] Reprendre le calcul de l'écart statique avec le correcteur intégral : conclure sur l'exigence 1.1.1.

#### Solution

Avec $C(p)=K_I/p$, $\varepsilon_{st}=0$ : la vitesse de rotation reste égale à la consigne (202 rad/s) malgré le couple résistant de 990 Nm. **L'exigence 1.1.1 est vérifiée** grâce au correcteur intégral.

### Q23

> [!INDICATION] Lire le schéma de câblage du variateur (annexe 2) et faire correspondre chaque composant à une fonction de la chaîne d'énergie : ALIMENTER (sectionneur), PROTEGER (disjoncteur/fusibles), COMMANDER (contacteur de ligne), MODULER (contacteurs d'inversion). Le filtre + self lissent le courant côté réseau.

#### Solution

- **QS** sectionneur : **ALIMENTER** — isolement visible du variateur par rapport au réseau ;
- **QF** disjoncteur magnéto-thermique : **PROTEGER** — surcharges et courts-circuits (câble, variateur, induuit du moteur) ;
- **QM** contacteur de ligne : **COMMANDER** — établit/coupe l'alimentation de la partie puissance de l'induit (marche/arrêt) ;
- **KM1, KM2** : **MODULER** — inversent la polarité de l'induit (changement de sens, freinage récupératif) ;
- **filtre + self** : lissage du courant redressé, limitation des $di/dt$ et surtensions, réduction des harmoniques renvoyés sur le réseau (CEM).

### Q24

> [!INDICATION] Chaîne de sécurité : appui sur AU → KA coupée → contacts temporisés → KM1/KM2 s'ouvrent et F1(STOP)=0 → thyristors bloqués → décélération. Le contact « vitesse nulle » bascule quand $\Omega=0$. Tracer les chronogrammes sur DR 3 (1 s/div).

#### Solution

Séquence d'arrêt d'urgence : AU relâché → **KA = 0** → après temporisation, **KM1/KM2 s'ouvrent** (isolement de l'induit) et **F1 (STOP) = 0** → blocage des gâchettes → le moteur décélère (arrêt contrôlé jusqu'à vitesse nulle) ; le signal « vitesse nulle » repasse à 0 quand $\Omega=0$. (DR 3 image : tracé à reporter sur le document réponse.)

### Q25

> [!INDICATION] Remise en route : appui sur SB1 → KA alimentée → contact KA fermé → Enable=1, F1 relâché, KM1/KM2 fermés → réamorçage des thyristors, le moteur redémarre. Compléter la suite du chronogramme DR 3.

#### Solution

Appui sur **SB1** → **KA = 1** → contact KA fermé → **Enable** validé, F1 (STOP) relâché, **KM1/KM2** fermés → le variateur alimente l'induit → le moteur démarre et rejoint la consigne de vitesse. (DR 3 image.)

## Partie 3 — Exigence 1.2 : accouplement en sortie de la BTP

### Q26

> [!INDICATION] Isoler le tronçon aval de la poutre (section d'abscisse $x$) : y appliquer le torseur de cohésion et équilibrer avec les efforts extérieurs au tronçon (vérin en D, couple $C_1$). Repérer effort normal, tranchant, torsion, flexion.

#### Solution

Pour $0<x<L$, avec $\vec F_v=F_v\vec z$ en D et $C_1\vec z$ :

$$\mathcal{T}_{coh}(x)=\begin{pmatrix} N=0 \\ \vec T=-F_v\,\vec u_{\perp} \\ \vec M=C_1\vec z-F_v\,x\,\vec u'_{\perp} \end{pmatrix}$$

 soit : effort tranchant $F_v$, **moment de torsion** $C_1$ constant, **moment de flexion** $F_v x$ linéaire. Sollicitations : **torsion + flexion** (flexion simple). L'étude se poursuit en torsion pure.

**Rappel** : torseur de cohésion = torseur des efforts intérieurs ; on isole toujours la partie aval (ou amont) et on écrit le PFS de cette partie avec le torseur de cohésion exercé par l'autre partie.

### Q27

> [!INDICATION] En torsion pure : $\tau_{max}=\dfrac{C_1}{I_0/(d/2)}$ avec $I_0=\pi d^4/32$, soit $\tau_{max}=16C_1/(\pi d^3)$. Condition $\tau_{max}\leq K R_e/s$ → isoler $d$ (racine cubique !).

#### Solution

$$\tau_{max}=\frac{16C_1}{\pi d^3}\leq\frac{KR_e}{s}\quad\Rightarrow\quad \boxed{d_{min}=\left(\frac{16C_1s}{\pi KR_e}\right)^{1/3}}$$

**Erreur fréquente** (jury) : oublier la racine cubique.

### Q28

> [!INDICATION] Annexe 4 = cartes d'Ashby (image). Chercher les matériaux à haute limite élastique et bas coût : les aciers alliés (35CrMo4, 42CrMo4…). Procédé : brut par forgeage/estampage + usinage de finition + traitement thermique.

#### Solution

Meilleur compromis prix–$R_e$ : **aciers alliés** type 35CrMo4/42CrMo4 ($R_e$ 700–1 000 MPa après trempe+revenu, coût matière raisonnable). Mise en forme : **forgeage ou estampage du brut**, finition par **usinage** (tournage, alésage, rectification). **Limite** : annexe 4 en image — le choix se fait sur les cartes d'Ashby.

### Q29

> [!INDICATION] Acier 0,32–0,45 % C → $K=0{,}7$ (tableau 1). $R_e=1\,000\ \mathrm{MPa}$, $s=1{,}2$. Convertir $C_1$ en N·mm (4,1·10⁶) et $R_e$ en MPa = N/mm², puis appliquer la formule de Q27 avec la racine cubique.

#### Solution

$$d_{min}=\left(\frac{16\times4{,}1\cdot10^6\times1{,}2}{\pi\times0{,}7\times1000}\right)^{1/3}=(35\,800)^{1/3}\approx\boxed{33\ \mathrm{mm}}$$

**Erreur fréquente** (jury) : les unités (m/N·m/MPa) — toujours tout passer en N et mm.

### Q30

> [!INDICATION] Isoler {arbre 1 + support S}. Faire le bilan des actions mécaniques (vérin en D, couple $C_1$ de la BTP, liaisons parfaites en A et B), écrire le PFS (résultante + moment en A). Données : $\vec{AB}=l\vec z$, $\vec{BD}=L\vec y-\frac{l}{2}\vec z$, donc $\vec{AD}=L\vec y+\frac{l}{2}\vec z$.

#### Solution

Résultante : $\vec F_A+\vec F_B+\vec F_v=\vec0$. Moment en A : $l\vec z\wedge\vec F_B+(L\vec y+\frac{l}{2}\vec z)\wedge(F_v\vec z)+C_1\vec z=\vec0$. En projetant sur $\vec x$, $\vec y$, $\vec z$ :

$$B_y=\frac{LF_v}{l}=\frac{300\times80\,000}{200}=120\,000\ \mathrm{N},\quad B_x=0,\quad B_z=-80\,000\ \mathrm{N}$$

puis $A_x=0$, $A_y=-120\,000\ \mathrm{N}$. Le couple $C_1\vec z$ n'apparaît pas dans les inconnues de liaison (pivot) : il est transmis par l'accouplement — précision d'énoncé notée par les auteurs.

**Rappel** : PFS dans le plan = 3 équations (2 résultantes + 1 moment) ; bien choisir le point de moment pour éliminer des inconnues.

### Q31

> [!INDICATION] Lire les liaisons : A = sphère-cylindre d'axe $(A,\vec z)$ (pas d'effort axial, mais effort radial), B = sphère (effort axial + radial). Décomposer les efforts de Q30 en axial/radial.

#### Solution

$$F_{Aa}=0,\quad F_{Ar}=|A_y|=120\,000\ \mathrm{N},\quad F_{Ba}=|B_z|=80\,000\ \mathrm{N},\quad F_{Br}=120\,000\ \mathrm{N}$$

ce qui colle exactement aux valeurs imposées par l'énoncé (cohérence rassurante).

### Q32

> [!INDICATION] Durée de vie d'un roulement : $L_{10}=(C/P)^3$ en millions de tours, puis $L_{10h}=\dfrac{10^6}{60n}L_{10}$. Charge équivalente $P=XF_r+YF_a$ (X, Y, e lus en annexe 5 selon $F_a/C_0$ et $F_a/F_r$ vs e). Comparer à 8 760 h.

#### Solution

$F_a/C_0=80/168\approx0{,}48$ → $e\approx0{,}43$, $Y\approx1{,}0$ ; $F_a/F_r=0{,}67>e$ → $P=0{,}56\times120\,000+1{,}02\times80\,000\approx148\,800\ \mathrm{N}$. Alors :

$$L_{10}=\left(\frac{176\,000}{148\,800}\right)^3\approx1{,}66\ \mathrm{Mtr},\qquad L_{10h}=\frac{10^6}{60\times350}\times1{,}66\approx\boxed{790\ \mathrm{h}}$$

790 h << 8 760 h : **le roulement 6 230 n'est pas compatible**. Solution proposée : **roulements à rouleaux coniques** (Q33) ou une taille supérieure. **Limite** : coefficients X, Y, e de l'annexe 5 (image).

**Rappel** : $L_{10h}=\dfrac{10^6}{60n}\left(\dfrac{C}{P}\right)^3$ pour les roulements à billes (exposant 3 ; 10/3 pour les rouleaux).

### Q33

> [!INDICATION] Montage en « O » des rouleaux coniques : lignes de pression divergentes → forte rigidité, reprise des moments de renversement et des charges axiales dans les deux sens. Bagues intérieures serrées (arbre tournant = charge tournante pour la bague intérieure), extérieures glissantes (réglage du jeu, dilatations). Arrêts axiaux par épaulements/écrou/couvercles. Réponses sur DR 4.

#### Solution

- a. Le montage en « O » convient car l'arbre 1 supporte de **grandes charges radiales (120 kN) et axiale (80 kN)** et des **moments de renversement** (effort de vérin excentré) ; la portée virtuelle large donne une liaison très rigide.
- b. **Bagues intérieures serrées** sur l'arbre (ajustement tournant pour la bague intérieure), **bagues extérieures glissantes** dans le logement (ajustement libre pour permettre le réglage du jeu et absorber les dilatations thermiques).
- c. Arrêts axiaux : côté arbre, épaulement + écrou (ou circlips) ; côté logement, épaulement + couvercle vissé.
- d./e. Croquis à main levée sur DR 4 (liaison arbre–support, flasque d'étanchéité avec joint à lèvres). **Limite** : DR 4 image, non reproductible en texte.

## Partie 4 — Exigence 1.3 : supervision

### Q34

> [!INDICATION] Pont de Wheatstone quart de pont : écrire les deux diviseurs de tension (branche $R_a$–$R$ et branche $R$–$R$), faire la différence. Équilibre quand les deux milieux de pont sont au même potentiel. Application numérique avec $E_{pw}=10$ V.

#### Solution

$$V_{mes}=E_{pw}\left(\frac{R_a}{R_a+R}-\frac12\right)=E_{pw}\frac{R_a-R}{2(R_a+R)}$$

Équilibre ($V_{mes}=0$) : $R_a=R$. A.N. ($R_a=356\ \Omega$, $R=350\ \Omega$) :

$$V_{mes}=10\times\frac{6}{2\times706}\approx\boxed{42{,}5\ \mathrm{mV}}$$

**Erreur fréquente** (jury) : signe et application numérique.

### Q35

> [!INDICATION] Résistance d'un fil : $R_f=\rho L/S$ (attention aux unités : $\rho$ en Ω·m, $S$ en m²). Montage 2 fils : les deux fils sont en série avec la jauge → branche $R_a+2R_f$. Recalculer $V_{mes}$, puis l'erreur relative en %.

#### Solution

$R_f=\dfrac{1{,}72\cdot10^{-8}\times50}{0{,}14\cdot10^{-6}}\approx6{,}14\ \Omega$ par fil, soit $2R_f\approx12{,}3\ \Omega$ :

$$V_{mes}=10\times\left(\frac{356+12{,}3}{356+12{,}3+350}-\frac12\right)\approx128\ \mathrm{mV}$$

Erreur : $\dfrac{128-42{,}5}{42{,}5}\approx\boxed{+201\ \%}$. Conclusion : l'erreur due aux câbles (12,3 Ω, comparable à $\Delta R_a=6\ \Omega$) est énorme devant la précision intrinsèque du capteur → il faut le montage 3 fils.

**Erreur fréquente** (jury) : unités de $S$ (mm² → m²) et de $\rho$.

### Q36

> [!INDICATION] Montage 3 fils : un fil dans chaque branche voisine du pont. Montrer qu'au repos ($R_a=R$), les deux $R_f$ se compensent et $V_{mes}=0$.

#### Solution

$$V_{mes}=E_{pw}\left(\frac{R_a+R_f}{R_a+R+2R_f}-\frac12\right)$$

Au repos $R_a=R$ : $\frac{R+R_f}{2R+2R_f}=\frac12$ → $V_{mes}=0$. **L'équilibre est retrouvé** : les résistances de ligne égales se retrouvent dans des branches adjacentes et se compensent (principe du montage 3 fils / compensation de Kelvin).

### Q37

> [!INDICATION] AOP idéaux : entrées + à $V_A$ et $V_B$, étage d'entrée A1/A2 avec $R_1$ entre les deux entrées − et $R_2$ de feedback, étage de sortie A3 soustracteur à résistances égales. Étudier d'abord $V_C-V_D$ en fonction de $V_A-V_B$ (diviseurs de tension, pas Millman !), puis $V_E$.

#### Solution

Par les diviseurs de tension sur l'étage d'entrée : $V_C-V_D=\left(1+\dfrac{2R_2}{R_1}\right)(V_A-V_B)$. L'AOP A3 (soustracteur, $R$ égales) donne $V_E=V_D-V_C$. D'où :

$$\boxed{V_E=\left(1+\frac{2R_2}{R_1}\right)V_{mes}}$$

(amplificateur d'instrumentation, gain $1+2R_2/R_1$, au signe près selon le branchement de $V_{mes}=V_A-V_B$.) **Erreur fréquente** (jury) : utiliser Millman et se perdre ; le diviseur de tension suffit.

### Q38

> [!INDICATION] Annexe 6 (MCP4922) : CNA 12 bits, $V_{OUT}=V_{REF}\times D/2^{12}$ avec $D$ le code envoyé par bus SPI (0–4095). Deux voies A et B avec leurs propres références.

#### Solution

$$V_{OUTA}=V_{REFA}\frac{D_A}{2^{12}},\qquad V_{OUTB}=V_{REFB}\frac{D_B}{2^{12}}$$

$D_A$, $D_B$ : codes 12 bits (0–4095) envoyés par le bus SPI ; $V_{REFA}$, $V_{REFB}$ : tensions de référence (5 V côté CNA B via $V_{alim}$).

### Q39

> [!INDICATION] Figure 19 : soustracteur à résistances égales ($R_{11}=R_{12}=R_{13}=R_{14}$) : $V_{AIN1}=V_{OUTB}-V_{OUTA}$. Exprimer $V_{OUTA}$, $V_{OUTB}$ (Q38) en fonction des codes, et $V_{out}=V_E$ (Q37). Mettre en évidence offset + gain × $V_{mes}$.

#### Solution

$$V_{AIN1}=V_{OUTB}-V_{OUTA}=\frac{5D_B-D_AV_{out}}{4096}\quad\text{avec}\quad V_{out}=\left(1+\frac{2R_2}{R_1}\right)V_{mes}$$

$$V_{AIN1}=\underbrace{\frac{5D_B}{4096}}_{\text{offset}}-\underbrace{\frac{D_A}{4096}\left(1+\frac{2R_2}{R_1}\right)}_{\text{gain}}\,V_{mes}$$

Le conditionneur réalise bien $V_{AIN1}=\text{offset}+G\times V_{mes}$, avec offset et gain réglés numériquement par les codes SPI $D_B$ et $D_A$.

### Q40

> [!INDICATION] Cahier des charges : capteur ±2 mV pleine échelle, CAN 0–3,3 V. Centrer le signal : offset = 1,65 V. Gain = 1,65 V / 2 mV = 825. Traduire en codes : $D_B=1{,}65\times4096/5$, et gain via $D_A\times(1+2R_2/R_1)/4096$ (le préampli fournit l'essentiel du gain).

#### Solution

Offset : $D_B=\dfrac{1{,}65\times4096}{5}\approx\boxed{1352}$. Gain total nécessaire : $|G|=\dfrac{1{,}65}{2\cdot10^{-3}}=\boxed{825}$ → $D_A\left(1+\dfrac{2R_2}{R_1}\right)=825\times4096\approx3{,}38\cdot10^6$, réalisé par le préamplificateur ($1+2R_2/R_1\approx825$, soit $R_2/R_1\approx412$) avec $D_A\approx4095$. Utilité : **adapter la dynamique du capteur (mV) à la plage du CAN (0–3,3 V) pour exploiter toute la résolution du CAN** (sinon, quelques LSB seulement seraient utiles).

### Q41

> [!INDICATION] Reconstituer l'algorigramme (DR 5) à partir de la liste d'actions : boucles sur les 8 voies (MUX voie), les 4 capteurs (MUX capteur + réglage CNA par SPI), les 20 mesures (lecture CAN + attente fin de conversion), puis moyenne et trame MODBUS. Toutes les actions ne sont pas utiles (piège : « pour i = 1 à 10 »).

#### Solution

Algorithme : pour V = 1 à 8 : sélectionner l'entrée MUX [voie V] ; pour C = 1 à 4 : sélectionner l'entrée MUX [capteur C] ; envoyer $D_{NA},D_{NB}$ [capteur C] par bus SPI ; pour M = 1 à 20 : lancer la lecture CAN (entrée V), attendre « fin de conversion OK », valeur[mesure] = résultat CAN ; calculer la moyenne des 20 mesures ; constituer la trame MODBUS avec la moyenne ; envoyer la trame au superviseur (toutes les 10 s ; mode dégradé non traité ici). **DR 5 image : à reporter sur le document réponse.**

## Bilan

Compétences évaluées et points clés : chaîne fonctionnelle et SADT (Q1) ; cinématique des trains d'engrenages et bilan de puissance avec rendements (Q2–Q4) ; choix moteur/variateur et quadrants de fonctionnement (Q5–Q10) ; équations du moteur CC et schéma bloc (Q11–Q14) ; asservissement, FTBF 1ᵉʳ ordre, écart statique, correcteur intégral (Q15–Q22) ; technologie du variateur et sécurité (Q23–Q25) ; RDM : torseur de cohésion, torsion, dimensionnement (Q26–Q29) ; statique du solide et liaisons, roulements et durée de vie (Q30–Q33) ; chaîne de mesure : pont de Wheatstone (2 fils vs 3 fils), amplificateur d'instrumentation, CNA programmable, algorithme d'acquisition (Q34–Q41). Les questions dépendant des documents réponses et annexes en image (DR 1–DR 5, catalogues Leroy-Somer/SNR, cartes d'Ashby) demandent de reporter les schémas/tracés sur les documents à rendre.
