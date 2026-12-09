# Centrale-Supélec MP — Sciences industrielles 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L'épreuve de S2I (4 h, calculatrice autorisée) porte sur le Sled, plateforme destinée à l'étude du « coup du lapin ». Les 48 questions portent sur la course et le guidage du Sled, la correction de sa boucle de vitesse, sa motorisation et la confrontation de deux modèles aux essais.

## Partie I — Support d’étude

**I.A — Contexte.** La version étudiée impose nominalement $+0{,}3g$ puis $-0{,}3g$ pendant une seconde chacun. La version à $1g$ est destinée aux mannequins ; elle n'est pas à dimensionner ici.

**I.B — Diagramme partiel des exigences du Sled pour les versions 0,3 g et 1 g.** On utilise les seuils de la figure A. On note $T=1\,\mathrm{s}$ et $a_c=0{,}3g=2{,}943\,\mathrm{m\,s^{-2}}$.

## Partie II — Pré-dimensionnement du Sled 0,3 g

### II.A — Encombrement spatial du Sled 0,3 g

### Q1
#### Solution

Sur la première phase, $\dot v=a_c$. L'intégration avec $v(0)=0$ donne :

$$\boxed{v(t)=a_ct\qquad(0\leq t\leq T)}$$

### Q2
#### Solution

La vitesse croît jusqu'au changement de signe de l'accélération, puis décroît.

$$\boxed{V_{\max}=a_cT=2{,}943\,\mathrm{m\,s^{-1}}}$$

**L'exigence 1.1.2 est satisfaite** : le maximum est inférieur à $3\,\mathrm{m\,s^{-1}}$.

### Q3
#### Solution

Sur la seconde phase, $v(t)=a_c(2T-t)$. La vitesse reste positive jusqu'à l'arrêt. La distance totale est l'aire du triangle de vitesse, de base $2T$ et de hauteur $V_{\max}$ :

$$\boxed{x_{\max}=a_cT^2=2{,}943\,\mathrm m}$$

**La course est compatible avec la limite de 4,5 m** de l'exigence 1.2 ; l'encombrement du mobile doit encore être ajouté.

### II.B — Dimensionnement spatial de l’ensemble mobile

**II.B.1 — Détermination de l’effort normal $Y_B$.**

### Q4
#### Solution

On isole $S=\{\text{volontaire, siège, plateforme, capteurs}\}$. Les actions extérieures sont quatre glisseurs :

| Point | Action sur $S$ |
|---|---|
| $G_S$ | Poids $-m_Sg\,\vec y_0$ |
| $A$ | Réaction $Y_A\vec y_0$ du bâti |
| $B$ | Réaction $Y_B\vec y_0$ du bâti |
| $C$ | Effort moteur $R\vec x_0$ |

Les contacts ponctuels du modèle ne transmettent ni effort tangentiel ni couple.

### Q5
#### Solution

$S$ est en translation : **son moment dynamique en $G_S$ est nul**. Par transport en $A$ :

$$\vec\delta_A=\vec\delta_{G_S}+\overrightarrow{AG_S}\wedge m_Sa_c\vec x_0.$$

Seule la hauteur $h$ de $G_S$ contribue au produit vectoriel :

$$\boxed{\vec\delta_A=-hm_Sa_c\,\vec z_0}$$

### Q6
#### Solution

Le théorème du moment dynamique appliqué à $S$ dans $R_0$ galiléen donne, en $A$ sur $\vec z_0$ :

$$LY_B-\frac L2m_Sg-dR=-hm_Sa_c.$$

Ainsi,

$$\boxed{Y_B=\frac{m_Sg}{2}+\frac{dR-hm_Sa_c}{L}}$$

### II.B.2 — Détermination de la longueur $L$

### Q7
#### Solution

Le contact en $B$ ne peut pas tirer le mobile : **il faut $Y_B\geq 0$**. L'égalité est la limite de décollement ; pour un appui chargé, on impose $Y_B>0$.

### Q8
#### Solution

On isole $S$. Le théorème de la résultante dynamique dans $R_0$, projeté sur $\vec x_0$, donne, puisque $R$ est le seul effort horizontal :

$$\boxed{R=m_Sa_c}$$

### Q9
#### Solution

En reportant $R$ dans l'expression de $Y_B$ :

$$Y_B=m_S\left(\frac g2-\frac{a_c(h-d)}{L}\right).$$

Avec $h>d$, la condition de non-décollement s'écrit :

$$\boxed{L\geq L_{\min}=\frac{2a_c}{g}(h-d)}$$

### II.B.3 — Validation des exigences associées à la sécurité des passagers et à l’encombrement

### Q10
#### Solution

**Non, à géométrie inchangée.** La masse totale $m_S$ se simplifie. Un changement de position du centre de gravité avec la morphologie du passager demanderait en revanche de reprendre le calcul.

### Q11
#### Solution

$$\boxed{L_{\min}=2(0{,}3)(1{,}100-0{,}220)=0{,}528\,\mathrm m}$$

**528 mm est la cote limite** pour l'exigence 1.3 dans la phase étudiée. Une longueur supérieure donne une marge avant le décollement.

### Q12
#### Solution

On peut placer les appuis dans la longueur $D=1{,}000\,\mathrm m$ du mobile avec $L>L_{\min}$. La longueur utile de guidage est au moins $x_{\max}+L$, soit $3{,}471\,\mathrm m$ pour l'entraxe limite. L'enveloppe balayée par le mobile vaut :

$$\boxed{x_{\max}+D=3{,}943\,\mathrm m<4{,}5\,\mathrm m}$$

**L'exigence 1.2 est compatible avec le prédimensionnement** ; il reste environ $0{,}56\,\mathrm m$ pour d'éventuelles surlongueurs.

## Partie III — Mise en place d’un modèle numérique pour le Sled 0,3 g

### III.A — Commande en vitesse sans correction

### Q13
#### Solution

**A : élaboration de la consigne de vitesse** par intégration de l'accélération imposée. **B : observation du mouvement de translation en sortie** ; la vitesse simulée sert au retour unitaire et l'accélération simulée est la dérivée de cette vitesse. Les opérations équivalentes entrée/sortie sont respectivement $1/p$ et $p$ sur la figure 7.

### Q14
#### Solution

À conditions initiales nulles :

$$H_{\mathrm{acc}}(p)=p\,H_{\mathrm{BF}}(p)\frac1p.$$

Donc **$H_{\mathrm{acc}}=H_{\mathrm{BF}}$**. Le réglage de la boucle fermée de vitesse fixe la réponse consigne d'accélération–accélération simulée, sans nécessiter un retour en accélération.

### Q15
#### Solution

Le maximum du gain de la BO est $-41{,}5+1{,}1=-40{,}4\,\mathrm{dB}$ : il n'y a pas de coupure à $0\,\mathrm{dB}$. La phase tend vers $-180^\circ$ sans atteindre cette valeur à pulsation finie. **La marge de gain est infinie ; il n'y a pas de marge de phase finie à lire** (notée $+\infty$ par convention en l'absence de coupure). Aucun des deux seuils de sécurité de l'exigence 1.1.1.1.1, $7\,\mathrm{dB}$ et $30^\circ$, n'est limitant.

### Q16
#### Solution

Le plateau donne $K_{\mathrm{BO}}=10^{-41{,}5/20}$. Le facteur de résonance relatif est $M_r=10^{1{,}1/20}$. Sa relation avec l'amortissement donne, sur la branche résonante $\xi_{\mathrm{BO}}<1/\sqrt2$ :

$$\xi_{\mathrm{BO}}=\sqrt{\frac{1-\sqrt{1-M_r^{-2}}}{2}}.$$

Enfin, $\omega_r=\omega_{0\,\mathrm{BO}}\sqrt{1-2\xi_{\mathrm{BO}}^2}$. Avec $\omega_r=49{,}4\,\mathrm{rad\,s^{-1}}$ :

$$\begin{aligned}
K_{\mathrm{BO}}&\simeq 8{,}41\times10^{-3},\\
\xi_{\mathrm{BO}}&\simeq 0{,}513,\\
\omega_{0\,\mathrm{BO}}&\simeq 71{,}8\,\mathrm{rad\,s^{-1}}.
\end{aligned}$$

### Q17
#### Solution

On abrège $K=K_{\mathrm{BO}}$, $\xi=\xi_{\mathrm{BO}}$ et $\omega_0=\omega_{0\,\mathrm{BO}}$. Le retour unitaire négatif donne :

$$\boxed{H_{\mathrm{BF}}(p)=\frac{K}{1+K+2\xi p/\omega_0+p^2/\omega_0^2}}$$

En divisant le dénominateur et le numérateur par $1+K$, on identifie :

$$\begin{aligned}
K_{\mathrm{BF}}&=\frac K{1+K},\\
\omega_{0\,\mathrm{BF}}&=\omega_0\sqrt{1+K},\\
\xi_{\mathrm{BF}}&=\frac{\xi}{\sqrt{1+K}}.
\end{aligned}$$

### Q18
#### Solution

Pour le second ordre de facteur d'amortissement $\xi_{\mathrm{BF}}=0{,}5$, le premier dépassement relatif à la valeur finale est :

$$D_1=\exp\left(-\frac{\pi\xi_{\mathrm{BF}}}{\sqrt{1-\xi_{\mathrm{BF}}^2}}\right).$$

**$D_1\simeq 16{,}3\,\%<20\,\%$ : l'exigence 1.1.1.1.2 est satisfaite.**

### Q19
#### Solution

La valeur finale pour un échelon d'amplitude $a_c$ est $K_{\mathrm{BF}}a_c$. L'erreur d'accélération est donc :

$$\boxed{\varepsilon_a=(1-K_{\mathrm{BF}})a_c=\frac{a_c}{1+K_{\mathrm{BO}}}}$$

Avec $K_{\mathrm{BO}}=8{,}4\times10^{-3}$, **$\varepsilon_a\simeq 2{,}92\,\mathrm{m\,s^{-2}}$**.

### Q20
#### Solution

$$\frac{|\varepsilon_a|}{a_c}=\frac{1}{1+K_{\mathrm{BO}}}\simeq 0{,}9917.$$

**L'erreur de 99,2 % est supérieure à 10 % : l'exigence 1.1.1.2.1 n'est pas satisfaite.**

### III.B — Introduction d’une correction

**III.B.1 — Réglage d’un correcteur proportionnel vis-à-vis du critère de précision.**

### Q21
#### Solution

Notons $K_P=K_{\mathrm{corr.gain.pur}}>0$. Le gain statique de BO devient $K_PK_{\mathrm{BO}}$ :

$$\boxed{\frac{|\varepsilon_a|}{a_c}=\frac{1}{1+K_PK_{\mathrm{BO}}}}$$

Cette erreur décroît avec $K_P$ ; **$K_P>1$ améliore la précision** par rapport au système non corrigé.

### Q22
#### Solution

La condition est $1/(1+K_PK_{\mathrm{BO}})<0{,}10$, soit :

$$\boxed{K_P>\frac9{K_{\mathrm{BO}}}\simeq 1071{,}43}$$

Avec la valeur de $K_{\mathrm{BO}}$ prescrite pour la suite, **$K_P=1072$** convient. L'égalité au seuil donnerait exactement 10 %.

### III.B.2 — Réglage d’un correcteur proportionnel vis-à-vis du critère de dépassement

### Q23
#### Solution

$$\xi_{\mathrm{BF,corr}}=\frac{\xi_{\mathrm{BO}}}{\sqrt{1+K_PK_{\mathrm{BO}}}}.$$

Augmenter $K_P$ diminue l'amortissement. D'après l'abaque ou la relation de Q18, **le premier dépassement augmente avec $K_P$**.

### Q24
#### Solution

Au réglage de Q22, $1+K_PK_{\mathrm{BO}}\simeq 10$. On obtient $\xi_{\mathrm{BF,corr}}\simeq 0{,}158$, soit **$D_1\simeq 60{,}5\,\%$**. L'exigence 1.1.1.1.2 n'est pas satisfaite.

### III.B.3 — Choix et réglage d’un correcteur proportionnel-intégral

### Q25
#### Solution

Le gain proportionnel nécessaire à la précision conduit à un dépassement excessif, que toute augmentation supplémentaire de ce gain aggrave. **Le PI rend le gain de BO infini en régime statique**, donc annule l'erreur indicielle en accélération si la BF est stable. Son zéro et son gain permettent de régler séparément le comportement au voisinage de la coupure.

### Q26
#### Solution

Pour $K_{\mathrm{corr}}>0$, en degrés :

$$\varphi_C(\omega)=\arctan(\omega T_{\mathrm{corr}})-90^\circ.$$

Le tracé en abscisse logarithmique a deux asymptotes horizontales : $-90^\circ$ en basse fréquence, $0^\circ$ en haute fréquence ; la cassure est $\omega_{\mathrm{corr}}=1/T_{\mathrm{corr}}$. Pour tracer la courbe réelle croissante :

| $\omega/\omega_{\mathrm{corr}}$ | $0^+$ | $0{,}1$ | $1$ | $10$ | $+\infty$ |
|---|---:|---:|---:|---:|---:|
| Phase réelle | $-90^\circ$ (limite) | $-84{,}3^\circ$ | $-45^\circ$ | $-5{,}7^\circ$ | $0^\circ$ (limite) |

Dans l'approximation rectiligne continue, on relie les deux paliers entre $0{,}1\omega_{\mathrm{corr}}$ et $10\omega_{\mathrm{corr}}$ avec une pente de $+45^\circ$ par décade.

### Q27
#### Solution

En notant $\omega_c=\omega_{c\,0\,\mathrm{dB}}$ la coupure **après** correction :

$$\boxed{\Phi(H_{\mathrm{BO}}(j\omega_c))=MP-180^\circ}$$

### Q28
#### Solution

La BO corrigée est le produit du PI et de la BO non corrigée. En degrés :

$$\boxed{\Phi(H_{\mathrm{BO}}(j\omega_c))=\Phi(H_{\mathrm{BO\,nc}}(j\omega_c))+\arctan(T_{\mathrm{corr}}\omega_c)-90^\circ}$$

### Q29
#### Solution

En combinant Q27 et Q28 et en utilisant $T_{\mathrm{corr}}\omega_c>0$ :

$$\boxed{\Phi(H_{\mathrm{BO\,nc}}(j\omega_c))=MP-180^\circ+\arctan\left(\frac{1}{T_{\mathrm{corr}}\omega_c}\right)}$$

### Q30
#### Solution

Le code recherche sur une grille logarithmique la première pulsation $\omega_i$ à laquelle la phase non corrigée est à $0{,}5^\circ$ au plus de la phase cible. Il prend $\omega_i$ comme future coupure et fixe :

$$\boxed{\omega_{\mathrm{corr}}=\frac{\omega_i}{10}}$$

La cassure du PI est **une décade sous la coupure visée**.

### Q31
#### Solution

À la coupure visée, $T_{\mathrm{corr}}\omega_i=10$. Le terme à ajouter ligne 21 vaut donc :

$$\boxed{\arctan(1/10)\simeq 5{,}71^\circ}$$

### Q32
#### Solution

Sur la courbe réelle de Q26, marquer le point **$(10\omega_{\mathrm{corr}},-5{,}71^\circ)$**. La distance angulaire à l'horizontale $0^\circ$ vaut $5{,}71^\circ$ : c'est le **retard de phase résiduel du PI** à la coupure visée.

### III.B.4 — Validation des exigences

### Q33
#### Solution

Il faut lire la phase à l'abscisse de l'intersection du gain corrigé avec $0\,\mathrm{dB}$. Le trait de la figure 11 n'étant pas restitué, on reconstitue ce point avec la BO de la figure 10 et le réglage retenu. En posant $u=\omega/71$ :

$$L(j\omega)=354(8{,}4\times10^{-3})\frac{1-j15/\omega}{1-u^2+ju}.$$

$|L|=1$ donne $\omega_c\simeq 130\,\mathrm{rad\,s^{-1}}$ ; la phase vaut environ $-149^\circ$. **La marge de phase est voisine de $31^\circ$, supérieure à $30^\circ$.** La phase n'atteint pas $-180^\circ$ à pulsation finie pour ce réglage : la marge de gain est infinie. **L'exigence 1.1.1.1.1 est satisfaite sur le modèle.**

### Q34
#### Solution

Il faut comparer la première crête au plateau $a_\infty=a_c$. La limite à 20 % est **$1{,}20a_c=3{,}532\,\mathrm{m\,s^{-2}}$**. La crête de la figure 12 n'est pas lisible dans l'extraction. Une évaluation **par le modèle** est possible : avec $k=354K_{\mathrm{BO}}$, $b=15\,\mathrm{s^{-1}}$, la fonction corrigée est

$$H_{\mathrm{acc,corr}}(p)=\frac{k\omega_0^2(p+b)}{p^3+2\xi\omega_0p^2+(1+k)\omega_0^2p+kb\omega_0^2}.$$

Avec les paramètres arrondis du code, sa réponse à l'échelon donne une première crête d'environ $3{,}56\,\mathrm{m\,s^{-2}}$, soit **environ 21 % : légèrement au-dessus de la limite stricte**. Cette estimation proche du seuil ne constitue pas une lecture indépendante de la figure 12.

### Q35
#### Solution

Le PI introduit un intégrateur en BO ; la boucle fermée stable vérifie $H_{\mathrm{acc,corr}}(0)=1$. **L'erreur permanente en accélération est nulle** pour un échelon : l'exigence 1.1.1.2.1 est satisfaite.

## Partie IV — Réalisation d’un Sled 0,3 g

### IV.A — Validation du choix de la motorisation effectué par le bureau d’études

### Q36
#### Solution

La courroie C1 non croisée impose, sans glissement, $D_1\omega_1=D_2\omega_2$ :

$$\boxed{k=\frac{\omega_1}{\omega_2}=\frac{D_2}{D_1}=\frac{20}{7}\simeq 2{,}86}$$

### Q37
#### Solution

Les courroies sont supposées inextensibles et sans glissement, les poulies 2 et 3 solidaires et $S$ fixé au brin de C2. La vitesse du brin a pour module $(D_3/2)|\omega_2|$. Comme $D_3=D_2$ :

$$\boxed{|v|=\frac{D_1}{2}|\omega_1|}$$

Pour les signes, on écrit $v=s(D_1/2)\omega_1$. **$s=-1$ pour le brin supérieur avec les rotations comptées sur $\vec z_0$**, car $\vec z_0\wedge\vec y_0=-\vec x_0$. En orientant la rotation moteur dans le sens de l'avance, la relation s'écrit avec le signe $+$.

### Q38
#### Solution

Les deux énergies de rotation et l'énergie de translation s'écrivent respectivement :

$$\begin{aligned}
E_c(P_1/S_0)&=\tfrac12J_{P1}\omega_1^2,\\
E_c(P_2/S_0)&=\tfrac12\frac{J_{P2}}{k^2}\omega_1^2,\\
E_c(S/S_0)&=\tfrac12m_S\frac{D_1^2}{4}\omega_1^2.
\end{aligned}$$

### Q39
#### Solution

En identifiant l'énergie totale à $\tfrac12J_{\mathrm{eq}}\omega_1^2$ :

$$\boxed{J_{\mathrm{eq}}=J_{P1}+\frac{J_{P2}}{k^2}+m_S\frac{D_1^2}{4}}$$

### Q40
#### Solution

On isole toutes les parties mobiles : $P_1$, $P_2$, C1 de masse négligeable et $S$. Le stator et le bâti sont à l'extérieur.

- **Puissances extérieures** : le couple du stator fournit $C_m\omega_1$. Les poids ne développent pas de puissance totale (translation horizontale, ensembles tournants équilibrés, répartition des courroies à altitude globale constante). Les réactions idéales des pivots fixes et du guidage ont une puissance nulle.
- **Puissances intérieures** : les solidarités et les contacts idéaux poulie–courroie ont une puissance intérieure nulle, par absence de vitesse relative au contact. Ils transmettent néanmoins de la puissance d'un élément à un autre.
- **Pertes** : la somme des puissances de frottement, externes dans les liaisons au bâti et internes pour les pertes de transmission éventuelles, est comptée **une seule fois**, sous la forme $-(1-\eta)C_m\omega_1$ en fonctionnement moteur.

Le théorème de l'énergie cinétique dans $R_0$ donne :

$$\frac{\mathrm d E_c}{\mathrm dt}=\mathcal P_{\mathrm{ext}}+\mathcal P_{\mathrm{int}}=\eta C_m\omega_1.$$

Avec Q39, il vient sur les phases de mouvement :

$$\boxed{C_m(t)=\frac{J_{\mathrm{eq}}}{\eta}\dot\omega_1(t)}$$

### Q41
#### Solution

En dérivant la loi cinématique de Q37 :

$$\boxed{C_m(t)=\alpha\dot v(t),\qquad \alpha=s\frac{2J_{\mathrm{eq}}}{\eta D_1}}$$

En convention moteur positive pour l'avance, $\alpha=+2J_{\mathrm{eq}}/(\eta D_1)$.

### Q42
#### Solution

Le module du couple sur chaque phase est :

$$C_*=\frac{2J_{\mathrm{eq}}a_c}{\eta D_1}\simeq 19{,}6\,\mathrm{N\,m}.$$

Le tracé est un double créneau, selon la loi à rendement global demandée :

| Temps | Avant 0 | $0<t<1\,\mathrm s$ | $1<t<2\,\mathrm s$ | Après $2\,\mathrm s$ |
|---|---:|---:|---:|---:|
| Couple compté dans le sens moteur de l'avance ($\mathrm{N\,m}$) | 0 | $+19{,}6$ | $-19{,}6$ | 0 |
| Couple sur $\vec z_0$ pour le brin supérieur ($\mathrm{N\,m}$) | 0 | $-19{,}6$ | $+19{,}6$ | 0 |

**Le couple s'inverse à $1\,\mathrm s$, pas la vitesse.**

### Q43
#### Solution

**$19{,}6<32\,\mathrm{N\,m}$ : le moteur convient au critère de couple maximal** dans les conditions de calcul. La réserve en module est d'environ $12{,}4\,\mathrm{N\,m}$.

### IV.B — Analyse des essais réalisés sur le prototype du Sled pour les conditions ±0,3 g

### Q44
#### Solution

Sur $[0,1\,\mathrm s[$, tracer la montée, repérer la **première crête** $a_1$, puis le niveau établi $a_\infty$, avant l'inversion. Le dépassement vaut :

$$D_1=\frac{a_1-a_\infty}{a_\infty}.$$

**Conformité si $a_1<1{,}20a_\infty$**, soit une crête inférieure à $3{,}532\,\mathrm{m\,s^{-2}}$ pour un plateau à $0{,}3g$. Les axes mais pas les signaux de la figure 16 ont été conservés : ni la reproduction d'un essai particulier ni son verdict chiffré ne sont déterminés par ces axes.

### Q45
#### Solution

Pour les couples $(1,2)$, $(1,3)$ et $(2,3)$, il faut vérifier sur les deux plateaux établis :

$$\max_{i<j}\ \max_{t\ \mathrm{retenu}}\frac{|a_i(t)-a_j(t)|}{|a_i(t)|}<0{,}05.$$

Autour d'un plateau de module $0{,}3g$, cela représente un écart absolu inférieur à environ **$0{,}147\,\mathrm{m\,s^{-2}}$**. Il faut exclure la transition vers $1\,\mathrm s$, notamment les passages près de zéro au dénominateur. **La conformité aux ±5 % est la conclusion annoncée par la question** pour ces trois essais à 80 kg ; les extrema mesurés nécessaires à sa vérification ne sont pas lisibles sur la figure 17 extraite.

### IV.C — Évolutions du modèle multiphysique

### Q46
#### Solution

Le composant à prendre en compte est **la courroie de transmission du mouvement au chariot, C2**. Sa déformabilité, absente de la transformation pignon-crémaillère parfaitement rigide du modèle n°1, introduit une dynamique élastique couplée à la masse embarquée et explique des oscillations supplémentaires. Le détail des éléments de l'ovale n'est pas lisible.

## Partie V — Synthèse des performances réalisées par le modèle multiphysique n°2 et évolution du prototype (ou dispositif expérimental) du Sled 0,3 g

### Q47
#### Solution

Pour chaque masse de passager, il faut relever le plateau $a_\infty$, la première crête $a_1$ et la dernière rentrée dans la bande à 5 %. Les critères directement testables sur la phase positive sont :

| Exigence | Condition d'échec |
|---|---|
| 1.1.1.1.2 — Dépassement | $a_1\geq 1{,}20a_\infty$ |
| 1.1.1.2.1 — Précision | $|a_\infty-a_c|\geq 0{,}10a_c$ |
| 1.1.1.4.1 — Rapidité | $t_{r,5\,\%}>0{,}25\,\mathrm s$ |

Pour $a_\infty=a_c$, la bande de rapidité est $[2{,}796\,;\,3{,}090]\,\mathrm{m\,s^{-2}}$. On retient pour chaque échec la première des masses **30, 50, 80, 100 et 150 kg** qui le présente. **Les traits des cinq réponses manquent sur la figure 19 extraite** : on ne peut ni sélectionner les critères effectivement en échec ni attribuer de masses seuils. Ce ne sont pas cinq répétitions d'un même essai.

### Q48
#### Solution

Parcours à reporter sur la figure B :

1. **Début → Prédimensionnement → Modèle sans correction → initialisation** à $(n_{\mathrm{simu}},n_{\mathrm{exp}})=(0,0)$.
2. **Écart simulé/attendu : Oui** (précision) → **Modèle avec correction**. Le P seul échoue par calcul ; le PI est retenu.
3. Pour le réglage nominal retenu, passage aux essais par **« Non et $n_{\mathrm{exp}}=0$ » → Dispositif expérimental**. C'est la décision de réalisation relatée en fin de partie III.
4. **Écart simulé/expérimental : Oui** pour le modèle n°1 corrigé → retour à **Modèle avec correction** ; élaboration du modèle n°2.
5. **Entourer le test « Écart entre les performances simulées $n_{\mathrm{simu}}$ et attendues ? »** pour le modèle n°2 sur la plage de masses. Les écarts restant à traiter en Q47 renvoient vers la correction (branche **Oui**), pas vers « Fin ».

On en est à **un prototype** et, en comptant les versions corrigées effectivement simulées (n°1 avec PI, puis n°2), à $(n_{\mathrm{simu}},n_{\mathrm{exp}})=(2,1)$.

## Bilan

Le profil idéal est compatible avec la limite de vitesse et avec une installation de $4{,}5\,\mathrm m$. L'entraxe limite est de $528\,\mathrm{mm}$ et le couple de calcul de $19{,}6\,\mathrm{N\,m}$ en module. Le PI résout le défaut majeur de précision du premier modèle ; le dépassement demeure un critère sensible. L'ajout de la souplesse de la transmission rapproche le calcul de l'essai à 80 kg, sans valoir validation sur toute la plage de masses.
