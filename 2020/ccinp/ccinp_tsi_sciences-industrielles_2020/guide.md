# CCINP TSI — Sciences industrielles 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Cabine de soudage ergonomique (assemblage de sièges auto), 4 parties, 42 questions. **Partie I — Faire tourner le siège** : liaison encastrement came/axe (clavette + ajustement serré), équilibrage statique de l'ensemble tournant (centre de gravité ramené sur l'axe de rotation). **Partie II — Brider** : genouillère (loi entrée/sortie, alignement D-E-F pour l'irréversibilité), distributeur 5/2 monostable, dimensionnement du transformateur, disjoncteur différentiel, grafcet de commande avec état « défaut de bridage ». **Partie III — Positionner en hauteur** : horizontalité ($\Delta\lambda_{max}=L\tan0{,}1°\approx1{,}7$ mm), dynamique du système de levage, modélisation du MCC ($H(p)=\frac{1/K}{1+\tau_mp}$), codeur incrémental (8 impulsions/tour pour 1 mm), asservissement de position (marge de phase 45°), hacheur 4 quadrants. **Partie IV — Sécurité** : PLr selon ISO 13849-1 (S2-F2-P2 → PL d, catégorie 3), relais de sécurité, barrière immatérielle. Durée : 6 h.

---

# Partie I — Faire tourner le siège

## I.1 — Indexage

### Q1

> [!INDICATION]
> Coupes A-A et B-B du DR1 : clavette + centrage + vis.

#### Solution

Encastrement par **clavette parallèle** (transmission du couple) + centrage cylindrique + vis de pression. *DR1 non reproduit en texte.*

### Q2

> [!INDICATION]
> Tolérance de serrage.

#### Solution

Ajustement **serré** type H7/p6 (ou H7/r6).

## I.2 — Équilibrage

### Q3

> [!INDICATION]
> Moment du poids nul.

#### Solution

Le centre de gravité doit être **sur l'axe de rotation** (O, z⃗).

### Q4

> [!INDICATION]
> Barycentre de G et A.

#### Solution

$(M_G+M_A)X_{GT}=M_GX_G+M_AX_A=0$ et idem en Y.

### Q5

> [!INDICATION]
> Isoler $M_A$ puis $Y_A$.

#### Solution

$M_A=-\frac{M_GX_G}{X_A}$ ; $Y_A=-\frac{M_GY_G}{M_A}$.

### Q6

> [!INDICATION]
> Masse totale et barycentre.

#### Solution

$M_{GT}=M_G+M_A$ ; $X_{GT}=Y_{GT}=0$, $Z_{GT}=\frac{M_GZ_G+M_AZ_A}{M_{GT}}$.

# Partie II — Brider le siège et les fils

## II.1 — Genouillère

### Q7

> [!INDICATION]
> Chaîne de solides 0-3-2-1-0.

#### Solution

$\overrightarrow{OC}+\overrightarrow{CD}+\overrightarrow{DE}+\overrightarrow{EF}=\overrightarrow{OF}$ (fermeture), d'où $\lambda=f(\beta)$.

### Q8

> [!INDICATION]
> Projeter sur $\vec x$, $\vec y$.

#### Solution

Deux équations scalaires en $\cos\beta$, $\sin\beta$, $\lambda$.

### Q9

> [!INDICATION]
> Éliminer l'angle intermédiaire.

#### Solution

Relation $\beta=f(\lambda)$ (équation du 2nd degré en cosinus).

### Q10

> [!INDICATION]
> PFS sur la bielle 2.

#### Solution

D, E, F alignés → l'action de 2 sur 1 est selon DE (horizontal) → pas de composante verticale sur le piston : bridage irréversible.

## II.2 — Pneumatique

### Q11

> [!INDICATION]
> 5 orifices, 2 positions, 1 commande + rappel.

#### Solution

Distributeur **5/2 monostable** à commande pneumatique et rappel ressort.

### Q12

> [!INDICATION]
> DR2 : distributeur A → brides A1, A2 ; distributeur B → brides B1.

#### Solution

Câblage décrit (vérins simple effet, échappements). *DR2 non reproduit.*

## II.3 — Électrique

### Q13

> [!INDICATION]
> Réseau 400 V tri, récepteurs en 230 V / 24 V.

#### Solution

Abaisser la tension (400 V → 230 V) et séparer les circuits ; alternatives : récepteurs en 400 V, autotransformateur, alim à découpage.

### Q14

> [!INDICATION]
> Bilan des puissances + 20 %.

#### Solution

$S=1{,}2\sum\frac{P_i}{\cos\varphi_i}$ (VA). *Annexe 2 image : méthode.*

### Q15

> [!INDICATION]
> Symbole différentiel + calibre.

#### Solution

**Disjoncteur différentiel** 16 A courbe C 30 mA : protection magnétothermique (surcharge/court-circuit) + différentielle 30 mA (protection des personnes).

## II.4 — Partie commande

### Q16

> [!INDICATION]
> Lire le grafcet annexe 3.

#### Solution

Chronogrammes selon les étapes du grafcet. *DR3 non reproduit.*

### Q17

> [!INDICATION]
> Nouvel état + transitions sur DCY.

#### Solution

État « défaut de bridage » si A, B ou C non validé → « remise à l'état initial » sur DCY.

# Partie III — Positionner en hauteur

### Q18

> [!INDICATION]
> $\tan\alpha\approx\alpha$ ; $\Delta\lambda=L\tan\alpha$.

#### Solution

$\Delta\lambda_{max}=1000\tan0{,}1°\approx1{,}7$ mm.

### Q19

> [!INDICATION]
> TEC de chaque solide.

#### Solution

$T_7=\frac12m_7\dot\lambda^2$, $T_6=\frac12m_6\dot\lambda^2$, $T_5=\frac12J_5\omega_5^2$ avec $\omega_5=\frac{2\pi}{k_t}\dot\lambda$.

### Q20

> [!INDICATION]
> $T=\frac12J_T\omega_5^2$.

#### Solution

$J_T=J_5+(m_6+m_7)\left(\frac{k_t}{2\pi}\right)^2$ (axe vis) ; axe moteur : $\times k_r^2$ + $J_m+J_r$.

### Q21

> [!INDICATION]
> Puissance des efforts extérieurs.

#### Solution

$\mathcal P_{ext}=C_r\omega_r-Mg\dot\lambda$ ; $\mathcal P_{int}=0$ (liaisons parfaites).

### Q22

> [!INDICATION]
> TEC.

#### Solution

$J_T\ddot\lambda=C_r\frac{2\pi k_r}{k_t}-Mg$.

### Q23

> [!INDICATION]
> Schéma classique de l'induit.

#### Solution

Schéma : um — R — L — e, courant im.

### Q24

> [!INDICATION]
> Loi des mailles.

#### Solution

$u_m=Ri+L\frac{di}{dt}+e$ ; $U_M=(R+Lp)I_M+E$.

### Q25

> [!INDICATION]
> TMD.

#### Solution

$J_T\dot\Omega_m=C_m-C_{mr}$ ; $C_M-C_{MR}=J_Tp\Omega_M$.

### Q26

> [!INDICATION]
> Lire le schéma bloc figure 21.

#### Solution

$x_1=u_m-e$ (V), $x_2=i_m$ (A).

### Q27

> [!INDICATION]
> $H_1=I_M/X_1$, $H_2=\Omega_M/X_2$.

#### Solution

$H_1(p)=\frac{1}{R+Lp}$ ; $H_2(p)=\frac{K}{J_Tp}$.

### Q28

> [!INDICATION]
> $L\approx0$, $C_{mr}\approx0$ ; éliminer $I_M$.

#### Solution

$H(p)=\frac{\Omega_M}{U_M}=\frac{1/K}{1+\tau_mp}$, $\tau_m=\frac{RJ_T}{K^2}$.

### Q29

> [!INDICATION]
> Deux voies déphasées de 90°.

#### Solution

Signaux carrés A et B en quadrature ; sens de rotation par le déphasage ; résolution ×4.

### Q30

> [!INDICATION]
> Déplacement/tour moteur = $k_tk_r$ ; quadrature ×4.

#### Solution

$k_tk_r=12{,}7/3{,}5=3{,}63$ mm/tr ; $\frac{3{,}63}{4N}\le1$ → $N=8$ impulsions/tour (0,11 mm/front).

### Q31

> [!INDICATION]
> Chaîne codeur → Vc.

#### Solution

Composant 1 = **compteur** (N), Composant 2 = **CNA** (Vc image de θm).

### Q32

> [!INDICATION]
> Retour unitaire en D [mm].

#### Solution

$B'=\frac{B}{k_rk_t}$ (selon la chaîne directe) ; schéma à retour unitaire.

### Q33

> [!INDICATION]
> FTBO = C·A·H(p)·B'/p.

#### Solution

$G(p)=\frac{CAB'K'}{p(1+\tau_mp)}=\frac{A_0}{p(1+\tau_mp)}$, $A_0=CAB'K'$.

### Q34

> [!INDICATION]
> Bode : −20 puis −40 dB/déc ; marge 45°.

#### Solution

Phase à $\omega_c$ : $-90°-\arctan(\omega_c\tau_m)=-135°$ → $\omega_c=1/\tau_m$ ; $|C'G(j\omega_c)|=1$ → $C'A_0=\frac{\sqrt2}{\tau_m}$.

### Q35

> [!INDICATION]
> Réponse indicielle DR4 : τm à 63 %, A0 gain.

#### Solution

$C=\frac{\sqrt2}{A_0\tau_m}$. *DR4 image.*

### Q36

> [!INDICATION]
> Type 1 → erreur statique nulle.

#### Solution

$\varepsilon=\lim_{p\to0}p\frac{D_c/p}{1+G}=0$ ; précision < 1 mm OK avec 8 pts/tour.

### Q37

> [!INDICATION]
> Montée et descente, chaîne irréversible.

#### Solution

Quadrants **1 et 3** ; convertisseur = **hacheur 4 quadrants** (pont en H).

### Q38

> [!INDICATION]
> Pont en H, MLI.

#### Solution

Um>0 : H1 et H4 fermés (hachés en MLI), H2/H3 ouverts ; inversion par H2/H3. Interrupteurs : IGBT/MOSFET.

# Partie IV — Sécurité

### Q39

> [!INDICATION]
> ISO 13849-1 : S, F, P.

#### Solution

S2 (grave), F2 (fréquent), P2 (inévitable) → **PLr = d** (catégorie 3).

### Q40

> [!INDICATION]
> Logique du relais de sécurité (2 canaux K1/K2).

#### Solution

Pas de défaut : arrêt pris en compte + réarmement possible ; AU collé ou K1 collé : défaut détecté/non selon redondance. *DR7 non reproduit.*

### Q41

> [!INDICATION]
> OSSD1/OSSD2, relais K'1/K'2.

#### Solution

Faisceau coupé → OSSD=0 → K'1/K'2 ouverts → mouvements dangereux arrêtés ; cabine non commandable tant que la zone est occultée.

### Q42

> [!INDICATION]
> PL atteint vs PLr.

#### Solution

Oui : redondance 2 canaux (relais sécurité + barrière) → catégorie 3 = PL d ≥ PLr.

---

## Compléments de calcul détaillés

- Q4–Q6 : avec $X_{GT}=Y_{GT}=0$ : $M_A=-M_GX_G/X_A$ et $Y_A=-M_GY_G/M_A$ ; $M_{GT}=M_G+M_A$, $Z_{GT}=(M_GZ_G+M_AZ_A)/M_{GT}$.
- Q18 : $\Delta\lambda_{max}=1000\times\tan(0{,}1°)=1000\times1{,}745\cdot10^{-3}=1{,}75$ mm ≈ 1,7 mm.
- Q20 : $J_T=J_5+(m_6+m_7)(k_t/2\pi)^2$ sur l'axe vis ; sur l'axe moteur : $J_{T,mot}=k_r^2J_T+J_r+J_m$.
- Q22 : $J_T\ddot\lambda=C_r\frac{2\pi k_r}{k_t}-Mg$ (poids de la charge M = berceau+siège+fils).
- Q28 : $U_M=RI_M+K\Omega_M$, $J_Tp\Omega_M=KI_M$ → $H(p)=\frac{\Omega_M}{U_M}=\frac{1/K}{1+(RJ_T/K^2)p}$.
- Q30 : résolution = $k_tk_r/(4N)$ mm/front ; avec N=8 : $3{,}63/32=0{,}113$ mm < 1 mm ✓.
- Q34 : pour marge de phase 45° : $\omega_c\tau_m=1$ et $C'A_0=\sqrt2\,\omega_c=\sqrt2/\tau_m$.
- Q36 : $G$ contient un intégrateur (1/p) → type 1 → erreur statique nulle en position.
- Q39 : S2-F2-P2 → PLr = d (catégorie 3 selon ISO 13849-1).

---

## Bilan

- Partie I : clavette + ajustement serré H7/p6 ; équilibrage : G sur l'axe, $M_A=-M_GX_G/X_A$, $Y_A=-M_GY_G/M_A$.
- Partie II : genouillère (loi $\lambda(\beta)$, alignement D-E-F), distributeur 5/2 monostable, transfo 400→230 V, disjoncteur diff 16 A C 30 mA, grafcet + défaut de bridage.
- Partie III : $\Delta\lambda_{max}\approx1{,}7$ mm ; $J_T=J_5+(m_6+m_7)(k_t/2\pi)^2$ ; MCC : $u_m=Ri+L\frac{di}{dt}+e$, $J_T\dot\Omega=C_m-C_{mr}$, $H(p)=\frac{1/K}{1+\tau_mp}$ ; codeur 8 pts/tour ; $G(p)=\frac{A_0}{p(1+\tau_mp)}$, $C'A_0=\sqrt2/\tau_m$ ; $\varepsilon=0$ (type 1) ; hacheur 4 quadrants, quadrants 1 et 3.
- Partie IV : PLr = d (S2-F2-P2, catégorie 3) ; relais sécurité + barrière immatérielle conformes.
- Pièges : alignement D-E-F (Q10) ; 30 mA = personnes (Q15) ; quadrature ×4 (Q29) ; type 1 → ε=0 (Q36) ; quadrants 1 et 3 (Q37). Q1, Q12, Q14, Q16, Q17, Q35, Q40, Q41 dépendent de DR/annexes images (méthodes données).

---

## Rappels de cours utiles pour ce sujet

### Liaisons et encastrement (Partie I)

Un encastrement se réalise classiquement par **centrage long + appui plan + serrage** ; le couple est transmis par clavette (ou cannelures). L'ajustement serré (ex. H7/p6) assure le centrage sans jeu tout en permettant le montage à la presse. En l'absence de clavette, le couple ne passe que par adhérence : insuffisant ici.

### Lois entrée-sortie et irréversibilité (Partie II.1)

Pour une chaîne de solides en boucle, on écrit la fermeture géométrique puis on projette. L'alignement de trois points d'une bielle (D, E, F) garantit que l'effort transmis est colinéaire à l'axe du piston : le système est alors **irréversible** (un effort sur le piston ne fait pas tourner la came). C'est le principe de la genouillère de serrage.

### Distributeurs pneumatiques (Partie II.2)

Un distributeur 5/2 possède 5 orifices (pression P, échappements R/S, sorties A/B) et 2 positions. La version monostable revient en position de repos par ressort dès que la commande cesse : au repos, les vérins sont alimentés (bridage maintenu) ou à l'échappement selon le câblage normalement ouvert/fermé.

### Transformateur et protection (Partie II.3)

Un transformateur abaisse la tension mais **ne sépare pas** galvaniquement si simple ; pour la protection des personnes, c'est le **disjoncteur différentiel 30 mA** qui assure la détection des fuites de courant vers la terre (défaut d'isolement), tandis que le magnétique thermique (courbe C) protège contre les surcharges et courts-circuits. Le calibre 16 A correspond au courant nominal de la ligne de prises.

### Grafcet de sécurité (Partie II.4)

Un grafcet de commande intègre les sécurités en parallèle des étapes normales : si un capteur de bridage (A, B ou C) n'est pas validé à la fin du cycle, on bascule vers un état « défaut » qui interdit tout redémarrage tant que DCY (défaut de cycle) n'a pas été acquitté.

### Horizontalité et géométrie (Partie III)

Pour une table de longueur L inclinée d'un angle α, l'écart vertical maximal entre les deux extrémités vaut Δλ = L·tan α ≈ L·α (rad). Avec α = 0,1° = 1,745·10⁻³ rad et L = 1 m : Δλ ≈ 1,7 mm.

### Équivalent cinétique (Partie III)

Le théorème de l'énergie cinétique s'applique à l'ensemble des solides en mouvement. Ramener toutes les énergies cinétiques sur l'axe de la vis (rotation ω₅) donne J_T = J₅ + (m₆+m₇)(k_t/2π)². Sur l'axe moteur, on multiplie par le carré du rapport de réduction k_r et on ajoute J_r + J_m.

### Machine à courant continu (Partie III)

Équations : u_m = Ri + L di/dt + e ; e = K·Ω_m ; C_m = K·i ; C_m − C_mr = J_T dΩ/dt. En négligeant L et C_mr : H(p) = Ω_m/U_m = (1/K)/(1 + τ_m p) avec τ_m = R·J_T/K². C'est un **premier ordre** de gain statique 1/K et de constante de temps τ_m.

### Codeur incrémental (Partie III)

Deux voies A et B en quadrature de phase (90°) permettent de connaître le sens de rotation et de multiplier la résolution par 4 (fronts montants/descendants des deux voies). La résolution linéaire par front vaut k_t·k_r/(4N) ; avec N = 8 impulsions/tour et k_t·k_r = 3,63 mm/tr : 0,11 mm < 1 mm requis.

### Asservissement de position (Partie III)

La FTBO d'un asservissement de position avec un MCC modélisé au premier ordre comporte un intégrateur (le moteur intègre la vitesse en position via le rapport k_r·k_t) : G(p) = A₀/(p(1+τ_m p)). La marge de phase de 45° impose ω_c·τ_m = 1 (car la phase vaut −90° − arctan(ω_c τ_m) = −135°), d'où le réglage du correcteur proportionnel C : C·A₀ = √2/τ_m. Le système étant de type 1, l'erreur statique de position est nulle.

### Hacheur quatre quadrants (Partie III)

Pour monter et descendre (quadrants 1 et 3 du plan (C, Ω)), il faut un convertisseur réversible en courant et en tension : le **hacheur 4 quadrants** (pont en H) avec modulation de largeur d'impulsion (MLI). Les interrupteurs sont des transistors (MOSFET/IGBT) commandés deux à deux en diagonale.

### Sécurité fonctionnelle ISO 13849-1 (Partie IV)

Le niveau de performance requis PLr se détermine par les trois paramètres S (gravité de la lésion : S2 = grave), F (fréquence d'exposition : F2 = fréquent) et P (possibilité d'éviter le danger : P2 = inévitable) : S2-F2-P2 conduit à **PLr = d**. La catégorie 3 (architecture à deux canaux avec surveillance) permet d'atteindre PL d. Un relais de sécurité à contacts guidés (redondance K1/K2 avec autocontrôle) et une barrière immatérielle (OSSD) assurent ce niveau.

---

## Erreurs fréquentes à éviter

- Confondre calibre du disjoncteur (16 A, protection des câbles) et sensibilité différentielle (30 mA, protection des personnes).
- Oublier le facteur 4 de la quadrature du codeur dans le calcul de résolution.
- Oublier que le MCC est de type 1 en position (intégrateur) : l'erreur statique est nulle, inutile de corriger par un intégrateur supplémentaire.
- Inverser les quadrants du hacheur : la montée et la descente correspondent aux quadrants 1 et 3 (C et Ω de même signe), pas 2 et 4 (freinage).
- Dans l'équilibrage, oublier que la masse ajoutée A doit satisfaire deux équations (X et Y) : on détermine d'abord M_A par la condition sur X, puis Y_A par celle sur Y.
