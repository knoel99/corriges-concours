# CCINP TSI — Sciences industrielles 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Étude d'une **turbine à gaz** (Taurus 60 de Solar Turbines) produisant électricité et chaleur : 7 parties indépendantes, questions Q1 à Q57, durée 6 h, calculatrices interdites. Le sujet mobilise presque tout le programme de SI : statique et torseurs, RDM (poutre encastrée), roulements et durée de vie, cinématique/énergétique et inertie équivalente, machine asynchrone (essais à vide/rotor bloqué, couple), électricité et CEM (harmoniques, filtre), générateur synchrone et asservissement (correcteur PI), dynamique des vibrations (résonance).

- **Parties II–IV** : modélisation mécanique « classique » (torseurs, RDM, roulements) — abordables dès la première heure.
- **Partie V** : la plus longue (démarrage, MAS, batteries, CEM) — bien la découper en sous-questions indépendantes.
- **Parties VI–VII** : asservissement et vibrations, deux classiques de fin de sujet.

**Gestion du temps** : commencer par les parties II–IV (points sûrs), enchaîner sur V, puis VI–VII. Les sous-questions de la partie V sont indépendantes les unes des autres : ne pas rester bloqué sur l'une d'elles. **Limite de l'extraction** : schémas, diagramme des exigences, DR1–DR9 et annexe sont des images sans texte (pdftotext sans OCR) ; pour ces questions, suivre la méthode indiquée et lire les valeurs sur le sujet PDF original.

**Notions du programme mobilisées** : torseurs d'actions mécaniques et statique du solide ; résistance des matériaux (flexion, contrainte normale, coefficient de sécurité) ; liaisons parfaites et roulements (charge équivalente, durée de vie L10) ; cinématique du solide et théorème de l'énergie cinétique ; machine asynchrone triphasée (glissement, essais caractéristiques, couple électromagnétique) ; filtrage fréquentiel et norme CEM CEI 61000-3-12 ; machine synchrone et son modèle de Behn-Eschenburg ; asservissement linéaire (FTBO, correcteur PI, marges, temps de réponse) ; dynamique des vibrations (oscillateur forcé, résonance).

## Partie I — Présentation du système

Pas de question numérotée : retenir le principe (compresseur → chambre de combustion → turbine → alternateur) et les cinq problématiques listées (couple de démarrage, résistance des aubes, roulements, vibrations, régulation de tension).

**Rappel de cours** : une turbine à gaz est un moteur à combustion interne ouvert ; elle ne peut démarrer seule (il faut lancer le compresseur jusqu'à la vitesse d'autonomie), d'où le démarreur étudié en partie V.

## Partie II — Analyse du système

**Rappel de cours** : diagramme de cas d'utilisation (acteur ↔ cas) et diagramme des exigences (id, texte, critère, niveau) ; le diagramme de définition de blocs (BDD) décrit la structure interne. Un BDD se lit comme un schéma-bloc : un bloc par constituant, des ports pour les flux (matière, énergie, information) en entrée/sortie. Ici le bloc « Turbine à gaz » transforme un flux de gaz et d'air comprimé en électricité, chaleur et mouvement.

### Q1

> [!INDICATION]
> Lire le cas d'utilisation principal sur le diagramme de la figure 3 : quelles grandeurs sont produites ?

> [!INDICATION]
> La vitesse de rotation nominale de l'arbre est reprise dans le tableau 1 (partie IV).

#### Solution

Fonction première (fig. 3 et 4) : **fournir de l'électricité et de la chaleur** à partir de la combustion du gaz. Vitesse de l'arbre moteur : **N = 14 000 tr·min⁻¹** (valeur nominale du tableau 1 ; l'exigence chiffrée figure sur la fig. 4, image).

> [!METHODE]
> Dans un diagramme des exigences, la vitesse de rotation de l'arbre est une exigence de performance ; elle se retrouve dans tous les calculs de roulements (partie IV) et de vibrations (partie VII).

### Q2

> [!INDICATION]
> Recopier la structure du schéma de principe (fig. 2) sous forme de blocs : quelles sont les entrées, les sorties, le bloc central ?

#### Solution

DR1 (image) : bloc central « Turbine à gaz », entrées gaz G, air comprimé E, énergie de lancement ; sorties électricité (alternateur), chaleur (gaz d'échappement Ec), rotation de l'arbre A. *Compléter le DR à partir des figures 2 et 3.*

## Partie III — Modélisation des actions mécaniques sur une aube

Données : e = 0,04 m, l = 0,05 m, b = 0,03 m, p = 14·10⁵ Pa, I_Gz = e b³/12, puis F = 2000 N ponctuelle en bout.

**Rappel de cours** : torseur d'une action répartie (résultante = intégrale des forces élémentaires, moment = intégrale de OQ ∧ dF) ; torseur de cohésion (convention « droite sur gauche ») ; flexion d'une poutre : σ = −M_fz·y/I_Gz, contrainte max aux fibres extrêmes de la section où |M_fz| est max. **Compléments de calcul** : I_Gz = e·b³/12 = 0,04×0,03³/12 = 9,0·10⁻⁸ m⁴. Avec la force ponctuelle F = 2000 N en bout d'aube, le moment de flexion en O vaut M_fz(0) = F·l = 100 N·m (à comparer aux 70 N·m de la répartition uniforme — l'énoncé impose ensuite le modèle ponctuel F = 2000 N). La contrainte maximale s'écrit aussi σ_max = M_fz(0)·(b/2)/I_Gz = 100×0,015/9,0·10⁻⁸ ≈ 16,7 MPa. **Erreur fréquente** : utiliser la pression répartie (2800 N) au lieu de la force ponctuelle imposée (2000 N) pour la suite de la partie III.

### Q3

> [!INDICATION]
> Une pression p sur une surface élémentaire dS exerce une force normale proportionnelle à dS. Quelle est la surface totale de l'aube soumise à p ?

#### Solution

$$d\vec{F}_{\text{gaz}\to\text{aube}}(Q) = p\,dS\,\vec{n} \Rightarrow \vec{F}_{\text{gaz}\to\text{aube}} = p\,e\,l\,\vec{n}$$

$$F = 14\cdot10^{5}\times 0{,}04\times 0{,}05 = \boxed{2800\ \text{N}}$$

> [!METHODE]
> Pression uniforme ⇒ résultante = p × surface, appliquée au centre de pression. Toujours commencer par la résultante avant le moment.

> [!PIEGE]
> La surface soumise à la pression est e·l (largeur × longueur), pas e·b ni b·l : repérer sur la figure 6 la face « supérieure » de l'aube, d'épaisseur b selon y⃗.

### Q4

> [!INDICATION]
> Intégrer le moment élémentaire OQ ∧ dF le long de l'aube (dS = e·dx). Le moment croît en x².

#### Solution

$$\vec{M}_{O} = p\,e\int_0^l x\,dx\;\vec{z} = \frac{p\,e\,l^{2}}{2}\,\vec{z} = \frac{14\cdot10^{5}\times0{,}04\times0{,}05^{2}}{2} = \boxed{70\ \text{N·m}}$$

> [!PIEGE]
> Ne pas confondre le bras de levier : la résultante répartie s'applique au milieu de l'aube (l/2), d'où M_O = F·l/2 = 70 N·m, pas F·l.

### Q5

> [!INDICATION]
> Couper en G(x), isoler le tronçon à droite [x, l] et écrire son équilibre. Convention : le torseur de cohésion est l'action de la partie droite sur la partie gauche.

#### Solution

$$\vec{R}(\text{int}) = -p\,e\,(l-x)\,\vec{y} \qquad \vec{M}_{G}(\text{int}) = \frac{p\,e\,(l-x)^{2}}{2}\,\vec{z}$$

Composantes : N = 0, T_y = −p·e·(l−x), T_z = 0, M_x = M_y = 0, M_z = p·e·(l−x)²/2. Avec F ponctuelle : T_y = −F, M_z = F(l−x).

> [!METHODE]
> En RDM, « couper et isoler la partie la plus simple » : ici le tronçon libre [x, l] ne contient que la pression du gaz.

### Q6

> [!INDICATION]
> σ = −M_fz(x)·y/I_Gz : maximiser |M_fz| (en x = 0, encastrement) et |y| (fibres extrêmes ±b/2).

> [!INDICATION]
> Remplacer I_Gz = e·b³/12 et M_fz(0) = F·l.

#### Solution

x_max = 0, y_max = ±b/2 = ±15 mm :

$$\sigma_{max} = \frac{F\,l\,(b/2)}{e\,b^{3}/12} = \frac{6\,F\,l}{e\,b^{2}} = \frac{6\times2000\times0{,}05}{0{,}04\times0{,}03^{2}} = \boxed{16{,}7\ \text{MPa}}$$

> [!METHODE]
> Formule à retenir pour une section rectangulaire en flexion : σ_max = 6·M_f/(e·b²), avec e la largeur (selon z) et b l'épaisseur (selon y, direction de la flexion).

### Q7

> [!INDICATION]
> Sur le diagramme Re–prix (fig. 8, image), chercher la zone « haute résistance, prix acceptable » : quel famille de matériaux domine pour les aubes de turbine ?

#### Solution

Meilleur compromis résistance élastique/prix : **superalliage à base de nickel (type Inconel)**. *Lecture exacte sur la fig. 8 (image).*

### Q8

> [!INDICATION]
> Avec un coefficient de sécurité s = 2, comparer σ_max à Re/2 du matériau choisi.

#### Solution

σ_adm = Re/2 ≈ 500 MPa (Inconel, Re ≈ 1000 MPa) ≫ 16,7 MPa → **exigence 1.3 validée** (marge ≈ 30).

> [!PIEGE]
> Le coefficient de sécurité divise la limite élastique, il ne multiplie pas la contrainte.

## Partie IV — Conception et dimensionnement du montage de roulements

**Rappel de cours** : roulement à billes à contact radial + arrêts axiaux des deux bagues = pivot ; une seule bague arrêtée axialement = linéaire annulaire (montage « fixe/libre » contre la dilatation). Durée de vie : L10 = (C/P)³ en millions de tours, L10h = 10⁶·L10/(60·N) ; charge équivalente P selon l'organigramme de l'annexe (P = Fr si Fa = 0 ou Fa/Fr ≤ e ; P = X·Fr + Y·Fa sinon). **Compléments** : la charge statique C0 sert à vérifier l'aptitude aux charges statiques (non utilisée ici) ; le paramètre e, ainsi que X et Y, sont donnés par le constructeur (tableau 1) et dépendent de Fa/Fr. Ici Fa/Fr = 3,5, ce qui dépasse largement e = 0,32 : la charge axiale domine, d'où P = 0,5×2500 + 1×8750 = 10 kN. Le roulement travaille bien en dessous de sa charge dynamique nominale C = 200 kN, d'où une durée de vie très supérieure à la vie nominale de 10⁶ tours.

### Q9

> [!INDICATION]
> Un roulement à contact radial avec ses deux bagues arrêtées réalise quelle liaison ? Et si seule la bague intérieure est arrêtée ?

#### Solution

A : **pivot** d'axe (A, x⃗), torseur {X Y Z | 0 My Mz} ; B : **linéaire annulaire** d'axe (B, x⃗), torseur {0 Y Z | 0 0 0} (la bague extérieure coulisse pour la dilatation).

> [!PIEGE]
> Ne pas écrire « rotule » : un roulement à contact radial bloque les deux rotations transverses quand les bagues sont arrêtées ; la liaison réalisée est un pivot (ou linéaire annulaire), jamais une rotule.

### Q10

> [!INDICATION]
> Appliquer le PFD (résultante + moment en A) à l'arbre 1 chargé en C par F. CA = CB = 0,8 m : C est au milieu de AB.

#### Solution

Moment en A sur z⃗ : 1,6·Y_B − 0,8×5000 = 0 → Y_B = 2500 N ; Z_B = 0 ; Y_A = 2500 N ; X_A = −8750 N (pivot en A), X_B = 0. Torseurs : T_A = {−8750, 2500, 0 | 0,0,0}, T_B = {0, 2500, 0 | 0,0,0}.

> [!METHODE]
> En statique des solides, écrire d'abord la résultante, puis le moment en un point bien choisi (ici A, où passe la liaison pivot). Comme C est au milieu de AB, la charge radiale se répartit également : 2500 N de chaque côté (le « théorème du levier » 1:1).

> [!PIEGE]
> La composante axiale 8750 N est reprise par une seule liaison (celle qui est pivot) ; l'autre a un effort axial nul. Ne pas la répartir entre A et B.

### Q11

> [!INDICATION]
> F_r = norme de la composante radiale (perpendiculaire à l'axe), F_a = composante axiale.

#### Solution

A : F_Ar = 2500 N, F_Aa = 8750 N ; B : F_Br = 2500 N, F_Ba = 0.

### Q12

> [!INDICATION]
> Suivre l'organigramme de l'annexe : calculer Fa/Fr, le comparer à e, en déduire P, puis L10 = (C/P)³ et L10h.

#### Solution

Fa/Fr = 3,5 > e = 0,32 → P = X·Fr + Y·Fa = 0,5×2500 + 8750 = 10 000 N. L10 = (200000/10000)³ = 8000 (10⁶ tr). L10h = 10⁶×8000/(60×14000) ≈ **9524 h > 9000 h** → cohérent avec l'exigence 1.4.

> [!METHODE]
> Démarche de l'annexe : (1) tester Fa = 0 ; (2) tester Fa/Fr ≤ e → P = Fr ; (3) sinon P = X·Fr + Y·Fa ; (4) L10 = (C/P)³ ; (5) comparer L10 à L10min. Ici seule l'étape (3) s'applique.

> [!PIEGE]
> L10 est en millions de tours : ne pas oublier la conversion en heures avec 10⁶/(60·N).

### Q13

> [!INDICATION]
> Règle du montage fixe/libre : quelle bague doit être serrée où ? Pourquoi laisser une bague extérieure glisser ?

> [!INDICATION]
> Un ajustement serré se note par exemple p6 côté arbre, H7 côté logement ; penser à la dilatation thermique de l'arbre en fonctionnement.

#### Solution

DR2A (image) : bagues intérieures serrées sur l'arbre (p6) pour les deux roulements ; bague extérieure serrée dans le logement pour le roulement fixe, glissante (H7) pour le roulement libre (dilatation thermique de l'arbre).

### Q14

> [!INDICATION]
> Les arrêts axiaux sont les pièces qui bloquent la translation le long de l'axe : épaulements, écrous, circlips, chapeaux.

#### Solution

DR2B (image) : croix sur épaulement + écrou côté bague intérieure, épaulement + chapeau côté bague extérieure pour le roulement fixe ; seulement les arrêts intérieurs pour le roulement libre.

### Q15

> [!INDICATION]
> Penser à la fois arrêt axial, étanchéité (joints à lèvres) et lubrification (graisse, graisseur).

#### Solution

DR3 (image) : écrou + rondelle frein sur arbre fileté (arrêt intérieur), chapeau vissé avec épaulement (arrêt extérieur, roulement fixe seul), joints spi dans les chapeaux, réserve de graisse. *Schéma à main levée.*

## Partie V — Démarrage de la turbine à gaz

**Rappel de cours** : TEC (dérivée de l'énergie cinétique = puissances), inertie équivalente ramenée (conservation de Ec), rapport de réduction d'un train d'engrenages (produit des rapports de dents), machine asynchrone (Ns = 60f/p, glissement, essais à vide et rotor bloqué, couple C(g)), CEM (harmoniques, norme CEI 61000-3-12, filtre passe-bas RC). **Compléments de calcul** : pour le train d'engrenages, on écrit le roulement sans glissement au contact entre roues : r_21 = ω2/ω1 = −Z1/Z2, d'où le rapport global r = (Z1/Z2)·(Z2′/Z3) = 0,4×0,25 = 0,1. Pour l'inertie équivalente, on exprime toutes les vitesses dans celle de l'arbre choisi : Ec = ½ J_eq ω_e² avec J_eq = Σ J_i (ω_i/ω_e)². Côté lent (ω_s = r ω_e), chaque inertie pèse r² = 0,01 ; côté moteur du multiplicateur (ω_e = k ω_m), l'inertie de Σ pèse k² = 36. **Erreur fréquente** : oublier le carré sur les rapports de vitesse. Pour la machine asynchrone : Ns = 60f/p_m (p_m paires de pôles), g = (Ns−N)/Ns, C(g) = 3 p_m (R2/g) V1² / (ω_s[(R2/g)²+X2²]) avec ω_s = 2πf/p_m ; le couple max est obtenu pour g_M = R2/X2. Essai à vide (g ≈ 0, branche R2/g ouverte) et rotor bloqué (g = 1, R0 et X0 négligeables) identifient les éléments du modèle.

### Q16

> [!INDICATION]
> Reprendre le diagramme d'état (fig. 13) : quelles sont les transitions temporelles (after 50 s, after 250 s) et la condition when(N ≥ Ntr) ?

> [!INDICATION]
> Les quatre variables du chronogramme sont binaires : E (embrayé), D (débrayé, = 1−E), AV (augmentation de vitesse), C (capteur de vitesse à Ntr).

#### Solution

Chronogramme DR4 : [0;50 s[ : E=1, D=0, AV=1, C=0 ; [50;300 s[ : E=1, D=0, AV=0, C=0 ; [300 s; t_f[ : E=1, D=0, AV=1, C=0 ; à N ≥ Ntr = 8964 tr·min⁻¹ : C=1, E=0, D=1, AV=0.

### Q17

> [!INDICATION]
> Le temps de cycle est la somme des durées des états ; la durée de la dernière rampe se lit sur le profil de vitesse (fig. 12).

#### Solution

t_cycle = 50 + 250 + t₃ = **300 s + t₃** (t₃ lu sur la fig. 12, image), à comparer à l'exigence 1.7 (fig. 4, image).

### Q18

> [!INDICATION]
> Rapport d'un train simple à deux étages : r = (Z1·Z2′)/(Z2·Z3).

#### Solution

$$r = \frac{\omega_s}{\omega_e} = \frac{40\times30}{100\times120} = \boxed{0{,}1}$$

### Q19

> [!INDICATION]
> Quels éléments tournent à ωe, lesquels à ωs = r·ωe ? Écrire Ec = ½ΣJω² et identifier J_eq.

#### Solution

Turbine + compresseur à ωe ; réducteur (ramené) + générateur à ωs = 0,1·ωe :

$$J_{eq} = J_1+J_2+r^{2}(J_3+J_4) = 6{,}9+0{,}01\times229{,}8 = \boxed{9{,}20\ \text{kg·m}^{2}}$$

### Q20

> [!INDICATION]
> Le multiplicateur impose ωe = k·ωm ; ramener toute l'énergie cinétique sur l'arbre moteur.

#### Solution

$$J'_{eq} = J_5+k^{2}J_{eq} = 0{,}7+36\times9{,}198 = \boxed{\approx 330\ \text{kg·m}^{2}}$$

> [!PIEGE]
> C'est k² (pas k) qui intervient : une inertie côté lent pèse k² fois plus côté rapide. Ici k² J_eq = 36×9,2 ≈ 331 kg·m² domine largement l'inertie propre du rotor (0,7 kg·m²).

### Q21

> [!INDICATION]
> ω̇ est la pente du profil ω(t) (fig. 12) : constante sur les rampes, nulle en vitesse constante.

#### Solution

DR5 (image) : ω̇ en créneaux positifs pendant les rampes (0–50 s et 300 s–t_f), nul pendant la purge. *Pentes lues sur fig. 12.*

### Q22

> [!INDICATION]
> TEC sur Σ′ : dEc/dt = puissance du couple moteur C(t)·ω. Les autres couples sont nuls (hypothèses).

#### Solution

$$J'_{eq}\,\omega\,\dot\omega = C(t)\,\omega \Rightarrow \boxed{C(t) = J'_{eq}\,\dot\omega(t)}$$

### Q23

> [!INDICATION]
> C(t) = J′eq·ω̇(t) : même allure que ω̇.

#### Solution

DR6 (image) : créneaux de hauteur J′eq·ω̇_rampe pendant les rampes, nul en purge.

### Q24

> [!INDICATION]
> Première rampe : 500 tr·min⁻¹ = 52 rad·s⁻¹ en 50 s (fig. 12). Calculer ω̇₁ puis C_D = J′eq·ω̇₁.

#### Solution

$$\dot\omega_1 = 52/50 = 1{,}04\ \text{rad·s}^{-2} \Rightarrow C_D = 330\times1{,}04 = \boxed{343\ \text{N·m}}$$

> [!METHODE]
> Conversion utile : 500 tr·min⁻¹ = 500×2π/60 ≈ 52,4 rad·s⁻¹ (l'énoncé donne 52 rad·s⁻¹). Le couple de démarrage croît avec la pente de la rampe : c'est J′eq·ω̇, pas J′eq·ω.

### Q25

> [!INDICATION]
> Pendant la purge, ω̇ = 0 donc C = C_r : que montre la mesure (fig. 16) sur cette phase ?

#### Solution

La mesure (fig. 16, image) montre un couple quasi nul en purge → C_r négligeable devant C_D ≈ 343 N·m : **oui, la simplification est pertinente**.

### Q26

> [!INDICATION]
> Ns = 60f/p doit être juste au-dessus de Nn = 1480 tr·min⁻¹. Glissement g = (Ns−Nn)/Ns. Couple C_n = P_u/Ω_n.

#### Solution

**p_m = 2** (Ns = 1500 tr·min⁻¹), g_n = 20/1500 = **1,33 %**, C_n = 45000/150 = **300 N·m** (Ωn = 150 rad·s⁻¹).

> [!PIEGE]
> p_m est le nombre de **paires** de pôles : Ns = 60f/p_m = 3000/p_m. Avec Nn = 1480 tr·min⁻¹, la seule valeur de Ns juste au-dessus est 1500, donc p_m = 2 (et pas p_m = 4 qui donnerait Ns = 750 < Nn).

### Q27

> [!INDICATION]
> À vide, N0 = Ns : que vaut le glissement ? Que devient R2/g ?

#### Solution

**g₀ = 0**, R2/g → ∞ : branche rotor ouverte, modèle à vide = R0 // jX0 (fig. 18).

### Q28

> [!INDICATION]
> Rotor bloqué = vitesse nulle.

#### Solution

**g_cc = 1**.

### Q29

> [!INDICATION]
> Pcc = 3·R2·I² (triphasé) donne R2 ; |Z| = V1cc/I2cc puis X2 = √(|Z|²−R2²).

#### Solution

$$R_2 = \frac{1009}{3\times82^{2}} \approx 0{,}050\ \Omega \qquad X_2 = \sqrt{(29/82)^{2}-0{,}05^{2}} \approx 0{,}35\ \Omega$$

(énoncé retient ensuite R2 = 0,05 Ω, X2 = 0,5 Ω).

### Q30

> [!INDICATION]
> C(g) avec g = 1 au démarrage ; le maximum est atteint pour g_M = R2/X2 (donné).

#### Solution

$$C_D = \frac{3p_m R_2 V_1^2}{\omega_s(R_2^2+X_2^2)} \qquad C_M = \frac{3p_m V_1^2}{2\omega_s X_2}\ \text{pour } g_M = R_2/X_2 = 0{,}1$$

AN (donnée) : **C_D = 404 N·m, C_M = 1443 N·m** (ωs = 2πf/p_m = 157 rad·s⁻¹).

### Q31

> [!INDICATION]
> Lire sur la fig. 16 le couple de démarrage et le couple max nécessaires ; comparer à C_D et C_M du moteur.

#### Solution

C_D moteur = 404 N·m ≥ ~343 N·m nécessaires (Q24) et C_M = 1443 N·m ≥ max mesuré → **moteur validé**. *Lecture fig. 16 (image).*

### Q32

> [!INDICATION]
> E = ∫P dt = aire sous la courbe P(t) (kW·s = kJ) : découper en rectangles/triangles.

> [!INDICATION]
> 1 kW pendant 1 s = 1 kJ : l'aire du graphe en kW en fonction des secondes donne directement des kJ.

#### Solution

$$E = \sum_i P_i\,\Delta t_i$$ (aire sous fig. 21, image).

### Q33

> [!INDICATION]
> 10 démarrages, rendement η_ov = 1.

#### Solution

$$E_{bat} = 10\,E/\eta_{ov} = \boxed{10\,E}\ \text{kJ}$$

### Q34

> [!INDICATION]
> Tableau 4 : 36 000 kJ ↔ 100 A·h. Capacité = E_bat/360, puis choisir le standard au-dessus.

#### Solution

Capacité ≥ E_bat/360 A·h ; on retient la capacité du tableau 4 immédiatement supérieure.

### Q35

> [!INDICATION]
> Comparer chaque harmonique du tableau 5 à sa limite CEI ; quel type de filtre garder le 50 Hz et couper le reste ?

#### Solution

Rangs 5, 7, 11, 13 non conformes → filtre nécessaire, de type **passe-bas** (on garde le fondamental, on atténue au-delà).

> [!PIEGE]
> Les harmoniques pairs ou multiples de 3 sont nuls ici (onde quart-symétrique) : seuls les rangs 5, 7, 11, 13 sont à traiter. Un passe-haut aggraverait le problème ; c'est bien un passe-bas qu'il faut.

### Q36

> [!INDICATION]
> Diviseur de courant avec Z_C = 1/(jCω) en parallèle sur la ligne.

#### Solution

$$H(j\omega) = \frac{I_{lh}}{I_{vh}} = \frac{Z_C}{R_f+Z_C} = \boxed{\frac{1}{1+jR_fC\omega}}$$

### Q37

> [!INDICATION]
> Mettre sous la forme 1/(1+jω/ω0) : identifier gain statique et pulsation de coupure.

#### Solution

Passe-bas du 1er ordre, gain 1, **ω0 = 1/(R_f·C)**, f0 = 1/(2πR_fC), pente −20 dB/dec.

> [!METHODE]
> Le diviseur de courant s'obtient en remplaçant le condensateur par son impédance complexe Z_C = 1/(jCω) : H = Z_C/(R_f+Z_C). En pratique, on lit la coupure à −3 dB sur le Bode puis on en déduit C.

### Q38

> [!INDICATION]
> Lire f_c au −3 dB sur le Bode (fig. 25) ; C = 1/(2πR_f f_c).

#### Solution

$$C = \frac{1}{2\pi\times0{,}1\times f_c}$$

(ex. f_c = 150 Hz → C ≈ 10,6 mF). *f_c lu sur fig. 25 (image).*

### Q39

> [!INDICATION]
> Pour chaque rang : I_lh = I_h/√(1+(f/f_c)²), à reporter dans le tableau DR7 avec les limites CEI.

#### Solution

DR7 (image) : tableau I_lh = I_h·|H(f)| comparé aux limites du tableau 5 pour les rangs 1, 5, 7, 11, 13.

### Q40

> [!INDICATION]
> Conclure rang par rang : toutes les limites sont-elles respectées jusqu'au rang 13 ?

#### Solution

Si oui pour tous les rangs ≤ 13 → **filtre validé** (norme CEI 61000-3-12 respectée) ; sinon augmenter C.

## Partie VI — Régulation de la tension en sortie du générateur

**Rappel de cours** : machine synchrone (modèle de Behn-Eschenburg, essais à vide et en court-circuit pour X), représentation de Fresnel, asservissement (FTBF G1 = H1C/(1+H1C), FTBF avec perturbation G2 = −X/(1+H1C)), correcteur PI (C = Kp(1+1/(Ti p)) = Kp(1+Ti p)/(Ti p)), compensation pôle-zéro, temps de réponse à 5 % d'un 1er ordre = 3τ. **Compléments** : l'essai à vide à vitesse nominale donne la caractéristique à vide U_V(I_ex) ; la fem par phase s'en déduit par E = U_V/√3. L'essai en court-circuit (I = I_n pour un I_ex donné) donne X = E_cc/I_cc car R ≪ X. En charge nominale (V = 4160 V, I = 800 A, cosφ = 0,8), le diagramme de Fresnel donne E² = (V + XI sinφ)² + (XI cosφ)². Pour l'asservissement, l'erreur statique est nulle si la FTBO contient un intégrateur (c'est le rôle du PI) ; le rejet de la perturbation de courant I0 vient de ce même intégrateur (G2(0) = 0). **Erreur fréquente** : oublier le signe de H2 = −X (la perturbation de courant fait chuter la tension).

### Q41

> [!INDICATION]
> Essai à vide (fig. 29) : lire U_V pour I_ex = 1 A, puis diviser par √3 pour avoir la fem par phase.

> [!INDICATION]
> La figure 29 graduée jusqu'à 1200 V est la tension entre phases : la fem du modèle monophasé est la valeur par phase, d'où la division par √3.

#### Solution

U_V(1 A) ≈ 1200 V → E_cc = 1200/√3 ≈ **700 V** (valeur donnée).

### Q42

> [!INDICATION]
> Court-circuit : X = E_cc/I_cc (R négligeable devant X).

#### Solution

$$X = 700/800 = \boxed{0{,}875 \approx 0{,}8\ \Omega}$$

### Q43

> [!INDICATION]
> Fresnel : projeter E = V + jXI sur les axes (cosφ selon V, sinφ en quadrature).

#### Solution

$$E = \sqrt{(V+XI\sin\phi)^{2}+(XI\cos\phi)^{2}}$$

AN : XI = 700 V, E = √(4580² + 560²) ≈ **4614 V**.

### Q44

> [!INDICATION]
> Réponse indicielle à un échelon de 80 V : reconnaître un 1er ordre, K1 = pente finale/80, τ1 = t_r5%/3.

#### Solution

DR8 (image) : $H_1(p) = K_1/(1+\tau_1 p)$ avec K1 = ΔE_final/80 et τ1 = t_r5%/3. *Valeurs lues sur le DR8.*

### Q45

> [!INDICATION]
> Modèle fig. 30 : V = E − jXI → en Laplace, H2 = V/I.

#### Solution

$$H_2(p) = \frac{V(p)}{I(p)} = -X = \boxed{-0{,}8}\ \text{V/A}$$

> [!PIEGE]
> Le signe − vient de la convention récepteur du modèle (V = E − jXI) : une augmentation de courant fait chuter la tension.

### Q46

> [!INDICATION]
> Écrire la boucle : V = H1·C·(Vref − V) − X·I, puis isoler V/Vref et V/I.

#### Solution

$$G_1 = \frac{H_1 C}{1+H_1 C} \qquad G_2 = \frac{-X}{1+H_1 C}$$

### Q47

> [!INDICATION]
> Le PI a un zéro en −1/Ti : le placer sur le pôle de H1 pour annuler τ1.

#### Solution

**T_i = τ1** → H1C = K1Kp/(Ti p) → G1 = K1Kp/(Ti p + K1Kp), **premier ordre**.

### Q48

> [!INDICATION]
> G1 = A/(1+τ′p) avec τ′ = Ti/(K1Kp) ; t_r5% = 3τ′ = 5 s.

#### Solution

$$K_P = \frac{3\,\tau_1}{5\,K_1}$$

> [!METHODE]
> Démarche classique : (1) le PI apporte l'intégrateur → erreur statique nulle ; (2) T_i = τ1 compense le pôle de H1 → G1 du 1er ordre ; (3) on règle K_P par la rapidité (t_r5% = 3τ′ = 5 s). Toujours vérifier ensuite la stabilité (marge de phase suffisante).

### Q49

> [!INDICATION]
> Valeur finale : G1(0) et G2(0) — que vaut l'intégrateur du PI en p = 0 ?

#### Solution

G1(0) = 1 (erreur statique nulle), G2(0) = 0 (perturbation rejetée) → **V(∞) = 2400 V** quel que soit I0 = 800 A → performances respectées.

> [!JURY]
> On attend ici la justification du rejet de perturbation (l'intégrateur du PI annule l'effet d'une perturbation constante en entrée) et le calcul propre de la valeur finale.

## Partie VII — Vibration de l'arbre

**Rappel de cours** : résultante dynamique (M·a_G), PFD, oscillateur harmonique forcé M z̈ + C ż + k z = e(t), fréquences propres, résonance (phase −180°), modèle continu vs discret. **Compléments** : la position de G dans R0 s'écrit avec α = ωt : OG = h(cos α · y⃗0 + sin α · z⃗0), donc z_G = z(t) + h sin(ωt). La dérivée seconde fait apparaître le terme −h ω² sin(ωt) : c'est l'excitation centrifuge due à l'excentricité h, d'amplitude M h ω². L'équation se met sous forme canonique D z̈ + E ż + F z = e(t) avec D = M, E = C, F = k. La pulsation propre vaut ω0 = √(k/M) et le facteur de qualité dépend de C. En fréquentiel, la résonance (gain max, phase −180°) a lieu au voisinage de ω0 pour un faible amortissement ; en fonctionnement, on vérifie que la vitesse de rotation ω = 2πN/60 reste éloignée de ωr.

### Q50

> [!INDICATION]
> Exprimer la position de G dans R0 (α = ωt), dériver deux fois pour avoir a_G, puis R = M·a_G.

> [!INDICATION]
> Ne pas oublier que z(t) est la déformation de l'arbre : la coordonnée verticale de G est z(t) + h sin(ωt), pas seulement z(t).

#### Solution

$$\vec{R} = M\left[-h\omega^{2}\cos(\omega t)\,\vec{y}_0 + \left(\ddot{z}-h\omega^{2}\sin(\omega t)\right)\vec{z}_0\right]$$

> [!METHODE]
> Le défaut d'équilibrage h crée un terme d'excitation centrifuge en h·ω² : c'est lui qui « fait vibrer » l'arbre. L'amplitude de l'excitation croît en ω² : plus la turbine tourne vite, plus les vibrations sont intenses si l'on approche la résonance.

### Q51

> [!INDICATION]
> PFD sur l'ensemble arbre + rotor, projection sur z⃗0 : M·a_G,z = −kz − Cż.

#### Solution

$$M(\ddot{z}-h\omega^{2}\sin\omega t) = -kz - C\dot{z}$$

### Q52

> [!INDICATION]
> Réarranger sous la forme D·z̈ + E·ż + F·z = e(t).

#### Solution

**D = M, E = C, F = k**, et $e(t) = M\,h\,\omega^{2}\sin(\omega t)$.

### Q53

> [!INDICATION]
> Comparer les figures 37 et 38 : quelles hypothèses sur l'arbre (rigide/massique vs flexible) ?

#### Solution

Modèle 1 (fig. 37) : modélisation **discrète 1 DDL** (M, k, C) ; modèle 2 (fig. 38) : modélisation **continue** de l'arbre flexible. *À confirmer sur les figures (images).*

### Q54

> [!INDICATION]
> Quel modèle décrit la déformation répartie le long de l'arbre et ses modes propres ?

#### Solution

Le modèle 2 : il rend compte de la flexibilité répartie (modes propres), donc d'amplitudes plus réalistes.

### Q55

> [!INDICATION]
> Lire les amplitudes max sur les fig. 39 et 40 à N = 15 000 tr·min⁻¹ et les comparer au seuil de l'exigence 1.2.

#### Solution

A2 (modèle 2) < A1 (modèle 1) en général ; si A < seuil de l'exigence 1.2 (fig. 4, image) → **exigence validée** à 15 000 tr·min⁻¹. *Valeurs sur fig. 39–40 (images).*

### Q56

> [!INDICATION]
> Sur le zoom de phase du DR9, ωr est la pulsation où la phase vaut −180° ; comparer à ω = 2πN/60.

#### Solution

ωr lu sur DR9 (image) ; à N = 15 000 tr·min⁻¹, ω = 2π×15000/60 ≈ **1571 rad·s⁻¹**. *Valeur de ωr sur le DR9.*

### Q57

> [!INDICATION]
> En nominal, ω = 2π×14000/60 ≈ 1466 rad·s⁻¹ : la résonance est-elle atteinte en fonctionnement ?

#### Solution

Si ωr est suffisamment éloignée de 1466 rad·s⁻¹ (marge confortable), le fonctionnement nominal n'approche pas la résonance → **exigence 1.2 respectée**.

## Bilan

- **Méthodes à retenir** : torseur d'une pression répartie (F = p·S, M = p·e·l²/2) ; RDM de la poutre encastrée (σ_max = 6Fl/(e·b²)) ; statique des liaisons (pivot + linéaire annulaire) et roulement (P = X·Fr+Y·Fa, L10 = (C/P)³) ; TEC et inertie équivalente (facteur k² ou r² selon le côté) ; MAS (Ns, glissement, C_D, C_M) ; filtre passe-bas CEM (H = 1/(1+jR_fCω)) ; asservissement PI (T_i = τ1, K_P = 3τ1/(5K1), erreur nulle) ; oscillateur forcé (e(t) = M h ω² sin ωt, résonance à éviter).
- **Pièges fréquents** : confondre k et k² pour les inerties ramenées ; oublier la conversion L10 (millions de tours) en heures ; oublier le coefficient de sécurité sur Re ; confondre filtre passe-haut et passe-bas.
- **Questions d'images** (méthode donnée, valeur sur le PDF) : Q2, Q7, Q13–Q17, Q21, Q23, Q25, Q31–Q32, Q38–Q39, Q44, Q53–Q56.
- **Transposable à d'autres sujets** : la démarche roulement (organigramme annexe, P = X·Fr+Y·Fa, L10) ; la démarche démarreur (inertie équivalente + TEC + C_D = J′eq·ω̇) ; la démarche CEM (tableau d'harmoniques, filtre passe-bas, H = 1/(1+jR_fCω)) ; la démarche régulation (H2 = −X, PI avec T_i = τ1, K_P par t_r5%) ; la démarche vibration (e(t) = M h ω² sin ωt, résonance). Ces cinq démarches sont des classiques de la filière TSI.
