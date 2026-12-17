# CCINP MP — Sciences industrielles 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4ef58ed9f396df81359f5e42d4cef1fb54151a6f#diff-18149118ef9587a3ea392455c55371bb24ab2a0380cc0885fb774095b847c8bc) |

## Présentation du sujet

Épreuve de Sciences industrielles du concours CCINP, filière MP, session 2024 (épreuve MP7SI, mutualisée avec E3A-Polytech, durée 4 h). Le sujet (20 pages, annexes comprises, document réponse de 8 pages) porte sur le **robot Skypod** de la société Exotec, système automatisé de préparation de commandes en entrepôt : un robot à déplacement au sol (deux roues motrices) se soulève verticalement le long de racks (pignons sur chaînes) pour saisir et déposer des bacs.

Le sujet comporte **cinq parties indépendantes et 43 questions** :

- **Partie I — Déroulement d'une préparation de commande (Q1)** : lecture du diagramme d'état (figure 1 du document réponse) et tracé du chronogramme des ordres moteurs pour un scénario de prise de bac (étagère 1) ;
- **Partie II — Trajectoire au sol (Q2–Q8)** : cinématique du châssis à deux roues motrices (roulement sans glissement, différentiel), virage en trapèze de vitesse angulaire ;
- **Partie III — Sollicitation en mouvement vertical (Q9–Q16)** : énergie cinétique, inertie équivalente, théorème de l'énergie cinétique, couple moteur, puissance maximale (chaîne poulie-courroie + pignon-chaîne) ;
- **Partie IV — Asservissement de l'assiette (Q17–Q33)** : machine à courant continu (schéma-blocs, fonction de transfert), asservissement d'inclinaison à deux moteurs différentiels, diagrammes de Bode, correcteurs PI puis avance de phase ;
- **Partie V — Choix d'itinéraire (Q34–Q43, informatique commune)** : graphes en liste d'adjacence, stratégie gloutonne « position la plus proche », parcours en largeur avec obstacles dynamiques, reconstruction de trajet, complexité.

## Partie I — Déroulement d'une préparation de commande

### Q1
#### Solution
Scénario : prise d'un bac à l'étagère 1 (etag = 1, distance inter-étagères 40 cm). Seuils du diagramme d'état : alt_courante = etag·40 − 15 = 25 cm, etag·40 − 5 = 35 cm, etag·40 + 5 = 45 cm, puis 15 cm et 0. Durées : rentrée/sortie des bras et de la fourche = 2Δt ; consignes verticales GV = 5/Δt cm·s⁻¹ (soit 5 cm par pas de temps) et PV = GV/2 (2,5 cm par pas).

Chronogramme (M_RoueG = M_RoueD, M_BrasG = M_BrasD, M_PignonG = M_PignonD) :

| Intervalle | Durée | M_Roue | M_Bras | M_Pignon | M_Fourche | alt_courante | Événements capteurs |
|---|---|---|---|---|---|---|---|
| t0 → t1 | 1Δt | 0 | 0 | 0 | 0 | 0 | réception de pos_finale et etag à t0 |
| t1 → t3 | 2Δt | +Vmax | 0 | 0 | 0 | 0 | départ à t1, arrivée à pos_finale à t3 |
| t3 → t5 | 2Δt | 0 | +1 | 0 | 0 | 0 | Bras_rentré 1→0 à t3, Bras_sorti 0→1 à t5 |
| t5 → t10 | 5Δt | 0 | 0 | +GV | 0 | 0 → 25 cm | montée rapide |
| t10 → t14 | 4Δt | 0 | 0 | +PV | 0 | 25 → 35 cm | montée lente (prise) |
| t14 → t16 | 2Δt | 0 | 0 | 0 | +1 | 35 cm | Fourche_rentrée 1→0 à t14, Fourche_sortie 0→1 à t16 |
| t16 → t20 | 4Δt | 0 | 0 | +PV | 0 | 35 → 45 cm | montée lente de saisie (bac soulevé) |
| t20 → t22 | 2Δt | 0 | 0 | 0 | −1 | 45 cm | Fourche_sortie 1→0 à t20, Fourche_rentrée 0→1 à t22 |
| t22 → t28 | 6Δt | 0 | 0 | −GV | 0 | 45 → 15 cm | descente rapide |
| t28 → t34 | 6Δt | 0 | 0 | −PV | 0 | 15 → 0 | descente lente, alt = 0 à t34 |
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

Durées justifiées par distance/vitesse : montée rapide 25 cm à 5 cm/Δt = 5Δt ; phases lentes 10 cm à 2,5 cm/Δt = 4Δt ; descente rapide 30 cm à 5 cm/Δt = 6Δt ; descente lente 15 cm à 2,5 cm/Δt = 6Δt.

## Partie II — Trajectoire du robot en phase de déplacement au sol

Rappels de paramétrage : R0 galiléen (y0 verticale ascendante) ; R1 lié au châssis 1, rotation θ10 autour de y0, V(O1 ∈ 1/0) = V(t) x1 ; roues 2 (gauche, centre A) et 3 (droite, centre B) en pivot d'axe (A, z1) et (B, z1), rayon R = 20 mm, AO1 = O1B = L/2. Roulement sans glissement en I et J.

### Q2
#### Solution
Champ des vitesses : V(I ∈ 1/0) = V(O1 ∈ 1/0) + Ω(1/0) ∧ O1I avec O1I = −(L/2) z1 − R y1 et Ω(1/0) = ω10 y1, d'où :

$$
\vec{V}(I \in 1/0) = \left(V(t) - \frac{L}{2}\,\omega_{10}(t)\right)\vec{x_1}
$$

et, la roue 2 tournant autour de (A, z1) : V(I ∈ 2/1) = ω21 z1 ∧ (−R y1) = R ω21 x1.

Le roulement sans glissement en I, V(I ∈ 2/0) = 0 = V(I ∈ 1/0) + V(I ∈ 2/1), donne :

$$
\boxed{V(t) = \frac{L}{2}\,\omega_{10}(t) - R\,\omega_{21}(t)}
$$

### Q3
#### Solution
Même raisonnement en J, avec O1J = +(L/2) z1 − R y1 : V(J ∈ 1/0) = (V + (L/2) ω10) x1 et V(J ∈ 3/1) = R ω31 x1. Le roulement sans glissement en J donne :

$$
\boxed{V(t) = -\frac{L}{2}\,\omega_{10}(t) - R\,\omega_{31}(t)}
$$

### Q4
#### Solution
En soustrayant les deux relations (Q2 − Q3) : L ω10 = R(ω21 − ω31), donc :

$$
\boxed{\omega_{10}(t) = \frac{R}{L}\big(\omega_{21}(t) - \omega_{31}(t)\big)}
$$

et en reportant dans Q2 :

$$
\boxed{V(t) = -\frac{R}{2}\big(\omega_{21}(t) + \omega_{31}(t)\big)}
$$

### Q5
#### Solution
Trajectoire rectiligne ⇔ ω10 = 0 ⇔ (Q4) ω21 = ω31 =: ωmoy. Alors V = −R ωmoy, soit :

$$
\omega_{moy} = -\frac{V}{R}
$$

$$
\boxed{\omega_{moy} = -\frac{2}{0{,}020} = -100\ \text{rad}\cdot\text{s}^{-1}}
$$

Le signe correspond à une rotation horaire sur la figure 8, avec les vitesses angulaires comptées suivant $\vec z_1$. La vitesse de rotation en valeur absolue est de 100 rad/s.

### Q6
#### Solution
On dérive la relation de Q4 et on utilise $\dot\omega_{31}=-\dot\omega_{21}$.

$$
\boxed{\dot\omega_{10}(t) = \frac{R}{L}\big(\dot\omega_{21}(t)-\dot\omega_{31}(t)\big) = \frac{2R}{L}\,\dot\omega_{21}(t)}
$$

### Q7
#### Solution
Le virage de 90° vers la gauche correspond à l'aire sous ω10(t) : ∫ω10 dt = π/2. Avec le profil en trapèze de la figure 9 (phases 1 et 3 symétriques, de norme d'accélération γ10, t1 = 0) :

$$
\begin{aligned}
t_2 - t_1 &= \frac{\omega_{10max}}{\gamma_{10}},\\
t_4 - t_3 &= \frac{\omega_{10max}}{\gamma_{10}}.
\end{aligned}
$$

$$
\frac{\pi}{2} = \omega_{10max}\,(t_3 - t_2) + \frac{\omega_{10max}^2}{\gamma_{10}}
$$

d'où, avec t1 = 0 :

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
#### Solution
La figure 10 montre que **le virage occupe moins de place** quand $\omega_{10\max}$ passe de 0,5 à 3 rad/s. L'amplitude du déplacement suivant chacun des axes passe d'environ 4,1 m à 1,2 m.

À échelle normalisée (figure 11), **la trajectoire s'écarte davantage du quart de cercle** quand $\omega_{10\max}$ augmente. En effet, la vitesse d'avance reste constante d'après Q4 et Q6. La courbure $\omega_{10}/V$ n'est constante que sur le palier. À $\gamma_{10}$ fixé, les rampes durent chacune $\omega_{10\max}/\gamma_{10}$ et le palier raccourcit d'après Q7.

## Partie III — Sollicitation du robot en mouvement vertical

### Q9
#### Solution
Les centres d'inertie des pièces se déplacent à la vitesse $v_a\vec y_0$. À l'énergie de translation de l'ensemble s'ajoutent, par le théorème de König, les énergies de rotation des deux arbres moteurs et des deux arbres de transmission. Les vitesses opposées donnent les mêmes carrés. $J_m$ inclut la poulie motrice et $J_5$ la poulie réceptrice et les deux pignons d'un arbre.

$$
\boxed{E_c(S/\mathcal R_0) = \frac{1}{2}\,m_S\,v_a^2 + J_m\,\omega_{m1}^2 + J_5\,\omega_{51}^2}
$$

### Q10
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
#### Solution
La puissance extérieure du poids vaut $-m_S g v_a=m_S g R_p r\,\omega_{m1}$. Celle des chaînes fixes est nulle, car les points de contact des pignons ont une vitesse nulle dans $\mathcal R_0$.

Les couples moteurs et leurs vitesses relatives changent simultanément de signe d'un moteur à l'autre. Leur puissance intérieure totale vaut $2C_m\omega_{m1}$. Les couples de frottement sont algébriques et fournissent $C_f\omega_{51}+C'_f\omega_{5'1}=(C_f-C'_f)r\,\omega_{m1}\leq 0$. Les autres liaisons sont parfaites. Ainsi,

$$
\boxed{\mathcal P_{\mathrm{ext}}+\mathcal P_{\mathrm{int}}
=\left[2C_m+m_S g R_p r+(C_f-C'_f)r\right]\omega_{m1}.}
$$

### Q13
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

### Q14
#### Solution
Le tableau 3 donne $r=1$ et $R_p=0{,}038\,\mathrm m$. On a donc $\dot\omega_{m1}=-\dot v_a/R_p$. Les rampes de la figure 15 ont une pente de module $2/2=1\,\mathrm{m\,s^{-2}}$. Le DR2 comporte les paliers suivants, en $\mathrm{rad\,s^{-2}}$ (l'unité imprimée sur l'axe est celle d'une vitesse).

| Intervalle (s) | 0 à 2 | 2 à 8 | 8 à 12 | 12 à 18 | 18 à 20 |
|---|---:|---:|---:|---:|---:|
| $\dot\omega_{m1}$ | −26,3 | 0 | +26,3 | 0 | −26,3 |

La pente de $v_a$ reste la même lors de l'inversion du mouvement à $t_3=10\,\mathrm s$.

### Q15
#### Solution
Le couple $C_f$ s'oppose à $\omega_{51}=-v_a/R_p$. On trace sur le DR3 un palier à **+1 N·m** en montée ($0<t<10\,\mathrm s$), puis à **−1 N·m** en descente ($10<t<20\,\mathrm s$). Le modèle ne précise pas sa valeur à vitesse nulle.

### Q16
#### Solution
Le tableau 4 donne le plus grand module du couple, $17\,\mathrm{N\,m}$, sur la première phase. Le module de la vitesse atteint sa valeur maximale en fin de phase. Le couple et la vitesse angulaire sont alors tous deux négatifs, donc leur produit est positif. En descente, la puissance mécanique des moteurs est négative.

Juste avant $t_1=2\,\mathrm s$, la puissance maximale fournie par **un moteur** vaut

$$
\boxed{\mathcal P_{\max}=(-17)\left(-\frac{2}{0{,}038}\right)\,\mathrm W
\simeq 895\,\mathrm W.}
$$

**Le moteur envisagé convient** puisque cette puissance est inférieure à 1 000 W. Les deux moteurs fournissent au total environ 1,79 kW, sous la limite de 2 000 W de l'exigence 1.3.3 (annexe 2).

## Partie IV — Asservissement de l'assiette du robot

**IV.1 — Modélisation de la motorisation.** Machine à courant continu : um = e + Rm im + Lm dim/dt ; e = Ke ωm1 ; Cm = Kc im ; Jeq dωm1/dt = Cm − Cr − Cf.

### Q17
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

### Q19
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
#### Solution
La projection de $\overrightarrow{O_gO_d}=L\vec x_r$ sur la verticale donne $h_d-h_g=L\sin\alpha\simeq L\alpha$. Une inclinaison positive correspond au côté droit plus haut. Le comparateur des altitudes porte donc **+ sur $h_d$ et − sur $h_g$**.

Le gain $1/L$ fournit $\alpha$. Le comparateur d'entrée forme ensuite $\varepsilon=\alpha_c-\alpha$ et le correcteur fournit $\varepsilon_c=C_{orr}\varepsilon$.

### Q22
#### Solution
Sur la figure 19, les entrées de $H_m$ sont $-K_{adapt}\varepsilon_c-U_v-P_d$ à droite et $-K_{adapt}\varepsilon_c+U_v-P_g$ à gauche. L'intégration des vitesses angulaires est suivie du gain $-R_p$ à droite et $+R_p$ à gauche. On obtient donc, en omettant l'argument $p$ des signaux,

$$
\boxed{\begin{aligned}
h_d(p)&=\frac{R_p}{p}H_m(p)\big(K_{adapt}\varepsilon_c+U_v+P_d\big),\\
h_g(p)&=\frac{R_p}{p}H_m(p)\big(-K_{adapt}\varepsilon_c+U_v-P_g\big).
\end{aligned}}
$$

### Q23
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
#### Solution
Diagrammes de Bode asymptotiques de Heq(p) = Keq/(p(1+τ1 p)(1+τ2 p)), τ2 > τ1 donc 1/τ2 < 1/τ1 :

- **Gain**. La première asymptote est $G_{\mathrm{dB}}=20\log_{10}(K_{eq}/\omega)$. Elle passe vers 19 dB à 1 rad/s et descend de 20 dB par décade. Prolonger les trois portions rectilignes du DR5 jusqu'à leurs intersections. À la première cassure, vers 10 à 12 rad/s, la pente passe à −40 dB par décade. À la seconde, vers 3 000 rad/s, elle passe à −60 dB par décade.
- **Phase**. Tracer les trois paliers à −90°, −180° et −270°, avec des sauts aux mêmes pulsations, respectivement $1/\tau_2$ et $1/\tau_1$.

### Q27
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
#### Solution
L'intégrateur du procédé est situé après l'entrée des perturbations. Le PI ajoute un intégrateur **en amont** de cette entrée et porte la boucle ouverte en **classe 2**. Pour la perturbation de Q25, on obtient

$$
p\varepsilon(p)=-\frac{D_0}{2K_{adapt}}\,
\frac{1}{1/H_{eq}(p)+C_{orr}(p)}.
$$

Comme le gain du PI tend vers l'infini en basse fréquence, l'erreur permanente due à cette perturbation est nulle une fois la boucle stabilisée. La poursuite d'un échelon reste exacte. Le PI introduit un retard de phase, ce qui laisse à traiter la marge de phase.

### Q29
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
#### Solution
Après compensation du pôle dominant, la marge de phase reste insuffisante au niveau de ω0dB (exigence 75°) : on ajoute un correcteur à **avance de phase** (1 + aTav p)/(1 + Tav p), a > 1, qui apporte un gain de phase ϕmax > 0 autour de ωmax = 1/(Tav√a) sans modifier le gain en basse fréquence (donc sans dégrader l'erreur statique nulle ni le rejet des perturbations).

### Q31
#### Solution
On centre l'avance maximale sur $\omega_{\max}=20\,\mathrm{rad\,s^{-1}}$. La figure 21 donne une phase voisine de $-177^\circ$ à cette pulsation. Pour dépasser 75° de marge, la phase totale doit dépasser $-105^\circ$. Il faut donc apporter un peu plus de 72° avec cette lecture arrondie.

L'annexe 1 donne $\sin\phi_{\max}=(a-1)/(a+1)$, soit

$$
\boxed{a = \frac{1 + \sin\phi_{max}}{1 - \sin\phi_{max}}}
$$

Pour 72°, le seuil est $a\simeq39{,}86$. On peut donc choisir **$a=40$**, ce qui donne environ 72,03° d'avance.

L'arrondi $T_i=0{,}10\,\mathrm s$ explique la lecture de la figure 21. En Q29, avant simplification, la phase à 20 rad/s est, en degrés,

$$
-180^\circ+\arctan(20T_i)-\arctan(20\tau_1)-\arctan(20\tau_2)
\simeq-176{,}5^\circ.
$$

Avec la compensation exacte de Q29, la phase serait $-180^\circ-\arctan(20\tau_1)\simeq-180{,}38^\circ$. Ce modèle demanderait $a>60{,}8$ environ. Pour la suite, on retient le réglage issu de la figure 21.

### Q32
#### Solution
D'après l'annexe 1, ωmax = 1/(Tav√a), donc avec ωmax = 20 rad/s :

$$
\boxed{T_{av}=\frac{1}{20\sqrt{40}}\,\mathrm s\simeq 7{,}9\,\mathrm{ms}.}
$$

### Q33
#### Solution
On retient **$K_p\simeq3{,}5$** sur la figure 22. L'échelon de 5° est appliqué à 0,20 s. Les exigences temporelles observables de l'annexe 2 sont les suivantes.

- **Dépassement maximal**. La crête est voisine de 5,48°, soit $(5{,}48-5)/5\simeq9{,}6\,\%$, sous la limite de 10 %. Pour $K_p=4$, elle dépasse 5,5°.
- **Temps de réponse à 5 %**. La courbe rentre définitivement entre 4,75° et 5,25° vers 0,29 s, soit environ 0,09 s après l'échelon. L'exigence de moins de 0,1 s est respectée. Pour $K_p=3$, la réponse dépasse encore 5,25° à 0,30 s.
- **Erreur statique**. La convergence vers 5° est compatible avec une erreur finale nulle, prévue pour cette boucle stable avec intégration.

Cet essai de poursuite seul ne permet de mesurer ni les marges de stabilité, ni la bande passante en boucle ouverte, ni le rejet d'une perturbation.

## Partie V — Choix d'itinéraire d'un robot (informatique commune)

Graphe non orienté, arêtes toutes de longueur 1, sommets = positions (ligne, colonne) sur un quadrillage, liste d'adjacence `graph : dict[tuple[int,int], list[tuple[int,int]]]`. Pas de temps = 1 entre deux positions voisines. `position_skypod(tk)` renvoie le dictionnaire des positions indisponibles à l'instant tk (clés = positions, valeurs = nom du robot).

### Q34
#### Solution
`sqrt` appartient au module `math` : il faut `from math import sqrt` (ou `import math` puis `math.sqrt`). La distance euclidienne entre (i1, j1) et (i2, j2) est √((i1−i2)² + (j1−j2)²) :

```python
from math import sqrt

def distance(som1: tuple[int, int], som2: tuple[int, int]) -> float:
    """Renvoie la distance euclidienne entre les deux positions som1 et som2."""
    return sqrt((som1[0] - som2[0])**2 + (som1[1] - som2[1])**2)
```

### Q35
#### Solution
```python
def voisin_dispo(G: dict[tuple[int, int], list[tuple[int, int]]],
                 sommet: tuple[int, int],
                 pos_indispo: dict[tuple[int, int], str]) -> list[tuple[int, int]]:
    """Renvoie les voisins de la position actuelle accessibles à t + 1.
    Les clés de pos_indispo sont les positions occupées à t + 1.
    """
    return [v for v in G[sommet] if v not in pos_indispo]
```

### Q36
#### Solution
```python
def voisin_suivant(ens_voisin: list[tuple[int, int]], Sarr: tuple[int, int]) -> tuple[int, int]:
    """Renvoie la position la plus proche de la position Sarr, au sens de la distance
    euclidienne, parmi les positions contenues dans la liste ens_voisin."""
    som_suivant = ens_voisin[0]
    for s in ens_voisin:
        if distance(s, Sarr) < distance(som_suivant, Sarr):
            som_suivant = s
    return som_suivant
```

(à égalité de distance, la première position de la liste est conservée, le test étant strict.)

### Q37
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

### Q38
#### Solution
Notons $n$ le nombre de sommets, $m$ le degré maximal et $T=t_{\max}+1$ le nombre d'instants examinés en cas d'échec. La boucle peut effectuer $T$ tours, même si le robot reste bloqué. Au début du tour $t$, la liste `chemin` contient au plus $\min(n,t+1)$ sommets, car elle ne contient aucune répétition.

Dans le modèle usuel d'accès aux dictionnaires en temps constant, `position_skypod` coûte $O(1)$ par hypothèse et `voisin_dispo` coûte $O(1+m)$. Chacun des $m$ voisins au plus peut imposer un parcours de toute la liste pour le test `v not in chemin`. La recherche du minimum coûte ensuite au plus $O(m)$ et l'ajout coûte $O(1)$ d'après le tableau 9.

On obtient donc la majoration dans le pire cas

$$
\boxed{O\!\left(T\big(1+m\min(n,T)\big)\right).}
$$

Pour $m\geq1$, on peut retenir la borne plus simple $O((t_{\max}+1)mn)$. Les attentes empêchent de borner le nombre de tours par $n$ seul.

### Q39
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
#### Solution
Signature et spécification complétées sur le DR7 :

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
#### Solution
C'est un **parcours en largeur modifié**. Les insertions en tête par `insert(0, ...)` et les retraits en fin par `pop()` forment une file « premier entré, premier sorti ». La valeur initiale de `nbre_sommet` limite le traitement aux sommets du niveau temporel courant. Les nouveaux voisins libres à $t+1$ et les sommets réinsérés pour réessayer un voisin bloqué ne seront traités qu'au tour suivant.

### Q43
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

## Bilan

- **Partie I (séquentiel)** : lire un diagramme d'état ; chronogramme construit par durée = distance/vitesse (GV = 5 cm/Δt, PV = 2,5 cm/Δt, bras/fourche 2Δt), seuils etag·40 − 15 / − 5 / + 5 (Q1).
- **Partie II (cinématique au sol)** : roulement sans glissement en chaque contact donnant ω10 = (R/L)(ω21 − ω31) et V = −(R/2)(ω21 + ω31) ; rectiligne : ωmoy = −V/R = −100 rad/s ; virage : $\dot\omega_{10}=(2R/L)\dot\omega_{21}$ ; profil en trapèze : t2 = ω10max/γ10, t3 = π/(2ω10max), t4 = t3 + ω10max/γ10 (Q2–Q8).
- **Partie III (montée verticale, Q9–Q16)**. Avec $r=R_m/R_r$, la vitesse vaut $v_a=-R_p r\,\omega_{m1}$ et l'inertie équivalente vaut $J_{eq}=2J_m+(m_S R_p^2+2J_5)r^2$. Le bilan de puissance donne $C_m=(J_{eq}\dot\omega_{m1}-m_SgR_p r)/2-C_f r$ pour des frottements de même module. La puissance maximale de 895 W par moteur reste inférieure à 1 000 W.
- **Partie IV (asservissement d'assiette, Q17–Q33)**. Les réactions dépendent du décentrage rapporté à $L+2R_p$. La boucle ouverte sans correction est de classe 1 et d'ordre 3, avec $\tau_1\simeq0{,}335\,\mathrm{ms}$ et $\tau_2\simeq85{,}2\,\mathrm{ms}$. Le PI porte la classe à 2. Les figures 21 et 22 conduisent à $a\simeq40$, $T_{av}\simeq7{,}9\,\mathrm{ms}$ et $K_p\simeq3{,}5$.
- **Partie V (informatique, Q34–Q43)**. Le choix glouton mène à six déplacements contre quatre pour un trajet optimal sans obstacle. Sa complexité est majorée par $O((t_{\max}+1)mn)$ pour $m\geq1$. Avec le blocage de (1,2), le parcours en largeur modifié donne un premier accès à (2,2) à $t=5$. La reconstruction restitue le pas d'attente en (0,2).
