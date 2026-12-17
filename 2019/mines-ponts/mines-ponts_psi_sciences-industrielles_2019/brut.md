# Mines-Ponts PSI — Sciences industrielles 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

La rampe « Axiale » du pulvérisateur RAPTOR doit se déplier, s'effacer devant un obstacle sans s'effacer en virage, et rester parallèle au sol malgré le roulis du tracteur. Les 29 questions étudient successivement le mécanisme de pliage, la précontrainte du ressort d'escamotage et la commande de dévers. Durée : 4 h, sans calculatrice.

Le texte fourni ne contient ni le fascicule d'annexes ni le document-réponse. Plusieurs graphiques ont conservé leurs graduations mais pas leurs courbes. Les résultats qui dépendent d'une lecture manquante sont distingués des résultats calculables.

## 3. Étude du pliage et dépliage de la rampe

**3.1. Pliage et dépliage du bras intermédiaire**

### Q1
#### Solution

Soit $\ell$ la distance entre les deux attaches du vérin. **La plus grande des longueurs $\ell_{\rm pliée}$ et $\ell_{\rm dépliée}$ correspond à la tige sortie ; la plus petite, à la tige rentrée.** L'affectation aux deux positions nécessite la vue des attaches ou le sens de variation de la courbe de la figure 3 ; la seule liste des liaisons ne la détermine pas.

La genouillère permet d'obtenir une rotation du bras allant jusqu'au demi-tour avec un vérin de course limitée. Elle permet aussi de choisir le rapport de transmission en fonction de la position du bras.

### Q2
#### Solution

En position régulière, il y a **une mobilité utile** : la longueur du vérin commande l'angle du bras. Pour le comptage spatial, on prend $1a$ pour bâti. Il y a six solides, sept liaisons et deux cycles indépendants. Les quatre pivots du quadrilatère apportent quatre inconnues cinématiques, la rotule $3a/4a$ en apporte trois. En notant $f_{12}$ et $f_{23}$ les libertés des deux autres liaisons et $m$ la mobilité **totale**, on a :

$$\boxed{h=12-(4+3+f_{12}+f_{23})+m}$$

Le quadrilatère à quatre pivots parallèles, **à lui seul**, a $h=6-4+1=3$. Si le vérin est monté sur deux rotules avec un pivot glissant tige/corps, il y a deux rotations internes autour de son axe : $m=3$ et **$h=3$ pour l'ensemble**. Avec les deux mêmes rotules et une glissière tige/corps, $m=2$ et $h=3$. Les symboles de $1a/2a$ et $2a/3a$ de l'annexe A1.2 manquent pour trancher le comptage des mobilités internes du modèle demandé.

**Modification du quadrilatère :** remplacer le pivot $6a/4a$ par une rotule de même centre et le pivot $1a/6a$ par un pivot glissant de même axe. On libère deux rotations et une translation sans ajouter de mobilité interne à la biellette. Le modèle devient isostatique si la branche du vérin n'introduisait pas d'autre surcontrainte.

### Q3
#### Solution

On peut guider l'axe par **deux roulements à billes espacés**. Les portées assurent le centrage ; les épaulements et arrêts axiaux assurent le maintien suivant l'axe. Un des paliers peut être libre axialement pour éviter un double positionnement.

**3.2. Étude de la commande automatique de pliage et dépliage de la rampe**

### Q4
#### Solution

On note $S$ le pivot fixe de la biellette, $A_v$ l'attache fixe du vérin et $E$ la rotule de tige. Sur le dessin à l'échelle :

1. Faire tourner $Q$, solidaire du bras $5a$, autour de $R$ de l'angle de déploiement : on obtient $Q'$.
2. Construire $P'$ à l'intersection des cercles de centres $S$ et $Q'$ et de rayons $SP$ et $QP$. Retenir la branche d'assemblage atteinte sans démontage.
3. Reporter le triangle rigide $QPE$ sur $Q'P'E'$ en conservant son orientation.

Pour une manœuvre sans inversion du mouvement de tige, la course est :

$$\boxed{c=\big|A_vE'-A_vE\big|}$$

C'est une **différence de longueurs de vérin**, non la longueur $EE'$. La valeur à l'échelle n'est pas accessible.

### Q5
#### Solution

Le débit maximal vaut $Q_{\max}=10^{-3}\ \mathrm{m^3\,s^{-1}}$. La sortie remplit la chambre de section $S_c=1\,200\ \mathrm{mm^2}$ ; la rentrée remplit la chambre annulaire de section $S_c-S_t=700\ \mathrm{mm^2}$. Pour un vérin recevant tout le débit :

$$
\begin{aligned}
t_{\rm sortie,min}&=\frac{S_c c}{Q_{\max}}=(1{,}20\ \mathrm{s/m})c,\\
t_{\rm rentrée,min}&=\frac{(S_c-S_t)c}{Q_{\max}}=(0{,}70\ \mathrm{s/m})c .
\end{aligned}
$$

Affecter ces temps au pliage et au dépliage selon Q1, avec $c$ lu en mètres à la Q4 ou sur la figure 3. Si la courbe est contenue dans l'échelle imprimée de 0 à $0{,}6$ m, ces temps théoriques ne dépassent respectivement pas $0{,}72$ s et $0{,}42$ s. **Les limiteurs ralentissent une manœuvre qui serait brutale à plein débit et réduisent les chocs de fin de course.**

### Q6
#### Solution

Soit $T_d$ le temps maximal alloué au dépliage considéré, et $S_d$ la section alimentée dans ce sens. Le débit minimal est :

$$\boxed{Q_{\min}=\frac{S_d c}{T_d}}$$

Pour un vérin, avec $c$ en mètres et $T_d$ en secondes, cela donne $72c/T_d$ en $\mathrm{L/min}$ pour une sortie, $42c/T_d$ pour une rentrée. Pour plusieurs vérins à alimenter dans le même délai, utiliser le volume total, en respectant la séquence de déploiement. Le débit disponible suffit si $Q_{\min}\leq 60\ \mathrm{L/min}$. La valeur de $T_d$ de l'Id 1.1.1 et la course mesurée ne sont pas fournies.

## 4. Exigence « Respect des normes de sécurité »

**4.1. Objectifs — Couple d'escamotage et maintien en virage**

### Q7
#### Solution

On note $p_h$ le pas de l'hélice et $X_O,L_O$ les composantes axiales de la résultante et du moment de liaison. La puissance de la liaison parfaite est nulle : $X_OV_x+L_O\Omega_x=0$. Comme $|V_x/\Omega_x|=|p_h|/(2\pi)$ :

$$\boxed{|L_O|=\frac{|p_h|}{2\pi}|X_O|}$$

La lecture demandée est $|p_h|=360\,|\Delta\lambda/\Delta\theta_{\rm deg}|$ en mm/tour si $\lambda$ est en mm. Le trait de la figure 5 manque, mais le seuil arrondi de $490\ \mathrm{N\,m}$ pour $4\,500\ \mathrm N$, avec la projection de Q8, donne par recoupement **$|p_h|\simeq 0{,}72\ \mathrm{m/tour}$, soit environ $720\ \mathrm{mm/tour}$**.

### Q8
#### Solution

On isole $2b$ à l'équilibre limite. Les actions extérieures sont le couple d'obstacle, le ressort de résultante $-F_r\vec x_r$ et la liaison hélicoïdale. Le théorème de la résultante statique projeté sur $\vec x_{2b}$ donne $X_O=F_r\cos17^\circ$. Le moment du ressort sur l'axe d'escamotage est nul : sa droite d'action et cet axe sont dans le plan de la figure 6. Le théorème du moment statique sur cet axe donne $C_{\rm esc}+L_O=0$ en grandeurs algébriques. Ainsi :

$$\boxed{|C_{\rm esc}|=\frac{|p_h|}{2\pi}F_r\cos17^\circ}$$

### Q9
#### Solution

Pour un effort d'obstacle dont le bras de levier effectif est la longueur $l=2{,}5\ \mathrm m$, le seuil d'effort est :

$$\boxed{F_{\rm bout}=\frac{|C_{\rm esc}|}{l}\simeq 196\ \mathrm N}$$

La précontrainte de $4\,500\ \mathrm N$ appartient à l'intervalle $[3\,900;4\,800]\ \mathrm N$ que le sujet donne ensuite comme admissible pour l'Id 1.8.2. **L'exigence d'escamotage est donc satisfaite pour ce réglage dans le modèle.**

### Q10
#### Solution

Soit $\omega$ la vitesse angulaire constante de virage autour de $(I,\vec y_0)$, avec $\vec y_0=\vec y_1$. On pose $x=x_{G2}$, $y=y_{G2}$, $X=x_O+x$. Par la figure 7 :

$$\overrightarrow{IG_2}=X\vec x_1+y\vec y_1+d_r\vec z_1.$$

Le point $I$ ayant une vitesse nulle, le champ de vitesse du solide et la dérivation dans le repère du sol donnent :

$$\boxed{\vec V_{G_2/0}=\omega(d_r\vec x_1-X\vec z_1)}$$

$$\boxed{\vec a_{G_2/0}=-\omega^2(X\vec x_1+d_r\vec z_1)}$$

### Q11
#### Solution

On réduit le moment dynamique au point de l'axe noté $O_3$ sur la figure 7. Pour la masse ponctuelle :

$$\vec\delta_{O_3}=m_2(x\vec x_1+y\vec y_1)\mathbin{\times}\vec a_{G_2/0}.$$

Notons $\alpha=(\vec x_1,\vec x_{2b})$, orienté de $\vec x_1$ vers $\vec y_1$ dans le plan de la figure 6. La projection vaut :

$$\boxed{\vec\delta_{O_3}\cdot\vec x_{2b}=m_2\omega^2d_r(x\sin\alpha-y\cos\alpha)}$$

En virage sans obstacle, on isole $2b$ et on applique le théorème du moment dynamique sur l'axe d'escamotage. Le poids est négligé et le ressort ne fournit pas de moment sur cet axe. **$L_O=\vec\delta_{O_3}\cdot\vec x_{2b}$** avec la convention d'action de $1b$ sur $2b$. La projection est inchangée si l'on déplace le point de réduction le long du même axe.

### Q12
#### Solution

Pour chacune des longueurs $l=20,24,28,33$ m, la précontrainte minimale au titre du **maintien** est le pic de sa propre courbe :

$$\boxed{M_l=\max_t F_{\rm maintien}(t,l)}$$

Avec les deux exigences, l'intervalle de réglage est $[\max(3\,900,M_l);4\,800]\ \mathrm N$, les efforts étant exprimés en newtons. Au réglage $4\,500\ \mathrm N$, l'Id 1.8.1 est vérifiée exactement pour les rampes telles que $M_l\leq 4\,500\ \mathrm N$. Un réglage commun compatible avec les deux exigences existe si tous les pics sont au plus égaux à $4\,800\ \mathrm N$. Au-delà, changer seulement la précontrainte ne résout pas le conflit pour le modèle concerné.

Les quatre pics ne sont pas lisibles sur la figure 8 extraite. La comparaison essai/calcul à **20 m** peut conduire à revoir l'assimilation à une masse ponctuelle, la rigidité de la rampe, les liaisons sans frottement et le profil réel d'accélération. Elle ne permet pas, à elle seule, d'attribuer un écart à une cause unique.

## 5. Exigence « Contrôle du roulis de la rampe »

**5.1 et 5.2. Objectifs et modélisation de la rampe axiale**

### Q13
#### Solution

Soit $\phi=\theta_{20}-\theta_{10}$ en radians, et $x_i$ l'abscisse signée de l'attache mobile du ressort $i$ par rapport à $A$. Son déplacement vertical est $x_i\phi$ au premier ordre. Pour un ressort ancré au-dessus de cette attache, sa variation de longueur est $\Delta_i=-x_i\phi$. Sur le dessin, il faut relier les attaches homologues : le côté qui monte se raccourcit, celui qui descend s'allonge, par rapport à l'état précontraint.

Les moments des précontraintes s'équilibrent au repos. Le moment incrémental est $-\sum_i k_i x_i^2\phi$. Donc :

$$\boxed{k_r=\sum_i k_i x_i^2}$$

Pour des paires symétriques aux distances $L_1,L_2$, de raideurs respectives $k_{(1)},k_{(2)}$ par ressort, cela donne **$k_r=2k_{(1)}L_1^2+2k_{(2)}L_2^2$**, soit $2k_i(L_1^2+L_2^2)$ si les ressorts sont identiques.

### Q14
#### Solution

On pose $J_2=I_{G2}$ avec $G_2=A$. En transformant l'équation de la suspension à conditions initiales nulles :

$$\boxed{F_r(p)=\frac{\Theta_{20}(p)}{\Theta_{10}(p)}=\frac{k_r+k_vp}{J_2p^2+k_vp+k_r}}$$

C'est un **deuxième ordre avec un zéro**. En divisant par $k_r$, on retrouve la forme demandée avec :

$$
\begin{aligned}
K&=1,\\
\omega_0&=\sqrt{k_r/J_2},\\
\xi&=\frac{k_v}{2\sqrt{k_rJ_2}}.
\end{aligned}
$$

### Q15
#### Solution

Le réglage limite usuel de non-résonance du second ordre est **$\xi=1/\sqrt 2$**. Il s'applique ici notamment au mouvement **relatif** : $\Theta_{21}/\Theta_{10}=F_r-1$ a pour numérateur $-J_2p^2$ et ne présente pas de pic au-dessus de son gain de haute fréquence si $\xi\geq 1/\sqrt2$. En prenant la limite et $\omega_0=1{,}6\ \mathrm{rad/s}$ :

$$\boxed{k_r=J_2\omega_0^2}$$

$$\boxed{k_v=\sqrt2\,J_2\omega_0}$$

**Réserve sur la sortie absolue.** Si l'absence de résonance désigne strictement le module de $F_r$ de Q14, aucune valeur finie de $\xi$ ne la garantit. En posant $u=\omega/\omega_0$ :

$$|F_r(j\omega)|^2-1=\frac{u^2(2-u^2)}{(1-u^2)^2+4\xi^2u^2}.$$

Cette différence est positive pour $0<u<\sqrt2$.

### Q16
#### Solution

Le vérin étant rigide, $\theta_{21}=\theta_{20}-\theta_{10}$. Pour un échelon maintenu de $5^\circ$, l'angle absolu de la rampe est continu à l'instant du saut. La stabilité et $F_r(0)=1$ donnent :

| Angle | À $0^+$ | En régime permanent |
|---|---:|---:|
| $\theta_{21}$, figurant sur la simulation | $-5^\circ$ | $0^\circ$ |
| $\theta_{20}$, par rapport au sol | $0^\circ$ | $5^\circ$ |

**La suspension filtre le mouvement brutal mais ne maintient pas la rampe horizontale en dévers permanent.** Pour vérifier une tolérance transitoire de l'Id 1.4.3.1, il manque les courbes de la figure 12 et le seuil de l'annexe 3.

**5.3. Modélisation du système « SLANT CONTROL »**

### Q17
#### Solution

Notons $B$ et $C$ les attaches fixe sur $1$ et mobile sur $3$, $A$ le pivot et $\ell$ l'entraxe du vérin. La fermeture est $\overrightarrow{AB}+\overrightarrow{BC}-\overrightarrow{AC}=\vec 0$. Soient $(b_x,b_y)$ les composantes de $\overrightarrow{AB}$ dans la base 1 et $(c_x,c_y)$ celles de $\overrightarrow{AC}$ dans la base 3. Pour $\theta=\theta_{31}$ et un axe de vérin d'angle $\gamma$ dans la base 1 :

$$
\begin{aligned}
\ell\cos\gamma&=c_x\cos\theta-c_y\sin\theta-b_x,\\
\ell\sin\gamma&=c_x\sin\theta+c_y\cos\theta-b_y.
\end{aligned}
$$

La somme des carrés élimine $\gamma$ :

$$\boxed{\ell(\theta)=\sqrt{(c_x\cos\theta-c_y\sin\theta-b_x)^2+(c_x\sin\theta+c_y\cos\theta-b_y)^2}}$$

La course comptée depuis le neutre dans le sens de sortie est $\lambda_{45}=\ell(\theta)-\ell(0)$. Ces quatre composantes sont les cotes signées des attaches ; leur identification avec les lettres et les sens de l'annexe A2.2 n'est pas lisible. La fermeture non linéaire porte sur les variables temporelles, avant linéarisation.

### Q18
#### Solution

Le gain demandé est l'**inverse** de la pente de la figure 13, au neutre. En dérivant Q17 :

$$\boxed{H_6(p)=\left.\frac{\mathrm d\lambda_{45}}{\mathrm d\theta_{31}}\right|_0=\frac{b_xc_y-b_yc_x}{\ell(0)}}$$

C'est un gain en $\mathrm{m/rad}$, égal en valeur absolue au bras de levier de la force du vérin. Le signe correspond à la convention de sortie de Q17. Les graduations seules ne donnent pas la pente numérique.

### Q19
#### Solution

Posons $C_h=V_0/(2\beta)$, avec $\beta$ le module de compressibilité donné, et $P=P_a-P_b$. La loi de débit devient $Q=Sp\Lambda_{45}+C_h pP$. Une factorisation en deux blocs, utilisée ci-après, est $P=H_2(H_1Q-\Lambda_{45})$ avec :

$$\boxed{H_1(p)=\frac{1}{Sp}}$$

$$\boxed{H_2(p)=\frac{S}{C_h}=\frac{2\beta S}{V_0}}$$

Si le sommateur porte sur des **débits**, la même équation s'écrit $P=(Q-Sp\Lambda_{45})/(C_h p)$ : le bloc après ce sommateur est $1/(C_h p)$ et le retour vaut $Sp$. La position des étiquettes de l'annexe A4 n'est pas fournie.

### Q20
#### Solution

On isole successivement le faux châssis $3$, puis le cadre et la rampe $2$. On applique à chacun le **théorème du moment dynamique en $A$, projeté sur $\vec z_1$**, dans le modèle sans roulis du tracteur. La réaction du pivot parfait ne fournit pas de moment suivant son axe. Le vérin agit sur $3$ par $M=Fd$. Le couple transmis à $2$ par la suspension est :

$$C_s=k_r(\theta_{31}-\theta_{21})+k_v(\dot\theta_{31}-\dot\theta_{21}).$$

Par actions réciproques, son opposé agit sur $3$. Avec les inerties ramenées à l'axe, il vient $J_3\ddot\theta_{31}=M-C_s$ et $J_2\ddot\theta_{21}=C_s$, soit (1) et (2).

### Q21
#### Solution

Posons $D=k_r+k_vp$. Les rapports indépendants du découpage en blocs se déduisent de $(J_2p^2+D)\Theta_{21}=D\Theta_{31}$ et de $M=J_3p^2\Theta_{31}+J_2p^2\Theta_{21}$. En posant $J_\Sigma=J_2+J_3$, $t_v=k_v/k_r$ et $t_J^2=J_2J_3/(J_\Sigma k_r)$ :

$$\boxed{T_{21}=\frac{\Theta_{21}}{M}=\frac{1+t_vp}{J_\Sigma p^2(1+t_vp+t_J^2p^2)}}$$

$$\boxed{T_{31}=\frac{\Theta_{31}}{M}=\frac{1+t_vp+(J_2/k_r)p^2}{J_\Sigma p^2(1+t_vp+t_J^2p^2)}}$$

Pour réaliser le sommateur sous la forme $\Theta_{31}=H_5M-H_4\Theta_{21}$ de la réduction de Q24, la somme de (1) et (2) donne directement **$H_5=1/(J_3p^2)$ et $H_4=J_2/J_3$** : double intégrateur et gain pur. Dans un découpage par solides, le bloc de $\Theta_{31}$ vers $\Theta_{21}$ est $(1+t_vp)/(1+t_vp+(J_2/k_r)p^2)$. Ces identifications précisent les signaux choisis, sans préjuger de l'emplacement des numéros sur A4.

### Q22
#### Solution

Avant simplification, **$H_3$ est d'ordre quatre** : deux pôles à l'origine et deux pôles du premier ordre. Sur les décompositions de Bode, la cassure de pente $+20\ \mathrm{dB/décade}$ donne $\omega_z=1/\tau_0$, celles de pente $-20\ \mathrm{dB/décade}$ donnent $1/\tau_1$ et $1/\tau_2$. Les $\tau_i$ sont en secondes.

Si $g_i$ est le niveau en dB de la droite du double intégrateur à $\omega_i$, alors :

$$\boxed{|K|=\omega_i^2\,10^{g_i/20}}$$

L'unité de $K$ est celle de $H_3$ divisée par $\mathrm{s^2}$, soit $\mathrm{rad/(N\,m\,s^2)}$ pour un rapport angle/couple. Il n'y a ni courbes ni valeurs de graduations exploitables sur la figure 15 extraite.

### Q23
#### Solution

Une cassure de zéro et une cassure de pôle presque confondues ont des effets opposés sur le gain et sur la phase. Si $\tau_0\simeq\tau_i$, leur quotient est voisin de 1 dans la bande étudiée. En notant $j$ l'indice de l'autre pôle :

$$\boxed{H_3(p)\simeq\frac{K'}{p^2(1+\tau'p)},\qquad K'=K,\quad \tau'=\tau_j}$$

En particulier, si c'est $\tau_1$ qui est proche de $\tau_0$, on conserve $\tau_2$. Le $K'$ se lit sur l'asymptote de basse fréquence et $\tau'$ à la cassure restante ; leurs valeurs numériques manquent comme à la Q22.

### Q24
#### Solution

L'entrée est $U$, avec $Q=K_{sd}U$. On a $\Lambda_{45}=H_6\Theta_{31}$ et $M=SdP$. Avec les rapports de Q21, l'élimination de $P$ dans la loi de débit donne, **indépendamment de la numérotation des blocs** :

$$\boxed{F_{\rm DYN}=\frac{\Theta_{21}}{U}=\frac{K_{sd}Sd\,T_{21}}{C_h p+S^2d\,pH_6T_{31}}}$$

Pour la factorisation de Q19 et Q21, posons $A=SdH_2$, $B=T_{21}$ (bloc mécanique d'ordre quatre, noté $H_3$ pour l'entrée couple $Fd$ et la sortie $\Theta_{21}$). Alors $T_{31}=H_5-BH_4$, d'où la forme demandée :

$$\boxed{F_{\rm DYN}=\frac{ABH_1K_{sd}}{1+AH_6(H_5-BH_4)}}$$

Le signe $+$ au dénominateur provient de ce que le déplacement du piston absorbe une partie du débit qui, vérin bloqué, servirait à comprimer le fluide.

### Q25
#### Solution

La boucle ouverte non corrigée est $L_0=1/[p(1+p)]$. La condition de coupure est $\omega_c^2(1+\omega_c^2)=1$. On obtient :

$$\boxed{\omega_{0\mathrm{dB}}=\sqrt{\frac{\sqrt5-1}{2}}\simeq0{,}79\ \mathrm{rad/s}}$$

À cette pulsation, la phase vaut $-90^\circ-\arctan\omega_c\simeq-128^\circ$. **La marge de phase est donc d'environ $52^\circ$.** Le critère de marge minimale de l'Id 1.6.3 est satisfait sans correction si son seuil ne dépasse pas cette marge ; ce seuil ne figure pas dans l'extrait.

### Q26
#### Solution

C'est un **correcteur à avance de phase normalisé**. À la pulsation de maximum d'avance $\omega_m=1/(\tau\sqrt a)$, le facteur $(1+a\tau p)/(1+\tau p)$ a pour module $\sqrt a$. Le préfacteur $1/\sqrt a$ ramène le gain à 0 dB à cette pulsation. **En centrant l'avance sur $\omega_{0\mathrm{dB}}$, on conserve la coupure tout en augmentant la marge de phase.** Sans ce centrage la coupure n'est pas en général conservée.

### Q27
#### Solution

Soit $M_{\rm req}$ la marge demandée. Si elle dépasse la marge $M_0$ de Q25, l'avance à fournir à la limite est $\varphi_m=M_{\rm req}-M_0$. D'où, pour $0<\varphi_m<90^\circ$ :

$$\boxed{a=\frac{1+\sin\varphi_m}{1-\sin\varphi_m}}$$

$$\boxed{\tau=\frac{1}{\omega_{0\mathrm{dB}}\sqrt a}\simeq\frac{1{,}27}{\sqrt a}\ \mathrm s}$$

Pour une inégalité stricte, choisir une avance légèrement supérieure. Si $M_{\rm req}\leq M_0$, aucune avance n'est nécessaire au titre de cette seule exigence. Il manque $M_{\rm req}$ pour donner le couple numérique demandé.

### Q28
#### Solution

Sur la réponse à un échelon, il faut comparer la valeur finale à la consigne, puis relever le temps d'entrée **définitive** dans la bande de tolérance et, si requis, le dépassement. La boucle stable à retour unitaire avec intégrateur non compensé donne une erreur permanente nulle sur échelon. Le réglage de Q27 vise la marge de l'Id 1.6.3 pour le correcteur à avance de phase.

**La courbe du PID optimisé et les seuils des Id 1.6.1 à 1.6.3 manquent : une validation chiffrée des trois exigences n'est pas possible.** La marge de la boucle munie du PID ne se déduit pas de sa seule réponse indicielle, ni automatiquement de celle obtenue avec un autre correcteur.

### Q29
#### Solution

Pour une consigne inchangée et $L=C F_{\rm DYN2}$, la perturbation $\Theta_{10}$ est ajoutée en sortie. Pour l'échelon de $0{,}1$ rad :

$$\boxed{\Delta\Theta_{20}(p)=\frac{0{,}1}{p}\,\frac{1}{1+L(p)}}$$

La courbe **saute de $+0{,}1$ rad puis revient vers zéro** : la boucle est strictement propre et, supposée stable, a un gain statique infini en boucle ouverte. Plus précisément, si $y_u(t)$ est la réponse de suivi à un échelon unitaire avec le même correcteur, il faut tracer $0{,}1[1-y_u(t)]$. Un dépassement en suivi devient un passage sous zéro en rejet. La stabilisation par rapport au sol est acquise en régime permanent ; le délai et la tolérance de l'Id 1.4.3.1 restent à contrôler.

## Bilan

Le ressort réglé à $4\,500\ \mathrm N$ est compatible avec le seuil d'escamotage de $490\ \mathrm{N\,m}$. La tenue en virage exige en plus de comparer cette précontrainte au **maximum** d'effort de chaque rampe. En roulis, la suspension passive filtre le transitoire sans corriger le dévers permanent ; l'asservissement change cette conclusion en rejetant un échelon de perturbation. La coupure non corrigée et la marge de phase sont calculables sans le document-réponse : $0{,}79\ \mathrm{rad/s}$ et $52^\circ$.
