# CCINP MP — Sciences industrielles 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Sciences industrielles du concours CCINP, filière MP, session 2024 (épreuve MP7SI, mutualisée avec E3A-Polytech, **durée 4 h**). Le sujet (13 pages + annexes, document réponse de 8 pages) étudie le **robot Skypod** de la société Exotec : système automatisé de préparation de commandes en entrepôt — un robot à deux roues motrices se déplace au sol dans les allées, puis se soulève verticalement le long de racks grâce à quatre pignons engrenant sur des chaînes tendues, pour saisir/déposer des bacs sur des étagères.

**Découpage et notions mobilisées** — cinq parties indépendantes, **43 questions** :

- **Partie I — Déroulement d'une préparation de commande (Q1)** : lecture de diagramme d'état (machine de Mealy/Moore), chronogrammes d'ordres moteurs, durées discrètes ;
- **Partie II — Trajectoire au sol (Q2–Q8)** : cinématique du solide (champ des vitesses, composition des mouvements), roulement sans glissement, modèle de véhicule à deux roues motrices (différentiel), profil en trapèze ;
- **Partie III — Sollicitation en mouvement vertical (Q9–Q16)** : énergie cinétique (théorème de König), inertie équivalente ramenée sur un arbre, puissances des actions mécaniques, théorème de l'énergie cinétique, chaîne de transmission poulie-courroie + pignon-chaîne, puissance d'un moteur ;
- **Partie IV — Asservissement de l'assiette (Q17–Q33)** : statique du solide (moments, glisseurs), machine à courant continu (équations, schéma-blocs, fonction de transfert du 2nd ordre), asservissement différentiel à deux moteurs, FTBF/FTBO, diagrammes de Bode, marges de stabilité, correcteurs PI et à avance de phase ;
- **Partie V — Choix d'itinéraire (Q34–Q43, informatique commune)** : graphes non orientés en liste d'adjacence (dictionnaire de tuples), distance euclidienne, algorithme glouton, parcours en largeur avec obstacles dynamiques, complexité, reconstruction de plus court chemin.

**Difficulté et gestion du temps** : 4 h pour 43 questions, avec un DR à compléter tout au long — les parties II, III et V.1–V.2 rapportent des points sûrs (calculs directs, code court) ; la partie IV (asservissement) est la plus longue, à mener méthodiquement (schéma-blocs → FT → Bode → correcteur). Questions à ne pas manquer : Q2–Q7 (cinématique directe), Q9–Q13 (formules guidées), Q18–Q19 (statique), Q24, Q27, Q29 (résultats attendus courts), Q34–Q37 (Python), Q41 (tableau de temps d'accès).

**Limite de la source** : extraction texte sans OCR ; les figures et DR graphiques (chronogramme, profil de vitesse, courbes de Bode/indicielle, schémas-blocs à compléter, grilles) sont des images. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir la revue).

## Partie I — Déroulement d'une préparation de commande

Cette partie fait lire le diagramme d'état du DR1 et construire le chronogramme des ordres moteurs pour un scénario de prise de bac. **Rappel de cours** : un ordre M_xxx vaut +1/−1/0 (marche avant/arrière/arrêt) ; les capteurs de fin de course (Bras_sorti, Fourche_rentrée…) passent à 1 quand la position est atteinte ; le temps est discrétisé par pas Δt.

### Q1
> [!INDICATION]
> Le scénario est donné étape par étape : traduisez chaque étape en ordre moteur (tableau 1) et en durée. Les durées de rentrée/sortie des bras et de la fourche sont fixées (2Δt) ; pour le vertical, la vitesse est GV = 5/Δt cm/s (5 cm par Δt) en rapide et PV = GV/2 en lent.

> [!INDICATION]
> Les seuils d'altitude du diagramme d'état sont etag·40 − 15, etag·40 − 5, etag·40 + 5, 15 et 0 (en cm) ; avec etag = 1 : 25, 35, 45, 15, 0. Durée d'un déplacement = distance/vitesse.

#### Solution
Chronogramme (M_RoueG = M_RoueD, etc.) :

| Intervalle | Durée | M_Roue | M_Bras | M_Pignon | M_Fourche | alt_courante | Capteurs |
|---|---|---|---|---|---|---|---|
| t0 → t1 | 1Δt | 0 | 0 | 0 | 0 | 0 | réception à t0 |
| t1 → t3 | 2Δt | +Vmax | 0 | 0 | 0 | 0 | arrivée à pos_finale à t3 |
| t3 → t5 | 2Δt | 0 | +1 | 0 | 0 | 0 | Bras_sorti = 1 à t5 |
| t5 → t10 | 5Δt | 0 | 0 | +GV | 0 | 0 → 25 | montée rapide |
| t10 → t14 | 4Δt | 0 | 0 | +PV | 0 | 25 → 35 | montée lente (prise) |
| t14 → t16 | 2Δt | 0 | 0 | 0 | +1 | 35 | Fourche_sortie = 1 à t16 |
| t16 → t20 | 4Δt | 0 | 0 | +PV | 0 | 35 → 45 | bac soulevé |
| t20 → t22 | 2Δt | 0 | 0 | 0 | −1 | 45 | Fourche_rentrée = 1 à t22 |
| t22 → t28 | 6Δt | 0 | 0 | −GV | 0 | 45 → 15 | descente rapide |
| t28 → t34 | 6Δt | 0 | 0 | −PV | 0 | 15 → 0 | alt = 0 à t34 |
| t34 → t36 | 2Δt | −Vmax | 0 | 0 | 0 | 0 | retour au départ, puis 0 |

Justification des durées : 25 cm à 5 cm/Δt = 5Δt ; 10 cm à 2,5 cm/Δt = 4Δt ; 30 cm à 5 cm/Δt = 6Δt ; 15 cm à 2,5 cm/Δt = 6Δt ; bras et fourche : 2Δt. Le tracé sur la grille du DR (image) place les transitions à ces instants.

> [!METHODE]
> Chronogramme de machine d'état : traduire l'énoncé en tableau (ordre, durée, état des capteurs) avant de tracer ; chaque transition d'état correspond à un front de capteur.

#### Compléments de cours — Partie I (comportement séquentiel)

**Diagramme d'état.** Le comportement du robot est décrit par des états (déplacement au sol, déplacement vertical dans les racks) et des transitions étiquetées `when (condition)` / `entry / action` / `exit / action`. Les ordres moteurs (tableau 1) sont des variables de sortie discrètes : M_RoueG/D ∈ [−Vmax, Vmax] (consigne de vitesse des roues), M_BrasG/D ∈ {−1, 0, +1}, M_PignonG/D ∈ {−GV, −PV, 0, +PV, +GV}, M_Fourche ∈ {−1, 0, +1}. Les capteurs de fin de course (BrasG_sorti, Fourche_rentrée…) valent 1 quand la position est atteinte. **Durée d'une action à vitesse constante** : distance/vitesse, exprimée en nombre de pas Δt (GV = 5/Δt cm·s⁻¹ signifie 5 cm parcourus par pas de temps ; PV = GV/2 en parcourt 2,5).

## Partie II — Trajectoire du robot en phase de déplacement au sol

Cette partie établit le modèle cinématique du châssis à deux roues motrices. **Rappel de cours** : roulement sans glissement au point de contact I : V(I ∈ solide/0) = 0 ; composition des vitesses V(I ∈ 2/0) = V(I ∈ 1/0) + V(I ∈ 2/1) avec V(I ∈ 2/1) = Ω(2/1) ∧ AI. Ici y0 est la verticale, le châssis tourne autour de y0 (θ10 = (x0,x1)), les roues autour de l'axe latéral z1.

### Q2
> [!INDICATION]
> Exprimer V(I ∈ 1/0) par le champ des vitesses du châssis (translation V x1 + rotation ω10 y1), avec O1I = −(L/2) z1 − R y1 ; exprimer V(I ∈ 2/1) = ω21 z1 ∧ (−R y1).

> [!INDICATION]
> Écrire la condition de roulement sans glissement en I et projeter sur x1.

#### Solution
V(I ∈ 1/0) = (V − (L/2)ω10) x1 et V(I ∈ 2/1) = R ω21 x1 ; V(I ∈ 2/0) = 0 donne :

$$
\boxed{V(t) = \frac{L}{2}\,\omega_{10}(t) - R\,\omega_{21}(t)}
$$

### Q3
> [!INDICATION]
> Même démarche en J, avec O1J = +(L/2) z1 − R y1 (le signe du bras de levier change).

#### Solution
$$
\boxed{V(t) = -\frac{L}{2}\,\omega_{10}(t) - R\,\omega_{31}(t)}
$$

### Q4
> [!INDICATION]
> Soustraire les deux relations pour éliminer V, puis reporter pour obtenir V.

#### Solution
$$
\boxed{\omega_{10}(t) = \frac{R}{L}\big(\omega_{21}(t) - \omega_{31}(t)\big)}
$$

$$
\boxed{V(t) = -\frac{R}{2}\big(\omega_{21}(t) + \omega_{31}(t)\big)}
$$

> [!METHODE]
> Modèle « deux roues motrices » : V = −R(ωg + ωd)/2 (moyenne) et ω10 = R(ωg − ωd)/L (différence) — c'est le différentiel. À retenir.

### Q5
> [!INDICATION]
> Trajectoire rectiligne ⇔ le châssis ne tourne pas (ω10 = 0). En déduire la relation entre ω21 et ω31, puis ωmoy = −V/R avec V = 2 m/s et R = 150 mm.

#### Solution
ω10 = 0 ⇒ ω21 = ω31 = ωmoy, et :

$$
\boxed{\omega_{moy} = -\frac{V}{R} = -\frac{2}{0{,}150} \approx -13{,}3\ \text{rad}\cdot\text{s}^{-1}}
$$

### Q6
> [!INDICATION]
> Dans le virage, la loi imposée est ω21 = −ω31 ; réinjecter dans l'expression de ω10 de Q4.

#### Solution
$$
\boxed{\omega_{10}(t) = \frac{2R}{L}\,\omega_{21}(t)}
$$

### Q7
> [!INDICATION]
> Un virage de 90° = π/2 rad correspond à l'aire sous la courbe ω10(t). Le profil est un trapèze : monte de 0 à ω10max à accélération γ10 (phase 1), palier (phase 2), redescend à 0 (phase 3, symétrique). Avec t1 = 0, exprimer t2 et t4 − t3 par ω10max/γ10, puis écrire l'aire.

#### Solution
t2 − t1 = t4 − t3 = ω10max/γ10 ; aire du trapèze = ω10max(t3 − t2) + ω10max²/γ10 = π/2, d'où :

$$
\boxed{t_2 = \frac{\omega_{10max}}{\gamma_{10}}}
$$

$$
\boxed{t_3 = \frac{\pi}{2\,\omega_{10max}}}
$$

$$
\boxed{t_4 = \frac{\pi}{2\,\omega_{10max}} + \frac{\omega_{10max}}{\gamma_{10}}}
$$

### Q8
> [!INDICATION]
> L'aire sous ω10(t) est fixée (π/2) : que devient la forme de la trajectoire quand ω10max augmente ? Penser au rayon de courbure V/ω10.

#### Solution
Plus ω10max est grand, plus les phases transitoires sont courtes et plus la trajectoire se rapproche du **quart de cercle** de rayon V/ω10max (virage serré) ; plus ω10max est faible, plus le virage s'étale en une grande boucle (figures 13/14 : de 0,5 à 3 rad/s, la boucle rétrécit ; la trajectoire circulaire est la limite ω10max → ∞). Compromis rayon/temps de virage.

#### Compléments de cours — Partie II (cinématique au sol)

**Composition des vitesses et roulement sans glissement.** Pour un solide 2 en contact avec le sol 0 en I, avec un intermédiaire 1 (châssis) : V(I ∈ 2/0) = V(I ∈ 1/0) + V(I ∈ 2/1), où V(I ∈ 1/0) = V(O1 ∈ 1/0) + Ω(1/0) ∧ O1I (champ des vitesses) et V(I ∈ 2/1) = Ω(2/1) ∧ AI. La condition de roulement sans glissement est V(I ∈ 2/0) = 0 : elle exprime que le point de contact a une vitesse nulle (le solide « roule » sans glisser).

**Modèle « deux roues motrices » (différentiel).** En notant ωg et ωd les vitesses des roues gauche et droite (rayon R, voie L) : la vitesse d'avance vaut la moyenne V = −R(ωg + ωd)/2 et la vitesse de lacet la différence rapportée à la voie, ω10 = R(ωg − ωd)/L. En ligne droite ωg = ωd ; en virage sur place ωg = −ωd. C'est exactement le rôle d'un différentiel.

**Profil en trapèze.** Pour un déplacement d'angle Δθ = π/2 avec accélération angulaire maximale γ10 : le profil de vitesse angulaire en trapèze (montée, palier, descente symétriques) a pour aire Δθ ; la montée dure ωmax/γ10. L'aire sous la courbe ω(t) est l'angle parcouru — c'est le lien clé entre chronogramme de vitesse et angle de virage.

## Partie III — Sollicitation du robot en mouvement vertical

Cette partie dimensionne la motorisation de la montée verticale. **Rappel de cours** : théorème de König Ec = ½ m V(G)² + ½ J ω² ; roulement sans glissement pignon/chaîne fixe : va = Rp ωpignon et puissance de la chaîne nulle (point de contact immobile) ; TEC : dEc/dt = Pext + Pint.

### Q9
> [!INDICATION]
> S est en translation de vitesse va y0 ; quelles pièces de S tournent, autour de quel axe, à quelle vitesse ? (moteurs ±ωm1, arbres et pignons ±ω51).

#### Solution
$$
\boxed{E_c(S/R_0) = \frac{1}{2}\,m_S\,v_a^2 + J_m\,\omega_{m1}^2 + (J_r + J_p)\,\omega_{51}^2}
$$

### Q10
> [!INDICATION]
> Roulement sans glissement du pignon (rayon primitif Rp) sur la chaîne fixe → va = Rp ω51 ; la courroie lie les poulies : Rm ωm1 = Rr ω51.

#### Solution
$$
\boxed{v_a(t) = R_p\,\frac{R_m}{R_r}\,\omega_{m1}(t)}
$$

### Q11
> [!INDICATION]
> Écrire Ec sous la forme ½ Jeq ωm1² en remplaçant va et ω51 par Q10.

#### Solution
$$
\boxed{J_{eq} = J_m + \left(m_S R_p^2 + J_r + J_p\right)\frac{R_m^2}{R_r^2}}
$$

### Q12
> [!INDICATION]
> Bilan des puissances : poids (−mS g va) ; chaînes (roulement sans glissement sur chaîne fixe → puissance nulle) ; couples moteurs (deux moteurs, 2 Cm ωm1) et frottements (2 Cf ω51) comme puissances intérieures. Exprimer le tout avec ωm1 seul.

#### Solution
$$
\boxed{\mathcal{P} = \omega_{m1}\left[2C_m - m_S g R_p\frac{R_m}{R_r} - 2C_f\frac{R_m}{R_r}\right]}
$$

### Q13
> [!INDICATION]
> TEC : dEc/dt = P avec Ec = ½ Jeq ωm1² ; identifier et diviser par 2ωm1 pour isoler Cm.

#### Solution
$$
\boxed{C_m(t) = \frac{1}{2}\left(J_{eq}\,\dot\omega_{m1} + m_S g R_p\frac{R_m}{R_r}\right) + C_f\frac{R_m}{R_r}}
$$

> [!PIEGE]
> Ne pas oublier que les deux moteurs participent (d'où le facteur ½) et que la puissance des chaînes est nulle (pas de terme en chaîne dans le bilan).

### Q14
> [!INDICATION]
> ωm1 = va/Rp (car Rm = Rr = 30 mm). Le profil de vitesse de la figure 21 est un trapèze symétrique (montée 0→t3, descente t3→tf : accélération 2 s, palier 6 s, décélération 2 s) ; ωm1max = vmax/Rp.

#### Solution
ωm1max = 2/0,038 ≈ 52,6 rad/s ; tracé sur le DR : rampe 0 → +52,6 (0→t1), palier +52,6 (t1→t2), rampe → 0 (t2→t3), rampe → −52,6 (t3→t4), palier −52,6 (t4→t5), rampe → 0 (t5→tf). (Forme exacte du profil lue sur la figure 21, image.)

### Q15
> [!INDICATION]
> Cf est de signe opposé à ωm1 et de valeur absolue 1 N·m : tracer un créneau.

#### Solution
Cf = −1 N·m sur 0 → t3 (montée, ωm1 > 0), Cf = +1 N·m sur t3 → tf (descente, ωm1 < 0), Cf = 0 à l'arrêt.

### Q16
> [!INDICATION]
> P = Cm ωm1 est maximale quand Cm et ωm1 sont simultanément maximaux : fin de la première accélération (t = t1). Données : Jeq = 1,14·10⁻¹ kg·m², mS = 78 kg, Rp = 38 mm, Cf = 1 N·m, vmax = 2 m/s, t1 = 2 s. Comparer à 2 000 W (exigence 1.3.3).

#### Solution
ωm1'(t1) = (vmax/t1)/Rp ≈ 26,3 rad/s² ; Cm(t1) = ½(0,114×26,3 + 78×9,81×0,038) + 1 ≈ 17,0 N·m ; ωm1max ≈ 52,6 rad/s :

$$
\boxed{\mathcal{P}_{max} \approx 17{,}0 \times 52{,}6 \approx 9{,}0\times 10^2\ \text{W}}
$$

par moteur (≈ 1,8 kW à deux) < 2 000 W : **le moteur envisagé convient** (marge ≈ 10 %).

#### Compléments de cours — Partie III (énergétique de la montée verticale)

**Énergie cinétique d'un ensemble en translation.** Théorème de König : Ec(S/R0) = ½ mS V(G)² + Σ ½ Ji ωi² (les rotations internes autour d'axes passant par les centres d'inertie). Ici tout S translate à va y0 et seules les pièces tournantes (moteurs, arbres, pignons) ont une énergie de rotation propre, autour d'axes parallèles à z0.

**Inertie équivalente ramenée sur un arbre.** Si toutes les vitesses se déduisent de ωm1 (va = k ωm1, ω51 = (Rm/Rr) ωm1), alors Ec = ½ Jeq ωm1² avec Jeq = Jm + (mS k² + Jr + Jp)(Rm/Rr)² — chaque terme est ramené au carré du rapport de transmission (loi des rapports au carré pour les inerties).

**Théorème de l'énergie cinétique et puissances.** dEc/dt = Pext + Pint. Piège classique ici : la chaîne est **fixe** (tendue le long du rack) et le pignon roule sans glisser dessus, donc le point de contact est immobile dans R0 et la puissance de l'action chaîne→pignon est **nulle**. Le poids fournit −mS g va. Les seuls moteurs de la montée sont les deux couples moteurs (2 Cm ωm1) et les frottements internes (−2 Cf ω51).

**Transmission poulie-courroie + pignon-chaîne.** Courroie sans glissement : Rm ωm1 = Rr ω51 (vitesses de courroie égales aux deux poulies). Pignon roulant sur chaîne fixe : va = Rp ωpignon. D'où va = Rp (Rm/Rr) ωm1.

## Partie IV — Asservissement de l'assiette du robot

Cette partie modélise d'abord la statique de l'inclinaison (IV.1, Q18–Q20) puis construit l'asservissement complet (IV.2, Q21–Q33). **Rappel de cours** : équilibre statique (résultante + moment) ; moteur CC (um = e + Rm im + Lm dim/dt, e = Ke ω, Cm = Kc im, Jeq dω/dt = Cm − Cr − Cf) ; FTBO/FTBF, forme canonique du 2nd ordre, Bode (pentes −20 dB/déc par pôle, −90° par pôle), marges de phase/gain, correcteurs PI et avance de phase (sin ϕmax = (a−1)/(a+1), ωmax = 1/(Tav√a)).

**IV.1 — Modélisation de la motorisation.**

### Q17
> [!INDICATION]
> À partir des quatre équations du moteur, chaîner les blocs : 1/(Rm+Lm p) pour l'induit, ×Kc pour le couple, 1/(Jeq p) pour la mécanique, retour ×Ke pour la f.c.e.m., perturbation −(Cr+Cf) sur le couple.

#### Solution
Schéma-blocs : Um →(−E)→ 1/(Rm+Lm p) → Im → ×Kc → Cm →(−Cr−Cf)→ 1/(Jeq p) → Ωm1, retour Ωm1 → ×Ke → E, d'où :

$$
H_m(p) = \frac{1/K_e}{1 + \frac{R J_{eq}}{K_e K_c}p + \frac{L J_{eq}}{K_e K_c}p^2}
$$

### Q18
> [!INDICATION]
> Équilibre statique de S : résultante verticale Yg + Yd = mS g ; moment en S suivant z0 (α petit) avec les positions horizontales de Cg (Rp − L/2), Cd (Rp + L/2) et GS (xGS).

#### Solution
$$
\boxed{Y_g = m_S g\left(\frac{1}{2} - \frac{x_{GS} - R_p}{L}\right)}
$$

$$
\boxed{Y_d = m_S g\left(\frac{1}{2} + \frac{x_{GS} - R_p}{L}\right)}
$$

> [!PIEGE]
> Cg et Cd sont décalés de Rp par rapport aux centres des pignons (les deux chaînes sont du même côté) : c'est (xGS − Rp) qui intervient, pas xGS seul.

### Q19
> [!INDICATION]
> Couple d'une chaîne verticale sur le pignon = tension × bras de levier Rp ; transmission poulie-courroie de rapport 1 (Rm = Rr).

#### Solution
$$
\boxed{C_r = R_p\,Y_g, \qquad C_{rd} = R_p\,Y_d}
$$

### Q20
> [!INDICATION]
> La f.c.e.m. est proportionnelle à la vitesse (constante Ke). Dans le schéma modifié, la perturbation M(p) = (Cr + p Cf(p))/p est soustrait à Um : c'est un signal de même nature qu'une tension.

#### Solution
$$
\boxed{E(p) = K_e\,\Omega_{m1}(p)}
$$

M(p) est homogène à Um(p) : **unité V·s en Laplace** (V en temporel).

**IV.2 — Mise en place et correction de l'asservissement.**

### Q21
> [!INDICATION]
> Géométrie des petits angles : les pignons Og et Od sont distants de L suivant xr ; quelle relation entre hd − hg et α ?

#### Solution
hd − hg = L α (à petits angles), donc α = (hd − hg)/L : le comparateur forme εc = ε − (hd − hg)/L, avec **+ sur hd et − sur hg** (rétroaction négative).

### Q22
> [!INDICATION]
> Altitude d'un point de pignon = Rp × angle de rotation (roulement sur chaîne fixe) : hd = (Rp/p) Ωm1d. Les vitesses moteurs combinent consigne commune Uv et commande différentielle ± Kadapt εc, moins la perturbation propre.

#### Solution
$$
H_d(p) = \frac{R_p}{p}H_m(p)\big(U_v + K_{adapt}\varepsilon_c - P_d\big)
$$

$$
H_g(p) = \frac{R_p}{p}H_m(p)\big(U_v - K_{adapt}\varepsilon_c - P_g\big)
$$

### Q23
> [!INDICATION]
> α = (hd − hg)/L ; avec Pd = −Pg, les termes en Uv s'éliminent et il reste 2 Kadapt εc (+ perturbation 2 Pg). Identifier Heq dans α = Heq εc.

#### Solution
$$
\boxed{H_{eq}(p) = \frac{2 K_{adapt} R_p}{L\,p}\,H_m(p)}
$$

### Q24
> [!INDICATION]
> FTBF = FTBO/(1+FTBO). Mettre Hm sous la forme (1/Ke)/((1+τ1p)(1+τ2p)) avec τ2 > τ1, puis lire ordre et classe de la FTBF.

#### Solution
Avec Keq = 2 Kadapt Rp/(L Ke) :

$$
H_{eq}(p) = \frac{K_{eq}}{p(1+\tau_1 p)(1+\tau_2 p)}
$$

$$
H_{BO}(p) = \frac{K_{eq}}{p(1+\tau_1 p)(1+\tau_2 p) + K_{eq}}
$$

**Ordre 3, classe 1** → erreur statique nulle et rejet des perturbations en régime permanent.

### Q25
> [!INDICATION]
> Sur les courbes du DR5 (Bode en BO, indicielle en BF, Corr = 1), lire pour chaque exigence 1.3.1 : MP à ω0dB, MG à ω(φ = −180°), BP à 0 dB, Tr5% et dépassement sur l'indicielle, erreur statique en régime permanent.

#### Solution
Méthode : MP > 75° et MG > 10 dB sur le Bode ; BP0dB > 20 rad/s ; Tr5% < 0,1 s et D < 10 % sur l'indicielle ; erreur statique nulle (classe 1, confirmée par la courbe). Avec Corr = 1, la marge de phase et la bande passante sont insuffisantes → correcteurs en Q28–Q33. (Courbes sur les pages 5–6/8 du DR, images non OCRisées : tracés à mettre en place sur le DR.)

### Q26
> [!INDICATION]
> Bode asymptotique de Keq/(p(1+τ1p)(1+τ2p)) : un intégrateur (−20 dB/déc, −90°), puis chaque pôle ajoute −20 dB/déc et −90° à sa pulsation de coupure. Comme τ2 > τ1, 1/τ2 < 1/τ1.

#### Solution
Gain : 20 log Keq, pente −20 dB/déc, −40 dB/déc à partir de 1/τ2, −60 dB/déc à partir de 1/τ1. Phase : −90°, puis −180° à partir de 1/τ2, −270° à partir de 1/τ1.

### Q27
> [!INDICATION]
> Identifier (1+τ1p)(1+τ2p) = 1 + (RJeq/KeKc)p + (LJeq/KeKc)p² : somme et produit des τ, puis équation du 2nd degré. Valeurs : R = 3 Ω, L = 1 mH, Jeq = 1,14·10⁻¹ kg·m², Ke = Kc = 5.

#### Solution
τ1 + τ2 = 1,368·10⁻² s ; τ1τ2 = 4,56·10⁻⁶ s², d'où :

$$
\boxed{\tau_1 \approx 3{,}4\times 10^{-4}\ \text{s}, \qquad \tau_2 \approx 1{,}33\times 10^{-2}\ \text{s}}
$$

### Q28
> [!INDICATION]
> La FTBF est déjà classe 1 (erreur statique nulle). Que manque-t-il ? La marge de phase. Que fait un PI (zéro 1/Ti + intégrateur) ?

#### Solution
Le PI conserve l'intégrateur (classe 1 préservée : erreur statique nulle, rejet des perturbations) et son zéro apporte une avance de phase près de la pulsation de coupure : il augmente la marge de phase sans toucher la précision statique.

### Q29
> [!INDICATION]
> Choisir Ti pour annuler le pôle dominant (le plus lent, τ2) dans la FTBO.

#### Solution
Ti = τ2 ⇒ (1+τ2 p) se simplifie :

$$
\boxed{H_{BO}(p) = \frac{K_{eq} K_p}{p(1+\tau_1 p)}}
$$

classe 1, ordre 2 en boucle ouverte.

### Q30
> [!INDICATION]
> Malgré le PI, la marge de phase visée (75°) n'est pas atteinte à ω0dB : quel correcteur ajoute de la phase sans toucher le gain statique ?

#### Solution
Un correcteur à **avance de phase** (1 + aTav p)/(1 + Tav p), a > 1 : il ajoute ϕmax > 0 autour de ωmax = 1/(Tav√a) et vaut 1 en basse fréquence (précision statique inchangée).

### Q31
> [!INDICATION]
> Placer ωmax = ω0dB visée = 20 rad/s. La phase à apporter ϕmax se lit sur le Bode avec PI (figure 25) : ϕmax = 75° − (180° + φBO,PI(20)). Puis utiliser sin ϕmax = (a−1)/(a+1) (annexe 2).

#### Solution
$$
\boxed{a = \frac{1+\sin\phi_{max}}{1-\sin\phi_{max}}}
$$

(ϕmax lu graphiquement sur la figure 25, image non OCRisée.)

### Q32
> [!INDICATION]
> ωmax = 1/(Tav√a) (annexe 2) avec ωmax = 20 rad/s.

#### Solution
$$
\boxed{T_{av} = \frac{1}{20\sqrt{a}}}
$$

### Q33
> [!INDICATION]
> Sur la simulation de la figure 25 (réponses indicielle selon Kp), retenir le plus grand Kp tel que D ≤ 10 % et Tr5% ≤ 0,1 s. Quelles exigences sont alors observables ?

#### Solution
On retient la plus grande valeur de Kp compatible avec dépassement ≤ 10 % et Tr5% ≤ 0,1 s (lecture sur la figure 25, image). Exigences observables alors vérifiées : erreur statique nulle (classe 1), bande passante à 0 dB > 20 rad/s (fixée par a), marges conformes au cahier des charges.

#### Compléments de cours — Partie IV (asservissement d'assiette)

**Statique de l'inclinaison.** À l'équilibre, résultante et moment du torseur des actions extérieures sont nuls. Avec deux glisseurs verticaux Yg, Yd appliqués en Cg et Cd (positions horizontales Rp − L/2 et Rp + L/2 par rapport à S) et le poids en GS (xGS) : Yg + Yd = mS g et le moment suivant z0 donne la répartition, qui dépend de (xGS − Rp)/L. Si la charge est centrée, la répartition est symétrique. Le couple résistant ramené sur chaque arbre moteur vaut Cr = Rp·Yg (bras de levier du rayon primitif, transmission de rapport 1).

**Machine à courant continu.** Équations : um = e + Rm im + Lm dim/dt (maille), e = Ke ω (f.c.e.m. proportionnelle à la vitesse), Cm = Kc im (couple), Jeq dω/dt = Cm − Cr − Cf (PFD sur l'arbre). En Laplace, on enchaîne les blocs pour obtenir Hm(p) = (1/Ke)/(1 + (RJeq/KeKc)p + (LJeq/KeKc)p²) : un 2nd ordre de gain statique 1/Ke. Le dénominateur se factorise (1+τ1p)(1+τ2p) avec τ1 + τ2 = RJeq/(KeKc) et τ1τ2 = LJeq/(KeKc).

**Asservissement différentiel.** L'inclinaison se mesure par la différence d'altitude des deux pignons : α = (hd − hg)/L (petits angles), et hd = (Rp/p) Ωm1d. Chaque moteur reçoit la consigne commune Uv plus/minus une commande différentielle Kadapt εc. Si la charge est centrée (Pd = −Pg), le schéma se réduit à une chaîne directe unique α = Heq εc avec Heq = 2 Kadapt Rp Hm/(L p) : un intégrateur (1/p) devant le 2nd ordre du moteur, d'où Heq = Keq/(p(1+τ1p)(1+τ2p)).

**Fonctions de transfert en boucle fermée.** FTBF = FTBO/(1+FTBO). Ici la FTBO est de classe 1 (un intégrateur) et d'ordre 3 : la FTBF est d'ordre 3 et de classe 1, donc **erreur statique nulle** en poursuite de position et rejet des perturbations en régime permanent (l'intégrateur est en amont de la perturbation). C'est l'exigence 1.3.1.5/1.3.1.6.

**Diagramme de Bode et marges.** Chaque pôle ajoute −20 dB/déc et −90° à partir de sa pulsation de coupure ; l'intégrateur ajoute −20 dB/déc et −90° dès l'origine. Marge de phase MP = 180° + φ(ω0dB) (lue à la pulsation de coupure à 0 dB), marge de gain MG = −G(ωπ) (lue où φ = −180°). Exigences 1.3.1.1 : MP > 75°, MG > 10 dB ; 1.3.1.3 : BP à 0 dB > 20 rad/s.

**Correction.** Le PI Kp(1+Ti p)/(Ti p) garde la classe 1 et ajoute une avance de phase (zéro 1/Ti) : on choisit Ti = τ2 pour compenser le pôle dominant, ce qui donne HBO = Keq Kp/(p(1+τ1p)). Si la marge de phase reste insuffisante, on ajoute une avance de phase (1+aTav p)/(1+Tav p), a > 1, dont le gain de phase maximal ϕmax vérifie sin ϕmax = (a−1)/(a+1) et est atteint en ωmax = 1/(Tav√a) : on place ωmax = ω0dB visée (20 rad/s), on règle a pour apporter la phase manquante (lue sur le Bode avec PI, figure 25), puis Tav = 1/(20√a). Enfin Kp se règle sur la réponse indicielle simulée : plus grand Kp tel que dépassement ≤ 10 % et Tr5% ≤ 0,1 s.

## Partie V — Choix d'itinéraire d'un robot (informatique commune)

Cette partie construit un planificateur d'itinéraire dans un entrepôt modélisé par un graphe. **Rappel de cours** : graphe non orienté en liste d'adjacence (dict de listes de tuples) ; arêtes de longueur 1, temps discret (1 unité par déplacement) ; `position_skypod(tk)` donne les positions bloquées à l'instant tk ; `in` sur une liste est linéaire, sur un ensemble/dict constant ; `sqrt` est dans le module `math`.

### Q34
> [!INDICATION]
> `sqrt` se importe depuis le module `math` (from math import sqrt). La distance euclidienne entre (i1,j1) et (i2,j2) est √((i1−i2)² + (j1−j2)²) — les composantes d'un tuple s'obtiennent par indexation som[0], som[1].

#### Solution
```python
from math import sqrt

def distance_som(som1: tuple[int, int], som2: tuple[int, int]) -> float:
    """Renvoie la distance euclidienne entre les deux positions som1 et som2."""
    return sqrt((som1[0] - som2[0])**2 + (som1[1] - som2[1])**2)
```

### Q35
> [!INDICATION]
> Filtrer la liste d'adjacence graph[sommet] en gardant les voisins qui ne sont pas dans pos_indispo (test d'appartenance) : une liste en compréhension.

#### Solution
```python
def voisin_dispo(graph, sommet, pos_indispo):
    """Renvoie les positions voisines de sommet accessibles (non indisponibles)."""
    return [v for v in graph[sommet] if v not in pos_indispo]
```

### Q36
> [!INDICATION]
> Parcourir ens_voisin en gardant la position de distance minimale à Sarr (variable som_suivant initialisée au premier élément, test strict < : à égalité, le premier est conservé).

#### Solution
```python
def voisin_suivant(ens_voisin, Sarr):
    """Renvoie la position de ens_voisin la plus proche de Sarr (distance euclidienne)."""
    som_suivant = ens_voisin[0]
    for s in ens_voisin:
        if distance_som(s, Sarr) < distance_som(som_suivant, Sarr):
            som_suivant = s
    return som_suivant
```

### Q37
> [!INDICATION]
> Boucle while jusqu'à atteindre Sarr : à chaque instant t, prendre les voisins disponibles à t+1 (voisin_dispo), retirer ceux déjà dans le chemin, choisir voisin_suivant, avancer t de 1.

#### Solution
```python
def a_star(graph, pos_indispo, t0, Sdep, Sarr):
    """Renvoie le chemin de Sdep à Sarr (stratégie de la position la plus proche)."""
    chemin = [Sdep]
    pos_courante = Sdep
    t = t0
    while pos_courante != Sarr:
        voisins = voisin_dispo(graph, pos_courante, pos_indispo(t + 1))
        voisins = [v for v in voisins if v not in chemin]  # non encore atteintes
        pos_courante = voisin_suivant(voisins, Sarr)
        chemin.append(pos_courante)
        t += 1
    return chemin
```

(Le cadre du DR6 est une image ; logique conforme à la spécification.)

> [!METHODE]
> Algorithme glouton : choix local irréversible (ici, le voisin le plus proche de l'arrivée). Rapide, mais l'optimalité n'est pas garantie.

### Q38
> [!INDICATION]
> Utiliser le tableau des complexités : sqrt, append, len en O(1) ; test `in` dans une liste en O(taille). La boucle while tourne au plus n fois ; à chaque itération on parcourt ≤ m voisins avec un test dans une liste de taille ≤ n.

#### Solution
Par itération : O(m·n) (filtrage) + O(m) (voisin_suivant) ; au total, pire cas :

$$
\boxed{O(n^2\,m)}
$$

(O(n·m) si le test d'appartenance se fait sur un ensemble.)

### Q39
> [!INDICATION]
> Exécuter a_star pas à pas sur le graphe 3×3 (tableau 7 / figure 26) de (0,0) à (2,2). Attention aux égalités de distance (test strict : le premier voisin l'emporte) et à l'ordre des listes d'adjacence. Que vaut la longueur du chemin trouvé par rapport à la distance de Manhattan ?

#### Solution
Étapes : (0,0) → (0,1) (distances √5 = √5, premier conservé) → (1,1) (√2 < 2) → (1,2) (1 < √5, égalité avec (2,1) : premier conservé) → (2,2) (0). 

$$
\boxed{\text{chemin} = [(0,0), (0,1), (1,1), (1,2), (2,2)]}
$$

Constat : 4 déplacements = distance de Manhattan = optimum ici. Conclusion : la stratégie gloutonne donne ici un chemin optimal, mais sans garantie en général (pas de retour arrière).

### Q40
> [!INDICATION]
> La signature doit reprendre le type `graph` du sujet (dict[tuple[int,int], list[tuple[int,int]]]), un entier tmax, un tuple Sdep, et renvoyer un dict position → temps (float, avec float('inf') pour l'inatteignable). La spécification décrit le rôle de chaque argument et le résultat.

#### Solution
```python
def temps_accès_position(G: dict[tuple[int, int], list[tuple[int, int]]],
                         tmax: int,
                         Sdep: tuple[int, int]) -> dict[tuple[int, int], float]:
    """G : graphe (liste d'adjacence, arêtes de longueur 1) ; tmax : horizon temporel ;
    Sdep : position de départ. Renvoie pour chaque position son temps d'accès minimum
    depuis Sdep (float('inf') si inatteignable avant tmax)."""
```

### Q41
> [!INDICATION]
> Dérouler le parcours niveau par niveau depuis (0,0) : t = 0 → (0,0) ; t = 1 → (0,1), (1,0) ; t = 2 → (0,2), (1,1), (2,0) ; t = 3 → (0,3), (2,1), (3,0) — mais (1,2) est bloquée à t = 2 et t = 3, donc elle n'est atteinte qu'à t = 4 ; terminer la grille 4×4.

#### Solution
Temps d'accès (Sdep = (0,0), (1,2) bloquée à t = 2 et 3) :

| position | (0,0) | (0,1) | (0,2) | (0,3) | (1,0) | (1,1) | (1,2) | (1,3) | (2,0) | (2,1) | (2,2) | (2,3) | (3,0) | (3,1) | (3,2) | (3,3) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | 0 | 1 | 2 | 3 | 1 | 2 | 4 | 4 | 2 | 3 | 4 | 5 | 3 | 4 | 5 | 6 |

**Sarr = (2,2) est atteinte à t = 4.** Seule (1,2) est retardée (4 au lieu de 3).

### Q42
> [!INDICATION]
> Observer la structure du code du DR7 : à l'instant t, on traite exactement les sommets du niveau t (nbre_sommet figé), et l'on enfile leurs voisins pour t+1. Quel parcours de graphe parcourt les sommets par niveaux de distance croissante ?

#### Solution
C'est le **parcours en largeur (BFS)**, ici modifié par les obstacles dynamiques (test `position_skypod(t+1)`) et la ré-insertion d'un sommet ayant encore des voisins inatteignables.

### Q43
> [!INDICATION]
> On connaît les temps d'accès de toutes les positions depuis (0,0). Comment reconstruire un trajet de (0,0) à (3,3) de durée minimale ? Penser « arbre des prédécesseurs » : depuis l'arrivée, remonter vers un voisin de temps inférieur de 1.

#### Solution
Principe : soit t* = temps[(3,3)] (fini sinon inatteignable). Partir de (3,3) à l'instant t* ; à chaque instant t, choisir parmi les voisins de la position courante une position q non bloquée à t avec temps[q] = t − 1, et continuer jusqu'à (0,0) à t = 0 ; inverser la liste. Comme toutes les arêtes valent 1, les temps d'accès sont les profondeurs d'un arbre de plus courts chemins (BFS) : ce trajet est de durée minimale (principe de Dijkstra à poids unitaires).

#### Compléments de cours — Partie V (itinéraire dans un graphe)

**Représentation d'un graphe non orienté.** Liste d'adjacence : dictionnaire associant à chaque sommet (ici un tuple (ligne, colonne)) la liste de ses voisins. Toutes les arêtes ont ici la longueur 1 et un déplacement d'une position à une voisine coûte un pas de temps. Les positions sont des tuples d'entiers : on accède aux composantes par indexation (som[0], som[1]) ; le test d'appartenance `v in liste` est linéaire en la taille de la liste, `v in ensemble` (ou dictionnaire) est constant.

**Stratégie gloutonne « position la plus proche ».** À chaque instant, parmi les voisins de la position courante non encore atteints et non indisponibles, on choisit celui dont la distance euclidienne à l'arrivée est minimale (fonction `distance_som` avec `math.sqrt`). C'est l'algorithme `a_star` du DR6 (nom usuel : greedy best-first search). Il est rapide (complexité O(n²m) au pire cas ici, n ordre du graphe, m degré maximal) mais n'optimise pas : le chemin trouvé dépend des égalités de distance (test strict) et aucun retour arrière n'est prévu.

**Parcours en largeur (BFS) avec obstacles dynamiques.** `temps_accès_position` explore le graphe niveau par niveau : à l'instant t, tous les sommets atteints à la distance t sont traités, et leurs voisins non encore atteints et non bloqués à t+1 forment le niveau suivant (d'où les temps d'accès minimum). La file `file` est gérée avec `insert(0, ...)` et `pop()` ; la ré-insertion d'un sommet ayant encore des voisins inatteignables gère les blocages transitoires. C'est une version modifiée du BFS classique, adaptée aux autres robots de la flotte qui bloquent puis libèrent des positions.

**Reconstruction du trajet.** Les temps d'accès définissent un arbre de plus courts chemins (arêtes de poids 1) : pour aller de Sdep à Sarr en temps minimal t*, on remonte de Sarr vers Sdep en choisissant à chaque instant t un voisin q de temps t − 1 non bloqué à t. C'est le principe de la reconstruction de chemin de Dijkstra/BFS.

## Bilan

**Méthodes à retenir** :

- Cinématique au sol : roulement sans glissement en chaque contact → V = −R(ωg+ωd)/2, ω10 = R(ωg−ωd)/L (modèle différentiel) ; profil en trapèze : t2 = ω10max/γ10, t3 = π/(2ω10max) (Q2–Q8).
- Montée verticale : Ec (König), Jeq ramenée sur l'arbre moteur, TEC avec puissance nulle des chaînes (roulement sur chaîne fixe) → Cm = ½(Jeq ωm1' + mS g Rp Rm/Rr) + Cf Rm/Rr ; Pmax ≈ 0,9 kW/moteur (Q9–Q16).
- Asservissement : statique (Yg, Yd, Cr = Rp Y), moteur CC (Hm du 2nd ordre), asservissement différentiel Heq = 2 Kadapt Rp Hm/(L p), FTBF classe 1 ordre 3, τ1 ≈ 3,4·10⁻⁴ s et τ2 ≈ 1,33·10⁻² s, PI (Ti = τ2) puis avance de phase (a = (1+sinϕmax)/(1−sinϕmax), ωmax = 1/(Tav√a) = 20 rad/s), Kp sur simulation (Q17–Q33).
- Informatique : graphes en dict de tuples, distance euclidienne, glouton (voisin le plus proche), BFS modifié avec obstacles, complexité O(n²m), reconstruction par descente des temps d'accès (Q34–Q43).

**Pré-requis à revoir** : champ des vitesses et roulement sans glissement, théorèmes de l'énergie (TEC, König), statique du solide (moments), machine à courant continu et schémas-blocs, diagrammes de Bode et marges de stabilité, correcteurs PI/avance de phase, parcours de graphes (BFS, plus courts chemins) et complexités.

**Questions classiques transposables** : Q2–Q4 (modèle différentiel), Q7 (aire d'un trapèze), Q11–Q13 (inertie équivalente + TEC), Q18 (statique, moments), Q24–Q27 (FTBF classe 1, identification τ1 τ2), Q29–Q32 (réglage PI + avance de phase), Q36–Q39 (glouton sur graphe), Q41 (BFS avec obstacle), Q43 (reconstruction de chemin).

**Limites** : les questions appuyées sur des figures/DR images non OCRisés (chronogramme DR1, profil figure 21, courbes DR5 pages 5–6/8, figure 25, figures 13/14 et 24/28/29, annexe 1, DR6) ont été traitées par la méthode et les valeurs déduites du texte ; les lectures graphiques (ϕmax, Kp, tracés) sont données à titre indicatif et la revue détaille ces limites.
