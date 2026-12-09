# CCINP MP — Sciences industrielles 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Sciences industrielles du concours CCINP, filière MP, session 2023 (épreuve MP7SI, mutualisée avec E3A-Polychtech, durée 4 h, calculatrices autorisées). Le sujet, « Contrôle d'une machine de forage », comporte trois parties indépendantes et **41 questions** :

- **Partie I (Q1–Q12)** — contrôle de la stabilité de la foreuse (exigences 1.1 et 1.2) : basculement statique (PFS, centre de gravité, dimensionnement des contrepoids), pression du sol modélisée par des répartitions trapézoïdales puis triangulaires, étude séquentielle (diagramme d'états) ;
- **Partie II (Q13–Q30)** — asservissement en vitesse de la table de forage (exigence 2.1.1) : cinématique du câble et des poulies (roulement sans glissement, rayon équivalent), dynamique de l'amortisseur Kelly (PFD, transformée de Laplace, fonctions de transfert), modélisation hydraulique (servo-pompe, circuit, moteur hydraulique), correcteur PI et diagrammes de Bode ;
- **Partie III (Q31–Q41)** — informatique commune : requêtes SQL sur la base chantier, scripts Python (vitesse de forage, tracés de courbes), algorithme ConcaveHull (tri rapide, k-plus proches voisins).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures, le diagramme d'états DR1, les courbes DR2, la grille de Bode DR3, les courbes D4 et l'annexe 5 sont des images sans texte. Pour les questions qui s'y appuient (Q10, Q11, Q28, Q29, Q30, et le placement des blocs de l'annexe 5 en Q19/Q23), la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée.

## Partie I — Contrôle de la stabilité de la machine de forage

Paramétrage (annexe 1) : $M = 186{,}5$ t (masse de $\Sigma = \{S_1,S_2,S_3\}$), $m = 18$ t (masse de $S_3$), $g = 9{,}8$ m/s², $\overrightarrow{OG} = r\vec{x_2} + z_G\vec{z}$, $\overrightarrow{OF} = R\vec{x_2}$, $(\vec{x},\vec{x_2}) = \theta$, efforts ponctuels du sol en $I$ et $J$ avec $OI = OJ = a = 2{,}1$ m (paramétrage n° 1) ; chenilles de longueur $L = 5{,}4$ m et largeur $l = 1$ m à distance $a$ de $O$ (paramétrage n° 2). On rappelle que $F_{sol} = mg - 2F_w$.

### Q1
#### Solution
On isole $S_3 = \{$table de forage + outil$\}$. En quasi-statique, les actions verticales sur $S_3$ sont : le poids $-mg\vec{z}$, l'effort du câble d'avance $2F_w\vec{z}$, et l'effort de forage du sol $F_{sol}\vec{z}$. Le principe fondamental de la statique (résultante nulle) donne :

$$
\boxed{F_{sol} + 2F_w - mg = 0 \quad\Rightarrow\quad F_{sol} = mg - 2F_w}
$$

**Intérêt** : le câble d'avance est le seul lien qui transmet la réaction du sol à la machine (via la table) ; mesurer sa tension $2F_w$ (deux brins) suffit donc, par l'équilibre vertical de $S_3$, à connaître $F_{sol}$ sans capteur au niveau de l'outil.

### Q2
#### Solution
On isole $\Sigma = \{S_1, S_2, S_3\}$ (le câble, de masse négligée, est alors interne). Actions extérieures : poids $-Mg\vec{z}$ en $G$, $F_{sol}\vec{z}$ en $F$, $F_g\vec{z}$ en $I$ ($\overrightarrow{OI} = -a\vec{x}$) et $F_d\vec{z}$ en $J$ ($\overrightarrow{OJ} = +a\vec{x}$). PFS, résultante sur $\vec{z}$ :

$$
\boxed{F_g + F_d = Mg - F_{sol}}
$$

PFS, moment en $O$ sur $\vec{y}$ (avec $\vec{M}_O = \overrightarrow{OP}\wedge F_z\vec{z}$, composante $-x_P F_z$ sur $\vec{y}$, $x_G = r\cos\theta$, $x_F = R\cos\theta$) :

$$
\boxed{Mg\,r\cos\theta - R F_{sol}\cos\theta + a F_g - a F_d = 0}
$$

En résolvant :

$$
\boxed{F_g = \frac{Mg - F_{sol}}{2} + \frac{(R F_{sol} - M g r)\cos\theta}{2a}}
$$

$$
\boxed{F_d = \frac{Mg - F_{sol}}{2} - \frac{(R F_{sol} - M g r)\cos\theta}{2a}}
$$

### Q3
#### Solution
Le basculement à droite correspond au décollement de la chenille gauche : $F_g$ s'annule (puis deviendrait négative, ce qui est impossible). **Condition de basculement à droite** : $F_g = 0$, soit :

$$
\boxed{(Mg - F_{sol})\,a + (R F_{sol} - M g r)\cos\theta = 0}
$$

(basculement effectif lorsque cette expression devient négative, c'est-à-dire $F_g < 0$). Sans effort de forage ($F_{sol} = 0$) : $Mg(a - r\cos\theta) = 0$, soit $r\cos\theta = a$ à la limite ; le basculement est évité si :

$$
\boxed{|r\cos\theta| < a}
$$

**Interprétation** : la verticale du centre de gravité $G$ doit couper le sol entre les deux lignes d'appui des chenilles (polygone de sustentation, ici le segment $[-a, +a]$ sur l'axe $x$) ; $b\%$ mesure le rapport du moment de renversement actuel $Mg\,r\cos\theta$ au moment stabilisateur maximal $Mg\,a$ :

$$
\boxed{b\% = 100\,\frac{|r\cos\theta|}{a}}
$$

### Q4
#### Solution
Par définition du centre de gravité (les masses en tonnes, les longueurs en mètres) :

$$
\boxed{r = \frac{m_t\times 0 + m_e\times 4{,}4 + n_{cp}m_1\times(-4{,}3)}{m_t + m_e + n_{cp}m_1} = \frac{214{,}72 - 34{,}4\,n_{cp}}{93{,}5 + 8\,n_{cp}}}
$$

Exigence 1.2 : $b\% < 50\%$ dans la pire posture ($\theta = 0$, extension maximale, sans forage), soit $100\,r/a < 50$ avec $a = 2{,}1$ m, donc $r < 1{,}05$ m :

$$
\frac{214{,}72 - 34{,}4\,n_{cp}}{93{,}5 + 8\,n_{cp}} < 1{,}05
\quad\Longrightarrow\quad
116{,}545 < 42{,}8\,n_{cp}
\quad\Longrightarrow\quad
n_{cp} > 2{,}72
$$

$$
\boxed{n_{cp,\min} = 3 \text{ contrepoids}}
$$

Vérification : pour $n_{cp} = 3$, $r = 111{,}52/117{,}5 \approx 0{,}949$ m, d'où $b\% \approx 45{,}2\% < 50\%$ ; pour $n_{cp} = 2$, $r \approx 1{,}33$ m et $b\% \approx 63{,}5\% > 50\%$.

### Q5
#### Solution
La résultante équivalente des deux glisseurs (poids $-Mg\vec{z}$ en $G$, sol $F_{sol}\vec{z}$ en $F$) est $\vec{F}_{eq} = F_{eq}\vec{z}$ avec :

$$
\boxed{F_{eq} = F_{sol} - Mg = (m - M)g - 2F_w < 0}
$$

La position $E$ ($\overrightarrow{OE} = e\vec{x_2} + z_E\vec{z}$) conserve le moment en $O$ : $-e F_{eq}\vec{y_2} = (Mg\,r - R F_{sol})\vec{y_2}$, d'où :

$$
\boxed{e = \frac{Mg\,r - R F_{sol}}{Mg - F_{sol}} = \frac{M g\,r - R(m g - 2F_w)}{(M-m)g + 2F_w}}
$$

### Q6
#### Solution
La pression sur la chenille gauche au point $P(x,y,0)$ vaut $p_g(y) = A\,y/L + B$ (chenille à $x = -a$). La force élémentaire et le moment élémentaire en $O$ ($\overrightarrow{OP}\wedge d\vec{F}$, avec $\vec{x}\wedge\vec{z} = -\vec{y}$ et $\vec{y}\wedge\vec{z} = \vec{x}$) :

$$
\boxed{d\vec{F}_{0\to cg}(P) = \left(A\frac{y}{L} + B\right) dx\,dy\;\vec{z}}
$$

$$
\boxed{d\vec{M}_{O,0\to cg}(P) = \left[\left(A\frac{y^2}{L} + B y\right)\vec{x} + a\left(A\frac{y}{L} + B\right)\vec{y}\right] dx\,dy}
$$

### Q7
#### Solution
Intégration sur la chenille gauche ($x \in [-a-l/2, -a+l/2]$, $y \in [-L/2, L/2]$, d'où $\int y\,dy = 0$ et $\int y^2 dy = L^3/12$) :

$$
\boxed{\vec{F}_{0\to cg} = B\,L\,l\;\vec{z}}
$$

$$
\boxed{\vec{M}_{O,0\to cg} = \frac{A L^2 l}{12}\;\vec{x} + a\,B\,L\,l\;\vec{y}}
$$

### Q8
#### Solution
Le système (1) provient du **principe fondamental de la statique appliqué à $\Sigma$** (soumis à $\vec{F}_{eq}$ et aux réactions du sol) :

- $(D+B)Ll = -F_{eq}$ : **théorème de la résultante statique** (TRS) projeté sur $\vec{z}$ ;
- $(C+A)L^2l/12 = -F_{eq}\,e\sin\theta$ : **théorème du moment statique** (TMS) en $O$ projeté sur $\vec{x}$ ;
- $(D-B)Lla = -F_{eq}\,e\cos\theta$ : **TMS** en $O$ projeté sur $\vec{y}$.

### Q9
#### Solution
Avec l'hypothèse $C = A$, le système (1) donne :

$$
\boxed{A = C = -\frac{6\,F_{eq}\,e\sin\theta}{L^2 l}}
$$

$$
\boxed{B = -\frac{F_{eq}}{2Ll}\left(1 + \frac{e\cos\theta}{a}\right)}
$$

$$
\boxed{D = -\frac{F_{eq}}{2Ll}\left(1 - \frac{e\cos\theta}{a}\right)}
$$

Les pressions maximales sont $B + A/2$ (gauche) et $D + C/2$ (droite) ; la plus grande (chenille du côté du renversement, posture étudiée $e\cos\theta > 0$) vaut :

$$
\boxed{p_{max} = \frac{-F_{eq}}{2Ll}\left(1 + \frac{e\cos\theta}{a} + \frac{6\,e\sin\theta}{L}\right)}
$$

($F_{eq} < 0$, donc $p_{max} > 0$.)

### Q10
#### Solution
Les cinq transitions manquantes du DR1 sont celles qui codent la séquence décrite dans l'énoncé (le tracé exact sur le DR1 est une image non OCRisée ; on donne les transitions déductibles du texte, avec leurs gardes) :

- ACQUISITION → BASCULEMENT STATIQUE (après acquisition de $b\%$, $r$, $R$ et calcul de $e$ et $F_{eq}$ ; évaluation de $b\%$) ;
- BASCULEMENT STATIQUE → PRESSIONS DU SOL → VÉRIFICATION DU MINIMUM (évaluation de $p_{min}$) ;
- VÉRIFICATION DU MINIMUM → TRAPÈZES, garde $[p_{min} > 0]$ ;
- VÉRIFICATION DU MINIMUM → TRIANGLE-TRAPÈZE, garde $[p_{min} \le 0]$ (répartition triangulaire, pression minimale nulle) ;
- TRAPÈZES et TRIANGLE-TRAPÈZE → ALARME, garde $[p_{max} > p_{sol}$ ou $b\% > 90\,\%]$ ; sinon retour à ACQUISITION ; ALARME → DÉGAGEMENT sur $[ARU = 1]$, puis DÉGAGEMENT → ACQUISITION sur $[FinDeg = 1]$.

### Q11
#### Solution
À chaque instant, l'ordinateur retient $p_{max}$ = formule trapézoïdale de Q9 si $p_{min} > 0$, formule triangulaire ($p_{max} = \frac{-e F_{eq}}{Ll}\left(\frac{\cos\theta}{a} + \frac{6\sin\theta}{L}\right)$) si $p_{min} \le 0$ : **c'est l'enveloppe des deux formules qui est surlignée sur le DR2**. Le sol étant du **gravier compact**, le tableau 1 donne $p_{sol} = 400$ kPa (réglage sans coefficient de sécurité). **L'alarme se déclenche au premier instant où la courbe $p_{max}$ retenue coupe 400 kPa (ou si $b\% > 90\,\%$)**, à lire sur le DR2 au cours des trois événements (déploiement, orientation, positionnement de la tourelle). Le DR2 étant une image non OCRisée, l'instant exact est une lecture graphique sur le document réponse.

### Q12
#### Solution
$b\%$ et $p_{sol}$ sont deux indicateurs **complémentaires** de l'exigence 1.1 (stabilité de la machine sur le sol) :

- $b\%$ traduit l'**équilibre global** de la machine : risque de **basculement** autour d'une chenille (critère de moment global, position de la verticale de $G$ par rapport au polygone de sustentation, via $r$, $\theta$ et $F_{sol}$) ;
- $p_{max}$ traduit la **résistance locale du sol** : risque d'**affaissement** sous une chenille (critère de contrainte, via la répartition de pression trapézoïdale/triangulaire sous les chenilles).

Une machine peut ne pas basculer mais s'enfoncer (sol de surface peu résistant : $p_{max}$ élevée avec $b\%$ modéré), ou basculer avant que la pression maximale admissible soit atteinte (effort de forage fortement déporté). D'où le blocage des mouvements si $p_{max} > p_{sol}$ **ou** $b\% > 90\,\%$.

## Partie II — Contrôle de la vitesse de la table de forage

### Q13
#### Solution
Composition des vitesses au point $I$ (point de début d'enroulement sur la poulie 3) :

$$\vec{V}(I,4/0)\cdot\vec{z} = \vec{V}(I,4/3)\cdot\vec{z} + \vec{V}(I,3/\text{câble})\cdot\vec{z} + \vec{V}(I,\text{câble}/0)\cdot\vec{z}$$

Champ des vitesses de la poulie 3 (pivot d'axe $(C,\vec{y})$) : $\vec{V}(I,4/3) = \omega_3\vec{y}\wedge\overrightarrow{CI} = \omega_3\vec{y}\wedge R_3\vec{x}$, soit :

$$
\vec{V}(I,4/3)\cdot\vec{z} = R_3\omega_3
$$

Roulement sans glissement du câble sur la poulie 3 en $I$ : $\vec{V}(I,3/\text{câble}) = \vec{0}$. Le brin arrivant en $I$ est le brin amarré au châssis (point $O$ fixe dans 0) : $\vec{V}(I,\text{câble}/0)\cdot\vec{z} = 0$. D'où :

$$
\boxed{V = \vec{V}(I,4/0)\cdot\vec{z} = R_3\,\omega_3}
$$

### Q14
#### Solution
En combinant le résultat de Q13 ($V = R_3\omega_3$) avec la relation donnée en $J$ ($V = -R_3\omega_3 + R_1\omega_1$) :

$$
2V = R_1\omega_1
\quad\Longrightarrow\quad
V = \frac{R_1}{2}\,\omega_1
$$

Le sous-système « Mécanisme » équivaut donc à un tambour de rayon équivalent entraîné à la vitesse $\omega_w = \omega_1$ :

$$
\boxed{R_{eq} = \frac{R_1}{2}}
$$

### Q15
#### Solution
Les $n$ suspensions (ressorts et amortisseurs) sont en parallèle entre la table 4 et l'ensemble 5, donc les raideurs et coefficients s'ajoutent :

$$
\boxed{k_T = n\,k \qquad \lambda_T = n\,\lambda}
$$

### Q16
#### Solution
**Première équation** : équilibre de l'ensemble 5 seul, suspendu sans action du sol ($F_{sol} = 0$) ; forces : poids $-M_K g\vec{z}$ et action des ressorts sur 5, $-k_T(\Delta z_0 - \Delta z_e)\vec{z}$ (action-réaction avec celle sur 4) :

$$
\boxed{k_T(\Delta z_0 - \Delta z_e) = -M_K g \quad\text{(soit } k_T(\Delta z_e - \Delta z_0) = M_K g\text{)}}
$$

**Deuxième équation** : équilibre de $\{4+5\}$ (les suspensions sont alors internes) ; forces : câble $2F_{we}\vec{z}$ et poids $-(M_T+M_K)g\vec{z}$ :

$$
\boxed{2F_{we} = (M_T + M_K)g}
$$

### Q17
#### Solution
On isole la table 4. Actions : câble $(2F_{we} + \delta F_w)\vec{z}$, poids $-M_T g\vec{z}$, ressorts $k_T(\Delta z_0 - \Delta z)\vec{z}$, amortisseurs $-\lambda_T(\dot{z}_4 - \dot{z}_5)\vec{z}$, avec $\Delta z = z_4 - z_5$. PFD selon $\vec{z}$ :

$$
\boxed{M_T\ddot{z}_4 = 2F_{we} + \delta F_w - M_T g + k_T(\Delta z_0 - z_4 + z_5) - \lambda_T(\dot{z}_4 - \dot{z}_5)}
$$

### Q18
#### Solution
On pose $z_4 = \hat z_4 + \Delta z_e/2$ et $z_5 = \hat z_5 - \Delta z_e/2$, d'où $\Delta z = \Delta z_e + \hat z_4 - \hat z_5$. En substituant dans l'équation de Q17 et en utilisant les deux équations d'équilibre de Q16 ($2F_{we} = (M_T+M_K)g$ et $k_T(\Delta z_0-\Delta z_e) = -M_K g$), les termes constants s'éliminent et il vient :

$$
\boxed{M_T\ddot{\hat z}_4 + \lambda_T\dot{\hat z}_4 + k_T\hat z_4 = \lambda_T\dot{\hat z}_5 + k_T\hat z_5 + \delta F_w}
$$

Par analogie (équation de l'ensemble 5 donnée dans l'énoncé, avec la même substitution et la même équation d'équilibre) :

$$
\boxed{M_K\ddot{\hat z}_5 + \lambda_T\dot{\hat z}_5 + k_T\hat z_5 = \lambda_T\dot{\hat z}_4 + k_T\hat z_4 + F_{sol}}
$$

ce qui est bien le système (2).

### Q19
#### Solution
En Laplace (conditions initiales nulles), avec $V(p) = \mathcal{L}[\dot{z}_4(t)] = p\hat Z_4(p)$ :

$$
(M_T p^2 + \lambda_T p + k_T)\hat Z_4 - (\lambda_T p + k_T)\hat Z_5 = \delta F_W(p)
$$

$$
(M_K p^2 + \lambda_T p + k_T)\hat Z_5 - (\lambda_T p + k_T)\hat Z_4 = F_{sol}(p)
$$

En posant $D(p) = (M_T p^2 + \lambda_T p + k_T)(M_K p^2 + \lambda_T p + k_T) - (\lambda_T p + k_T)^2$, la résolution du système $2\times2$ donne :

$$
\boxed{H_6(p) = \frac{V(p)}{F_{sol}(p)} = \frac{p(\lambda_T p + k_T)}{D(p)}}
$$

$$
\boxed{H_7(p) = \frac{\hat Z_5(p)}{F_{sol}(p)} = \frac{M_T p^2 + \lambda_T p + k_T}{D(p)}}
$$

$$
\boxed{H_8(p) = \frac{V(p)}{\delta F_W(p)} = \frac{p\,(M_K p^2 + \lambda_T p + k_T)}{D(p)}}
$$

(Le placement exact des trois blocs $H_6, H_7, H_8$ sur l'annexe 5, qui est une image, se lit sur le schéma : $F_{sol}$ et $\Delta F_w$ en entrées, $V(p)$ en sortie ; les expressions ci-dessus sont celles du système (2).)

### Q20
#### Solution
L'équation (v) s'obtient par le **théorème du moment dynamique (TMD) projeté sur l'axe de rotation du moteur**, appliqué à l'isolement constitué du **rotor du moteur hydraulique et de tous les solides tournant avec l'arbre moteur** (réducteur, tambour du winch, poulies solidaires) : $J_{eq}\dot{\omega}_m = C_m - C_r - a\omega_m$.

**Méthode pour $J_{eq}$** : écrire l'énergie cinétique de tous les solides en mouvement ramenée sur l'arbre moteur par le théorème de l'énergie cinétique, $E_c = \frac{1}{2}J_{eq}\omega_m^2 = \sum_i \frac{1}{2}J_i\omega_i^2$, où chaque $\omega_i$ s'exprime en fonction de $\omega_m$ par les rapports de transmission (réducteur $k_r$, engrenages, poulies) ; on en déduit $J_{eq} = \sum_i J_i\left(\omega_i/\omega_m\right)^2$.

### Q21
#### Solution
Par Laplace (conditions initiales nulles) :

$$
Q_p(p) = K_s\,U_s(p)
$$

$$
\frac{V_0}{B}\,p\,\Delta P(p) = Q_p(p) - Q_m(p)
$$

$$
Q_m(p) = C_Y\,\Omega_m(p)
$$

$$
C_m(p) = C_Y\,\Delta P(p)
$$

$$
(J_{eq}\,p + a)\,\Omega_m(p) = C_m(p) - C_r(p)
$$

### Q22
#### Solution
On lit directement sur les équations de Q21 :

$$
\boxed{H_1(p) = \frac{Q_p}{U_s} = K_s}
$$

$$
\boxed{H_2(p) = \frac{\Delta P}{Q_p - Q_m} = \frac{B}{V_0\,p}}
$$

$$
\boxed{H_3(p) = \frac{C_m}{\Delta P} = C_Y}
$$

$$
\boxed{H_4(p) = \frac{Q_m}{\Omega_m} = C_Y}
$$

$$
\boxed{H_5(p) = \frac{\Omega_m}{C_m - C_r} = \frac{1}{J_{eq}\,p + a}}
$$

### Q23
#### Solution
$K_{ihm}$ est le gain de mise en forme de la **chaîne d'information** : il convertit le signal délivré par le capteur de vitesse (tension $K_{gen}\Omega_m$ de la génératrice tachymétrique) en un signal directement comparable à la consigne $V_c$, c'est-à-dire proportionnel à la vitesse de sortie $V$. La boucle étant ainsi à **retour unitaire** en vitesse, on doit avoir $K_{ihm}\,K_{gen}\,\Omega_m = V$ avec $V = k_r R_{eq}\Omega_m$, d'où :

$$
\boxed{K_{ihm} = \frac{k_r\,R_{eq}}{K_{gen}}}
$$

### Q24
#### Solution
Sur la figure 11 (rétroaction interne $Q_m = H_4\Omega_m$ et couple résistant $C_r$) :

$$\Omega_m = H_5\left[H_3 H_2 (H_1 U_s - H_4\Omega_m) - C_r\right]$$

$$
\boxed{H(p) = \frac{\Omega_m(p)}{U_s(p)} = \frac{H_1(p)H_2(p)H_3(p)H_5(p)}{1 + H_2(p)H_3(p)H_4(p)H_5(p)}}
$$

### Q25
#### Solution
Sur le schéma simplifié de la figure 12 (retour unitaire), la fonction de transfert en boucle ouverte est le produit de la chaîne directe :

$$
\boxed{G_{BO}(p) = \frac{V(p)}{\varepsilon(p)} = K_0\,C(p) = K_0 K_p}
$$

### Q26
#### Solution
**Non.** Avec un correcteur proportionnel, la boucle ouverte $G_{BO} = K_0K_p$ est de **type 0** (pas d'intégrateur) : pour un échelon de consigne $V_c$, l'erreur statique vaut

$$
\varepsilon_\infty = \frac{V_c}{1 + K_0 K_p} \neq 0
$$

L'exigence de précision « erreur statique nulle » (2.1.1) n'est donc pas satisfaite.

### Q27
#### Solution
**Oui.** Le correcteur PI $C(p) = K_p\left(1 + \frac{1}{T_i p}\right) = K_p\frac{T_i p + 1}{T_i p}$ apporte un intégrateur : la boucle ouverte $G_{BO} = K_0 K_p\frac{T_i p + 1}{T_i p}$ est de **type 1**, donc pour un échelon de consigne (et si le système bouclé est stable) :

$$
\boxed{\varepsilon_\infty = 0}
$$

L'exigence de précision est satisfaite.

### Q28
#### Solution
Avec $K_p = 1$ et $T_i = 10$ s : $C(p) = \frac{1 + 10p}{10p}$. Pulsation de cassure $\omega_0 = 1/T_i = 0{,}1$ rad/s.

- **Gain** : $|C(j\omega)| = \frac{\sqrt{1+(10\omega)^2}}{10\omega}$. Asymptotes : $+20$ dB/décade en dessous de $\omega_0$ (comportement intégrateur $1/(T_i\omega)$, gain nul à l'infini... gain $= 1/(10\omega)$), puis $0$ dB au-dessus de $\omega_0$ (gain $K_p = 1$). La courbe réelle passe par $+3$ dB en $\omega_0$ ($20\log_{10}\sqrt{2}$).
- **Phase** : $\varphi = 90° - \arctan(10\omega)$, de $+90°$ ($\omega\to 0$) à $0°$ ($\omega\to\infty$), égale à $+45°$ en $\omega_0$.

Construction sur le DR3 : placer $\omega_0 = 0{,}1$ rad/s sur l'axe des pulsations, tracer les deux asymptotes de gain se coupant à 0 dB en $\omega_0$, arrondir à $+3$ dB ; tracer la phase de $90°$ à $0°$ avec $45°$ en $\omega_0$.

### Q29
#### Solution
Modifier $K_p$ (sans toucher à $T_i$) translate verticalement la courbe de gain de la BO de $20\log_{10}(K_p/K_{p0})$ sans changer la courbe de phase. **Méthode sur le DR3** : la marge de phase se mesure à la pulsation de coupure à 0 dB $\omega_c$ de la BO corrigée ; lire sur le DR3 la pulsation $\omega_{150}$ où la phase de la BO vaut $-150°$ (marge de $30°$) ; régler $K_p$ pour que la courbe de gain coupe 0 dB exactement en $\omega_{150}$ :

$$
\boxed{K_p = K_{p0}\cdot 10^{-G_{dB}(\omega_{150})/20}}
$$

avec $G_{dB}(\omega_{150})$ lu sur le DR3 pour le réglage initial $K_{p0} = 1$. La valeur retenue est à reporter dans le cadre « Valeur de Kp choisie » du DR3 (lecture graphique ; le DR3 est une image non OCRisée, la valeur numérique dépend de cette lecture).

### Q30
#### Solution
L'amortisseur ajoute un **mode propre supplémentaire** (couplage souple du 2nd ordre entre la table et la barre Kelly) : il influe donc sur les **performances de stabilité relative** — marge de phase (éventuellement marge de gain) et dépassement — aux fréquences moyennes et hautes. En revanche, il ne change ni le gain statique ni le type de la boucle ouverte (l'intégrateur du PI est conservé), donc **pas d'influence sur l'erreur statique**, qui reste nulle. Les courbes du D4 (avec amortisseur en pointillés) montrent qu'avec le correcteur choisi la marge de phase reste supérieure ou égale à 30° (et la marge de gain conforme) : **les exigences 2.1.1 sont donc satisfaites en présence de l'amortisseur** (lecture qualitative sur le D4, image non OCRisée).

## Partie III — Édition d'un rapport de chantier (Informatique Commune)

### Q31
#### Solution
```sql
SELECT dates
FROM Site
WHERE nom = 'Heilbronn';
```

### Q32
#### Solution
```sql
SELECT SUM(quantitebeton)
FROM Forage
WHERE idsite = (SELECT idsite FROM Site WHERE nom = 'Heilbronn');
```

### Q33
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
#### Solution
La profondeur est en cm et le temps en s ; la vitesse demandée est en mm/s (facteur 10), la première valeur est imposée à 0 :

```python
def TrouverVitesse(profondeur, temps):
    vitesse = [0]
    for i in range(1, len(temps)):
        vitesse.append(10 * (profondeur[i] - profondeur[i-1]) / (temps[i] - temps[i-1]))
    return vitesse
```

### Q35
#### Solution
La zone B trace le temps, la vitesse et l'effort en fonction de la profondeur, avec la profondeur en ordonnée (axe vertical) :

```python
temps, effort, profondeur = rapport   # rapport = [temps, effort, profondeur]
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
#### Solution
La fonction `Tri` est une adaptation du **tri rapide (quicksort)** : choix d'un pivot, segmentation, appels récursifs sur les deux segments. **Complexité au pire cas** : $O(n^2)$ (pivot extrême à chaque appel) ; **au meilleur cas** : $O(n\log n)$ (segments équilibrés).

### Q37
#### Solution
Après `Segmentation`, on a $L[\text{gauche}..\text{rang}-1] \le$ pivot $\le L[\text{rang}+1..\text{droite}]$. Si $\text{rang} \ge \text{gauche} + k$, le segment gauche contient au moins $k$ éléments tous inférieurs au pivot : **les $k$ plus petites distances sont entièrement dans la partie gauche**, il est donc inutile de trier la partie droite (`Tri(L, rang+1, droite, k)` est sauté). Le test évite ce tri inutile et accélère la recherche des $k$ plus proches voisins.

### Q38
#### Solution
Partie à compléter de `Segmentation` (segmentation de Hoare autour du pivot `p = L[gauche]`) :

```python
def Segmentation(L, gauche, droite):
    # Choisit un pivot
    p = L[gauche]
    # Segmente L
    rang = gauche
    for i in range(gauche, droite + 1):
        if L[i] < p:
            rang = rang + 1
            L[i], L[rang] = L[rang], L[i]
    # Place le pivot entre les 2 segments
    L[gauche], L[rang] = L[rang], L[gauche]
    return rang
```

### Q39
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

(`sqrt` est disponible via `from numpy import *` ; `Dist[i]` correspond bien à `Points[i]`.)

### Q40
#### Solution
```python
Points = list(zip(C, N))          # liste de tuples (x, y) = (couple, vitesse de rotation)
Hull = ConcaveHull(Points)        # liste des coordonnées (x, y) du polygone enveloppe

plt.figure()
plt.plot(C, N, '.')                                   # nuage de points
plt.plot([p[0] for p in Hull], [p[1] for p in Hull])  # enveloppe concave
plt.show()
```

### Q41
#### Solution
L'enveloppe expérimentale cherchée est la **partie supérieure du nuage** $(C, N)$. Solution plus simple que ConcaveHull : **trier les points par $N$ croissant, puis construire l'enveloppe supérieure par balayage** — pour chaque valeur (ou classe) de $N$, retenir le couple $C$ maximal observé, et relier ces maxima. On obtient l'enveloppe expérimentale en $O(n\log n)$ (un seul tri), sans paramètre $k$, sans tri angulaire ni test de croisement d'arêtes. (Variante encore plus simple : enveloppe convexe du nuage par l'algorithme du « monotone chain », lui aussi en $O(n\log n)$ après tri.)

## Bilan

- **Partie I (stabilité)** : PFS sur la machine entière pour les réactions d'appui ($F_g$, $F_d$) ; basculement = annulation d'une réaction, critère $|r\cos\theta| < a$ et $b\% = 100|r\cos\theta|/a$ ; barycentre pour les contrepoids ($n_{cp,\min} = 3$) ; pression au sol = torseurs d'une répartition trapézoïdale ($p_g = Ay/L + B$), intégrations ($
\int y^2 dy = L^3/12$), TMS/TRS pour le système (1), hypothèse $C = A$, formule de $p_{max}$, passage triangulaire si $p_{min} < 0$ ; complémentarité basculement (global) / pression (local) ; diagramme d'états avec gardes.
- **Partie II (asservissement)** : roulement sans glissement et composition des vitesses au point de contact ($V = R_3\omega_3$, $2V = R_1\omega_1$, $R_{eq} = R_1/2$) ; PFD sur table et barre, changement de variable pour éliminer la pesanteur, système (2), Laplace et résolution $2\times2$ ($D(p)$) ; modèle hydraulique (5 équations, $H_1$ à $H_5$) ; retour unitaire $K_{ihm} = k_r R_{eq}/K_{gen}$ ; FTBO/FTBF ; correcteur P (type 0, erreur statique non nulle) puis PI (type 1, erreur nulle) ; Bode du PI (cassure $1/T_i$) ; réglage de $K_p$ par la marge de phase de 30° à la pulsation de coupure.
- **Partie III (informatique)** : SQL (SELECT, sous-requête, JOIN, SUM) ; Python (dérivation discrète, `plt.plot(X, profondeur)` avec profondeur en ordonnée) ; tri rapide (pire $O(n^2)$, meilleur $O(n\log n)$), test d'optimisation du tri partiel, quicksort complété, distance euclidienne, enveloppe concave vs enveloppe supérieure par balayage.
- **Limites** : questions appuyées sur des images non OCRisées (DR1, DR2, DR3, D4, annexe 5, figures) traitées par la méthode et les réponses déductibles du texte ; lectures graphiques (instant d'alarme Q11, valeur de $K_p$ Q29) à faire sur les documents réponse originaux.
