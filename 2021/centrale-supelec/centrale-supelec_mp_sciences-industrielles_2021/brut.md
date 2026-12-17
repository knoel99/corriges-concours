# Centrale-Supélec MP — Sciences industrielles 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/35d1eeef0f9a07c05e9e55b395ec3f7aa6c150e5#diff-c531fd506172db4a82a8f00fb18eb28fa14d53ad37c07c2b3f14941a62f2ad09) |

## Présentation du sujet

L'épreuve (4 h, calculatrice autorisée, 33 questions) porte sur l'insertion automatique d'une voiture dans une place en créneau. On établit d'abord les conditions de détection et la trajectoire du centre du train arrière. On étudie ensuite, sur une voiture radiocommandée à l'échelle $1/10$, la capacité de la direction à réaliser le braquage demandé.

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

La portée correspondant à l'écho est $V_sT_e/2$. Elle vaut $D$ devant le véhicule déjà garé et $D+e$ au fond de la place.

En notant $T_{e,\max}$ le maximum utile entre $T_a$ et $T_b$, on obtient $e=V_sT_{e,\max}/2-D$. On traduit le critère $e\geq e_v+0{,}15\,\mathrm m$ par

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

La symétrie centrale de centre $P$ échange les deux centres. Comme les rayons $\overrightarrow{O_1O}$ et $\overrightarrow{O_2F_f}$ sont opposés, elle échange également $O$ et $F_f$. On obtient la fermeture vectorielle

$$2\overrightarrow{OP}=\overrightarrow{OF_f}=x_f\vec x_0+y_f\vec y_0$$

En projetant sur les deux axes, on trouve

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

$O_1$ a pour coordonnées $(0,R)$. Le vecteur $\overrightarrow{O_1O_2}$ est incliné de $-45^\circ$ et de longueur $2R$. Ainsi le second centre a pour coordonnées $(\sqrt{2}R,(1-\sqrt{2})R)$.

On projette $\overrightarrow{OF}=\overrightarrow{OO_2}+\overrightarrow{O_2F}$, avec $\theta_2$ mesuré depuis $\vec x_0$ jusqu'au rayon $\overrightarrow{O_2F}$.

$$\boxed{x=\sqrt{2}R+R\cos\theta_2}$$

$$\boxed{y=(1-\sqrt{2})R+R\sin\theta_2}$$

De $P$ à $F_f$, **$\theta_2$ décroît de $3\pi/4$ à $\pi/2$**.

### Q8
#### Solution

- **1.4 (place libre).** La figure 8 donne une place de $6{,}0\,\mathrm m$ sur environ $2{,}1\,\mathrm m$, pour un véhicule d'environ $4{,}0\,\mathrm m$ sur $1{,}75\,\mathrm m$.
  Les réserves en longueur et en largeur sont d'environ $2{,}0\,\mathrm m$ et $0{,}35\,\mathrm m$, au-dessus des minima de $1{,}00\,\mathrm m$ et $0{,}15\,\mathrm m$.
- **1.5 (position finale).** La silhouette 4 est entièrement dans la place. Le pare-chocs arrière se trouve vers $x=5{,}7\,\mathrm m$ pour une limite à $6{,}0\,\mathrm m$, et le flanc côté trottoir vers $y=1{,}8\,\mathrm m$ pour une limite à $2{,}1\,\mathrm m$. On lit donc $L_a\simeq0{,}3\,\mathrm m>0{,}20\,\mathrm m$ et $d_r\simeq0{,}3\,\mathrm m>0{,}15\,\mathrm m$.
- **1.6.3 (absence de collision).** Les silhouettes représentées franchissent l'ouverture de la place sans couper les limites des obstacles, notamment au voisinage du coin $B$. Elles illustrent la validation de la manœuvre dans le cas simulé.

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

Posons $\beta=|\alpha_{c1}|$, $t_1=t_0+\Delta T_0$, $t_2=t_1+\Delta T_1$ et $t_3=t_2+\Delta T_1$.

La consigne idéale est nulle en recul rectiligne, vaut $-\beta$ sur $C_1$, puis $+\beta$ sur $C_2$ par symétrie, en considérant dans chaque virage sa roue intérieure. On peut remettre les roues droites à la fin.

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

Sur le domaine utile $-45^\circ\leq\alpha_3\leq0$, la figure 15 montre une branche presque rectiligne qui passe par l'origine. On lit $\alpha_1\simeq33^\circ$ pour $\alpha_3=-45^\circ$. La pente de la sécante donne le gain sans dimension de l'approximation $\alpha_3\simeq K_{31}\alpha_1$.

$$\boxed{K_{31}\simeq\frac{-45^\circ}{33^\circ}\simeq-1{,}36}$$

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

Sur la partie quasi rectiligne de la figure 17, on lit environ $0{,}28\,\mathrm V$ à $0{,}055\,\mathrm s$ et $0{,}48\,\mathrm V$ à $0{,}085\,\mathrm s$.

On obtient $s\simeq6{,}7\,\mathrm{V\,s^{-1}}$. Avec les valeurs de $K_c$, $K_r$ et $u_0$, on en déduit

$$\boxed{K_m\simeq2{,}5\times10^2\,\mathrm{rad\,s^{-1}\,V^{-1}}}$$

La droite prolongée coupe l'axe des temps à l'instant

$$\boxed{\tau_s\simeq0{,}055\,\mathrm s-\frac{0{,}28\,\mathrm V}{6{,}7\,\mathrm{V\,s^{-1}}}\simeq0{,}013\,\mathrm s}$$

### Q20
#### Solution

D'après les relations d'identification fournies :

$$\boxed{k_e=\frac{1}{K_m}\simeq3{,}9\times10^{-3}\,\mathrm{V\,s\,rad^{-1}}}$$

$$\boxed{RJ_m=\tau_s k_e^2\simeq2{,}0\times10^{-7}\,\Omega\,\mathrm{kg\,m^2}}$$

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

Sur la figure 18, on lit $i_\infty\simeq1{,}35\,\mathrm A$. Le courant atteint $0{,}632\,i_\infty\simeq0{,}85\,\mathrm A$ vers $0{,}020\,\mathrm{ms}$, soit $\tau_e\simeq2{,}0\times10^{-5}\,\mathrm s$. Avec le produit $RJ_m$ obtenu en Q20, on trouve

$$\boxed{R\simeq2{,}2\,\Omega}$$

$$\boxed{L\simeq4{,}4\times10^{-5}\,\mathrm H}$$

$$\boxed{J_m\simeq9\times10^{-8}\,\mathrm{kg\,m^2}}$$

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

Sur la figure 19, les réponses théorique et expérimentale sont presque superposées et convergent vers le même palier $\pi/4$. Le modèle représente donc correctement l'essai hors sol. Les deux courbes atteignent $0{,}95\,\pi/4\simeq0{,}746\,\mathrm{rad}$ et restent dans la bande à $5\ \%$ à partir d'environ $1{,}3$ à $1{,}4\,\mathrm s$. Les deux temps de réponse dépassent la limite de $0{,}4\,\mathrm s$ du tableau 2.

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

Sur la figure 21, la réponse tend vers la consigne $\pi/4$ sans dépassement visible et entre dans la bande à $5\ \%$ au franchissement de $0{,}95\,\pi/4\simeq0{,}746\,\mathrm{rad}$, vers $0{,}28\,\mathrm s$. La correction proportionnelle ramène donc le temps de réponse sous la limite de $0{,}4\,\mathrm s$, tout en respectant les critères de précision et de dépassement du tableau 2 pour la réponse représentée.

Le calcul avec le modèle chiffré de Q27 donne un temps de réponse plus court, $0{,}142\,\mathrm s$, également inférieur à la limite.

**IV.B — Performances dans le domaine réel et amélioration de la correction**

### Q29
#### Solution

La figure 22 donne un palier voisin de la consigne $\pi/4\simeq0{,}785\,\mathrm{rad}$ hors sol et un palier d'environ $0{,}765\,\mathrm{rad}$ au sol. L'erreur statique au sol est donc d'environ $0{,}02\,\mathrm{rad}$, soit environ $1^\circ$.

Au sol, le braquage à l'arrêt impose de vaincre le couple résistant des contacts pneus-chaussée. Avec le correcteur proportionnel, maintenir une commande moteur non nulle pour équilibrer ce couple nécessite un écart non nul. Le critère de précision est donc en défaut au sol.

### Q30
#### Solution

Avec l'intégrateur seul, la FTBO vaut $KK_p/[p^2(1+\tau p)]$. À toute pulsation positive, sa phase est $-180^\circ-\arctan(\tau\omega)$, donc la marge de phase à la coupure à $0\,\mathrm{dB}$ est négative.

Avec le PI, la FTBO devient $KK_p(1+T_ip)/[T_ip^2(1+\tau p)]$. À la coupure, la marge de phase est :

$$M_\varphi=\arctan(T_i\omega_c)-\arctan(\tau\omega_c)>0$$

En effet, $T_i=0{,}8\,\mathrm s>\tau$, et le module ne traverse l'unité qu'une fois. La figure 23 confirme le choix. À leurs coupures à $0\,\mathrm{dB}$, la phase de la courbe en trait plein (I) est au voisinage de $-180^\circ$ et celle de la courbe en pointillés (PI) est voisine de $-155^\circ$. **On choisit le correcteur proportionnel-intégral** pour sa marge de phase positive. L'intégration permet de maintenir une commande non nulle à erreur permanente nulle.

## Partie V — Conclusion et synthèse

### Q31
#### Solution

La figure 24 donne les résultats suivants pour le véhicule au sol.

| Critère | Résultat de la mesure |
|---|---|
| Précision | Palier à $\pi/4\simeq0{,}785\,\mathrm{rad}$, à la précision de lecture. |
| Stabilité, critère de dépassement du tableau 2 | Convergence sans dépassement visible de $\pi/4$. |
| Rapidité | Entrée définitive dans la bande de $0{,}746$ à $0{,}825\,\mathrm{rad}$ vers $0{,}3\,\mathrm s$, avant la limite de $0{,}4\,\mathrm s$. |

L'essai avec le PI satisfait les trois critères du tableau 2, à la précision du tracé.

### Q32
#### Solution

La trajectoire théorique suppose des changements instantanés d'angle entre les trois paliers. Sur la figure 25, la direction réelle rejoint $-45^\circ$ en environ $0{,}4\,\mathrm s$ après le premier saut et $+45^\circ$ en environ $0{,}6\,\mathrm s$ après le contre-braquage. Pendant ces transitoires, le véhicule continue à reculer avec une courbure différente de la courbure prescrite, notamment au raccord $P$. **L'écart de cap puis de position ainsi accumulé subsiste même lorsque l'angle atteint son palier.** L'essai ne comporte pas de recalage par capteurs de proximité.

### Q33
#### Solution

**a)** La figure 25 montre la voiture RC entièrement contenue dans la place à l'issue de l'insertion. La place mesure environ $0{,}60\,\mathrm m$ sur $0{,}40\,\mathrm m$, pour une silhouette d'environ $0{,}36\,\mathrm m$ sur $0{,}33\,\mathrm m$. Les réserves dépassent les minima de $0{,}10\,\mathrm m$ et $0{,}015\,\mathrm m$ ramenés à l'échelle RC.

- **Jeu arrière.** La limite arrière est à $x\simeq0{,}60\,\mathrm m$, le pare-chocs vers $x=0{,}59\,\mathrm m$. Le jeu d'environ $0{,}01\,\mathrm m$ donne environ $0{,}10\,\mathrm m$ à l'échelle réelle, sous le minimum de $0{,}20\,\mathrm m$.
- **Jeu côté trottoir.** La limite est à $y\simeq0{,}40\,\mathrm m$, le flanc vers $y=0{,}34\,\mathrm m$. Le jeu d'environ $0{,}06\,\mathrm m$ donne environ $0{,}60\,\mathrm m$ à l'échelle réelle, au-dessus du minimum de $0{,}15\,\mathrm m$.

La transposition de cette insertion en une fois laisse donc un jeu arrière insuffisant au regard de l'exigence 1.5.

**b)** Le stationnement reste possible. Une légère marche avant de recentrage augmente le jeu arrière. Les capteurs de proximité permettent de contrôler les distances disponibles à l'avant et à l'arrière pendant cette reprise.

## Bilan

La détection fournit des dimensions de place, la géométrie fournit une consigne de braquage, et l'asservissement détermine la fidélité de son exécution. Le réglage proportionnel critique résout le défaut de rapidité du modèle hors sol ; le PI traite aussi le couple perturbateur constant. La conformité de l'angle ne dispense pas du contrôle des distances de la carrosserie aux obstacles.
