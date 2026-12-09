# Centrale-Supélec MP — Sciences industrielles 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L'épreuve (4 h, calculatrice autorisée, 33 questions) porte sur l'insertion automatique d'une voiture dans une place en créneau. On établit d'abord les conditions de détection et la trajectoire du centre du train arrière. On étudie ensuite, sur une voiture radiocommandée à l'échelle $1/10$, la capacité de la direction à réaliser le braquage demandé. Les valeurs théoriques calculables sont distinguées des relevés expérimentaux dont les tracés manquent dans l'extraction.

## Partie I — Introduction

**I.A — Présentation générale.** Le système commande la direction ; le conducteur garde la maîtrise du sens de déplacement et de la vitesse.

**I.B — Problématique et organisation de l'étude.** L'objectif est de réussir **l'insertion en une fois**, et non de centrer définitivement le véhicule en une seule marche arrière. Une légère avance peut suivre l'insertion.

## Partie II — Détection de l'environnement et prédiction de la trajectoire de stationnement

**II.A — Détection et caractérisation d'une place libre (exigence 1.4)**

### Q1
#### Solution

Pour l'exigence **1.4**, il faut sonder le côté de la place pendant que la voiture la longe : les capteurs latéraux **$a$ et $c$**, côté passager dans la configuration représentée, peuvent y participer. Le capteur **$a$ seul** est utilisé dans la suite.

Pour l'exigence **1.6.1**, tout obstacle détecté dans la zone balayée par la voiture peut justifier une alerte : **les huit capteurs** $a,b,c,d,a',b',c',d'$ peuvent contribuer, notamment les capteurs arrière pendant le recul.

### Q2
#### Solution

À vitesse de détection constante et positive, la longueur entre les deux ruptures du signal vaut $L=V_d(T_b-T_a)$. L'exigence impose $L\geq L_v+2\times 0{,}50\,\mathrm m$. Par conséquent :

$$\boxed{\Delta T_p\geq \frac{L_v+1{,}00\,\mathrm m}{V_d}}$$

### Q3
#### Solution

La portée correspondant à l'écho est $V_sT_e/2$. Devant le véhicule déjà garé, elle vaut $D$ ; au fond de la place, elle vaut $D+e$. En notant $T_{e,\max}$ le maximum utile entre $T_a$ et $T_b$, on obtient $e=V_sT_{e,\max}/2-D$. Ainsi, $e\geq e_v+0{,}15\,\mathrm m$ équivaut à :

$$\boxed{T_{e,\max}\geq \frac{2(D+e_v+0{,}15\,\mathrm m)}{V_s}}$$

Ici $V_s=340\,\mathrm{m\,s^{-1}}$.

**II.B — Trajectoire à suivre pour le stationnement (exigence 1.2)**

**II.B.1 — Caractérisation de la trajectoire à suivre**

### Q4
#### Solution

- **Véhicule :** $e_v$, $L_F$ et, pour la validation de la place, $L_v$ sont connus par construction.
- **Environnement détecté :** les portées donnent $D$ et $e$ ; les fronts de détection, associés à $V_d$, donnent $L$ et permettent de repérer $A$ et $B$. La position de départ par rapport à ces repères s'obtient par suivi du déplacement.
- **Objectifs de position finale :** $L_a$ et $d_r$ ne sont pas des dimensions du véhicule. Ils doivent être compatibles avec la construction et respecter $L_a\geq0{,}20\,\mathrm m$ et $d_r\geq0{,}15\,\mathrm m$.

$O$ est sur la droite de recul initiale, à la hauteur de $B$. Pour définir les arcs, **il reste à placer le raccord $P$ et à calculer le rayon commun $R$** ; les centres $O_1$ et $O_2$ en résultent.

### Q5
#### Solution

Dans $R_0$, l'abscisse finale du centre du train arrière est $x_f=L-L_a-L_F$. Le bord de la place côté trottoir est à l'ordonnée $e_v/2+D+e$ ; le centre du train arrière en est finalement distant de $d_r+e_v/2$. Il en résulte $y_f=D+e-d_r$.

La symétrie centrale de centre $P$ échange $O_1$ et $O_2$, ainsi que $O$ et $F_f$. Donc $P$ est le milieu de $[OF_f]$ :

$$\boxed{x_p=\frac{L-L_a-L_F}{2}}$$

$$\boxed{y_p=\frac{D+e-d_r}{2}}$$

### Q6
#### Solution

Le rayon $O_1P$ fait un angle de $-45^\circ$ avec $\vec x_0$, donc $x_p=R\cos45^\circ$. D'après Q5 :

$$\boxed{R=\frac{L-L_a-L_F}{\sqrt{2}}}$$

La même construction impose $y_f=(2-\sqrt{2})R$. Les deux jeux finaux ne peuvent donc pas être fixés arbitrairement : il faut que $D+e-d_r=(\sqrt{2}-1)(L-L_a-L_F)$.

**II.B.2 — Simulation et validation de la trajectoire à suivre**

### Q7
#### Solution

$O_1$ a pour coordonnées $(0,R)$. Le vecteur $\overrightarrow{O_1O_2}$, de longueur $2R$, est incliné de $-45^\circ$. Ainsi $O_2$ a pour coordonnées $(\sqrt{2}R,(1-\sqrt{2})R)$. En prenant $\theta_2$ depuis $\vec x_0$ jusqu'au rayon $\overrightarrow{O_2F}$ :

$$\boxed{x=\sqrt{2}R+R\cos\theta_2}$$

$$\boxed{y=(1-\sqrt{2})R+R\sin\theta_2}$$

De $P$ à $F_f$, **$\theta_2$ décroît de $3\pi/4$ à $\pi/2$**.

### Q8
#### Solution

L'exigence **1.4** est une condition d'entrée de la simulation : la place est choisie compatible en longueur et en largeur. La validation porte sur la **carrosserie**, pas seulement sur $F$ :

- **1.5 :** en position finale, le véhicule est contenu dans la place. On compare le jeu derrière le pare-chocs à $0{,}20\,\mathrm m$ et celui du flanc côté trottoir à $0{,}15\,\mathrm m$. Pour le véhicule final parallèle, ces jeux sont respectivement $L-x_f-L_F$ et $D+e-y_f$.
- **1.6.3 :** pendant l'insertion, l'enveloppe balayée par le véhicule ne doit couper aucun obstacle, notamment au passage du coin du véhicule garé en $B$.

Le sujet indique que cette simulation valide la trajectoire pour le cas choisi. L'extrait ne permet pas de relever des jeux numériques sur les contours de la figure 8.

**II.C — Direction du véhicule**

### Q9
#### Solution

Le véhicule tourne autour de $O_1$ pendant la phase 1. Les données donnent $\overrightarrow{CO_1}=L_t\vec x_v+(R-e_t)\vec y_v$. Le champ des vitesses s'écrit $\vec V_{C,V/R_1}=\dot\theta_1\vec z_0\times\overrightarrow{O_1C}$, d'où :

$$\boxed{\vec V_{C,V/R_1}=\dot\theta_1\big[(R-e_t)\vec x_v-L_t\vec y_v\big]}$$

### Q10
#### Solution

Les composantes de $v\vec x_r$ sont $v\cos\alpha$ et $v\sin\alpha$ dans la base du véhicule. Leur rapport, pris dans l'ordre composante transversale sur composante longitudinale, donne :

$$\boxed{\tan\alpha_{c1}=-\frac{L_t}{R-e_t}}$$

Pour $R>e_t$, **$\alpha_{c1}=-\arctan[L_t/(R-e_t)]$** dans la convention de la figure 9.

### Q11
#### Solution

Posons $\beta=|\alpha_{c1}|$, $t_1=t_0+\Delta T_0$, $t_2=t_1+\Delta T_1$ et $t_3=t_2+\Delta T_1$. La consigne idéale est nulle en recul rectiligne, vaut $-\beta$ sur $C_1$, puis $+\beta$ sur $C_2$ par symétrie. On peut remettre les roues droites à la fin :

```text
αc
+β                           ┌─────────┐
 0       ──────────┐         │         └─────→ t
−β                 └─────────┘
         t0        t1        t2        t3
```

La première durée est $\Delta T_0=F_0O/v$. Le rayon parcouru par $C$ sur le premier virage vaut $\sqrt{(R-e_t)^2+L_t^2}$. Pour la vitesse $v$ définie **en $C$**, la durée d'un arc est donc :

$$\boxed{\Delta T_1=\frac{\pi}{4v}\sqrt{(R-e_t)^2+L_t^2}}$$

## Partie III — Modélisation de la commande de direction et validation des performances

**III.A — Modélisation de la direction du véhicule radio commandé**

**III.A.1 — Étude structurelle de la direction du véhicule radio commandé**

### Q12
#### Solution

| Repère de la figure 11 | Identification |
|---|---|
| 1 | Hacheur : modulation de l'énergie électrique. |
| 2 | Moteur à courant continu : conversion en énergie mécanique. |
| 3 | Réducteur du servomoteur : adaptation de vitesse et de couple. |
| 4 | Transmission de direction : bras, tige et bielles jusqu'aux fusées. |
| 5 | Sortie mécanique du servomoteur : rotation du bras en sortie de réducteur, de position angulaire $\alpha_1$. C'est la grandeur prélevée pour le retour. |
| 6 | Potentiomètre : acquisition de $\alpha_1$ sous forme de tension. |
| 7 | Microcontrôleur : traitement de la consigne et de la mesure, élaboration des ordres. |

**III.A.2 — Commande angulaire des roues directrices**

**a) Modélisation de la transmission de la direction et détermination de $H_t(p)$**

### Q13
#### Solution

La fermeture $\overrightarrow{AB}+\overrightarrow{BC}+\overrightarrow{CD}=\overrightarrow{AD}$ projetée sur $\vec y$ donne :

$$l_1\sin\alpha_1+b\sin\alpha_2+(a-l_1)\sin\alpha_3=b$$

Avec $\sin\alpha_2\simeq1$, les termes en $b$ s'éliminent. Dans cette approximation, $\sin\alpha_3=k\sin\alpha_1$ avec :

$$\boxed{k=-\frac{l_1}{a-l_1}}$$

### Q14
#### Solution

Sur le domaine utile $-45^\circ\leq\alpha_3\leq0$, l'approximation proposée est une droite passant par la position neutre. **$K_{31}$ est sa pente négative**, sans dimension :

$$K_{31}\simeq\frac{\Delta\alpha_3}{\Delta\alpha_1}$$

Si $\alpha_1^*$ est l'abscisse du point de la courbe d'ordonnée $-45^\circ$, l'estimation par les extrémités vaut $-45^\circ/\alpha_1^*$. La pente à l'origine du modèle de Q13 vaut $k$. Le trait de la figure 15 n'est pas reproduit : les graduations seules ne déterminent pas la valeur numérique de la pente ajustée.

**b) Comportement dynamique de la direction et modélisation du servomoteur**

### Q15
#### Solution

Dans le référentiel du châssis, le bilan pour $\Sigma$ est le suivant.

| Classe | Action | Puissance et justification |
|---|---|---|
| Extérieure | Couple moteur sur le rotor | $C_m\omega_m=C_m\dot\alpha_1/K_r$ ; le stator est lié au bâti. |
| Extérieure | Couple visqueux sur le bras 1 | $-f\dot\alpha_1^2$ ; couple opposé à la vitesse. |
| Extérieures | Poids des solides | Zéro : les centres de masse ne se déplacent pas verticalement. |
| Extérieures | Liaisons parfaites au châssis, dont pivots des renvois, des fusées, supports d'axes | Zéro : bâti fixe et mouvements permis sans frottement dans ces liaisons. |
| Extérieures | Actions du sol sur les pneus | Absentes : essai hors sol. |
| Intérieures | Liaisons entre solides de $\Sigma$, y compris transmission et engrènements idéaux | Pour chaque paire, la somme des deux puissances est nulle : la liaison parfaite ne dissipe pas de puissance dans le mouvement relatif. |

Il reste :

$$\boxed{\frac{\mathrm d E_c(\Sigma/0)}{\mathrm dt}=\frac{C_m}{K_r}\dot\alpha_1-f\dot\alpha_1^2}$$

### Q16
#### Solution

$D$ est fixe et $\overrightarrow{DE}=l_3\vec y_3$. On a $\dot\alpha_3=K_{31}\dot\alpha_1$. Le produit $\dot\alpha_3\vec z\times\overrightarrow{DE}$ donne la vitesse de $E$ sur 3 ; la liaison en $E$ impose la même vitesse sur 5 :

$$\boxed{\vec V_{E,3/0}=\vec V_{E,5/0}=-l_3K_{31}\dot\alpha_1\vec x_3}$$

### Q17
#### Solution

$J_m$ est déjà rapporté à la sortie du servomoteur. Le solide 5 est en translation à la vitesse de $E$. Les ensembles 6 et $6'$ tournent chacun autour d'un axe fixe à la vitesse angulaire de module $|\lambda\dot\alpha_1|$. Ainsi :

$$\begin{aligned}
E_c(S/0)&=\tfrac12 J_m\dot\alpha_1^2,\\
E_c(5/0)&=\tfrac12 m_5l_3^2K_{31}^2\dot\alpha_1^2,\\
E_c(6/0)&=\tfrac12 J_6\lambda^2\dot\alpha_1^2,\\
E_c(6'/0)&=\tfrac12 J_6\lambda^2\dot\alpha_1^2.
\end{aligned}$$

### Q18
#### Solution

Les autres solides étant d'inertie négligeable, la somme des quatre énergies vaut $E_c(\Sigma/0)=J_{\rm eq}\dot\alpha_1^2/2$, avec :

$$\boxed{J_{\rm eq}=J_m+m_5l_3^2K_{31}^2+2J_6\lambda^2}$$

**c) Identification du servomoteur**

### Q19
#### Solution

Notons $\tau_s$ la valeur de $\tau_m$ **pour le servomoteur seul**. Une fois l'exponentielle éteinte, la tension suit l'asymptote $u_{\rm as}(t)=s(t-\tau_s)$, de pente $s=K_mK_cK_ru_0$. Si son équation lue est $st+b_0$ :

$$\boxed{K_m=\frac{s}{K_cK_ru_0}}$$

$$\boxed{\tau_s=-\frac{b_0}{s}}$$

La valeur de $K_m$ donnée ultérieurement est **$256\,\mathrm{rad\,s^{-1}\,V^{-1}}$**, soit une pente attendue de $6{,}72\,\mathrm{V\,s^{-1}}$ pour $u_0=3\,\mathrm V$. Le tracé de la figure 17 manque : l'intersection de l'asymptote avec l'axe des temps, donc la valeur numérique de $\tau_s$, ne se lit pas dans l'extrait.

### Q20
#### Solution

D'après les relations d'identification fournies :

$$\boxed{k_e=\frac{1}{K_m}\simeq3{,}91\times10^{-3}\,\mathrm{V\,s\,rad^{-1}}}$$

$$\boxed{RJ_m=\tau_s k_e^2=\frac{\tau_s}{K_m^2}}$$

En unités SI, $RJ_m$ en $\Omega\,\mathrm{kg\,m^2}$ vaut $1{,}53\times10^{-5}$ fois la valeur de $\tau_s$ en secondes. L'application numérique complète dépend de Q19.

### Q21
#### Solution

Rotor bloqué, $\omega_m=0$, donc la force contre-électromotrice est nulle. À conditions initiales nulles, $(R+Lp)I(p)=U_m(p)$, soit :

$$\boxed{\frac{I(p)}{U_m(p)}=\frac{1/R}{1+(L/R)p}}$$

### Q22
#### Solution

Soit $i_\infty$ le courant de palier et $\tau_e$ l'instant où le courant atteint $(1-e^{-1})i_\infty$ à partir de l'application de l'échelon. Pour $u_0=3\,\mathrm V$ :

$$\begin{aligned}
R&=\frac{u_0}{i_\infty},\\
L&=R\tau_e,\\
J_m&=\frac{\tau_s}{RK_m^2}.
\end{aligned}$$

Les unités sont respectivement $\Omega$, $\mathrm H$ et $\mathrm{kg\,m^2}$ ; l'abscisse de la figure 18 est en **millisecondes**. Ni le palier ni le passage à $63{,}2\ \%$ ne sont transcrits. Les graduations ne suffisent donc pas à chiffrer $R$, $L$ et $J_m$.

**III.A.3 — Modèle global et performances de la commande sans correction**

### Q23
#### Solution

L'écart au comparateur est $\varepsilon=(K_a\alpha_c-K_c\alpha)/\lambda$. Pour qu'il soit nul quand les deux angles sont égaux, quelle que soit la consigne constante, il faut :

$$\boxed{K_a=K_c=1{,}05\,\mathrm{V\,rad^{-1}}}$$

### Q24
#### Solution

Les facteurs $\lambda$ et $1/\lambda$ se compensent dans le transfert consigne-sortie. Avec $C(p)=1$ et $g=K_cK_rK_m$ :

$$H(p)=\frac{K_aK_rK_m}{\tau_mp^2+p+g}$$

C'est un **deuxième ordre** de forme $H_0/(1+2\xi p/\omega_0+p^2/\omega_0^2)$, dont les paramètres sont :

$$\begin{aligned}
H_0&=K_a/K_c=1,\\
g&=2{,}24\,\mathrm{s^{-1}},\\
\omega_0&=\sqrt{g/\tau_m}\simeq8{,}64\,\mathrm{rad\,s^{-1}},\\
\xi&=\frac{1}{2\sqrt{g\tau_m}}\simeq1{,}93.
\end{aligned}$$

Avec $\tau_m=0{,}030\,\mathrm s$ et $p$ exprimé en $\mathrm{s^{-1}}$ :

$$\boxed{H(p)\simeq\frac{1}{1+0{,}446p+0{,}0134p^2}}$$

### Q25
#### Solution

Le système est stable et son gain statique vaut 1 : **l'erreur permanente pour un échelon est nulle**. Comme $\xi>1$ et que le numérateur est constant, la réponse indicielle est apériodique et monotone : **aucun dépassement**. Les deux critères demandés sont respectés par le modèle.

### Q26
#### Solution

Les pôles théoriques valent environ $-2{,}41\,\mathrm{s^{-1}}$ et $-30{,}9\,\mathrm{s^{-1}}$. La réponse à l'échelon atteint $95\ \%$ de sa valeur finale vers **$1{,}27\,\mathrm s$** : la limite de $0{,}4\,\mathrm s$ n'est pas tenue.

La confrontation visée par la figure 19 conduit à retenir le modèle comme représentation du comportement hors sol pour la synthèse, **avec une réponse non corrigée trop lente**. Le contrôle expérimental consiste à comparer allure, palier et instant de passage à $0{,}95\,\pi/4$ si l'essai est précis. Le degré de superposition des courbes et le temps expérimental ne sont pas mesurables dans l'extrait.

## Partie IV — Amélioration des performances – choix d'une correction de la commande

**IV.A — Amélioration et correction du modèle de l'asservissement en position des roues**

### Q27
#### Solution

On emploie ici les paramètres propres à la partie IV : $K=2{,}2\,\mathrm{rad\,V^{-1}\,s^{-1}}$ et $\tau=0{,}015\,\mathrm s$. En retour unitaire :

$$H(p)=\frac{KK_p}{\tau p^2+p+KK_p}$$

L'amortissement vaut $\xi=1/(2\sqrt{\tau KK_p})$. La réponse la plus rapide sans dépassement est obtenue à l'amortissement critique $\xi=1$, d'où :

$$\boxed{K_p=\frac{1}{4K\tau}\simeq7{,}58\,\mathrm{V\,rad^{-1}}}$$

### Q28
#### Solution

Au réglage critique, $H(p)=1/(1+2\tau p)^2$. L'erreur relative à l'échelon vaut $(1+u)e^{-u}$, avec $u=t/(2\tau)$. Elle décroît jusqu'à 0 et atteint $0{,}05$ pour $u\simeq4{,}74$, soit **$t_{r5\%}\simeq0{,}142\,\mathrm s<0{,}4\,\mathrm s$**. Le palier est $\pi/4$, sans dépassement. **Les trois performances sont satisfaites par le modèle corrigé hors sol.**

**IV.B — Performances dans le domaine réel et amélioration de la correction**

### Q29
#### Solution

Hors sol, on attend un palier voisin de la consigne. Au sol, le braquage à l'arrêt impose de vaincre le couple résistant des contacts pneus-chaussée ; un palier inférieur à la consigne correspond à **une erreur statique de braquage**. Avec le correcteur proportionnel, maintenir une commande moteur non nulle pour équilibrer ce couple nécessite un écart non nul. La précision n'est donc pas assurée en charge. La figure extraite ne donne pas l'amplitude lisible de l'écart.

### Q30
#### Solution

Avec l'intégrateur seul, la FTBO vaut $KK_p/[p^2(1+\tau p)]$. À toute pulsation positive, sa phase est $-180^\circ-\arctan(\tau\omega)$, donc la marge de phase à la coupure à $0\,\mathrm{dB}$ est négative.

Avec le PI, la FTBO devient $KK_p(1+T_ip)/[T_ip^2(1+\tau p)]$. À la coupure, la marge de phase est :

$$M_\varphi=\arctan(T_i\omega_c)-\arctan(\tau\omega_c)>0$$

En effet, $T_i=0{,}8\,\mathrm s>\tau$, et le module ne traverse l'unité qu'une fois. **On choisit le correcteur proportionnel-intégral** : la boucle fermée est stable, et l'intégration permet de maintenir une commande non nulle à erreur permanente nulle.

## Partie V — Conclusion et synthèse

### Q31
#### Solution

Pour l'essai au sol, les trois vérifications sont distinctes :

| Critère | Test sur la mesure |
|---|---|
| Précision | Palier à $\pi/4\simeq0{,}785\,\mathrm{rad}$. |
| Stabilité et niveau de dépassement imposé | Convergence, sans maximum au-dessus de $\pi/4$ pour cet échelon positif. |
| Rapidité | Pour ce palier, entrée définitive dans $[0{,}746\,;\,0{,}825]\,\mathrm{rad}$ au plus tard à $0{,}4\,\mathrm s$. |

La partie IV annonce un correcteur satisfaisant les performances ; la stabilité du modèle et le rejet statique d'un couple constant sont justifiés. **Le non-dépassement et le temps de réponse réels ne se déduisent pas de la stabilité du PI.** Le trait de mesure de la figure 24 manque pour certifier séparément les trois constats expérimentaux.

### Q32
#### Solution

La trajectoire théorique suppose des changements instantanés d'angle entre les trois paliers. La direction réelle met un temps fini à braquer et à contre-braquer. Pendant ce transitoire le véhicule continue à reculer : la courbure réelle n'est pas la courbure prescrite, en particulier au raccord $P$. **L'écart de cap puis de position ainsi accumulé subsiste même lorsque l'angle atteint son palier.** L'essai ne comporte pas de recalage par capteurs de proximité.

### Q33
#### Solution

**a)** L'essai établit qu'une insertion de la RC est possible. Il ne garantit pas, par changement d'échelle, une insertion réelle **en une fois avec toutes les marges prescrites**. À similitude géométrique exacte, il faudrait notamment constater sur la RC $L_{a,\rm RC}\geq20\,\mathrm{mm}$ et $d_{r,\rm RC}\geq15\,\mathrm{mm}$, une carrosserie contenue dans la place à la fin et aucun contact pendant le mouvement. Les distances effectives ne se lisent pas sur la figure 25 extraite. Une insertion conforme est possible si les marges absorbent l'écart de trajectoire ; elle n'est pas acquise pour une place juste suffisante.

**b)** **Le stationnement n'est pas compromis pour autant.** On peut mesurer les distances réelles aux obstacles, recaler la trajectoire et adapter l'instant du contre-braquage. Si l'insertion unique ne convient plus, on peut arrêter le recul en sécurité puis effectuer une reprise en marche avant, éventuellement suivie d'un nouveau recul guidé.

## Bilan

La détection fournit des dimensions de place, la géométrie fournit une consigne de braquage, et l'asservissement détermine la fidélité de son exécution. Le réglage proportionnel critique résout le défaut de rapidité du modèle hors sol ; le PI traite aussi le couple perturbateur constant. La conformité de l'angle ne dispense pas du contrôle des distances de la carrosserie aux obstacles.
