# CCINP MP — Sciences industrielles 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6d3976cd6e6c7b43335afcf3335c09e8abcb4ea1#diff-044442130e36fd3148fbdc63be8b471187b89ec2012d1a23c0c29359667d8431) |

## Présentation du sujet

Épreuve de Sciences industrielles du concours CCINP, filière MP, session 2023 (épreuve MP7SI, mutualisée avec E3A-Polytech, durée **4 h**, calculatrices **autorisées**). Le sujet s'intitule « Contrôle d'une machine de forage » : une foreuse réalise des pieux de fondation profonde (positionnement, forage, ferraillage, bétonnage) ; on étudie sa **stabilité** (Partie I), l'**asservissement en vitesse de sa table de forage** (Partie II) et l'**édition informatique d'un rapport de chantier** (Partie III).

**Découpage et notions mobilisées** — trois parties indépendantes, **41 questions** :

- **Partie I (Q1–Q12)** — exigences 1.1 (stabilité) et 1.2 (équilibrage statique initial, $b\% < 50\%$ dans la pire posture) : statique du solide (PFS/TRS/TMS, centre de gravité, barycentre), torseurs de répartitions surfaciques de pression (trapézoïdales puis triangulaires), lecture et complétion d'un diagramme d'états ;
- **Partie II (Q13–Q30)** — exigence 2.1.1 (erreur statique nulle, marges de phase 30° et de gain 40 dB) : cinématique du solide (roulement sans glissement, composition des vitesses), dynamique (PFD), transformée de Laplace et fonctions de transfert, modélisation hydraulique (servo-pompe, moteur hydraulique), asservissement (FTBO/FTBF, correcteurs P et PI, diagramme de Bode) ;
- **Partie III (Q31–Q41)** — informatique commune : SQL (tables Site/Forage/Operation), Python (numpy/matplotlib : dérivation discrète, tracés), algorithmique (tri rapide, k-plus proches voisins, enveloppe concave).

**Difficulté et gestion du temps** : 4 h pour 41 questions, soit environ 5–6 minutes par question en moyenne. Les questions rapides et sûres : Q1–Q5 (statique), Q15–Q16 (équilibres), Q21–Q22 (Laplace direct), Q25–Q27 (types et erreur statique), Q31–Q34 (SQL/Python simples), Q36–Q37 (cours sur le tri). Les questions à préparer au brouillon : Q10–Q11 (DR1/DR2, images), Q28–Q29 (Bode sur DR3). Pour chaque lecture graphique, indiquer les repères utilisés et donner une valeur approchée avec son unité.

## Partie I — Contrôle de la stabilité de la machine de forage

Cette partie enchaîne le **basculement statique** (I.1, Q1–Q4) et le **contrôle de la pression du sol** (I.2, Q5–Q9), puis une **étude séquentielle** (Q10–Q12). Rappels de cours : PFS (TRS + TMS) ; le basculement d'un solide sur un appui linéique a lieu quand la réaction de l'appui opposé s'annule ; centre de gravité $G$ défini par $M\overrightarrow{OG} = \sum m_i\overrightarrow{OG_i}$ ; pour une répartition surfacique, la résultante et le moment s'obtiennent par intégration de la densité de force.

### Q1
> [!INDICATION]
> Isoler la table de forage avec son outil : quelles sont les trois actions verticales en présence en quasi-statique ?

> [!INDICATION]
> Écrire la résultante nulle sur la verticale ; le poids de S3 fait intervenir m, le câble transmet 2Fw (deux brins).

#### Solution
On isole $S_3$ (table et outil). Le guidage vertical supposé parfait ne transmet pas d'effort selon $\vec z$. Actions verticales : poids $-mg\vec{z}$, câble $2F_w\vec{z}$, sol $F_{sol}\vec{z}$. PFS (résultante nulle) :

$$
\boxed{F_{sol} = mg - 2F_w}
$$

Mesurer $F_w$ dans le câble suffit donc à connaître l'effort de forage, sans capteur au sol.

> [!METHODE]
> Pour estimer un effort inconnu en bout d'outil, isoler l'ensemble table et outil : l'équilibre quasi-statique relie directement les efforts qui lui sont appliqués.

### Q2
> [!INDICATION]
> Isoler la machine entière Σ = {S1, S2, S3} : le câble devient interne. Quelles sont les actions extérieures (poids, sol sur l'outil, réactions des deux chenilles) et leurs points d'application ?

> [!INDICATION]
> PFS : une équation de résultante sur z, une équation de moment en O sur y (les x_G = r cos θ, x_F = R cos θ, x_I = −a, x_J = +a ; le moment sur y d'une force F_z appliquée en x_P vaut −x_P F_z).

> [!INDICATION]
> Deux équations, deux inconnues Fg et Fd : diviser l'équation de moment par $a$ avant de combiner les deux équations.

#### Solution
On isole la foreuse entière. Le câble est interne et les réactions en $I$ et $J$ s'appliquent aux abscisses $-a$ et $a$. La projection de la résultante sur $\vec{z}$ donne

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
La chenille gauche se décolle quand $F_g$ s'annule. Au-delà, la réaction calculée serait négative, ce que le contact ne permet pas. La limite de basculement à droite vérifie

$$
\boxed{(Mg - F_{sol})\,a + (R F_{sol} - M g r)\cos\theta = 0}
$$

Sans forage, $F_g=Mg(a-r\cos\theta)/(2a)$. Pour garder la chenille gauche en appui, il faut donc $r\cos\theta<a$. En imposant également $F_d>0$ pour l'autre sens de basculement, on obtient

$$
\boxed{|r\cos\theta| < a}
$$

**Interprétation.** Dans la projection transversale, la verticale de $G$ doit couper le sol entre les deux chenilles (segment $[-a,+a]$) ; $b\%$ est le rapport du moment de renversement $Mg\,|r\cos\theta|$ au moment maximal $Mg\,a$ :

$$
\boxed{b\% = 100\,\frac{|r\cos\theta|}{a}}
$$

### Q4
> [!INDICATION]
> Utiliser les abscisses des trois groupes de masses de la figure 5. Quelle est la contribution de chaque groupe au numérateur du barycentre ?

> [!INDICATION]
> À $\theta=0$, traduire l'exigence 1.2 par un encadrement de $r$. Quel est le plus petit entier admissible ?

#### Solution
Le centre de gravité de l'ensemble châssis et tourelle a une abscisse nulle. En tonnes et en mètres, la relation barycentrique donne

$$
(m_t+m_e+n_{cp}m_1)r = 4{,}4m_e-4{,}3n_{cp}m_1.
$$

$$
\boxed{r = \frac{214{,}72 - 34{,}4\,n_{cp}}{93{,}5 + 8\,n_{cp}} \text{ (m)}}
$$

À $\theta=0$, l'exigence $100\,|r|/a<50$ impose $-1{,}05<r<1{,}05$ en mètres. En multipliant par la masse totale, positive, on obtient

$$
\frac{116{,}545}{42{,}8} < n_{cp} < \frac{312{,}895}{26}.
$$

Les entiers admissibles vont de 3 à 12.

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
On additionne les forces verticales, puis on conserve leur moment en $O$ projeté sur $\vec y_2$. Avec la relation de Q1, on obtient

$$
\begin{aligned}
F_{eq} &= F_{sol}-Mg,\\
-eF_{eq} &= Mgr-RF_{sol}.
\end{aligned}
$$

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
> Attention au signe : x ∧ z = −y et y ∧ z = x ; $-a$ est l'abscisse du milieu de la chenille gauche. Quelle abscisse faut-il utiliser avant intégration ?

#### Solution
Le vecteur position du point courant est $\overrightarrow{OP}=x\vec x+y\vec y$. On calcule le moment par $\overrightarrow{OP}\wedge d\vec F$.

$$
\boxed{d\vec{F}_{0\to cg}(P) = \left(A\frac{y}{L} + B\right) dx\,dy\;\vec{z}}
$$

$$
\boxed{d\vec{M}_{O,0\to cg}(P) = \left(A\frac{y}{L}+B\right)(y\vec{x}-x\vec{y})\,dx\,dy}
$$

### Q7
> [!INDICATION]
> Intégrer sur la chenille : x sur la largeur l, y de −L/2 à +L/2. Utiliser ∫ y dy = 0 et ∫ y² dy = L³/12.

#### Solution
Le moment en $O$ dépend de $A$ et $B$ pour la chenille gauche. La mention de $B$ et $D$ en Q7 est une coquille de l'énoncé, car $D$ concerne la chenille droite.

L'intégration sur la largeur et sur la longueur utilise

$$
\begin{aligned}
\int_{-a-l/2}^{-a+l/2}(-x)\,dx &= al,\\
\int_{-L/2}^{L/2} y\,dy &= 0,\\
\int_{-L/2}^{L/2} y^2\,dy &= \frac{L^3}{12}.
\end{aligned}
$$

On obtient alors

$$
\boxed{\vec{F}_{0\to cg} = B L l\;\vec{z}}
$$

$$
\boxed{\vec{M}_{O,0\to cg} = \frac{A L^2 l}{12}\vec{x} + a B L l\;\vec{y}}
$$

> [!METHODE]
> Pour une répartition linéaire de pression : résultante = pression moyenne × surface ; les composantes du moment sont les intégrales sur la surface de $y\,p(y)$ et de $-x\,p(y)$. Les intégrales impaires de y s'annulent sur [−L/2, L/2].

### Q8
> [!INDICATION]
> Chaque scalaire du système (1) est une projection d'un théorème général appliqué à Σ soumis à F_eq et aux réactions du sol.

#### Solution
- $(D+B)Ll = -F_{eq}$ : **TRS** projeté sur $\vec{z}$ ;
- $(C+A)L^2l/12 = -F_{eq}e\sin\theta$ : **TMS en O** projeté sur $\vec{x}$ ;
- $(D-B)Lla = -F_{eq}e\cos\theta$ : **TMS en O** projeté sur $\vec{y}$.

### Q9
> [!INDICATION]
> Résoudre séparément les équations en $B+D$ et $D-B$, puis exploiter $C=A$.

> [!INDICATION]
> Comparer les pressions aux deux extrémités de chaque chenille. Que se passe-t-il si $\sin\theta$ change de signe ?

#### Solution
Posons $P_0=-F_{eq}/(2Ll)>0$. Le système (1) donne $D+B=2P_0$ et $D-B=2P_0 e\cos\theta/a$. Avec $C=A$, on en déduit

$$
\boxed{\begin{aligned}
A=C &= -\frac{6F_{eq}\,e\sin\theta}{L^2l},\\
B &= P_0\left(1-\frac{e\cos\theta}{a}\right),\\
D &= P_0\left(1+\frac{e\cos\theta}{a}\right).
\end{aligned}}
$$

Le maximum de chaque pression affine est atteint en l'une des extrémités $y=\pm L/2$. Pour $e\geq 0$ comme sur la figure 7, on trouve

$$
\begin{aligned}
p_{g,\max} &= B+\frac{|A|}{2}\\
&=P_0\left(1-\frac{e\cos\theta}{a}+\frac{6e|\sin\theta|}{L}\right),\\
p_{d,\max} &= D+\frac{|C|}{2}\\
&=P_0\left(1+\frac{e\cos\theta}{a}+\frac{6e|\sin\theta|}{L}\right).
\end{aligned}
$$

En retenant le plus grand des deux maxima, on obtient

$$
\boxed{p_{\max}=\frac{-F_{eq}}{2Ll}\left(1+\frac{e|\cos\theta|}{a}+\frac{6e|\sin\theta|}{L}\right)}.
$$

Si $e$ est une abscisse algébrique de signe quelconque, les deux termes du maximum global font intervenir $|e\cos\theta|$ et $|e\sin\theta|$.

### Q10
> [!INDICATION]
> Repérer les cinq flèches marquées de points de suspension. Les régions séparées par des pointillés fonctionnent en parallèle.

> [!INDICATION]
> Distinguer les deux causes d'alarme. Quelles conditions doivent être réunies pour quitter le mode de dégagement ?

#### Solution
Le DR1 fait fonctionner en parallèle l'acquisition, le contrôle des pressions et celui du basculement. Les cinq gardes à inscrire sur les flèches sont les suivantes.

- TRAPÈZES → TRIANGLE-TRAPÈZE $[p_{\min}<0]$.
- TRIANGLE-TRAPÈZE → TRAPÈZES $[p_{\min}\geq 0]$.
- PRESSIONS DU SOL → ALARME $[p_{\max}>p_{sol}]$.
- BASCULEMENT STATIQUE → ALARME $[b\%>90\,\%]$.
- DÉGAGEMENT → CONTRÔLE DE LA STABILITÉ $[\mathrm{FinDeg}=1\ \text{et}\ \mathrm{ARU}=0]$.

À $p_{\min}=0$, les deux calculs donnent la même pression maximale. On retient alors le modèle trapézoïdal.

### Q11
> [!INDICATION]
> Sur le DR2, repérer les changements de signe de $p_{\min}$ et en déduire les portions des deux courbes à surligner.

> [!INDICATION]
> Lire le seuil du gravier compact dans le tableau 1. Vérifier sur les deux graphes quelle condition d'alarme est atteinte en premier.

#### Solution
D'après les formules de la page 7, la pression maximale du modèle trapézoïdal moins celle du modèle triangle-trapèze vaut $p_{\min}$. Le choix de Q10 retient donc la plus grande des deux valeurs.

La courbe de $p_{\min}$ s'annule vers 40 s, 62 s et 86 s. On surligne donc sur le DR2 l'enveloppe supérieure des deux courbes de pression maximale.

- De 0 à 40 s puis de 62 à 86 s, on suit la courbe des trapèzes ($p_{\min}\geq 0$).
- De 40 à 62 s puis à partir de 86 s, on suit la courbe en pointillés du modèle triangle-trapèze ($p_{\min}<0$).

Pour le gravier compact, le seuil vaut $p_{sol}=400\,\mathrm{kPa}=4\times10^5\,\mathrm{Pa}$. La courbe en pointillés franchit ce seuil **vers 100 s**, pendant le positionnement. On marque l'alarme à cette abscisse. Le taux $b\%$ vaut alors environ $50\,\%$, bien en dessous de $90\,\%$. La suite du tracé est théorique puisque l'alarme arrête les mouvements.

> [!PIEGE]
> Ne pas confondre pmax et pmin, ni oublier que le seuil dépend du matériau : tableau 1, gravier compact → 400 kPa.

### Q12
> [!INDICATION]
> Deux risques de perte de stabilité : basculement (critère global de moment) et affaissement du sol (critère local de contrainte). Quels indicateurs mesurent chacun ?

#### Solution
L'affichage permanent de $b\%$ renseigne sur le risque de **basculement** global. La répartition de pression, visible sur demande, permet de comparer $p_{max}$ à la limite $p_{sol}$ réglée par l'opérateur et de détecter le risque d'**affaissement** local. Pour satisfaire l'exigence 1.1, l'alarme retentit et les mouvements sont bloqués si $p_{max} > p_{sol}$ ou $b\% > 90\,\%$. Une machine peut s'enfoncer sans basculer, ou basculer avant d'atteindre la pression admissible.

#### Compléments de cours — Partie I (statique et pression de contact)

**PFS et basculement.** Pour un solide soumis à des forces, TRS + TMS. Au basculement autour d'un appui, la réaction de l'autre appui s'annule ; sans effort de forage, la condition de stabilité s'écrit sur la position de la verticale du centre de gravité (polygone de sustentation).

**Torseur d'une répartition surfacique.** Pour une densité surfacique de force $d\vec{F} = p\,dS\,\vec{z}$, la résultante est $\left(\iint p\,dS\right)\vec z$ et le moment en $O$ est $\iint \overrightarrow{OP}\wedge d\vec{F}$.

Pour $p(y) = Ay/L + B$ sur un rectangle $L\times l$ centré en $y=0$, on a $\iint p\,dS = BLl$ et $\iint y p\,dS = AL^2l/12$.

**Pression trapézoïdale / triangulaire.** Pression max = moyenne + |écart|/2 ; si la pression minimale calculée devient négative (interdit physiquement), on passe en répartition triangulaire avec pression minimale nulle, ce qui rompt l'hypothèse C = A.

## Partie II — Contrôle de la vitesse de la table de forage

Cette partie couvre la **cinématique du câble et des poulies** (Q13–Q14), la **dynamique de l'amortisseur Kelly** (Q15–Q19), la **modélisation hydraulique** (Q20–Q22), puis l'**asservissement** (Q23–Q30). Rappels de cours : roulement sans glissement au point de contact (égalité des vitesses) et composition des vitesses $\vec{V}(P,A/C) = \vec{V}(P,A/B) + \vec{V}(P,B/C)$ ; PFD ; Laplace à conditions initiales nulles ; en retour unitaire, $H_{BF} = H_{BO}/(1+H_{BO})$. Pour une boucle fermée stable, l'erreur statique en échelon est nulle si la boucle ouverte est de classe au moins 1. On étudiera le diagramme de Bode du correcteur PI $K_p(1 + 1/(T_i p))$.

### Q13
> [!INDICATION]
> Écrire la composition des vitesses au point I comme celle donnée en J. Quels termes sont nuls (roulement sans glissement ; brin amarré au châssis) ?

> [!INDICATION]
> L'énoncé donne $\omega_3$ pour le mouvement de 3 par rapport à 4. Dans quel sens intervient ce mouvement dans la composition choisie ?

#### Solution
Le brin issu du point fixe $O$ est inextensible, donc sa vitesse en $I$ est nulle. Le roulement sans glissement impose alors $\vec V(I,3/0)=\vec 0$. La table est en translation et le centre $C$ est commun aux deux solides. Il vient

$$
\begin{aligned}
V\vec z &= \vec V(I,4/3)+\vec V(I,3/0)\\
&= \vec\Omega_{4/3}\wedge\overrightarrow{CI}\\
&= (-\omega_3\vec y)\wedge(R_3\vec x)\\
&= R_3\omega_3\vec z.
\end{aligned}
$$

$$
\boxed{V = R_3\omega_3}
$$

> [!METHODE]
> Poulie roulant sans glisser sur un brin fixe = roue roulant sur un rail : le point matériel de la poulie qui coïncide avec le contact est instantanément au repos, d'où $|V(C)|=R|\omega|$.

### Q14
> [!INDICATION]
> Combiner V = R₃ω₃ (Q13) et V = −R₃ω₃ + R₁ω₁ (donné en J). Exprimer V en fonction de ω₁ = ωw seulement.

#### Solution
On ajoute les relations en $I$ et en $J$ pour éliminer $\omega_3$. Comme $\omega_w=\omega_1$, on trouve

$$
\begin{aligned}
2V &= R_1\omega_1,\\
R_{eq} &= \frac{V}{\omega_w}=\frac{R_1}{2}.
\end{aligned}
$$

Le mécanisme équivaut à un tambour de rayon $R_1/2$ : c'est un moufle à deux brins.

### Q15
> [!INDICATION]
> Les $n$ suspensions subissent-elles le même déplacement relatif ou le même effort ?

#### Solution
Les suspensions en parallèle subissent le même allongement et la même vitesse relative. Leurs forces s'ajoutent, d'où

$$
\boxed{\begin{aligned}
k_T &= n\,k,\\
\lambda_T &= n\,\lambda.
\end{aligned}}
$$

### Q16
> [!INDICATION]
> Premier bilan : isoler l'ensemble 5 seul suspendu (Fsol = 0) ; deuxième : isoler {4+5} (suspensions internes). Écrire la résultante nulle sur z dans chaque cas, à l'équilibre (Δz = Δze).

#### Solution
À l'équilibre, l'amortisseur n'exerce aucun effort. Sur 5, l'action des ressorts est opposée à celle qu'ils exercent sur 4. La projection du bilan sur $\vec z$ donne $-k_T(\Delta z_0-\Delta z_e)-M_Kg=0$, soit

$$
\boxed{k_T(\Delta z_0 - \Delta z_e) = -M_K g}
$$

Pour l'ensemble $\{4,5\}$, les actions de suspension sont internes. La traction du câble équilibre les deux poids, donc

$$
\boxed{2F_{we} = (M_T + M_K)g}
$$

### Q17
> [!INDICATION]
> Isoler la table 4 et appliquer le PFD selon z : lister câble (2Fwe + δFw), poids, ressort, amortisseur.

#### Solution
Sur la table 4, le guidage parfait ne transmet pas d'effort vertical. On projette le théorème de la résultante dynamique sur $\vec z$ en gardant les actions du câble, de la pesanteur et des suspensions. La variation $\delta F_w$ porte déjà sur la traction totale.

$$
\boxed{M_T\ddot{z}_4 = 2F_{we} + \delta F_w - M_T g + k_T(\Delta z_0 - z_4 + z_5) - \lambda_T(\dot{z}_4 - \dot{z}_5)}
$$

### Q18
> [!INDICATION]
> Substituer z₄ = ẑ₄ + Δze/2 et z₅ = ẑ₅ − Δze/2 dans l'équation de Q17 (et dans celle de l'ensemble 5), puis éliminer les constantes avec les deux équations d'équilibre de Q16.

> [!INDICATION]
> Regrouper les termes en ẑ₄, ż₄ d'un côté, ẑ₅, ż₅ de l'autre : on doit retrouver exactement la structure du système (2).

#### Solution
Les translations sont constantes, donc les vitesses et les accélérations restent inchangées. On a $\Delta z=\Delta z_e+\hat z_4-\hat z_5$. En reportant dans l'équation de Q17 et dans celle de 5, on trouve pour les termes constants, respectivement,

$$
\begin{aligned}
2F_{we}-M_Tg+k_T(\Delta z_0-\Delta z_e)&=M_Kg-M_Kg=0,\\
-M_Kg-k_T(\Delta z_0-\Delta z_e)&=-M_Kg+M_Kg=0
\end{aligned}
$$

d'après Q16. En regroupant les termes relatifs à chaque masse, il reste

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
> Transformer les deux équations en utilisant $\mathcal L[\dot z_4]=p\hat Z_4$. Repérer sur l'annexe 5 les signaux qui entrent dans le bloc « Amortisseur » et celui qui en sort.

> [!INDICATION]
> Isoler $\hat Z_5$ dans la seconde équation. Dans la première, séparer la contribution directe de la vitesse de celle qui passe par la barre.

#### Solution
En Laplace (conditions initiales nulles), avec $V(p) = \mathcal{L}[\dot{z}_4(t)] = p\hat Z_4(p)$ et $\Delta F_w(p)=\mathcal{L}[\delta F_w(t)]$, on obtient

$$
(M_T p^2 + \lambda_T p + k_T)\hat Z_4 - (\lambda_T p + k_T)\hat Z_5 = \Delta F_w(p)
$$

$$
(M_K p^2 + \lambda_T p + k_T)\hat Z_5 - (\lambda_T p + k_T)\hat Z_4 = F_{sol}(p)
$$

Posons $S(p)=\lambda_Tp+k_T$. En remplaçant $\hat Z_4$ par $V/p$, on trouve successivement

$$
\begin{aligned}
\hat Z_5 &= \frac{F_{sol}+(S/p)V}{M_Kp^2+S},\\
\Delta F_w &= \frac{M_Tp^2+S}{p}V-S\hat Z_5.
\end{aligned}
$$

Sur l'annexe 5, le premier sommateur ajoute $H_6 V$ à $F_{sol}$. Le second soustrait la sortie de $H_7$ à celle de $H_8$, ce qui donne

$$
\Delta F_w=H_8V-H_7(F_{sol}+H_6V).
$$

Par identification,

$$
\boxed{\begin{aligned}
H_6(p) &= \frac{\lambda_T p+k_T}{p},\\
H_7(p) &= \frac{\lambda_T p+k_T}{M_Kp^2+\lambda_Tp+k_T},\\
H_8(p) &= \frac{M_Tp^2+\lambda_Tp+k_T}{p}.
\end{aligned}}
$$

> [!METHODE]
> Vérifier les unités des signaux aux sommateurs. Les blocs $H_6$ et $H_8$ transforment une vitesse en force. Le bloc $H_7$ relie deux forces et est donc sans dimension.

### Q20
> [!INDICATION]
> Les poulies et le rotor tournent autour d'axes distincts. Quel bilan scalaire permet de ramener toutes les puissances à la vitesse du moteur ?

> [!INDICATION]
> Repérer les solides dont le centre se déplace et les masses déjà prises en compte dans le bloc « Amortisseur ».

#### Solution
On applique le **théorème de l'énergie cinétique** dans le référentiel du châssis, supposé galiléen, à la chaîne d'entraînement du rotor aux poulies (réducteur, tambour et câble compris). Les actions de la table 4 et de l'ensemble 5 sont prises en compte dans le couple résistant $C_r$ via $\Delta F_w$ (annexe 5).

On additionne les énergies cinétiques des solides isolés, en incluant la translation des centres des poulies mobiles 3 et 3′ en plus des rotations. Les rapports de transmission et le roulement sans glissement permettent d'exprimer toutes les vitesses en fonction de $\omega_m$. On identifie alors $J_{eq}$ par

$$
E_c=\frac12 J_{eq}\omega_m^2.
$$

Le bilan de puissance s'écrit $\mathrm dE_c/\mathrm dt=(C_m-C_r-a\omega_m)\omega_m$, ce qui conduit à (v).

> [!PIEGE]
> Les masses $M_T$ et $M_K$ interviennent déjà dans la relation entre $V$ et $\Delta F_w$. Les inclure une seconde fois dans $J_{eq}$ compterait deux fois leur inertie.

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
\boxed{\begin{aligned}
H_1 &= K_s,\\
H_2 &= \frac{B}{V_0 p},\\
H_3 &= C_Y,\\
H_4 &= C_Y,\\
H_5 &= \frac{1}{J_{eq}p + a}.
\end{aligned}}
$$

### Q23
> [!INDICATION]
> Suivre la flèche issue de $V$ jusqu'au comparateur. Quelle poulie entraîne la génératrice ?

> [!INDICATION]
> Lorsque $V=V_c$, les deux tensions à l'entrée du comparateur doivent être égales.

#### Solution
Le gain $K_{ihm}$ convertit la consigne de vitesse en une tension comparable à la tension de retour. La génératrice mesure la vitesse de la poulie 2. D'après l'annexe 5,

$$
\varepsilon_v=K_{ihm}V_c-K_{gen}\frac{2}{R_2}V.
$$

Pour que cet écart s'annule lorsque $V=V_c$, il faut

$$
\boxed{K_{ihm}=\frac{2K_{gen}}{R_2}}.
$$

### Q24
> [!INDICATION]
> Repérer le retour de débit $Q_m$ sur la figure 11. Quels blocs sont parcourus dans cette boucle interne ?

> [!INDICATION]
> Écrire la vitesse du moteur en fonction du débit net, puis remplacer $Q_m$ par son expression en fonction de $\Omega_m$.

#### Solution
En poursuite, la figure 11 ne comporte pas de perturbation de couple ($C_r=0$). Avec $Q_m=H_4\Omega_m$, on a

$$
\Omega_m=H_5H_3H_2(H_1U_s-H_4\Omega_m).
$$

En regroupant les termes en $\Omega_m$, on obtient

$$
\boxed{H(p) = \frac{\Omega_m(p)}{U_s(p)} = \frac{H_1 H_2 H_3 H_5}{1 + H_2 H_3 H_4 H_5}}
$$

### Q25
> [!INDICATION]
> Suivre la chaîne directe de $\varepsilon$ à $V$ sur la figure 12. Combien de blocs faut-il multiplier ?

#### Solution
Sur la figure 12, notons $P_h(p)$ le dernier bloc de la chaîne directe,

$$
P_h(p)=\frac{K_h}{1+\dfrac{2z_h}{\omega_h}p+\dfrac{p^2}{\omega_h^2}}.
$$

Avec $C(p)=K_p$, le produit des trois blocs donne

$$
\boxed{G_{BO}(p)=\frac{V(p)}{\varepsilon(p)}=K_0 K_p P_h(p)}.
$$

### Q26
> [!INDICATION]
> Avec C(p) = Kp, quel est le type de la BO ? Pour un échelon de consigne, l'erreur statique d'un système de type 0 vaut Vc/(1 + gain statique de la BO).

#### Solution
**Non.** La boucle ouverte est de type 0, de gain statique $K_0 K_p K_h$. Pour un échelon d'amplitude $V_{c0}$ non nulle, le retour unitaire donne

$$
\varepsilon(p)=\frac{V_{c0}}{p\left(1+G_{BO}(p)\right)}.
$$

Si la boucle fermée est stable, le théorème de la valeur finale donne

$$
\boxed{\varepsilon_\infty=\frac{V_{c0}}{1+K_0K_pK_h}\ne 0}.
$$

L'exigence de précision 2.1.1 n'est donc pas satisfaite pour un gain proportionnel fini.

> [!METHODE]
> En retour unitaire, vérifier la stabilité en boucle fermée avant de relier la précision à la classe de la boucle ouverte.

### Q27
> [!INDICATION]
> Le PI apporte un facteur 1/p : quel est le nouveau type de la BO ? Conclure pour un échelon (si stabilité).

#### Solution
Le correcteur PI apporte un intégrateur. On a maintenant

$$
G_{BO}(p)=K_0K_p\frac{1+T_i p}{T_i p}P_h(p).
$$

Comme $P_h(0)=K_h$ est non nul, le gain en boucle ouverte tend vers l'infini à basse fréquence. Pour le même échelon, si la boucle fermée est stable, Q26 donne

$$
\boxed{\varepsilon_\infty=\lim_{p\to 0}\frac{V_{c0}}{1+G_{BO}(p)}=0}.
$$

**Oui**, l'exigence de précision est alors satisfaite.

### Q28
> [!INDICATION]
> Écrire le PI sous forme d'un quotient. Séparer les contributions du numérateur et du dénominateur au gain en décibels et à la phase.

> [!INDICATION]
> Comparer les comportements de part et d'autre de $1/T_i$. Calculer le module et l'argument à la cassure, puis une décennie avant et après.

#### Solution
Avec $K_p = 1$ et $T_i = 10$ s, on a $C(p) = (1 + 10p)/(10p)$. La pulsation de cassure est $\omega_0 = 1/T_i = 0{,}1\,\mathrm{rad/s}$.

**Gain.** Le module vaut $|C(j\omega)|=\sqrt{1+(10\omega)^2}/(10\omega)$. La courbe réelle a donc pour ordonnée, en décibels,

$$
G_C(\omega)=10\log_{10}\left(1+\frac{1}{(10\omega)^2}\right).
$$

Sur le DR3, tracer la droite de pente **$-20$ dB/décade** passant par $20$ dB à $0{,}01\,\mathrm{rad/s}$ et $0$ dB à la cassure. La prolonger à droite de la cassure par l'horizontale à $0$ dB. La courbe réelle reste au-dessus des asymptotes et passe par $+3{,}01$ dB à la cassure.

**Phase.** Le dénominateur a pour argument $90^\circ$. La phase réelle du PI est donc

$$
\boxed{\varphi_C(\omega)=\arctan(10\omega)-90^\circ}.
$$

Tracer les paliers asymptotiques à $-90^\circ$ avant la cassure et à $0^\circ$ après. Relier progressivement les points suivants pour les courbes réelles.

$$
\begin{array}{c|r|r}
\omega\ (\mathrm{rad/s}) & G_C\ (\mathrm{dB}) & \varphi_C \\ \hline
0{,}01 & 20{,}04 & -84{,}3^\circ \\
0{,}1 & 3{,}01 & -45^\circ \\
1 & 0{,}043 & -5{,}7^\circ \\
10 & 0{,}0004 & -0{,}57^\circ
\end{array}
$$

> [!PIEGE]
> La courbe déjà tracée sur le DR3 représente toute la boucle ouverte. Pour Q28, tracer le correcteur seul. Pour Q29, revenir à la courbe fournie.

### Q29
> [!INDICATION]
> Changer Kp translate verticalement la courbe de gain de la BO de 20 log10(Kp/Kp0), sans toucher à la phase. La marge de phase se lit à la pulsation de coupure à 0 dB.

> [!INDICATION]
> Quelle phase faut-il lire pour obtenir une marge de $30^\circ$ ? Reporter la pulsation correspondante sur la courbe de gain, puis calculer la translation nécessaire.

> [!INDICATION]
> Attention au sens de la variation : augmenter Kp remonte la courbe de gain, donc augmente ωc, là où la phase est plus faible — pour gagner de la marge de phase, on diminue généralement Kp.

#### Solution
À la coupure à 0 dB, on veut une phase au moins égale à $-180^\circ+30^\circ=-150^\circ$. On trace l'horizontale de phase $-150^\circ$, puis la verticale passant par son intersection avec la courbe du DR3.

Pour $K_p>0$, la phase ne change pas. La translation du gain vaut $20\log_{10}(K_p/K_{p0})$ en décibels. Pour amener à 0 dB le gain lu sur la verticale, il faut donc

$$
K_{p,\mathrm{lim}}=K_{p0}\,10^{-G_{dB}(\omega_{150})/20}.
$$

Pour $K_{p0}=1$, le DR3 donne $\omega_{150}\simeq 2{,}9\,\mathrm{rad/s}$ et $G_{dB}(\omega_{150})\simeq +11\,\mathrm{dB}$. La translation limite est donc de $-11$ dB, soit $K_{p,\mathrm{lim}}\simeq 10^{-11/20}\simeq 0{,}28$.

Pour tenir compte de la précision graphique, on inscrit **$K_p=0{,}25$** sur le DR3 en conservant $T_i=10$ s. La baisse de $12{,}04$ dB place le passage à 0 dB vers $2{,}76\,\mathrm{rad/s}$. On y lit une phase d'environ $-147^\circ$, soit une **marge de phase de $33^\circ$**.

### Q30
> [!INDICATION]
> L'amortisseur ajoute un mode propre (couplage souple) : sur quelles grandeurs fréquentielles agit-il (phase, résonance) ? Change-t-il le gain statique ou le type de la BO ?

#### Solution
L'amortisseur modifie la résonance, la pulsation de coupure et les marges de stabilité. Il peut ainsi influer sur le dépassement et la rapidité. Sur le D4, la coupure passe d'environ $2{,}6\,\mathrm{rad/s}$ en trait plein à $0{,}13\,\mathrm{rad/s}$ en pointillés, ce qui indique une réponse plus lente.

On vérifie l'exigence 2.1.1 sur les **courbes en pointillés** du D4.

- **Marge de phase.** À la coupure à 0 dB, la phase vaut environ $-80^\circ$. La marge est donc de $180^\circ-80^\circ\simeq100^\circ$, supérieure à $30^\circ$.
- **Marge de gain.** Vers $20\,\mathrm{rad/s}$, le gain atteint déjà $-40$ dB alors que la phase est encore voisine de $-160^\circ$. Elle n'a pas atteint $-180^\circ$ et le gain continue de décroître. La marge de gain est donc au moins de $40$ dB à la lecture du D4.
- **Précision.** En poursuite ($F_{sol}=0$), Q19 donne, avec $S=\lambda_Tp+k_T$,

$$
\frac{\Delta F_w}{V}=H_8-H_7H_6
=p\left(M_T+\frac{M_K S}{M_Kp^2+S}\right).
$$

Ce terme tend vers zéro lorsque $p$ tend vers zéro. La charge supplémentaire ne supprime donc pas l'intégrateur du PI. La boucle fermée étant stable, l'erreur statique pour un échelon de vitesse reste nulle.

**Le réglage représenté sur le D4 satisfait donc les trois critères en présence de l'amortisseur.**

Le D4 est à lire comme fourni. À $0{,}1\,\mathrm{rad/s}$, la phase sans amortisseur y est proche de $-80^\circ$, contre environ $-46^\circ$ sur le DR3. Une modification de $K_p$ seule ne peut expliquer cet écart. On ne peut donc pas identifier avec certitude le réglage du D4 à celui de Q29.

#### Compléments de cours — Partie II (cinématique, dynamique, asservissement)

**Roulement sans glissement et composition des vitesses.** Au point de contact, $\vec{V}(P,\text{câble}/\text{poulie}) = \vec{0}$ ; on écrit $\vec{V}(P,4/0) = \vec{V}(P,4/3) + \vec{V}(P,3/\text{câble}) + \vec{V}(P,\text{câble}/0)$. Un moufle à deux brins donne $V = R_1\omega_1/2$ (rayon équivalent $R_1/2$).

**PFD et changement de variable.** Pour un système masse-ressort-amortisseur à deux masses couplées, écrire le PFD de chaque masse, puis se placer autour de l'équilibre (translation des positions) pour éliminer la pesanteur.

**Laplace et fonctions de transfert.** À conditions initiales nulles, dériver revient à multiplier par $p$. Pour identifier des blocs, suivre les flèches et les signes des sommateurs. Pour réduire une boucle interne à retour négatif, diviser la chaîne directe par un plus le produit des blocs de cette boucle.

**Asservissement.** En retour unitaire, $H_{BF} = H_{BO}/(1+H_{BO})$. Le nombre d'intégrateurs de la boucle ouverte détermine sa classe. En boucle fermée stable, l'erreur statique en échelon est nulle à partir de la classe 1.

Le PI $C(p)=K_p(1+1/(T_i p))$ a une cassure à $1/T_i$. Sa pente asymptotique passe de $-20$ à $0$ dB/décade et sa phase croît de $-90^\circ$ à $0^\circ$.

La marge de phase se lit à la pulsation de coupure à 0 dB. Modifier $K_p$ translate la courbe de gain verticalement.

## Partie III — Édition d'un rapport de chantier (Informatique Commune)

Cette partie est de l'**informatique commune** : SQL sur la base (Site, Forage, Operation) puis Python (numpy/matplotlib) pour les tracés, et l'algorithme ConcaveHull (annexe 4). Rappels : SQL (SELECT/WHERE, sous-requête, JOIN, SUM) ; Python (`for`, listes, `plt.figure()`, `plt.plot(X, Y)`) ; tri rapide complet (pivot, segmentation, récursion) ; complexité $O(n^2)$ au pire, $O(n\log n)$ au mieux.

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
> Quantité totale de béton du chantier : SUM(quantitebeton) sur la table Forage, en filtrant par l’attribut idsite du chantier « Heilbronn » (sous-requête sur Site).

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
JOIN Forage f ON op.pieunumero = f.pieunumero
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
> Quel tri classique repose sur le placement définitif d'un pivot ?

> [!INDICATION]
> Pour la version de l'annexe, chercher un rang du premier pivot qui évite de trier un grand segment lorsque $k$ est fixé.

#### Solution
Il s'agit du **tri rapide**. La segmentation d'un tableau de taille $n$ coûte $\Theta(n)$. Pour le tri complet, des segments équilibrés donnent $\Theta(\log n)$ niveaux de coût total linéaire par niveau, soit **$\Theta(n\log n)$ au mieux**. Des pivots toujours extrêmes donnent un coût proportionnel à $n+(n-1)+\cdots+2$, soit **$\Theta(n^2)$ au pire**.

Pour la fonction `Tri` de l'annexe 4, **à $k$ fixé**, le meilleur cas est **$\Theta(n)$**. Si le premier pivot a exactement $k$ éléments à gauche, l'appel de droite est évité et il ne reste que $k$ éléments à traiter après le premier parcours. Le pire cas reste quadratique, par exemple pour une liste strictement croissante avec le premier élément comme pivot et $k\geq1$.

### Q37
> [!INDICATION]
> Après Segmentation, que contient le segment gauche (indices gauche..rang−1) ? Si rang ≥ gauche + k, où se trouvent forcément les k plus petits éléments ?

#### Solution
Si le test est faux, le segment gauche contient $\text{rang}-\text{gauche}\geq k$ éléments strictement inférieurs au pivot (partition de Q38). Les éléments de droite sont tous supérieurs ou égaux au pivot. Les $k$ plus petites distances du segment sont donc à gauche et le test `if rang < gauche + k` évite l'appel inutile sur la partie droite.

> [!METHODE]
> Le test évite certains appels inutiles. Il pourrait être encore plus restrictif. Si $\text{rang}=\text{gauche}+k-1$, les $k$ premiers éléments incluent déjà le pivot et le code explore quand même la droite.

### Q38
> [!INDICATION]
> Dans la boucle, quelle zone contient déjà les éléments strictement inférieurs au pivot ? Comment l'agrandir sans déplacer le pivot avant l'échange final ?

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

Après chaque itération, `L[gauche+1:rang+1]` contient les éléments déjà examinés strictement inférieurs au pivot. L'échange final place celui-ci entre les deux segments. La comparaison stricte permet d'examiner le pivot lui-même au premier tour sans déplacer `rang`.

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
> Vérifier le sens des axes sur la figure 13 avant de former les couples de coordonnées.

> [!INDICATION]
> Un tracé reliant les sommets successifs ferme-t-il toujours le polygone ?

#### Solution
La figure 13 porte la vitesse de rotation $N$ en abscisse et le couple $C$ en ordonnée. Si nécessaire, on répète le premier sommet pour fermer le polygone.

```python
Points = [(N[i], C[i]) for i in range(len(N))]
Hull = ConcaveHull(Points)
if Hull and Hull[-1] != Hull[0]:
    Hull = Hull + [Hull[0]]

plt.figure()
plt.plot(N, C, '.')
plt.plot([p[0] for p in Hull], [p[1] for p in Hull])
plt.show()
```

### Q41
> [!INDICATION]
> On ne cherche que la partie supérieure de l'enveloppe expérimentale. Que suffit-il de faire des points pour obtenir cette enveloppe supérieure, sans k-plus proches voisins ni tri angulaire ?

#### Solution
On peut **approcher le bord supérieur par des maxima locaux**. Trier les mesures par vitesse de rotation $N$ croissante, puis regrouper les vitesses dans des intervalles étroits de même largeur. Dans chaque intervalle non vide, retenir le point mesuré de couple $C$ maximal. Relier ces points par ordre de vitesse croissante.

Le maximum est recalculé dans chaque intervalle, ce qui permet de conserver les décroissances et les creux de la figure 13. Des intervalles trop larges effacent ces détails, tandis que des intervalles trop fins laissent apparaître le bruit. Le tri coûte $O(n\log n)$ et le parcours qui suit est linéaire.

> [!METHODE]
> Si les vitesses sont déjà discrétisées et souvent répétées, on peut retenir le maximum pour chaque valeur distincte de $N$. Pour des vitesses presque toutes différentes, il faut les regrouper pour éviter de reproduire tout le nuage.

#### Compléments de cours — Partie III (SQL, Python, tris et enveloppes)

**SQL.** `SELECT ... FROM ... WHERE ...` ; agrégat `SUM(...)` ; sous-requête `WHERE idsite = (SELECT idsite FROM Site WHERE nom = '...')` ; jointure `JOIN ... ON` pour chaîner les tables (Operation → Forage → Site).

**Python (numpy/matplotlib).** `from numpy import *` fournit `sqrt`, `array` ; `import matplotlib.pyplot as plt` : `plt.figure()` crée une figure, `plt.plot(X, Y)` trace Y en fonction de X, `plt.show()` affiche. Pour mettre la profondeur en ordonnée, on trace `plt.plot(X, profondeur)`. Dérivation discrète : `v[i] = (y[i]-y[i-1])/(x[i]-x[i-1])`, avec conversion d'unités (cm → mm : ×10).

**Tri rapide et tri partiel.** Tri rapide complet (quicksort) : pivot, segmentation (les éléments < pivot à gauche), récursion ; pire cas $O(n^2)$, meilleur $O(n\log n)$. Le tri partiel de l'annexe peut être linéaire au mieux pour $k$ fixé. Si le rang du pivot est au moins égal à $\text{gauche}+k$, les $k$ plus petits éléments sont à gauche et on ne trie pas la droite.

**Enveloppes d'un nuage de points.** ConcaveHull (Moreira et Yasmina-Santos, 2007) : à partir du point d'abscisse minimale, choisir parmi les k-plus proches voisins celui qui fait l'angle maximal avec l'arête précédente, rejeter ceux qui croisent le polygone, jusqu'à revenir au départ. Pour la seule **enveloppe supérieure expérimentale**, on peut trier par abscisse puis chercher le maximum d'ordonnée dans chaque classe de vitesses ($O(n\log n)$).

## Bilan

**Méthodes à retenir** :

- **Statique (Partie I)** : isoler le bon système (machine entière → câble interne ; table et outil → $F_{sol}=mg-2F_w$) ; PFS = TRS + TMS ; basculement = annulation d'une réaction d'appui, critère sur la verticale de G ($|r\cos\theta| < a$, $b\% = 100|r\cos\theta|/a$) ; barycentre pour les contrepoids ($n_{cp,\min} = 3$).
- **Répartition de pression (Partie I)**. Résultante = moyenne × surface, moment par intégration ($\int_{-L/2}^{L/2} y^2\,dy = L^3/12$), hypothèse $C = A$, formule de $p_{max}$, cas triangulaire si $p_{min} < 0$ ; complémentarité basculement/pression ; diagramme d'états avec gardes (Q10–Q12).
- **Cinématique et dynamique (Partie II, Q13–Q19)** : roulement sans glissement au point de contact + composition des vitesses ($V = R_3\omega_3$, moufle à deux brins $R_{eq} = R_1/2$) ; PFD sur chaque masse, changement de variable autour de l'équilibre pour éliminer la pesanteur, système (2) ; Laplace à CI nulles, identification des blocs de l'annexe 5 à partir de la relation donnant $\Delta F_w$.
- **Asservissement (Partie II, Q20–Q30)** : théorème de l'énergie cinétique et inertie équivalente $J_{eq}$ ; les cinq équations hydrauliques donnent $H_1$ à $H_5$ ; adaptation de la consigne par $K_{ihm}=2K_{gen}/R_2$ ; FTBO/FTBF ; type 0 (P) → erreur statique non nulle, type 1 (PI) → erreur nulle ; Bode du PI (cassure $1/T_i$, +3 dB réel, phase de −90° à 0°) ; réglage de $K_p$ par la marge de phase de 30° à la pulsation de coupure ; l'amortisseur agit sur la marge de phase, pas sur l'erreur statique.
- **Informatique (Partie III)** : SQL (SELECT/WHERE, sous-requête, JOIN, SUM) ; Python (dérivation discrète avec conversion d'unités, `plt.plot(X, profondeur)` pour la profondeur en ordonnée) ; tri rapide et tri partiel optimisé (Q36–Q37) ; quicksort complété (Q38) ; distance euclidienne (Q39) ; enveloppe concave vs enveloppe supérieure par balayage après tri (Q40–Q41).

**Pré-requis à revoir** : PFS/TRS/TMS et torseurs de contact surfacique ; barycentre ; cinématique du solide (composition des vitesses, roulement sans glissement) ; PFD et Laplace ; FTBO/FTBF, types, erreur statique, correcteurs P/PI et Bode ; bases SQL et syntaxe Python (listes, numpy, matplotlib) ; tri rapide et complexités.

**Questions classiques transposables à d'autres sujets** : Q2–Q3 (réactions d'appui et basculement), Q4 (barycentre et dimensionnement), Q6–Q9 (répartition de pression trapézoïdale), Q13–Q14 (moufle, rayon équivalent), Q16–Q19 (masse-ressort-amortisseur à deux masses, Laplace), Q24–Q27 (FTBO, types, correcteurs), Q28–Q29 (Bode et marge de phase), Q36–Q38 (tri rapide), Q41 (enveloppe par balayage).

**Grandeurs de référence du sujet** (à vérifier dans vos calculs)

- $a = 2{,}1$ m, $L = 5{,}4$ m, $l = 1$ m, $M = 186{,}5$ t, $m = 18$ t, $g = 9{,}8$ m/s².
- $F_{sol} = mg - 2F_w$ ; $n_{cp,\min} = 3$ (contrepoids de 8 t, $r \approx 0{,}949$ m, $b\% \approx 45{,}2\%$) ; $p_{sol}$ (gravier compact) = 400 kPa.
- $R_{eq} = R_1/2$ ; $k_T = nk$, $\lambda_T = n\lambda$.
- $H_1 = K_s$, $H_2 = B/(V_0 p)$, $H_3 = H_4 = C_Y$, $H_5 = 1/(J_{eq}p + a)$.
- $K_{ihm}=2K_{gen}/R_2$ ; $G_{BO}=K_0 K_p P_h(p)$ puis $K_0 K_p(1+1/(T_i p))P_h(p)$ ; $\omega_0 = 1/T_i = 0{,}1$ rad/s pour $T_i = 10$ s.
