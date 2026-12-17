# CCINP MP — Sciences industrielles 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4ef58ed9f396df81359f5e42d4cef1fb54151a6f#diff-c927b1d25169d6ecc5720b602cc3dd842630bb0ae130b63d339c00be56f41e85) |

## Présentation du sujet

Épreuve de Sciences industrielles du concours CCINP, filière MP, session 2024 (épreuve MP7SI, mutualisée avec E3A-Polytech, **durée 4 h**). Le sujet (20 pages, annexes comprises, document réponse de 8 pages) étudie le **robot Skypod** de la société Exotec : système automatisé de préparation de commandes en entrepôt — un robot à deux roues motrices se déplace au sol dans les allées, puis se soulève verticalement le long de racks grâce à quatre pignons engrenant sur des chaînes tendues, pour saisir/déposer des bacs sur des étagères.

**Découpage et notions mobilisées** — cinq parties indépendantes, **43 questions** :

- **Partie I — Déroulement d'une préparation de commande (Q1)** : lecture du diagramme d'état (figure 1 du document réponse), chronogrammes d'ordres moteurs, durées discrètes ;
- **Partie II — Trajectoire au sol (Q2–Q8)** : cinématique du solide (champ des vitesses, composition des mouvements), roulement sans glissement, modèle de véhicule à deux roues motrices (différentiel), profil en trapèze ;
- **Partie III — Sollicitation en mouvement vertical (Q9–Q16)** : énergie cinétique (théorème de König), inertie équivalente ramenée sur un arbre, puissances des actions mécaniques, théorème de l'énergie cinétique, chaîne de transmission poulie-courroie + pignon-chaîne, puissance d'un moteur ;
- **Partie IV — Asservissement de l'assiette (Q17–Q33)** : statique du solide (moments, glisseurs), machine à courant continu (équations, schéma-blocs, fonction de transfert du 2nd ordre), asservissement différentiel à deux moteurs, FTBF/FTBO, diagrammes de Bode, marges de stabilité, correcteurs PI et à avance de phase ;
- **Partie V — Choix d'itinéraire (Q34–Q43, informatique commune)** : graphes non orientés en liste d'adjacence (dictionnaire de tuples), distance euclidienne, algorithme glouton, parcours en largeur avec obstacles dynamiques, complexité, reconstruction de plus court chemin.

**Difficulté et gestion du temps** : 4 h pour 43 questions, avec un DR à compléter tout au long — les parties II, III et V.1–V.2 mobilisent des techniques classiques (calculs directs, code court) ; la partie IV (asservissement) est la plus longue, à mener méthodiquement (schéma-blocs → FT → Bode → correcteur). Questions à ne pas manquer : Q2–Q7 (cinématique directe), Q9–Q13 (formules guidées), Q18–Q19 (statique), Q24, Q27, Q29 (résultats attendus courts), Q34–Q37 (Python), Q41 (tableau de temps d'accès).

## Partie I — Déroulement d'une préparation de commande

La figure 1 du document réponse (page 2/8) permet de compléter le chronogramme du DR1. Les bras et la fourche ont trois commandes possibles (+1, −1, 0). Les roues et les pignons reçoivent des consignes de vitesse. Les capteurs de fin de course passent à 1 quand la position correspondante est atteinte.

### Q1
> [!INDICATION]
> Le scénario est donné étape par étape : traduisez chaque étape en ordre moteur (tableau 1) et en durée. Les durées de rentrée/sortie des bras et de la fourche sont fixées (2Δt) ; pour le vertical, la vitesse est GV = 5/Δt cm/s (5 cm par Δt) en rapide et PV = GV/2 en lent.

> [!INDICATION]
> Les seuils d'altitude du diagramme d'état sont etag·40 − 15, etag·40 − 5, etag·40 + 5, 15 et 0 (en cm) ; avec etag = 1 : 25, 35, 45, 15, 0. Durée d'un déplacement = distance/vitesse.

#### Solution
Chronogramme (M_RoueG = M_RoueD, etc.) :

| Intervalle | Durée | M_Roue | M_Bras | M_Pignon | M_Fourche | alt_courante (cm) | Capteurs |
|---|---|---|---|---|---|---|---|
| t0 → t1 | 1Δt | 0 | 0 | 0 | 0 | 0 | réception à t0 |
| t1 → t3 | 2Δt | +Vmax | 0 | 0 | 0 | 0 | arrivée à pos_finale à t3 |
| t3 → t5 | 2Δt | 0 | +1 | 0 | 0 | 0 | Bras_sorti = 1 à t5 |
| t5 → t10 | 5Δt | 0 | 0 | +GV | 0 | 0 → 25 | montée rapide |
| t10 → t14 | 4Δt | 0 | 0 | +PV | 0 | 25 → 35 | montée lente (prise) |
| t14 → t16 | 2Δt | 0 | 0 | 0 | +1 | 35 | Fourche_sortie = 1 à t16 |
| t16 → t20 | 4Δt | 0 | 0 | +PV | 0 | 35 → 45 | bac soulevé |
| t20 → t22 | 2Δt | 0 | 0 | 0 | −1 | 45 | Fourche_sortie 1→0 à t20, Fourche_rentrée 0→1 à t22 |
| t22 → t28 | 6Δt | 0 | 0 | −GV | 0 | 45 → 15 | descente rapide |
| t28 → t34 | 6Δt | 0 | 0 | −PV | 0 | 15 → 0 | alt = 0 à t34 |
| t34 → t36 | 2Δt | 0 | −1 | 0 | 0 | 0 | Bras_sorti 1→0 à t34, Bras_rentré 0→1 à t36 |
| t36 → t37 | 1Δt | 0 | 0 | 0 | 0 | 0 | calcul de l'itinéraire de retour |
| t37 → t39 | 2Δt | −Vmax | 0 | 0 | 0 | 0 | retour au départ |
| t39 → t44 | 5Δt | 0 | 0 | 0 | 0 | 0 | arrêt |

Le retour passe par l'état « Calcul itinéraire ». On lui attribue le même pas de temps qu'à l'aller, la durée au retour n'étant pas précisée. Si l'itinéraire inverse est déjà disponible à $t_{36}$, la commande $-V_{\max}$ s'étend de $t_{36}$ à $t_{38}$.

Les deux bras ont les mêmes signaux. Les capteurs valent 1 sur les intervalles suivants et 0 ailleurs sur le DR1.

| Capteur | Intervalles à 1 |
|---|---|
| Bras_rentré | $[t_0,t_3[$ et $[t_{36},t_{44}]$ |
| Bras_sorti | $[t_5,t_{34}[$ |
| Fourche_rentrée | $[t_0,t_{14}[$ et $[t_{22},t_{44}]$ |
| Fourche_sortie | $[t_{16},t_{20}[$ |

Justification des durées : 25 cm à 5 cm/Δt = 5Δt ; 10 cm à 2,5 cm/Δt = 4Δt ; 30 cm à 5 cm/Δt = 6Δt ; 15 cm à 2,5 cm/Δt = 6Δt ; bras et fourche : 2Δt.

> [!METHODE]
> Chronogramme de machine d'état : traduire l'énoncé en tableau (ordre, durée, état des capteurs) avant de tracer. Une transition peut dépendre d'un capteur, d'un seuil d'altitude ou de la fin d'un calcul.

#### Compléments de cours — Partie I (comportement séquentiel)

**Diagramme d'état.** Le comportement du robot est décrit par des états (déplacement au sol, déplacement vertical dans les racks) et des transitions. Les actions `entry` et `exit` sont exécutées à l'entrée et à la sortie de l'état. Un événement `when (condition)` survient quand la condition devient vraie. D'après le tableau 1, la consigne M_RoueG/D est continue dans [−Vmax, Vmax]. Les autres consignes sont discrètes, avec M_BrasG/D ∈ {−1, 0, +1}, M_PignonG/D ∈ {−GV, −PV, 0, +PV, +GV}, M_Fourche ∈ {−1, 0, +1}. Les capteurs de fin de course (BrasG_sorti, Fourche_rentrée…) valent 1 quand la position est atteinte. **Durée d'une action à vitesse constante** : distance/vitesse, exprimée en nombre de pas Δt (GV = 5/Δt cm·s⁻¹ signifie 5 cm parcourus par pas de temps ; PV = GV/2 en parcourt 2,5).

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
La soustraction de Q3 à Q2 donne $L\omega_{10}=R(\omega_{21}-\omega_{31})$. L'addition donne $2V=-R(\omega_{21}+\omega_{31})$. Ainsi,
$$
\boxed{\omega_{10}(t) = \frac{R}{L}\big(\omega_{21}(t) - \omega_{31}(t)\big)}
$$

$$
\boxed{V(t) = -\frac{R}{2}\big(\omega_{21}(t) + \omega_{31}(t)\big)}
$$

> [!METHODE]
> Modèle « deux roues motrices » : V = −R(ωg + ωd)/2 (moyenne) et ω10 = R(ωg − ωd)/L (différence).

### Q5
> [!INDICATION]
> En ligne droite, que vaut la vitesse de lacet ? Utiliser les deux relations de Q4 avec $V=2\,\mathrm{m\,s^{-1}}$ et $R=20\,\mathrm{mm}$.

#### Solution
La direction de la vitesse reste fixe, donc $\omega_{10}=0$. La différence des vitesses angulaires est alors nulle d'après Q4. Leur valeur commune est $\omega_{moy}=-V/R$.

$$
\boxed{\omega_{moy} = -\frac{2}{0{,}020} = -100\ \text{rad}\cdot\text{s}^{-1}}
$$

Le signe correspond à une rotation horaire sur la figure 8, avec les vitesses angulaires comptées suivant $\vec z_1$. La vitesse de rotation en valeur absolue est de 100 rad/s.

### Q6
> [!INDICATION]
> Dériver la relation de Q4. L'opposition porte sur les accélérations angulaires.

#### Solution
On dérive la relation de Q4 et on utilise $\dot\omega_{31}=-\dot\omega_{21}$.

$$
\boxed{\dot\omega_{10}(t) = \frac{R}{L}\big(\dot\omega_{21}(t)-\dot\omega_{31}(t)\big) = \frac{2R}{L}\,\dot\omega_{21}(t)}
$$

### Q7
> [!INDICATION]
> Le virage de 90° fixe l'aire sous la courbe de la figure 9. Utiliser la pente pour trouver la durée des deux rampes, puis décomposer l'aire du trapèze en deux triangles et un rectangle.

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
La figure 10 montre que **le virage occupe moins de place** quand $\omega_{10\max}$ passe de 0,5 à 3 rad/s. L'amplitude du déplacement suivant chacun des axes passe d'environ 4,1 m à 1,2 m.

À échelle normalisée (figure 11), **la trajectoire s'écarte davantage du quart de cercle** quand $\omega_{10\max}$ augmente. En effet, la vitesse d'avance reste constante d'après Q4 et Q6. La courbure $\omega_{10}/V$ n'est constante que sur le palier. À $\gamma_{10}$ fixé, les rampes durent chacune $\omega_{10\max}/\gamma_{10}$ et le palier raccourcit d'après Q7.

#### Compléments de cours — Partie II (cinématique au sol)

**Composition des vitesses et roulement sans glissement.** Pour un solide 2 en contact avec le sol 0 en I, avec un intermédiaire 1 (châssis) : V(I ∈ 2/0) = V(I ∈ 1/0) + V(I ∈ 2/1), où V(I ∈ 1/0) = V(O1 ∈ 1/0) + Ω(1/0) ∧ O1I (champ des vitesses) et V(I ∈ 2/1) = Ω(2/1) ∧ AI. La condition de roulement sans glissement est V(I ∈ 2/0) = 0 : elle exprime que le point de contact a une vitesse nulle (le solide « roule » sans glisser).

**Modèle « deux roues motrices » (différentiel).** En notant ωg et ωd les vitesses des roues gauche et droite (rayon R, voie L) : la vitesse d'avance vaut la moyenne V = −R(ωg + ωd)/2 et la vitesse de lacet la différence rapportée à la voie, ω10 = R(ωg − ωd)/L. En ligne droite ωg = ωd ; en virage sur place ωg = −ωd. Sur ce robot, les deux moteurs sont commandés indépendamment.

**Profil en trapèze.** Pour un déplacement d'angle Δθ = π/2 avec accélération angulaire maximale γ10 : le profil de vitesse angulaire en trapèze (montée, palier, descente symétriques) a pour aire Δθ ; la montée dure ωmax/γ10. L'aire sous la courbe ω(t) est l'angle parcouru — c'est le lien clé entre chronogramme de vitesse et angle de virage.

## Partie III — Sollicitation du robot en mouvement vertical

Cette partie dimensionne la motorisation de la montée verticale. **Rappel de cours** : théorème de König Ec = ½ m V(G)² + ½ J ω² ; roulement sans glissement pignon/chaîne fixe : puissance de la chaîne nulle (point de contact immobile) ; TEC : dEc/dt = Pext + Pint.

### Q9
> [!INDICATION]
> Partir de la translation du châssis et recenser les pièces qui tournent par rapport à lui. Quelles inerties comprennent déjà les poulies et les pignons ?

#### Solution
Les centres d'inertie des pièces se déplacent à la vitesse $v_a\vec y_0$. À l'énergie de translation de l'ensemble s'ajoutent, par le théorème de König, les énergies de rotation des deux arbres moteurs et des deux arbres de transmission. Les vitesses opposées donnent les mêmes carrés. $J_m$ inclut la poulie motrice et $J_5$ la poulie réceptrice et les deux pignons d'un arbre.

$$
\boxed{E_c(S/\mathcal R_0) = \frac{1}{2}\,m_S\,v_a^2 + J_m\,\omega_{m1}^2 + J_5\,\omega_{51}^2}
$$

### Q10
> [!INDICATION]
> Repérer sur la figure 14 de quel côté de l'arbre 5 se situe la chaîne. Écrire la vitesse du point de contact, puis relier les vitesses des poulies par celle de la courroie.

#### Solution
Sur l'arbre 5, le vecteur allant du centre du pignon au contact vaut $R_p\vec x_0$ (figure 14). Le roulement sans glissement sur la chaîne fixe impose

$$
\vec 0=v_a\vec y_0+\omega_{51}\vec z_0\wedge R_p\vec x_0
       =(v_a+R_p\omega_{51})\vec y_0.
$$

La courroie sans glissement donne $R_m\omega_{m1}=R_r\omega_{51}$. En posant $r=R_m/R_r$, on obtient

$$
\boxed{v_a(t)\vec y_0=-R_p\,r\,\omega_{m1}(t)\vec y_0.}
$$

### Q11
> [!INDICATION]
> Écrire Ec sous la forme ½ Jeq ωm1² en remplaçant va et ω51 par Q10.

#### Solution
Par définition, $E_c=\tfrac12 J_{eq}\omega_{m1}^2$. En reportant les vitesses de Q10 dans Q9, on obtient

$$
E_c=\left(\frac12 m_S R_p^2 r^2+J_m+J_5 r^2\right)\omega_{m1}^2.
$$

L'inertie de l'ensemble rapportée à la vitesse d'un arbre moteur vaut donc

$$
\boxed{J_{eq}=2J_m+\left(m_S R_p^2+2J_5\right)r^2.}
$$

### Q12
> [!INDICATION]
> Séparer le poids et les actions des chaînes fixes des couples intérieurs. Pour chaque arbre, multiplier le couple de frottement algébrique par la vitesse relative correspondante.

#### Solution
La puissance extérieure du poids vaut $-m_S g v_a=m_S g R_p r\,\omega_{m1}$. Celle des chaînes fixes est nulle, car les points de contact des pignons ont une vitesse nulle dans $\mathcal R_0$.

Les couples moteurs et leurs vitesses relatives changent simultanément de signe d'un moteur à l'autre. Leur puissance intérieure totale vaut $2C_m\omega_{m1}$. Les couples de frottement sont algébriques et fournissent $C_f\omega_{51}+C'_f\omega_{5'1}=(C_f-C'_f)r\,\omega_{m1}\leq 0$. Les autres liaisons sont parfaites. Ainsi,

$$
\boxed{\mathcal P_{\mathrm{ext}}+\mathcal P_{\mathrm{int}}
=\left[2C_m+m_S g R_p r+(C_f-C'_f)r\right]\omega_{m1}.}
$$

### Q13
> [!INDICATION]
> Appliquer le théorème de l'énergie cinétique à l'ensemble $S$. À quelle condition peut-on simplifier par la vitesse du moteur ?

#### Solution
Dans le référentiel galiléen du sol, le théorème de l'énergie cinétique appliqué à $S$ donne, d'après Q11 et Q12,

$$
J_{eq}\omega_{m1}\dot\omega_{m1}
=\left[2C_m+m_S g R_p r+(C_f-C'_f)r\right]\omega_{m1}.
$$

Lorsque $\omega_{m1}\ne 0$, on peut simplifier et isoler le couple d'un moteur.

$$
\boxed{C_m=\frac12\left[J_{eq}\dot\omega_{m1}-m_S g R_p r-(C_f-C'_f)r\right].}
$$

Avec les modules égaux du tableau 3, $C'_f=-C_f$ en mouvement. Le dernier terme du couple vaut alors $-C_f r$. Aux instants de vitesse nulle, le bilan de puissance seul ne fixe pas le couple. On utilise les limites de chaque phase.

> [!PIEGE]
> Ne pas oublier que les deux moteurs participent (d'où le facteur ½) et que la puissance des chaînes est nulle (pas de terme en chaîne dans le bilan).

### Q14
> [!INDICATION]
> Le DR2 demande l'accélération angulaire. Relier sa valeur à la pente de chaque segment de la figure 15 en utilisant Q10.

#### Solution
Le tableau 3 donne $r=1$ et $R_p=0{,}038\,\mathrm m$. On a donc $\dot\omega_{m1}=-\dot v_a/R_p$. Les rampes de la figure 15 ont une pente de module $2/2=1\,\mathrm{m\,s^{-2}}$. Le DR2 comporte les paliers suivants, en $\mathrm{rad\,s^{-2}}$ (l'unité imprimée sur l'axe est celle d'une vitesse).

| Intervalle (s) | 0 à 2 | 2 à 8 | 8 à 12 | 12 à 18 | 18 à 20 |
|---|---:|---:|---:|---:|---:|
| $\dot\omega_{m1}$ | −26,3 | 0 | +26,3 | 0 | −26,3 |

La pente de $v_a$ reste la même lors de l'inversion du mouvement à $t_3=10\,\mathrm s$.

### Q15
> [!INDICATION]
> Cf est de signe opposé à ωm1 et de valeur absolue 1 N·m : tracer un créneau.

#### Solution
Le couple $C_f$ s'oppose à $\omega_{51}=-v_a/R_p$. On trace sur le DR3 un palier à **+1 N·m** en montée ($0<t<10\,\mathrm s$), puis à **−1 N·m** en descente ($10<t<20\,\mathrm s$). Le modèle ne précise pas sa valeur à vitesse nulle.

### Q16
> [!INDICATION]
> Comparer les produits du couple du tableau 4 par la vitesse angulaire signée. Distinguer la limite de puissance d'un moteur de celle de l'ensemble.

#### Solution
Le tableau 4 donne le plus grand module du couple, $17\,\mathrm{N\,m}$, sur la première phase. Le module de la vitesse atteint sa valeur maximale en fin de phase. Le couple et la vitesse angulaire sont alors tous deux négatifs, donc leur produit est positif. En descente, la puissance mécanique des moteurs est négative.

Juste avant $t_1=2\,\mathrm s$, la puissance maximale fournie par **un moteur** vaut

$$
\boxed{\mathcal P_{\max}=(-17)\left(-\frac{2}{0{,}038}\right)\,\mathrm W
\simeq 895\,\mathrm W.}
$$

**Le moteur envisagé convient** puisque cette puissance est inférieure à 1 000 W. Les deux moteurs fournissent au total environ 1,79 kW, sous la limite de 2 000 W de l'exigence 1.3.3 (annexe 2).

#### Compléments de cours — Partie III (énergétique de la montée verticale)

**Énergie cinétique de l'ensemble.** Théorème de König : Ec(S/R0) = ½ mS V(G)² + Σ ½ Ji ωi² (les rotations internes autour d'axes passant par les centres d'inertie). Ici le châssis translate à va y0 et seules les pièces tournantes (moteurs, arbres, pignons) ont une énergie de rotation propre, autour d'axes parallèles à z0.

**Inertie équivalente ramenée sur un arbre.** Dans $E_c=\tfrac12 J_{eq}\omega_{m1}^2$, chaque inertie est multipliée par le carré du rapport de sa vitesse angulaire à celle du moteur. La masse en translation contribue pour $m_S R_p^2 r^2$. Les deux chaînes de puissance apportent ensemble $2J_m+2J_5 r^2$.

**Théorème de l'énergie cinétique et puissances.** dEc/dt = Pext + Pint. Piège classique ici : la chaîne est **fixe** (tendue le long du rack) et le pignon roule sans glisser dessus, donc le point de contact est immobile dans R0 et la puissance de l'action chaîne→pignon est **nulle**. Le poids fournit −mS g va. Les deux moteurs fournissent ensemble $2C_m\omega_{m1}$. Pour des couples de frottement de même module, la puissance dissipative s'écrit $2C_f\omega_{51}\leq 0$.

**Transmission poulie-courroie + pignon-chaîne.** Courroie sans glissement : Rm ωm1 = Rr ω51 (vitesses de courroie égales aux deux poulies). Pour le pignon de l'arbre 5, $v_a=-R_p\omega_{51}=-R_p r\omega_{m1}$.

## Partie IV — Asservissement de l'assiette du robot

Cette partie modélise d'abord les moteurs et les couples résistants (IV.1, Q17–Q20) puis construit l'asservissement complet (IV.2, Q21–Q33). **Rappel de cours** : équilibre statique (résultante + moment) ; moteur CC (um = e + Rm im + Lm dim/dt, e = Ke ω, Cm = Kc im, Jeq dω/dt = Cm − Cr − Cf) ; FTBO/FTBF, forme canonique du 2nd ordre, Bode (pentes −20 dB/déc par pôle, −90° par pôle), marges de phase/gain, correcteurs PI et avance de phase (sin ϕmax = (a−1)/(a+1), ωmax = 1/(Tav√a)).

**IV.1 — Modélisation de la motorisation.**

### Q17
> [!INDICATION]
> Éliminer le courant pour relier directement la tension nette au couple. Observer le signe de chaque entrée du second sommateur et utiliser le tableau 6.

#### Solution
Sous conditions initiales nulles, le premier bloc du DR4 transforme $U_m(p)-E(p)$ en couple $C_m(p)$, en regroupant l'induit et le gain de couple. Les cinq emplacements sont les suivants.

| Emplacement du DR4 | Expression |
|---|---|
| Premier bloc | $\dfrac{K_c}{R_m+L_m p}$ |
| Sortie du premier bloc | $C_m(p)$ |
| Entrée soustraite au second sommateur | $C_f(p)+C_r/p$ |
| Bloc mécanique | $\dfrac{1}{J_{eq}p}$ |
| Bloc de retour vers l'entrée négative | $K_e$ |

Ici $R_m$ et $L_m$ désignent la résistance et l'inductance de l'induit. Le couple constant $C_r$ a pour transformée $C_r/p$. On suit désormais la convention de la partie IV, où les couples résistants sont soustraits. Sans perturbation, la fermeture de la boucle de force contre-électromotrice donne

$$
H_m(p) = \frac{\Omega_{m1}(p)}{U_m(p)} = \frac{1/K_e}{1 + \frac{R_m J_{eq}}{K_e K_c}\,p + \frac{L_m J_{eq}}{K_e K_c}\,p^2}
$$

### Q18
> [!INDICATION]
> Isoler $S$ et écrire l'équilibre des moments en $O_S$ suivant $\vec z_0$. Repérer sur la figure 16 les deux points de contact extérieurs aux pignons.

#### Solution
On isole $S$ à l'équilibre sous l'action du poids en $G_S$ et des deux efforts verticaux des chaînes en $C_g$ et $C_d$.

À l'ordre zéro en $\alpha$, les abscisses de ces points par rapport à $O_S$ sont respectivement $x_{G_S}$, $-(L/2+R_p)$ et $L/2+R_p$.

La résultante suivant $\vec y_0$ et le moment en $O_S$ suivant $\vec z_0$ donnent

$$
\begin{aligned}
Y_g+Y_d &=m_Sg,\\
(L/2+R_p)(Y_d-Y_g)&=m_Sg\,x_{G_S}.
\end{aligned}
$$

Par somme et différence,

$$
\boxed{\begin{aligned}
Y_g &=m_Sg\left(\frac12-\frac{x_{G_S}}{L+2R_p}\right),\\
Y_d &=m_Sg\left(\frac12+\frac{x_{G_S}}{L+2R_p}\right).
\end{aligned}}
$$

> [!PIEGE]
> Les bras de levier ont des signes opposés. Pour une charge centrée, on doit retrouver deux réactions égales.

### Q19
> [!INDICATION]
> Calculer le moment de chaque glisseur au centre du pignon correspondant. Tenir compte du signe choisi pour le couple résistant dans l'équation du moteur.

#### Solution
À l'ordre zéro en $\alpha$, les vecteurs $\overrightarrow{O_g C_g}$ et $\overrightarrow{O_d C_d}$ valent respectivement $-R_p\vec x_0$ et $+R_p\vec x_0$.

Les moments des chaînes sur les pignons, projetés sur $\vec z_0$, sont donc $-R_pY_g$ à gauche et $+R_pY_d$ à droite.

La transmission parfaite de rapport 1 conserve ces moments. Comme ils interviennent sous la forme $-C_r$ dans l'équation mécanique de la partie IV, on obtient

$$
\boxed{\begin{aligned}
C_r^g &= R_pY_g = m_Sg R_p\left(\frac12-\frac{x_{G_S}}{L+2R_p}\right),\\
C_r^d &= -R_pY_d = -m_Sg R_p\left(\frac12+\frac{x_{G_S}}{L+2R_p}\right).
\end{aligned}}
$$

### Q20
> [!INDICATION]
> Pour déplacer le point d'application de la perturbation en amont du premier bloc du DR4, quelle opération faut-il effectuer sur le signal de couple ?

#### Solution
En remplaçant $C_m(p)$ dans l'équation mécanique du DR4, on trouve

$$
\left[K_e+\frac{J_{eq}p(R_m+L_m p)}{K_c}\right]\Omega_{m1}(p)
=U_m(p)-\frac{R_m+L_m p}{K_c}\left(C_f(p)+\frac{C_r}{p}\right).
$$

La figure 18 impose $\Omega_{m1}=H_m(U_m-P)$. Par identification,

$$
\boxed{\begin{aligned}
H_p(p)&=\frac{R_m+L_m p}{K_c},\\
P(p)&=H_p(p)\left(C_f(p)+\frac{C_r}{p}\right).
\end{aligned}}
$$

La perturbation ramenée à l'entrée est une **tension équivalente**, en volts. Sa transformée $P(p)$ a la même unité que $U_m(p)$, soit $\mathrm{V\,s}$ avec la définition intégrale de la transformée de Laplace.

**IV.2 — Mise en place et correction de l'asservissement.**

### Q21
> [!INDICATION]
> Géométrie des petits angles : les pignons Og et Od sont distants de L suivant xr ; quelle relation entre hd − hg et α ?

#### Solution
La projection de $\overrightarrow{O_gO_d}=L\vec x_r$ sur la verticale donne $h_d-h_g=L\sin\alpha\simeq L\alpha$. Une inclinaison positive correspond au côté droit plus haut. Le comparateur des altitudes porte donc **+ sur $h_d$ et − sur $h_g$**.

Le gain $1/L$ fournit $\alpha$. Le comparateur d'entrée forme ensuite $\varepsilon=\alpha_c-\alpha$ et le correcteur fournit $\varepsilon_c=C_{orr}\varepsilon$.

### Q22
> [!INDICATION]
> Sur la figure 19, relever séparément les signes des deux sommateurs de chaque branche et celui du gain qui convertit la rotation du pignon en hauteur.

#### Solution
Sur la figure 19, les entrées de $H_m$ sont $-K_{adapt}\varepsilon_c-U_v-P_d$ à droite et $-K_{adapt}\varepsilon_c+U_v-P_g$ à gauche. L'intégration des vitesses angulaires est suivie du gain $-R_p$ à droite et $+R_p$ à gauche. On obtient donc, en omettant l'argument $p$ des signaux,

$$
\boxed{\begin{aligned}
h_d(p)&=\frac{R_p}{p}H_m(p)\big(K_{adapt}\varepsilon_c+U_v+P_d\big),\\
h_g(p)&=\frac{R_p}{p}H_m(p)\big(-K_{adapt}\varepsilon_c+U_v-P_g\big).
\end{aligned}}
$$

### Q23
> [!INDICATION]
> Former la différence des deux hauteurs avant d'utiliser l'hypothèse de charge centrée. Quels termes se compensent ?

#### Solution
En soustrayant les expressions de Q22, la consigne d'ascension $U_v$ disparaît. Il vient

$$
\alpha(p)=\frac{R_p H_m(p)}{L p}\big(2K_{adapt}\varepsilon_c(p)+P_d(p)+P_g(p)\big).
$$

Pour une charge centrée, $P_d=-P_g$. L'inclinaison se réduit donc à $H_{eq}\varepsilon_c$, comme sur la figure 20, avec

$$
\boxed{H_{eq}(p) = \frac{2 K_{adapt} R_p}{L\,p}\,H_m(p)}
$$

### Q24
> [!INDICATION]
> Ouvrir la boucle au niveau du comparateur et multiplier les fonctions de transfert rencontrées sur le tour de boucle. Compter les pôles et ceux situés à l'origine.

#### Solution
Le retour est unitaire. Le produit des blocs de la figure 20 donne la fonction de transfert en boucle ouverte

$$
\boxed{H_{BO}(p)=C_{orr}(p)H_{eq}(p)
=\frac{2K_{adapt}R_p}{L p}\,C_{orr}(p)H_m(p).}
$$

Pour $C_{orr}(p)=1$, en posant $K_{eq}=2K_{adapt}R_p/(L K_e)$, on obtient

$$
H_{BO}(p)=\frac{K_{eq}}{p(1+\tau_1p)(1+\tau_2p)}.
$$

La boucle ouverte est **d'ordre 3 et de classe 1**. Le moteur apporte deux pôles et l'intégration de la vitesse ajoute le seul pôle à l'origine.

### Q25
> [!INDICATION]
> Sur les courbes du DR5 (Bode en BO, indicielle en BF, Corr = 1), lire pour chaque exigence 1.3.1 : MP à ω0dB, MG à ω(φ = −180°), BP à 0 dB, Tr5% et dépassement sur l'indicielle, erreur statique en régime permanent.

#### Solution
Sur le DR5, tracer les horizontales de gain 0 dB et de phase $-180^\circ$. Reporter verticalement chaque intersection sur l'autre diagramme. On lit les valeurs suivantes à la précision du tracé (exigences de l'annexe 2).

| Critère | Lecture sur le DR5 | Conclusion |
|---|---|---|
| Pulsation à 0 dB | Environ 7 à 8 rad/s | Inférieure aux 20 rad/s requis |
| Marge de phase | Phase voisine de −122° à 0 dB, soit une marge de 58° | Insuffisante pour dépasser 75° |
| Marge de gain | À −180°, vers 190 rad/s, le gain est voisin de −51 dB | 51 dB, supérieur à 10 dB |

Sur la réponse indicielle, tracer les horizontales à 4,75° et 5,25° autour de la consigne de 5°, ainsi que la limite de dépassement à 5,5°.

- La dernière entrée dans la bande à 5 % se situe vers 0,70 s pour un échelon à 0,20 s. Le **temps de réponse** vaut donc environ 0,50 s, au-delà de 0,10 s.
- Le maximum atteint environ 5,5° vers 0,58 s. Le **dépassement** vaut environ $(5{,}5-5)/5=10\,\%$, à la limite autorisée à la précision du graphe.
- La réponse tend vers 5°. L'**erreur statique de poursuite est nulle**, car la boucle ouverte est de classe 1 et la boucle fermée est stable.

Le **rejet des perturbations** ne se lit pas sur cet essai de poursuite. Pour une perturbation constante de somme $P_d+P_g=D_0/p$, la relation de Q23, avec une consigne nulle et $C_{orr}=1$, donne

$$
\varepsilon(p)=-\frac{H_{eq}(p)}{1+H_{eq}(p)}\,\frac{D_0}{2K_{adapt}p}.
$$

La boucle fermée étant stable et $H_{eq}$ ayant un intégrateur, le théorème de la valeur finale donne $\varepsilon(\infty)=-D_0/(2K_{adapt})$. Le rejet permanent est donc insuffisant en cas de charge décentrée. **Le système non corrigé ne respecte pas le cahier des charges.**

### Q26
> [!INDICATION]
> Bode asymptotique de Keq/(p(1+τ1p)(1+τ2p)) : un intégrateur (−20 dB/déc, −90°), puis chaque pôle ajoute −20 dB/déc et −90° à sa pulsation de coupure. Comme τ2 > τ1, 1/τ2 < 1/τ1.

#### Solution
- **Gain**. La première asymptote est $G_{\mathrm{dB}}=20\log_{10}(K_{eq}/\omega)$. Elle passe vers 19 dB à 1 rad/s et descend de 20 dB par décade. Prolonger les trois portions rectilignes du DR5 jusqu'à leurs intersections. À la première cassure, vers 10 à 12 rad/s, la pente passe à −40 dB par décade. À la seconde, vers 3 000 rad/s, elle passe à −60 dB par décade.
- **Phase**. Tracer les trois paliers à −90°, −180° et −270°, avec des sauts aux mêmes pulsations, respectivement $1/\tau_2$ et $1/\tau_1$.

### Q27
> [!INDICATION]
> Inverser les pulsations de cassure en respectant $\tau_2>\tau_1$. Pour affiner la lecture, identifier les coefficients du dénominateur du moteur à ceux du produit des deux facteurs du premier ordre.

#### Solution
La première cassure donne $\tau_2$ de l'ordre de $0{,}1\,\mathrm s$ et la seconde $\tau_1\simeq 1/3000\,\mathrm s$. Pour préciser ces lectures, on développe $(1+\tau_1p)(1+\tau_2p)$ et on identifie les coefficients de Q17. Le tableau 5 donne $K_e=2\,\mathrm{V\,s\,rad^{-1}}$ et $K_c=2\,\mathrm{N\,m\,A^{-1}}$.

$$
\begin{aligned}
\tau_1+\tau_2&=\frac{R_m J_{eq}}{K_e K_c}
=\frac{3\times0{,}114}{4}\,\mathrm s=0{,}0855\,\mathrm s,\\
\tau_1\tau_2&=\frac{L_m J_{eq}}{K_e K_c}
=\frac{10^{-3}\times0{,}114}{4}\,\mathrm s^2
=2{,}85\times10^{-5}\,\mathrm s^2.
\end{aligned}
$$

Les deux racines de $X^2-0{,}0855X+2{,}85\times10^{-5}=0$ donnent, en secondes,

$$
\boxed{\begin{aligned}
\tau_1&\simeq 3{,}35\times10^{-4}\,\mathrm s,\\
\tau_2&\simeq 8{,}52\times10^{-2}\,\mathrm s.
\end{aligned}}
$$

### Q28
> [!INDICATION]
> Dans la figure 19, repérer l'intégrateur par rapport à l'entrée des perturbations. Que faut-il obtenir en régime permanent pour compenser une dissymétrie constante ?

#### Solution
L'intégrateur du procédé est situé après l'entrée des perturbations. Le PI ajoute un intégrateur **en amont** de cette entrée et porte la boucle ouverte en **classe 2**. Pour la perturbation de Q25, on obtient

$$
p\varepsilon(p)=-\frac{D_0}{2K_{adapt}}\,
\frac{1}{1/H_{eq}(p)+C_{orr}(p)}.
$$

Comme le gain du PI tend vers l'infini en basse fréquence, l'erreur permanente due à cette perturbation est nulle une fois la boucle stabilisée. La poursuite d'un échelon reste exacte. Le PI introduit un retard de phase, ce qui laisse à traiter la marge de phase.

### Q29
> [!INDICATION]
> Choisir Ti pour annuler le pôle dominant (le plus lent, τ2) dans la FTBO.

#### Solution
Le pôle réel non nul le plus proche de l'origine est $-1/\tau_2$. On place le zéro $-1/T_i$ du PI sur ce pôle, soit **$T_i=\tau_2\simeq 0{,}085\,\mathrm s$** (environ 0,1 s par lecture graphique).

$$
\begin{aligned}
H_{BO}(p)&=K_p\frac{1+T_i p}{T_i p}\,
\frac{K_{eq}}{p(1+\tau_1p)(1+\tau_2p)}\\
&=\boxed{\frac{K_p K_{eq}/T_i}{p^2(1+\tau_1p)}}.
\end{aligned}
$$

La boucle ouverte corrigée est **d'ordre 3 et de classe 2**.

### Q30
> [!INDICATION]
> Malgré le PI, la marge de phase visée (75°) n'est pas atteinte à ω0dB : quel correcteur ajoute de la phase sans toucher le gain statique ?

#### Solution
Un correcteur à **avance de phase** (1 + aTav p)/(1 + Tav p), a > 1 : il ajoute ϕmax > 0 autour de ωmax = 1/(Tav√a) et vaut 1 en basse fréquence (précision statique inchangée).

### Q31
> [!INDICATION]
> Sur la figure 21, lire la phase à 20 rad/s. À quelle phase totale correspond la marge de 75° ? Utiliser ensuite la relation de l'annexe 1.

#### Solution
On centre l'avance maximale sur $\omega_{\max}=20\,\mathrm{rad\,s^{-1}}$. La figure 21 donne une phase voisine de $-177^\circ$ à cette pulsation. Pour dépasser 75° de marge, la phase totale doit dépasser $-105^\circ$. Il faut donc apporter un peu plus de 72° avec cette lecture arrondie.

L'annexe 1 donne $\sin\phi_{\max}=(a-1)/(a+1)$, soit

$$
\boxed{a = \frac{1+\sin\phi_{max}}{1-\sin\phi_{max}}}
$$

Pour 72°, le seuil est $a\simeq39{,}86$. On peut donc choisir **$a=40$**, ce qui donne environ 72,03° d'avance.

L'arrondi $T_i=0{,}10\,\mathrm s$ explique la lecture de la figure 21. En Q29, avant simplification, la phase à 20 rad/s est, en degrés,

$$
-180^\circ+\arctan(20T_i)-\arctan(20\tau_1)-\arctan(20\tau_2)
\simeq-176{,}5^\circ.
$$

Avec la compensation exacte de Q29, la phase serait $-180^\circ-\arctan(20\tau_1)\simeq-180{,}38^\circ$. Ce modèle demanderait $a>60{,}8$ environ. Pour la suite, on retient le réglage issu de la figure 21.

### Q32
> [!INDICATION]
> ωmax = 1/(Tav√a) (annexe 1) avec ωmax = 20 rad/s.

#### Solution
$$
\boxed{T_{av}=\frac{1}{20\sqrt{40}}\,\mathrm s\simeq 7{,}9\,\mathrm{ms}.}
$$

### Q33
> [!INDICATION]
> Sur la figure 22, tracer la bande à 5 % et la limite de dépassement. À partir de quel instant faut-il compter la durée de réponse ?

#### Solution
On retient **$K_p\simeq3{,}5$** sur la figure 22. L'échelon de 5° est appliqué à 0,20 s. Les exigences temporelles observables de l'annexe 2 sont les suivantes.

- **Dépassement maximal**. La crête est voisine de 5,48°, soit $(5{,}48-5)/5\simeq9{,}6\,\%$, sous la limite de 10 %. Pour $K_p=4$, elle dépasse 5,5°.
- **Temps de réponse à 5 %**. La courbe rentre définitivement entre 4,75° et 5,25° vers 0,29 s, soit environ 0,09 s après l'échelon. L'exigence de moins de 0,1 s est respectée. Pour $K_p=3$, la réponse dépasse encore 5,25° à 0,30 s.
- **Erreur statique**. La convergence vers 5° est compatible avec une erreur finale nulle, prévue pour cette boucle stable avec intégration.

Cet essai de poursuite seul ne permet de mesurer ni les marges de stabilité, ni la bande passante en boucle ouverte, ni le rejet d'une perturbation.

#### Compléments de cours — Partie IV (asservissement d'assiette)

**Statique de l'inclinaison.** À l'équilibre, la résultante et le moment du torseur des actions extérieures sont nuls. Les lignes d'action de $Y_g$ et $Y_d$ sont distantes de $L+2R_p$ à inclinaison nulle. Leur somme équilibre le poids et leur différence dépend du décentrage de la charge. Les couples résistants vérifient $C_r^g=R_pY_g$ et $C_r^d=-R_pY_d$.

**Machine à courant continu.** Équations : um = e + Rm im + Lm dim/dt (maille), e = Ke ω (f.c.e.m. proportionnelle à la vitesse), Cm = Kc im (couple), Jeq dω/dt = Cm − Cr − Cf (PFD sur l'arbre). En Laplace, on enchaîne les blocs pour obtenir Hm(p) = (1/Ke)/(1 + (Rm Jeq/KeKc)p + (Lm Jeq/KeKc)p²) : un 2nd ordre de gain statique 1/Ke. Le dénominateur se factorise (1+τ1p)(1+τ2p) avec τ1 + τ2 = Rm Jeq/(KeKc) et τ1τ2 = Lm Jeq/(KeKc).

**Asservissement différentiel.** Pour de petits angles, $\alpha=(h_d-h_g)/L$. Les vitesses des deux moteurs ont des signes opposés en montée. Les gains $-R_p$ et $+R_p$ de la figure 19 rendent les deux hauteurs croissantes. La commande d'ascension disparaît dans leur différence. Si $P_d=-P_g$, on obtient $\alpha=H_{eq}\varepsilon_c$ avec $H_{eq}=2K_{adapt}R_p H_m/(L p)$.

**Fonctions de transfert en boucle fermée.** Avec un retour unitaire, $H_{BF}=H_{BO}/(1+H_{BO})$. En l'absence de correction, la boucle ouverte est de classe 1 et d'ordre 3. Cette classe assure une erreur statique de poursuite nulle pour un échelon lorsque la boucle fermée est stable. Pour une perturbation constante, il faut aussi examiner la position de son point d'entrée par rapport à l'intégrateur.

**Diagramme de Bode et marges.** Chaque pôle ajoute −20 dB/déc et −90° à partir de sa pulsation de coupure ; l'intégrateur ajoute −20 dB/déc et −90° dès l'origine. Marge de phase MP = 180° + φ(ω0dB) (lue à la pulsation de coupure à 0 dB), marge de gain MG = −G(ωπ) (lue où φ = −180°). Exigences 1.3.1.1 : MP > 75°, MG > 10 dB ; 1.3.1.3 : BP à 0 dB > 20 rad/s.

**Correction.** Le PI augmente le gain aux basses fréquences et porte la boucle ouverte en classe 2. La compensation du pôle dominant par $T_i=\tau_2$ laisse deux intégrateurs et le pôle rapide. L'avance de phase compense le manque de marge au voisinage de la coupure visée. L'annexe 1 donne $\sin\phi_{\max}=(a-1)/(a+1)$ et $\omega_{\max}=1/(T_{av}\sqrt a)$. On centre l'avance sur 20 rad/s puis on utilise la figure 22 pour choisir $K_p$ en vérifiant le dépassement et le temps de réponse.

## Partie V — Choix d'itinéraire d'un robot (informatique commune)

Cette partie construit un planificateur d'itinéraire dans un entrepôt modélisé par un graphe. **Rappel de cours** : graphe non orienté en liste d'adjacence (dict de listes de tuples) ; arêtes de longueur 1, temps discret (1 unité par déplacement) ; `position_skypod(tk)` donne les positions bloquées à l'instant tk ; `in` sur une liste est linéaire, sur un ensemble ou un dictionnaire constant en moyenne ; `sqrt` est dans le module `math`.

### Q34
> [!INDICATION]
> Quel module fournit `sqrt` ? Les composantes des positions sont accessibles par indexation. Appliquer le théorème de Pythagore aux deux écarts de coordonnées.

#### Solution
```python
from math import sqrt

def distance(som1: tuple[int, int], som2: tuple[int, int]) -> float:
    """Renvoie la distance euclidienne entre les deux positions som1 et som2."""
    return sqrt((som1[0] - som2[0])**2 + (som1[1] - som2[1])**2)
```

### Q35
> [!INDICATION]
> Filtrer la liste d'adjacence `G[sommet]`. Le dictionnaire `pos_indispo` a pour clés les positions bloquées à l'instant suivant.

#### Solution
```python
def voisin_dispo(G, sommet, pos_indispo):
    """Renvoie les voisins de la position actuelle accessibles à t + 1."""
    return [v for v in G[sommet] if v not in pos_indispo]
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
        if distance(s, Sarr) < distance(som_suivant, Sarr):
            som_suivant = s
    return som_suivant
```

### Q37
> [!INDICATION]
> Au début de chaque tour du DR6, `chemin[-1]` est la position à l'instant `t`. Tester l'arrivée avant de chercher les positions libres à `t + 1`. Que se passe-t-il si la liste des candidats est vide ?

#### Solution
On complète la fonction `trajet` du DR6 en conservant sa boucle sur les instants de 0 à `tmax` inclus.

```python
def trajet(G, tmax, Sdep, Sarr):
    """Renvoie le chemin glouton si l'arrivée est atteinte à temps, sinon []."""
    chemin = [Sdep]
    for t in range(tmax + 1):
        if chemin[-1] == Sarr:
            return chemin

        pos_indispo = position_skypod(t + 1)
        voisin_disponible = voisin_dispo(G, chemin[-1], pos_indispo)
        voisin_possible = [v for v in voisin_disponible if v not in chemin]

        # Sans voisin admissible, le robot attend à sa position actuelle.
        if len(voisin_possible) > 0:
            chemin.append(voisin_suivant(voisin_possible, Sarr))
    return []
```

Une attente ne crée pas de doublon dans `chemin`. Une arrivée à `tmax` est acceptée par le dernier test. Un éventuel déplacement calculé ensuite ne peut plus conduire au renvoi du chemin.

> [!METHODE]
> Algorithme glouton : choix local irréversible (ici, le voisin le plus proche de l'arrivée). Rapide, mais l'optimalité n'est pas garantie.

### Q38
> [!INDICATION]
> Distinguer le nombre d'instants examinés de la longueur de `chemin`. Utiliser le tableau 9 pour chiffrer le coût du test `v not in chemin` répété pour chaque voisin.

#### Solution
Notons $n$ le nombre de sommets, $m$ le degré maximal et $T=t_{\max}+1$ le nombre d'instants examinés en cas d'échec. La boucle peut effectuer $T$ tours, même si le robot reste bloqué. Au début du tour $t$, la liste `chemin` contient au plus $\min(n,t+1)$ sommets, car elle ne contient aucune répétition.

Dans le modèle usuel d'accès aux dictionnaires en temps constant, `position_skypod` coûte $O(1)$ par hypothèse et `voisin_dispo` coûte $O(1+m)$. Chacun des $m$ voisins au plus peut imposer un parcours de toute la liste pour le test `v not in chemin`. La recherche du minimum coûte ensuite au plus $O(m)$ et l'ajout coûte $O(1)$ d'après le tableau 9.

On obtient donc la majoration dans le pire cas

$$
\boxed{O\!\left(T\big(1+m\min(n,T)\big)\right).}
$$

Pour $m\geq1$, on peut retenir la borne plus simple $O((t_{\max}+1)mn)$. Les attentes empêchent de borner le nombre de tours par $n$ seul.

### Q39
> [!INDICATION]
> Dérouler `trajet` sur la figure 23 en respectant l'ordre du tableau 8 pour les ex æquo. Vérifier les arêtes horizontales réellement présentes aux lignes 1 et 2.

#### Solution
Sur la grille $4\times4$ de la figure 23, tous les sommets sont libres. Avec un horizon suffisant et le test strict de Q36, les choix successifs sont les suivants.

- Depuis (0,0), (0,1) et (1,0) sont à distance $\sqrt5$ de l'arrivée. Le tableau 8 place (0,1) en premier.
- Depuis (0,1), on préfère (1,1) à (0,2) car $\sqrt2<2$.
- Depuis (1,1), seuls (1,0) et (2,1) sont voisins et encore inexplorés. On choisit (2,1), à distance 1 contre $\sqrt5$.
- L'arête de (2,1) à (2,2) manque. On passe par (3,1), plus proche du but que (2,0), puis par (3,2), plus proche que (3,0). L'arrivée est alors voisine.

Le chemin glouton est donc

$$
\boxed{(0,0)\to(0,1)\to(1,1)\to(2,1)\to(3,1)\to(3,2)\to(2,2).}
$$

Il comporte **six déplacements**. En passant par (0,1), (0,2) puis (1,2), on atteint (2,2) en **quatre déplacements**, minimum imposé par les deux écarts de coordonnées. La stratégie gloutonne est donc **sous-optimale sur cet exemple**, même sans obstacle mobile.

### Q40
> [!INDICATION]
> Examiner les clés et les valeurs de `temps_visite`, son initialisation et les bornes de la boucle `for`. Quelle valeur subsiste pour une position jamais atteinte ?

#### Solution
```python
def temps_accès_position(G: dict[tuple[int, int], list[tuple[int, int]]],
                         tmax: int,
                         Sdep: tuple[int, int]) -> dict[tuple[int, int], float]:
    """G est le graphe d'adjacence, Sdep la position de départ à t = 0.
    tmax est le dernier instant examiné, inclus.
    Renvoie pour chaque sommet son premier instant d'accès depuis Sdep
    en tenant compte des obstacles mobiles et des attentes, ou float('inf')
    si ce sommet n'a pas été atteint au plus tard à tmax.
    """
```

### Q41
> [!INDICATION]
> Reproduire les étages de la file du DR7 depuis (0,0). Quand l'accès à (1,2) est bloqué, quel sommet doit être réinséré pour la tentative suivante ?

#### Solution
Pour $t_{\max}=10$, on remplit le DR8 avec les lignes croissantes de bas en haut, comme sur la figure 23.

| Ligne / colonne | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| 3 | 3 | 4 | 5 | 6 |
| 2 | 2 | 3 | **5** | 5 |
| 1 | 1 | 2 | **4** | 4 |
| 0 | 0 | 1 | 2 | 3 |

Depuis (0,0), on atteint (0,2) à $t=2$. La position (1,2) est bloquée à $t=2$ et $t=3$. La tentative pour $t=3$ échoue, donc (0,2) est réinséré dans la file pour une nouvelle tentative.

Après un pas d'attente, (1,2) est atteint à $t=4$, puis **(2,2) à $t=5$**. L'autre accès à (2,2), par (3,2), ne permettrait d'y entrer qu'à $t=6$.

### Q42
> [!INDICATION]
> Examiner les deux extrémités utilisées pour insérer et retirer les éléments de `file`. Pourquoi le DR7 mémorise-t-il `nbre_sommet` au début de chaque tour ?

#### Solution
C'est un **parcours en largeur modifié**. Les insertions en tête par `insert(0, ...)` et les retraits en fin par `pop()` forment une file « premier entré, premier sorti ». La valeur initiale de `nbre_sommet` limite le traitement aux sommets du niveau temporel courant. Les nouveaux voisins libres à $t+1$ et les sommets réinsérés pour réessayer un voisin bloqué ne seront traités qu'au tour suivant.

### Q43
> [!INDICATION]
> Partir de `Sarr` et remonter les temps de première visite. Examiner le cas de (1,2) en Q41. Quel temps faut-il attribuer aux attentes si aucun voisin n'a été découvert exactement un pas plus tôt ?

#### Solution
Soit $T$ le dictionnaire renvoyé par `temps_accès_position(G, tmax, Sdep)`. Si $T[\mathrm{Sarr}]=+\infty$, aucun trajet n'a été trouvé dans le délai. Sinon, partir de `Sarr` à son premier instant d'accès.

Pour un sommet $s$ atteint à $t=T[s]>0$, choisir parmi ses voisins celui dont le temps d'accès est minimal. Notons ce voisin $q$ et son temps $u=T[q]$.

On a $u\leq t-1$ puisqu'un voisin a permis d'atteindre $s$. Dans le modèle du DR7, le robot peut attendre sur une position déjà atteinte. Il peut donc y rester jusqu'à $t-1$ puis entrer en $s$ à l'instant $t$.

En remontant le trajet, inscrire $q$ pour chacun des instants de cette présence, puis recommencer à partir de $q$ à l'instant $u$.

Les temps de première visite décroissent strictement jusqu'à `Sdep` à l'instant 0. Inverser la liste donne un trajet de durée minimale $T[\mathrm{Sarr}]$. Pour Q41, on obtient

$$
(0,0)\to(0,1)\to(0,2)\to(0,2)\to(1,2)\to(2,2).
$$

La répétition de (0,2) traduit l'attente à $t=3$. Si une position occupée par le robot pouvait devenir interdite pendant l'attente, il faudrait vérifier la disponibilité à chaque instant et conserver les états (position, instant) pour reconstruire le trajet en général.

#### Compléments de cours — Partie V (itinéraire dans un graphe)

**Représentation d'un graphe non orienté.** Liste d'adjacence : dictionnaire associant à chaque sommet (ici un tuple (ligne, colonne)) la liste de ses voisins. Toutes les arêtes ont ici la longueur 1 et un déplacement d'une position à une voisine coûte un pas de temps. Les positions sont des tuples d'entiers : on accède aux composantes par indexation (som[0], som[1]) ; le test d'appartenance `v in liste` est linéaire en la taille de la liste, `v in ensemble` (ou dictionnaire) est constant en moyenne.

**Stratégie gloutonne « position la plus proche ».** À chaque instant, `trajet` choisit parmi les voisins non encore atteints et libres à l'instant suivant celui qui minimise la distance euclidienne à l'arrivée (fonction `distance` avec `math.sqrt`). Il attend si la liste est vide. Le chemin peut dépendre de l'ordre des voisins en cas d'égalité. Aucun retour arrière n'est prévu.

**Parcours en largeur (BFS) avec obstacles dynamiques.** `temps_accès_position` explore le graphe niveau par niveau : à l'instant t, les sommets traités comprennent aussi ceux où le robot a attendu. Le niveau suivant réunit les voisins à découvrir libres à t+1 et les positions réinsérées pour attendre. La file `file` est gérée avec `insert(0, ...)` et `pop()` ; la ré-insertion d'un sommet ayant encore des voisins inatteignables gère les blocages transitoires. C'est une version modifiée du BFS classique, adaptée aux autres robots de la flotte qui bloquent puis libèrent des positions.

**Reconstruction du trajet.** En remontant vers le départ, on passe à un voisin dont le premier instant d'accès est strictement antérieur. Un écart de $k$ pas se décompose en $k-1$ pas d'attente sur ce voisin puis un déplacement.

## Bilan

**Méthodes à retenir** :

- Cinématique au sol : roulement sans glissement en chaque contact → V = −R(ωg+ωd)/2, ω10 = R(ωg−ωd)/L (modèle différentiel) ; profil en trapèze : t2 = ω10max/γ10, t3 = π/(2ω10max) (Q2–Q8).
- Montée verticale : Ec (König), Jeq ramenée sur l'arbre moteur, TEC avec puissance nulle des chaînes (roulement sur chaîne fixe) → $C_m=(J_{eq}\dot\omega_{m1}-m_SgR_p r)/2-C_f r$ si $C'_f=-C_f$ ; Pmax ≈ 0,9 kW/moteur (Q9–Q16).
- Asservissement : statique (Yg, Yd, $C_r^g=R_pY_g$, $C_r^d=-R_pY_d$), moteur CC (Hm du 2nd ordre), asservissement différentiel Heq = 2 Kadapt Rp Hm/(L p), FTBO non corrigée de classe 1 et d'ordre 3, τ1 ≈ 3,35·10⁻⁴ s et τ2 ≈ 8,52·10⁻² s, PI (Ti = τ2, classe 2) puis avance de phase (a = (1+sinϕmax)/(1−sinϕmax), ωmax = 1/(Tav√a) = 20 rad/s), Kp ≈ 3,5 sur simulation (Q17–Q33).
- Informatique : graphes en dict de tuples, distance euclidienne, glouton (voisin le plus proche), BFS modifié avec obstacles, complexité du glouton bornée en fonction de l'horizon, reconstruction du trajet avec les attentes (Q34–Q43).

**Pré-requis à revoir** : champ des vitesses et roulement sans glissement, théorèmes de l'énergie (TEC, König), statique du solide (moments), machine à courant continu et schémas-blocs, diagrammes de Bode et marges de stabilité, correcteurs PI/avance de phase, parcours de graphes (BFS, plus courts chemins) et complexités.

**Questions classiques transposables** : Q2–Q4 (modèle différentiel), Q7 (aire d'un trapèze), Q11–Q13 (inertie équivalente + TEC), Q18 (statique, moments), Q24–Q27 (FTBO non corrigée de classe 1, identification τ1 τ2), Q29–Q32 (réglage PI + avance de phase), Q36–Q39 (glouton sur graphe), Q41 (BFS avec obstacle), Q43 (reconstruction de chemin).
