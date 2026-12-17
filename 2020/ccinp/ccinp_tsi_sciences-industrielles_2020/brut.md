# CCINP TSI — Sciences industrielles 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Cabine de soudage ergonomique (siège auto), 4 parties, 42 questions. **Partie I — Faire tourner le siège** : encastrement came/axe (clavette + ajustement serré), équilibrage statique (centre de gravité sur l'axe de rotation ; $M_A=-M_GX_G/X_A$, $Y_A=-M_GY_G/M_A$). **Partie II — Brider** : genouillère (fermeture géométrique, alignement D-E-F → piston sans effort vertical), distributeur **5/2 monostable**, transformateur T0508 (400→230 V), disjoncteur différentiel Q2 (16 A, courbe C, 30 mA), grafcet avec état « défaut de bridage ». **Partie III — Positionner en hauteur** : $\Delta\lambda_{max}=L\tan0{,}1°\approx1{,}7$ mm, dynamique (énergies cinétiques, $J_T$), MCC ($u_m=Ri+L\frac{di}{dt}+e$, $J_T\frac{d\Omega}{dt}=C_m-C_{mr}$, $H(p)=\frac{K'}{1+\tau_mp}$), codeur incrémental 2 voies (8 impulsions/tour pour 1 mm), asservissement de position ($G(p)=\frac{A_0}{p(1+\tau_mp)}$, marge de phase 45° → $C'A_0=\sqrt2/\tau_m$, erreur statique nulle), hacheur 4 quadrants (H1-H4 en MLI). **Partie IV — Sécurité** : PLr = **d** (S2-F2-P2, catégorie 3), relais de sécurité et barrière immatérielle conformes. Durée : 6 h.

---

# Partie I — Faire tourner le siège

### Q1

Coupe A-A / B-B (DR1) : encastrement par **clavette parallèle** + centrage sur diamètre d'axe avec vis de pression. *DR1 non reproduit en texte : solution décrite.*

### Q2

Ajustement **serré** (ex. H7/p6 ou H7/r6) entre came et axe, complété par la clavette pour la transmission du couple.

### Q3

Le centre de gravité de l'ensemble tournant doit se trouver **sur l'axe de rotation** (O, z⃗) pour annuler le moment du poids.

### Q4

Méthode barycentrique : $(M_G+M_A)X_{GT}=M_GX_G+M_AX_A$ et idem en Y. Pour $X_{GT}=0$ : $M_AX_A=-M_GX_G$ ; pour $Y_{GT}=0$ : $M_AY_A=-M_GY_G$.

### Q5

$M_A=-\frac{M_GX_G}{X_A}$ ; $Y_A=-\frac{M_GY_G}{M_A}$.

### Q6

$M_{GT}=M_G+M_A$ ; $X_{GT}=0$, $Y_{GT}=0$, $Z_{GT}=\frac{M_GZ_G+M_AZ_A}{M_{GT}}$.

# Partie II — Brider le siège et les fils

### Q7

Fermeture géométrique de la genouillère : $\overrightarrow{OC}+\overrightarrow{CD}+\overrightarrow{DE}+\overrightarrow{EF}+\overrightarrow{FO}=\vec 0$ (chaîne 0-3-2-1-0), d'où la loi entrée/sortie $\lambda=f(\beta)$.

### Q8

Projection sur $\vec x$ et $\vec y$ du repère R0 → deux équations scalaires.

### Q9

Relation du type $\lambda=a\cos\beta+b\sin\beta+\ldots$ (relation trigonométrique entre $\beta$ et $\lambda$).

### Q10

Si D, E, F alignés, la bielle DE est dans l'axe de l'effort transmis : l'action de 2 sur 1 est horizontale → aucune composante selon $\vec y$ sur le piston ① (bridage irréversible).

### Q11

Distributeur **5/2 monostable** (5 orifices, 2 positions, commande pneumatique, rappel par ressort).

### Q12

Schéma pneumatique DR2 : distributeur A alimente bride A1 + 2 brides A2 (montée/descente), distributeur B les 2 brides B1. *DR2 non reproduit en texte : câblage décrit.*

### Q13

T0508 abaisse la tension du réseau 400 V triphasé vers 230 V (ou 24 V via autre secondaire) pour alimenter les récepteurs monophasés/commande. Autres solutions : alimentation directe 400 V avec récepteurs adaptés, autotransformateur, alimentation à découpage.

### Q14

$S=1{,}2\times\sum\frac{P_i}{\cos\varphi_i}$ (marge +20 %) — bilan des récepteurs de l'annexe 2. *Annexe 2 (schéma) non extraite en texte : méthode donnée.*

### Q15

Q2 = **disjoncteur différentiel** : 16 A = calibre, courbe C = type de déclenchement magnétique, 30 mA = sensibilité différentielle (protection des personnes contre les contacts indirects). Symboles : protection magnétothermique + tore différentiel.

### Q16

Chronogrammes DR3 selon le grafcet de l'annexe 3. *DR3 non reproduit : séquence décrite.*

### Q17

Ajout sur le DR6 de l'état « défaut de bridage » (si bridage A, B ou C non validé), transition vers « remise à l'état initial » sur DCY.

# Partie III — Positionner en hauteur

### Q18

$\Delta\lambda_{max}=L\tan(0{,}1°)=1000\times1{,}745\cdot10^{-3}\approx1{,}7$ mm.

### Q19

$T(7/R_0)=\frac12m_7\dot\lambda^2$ ; $T(6/R_0)=\frac12m_6\dot\lambda^2$ ; $T(5/R_0)=\frac12J_5\omega_5^2$ avec $\omega_5=\frac{2\pi}{k_t}\dot\lambda$ (vis de pas $k_t$).

### Q20

$J_T=J_5+(m_6+m_7)\left(\frac{k_t}{2\pi}\right)^2$ ramené à l'axe de la vis ; sur l'axe moteur, multiplier par $k_r^2$ et ajouter $J_m+J_r$.

### Q21

Puissances extérieures : $C_r\omega_r$ (moteur via réducteur) et $-Mg\dot\lambda$ (poids) ; puissances intérieures nulles (liaisons parfaites).

### Q22

Théorème de l'énergie cinétique : $J_T\ddot\lambda=C_r\frac{2\pi k_r}{k_t}-Mg$ → relation entre $C_r$ et $\ddot\lambda$.

### Q23

Schéma de l'induit MCC : um aux bornes de R et L en série, f.c.é.m. e(t), courant im(t).

### Q24

$u_m=Ri+L\frac{di}{dt}+e$ ; en Laplace : $U_M(p)=(R+Lp)I_M(p)+E(p)$.

### Q25

$J_T\frac{d\Omega_m}{dt}=C_m-C_{mr}$ ; en Laplace : $C_M(p)-C_{MR}(p)=J_Tp\,\Omega_M(p)$.

### Q26

$x_1(t)=u_m(t)-e(t)$ (tension aux bornes de l'induit R-L, en V) ; $x_2(t)=i_m(t)$ (courant induit, en A).

### Q27

$H_1(p)=\frac{I_M}{X_1}=\frac{1}{R+Lp}$ ; $H_2(p)=\frac{\Omega_M}{X_2}=\frac{K}{J_Tp}$.

### Q28

Avec $L\approx0$ et $C_{mr}\approx0$ : $U_M=RI_M+K\Omega_M$ et $J_Tp\,\Omega_M=KI_M$. En éliminant $I_M$ : $H(p)=\frac{\Omega_M}{U_M}=\frac{K}{RJ_Tp+K^2}=\frac{K'}{1+\tau_mp}$ avec $K'=\frac1K$ et $\tau_m=\frac{RJ_T}{K^2}$.

### Q29

Codeur incrémental à 2 voies en quadrature : deux signaux carrés déphasés de 90° (A et B) ; le sens de rotation se déduit du déphasage, la résolution est multipliée par 4 (fronts montants/descendants des 2 voies).

### Q30

Déplacement de la tige par tour moteur : $k_t\times k_r=12{,}7\times\frac13{,}5=3{,}63$ mm/tr. Pour 1 mm de précision avec quadrature (×4) : il faut au moins $N$ impulsions/tour tel que $\frac{3{,}63}{4N}\le1$ mm → $N\ge0{,}91$ ; on prend **8 impulsions/tour** (standard), soit 32 fronts/tr → 0,11 mm/front < 1 mm ✓.

### Q31

Composant 1 = **compteur** (donne N, nombre d'impulsions) ; Composant 2 = **CNA** (convertisseur numérique-analogique) donnant $V_c$ image de $\theta_m$.

### Q32

$B'=B\times k_r\times k_t$... (gain de retour ramené en position linéaire D) : $B'=\frac{B}{k_rk_t}$ selon la chaîne ; le schéma équivalent à retour unitaire s'obtient en divisant la chaîne directe par B'.

### Q33

$G(p)=\frac{CAB'K'}{p(1+\tau_mp)}=\frac{A_0}{p(1+\tau_mp)}$ avec $A_0=CAB'K'$ (A = gain variateur, B' = gain retour, K' = gain moteur).

### Q34

Bode de $C'G$ : pente −20 dB/déc puis −40 dB/déc (intégrateur + 1ᵉʳ ordre). Marge de phase 45° → phase à $\omega_c$ = −135° → $\arctan(\omega_c\tau_m)=45°$ → $\omega_c=1/\tau_m$ ; $|C'G(j\omega_c)|=1$ → $C'A_0=\omega_c\sqrt2=\frac{\sqrt2}{\tau_m}$.

### Q35

Depuis le DR4 (réponse indicielle) : $\tau_m$ = temps de réponse à 63 %, $A_0$ = gain statique de la boucle ; $C=\frac{\sqrt2}{A_0\tau_m}$.

### Q36

Système de type 1 (intégrateur dans G) → **erreur statique nulle** pour un échelon de position : $\varepsilon=\lim\frac{D_c}{1+G}=0$. La précision (< 1 mm) est respectée avec un codeur 8 pts/tour (0,11 mm/front).

### Q37

Chaîne irréversible (vis-écrou) mais mouvement dans les deux sens (montée/descente) → quadrants **1 et 3** (couple et vitesse de même signe dans les deux sens) ; convertisseur = **hacheur 4 quadrants** (pont en H).

### Q38

Pont en H : pour Um > 0 et montée, fermer H1 et H4 (ou hacher H1/H4 en MLI), ouvrir H2/H3 ; inversion par H2/H3. Interrupteurs : **IGBT** (ou MOSFET) commandés en MLI.

# Partie IV — Garantir la sécurité

### Q39

Norme ISO 13849-1 : S2 (lésion grave/sérieuse), F2 (exposition fréquente), P2 (impossible d'éviter) → **PLr = d** (catégorie 3). *Sélection sur DR4/annexe 4.*

### Q40

Chronogrammes DR7 (relais K1, K2, KMVA, KMVB) : pas de défaut → arrêt pris en compte, réarmement possible après acquittement ; AU collé → défaut détecté, pas de réarmement ; K1 collé → défaut non détecté (simple canal) selon le câblage. *DR7 non reproduit : logique décrite.*

### Q41

Barrière immatérielle : OSSD1/OSSD2 à 1 si faisceau OK → K'1/K'2 alimentés ; occultation → OSSD=0 → arrêt des mouvements dangereux. La cabine n'est plus commandable tant que le faisceau est coupé.

### Q42

Oui : relais de sécurité + barrière immatérielle en redondance (2 canaux) atteignent la catégorie 3 / PL d → conforme au PLr = d.

---

## Bilan

- Partie I : encastrement clavette + ajustement serré ; équilibrage : G sur l'axe, $M_A=-M_GX_G/X_A$, $Y_A=-M_GY_G/M_A$, $M_{GT}=M_G+M_A$.
- Partie II : genouillère (alignement D-E-F), distributeur 5/2 monostable, transfo 400→230 V, disjoncteur diff 16 A C 30 mA, grafcet + état défaut.
- Partie III : $\Delta\lambda_{max}=L\tan0{,}1°\approx1{,}7$ mm ; $J_T=J_5+(m_6+m_7)(k_t/2\pi)^2$ ; MCC : $u_m=Ri+L\frac{di}{dt}+e$, $J_T\dot\Omega=C_m-C_{mr}$, $H(p)=\frac{K'}{1+\tau_mp}$ ; codeur 8 pts/tour (0,11 mm) ; $G(p)=\frac{A_0}{p(1+\tau_mp)}$, $C'A_0=\sqrt2/\tau_m$ pour 45° ; erreur statique nulle (type 1) ; hacheur 4 quadrants.
- Partie IV : PLr = d (S2-F2-P2) ; catégorie 3 ; relais sécurité + barrière immatérielle conformes.
- Pièges : alignement D-E-F (Q10) ; 30 mA = protection des personnes (Q15) ; quadrature ×4 (Q29) ; type 1 → erreur nulle (Q36) ; quadrants 1 et 3 (Q37). Q1, Q12, Q16, Q17, Q40, Q41 = DR non reproduits (méthodes décrites).
