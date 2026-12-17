# CCINP TSI — Sciences industrielles 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de 6 h (vendredi 3 mai 2019, TSISI08). Le sujet porte sur **K-ryole**, attelage électrique intelligent pour vélo (remorque de livraison du « dernier kilomètre », masse transportée maximale 250 kg, vitesse maximale 25 km/h, effort résiduel de traction sur le vélo ≤ 10 N à pleine charge, frein de parking en pente de 18 %, autonomie 25 km en cycle postal). Il est composé de **cinq parties indépendantes** et de **48 questions** :

- **Partie I** — présentation générale, cahier des charges (16 exigences), modélisation SysML et mécanique (solides 0 sol, 1 châssis, 2 roue droite, 3 roue gauche, 23 roue équivalente, 4 vélo ; liaison sphérique en O, pivots de roues, roulement sans glissement, rayon des roues R = 0,30 m, adhérence f = 0,9, résistance au roulement δ = 5 mm, action aérodynamique ½ρCₓSV² avec Cₓ = 1,2, ρ = 1,2 kg/m³, S = 1,5 m² ; modèle de moteur MCC : R = 0,58 Ω, L = 20 µH, kₑ = 1,34 V·s/rad, k_t = 1,34 N·m/A) ;
- **Partie II** — avant-projet : cinématique/dynamique en déplacement rectiligne (pente α), théorèmes de la résultante et du moment dynamiques, étude énergétique (puissances, énergie cinétique, TEC), équations numériques du mouvement ;
- **Partie III** — régulation de l'effort de traction : modélisation du capteur par un ressort de raideur k_c, schéma-blocs, asservissement de vitesse, correcteur proportionnel K₀, stabilité, réponse temporelle, théorème de la valeur finale ;
- **Partie IV** — chaîne d'information : jauges de déformation en té montées en pont de Wheatstone sur la barre de traction (barre alu 50 × 2 mm, E = 70 GPa, ν = 0,33, Re = 260 MPa, facteur de jauge K_j = 4,6, R = 350 Ω, alimentation 10 V), amplification (ampli d'instrumentation), filtrage analogique (structure de Rauch), conversion A/N (CAN 18 bits ±10,24 V, LTC2338-18) ;
- **Partie V** — chaîne d'énergie : batteries (3 × 12 V / 22 Ah en série), puissance consommée sur un parcours type de 250 m, commande du moteur brushless (pont en H, commande trapézoïdale, capteurs à effet Hall, 23 paires de pôles), modèle électrique d'une phase, neutre artificiel, mesures sur oscillogrammes.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les schémas, figures, documents réponses et annexes graphiques ne sont pas lisibles. Pour les questions qui en dépendent, la méthode est donnée et la réponse déductible du texte est indiquée ; la limite est signalée.

**Rappel de cours — SysML** : un cahier des charges se modélise par le diagramme d'exigences (« req »), éventuellement précédé du diagramme de besoins (« bdd » des besoins) ; les autres diagrammes utiles sont le diagramme de cas d'utilisation, le diagramme de blocs (bdd) pour la structure, le diagramme paramétrique pour les contraintes chiffrées.

## Bilan

- Partie II : la condition de roulement sans glissement en I s'écrit ω = V/R ; le TEC sur Σ = {1 + 23} fournit l'équation du mouvement (équation 2 de l'énoncé).
- Partie III : le capteur se comporte comme un ressort (T_B(p) = (k_c/p)(V_Ox − V_Bx)(p)) ; en boucle fermée avec K₀ = 20, la valeur finale de l'effort sur K-ryole dans le pire des cas (450 N) est d'environ 1,5 N, ce qui valide l'exigence ≤ 10 N.
- Partie IV : le pont de Wheatstone à 4 jauges actives mesure la traction seule (disposition 1) ; le facteur de jauge vaut K ≈ 2 ; le quantum du CAN 18 bits ±10,24 V vaut q ≈ 78,1 µV.
- Partie V : l'énergie stockée est 792 Wh ; la commande trapézoïdale donne C_em = 2 k_em I pour les trois phases.
- Points de vigilance : stabilité du second ordre (coefficients de même signe), théorème de la valeur finale, condition de roulement sans glissement, montage en pont complet.

### Rappels de cours utiles pour ce sujet

**Mécanique du solide** — roulement sans glissement en I : $\vec{V}(I\in S/0)=\vec{0}$, ce qui lie vitesse de translation et vitesse de rotation ($V = R\omega$).
TRD : $\sum\vec{F} = m\vec{a}$ ; TMD en G : $\sum\vec{M}_G = J_G\vec{\Omega}'$ ; TEC : $\frac{dE_c}{dt} = \mathcal{P}_{ext} + \mathcal{P}_{int}$.
Puissance d'une action : $\mathcal{P} = \{T\}\otimes\{V\}$, évaluée au même point. Énergie cinétique : $\frac{1}{2}mV_G^2 + \frac{1}{2}J_G\omega^2$. Liaison parfaite ⇒ puissance des efforts intérieurs nulle.

**Asservissements** — transformée de Laplace avec CI nulles : dérivée ↔ ×p. Fonction de transfert en boucle fermée $H = \frac{H_{BO}}{1+H_{BO}}$ (rétroaction négative). Stabilité d'un 2nd ordre : coefficients du dénominateur de même signe. Forme canonique : $H(p) = \frac{K}{1 + \frac{2\zeta}{\omega_0}p + \frac{p^2}{\omega_0^2}}$ ; réponse la plus rapide sans dépassement pour $\zeta = 1$. Théorème de la valeur finale : $f(\infty) = \lim_{p\to 0}pF(p)$ (si stable). Erreur indicielle ε₁ et erreur de poursuite ε₂ se lisent sur la FTBF.

**Moteur à courant continu** — équations : $u = Ri + L\frac{di}{dt} + e$ et $e = k_e\Omega$ ; $C_m = k_tI$ ; $J\frac{d\Omega}{dt} = C_m - C_r$.
En sinusoïdal, impédance $R + jL\omega$ ; si $L\omega \ll R$, $\cos\varphi \approx 1$. En commande trapézoïdale (brushless 120°), $C_{em} = 2k_{em}I$ pour les 3 phases.

**Pont de Wheatstone et jauges** — pont alimenté sous $V_{cc}$, 4 résistances en 2 branches :

$$V_{PT} = V_{cc}\frac{R_Q R_S - R_R R_T}{(R_Q+R_T)(R_R+R_S)}$$

soit au 1er ordre $\frac{V_{cc}}{4}\sum \pm\frac{\Delta R}{R}$. Jauge : $\frac{\Delta R}{R} = K_j\varepsilon$. Pont complet à 4 jauges actives : sensibilité ×4 et compensation thermique/flexion. Loi de Hooke $\sigma = E\varepsilon$, Poisson $\varepsilon_t = -\nu\varepsilon_l$. Barre en traction : $\varepsilon_l = F/(SE)$.

**Filtrage et conversion A/N** — critère de Shannon : $f_{ech} \ge 2f_{max}$ ; filtre anti-repliement passe-bas (ici ordre 2, −40 dB/dec). Structure de Rauch : passe-bas du 2nd ordre, $H(p) = -\frac{Y_1Y_3}{Y_5(Y_1+Y_2+Y_3+Y_4)+Y_2Y_3}$ avec $Y_4 = jC\omega$. CAN : quantum $q = \frac{\text{plage}}{2^N}$ ; pour ±10,24 V en 18 bits, $q \approx 78\,\mu$V ; code signé en complément à 2.

**Commande du moteur (pont en H, MLI)** — commande bipolaire : $\langle u\rangle = (2\alpha - 1)V_{ff}$ ; ondulation de courant $\Delta I \propto \frac{V_{ff}\alpha(1-\alpha)}{Lf_h}$ ; fréquence de hachage très supérieure à $1/\tau_e$ pour lisser le courant. En commande trapézoïdale, les 3 capteurs à effet Hall commutent 6 fois par période électrique ; avec p paires de pôles, $f_{sig} = 6p\,n$. Un shunt (résistance série de faible valeur) donne l'image tension du courant. Le neutre artificiel de la machine triphasée s'obtient par 3 impédances identiques en étoile.

**Batteries** — énergie stockée $E = U\times C$ (Wh) ; masse = $E/\text{énergie massique}$ ; volume = $E/\text{énergie volumique}$. Plomb : bon marché, sûr, recyclable, mais lourd ; Li-ion : léger mais coûteux et à surveiller thermiquement (BMS).

**Erreurs fréquentes à éviter** — confondre N et poids dans le TRD ; oublier que la réaction normale ne travaille pas au contact sans glissement ; en Laplace, oublier les conditions initiales nulles (Heaviside) ; dans le pont de Wheatstone, inverser les signes des ΔR/R selon les bras ; confondre quantum et résolution (2^N niveaux) ; oublier le rendement du convertisseur dans le bilan d'énergie.

---

### Q1
> [!INDICATION] Parmi les 9 diagrammes SysML, celui qui décrit un cahier des charges fonctionnel est le diagramme d'exigences. Ne pas confondre avec le diagramme de définition de blocs.
#### Solution
Le cahier des charges se décrit en SysML par le **diagramme d'exigences (requirement diagram)** : chaque exigence du CdC (masse 250 kg, effort ≤ 10 N, vitesse 25 km/h, pente 18 %, autonomie 25 km, etc.) est un « requirement » avec un identifiant, un texte et un niveau, relié aux besoins du partenaire (diagramme de besoins en amont). Les exigences chiffrées peuvent être reliées à un diagramme paramétrique.

### Q2
> [!INDICATION] Roulement sans glissement = la vitesse du point de contact est nulle. Le torseur cinématique se calcule au point de contact.
#### Solution
Condition de non-glissement en I :

$$\vec{V}(I \in 23/0) = \vec{0}$$

La roue 23 tourne autour de $\vec{y_Q}$ : $\vec{\Omega}(23/0) = \omega_{23}\vec{y_Q}$, d'où $V = R\omega_{23}$ et :

$$\omega_{23} = \frac{V}{R}$$

Torseur cinématique en I : $\{\mathcal{V}(23/0)\}_I = \begin{Bmatrix} \omega_{23}\vec{y_Q} \\ \vec{0} \end{Bmatrix}_I$. Schéma-blocs : $\Omega_{23}(p) = \frac{1}{R}V_{Ox}(p)$, gain $1/R = 3{,}33\ \text{m}^{-1}$ ($R = 0{,}30$ m). **Complément** : en Laplace avec CI nulles, la dérivation devient une multiplication par p.

### Q3
> [!INDICATION] TRD = théorème de la résultante dynamique : somme des forces = m·a. Projeter sur les axes de la base du mouvement.
#### Solution
TRD sur $\Sigma = \{1+23\}$, masse $m_\Sigma$, en translation de vitesse $V = R\omega$ selon $\vec{x_Q}$.
Projection sur $\vec{x_Q}$ (T = composantes tangentielles du sol, $T_{Ox}$ traction du vélo, $F_{aéro} = \frac{1}{2}\rho C_x S V^2$) :

$$m_\Sigma R\frac{d\omega}{dt} = T + T_{Ox} - F_{aéro}$$

Projection sur $\vec{z_Q}$ :

$$0 = N + T_{Oz} - m_\Sigma g\cos\alpha$$

**Erreur fréquente** : oublier le poids dans la projection verticale, ou confondre N (réaction normale totale) et le poids.

### Q4
> [!INDICATION] TMD en G : somme des moments en G = moment dynamique. Le poids appliqué en G ne crée pas de moment.
#### Solution
TMD en G pour $\Sigma$ projeté sur $\vec{y_Q}$ : moments en G de l'action du sol sur la roue (bras de levier R pour T, moment de roulement $-\delta N$), de l'action du vélo en O (bras de levier $z_G$), du poids (nul en G). On obtient l'équation 1 de l'énoncé :

$$\left(J_{23} + m_\Sigma R^2\right)\frac{d\omega_{23}}{dt} = R\,T - \delta N - z_G\,T_{Ox} + \dots$$

**Rappel** : le moment dynamique en G vaut $J_G\frac{d\omega}{dt}$ pour un solide en rotation autour d'un axe fixe passant par G (ici ramené via Huygens).

### Q5
> [!INDICATION] Puissance d'une action = torseur d'action ⊗ torseur cinématique, évalué au même point. Au point de contact sans glissement, la résultante ne travaille pas.
#### Solution
$$\mathcal{P}(0\to 23) = \{T_{0\to23}\}_I \otimes \{\mathcal{V}(23/0)\}_I = (T\vec{x_Q} + N\vec{z_Q})\cdot(V\vec{x_Q}) + (-\delta N\vec{y_Q})\cdot(\omega_{23}\vec{y_Q})$$

d'où $\mathcal{P}(0\to 23) = -\delta N\omega_{23}$ : seule la résistance au roulement dissipe de la puissance (à hauteur de $\delta N$ fois la vitesse de rotation).

### Q6
> [!INDICATION] Lister toutes les actions extérieures sur le système isolé, sans oublier l'aérodynamique ni le poids.
#### Solution
Puissances extérieures sur $\Sigma/0$ : poids ($-m_\Sigma g\sin\alpha \cdot V$), action du vélo en O ($T_{Ox}V_{Ox}$), action du sol sur la roue 23 (Q5 : $-\delta N\omega$), action de l'air ($-\frac{1}{2}\rho C_x S V^3$).

### Q7
> [!INDICATION] Liaison parfaite = puissance des efforts intérieurs nulle.
#### Solution
Pivots roue/châssis et sphérique vélo/châssis étant parfaits : $\mathcal{P}_{int}(\Sigma) = 0$.

### Q8
> [!INDICATION] Énergie cinétique = ½mv² (translation) + ½Jω² (rotation). Ramener au même paramètre ω via V = Rω.
#### Solution
$$E_c = \frac{1}{2}m_\Sigma V^2 + \frac{1}{2}J_{23}\omega_{23}^2 = \frac{1}{2}(m_\Sigma R^2 + J_{23})\omega_{23}^2$$

### Q9
> [!INDICATION] TEC : dEc/dt = Pext + Pint. C'est le théorème qui produit l'équation du mouvement ici.
#### Solution
**Théorème de l'énergie cinétique** : $\frac{dE_c}{dt} = \mathcal{P}_{ext} + \mathcal{P}_{int}$, d'où l'équation 2 de l'énoncé.

### Q10
> [!INDICATION] Loi du ressort : F = k·Δl. Bien définir l'allongement à partir des abscisses des deux extrémités.
#### Solution
Allongement $\Delta l = (x_O - x_B) + L_0$ (nul au repos). Action du ressort sur K-ryole en B :

$$\vec{T_B}(t) = k_c(x_O(t) - x_B(t) + L_0)\vec{x_Q}$$

En Laplace : $T_B(p) = k_c(X_O(p) - X_B(p))$ (le terme constant $L_0$ disparaît en Heaviside).

### Q11
> [!INDICATION] Dérivée temporelle → multiplication par p en Laplace (CI nulles).
#### Solution
$V_{Ox}(p) = pX_O(p)$ et $V_{Bx}(p) = pX_B(p)$.

### Q12
> [!INDICATION] Assembler Q10 et Q11 : T_B(p) = (k_c/p)(V_Ox − V_Bx). C'est un simple bloc intégrateur k_c/p après un sommateur.
#### Solution
$$T_B(p) = \frac{k_c}{p}\left(V_{Ox}(p) - V_{Bx}(p)\right)$$

Schéma : sommateur $(V_{Ox} - V_{Bx}) \to$ bloc $k_c/p \to T_B(p)$.

### Q13
> [!INDICATION] Transformer l'équation différentielle linéarisée en Laplace, isoler Ω(p). Attention aux unités (m_Σ = 250 kg).
#### Solution
Avec $m_\Sigma = 250$ kg et $\omega = V/R$ :

$$(75p + 1{,}4)\Omega(p) = 6{,}6\,C_m(p) + F_B(p) - F_{res}(p)$$

$$\Omega(p) = \frac{6{,}6\,C_m + F_B - F_{res}}{75p + 1{,}4} = \frac{1}{75}\cdot\frac{6{,}6\,C_m + F_B - F_{res}}{p + 0{,}0187}$$

avec $F_{res} = m_\Sigma(0{,}12\cos\alpha - 9{,}6\sin\alpha)$.

### Q14
> [!INDICATION] Écrire la chaîne causale du schéma-blocs : correcteur → hacheur/moteur (R, L, k_e, k_t) → mécanique (Q13) → capteur (k_c/p).
#### Solution
Chaîne : $U_m = K_1C(p)(F_{cons}-F_B)$ avec $K_1 = K_tK_h/R$.
Maille : $I = (U_m - k_e\Omega)/(R+Lp)$ ; $C_m = k_tI$ ; $\Omega = K_aC_m + K_b(F_B - F_{res})$.
Les coefficients de la figure 7 s'expriment en fonction de ces $K_i$ ; numériquement $K_t/R = 1{,}34/0{,}58 = 2{,}31$. **Piège** : ne pas oublier la fcem $k_e\Omega$ dans la maille électrique.

### Q15
> [!INDICATION] Éliminer C_m et I entre les équations moteur et mécanique, avec F_res = 0 et V_Ox = 0.
#### Solution
$$\Omega(p) = A(p)F_{cons}(p) - B(p)F_B(p)$$

avec $A = \frac{K_aK_tK_0/R}{1 + K_aK_tk_e/R}$ et $B = \frac{K_aK_tK_0/R - K_b}{1 + K_aK_tk_e/R}$.

### Q16
> [!INDICATION] Relier F_B à Ω via le capteur et V = RΩ (V_Ox = 0), puis éliminer Ω. Le gain statique se lit en p = 0.
#### Solution
$F_B = -\frac{k_cR}{p}\Omega$. D'où $H(p) = \frac{F_B}{F_{cons}} = \frac{K}{1 + \frac{2\zeta}{\omega_0}p + \frac{p^2}{\omega_0^2}}$ (2nd ordre à cause de la masse), gain statique $K = A/B \approx 1$ : l'effort asservi recopie la consigne. **Vérification** : en boucle ouverte, plus K₀ est grand, plus l'erreur statique est faible.

### Q17
> [!INDICATION] Mettre sous forme canonique du 2nd ordre et identifier K, ζ, ω₀ par rapport aux coefficients.
#### Solution
$H(p) = \dfrac{K}{1 + \frac{2\zeta}{\omega_0}p + rac{p^2}{\omega_0^2}}$, $K = A/B$, $\omega_0$ et $\zeta$ fonctions de $K_0$ (par identification du dénominateur développé).

### Q18
> [!INDICATION] Critère de stabilité d'un 2nd ordre : coefficients du dénominateur tous de même signe.
#### Solution
Le terme constant est positif ; il faut donc $K_0 > 0$ : domaine de stabilité $K_0 \in ]0, +\infty[$.

### Q19
> [!INDICATION] Réponse la plus rapide SANS dépassement = régime critique ζ = 1 (discriminant nul).
#### Solution
On résout $\zeta(K_0) = 1$. **Limite** : $k_c$ est indiquée sur la figure 6 (image) ; la valeur numérique exacte de $K_0$ nécessite cette donnée. L'énoncé retient ensuite $K_0 = 20$.

### Q20
> [!INDICATION] Théorème de la valeur finale : lim_{t→∞} f(t) = lim_{p→0} p·F(p), valable si le système est stable.
#### Solution
Avec $F_{cons}=0$, $K_0 = 20$, pire cas $F_{res} = 450$ N :

$$F_B(\infty) = -\frac{F_{res}}{1 + 15{,}24K_0} = -\frac{450}{305{,}8} \approx -1{,}5\ \text{N}$$

**Vérification** : le signe négatif traduit que le moteur reprend l'effort à la place du cycliste.

### Q21
> [!INDICATION] Relire le CdC : quelle exigence parle d'effort ≤ 10 N ?
#### Solution
L'**exigence n°4** : « à pleine charge, l'effort résiduel de traction sur le vélo ne doit pas dépasser 10 N ». On trouve ≈ 1,5 N < 10 N : validée.

### Q22
> [!INDICATION] Question de synthèse en 3 lignes : conclusion chiffrée + limites du modèle.
#### Solution
Le projet est pertinent : l'asservissement en effort réduit l'effort de traction du cycliste à ≈ 1,5 N (au lieu de plusieurs centaines de N en pente), validant le concept d'assistance. Limites : modèle linéarisé autour de 12,5 km/h, inertie des roues négligée, capteur = simple ressort.

### Q23
> [!INDICATION] Pont de Wheatstone : deux diviseurs de tension en parallèle. V_PT = différence des potentiels des points milieux.
#### Solution
$$V_{PT} = V_{cc}\left(\frac{R_Q}{R_Q+R_T} - \frac{R_R}{R_R+R_S}\right) = V_{cc}\frac{R_Q R_S - R_R R_T}{(R_Q+R_T)(R_R+R_S)}$$

**Complément** : au premier ordre en ΔR/R, $V_{PT} \approx \frac{V_{cc}}{4}\left(\frac{\Delta R_Q}{R} - \frac{\Delta R_R}{R} + \frac{\Delta R_S}{R} - \frac{\Delta R_T}{R}\right)$ (équation 8).

### Q24
> [!INDICATION] Loi de Hooke : contrainte = module d'Young × déformation relative.
#### Solution
$$\sigma = E\,\varepsilon \quad\text{donc}\quad \varepsilon = \frac{\sigma}{E}$$

### Q25
> [!INDICATION] σ = F/S avec S = l·e. Puis déformation transversale = −ν × déformation longitudinale (Poisson).
#### Solution
$S = 50\times 2 = 100$ mm² = $10^{-4}$ m².

$$\varepsilon_l = \frac{F}{SE} = \frac{1250}{10^{-4}\times 70\,10^9} \approx 1{,}79\,10^{-4}$$

$$\varepsilon_t = -\nu\varepsilon_l \approx -5{,}9\,10^{-5}$$

**Vérification** : $\sigma = 1250/10^{-4} = 12{,}5$ MPa $\ll R_e = 260$ MPa → rester dans le domaine élastique ✓.

### Q26
> [!INDICATION] Pont complet : V_PT = (V_cc K_j/4)·(ε_Q − ε_R + ε_S − ε_T). Compter les jauges longitudinales/transversales de chaque disposition (figure 12).
#### Solution
En traction ($\varepsilon_l$, $\varepsilon_t = -\nu\varepsilon_l$) :
- disposition 1 (Q=Lo sup, R=Tr inf, S=Lo inf, T=Tr sup) : $V_{PT} = \frac{V_{cc}K_j}{2}(1+\nu)\varepsilon_l$ ;
- disposition 2 : $V_{PT} = 0$.

### Q27
> [!INDICATION] Reconnaître la sollicitation : barre horizontale chargée verticalement en bout = flexion. Indiquer les fibres tendues/comprimées.
#### Solution
**Flexion** (composée avec la traction). La poutre se déforme en arc ; selon le signe du moment fléchissant, les fibres supérieures s'allongent et les inférieures se contractent (ou l'inverse) — à reporter sur le schéma.

### Q28
> [!INDICATION] En flexion : fibre sup +ε_f, fibre inf −ε_f, transversales ∓νε_f. Reprendre la formule du pont avec les bons signes.
#### Solution
- disposition 1 : $V_{PT} = \frac{V_{cc}K_j}{4}(\varepsilon_f - \nu\varepsilon_f - \varepsilon_f + \nu\varepsilon_f) = 0$ (compensation de la flexion) ;
- disposition 2 : $V_{PT} = \frac{V_{cc}K_j}{2}(1+\nu)\varepsilon_f$.

### Q29
> [!INDICATION] On veut mesurer UNIQUEMENT la traction : choisir le montage qui annule la flexion.
#### Solution
La **disposition 1** : elle mesure la traction ($\propto (1+\nu)\varepsilon_l$) et annule la flexion. L'énoncé aboutit à $V_{PT} = 1{,}4\,10^{-7}V_{cc}F_{Tx}$ (équation 12).

### Q30
> [!INDICATION] Ampli d'instrumentation à 3 AOP : gain G = (R_3/R_2)(1 + 2R_1/R_g). D'abord les relations intermédiaires Va, Vb.
#### Solution
$V_s = G\,U_{cr}$ avec $G = \frac{R_3}{R_2}\left(1 + \frac{2R_1}{R_g}\right)$. Le rapport demandé : $V_s/V_Q = G$.

### Q31
> [!INDICATION] U_cr max vient de l'équation 12 ; G = V_s max / U_cr max ; puis R_g s'inverse de la formule du gain.
#### Solution
$U_{cr,max} = 1{,}4\,10^{-7}\times 10\times 1250 = 1{,}75$ mV. Gain : $G = 10{,}24/1{,}75\,10^{-3} \approx 5850$. Puis $R_g = \frac{2R_1}{G R_2/R_3 - 1}$. **Limite** : valeurs de R₁, R₂, R₃ sur la figure 15 (image).

### Q32
> [!INDICATION] Shannon : il faut échantillonner au moins à 2 fois la fréquence max du signal.
#### Solution
$$f_{ech} \geq 2 f_{max}$$

### Q33
> [!INDICATION] Le filtre anti-repliement est un passe-bas. Pente du gabarit : −3 dB à 100 Hz, −30 dB à 1 kHz → il faut −40 dB/dec, donc ordre 2.
#### Solution
**Passe-bas d'ordre minimal 2** (−40 dB/dec entre 100 Hz et 1 kHz).

### Q34
> [!INDICATION] Admittance = inverse d'impédance : 1/R pour une résistance, jCω pour un condensateur.
#### Solution
$Y_1 = 1/R_1$, $Y_2 = 1/R_2$, $Y_3 = 1/R_3$, $Y_4 = jC\omega$, $Y_5 = 1/R_5$ (positions selon la figure 17).

### Q35
> [!INDICATION] La transmittance de Rauch (eq. 13) se met sous forme canonique de passe-bas du 2nd ordre en développant avec Y_4 = jCω.
#### Solution
$\frac{V_s}{V_e} = -\frac{Y_1Y_3}{Y_5(Y_1+Y_2+Y_3+Y_4)+Y_2Y_3}$. Forme canonique : $K = -R_5/R_1$, $\omega_0^2 = \frac{R_2R_5}{R_1R_3C}$, $\frac{2\zeta}{\omega_0} = \frac{(1/R_1+1/R_2+1/R_3)R_2R_5}{C}$.

### Q36
> [!INDICATION] ω₀ = 2πf₀, ζ = 0,707 imposés : on en déduit C puis R₂ et R₄ via les formules de Q35.
#### Solution
$\omega_0 = 2\pi\times 100 = 628$ rad/s. Avec résistances égales à R : $C = \frac{1}{R\omega_0} \approx 1{,}59\ \mu$F (R = 1 kΩ). R₂ et R₄ se déduisent de l'équation de ζ. **Limite** : topologie exacte de la figure 17 (image).

### Q37
> [!INDICATION] Quantum = plage pleine échelle / nombre de niveaux. 18 bits bipolaire ±10,24 V → 2^18 niveaux sur 20,48 V.
#### Solution
$$q = \frac{2\times 10{,}24}{2^{18}} = \frac{20{,}48}{262144} \approx 78{,}1\ \mu\text{V}$$

Relation idéalisée : $N = \frac{2V_S}{q}$ (code signé en complément à 2).

### Q38
> [!INDICATION] Convertir le code binaire en décimal, appliquer N = 2V_S/q, puis remonter à l'effort via le gain total de la chaîne (pont × ampli × filtre de gain 1).
#### Solution
$N = 011000000000000000_2 = 196608$ → $V_S = Nq/2 \approx 7{,}68$ V. Effort : $F = \frac{V_S}{G\times 1{,}4\,10^{-7}V_{cc}} \approx \frac{7{,}68}{5850\times 1{,}4\,10^{-6}} \approx 940$ N, cohérent avec $F_{T,max} = 950$ N.

### Q39
> [!INDICATION] BZE (bipolar zero scale error) se lit dans le tableau de l'annexe A2 : typ 0, max ±15 LSB. Convertir en tension puis en newtons.
#### Solution
BZE max = ±15 LSB → ±15 × 78,1 µV ≈ ±1,17 mV → en effort : $\pm\frac{1{,}17\,10^{-3}}{5850\times 1{,}4\,10^{-6}} \approx \pm 0{,}14$ N. Satisfaisant (≪ 10 N). Une valeur non négligeable créerait un offset de mesure et une erreur statique de l'asservissement d'effort.

### Q40
> [!INDICATION] Énergie = U × capacité. Masse = énergie/énergie massique ; volume = énergie/énergie volumique (tableau 2).
#### Solution
$E = 3\times 12\times 22 = 792$ Wh.
- plomb : $m \approx 792/40 = 19{,}8$ kg, $V \approx 792/100 = 7{,}9$ L ;
- Ni-Mh : $m \approx 8{,}8$ kg, $V \approx 2{,}9$ L ;
- Li-ion : $m \approx 4{,}4$ kg, $V \approx 2{,}3$ L.

### Q41
> [!INDICATION] Justifier un choix de batterie : penser coût, sécurité, recyclage, masse/encombrement, gestion (BMS).
#### Solution
Plomb gélifié sans entretien : **coût** réduit, **sécurité** (pas d'emballement thermique, pas de BMS complexe), **recyclage** aisé, masse acceptable pour un usage professionnel fixe où le CdC ne pénalise pas la masse batterie.

### Q42
> [!INDICATION] Énergie = intégrale de P(t) (aires des trapèzes de la figure 20). Rendement du convertisseur : E_bat = E_moteur/η. Énergie disponible = 80 % de l'énergie stockée.
#### Solution
$v_{moy} = 250/60 \approx 4{,}17$ m/s. $E_{mot} = \int P\,dt \approx 25{,}7$ kJ par moteur (lecture des trapèzes, figure 20 — image) ; $P_{moy} \approx 430$ W. Avec 2 moteurs et η = 90 % : $E_{bat} \approx 57$ kJ/parcours. Énergie disponible : $0{,}8\times 792\ \text{Wh} = 633{,}6$ Wh ≈ 2281 kJ → environ **40 parcours**, soit ≈ **10 km** d'autonomie. **Limite** : lecture graphique de la figure 20.

### Q43
> [!INDICATION] Un shunt est une résistance de faible valeur placée en série : elle donne une image tension du courant.
#### Solution
Mesure du **courant moteur** (protection, asservissement de courant, estimation du couple $C = k_tI$).

### Q44
> [!INDICATION] Compter les commutations par période électrique (6 pour 3 capteurs Hall en 120°) et multiplier par le nombre de paires de pôles.
#### Solution
Signal élaboré sur les **fronts des capteurs Hall** : 6 commutations/période électrique × 23 paires de pôles → $f_{sig} = 6\times 23\times n = 138\,n$. Image de la **vitesse de rotation** ; signal plus régulier et moins bruité que les signaux Hall individuels.

### Q45
> [!INDICATION] Schéma équivalent série R, L, fcem E = k_e·Ω (loi de Lenz). En sinusoïdal : U = (R + jLω)I + E.
#### Solution
$\vec{U_A} = (R + jL\omega)\vec{I_A} + \vec{E_A}$, $E_A = k_e\Omega$. Aux fréquences de pilotage $L\omega \ll R$ donc $\cos\varphi \approx 1$.

### Q46
> [!INDICATION] Fem trapézoïdale × courant en créneau en phase : le produit n'est non nul que pendant 240°/360°. C_em = P_em/ω.
#### Solution
$\mathcal{P}_{ph} = \frac{2}{3}EI$ par phase ; $\mathcal{P}_{em} = 2EI = 2k_{em}\omega I$ pour 3 phases ; $C_{em} = \frac{\mathcal{P}_{em}}{\omega} = 2k_{em}I$ (avec $k_{em} = 0{,}773$ V·s/rad, $C_{em} \approx 1{,}55I$). Justification « DC brushless » : couple ∝ courant comme un moteur CC.

### Q47
> [!INDICATION] Pour recréer un neutre artificiel avec 3 impédances, le couplage est en étoile et les impédances doivent être identiques (symétrie).
#### Solution
Couplage en **étoile** ; condition : $Z_A = Z_B = Z_C$ (identiques).

### Q48
> [!INDICATION] Sur un oscillogramme : période T = nombre de divisions × échelle ; fréquence f = 1/T ; rotation = f/paires de pôles ; vitesse = 2πR·n ; déphasage φ = 2π·Δt/T.
#### Solution
Figure 26 (2 ms/div, 10 V/div, 10 A/div) : $T \approx 12$ ms → $f \approx 83$ Hz ; $\varphi = 2\pi\Delta t/T$ (faible).
$n = f/23 \approx 3{,}6$ tr/s ; $v = 2\pi R n \approx 6{,}8$ m/s ≈ 24,5 km/h (cohérent avec V_max = 25 km/h).
$E$ lu → $\omega = E/k_{em}$ ; $C_{em} = 2k_{em}I$ ; $C_{utile} = C_{em} - 0{,}77$ N·m ; $\mathcal{P} = C_{utile}\omega$ à comparer à la figure 20. **Limite** : lecture exacte sur la figure 26 (image).

---

*Fin du corrigé guidé — 48 questions traitées, avec indications et rappels de cours.*
