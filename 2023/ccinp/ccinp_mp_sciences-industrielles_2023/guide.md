# CCINP MP — Sciences industrielles 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Sciences industrielles du concours CCINP, filière MP, session 2023 (épreuve MP7SI, mutualisée avec E3A-Polytech, durée **4 h**, calculatrices **autorisées**). Le sujet s'intitule « Contrôle d'une machine de forage » : une foreuse réalise des pieux de fondation profonde (positionnement, forage, ferraillage, bétonnage) ; on étudie sa **stabilité** (Partie I), l'**asservissement en vitesse de sa table de forage** (Partie II) et l'**édition informatique d'un rapport de chantier** (Partie III).

**Découpage et notions mobilisées** — trois parties indépendantes, **41 questions** :

- **Partie I (Q1–Q12)** — exigences 1.1 (stabilité) et 1.2 (équilibrage statique initial, $b\% < 50\%$ dans la pire posture) : statique du solide (PFS/TRS/TMS, centre de gravité, barycentre), torseurs de répartitions surfaciques de pression (trapézoïdales puis triangulaires), lecture et complétion d'un diagramme d'états ;
- **Partie II (Q13–Q30)** — exigence 2.1.1 (erreur statique nulle, marges de phase 30° et de gain 40 dB) : cinématique du solide (roulement sans glissement, composition des vitesses), dynamique (PFD), transformée de Laplace et fonctions de transfert, modélisation hydraulique (servo-pompe, moteur hydraulique), asservissement (FTBO/FTBF, correcteurs P et PI, diagramme de Bode) ;
- **Partie III (Q31–Q41)** — informatique commune : SQL (tables Site/Forage/Operation), Python (numpy/matplotlib : dérivation discrète, tracés), algorithmique (tri rapide, k-plus proches voisins, enveloppe concave).

**Difficulté et gestion du temps** : 4 h pour 41 questions, soit environ 5–6 minutes par question en moyenne. Les questions rapides et sûres : Q1–Q5 (statique), Q15–Q16 (équilibres), Q21–Q22 (Laplace direct), Q25–Q27 (types et erreur statique), Q31–Q34 (SQL/Python simples), Q36–Q37 (cours sur le tri). Les questions à préparer au brouillon : Q10–Q11 (DR1/DR2, images), Q28–Q29 (Bode sur DR3). Ne pas rester bloqué sur une lecture graphique : la méthode suffit.

**Limite de la source** : extraction texte sans OCR ; figures, DR1, DR2, DR3, D4 et annexe 5 sont des images sans texte. Pour les questions qui s'y appuient (Q10, Q11, Q28, Q29, Q30, placement des blocs de l'annexe 5 en Q19/Q23), la méthode est donnée et la réponse déductible du texte, la limite étant signalée (voir aussi la revue).

## Partie I — Contrôle de la stabilité de la machine de forage

Cette partie enchaîne le **basculement statique** (I.1, Q1–Q4) et le **contrôle de la pression du sol** (I.2, Q5–Q9), puis une **étude séquentielle** (Q10–Q12). Rappels de cours : PFS (TRS + TMS) ; le basculement d'un solide sur un appui linéique a lieu quand la réaction de l'appui opposé s'annule ; centre de gravité $G$ défini par $M\overrightarrow{OG} = \sum m_i\overrightarrow{OG_i}$ ; pour une répartition surfacique, la résultante et le moment s'obtiennent par intégration de la densité de force.

### Q1
> [!INDICATION]
> Isoler la table de forage avec son outil : quelles sont les trois actions verticales en présence en quasi-statique ?

> [!INDICATION]
> Écrire la résultante nulle sur la verticale ; le poids de S3 fait intervenir m, le câble transmet 2Fw (deux brins).

#### Solution
On isole $S_3 = \{$table + outil$\}$. Actions verticales : poids $-mg\vec{z}$, câble $2F_w\vec{z}$, sol $F_{sol}\vec{z}$. PFS (résultante nulle) :

$$
\boxed{F_{sol} = mg - 2F_w}
$$

Mesurer $F_w$ dans le câble suffit donc à connaître l'effort de forage, sans capteur au sol.

> [!METHODE]
> Pour estimer un effort inconnu en bout d'outil, isoler l'outil seul : l'équilibre quasi-statique relie directement les efforts qui lui sont appliqués.

### Q2
> [!INDICATION]
> Isoler la machine entière Σ = {S1, S2, S3} : le câble devient interne. Quelles sont les actions extérieures (poids, sol sur l'outil, réactions des deux chenilles) et leurs points d'application ?

> [!INDICATION]
> PFS : une équation de résultante sur z, une équation de moment en O sur y (les x_G = r cos θ, x_F = R cos θ, x_I = −a, x_J = +a ; le moment sur y d'une force F_z appliquée en x_P vaut −x_P F_z).

> [!INDICATION]
> Deux équations, deux inconnues Fg et Fd : sommer et soustraire les deux équations pour les isoler.

#### Solution
Résultante sur $\vec{z}$ :

$$
F_g + F_d = Mg - F_{sol}
$$

Moment en $O$ sur $\vec{y}$ :

$$
Mg\,r\cos\theta - R F_{sol}\cos\theta + a F_g - a F_d = 0
$$

D'où :

$$
\boxed{F_g = \frac{Mg - F_{sol}}{2} + \frac{(R F_{sol} - M g r)\cos\theta}{2a}}
$$

$$
\boxed{F_d = \frac{Mg - F_{sol}}{2} - \frac{(R F_{sol} - M g r)\cos\theta}{2a}}
$$

> [!PIEGE]
> Ne pas faire apparaître 2Fw dans le bilan de Σ : le câble est interne à {S1, S2, S3} (le treuil est sur le châssis). Le facteur 2 de 2Fw n'intervient que pour l'isolement de S3 (Q1).

### Q3
> [!INDICATION]
> Le basculement à droite correspond au décollement de la chenille gauche : quelle réaction s'annule ?

> [!INDICATION]
> Poser Fg = 0 dans le résultat de Q2. Sans effort de forage, quelle inégalité sur r cos θ assure la stabilité ? Interpréter : verticale de G et polygone de sustentation.

#### Solution
Condition de basculement à droite ($F_g = 0$, puis $F_g < 0$ impossible) :

$$
\boxed{(Mg - F_{sol})\,a + (R F_{sol} - M g r)\cos\theta = 0}
$$

Sans forage ($F_{sol} = 0$) : $r\cos\theta = a$ à la limite, basculement évité si :

$$
\boxed{|r\cos\theta| < a}
$$

**Interprétation** : la verticale de $G$ doit couper le sol entre les deux chenilles (segment $[-a,+a]$) ; $b\%$ est le rapport du moment de renversement $Mg\,r\cos\theta$ au moment maximal $Mg\,a$ :

$$
\boxed{b\% = 100\,\frac{|r\cos\theta|}{a}}
$$

### Q4
> [!INDICATION]
> r est la coordonnée sur x du centre de gravité total : barycentre des trois ensembles (tourelle+châssis à x = 0, équipements mobiles à x = +4,4 m, contrepoids à x = −4,3 m).

> [!INDICATION]
> Exigence 1.2 dans le pire cas θ = 0 : b% = 100 r/a < 50, donc r < a/2. Résoudre l'inéquation en ncp et conclure par excès.

> [!INDICATION]
> Vérifier le résultat : calculer r (et b%) pour ncp = 2 et ncp = 3 pour confirmer que 3 est le minimum entier.

#### Solution
$$
\boxed{r = \frac{214{,}72 - 34{,}4\,n_{cp}}{93{,}5 + 8\,n_{cp}} \text{ (m)}}
$$

Condition $r < 1{,}05$ m :

$$
116{,}545 < 42{,}8\,n_{cp} \quad\Longrightarrow\quad n_{cp} > 2{,}72
$$

$$
\boxed{n_{cp,\min} = 3}
$$

Vérification : $n_{cp} = 3 \Rightarrow r \approx 0{,}949$ m, $b\% \approx 45{,}2\% < 50\%$.

> [!METHODE]
> Dimensionner des contrepoids = écrire le barycentre en fonction du nombre de masses ajoutées, puis traduire l'exigence (ici b% < 50 %) en inégalité sur la position de G.

### Q5
> [!INDICATION]
> Résultante équivalente de deux glisseurs parallèles : F_eq = somme des résultantes. La position e conserve le moment en O : écrire M_O(poids) + M_O(F_sol) = M_O(F_eq).

> [!INDICATION]
> Exprimer F_sol avec mg − 2Fw (Q1) pour ne faire apparaître que M, m, Fw, R, r, g.

#### Solution
$$
\boxed{F_{eq} = (m-M)g - 2F_w < 0}
$$

$$
\boxed{e = \frac{M g\,r - R(m g - 2F_w)}{(M-m)g + 2F_w}}
$$

> [!PIEGE]
> F_eq est négatif (le poids domine) : c'est pourquoi les formules de pression de Q9 font intervenir −F_eq > 0.

### Q6
> [!INDICATION]
> La force élémentaire est la pression p_g(y) = A y/L + B fois l'élément de surface dx dy, selon z. Le moment élémentaire en O s'obtient par OP ∧ dF.

> [!INDICATION]
> Attention au signe : x ∧ z = −y et y ∧ z = x ; la chenille gauche est à x = −a.

#### Solution
$$
\boxed{d\vec{F}_{0\to cg}(P) = \left(A\frac{y}{L} + B\right) dx\,dy\;\vec{z}}
$$

$$
\boxed{d\vec{M}_{O,0\to cg}(P) = \left[\left(A\frac{y^2}{L} + B y\right)\vec{x} + a\left(A\frac{y}{L} + B\right)\vec{y}\right] dx\,dy}
$$

### Q7
> [!INDICATION]
> Intégrer sur la chenille : x sur la largeur l, y de −L/2 à +L/2. Utiliser ∫ y dy = 0 et ∫ y² dy = L³/12.

#### Solution
$$
\boxed{\vec{F}_{0\to cg} = B L l\;\vec{z}}
$$

$$
\boxed{\vec{M}_{O,0\to cg} = \frac{A L^2 l}{12}\vec{x} + a B L l\;\vec{y}}
$$

> [!METHODE]
> Pour une répartition linéaire de pression : résultante = pression moyenne × surface ; moment = intégrale de y·p(y). Les intégrales impaires de y s'annulent sur [−L/2, L/2].

### Q8
> [!INDICATION]
> Chaque scalaire du système (1) est une projection d'un théorème général appliqué à Σ soumis à F_eq et aux réactions du sol.

#### Solution
- $(D+B)Ll = -F_{eq}$ : **TRS** projeté sur $\vec{z}$ ;
- $(C+A)L^2l/12 = -F_{eq}e\sin\theta$ : **TMS en O** projeté sur $\vec{x}$ ;
- $(D-B)Lla = -F_{eq}e\cos\theta$ : **TMS en O** projeté sur $\vec{y}$.

### Q9
> [!INDICATION]
> Avec C = A, résoudre le système (1) en A, B, D (B + D et D − B donnent B et D). La pression maximale d'une chenille est moyenne + écart/2, soit B + A/2 ou D + C/2.

> [!INDICATION]
> La pression maximale sous la foreuse est le max des deux ; dans la posture étudiée (e cos θ > 0), c'est la formule avec + e cos θ / a.

> [!INDICATION]
> Factoriser par −Feq/(2Ll) pour faire apparaître la forme demandée (1 + e cos θ/a + 6 e sin θ/L) ; −Feq > 0 puisque Feq < 0.

#### Solution
$$
\boxed{A = C = -\frac{6 F_{eq} e\sin\theta}{L^2 l}}
$$

$$
\boxed{B = -\frac{F_{eq}}{2Ll}\left(1 + \frac{e\cos\theta}{a}\right)}
$$

$$
\boxed{D = -\frac{F_{eq}}{2Ll}\left(1 - \frac{e\cos\theta}{a}\right)}
$$

$$
\boxed{p_{max} = \frac{-F_{eq}}{2Ll}\left(1 + \frac{e\cos\theta}{a} + \frac{6 e\sin\theta}{L}\right)}
$$

### Q10
> [!INDICATION]
> Relire la séquence textuelle de l'énoncé (acquisition → b% → pmin → trapèze ou triangle → pmax → comparaison → alarme → ARU → dégagement) et la traduire en transitions avec gardes entre les états du DR1.

> [!INDICATION]
> Les gardes à faire apparaître : [pmin > 0], [pmin ≤ 0], [pmax > psol ou b% > 90 %], [ARU = 1], [FinDeg = 1]. Le DR1 est une image : la méthode et les gardes sont déductibles du texte.

#### Solution
Les cinq transitions manquantes codent : ACQUISITION → BASCULEMENT STATIQUE → PRESSIONS DU SOL/VÉRIFICATION DU MINIMUM ; VÉRIFICATION DU MINIMUM → TRAPÈZES [pmin > 0] et → TRIANGLE-TRAPÈZE [pmin ≤ 0] ; TRAPÈZES/TRIANGLE-TRAPÈZE → ALARME [pmax > psol ou b% > 90 %] (sinon retour ACQUISITION) ; ALARME → DÉGAGEMENT [ARU = 1] puis DÉGAGEMENT → ACQUISITION [FinDeg = 1].

### Q11
> [!INDICATION]
> La valeur retenue de pmax est la formule trapézoïdale si pmin > 0, triangulaire sinon : surligner l'enveloppe de ces deux formules sur le DR2. Le gravier compact a une pression admissible de 400 kPa (tableau 1).

> [!INDICATION]
> L'alarme se déclenche au premier instant où pmax retenue > 400 kPa (ou b% > 90 %) : c'est l'intersection de la courbe retenue avec le seuil, à lire sur le DR2 (image).

#### Solution
Méthode ci-dessus ; instant d'alarme = première intersection de la courbe $p_{max}$ retenue avec $p_{sol} = 400$ kPa sur le DR2, à lire graphiquement au cours du déploiement, de l'orientation et du positionnement de la tourelle.

> [!PIEGE]
> Ne pas confondre pmax et pmin, ni oublier que le seuil dépend du matériau : tableau 1, gravier compact → 400 kPa.

### Q12
> [!INDICATION]
> Deux risques de perte de stabilité : basculement (critère global de moment) et affaissement du sol (critère local de contrainte). Quels indicateurs mesurent chacun ?

#### Solution
$b\%$ = risque de **basculement** (équilibre global, verticale de $G$ vs polygone de sustentation) ; $p_{max}$ = risque d'**affaissement** du sol sous une chenille (contrainte locale). Les deux sont nécessaires à l'exigence 1.1 : blocage si $p_{max} > p_{sol}$ ou $b\% > 90\,\%$. Une machine peut s'enfoncer sans basculer, ou basculer avant d'atteindre la pression admissible.

#### Compléments de cours — Partie I (statique et pression de contact)

**PFS et basculement.** Pour un solide soumis à des forces, TRS + TMS. Au basculement autour d'un appui, la réaction de l'autre appui s'annule ; la condition de stabilité s'écrit sur la position de la verticale du centre de gravité (polygone de sustentation).

**Torseur d'une répartition surfacique.** Pour une densité surfacique de force $d\vec{F} = p\,dS\,\vec{z}$, la résultante est $\iint p\,dS$ et le moment en $O$ est $\iint \overrightarrow{OP}\wedge d\vec{F}$. Pour $p(y) = Ay/L + B$ sur un rectangle $L\times l$ centré : $\iint p\,dS = BLl$ et $\iint y p\,dS = AL^2l/12$.

**Pression trapézoïdale / triangulaire.** Pression max = moyenne + |écart|/2 ; si la pression minimale calculée devient négative (interdit physiquement), on passe en répartition triangulaire avec pression minimale nulle, ce qui rompt l'hypothèse C = A.

## Partie II — Contrôle de la vitesse de la table de forage

Cette partie couvre la **cinématique du câble et des poulies** (Q13–Q14), la **dynamique de l'amortisseur Kelly** (Q15–Q19), la **modélisation hydraulique** (Q20–Q22), puis l'**asservissement** (Q23–Q30). Rappels de cours : roulement sans glissement au point de contact (égalité des vitesses) et composition des vitesses $\vec{V}(P,A/C) = \vec{V}(P,A/B) + \vec{V}(P,B/C)$ ; PFD ; Laplace à conditions initiales nulles ; FTBO/FTBF $H_{BF} = H_{BO}/(1+H_{BO})$ ; système de type $k$ → erreur statique nulle en échelon pour $k \ge 1$ ; correcteur PI $K_p(1 + 1/(T_i p))$ ; Bode (cassure $1/T_i$, pente +20 dB/déc du gain de l'intégrateur, phase de +90° à 0°).

### Q13
> [!INDICATION]
> Écrire la composition des vitesses au point I comme celle donnée en J. Quels termes sont nuls (roulement sans glissement ; brin amarré au châssis) ?

> [!INDICATION]
> V(I,4/3) s'obtient par le champ des vitesses de la poulie 3 : V = ω₃ y ∧ CI avec CI = R₃ x.

#### Solution
$$\vec{V}(I,4/3)\cdot\vec{z} = R_3\omega_3$$, $\vec{V}(I,3/\text{câble}) = \vec{0}$ (sans glissement), $\vec{V}(I,\text{câble}/0)\cdot\vec{z} = 0$ (brin amarré en $O$), d'où :

$$
\boxed{V = R_3\omega_3}
$$

> [!METHODE]
> Poulie roulant sans glisser sur un brin fixe = roue roulant sur un rail : le point de contact est au repos, V(centre) = Rω.

### Q14
> [!INDICATION]
> Combiner V = R₃ω₃ (Q13) et V = −R₃ω₃ + R₁ω₁ (donné en J). Exprimer V en fonction de ω₁ = ωw seulement.

#### Solution
$$
2V = R_1\omega_1 \quad\Longrightarrow\quad \boxed{R_{eq} = \frac{R_1}{2}}
$$

Le mécanisme équivaut à un tambour de rayon $R_1/2$ : c'est un moufle à deux brins.

### Q15
> [!INDICATION]
> n ressorts identiques en parallèle entre les mêmes solides : les raideurs s'ajoutent ; idem pour les amortisseurs.

#### Solution
$$
\boxed{k_T = n k \qquad \lambda_T = n\lambda}
$$

### Q16
> [!INDICATION]
> Premier bilan : isoler l'ensemble 5 seul suspendu (Fsol = 0) ; deuxième : isoler {4+5} (suspensions internes). Écrire la résultante nulle sur z dans chaque cas, à l'équilibre (Δz = Δze).

#### Solution
Équilibre de 5 :

$$
\boxed{k_T(\Delta z_0 - \Delta z_e) = -M_K g}
$$

Équilibre de {4+5} :

$$
\boxed{2F_{we} = (M_T + M_K)g}
$$

### Q17
> [!INDICATION]
> Isoler la table 4 et appliquer le PFD selon z : lister câble (2Fwe + δFw), poids, ressort, amortisseur.

#### Solution
$$
\boxed{M_T\ddot{z}_4 = 2F_{we} + \delta F_w - M_T g + k_T(\Delta z_0 - z_4 + z_5) - \lambda_T(\dot{z}_4 - \dot{z}_5)}
$$

### Q18
> [!INDICATION]
> Substituer z₄ = ẑ₄ + Δze/2 et z₅ = ẑ₅ − Δze/2 dans l'équation de Q17 (et dans celle de l'ensemble 5), puis éliminer les constantes avec les deux équations d'équilibre de Q16.

> [!INDICATION]
> Regrouper les termes en ẑ₄, ż₄ d'un côté, ẑ₅, ż₅ de l'autre : on doit retrouver exactement la structure du système (2).

#### Solution
$$
\boxed{M_T\ddot{\hat z}_4 + \lambda_T\dot{\hat z}_4 + k_T\hat z_4 = \lambda_T\dot{\hat z}_5 + k_T\hat z_5 + \delta F_w}
$$

$$
\boxed{M_K\ddot{\hat z}_5 + \lambda_T\dot{\hat z}_5 + k_T\hat z_5 = \lambda_T\dot{\hat z}_4 + k_T\hat z_4 + F_{sol}}
$$

> [!METHODE]
> Pour éliminer la pesanteur, se placer autour de la position d'équilibre : les changements de variable proposés translatent les positions de ±Δze/2.

### Q19
> [!INDICATION]
> Passer le système (2) en Laplace (CI nulles), remarquer que V(p) = p Ẑ₄(p), puis résoudre le système 2×2 en Ẑ₄ et Ẑ₅.

> [!INDICATION]
> Poser D(p) = produit des deux polynômes diagonaux − (λT p + kT)² (déterminant du système).

#### Solution
$$
\boxed{H_6(p) = \frac{V(p)}{F_{sol}(p)} = \frac{p(\lambda_T p + k_T)}{D(p)}}
$$

$$
\boxed{H_7(p) = \frac{\hat Z_5(p)}{F_{sol}(p)} = \frac{M_T p^2 + \lambda_T p + k_T}{D(p)}}
$$

$$
\boxed{H_8(p) = \frac{V(p)}{\delta F_W(p)} = \frac{p(M_K p^2 + \lambda_T p + k_T)}{D(p)}}
$$

avec $D(p) = (M_T p^2 + \lambda_T p + k_T)(M_K p^2 + \lambda_T p + k_T) - (\lambda_T p + k_T)^2$. (Placement des blocs sur l'annexe 5, image : $F_{sol}$ et $\Delta F_w$ en entrées, $V(p)$ en sortie.)

### Q20
> [!INDICATION]
> L'équation (v) est une équation de rotation : quel théorème, projeté sur quel axe, sur quel isolement (rotor + réducteur + tambour) ?

> [!INDICATION]
> Pour Jeq : écrire l'énergie cinétique de tous les solides tournants ramenée sur l'arbre moteur (TEC) et utiliser les rapports de transmission.

#### Solution
TMD projeté sur l'axe du moteur, appliqué à l'ensemble des solides tournant avec l'arbre moteur. $J_{eq} = \sum_i J_i (\omega_i/\omega_m)^2$ par le TEC, les $\omega_i$ se déduisant des rapports de transmission ($k_r$, engrenages, poulies).

### Q21
> [!INDICATION]
> Appliquer Laplace terme à terme aux équations (i)–(v), conditions initiales nulles (dérivée → multiplication par p).

#### Solution
$$
Q_p(p) = K_s U_s(p)
$$

$$
\frac{V_0}{B}p\,\Delta P(p) = Q_p(p) - Q_m(p)
$$

$$
Q_m(p) = C_Y\Omega_m(p)
$$

$$
C_m(p) = C_Y\Delta P(p)
$$

$$
(J_{eq}p + a)\Omega_m(p) = C_m(p) - C_r(p)
$$

### Q22
> [!INDICATION]
> Lire chaque Hj sur une équation de Q21 : H1 = Qp/Us, H2 = ΔP/(Qp−Qm), H3 = Cm/ΔP, H4 = Qm/Ωm, H5 = Ωm/(Cm−Cr).

#### Solution
$$
\boxed{H_1 = K_s \qquad H_2 = \frac{B}{V_0 p} \qquad H_3 = C_Y \qquad H_4 = C_Y \qquad H_5 = \frac{1}{J_{eq}p + a}}
$$

### Q23
> [!INDICATION]
> Rôle de Kihm : rendre la boucle à retour unitaire en vitesse, c'est-à-dire faire du signal capteur une image de V. La chaîne mesure Ωm (génératrice Kgen) et l'on a V = kr Req Ωm.

#### Solution
$$
\boxed{K_{ihm} = \frac{k_r R_{eq}}{K_{gen}}}
$$

### Q24
> [!INDICATION]
> Sur la figure 11, la boucle interne (Qm = H4 Ωm rétroagissant sur le comparateur de H2) donne un dénominateur 1 + H2H3H4H5 ; le numérateur est le produit de la chaîne directe H1H2H3H5.

> [!INDICATION]
> Écrire Ωm = H5[H3H2(H1Us − H4Ωm) − Cr] et isoler Ωm/Us.

#### Solution
$$
\boxed{H(p) = \frac{\Omega_m(p)}{U_s(p)} = \frac{H_1 H_2 H_3 H_5}{1 + H_2 H_3 H_4 H_5}}
$$

### Q25
> [!INDICATION]
> Figure 12 : retour unitaire, chaîne directe K0·C(p) entre ε et V. La FTBO est le produit de la chaîne directe.

#### Solution
$$
\boxed{G_{BO}(p) = \frac{V(p)}{\varepsilon(p)} = K_0 K_p}
$$

### Q26
> [!INDICATION]
> Avec C(p) = Kp, quel est le type de la BO ? Pour un échelon de consigne, l'erreur statique d'un système de type 0 vaut Vc/(1 + gain statique de la BO).

#### Solution
Type 0, donc $\varepsilon_\infty = \frac{V_c}{1+K_0K_p} \neq 0$ : **non**, l'exigence d'erreur statique nulle n'est pas satisfaite en P.

> [!METHODE]
> Erreur statique en poursuite d'échelon = 0 si et seulement si la BO est de type ≥ 1 (un intégrateur dans la chaîne directe).

### Q27
> [!INDICATION]
> Le PI apporte un facteur 1/p : quel est le nouveau type de la BO ? Conclure pour un échelon (si stabilité).

#### Solution
Type 1 :

$$
\boxed{\varepsilon_\infty = 0}
$$

**Oui**, l'exigence de précision est satisfaite.

### Q28
> [!INDICATION]
> C(p) = Kp(1 + 1/(Ti p)) avec Kp = 1, Ti = 10 s : C(p) = (1+10p)/(10p). Pulsation de cassure ω₀ = 1/Ti = 0,1 rad/s. Asymptotes de gain (intégrateur puis gain Kp), phase de 90° à 0°.

> [!INDICATION]
> Tracer sur le DR3 : gain +20 dB/déc sous ω₀, 0 dB au-dessus, courbe réelle à +3 dB en ω₀ ; phase 90° → 0° avec 45° en ω₀.

#### Solution
Construction décrite ci-dessus : $|C(j\omega)| = \sqrt{1+(10\omega)^2}/(10\omega)$, phase $\varphi = 90° - \arctan(10\omega)$. (DR3 : grille de Bode à compléter.)

### Q29
> [!INDICATION]
> Changer Kp translate verticalement la courbe de gain de la BO de 20 log10(Kp/Kp0), sans toucher à la phase. La marge de phase se lit à la pulsation de coupure à 0 dB.

> [!INDICATION]
> Pour garantir 30° de marge : lire sur le DR3 la pulsation ω150 où la phase vaut −150°, et régler Kp pour que le gain coupe 0 dB en ω150 (Kp = Kp0·10^(−G_dB(ω150)/20)). Reporter la valeur dans le cadre du DR3.

> [!INDICATION]
> Attention au sens de la variation : augmenter Kp remonte la courbe de gain, donc augmente ωc, là où la phase est plus faible — pour gagner de la marge de phase, on diminue généralement Kp.

#### Solution
Méthode ci-dessus ; la valeur de $K_p$ se lit graphiquement sur le DR3 (image non OCRisée : la méthode est l'essentiel, la valeur dépend de la lecture).

### Q30
> [!INDICATION]
> L'amortisseur ajoute un mode propre (couplage souple) : sur quelles grandeurs fréquentielles agit-il (phase, résonance) ? Change-t-il le gain statique ou le type de la BO ?

#### Solution
Il influe sur la **marge de phase** (et le dépassement) aux fréquences moyennes/hautes, pas sur l'erreur statique (type 1 conservé). Les courbes D4 montrent que la marge de phase reste ≥ 30° avec le correcteur choisi : **exigences 2.1.1 satisfaites avec amortisseur** (lecture qualitative, D4 image).

#### Compléments de cours — Partie II (cinématique, dynamique, asservissement)

**Roulement sans glissement et composition des vitesses.** Au point de contact, $\vec{V}(P,\text{câble}/\text{poulie}) = \vec{0}$ ; on écrit $\vec{V}(P,4/0) = \vec{V}(P,4/3) + \vec{V}(P,3/\text{câble}) + \vec{V}(P,\text{câble}/0)$. Un moufle à deux brins donne $V = R_1\omega_1/2$ (rayon équivalent $R_1/2$).

**PFD et changement de variable.** Pour un système masse-ressort-amortisseur à deux masses couplées, écrire le PFD de chaque masse, puis se placer autour de l'équilibre (translation des positions) pour éliminer la pesanteur.

**Laplace et fonctions de transfert.** À CI nulles, dérivée → ×p. Un système 2×2 se résout par son déterminant ; la FTBO d'un schéma avec boucle interne vaut chaîne directe/(1 + produit de la boucle).

**Asservissement.** $H_{BF} = H_{BO}/(1+H_{BO})$ ; type = nombre d'intégrateurs de la BO ; erreur statique nulle en échelon si type ≥ 1. Correcteur PI : $C(p) = K_p(1 + 1/(T_i p))$, cassure à $1/T_i$, gain de l'intégrateur $+20$ dB/déc, phase de $+90°$ à $0°$. Marge de phase lue à la pulsation de coupure à 0 dB ; modifier $K_p$ translate la courbe de gain verticalement.

## Partie III — Édition d'un rapport de chantier (Informatique Commune)

Cette partie est de l'**informatique commune** : SQL sur la base (Site, Forage, Operation) puis Python (numpy/matplotlib) pour les tracés, et l'algorithme ConcaveHull (annexe 4). Rappels : SQL (SELECT/WHERE, sous-requête, JOIN, SUM) ; Python (`for`, listes, `plt.figure()`, `plt.plot(X, Y)`) ; tri rapide (pivot, segmentation, récursion) ; complexité $O(n^2)$ au pire, $O(n\log n)$ au mieux.

### Q31
> [!INDICATION]
> La table Site contient nom et dates. Une seule clause WHERE sur nom suffit.

#### Solution
```sql
SELECT dates
FROM Site
WHERE nom = 'Heilbronn';
```

### Q32
> [!INDICATION]
> Quantité totale de béton du chantier : SUM(quantitebeton) sur la table Forage, en filtrant par le idsite du chantier « Heilbronn » (sous-requête sur Site).

#### Solution
```sql
SELECT SUM(quantitebeton)
FROM Forage
WHERE idsite = (SELECT idsite FROM Site WHERE nom = 'Heilbronn');
```

### Q33
> [!INDICATION]
> Filtrer Operation sur operationnumero = 1 et pieunumero = 1, et vérifier l'appartenance au chantier par une jointure Forage–Site (ou une sous-requête).

#### Solution
```sql
SELECT op.temps, op.effort, op.profondeur
FROM Operation op
JOIN Forage f ON op.pieunumero = f.pienumero
JOIN Site s ON f.idsite = s.idsite
WHERE op.operationnumero = 1
  AND op.pieunumero = 1
  AND s.nom = 'Heilbronn';
```

### Q34
> [!INDICATION]
> Vitesse instantanée = pente discrète de profondeur en fonction du temps ; convertir cm → mm (×10) pour avoir des mm/s. Imposer vitesse[0] = 0.

#### Solution
```python
def TrouverVitesse(profondeur, temps):
    vitesse = [0]
    for i in range(1, len(temps)):
        vitesse.append(10 * (profondeur[i] - profondeur[i-1]) / (temps[i] - temps[i-1]))
    return vitesse
```

> [!PIEGE]
> La profondeur est en cm et on veut des mm/s : ne pas oublier le facteur 10. La liste renvoyée doit avoir la même longueur que temps.

### Q35
> [!INDICATION]
> Trois figures séparées (plt.figure() avant chaque plt.plot) ; la profondeur doit être en ordonnée : plt.plot(X, profondeur) avec X = temps, vitesse ou effort.

#### Solution
```python
temps, effort, profondeur = rapport
vitesse = TrouverVitesse(profondeur, temps)

plt.figure()
plt.plot(temps, profondeur)

plt.figure()
plt.plot(vitesse, profondeur)

plt.figure()
plt.plot(effort, profondeur)

plt.show()
```

### Q36
> [!INDICATION]
> La fonction Tri fait : pivot, segmentation, deux appels récursifs. C'est quel algorithme de tri classique ? Quelles complexités au pire et au mieux ?

#### Solution
**Tri rapide (quicksort)**. Pire cas : $O(n^2)$ ; meilleur cas : $O(n\log n)$.

### Q37
> [!INDICATION]
> Après Segmentation, que contient le segment gauche (indices gauche..rang−1) ? Si rang ≥ gauche + k, où se trouvent forcément les k plus petits éléments ?

#### Solution
Le segment gauche contient au moins $k$ éléments tous $\le$ pivot : les $k$ plus petites distances y sont toutes, donc inutile de trier la droite — le test `if rang < gauche + k` saute cet appel inutile.

> [!METHODE]
> Optimisation classique du tri partiel : on ne trie que la partie qui peut contenir les k plus petits éléments.

### Q38
> [!INDICATION]
> Compléter la boucle de segmentation : avancer rang quand L[i] < p et échanger L[i] avec L[rang] (le pivot reste en L[gauche] jusqu'à l'échange final).

#### Solution
```python
def Segmentation(L, gauche, droite):
    p = L[gauche]
    rang = gauche
    for i in range(gauche, droite + 1):
        if L[i] < p:
            rang = rang + 1
            L[i], L[rang] = L[rang], L[i]
    L[gauche], L[rang] = L[rang], L[gauche]
    return rang
```

### Q39
> [!INDICATION]
> Parcourir Points, calculer pour chaque point la distance euclidienne à A (tuple (x,y)), et construire la liste Dist dans le même ordre.

#### Solution
```python
def Distances(Points, A):
    Dist = []
    for i in range(len(Points)):
        dx = Points[i][0] - A[0]
        dy = Points[i][1] - A[1]
        Dist.append(sqrt(dx**2 + dy**2))
    return Dist
```

### Q40
> [!INDICATION]
> Construire la liste de tuples (x,y) à partir de C et N (zip), appeler ConcaveHull, puis tracer le nuage et le polygone avec plt.plot.

#### Solution
```python
Points = list(zip(C, N))
Hull = ConcaveHull(Points)

plt.figure()
plt.plot(C, N, '.')
plt.plot([p[0] for p in Hull], [p[1] for p in Hull])
plt.show()
```

### Q41
> [!INDICATION]
> On ne cherche que la partie supérieure de l'enveloppe expérimentale. Que suffit-il de faire des points pour obtenir cette enveloppe supérieure, sans k-plus proches voisins ni tri angulaire ?

#### Solution
Trier les points par $N$ croissant et retenir, pour chaque valeur (ou classe) de $N$, le couple $C$ maximal : l'enveloppe supérieure est la courbe de ces maxima, en $O(n\log n)$ (un seul tri). Variante : enveloppe convexe par le « monotone chain ».

> [!METHODE]
> Enveloppe expérimentale supérieure = max courante d'ordonnée après tri des abscisses : plus simple et plus rapide que ConcaveHull, qui ne se justifie que pour une enveloppe concave complète avec paramètre de rugosité k.

#### Compléments de cours — Partie III (SQL, Python, tris et enveloppes)

**SQL.** `SELECT ... FROM ... WHERE ...` ; agrégat `SUM(...)` ; sous-requête `WHERE idsite = (SELECT idsite FROM Site WHERE nom = '...')` ; jointure `JOIN ... ON` pour chaîner les tables (Operation → Forage → Site).

**Python (numpy/matplotlib).** `from numpy import *` fournit `sqrt`, `array` ; `import matplotlib.pyplot as plt` : `plt.figure()` crée une figure, `plt.plot(X, Y)` trace Y en fonction de X, `plt.show()` affiche. Pour mettre la profondeur en ordonnée, on trace `plt.plot(X, profondeur)`. Dérivation discrète : `v[i] = (y[i]-y[i-1])/(x[i]-x[i-1])`, avec conversion d'unités (cm → mm : ×10).

**Tri rapide et tri partiel.** Tri rapide (quicksort) : pivot, segmentation (les éléments < pivot à gauche), récursion ; pire cas $O(n^2)$, meilleur $O(n\log n)$. Tri partiel : si après segmentation le pivot est en position ≥ gauche + k, les k plus petits éléments sont à gauche, on ne trie pas la droite.

**Enveloppes d'un nuage de points.** ConcaveHull (Moreira et Yasmina-Santos, 2007) : à partir du point d'abscisse minimale, choisir parmi les k-plus proches voisins celui qui fait l'angle maximal avec l'arête précédente, rejeter ceux qui croisent le polygone, jusqu'à revenir au départ. Pour la seule **enveloppe supérieure expérimentale**, un tri par abscisse suivi du max courant d'ordonnée suffit ($O(n\log n)$).

## Bilan

**Méthodes à retenir** :

- **Statique (Partie I)** : isoler le bon système (machine entière → câble interne ; outil seul → F_sol = mg − 2Fw) ; PFS = TRS + TMS ; basculement = annulation d'une réaction d'appui, critère sur la verticale de G ($|r\cos\theta| < a$, $b\% = 100|r\cos\theta|/a$) ; barycentre pour les contrepoids ($n_{cp,\min} = 3$) ; répartition de pression : résultante = moyenne × surface, moment par intégration ($
\int y^2 dy = L^3/12$), hypothèse $C = A$, formule de $p_{max}$, cas triangulaire si $p_{min} < 0$ ; complémentarité basculement/pression ; diagramme d'états avec gardes (Q10–Q12).
- **Cinématique et dynamique (Partie II, Q13–Q19)** : roulement sans glissement au point de contact + composition des vitesses ($V = R_3\omega_3$, moufle à deux brins $R_{eq} = R_1/2$) ; PFD sur chaque masse, changement de variable autour de l'équilibre pour éliminer la pesanteur, système (2) ; Laplace à CI nulles, résolution 2×2 via le déterminant $D(p)$.
- **Asservissement (Partie II, Q20–Q30)** : TMD pour le moteur et TEC pour $J_{eq}$ ; les cinq équations hydrauliques donnent $H_1$ à $H_5$ ; retour unitaire $K_{ihm} = k_rR_{eq}/K_{gen}$ ; FTBO/FTBF ; type 0 (P) → erreur statique non nulle, type 1 (PI) → erreur nulle ; Bode du PI (cassure $1/T_i$, +3 dB réel, phase 90°→0°) ; réglage de $K_p$ par la marge de phase de 30° à la pulsation de coupure ; l'amortisseur agit sur la marge de phase, pas sur l'erreur statique.
- **Informatique (Partie III)** : SQL (SELECT/WHERE, sous-requête, JOIN, SUM) ; Python (dérivation discrète avec conversion d'unités, `plt.plot(X, profondeur)` pour la profondeur en ordonnée) ; tri rapide et tri partiel optimisé (Q36–Q37) ; quicksort complété (Q38) ; distance euclidienne (Q39) ; enveloppe concave vs enveloppe supérieure par balayage après tri (Q40–Q41).

**Pré-requis à revoir** : PFS/TRS/TMS et torseurs de contact surfacique ; barycentre ; cinématique du solide (composition des vitesses, roulement sans glissement) ; PFD et Laplace ; FTBO/FTBF, types, erreur statique, correcteurs P/PI et Bode ; bases SQL et syntaxe Python (listes, numpy, matplotlib) ; tri rapide et complexités.

**Questions classiques transposables à d'autres sujets** : Q2–Q3 (réactions d'appui et basculement), Q4 (barycentre et dimensionnement), Q6–Q9 (répartition de pression trapézoïdale), Q13–Q14 (moufle, rayon équivalent), Q16–Q19 (masse-ressort-amortisseur à deux masses, Laplace), Q24–Q27 (FTBO, types, correcteurs), Q28–Q29 (Bode et marge de phase), Q36–Q38 (tri rapide), Q41 (enveloppe par balayage).

**Grandeurs numériques de référence du sujet** (à vérifier dans vos calculs) : $a = 2{,}1$ m, $L = 5{,}4$ m, $l = 1$ m, $M = 186{,}5$ t, $m = 18$ t, $g = 9{,}8$ m/s² ; $F_{sol} = mg - 2F_w$ ; $n_{cp,\min} = 3$ (contrepoids de 8 t, $r \approx 0{,}949$ m, $b\% \approx 45{,}2\%$) ; $p_{sol}$ (gravier compact) = 400 kPa ; $R_{eq} = R_1/2$ ; $k_T = nk$, $\lambda_T = n\lambda$ ; $H_1 = K_s$, $H_2 = B/(V_0 p)$, $H_3 = H_4 = C_Y$, $H_5 = 1/(J_{eq}p + a)$ ; $K_{ihm} = k_rR_{eq}/K_{gen}$ ; $G_{BO} = K_0K_p$ puis $K_0K_p(1+1/(T_ip))$ ; $\omega_0 = 1/T_i = 0{,}1$ rad/s pour $T_i = 10$ s.

**Limites** : les questions appuyées sur des images non OCRisées (DR1, DR2, DR3, D4, annexe 5, figures 4–13) ont été traitées par la méthode et les réponses déductibles du texte ; les lectures graphiques (instant d'alarme Q11, valeur de $K_p$ Q29) sont à faire sur les documents réponse originaux ; voir la revue pour le détail.
