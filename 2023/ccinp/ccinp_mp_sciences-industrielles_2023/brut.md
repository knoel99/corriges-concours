# CCINP MP — Sciences industrielles 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6d3976cd6e6c7b43335afcf3335c09e8abcb4ea1#diff-17d9e66de0499f19d5dbc673cdd60627ed7ba0717c8edb6a793dc01f631b1e0d) |

## Présentation du sujet

Épreuve de Sciences industrielles du concours CCINP, filière MP, session 2023 (épreuve MP7SI, mutualisée avec E3A-Polytech, durée 4 h, calculatrices autorisées). Le sujet, « Contrôle d'une machine de forage », comporte trois parties indépendantes et **41 questions** :

- **Partie I (Q1–Q12)** — contrôle de la stabilité de la foreuse (exigences 1.1 et 1.2) : basculement statique (PFS, centre de gravité, dimensionnement des contrepoids), pression du sol modélisée par des répartitions trapézoïdales puis triangulaires, étude séquentielle (diagramme d'états) ;
- **Partie II (Q13–Q30)** — asservissement en vitesse de la table de forage (exigence 2.1.1) : cinématique du câble et des poulies (roulement sans glissement, rayon équivalent), dynamique de l'amortisseur Kelly (PFD, transformée de Laplace, fonctions de transfert), modélisation hydraulique (servo-pompe, circuit, moteur hydraulique), correcteur PI et diagrammes de Bode ;
- **Partie III (Q31–Q41)** — informatique commune : requêtes SQL sur la base chantier, scripts Python (vitesse de forage, tracés de courbes), algorithme ConcaveHull (tri rapide, k-plus proches voisins).

## Partie I — Contrôle de la stabilité de la machine de forage

**Paramétrage de l'annexe 1**

- $M = 186{,}5$ t (masse de $\Sigma = \{S_1,S_2,S_3\}$), $m = 18$ t (masse de $S_3$), $g = 9{,}8$ m/s².
- $\overrightarrow{OG} = r\vec{x_2} + z_G\vec{z}$, $\overrightarrow{OF} = R\vec{x_2}$, $(\vec{x},\vec{x_2}) = \theta$.
- Efforts ponctuels du sol en $I$ et $J$ avec $OI = OJ = a = 2{,}1$ m (paramétrage n° 1).
- Chenilles de longueur $L = 5{,}4$ m et largeur $l = 1$ m à distance $a$ de $O$ (paramétrage n° 2).

### Q1
#### Solution
On isole l'ensemble $S_3$ formé de la table de forage et de l'outil. Le guidage vertical supposé parfait n'exerce aucun effort selon $\vec z$. En quasi-statique, les actions verticales sur $S_3$ sont : le poids $-mg\vec{z}$, l'effort du câble d'avance $2F_w\vec{z}$, et l'effort de forage du sol $F_{sol}\vec{z}$. Le principe fondamental de la statique (résultante nulle) donne :

$$
\begin{aligned}
F_{sol} + 2F_w - mg &= 0,\\
F_{sol} &= mg - 2F_w.
\end{aligned}
$$

Chaque brin porte la tension $F_w$. La mesure de cette tension et la connaissance de $m$ suffisent donc pour déduire $F_{sol}$.

### Q2
#### Solution
On isole $\Sigma = \{S_1, S_2, S_3\}$ (le câble, de masse négligée, est alors interne). Les actions extérieures sont les suivantes.

- Le poids $-Mg\vec{z}$ en $G$ et la réaction $F_{sol}\vec{z}$ en $F$.
- Les réactions $F_g\vec{z}$ en $I$ et $F_d\vec{z}$ en $J$, avec $\overrightarrow{OI} = -a\vec{x}$ et $\overrightarrow{OJ} = +a\vec{x}$.

PFS, résultante sur $\vec{z}$ :

$$
\boxed{F_g + F_d = Mg - F_{sol}}
$$

Le moment $\vec{M}_O = \overrightarrow{OP}\wedge F_z\vec{z}$ a pour composante $-x_P F_z$ sur $\vec{y}$.

Avec $x_G = r\cos\theta$ et $x_F = R\cos\theta$, le bilan des moments en $O$ sur $\vec{y}$ donne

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

Au-delà de la limite, le modèle exigerait $F_g<0$, impossible pour un contact unilatéral. Sans forage, $F_g=Mg(a-r\cos\theta)/(2a)$. Le basculement à droite est évité si $r\cos\theta<a$. Si l'on impose aussi $F_d>0$ pour éviter le basculement à gauche, on obtient

$$
\boxed{|r\cos\theta| < a}
$$

**Interprétation.** Dans la projection transversale, la verticale du centre de gravité $G$ doit couper le sol entre les deux lignes d'appui des chenilles (polygone de sustentation, ici le segment $[-a, +a]$ sur l'axe $x$) ; $b\%$ mesure le rapport du moment de renversement actuel $Mg\,|r\cos\theta|$ au moment stabilisateur maximal $Mg\,a$ :

$$
\boxed{b\% = 100\,\frac{|r\cos\theta|}{a}}
$$

### Q4
#### Solution
Par définition du centre de gravité (les masses en tonnes, les longueurs en mètres) :

$$
\boxed{r = \frac{m_t\times 0 + m_e\times 4{,}4 + n_{cp}m_1\times(-4{,}3)}{m_t + m_e + n_{cp}m_1} = \frac{214{,}72 - 34{,}4\,n_{cp}}{93{,}5 + 8\,n_{cp}}}
$$

À $\theta=0$, l'exigence 1.2 impose $100\,|r|/a < 50$, soit $|r|<1{,}05$ m. Le dénominateur est positif, d'où

$$
\begin{aligned}
-1{,}05(93{,}5+8n_{cp}) &< 214{,}72-34{,}4n_{cp} < 1{,}05(93{,}5+8n_{cp}),\\
\frac{116{,}545}{42{,}8} &< n_{cp} < \frac{312{,}895}{26}.
\end{aligned}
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
La pression sur la chenille gauche au point $P(x,y,0)$ vaut $p_g(y) = A\,y/L + B$ (chenille centrée en $x = -a$).

La force élémentaire et le moment élémentaire en $O$ ($\overrightarrow{OP}\wedge d\vec{F}$, avec $\vec{x}\wedge\vec{z} = -\vec{y}$ et $\vec{y}\wedge\vec{z} = \vec{x}$) :

$$
\boxed{d\vec{F}_{0\to cg}(P) = \left(A\frac{y}{L} + B\right) dx\,dy\;\vec{z}}
$$

$$
\boxed{d\vec{M}_{O,0\to cg}(P) = \left(A\frac{y}{L}+B\right)(y\vec{x}-x\vec{y})\,dx\,dy}
$$

### Q7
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
#### Solution
Le DR1 fait fonctionner en parallèle l'acquisition, le contrôle des pressions et celui du basculement. Les cinq gardes à inscrire sur les flèches sont les suivantes.

- TRAPÈZES → TRIANGLE-TRAPÈZE $[p_{\min}<0]$.
- TRIANGLE-TRAPÈZE → TRAPÈZES $[p_{\min}\geq 0]$.
- PRESSIONS DU SOL → ALARME $[p_{\max}>p_{sol}]$.
- BASCULEMENT STATIQUE → ALARME $[b\%>90\,\%]$.
- DÉGAGEMENT → CONTRÔLE DE LA STABILITÉ $[\mathrm{FinDeg}=1\ \text{et}\ \mathrm{ARU}=0]$.

À $p_{\min}=0$, les deux calculs donnent la même pression maximale. On retient alors le modèle trapézoïdal.

### Q11
#### Solution
D'après les formules de la page 7, la pression maximale du modèle trapézoïdal moins celle du modèle triangle-trapèze vaut $p_{\min}$. Le choix de Q10 retient donc la plus grande des deux valeurs.

La courbe de $p_{\min}$ s'annule vers 40 s, 62 s et 86 s. On surligne donc sur le DR2 l'enveloppe supérieure des deux courbes de pression maximale.

- De 0 à 40 s puis de 62 à 86 s, on suit la courbe des trapèzes ($p_{\min}\geq 0$).
- De 40 à 62 s puis à partir de 86 s, on suit la courbe en pointillés du modèle triangle-trapèze ($p_{\min}<0$).

Pour le gravier compact, le seuil vaut $p_{sol}=400\,\mathrm{kPa}=4\times10^5\,\mathrm{Pa}$. La courbe en pointillés franchit ce seuil **vers 100 s**, pendant le positionnement. On marque l'alarme à cette abscisse. Le taux $b\%$ vaut alors environ $50\,\%$, bien en dessous de $90\,\%$. La suite du tracé est théorique puisque l'alarme arrête les mouvements.

### Q12
#### Solution
Pour satisfaire l'exigence 1.1, la machine affiche en permanence $b\%$ et, sur demande, la répartition estimée de pression. L'opérateur règle la limite admissible $p_{sol}$ selon le terrain.

- $b\%$ traduit l'**équilibre global** de la machine : risque de **basculement** autour d'une chenille (critère de moment global, position de la verticale de $G$ par rapport au polygone de sustentation, via $r$, $\theta$ et $F_{sol}$) ;
- La comparaison de $p_{max}$ à $p_{sol}$ renseigne sur la **sollicitation locale du sol** : risque d'**affaissement** sous une chenille (critère de contrainte, via la répartition de pression trapézoïdale/triangulaire sous les chenilles).

Une machine peut ne pas basculer mais s'enfoncer (sol de surface peu résistant : $p_{max}$ élevée avec $b\%$ modéré), ou basculer avant que la pression maximale admissible soit atteinte (effort de forage fortement déporté). D'où l'alarme et le blocage des mouvements si $p_{max} > p_{sol}$ **ou** $b\% > 90\,\%$.

## Partie II — Contrôle de la vitesse de la table de forage

### Q13
#### Solution
Composition des vitesses au point $I$ (point de début d'enroulement sur la poulie 3) :

$$
\vec{V}(I,4/0)=\vec{V}(I,4/3)+\vec{V}(I,3/\text{câble})+\vec{V}(I,\text{câble}/0).
$$

Le centre $C$ est fixe dans le mouvement de 4 par rapport à 3. Comme $\vec\Omega_{4/3}=-\omega_3\vec y$, on obtient $\vec{V}(I,4/3) = -\omega_3\vec{y}\wedge R_3\vec{x}$. Ainsi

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
\begin{aligned}
2V &= R_1\omega_1,\\
V &= \frac{R_1}{2}\,\omega_1.
\end{aligned}
$$

Le sous-système « Mécanisme » équivaut donc à un tambour de rayon équivalent entraîné à la vitesse $\omega_w = \omega_1$ :

$$
\boxed{R_{eq} = \frac{R_1}{2}}
$$

### Q15
#### Solution
Les $n$ suspensions (ressorts et amortisseurs) sont en parallèle entre la table 4 et l'ensemble 5, donc les raideurs et coefficients s'ajoutent :

$$
\boxed{\begin{aligned}
k_T &= n\,k,\\
\lambda_T &= n\,\lambda.
\end{aligned}}
$$

### Q16
#### Solution
**Première équation** : équilibre de l'ensemble 5 seul, suspendu sans action du sol ($F_{sol} = 0$) ; forces : poids $-M_K g\vec{z}$ et action des ressorts sur 5, $-k_T(\Delta z_0 - \Delta z_e)\vec{z}$ (action-réaction avec celle sur 4) :

$$
\boxed{k_T(\Delta z_0 - \Delta z_e) = -M_K g}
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

### Q20
#### Solution
On applique le **théorème de l'énergie cinétique** dans le référentiel du châssis, supposé galiléen, à la chaîne d'entraînement du rotor aux poulies (réducteur, tambour et câble compris). Les actions de la table 4 et de l'ensemble 5 sont prises en compte dans le couple résistant $C_r$ via $\Delta F_w$ (annexe 5).

On additionne les énergies cinétiques des solides isolés, en incluant la translation des centres des poulies mobiles 3 et 3′ en plus des rotations. Les rapports de transmission et le roulement sans glissement permettent d'exprimer toutes les vitesses en fonction de $\omega_m$. On identifie alors $J_{eq}$ par

$$
E_c=\frac12 J_{eq}\omega_m^2.
$$

Le bilan de puissance s'écrit $\mathrm dE_c/\mathrm dt=(C_m-C_r-a\omega_m)\omega_m$, ce qui conduit à (v).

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
Le gain $K_{ihm}$ convertit la consigne de vitesse en une tension comparable à la tension de retour. La génératrice mesure la vitesse de la poulie 2. D'après l'annexe 5,

$$
\varepsilon_v=K_{ihm}V_c-K_{gen}\frac{2}{R_2}V.
$$

Pour que cet écart s'annule lorsque $V=V_c$, il faut

$$
\boxed{K_{ihm}=\frac{2K_{gen}}{R_2}}.
$$

### Q24
#### Solution
En poursuite, la figure 11 ne comporte pas de perturbation de couple ($C_r=0$). Avec $Q_m=H_4\Omega_m$, on a

$$
\Omega_m=H_5H_3H_2(H_1U_s-H_4\Omega_m).
$$

En regroupant les termes en $\Omega_m$, on obtient

$$
\boxed{H(p) = \frac{\Omega_m(p)}{U_s(p)} = \frac{H_1(p)H_2(p)H_3(p)H_5(p)}{1 + H_2(p)H_3(p)H_4(p)H_5(p)}}
$$

### Q25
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

### Q27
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

### Q29
#### Solution
Modifier $K_p$ (sans toucher à $T_i$) translate verticalement la courbe de gain de la BO de $20\log_{10}(K_p/K_{p0})$ sans changer la courbe de phase.

La marge de phase se mesure à la pulsation de coupure à 0 dB. Lire sur le DR3 la pulsation $\omega_{150}$ où la phase de la BO vaut $-150^\circ$ (marge de $30^\circ$). Le réglage limite qui place la coupure en $\omega_{150}$ est

$$
\boxed{K_{p,\mathrm{lim}} = K_{p0}\cdot 10^{-G_{dB}(\omega_{150})/20}}
$$

Pour $K_{p0}=1$, le DR3 donne $\omega_{150}\simeq 2{,}9\,\mathrm{rad/s}$ et $G_{dB}(\omega_{150})\simeq +11\,\mathrm{dB}$. La translation limite est donc de $-11$ dB, soit $K_{p,\mathrm{lim}}\simeq 10^{-11/20}\simeq 0{,}28$.

Pour tenir compte de la précision graphique, on inscrit **$K_p=0{,}25$** sur le DR3 en conservant $T_i=10$ s. La baisse de $12{,}04$ dB place le passage à 0 dB vers $2{,}76\,\mathrm{rad/s}$. On y lit une phase d'environ $-147^\circ$, soit une **marge de phase de $33^\circ$**.

### Q30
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
JOIN Forage f ON op.pieunumero = f.pieunumero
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
Il s'agit du **tri rapide**. La segmentation d'un tableau de taille $n$ coûte $\Theta(n)$. Pour le tri complet, des segments équilibrés donnent $\Theta(\log n)$ niveaux de coût total linéaire par niveau, soit **$\Theta(n\log n)$ au mieux**. Des pivots toujours extrêmes donnent un coût proportionnel à $n+(n-1)+\cdots+2$, soit **$\Theta(n^2)$ au pire**.

Pour la fonction `Tri` de l'annexe 4, **à $k$ fixé**, le meilleur cas est **$\Theta(n)$**. Si le premier pivot a exactement $k$ éléments à gauche, l'appel de droite est évité et il ne reste que $k$ éléments à traiter après le premier parcours. Le pire cas reste quadratique, par exemple pour une liste strictement croissante avec le premier élément comme pivot et $k\geq1$.

### Q37
#### Solution
Après `Segmentation`, les valeurs à gauche du pivot lui sont strictement inférieures et celles à droite lui sont supérieures ou égales. Si $\text{rang} \ge \text{gauche} + k$, le segment gauche contient au moins $k$ éléments tous inférieurs au pivot : **les $k$ plus petites distances sont entièrement dans la partie gauche**, il est donc inutile de trier la partie droite (`Tri(L, rang+1, droite, k)` est sauté). Le test évite ce tri inutile et accélère la recherche des $k$ plus proches voisins.

### Q38
#### Solution
Partie à compléter de `Segmentation` (partition en un seul parcours autour du pivot `p = L[gauche]`) :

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
#### Solution
On peut **approcher le bord supérieur par des maxima locaux**. Trier les mesures par vitesse de rotation $N$ croissante, puis regrouper les vitesses dans des intervalles étroits de même largeur. Dans chaque intervalle non vide, retenir le point mesuré de couple $C$ maximal. Relier ces points par ordre de vitesse croissante.

Le maximum est recalculé dans chaque intervalle, ce qui permet de conserver les décroissances et les creux de la figure 13. Des intervalles trop larges effacent ces détails, tandis que des intervalles trop fins laissent apparaître le bruit. Le tri coûte $O(n\log n)$ et le parcours qui suit est linéaire.

## Bilan

- **Partie I (stabilité)** : PFS sur la machine entière pour les réactions d'appui ($F_g$, $F_d$) ; basculement = annulation d'une réaction, critère $|r\cos\theta| < a$ et $b\% = 100|r\cos\theta|/a$ ; barycentre pour les contrepoids ($n_{cp,\min} = 3$).
- **Pression au sol.** Torseurs d'une répartition trapézoïdale ($p_g = Ay/L + B$), intégrations ($\int_{-L/2}^{L/2} y^2\,dy = L^3/12$), TMS/TRS pour le système (1), hypothèse $C = A$, formule de $p_{max}$, passage triangulaire si $p_{min} < 0$ ; complémentarité basculement (global) / pression (local) ; diagramme d'états avec gardes.
- **Partie II (asservissement)** : roulement sans glissement et composition des vitesses au point de contact ($V = R_3\omega_3$, $2V = R_1\omega_1$, $R_{eq} = R_1/2$) ; PFD sur table et barre, changement de variable pour éliminer la pesanteur, système (2), Laplace et identification de $H_6$, $H_7$ et $H_8$.
- **Modèle hydraulique** (5 équations, $H_1$ à $H_5$) ; adaptation de la consigne par $K_{ihm}=2K_{gen}/R_2$ ; FTBO/FTBF ; correcteur P (type 0, erreur statique non nulle) puis PI (type 1, erreur nulle) ; Bode du PI (cassure $1/T_i$) ; réglage de $K_p$ par la marge de phase de 30° à la pulsation de coupure.
- **Partie III (informatique)** : SQL (SELECT, sous-requête, JOIN, SUM) ; Python (dérivation discrète, `plt.plot(X, profondeur)` avec profondeur en ordonnée) ; tri rapide complet (pire $O(n^2)$, meilleur $O(n\log n)$), tri partiel de l'annexe 4 (meilleur cas linéaire à $k$ fixé), quicksort complété, distance euclidienne, enveloppe concave vs enveloppe supérieure par balayage.
