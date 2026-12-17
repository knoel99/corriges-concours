# Mines-Ponts PSI — Sciences industrielles 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**I — Présentation.** Le manipulateur cartésien FESTO EXCM-30 déplace une visseuse au moyen de deux moteurs et d'une seule courroie crantée. L'épreuve, d'une durée de 4 h sans calculatrice, étudie la commande de sauvegarde, la transformation des coordonnées du chariot en rotations motrices, les asservissements, puis la tenue mécanique des guidages. Le client exige notamment une erreur de position inférieure à 0,05 mm, un dépassement inférieur à 5 % et un transfert entre deux positions en moins de 2 s.

Le document-réponse et les annexes annoncées ne figurent pas dans l'extrait. Les commandes sont donc précisées par leurs effets physiques ; les résultats dépendant d'une lecture graphique manquante sont donnés sous forme exploitable sans inventer cette lecture.

## Partie II — Établissement de la logique de commande

**II.1 et II.2 — Processus normal et mode de sauvegarde**

### Q1
#### Solution

| État de départ | Garde | État d'arrivée |
|---|---|---|
| Mode manuel | `dysfonc = 1` | Mode_sauvegarde |
| Mode automatique | `dysfonc = 1` | Mode_sauvegarde |
| Mode_sauvegarde | `outil_haut = 1` | Retour en PI |

La transition de défaut est prioritaire sur la poursuite du mode en cours. **Le retour en position initiale n'est autorisé qu'après confirmation de la remontée.** La disparition du défaut n'est pas une garde demandée pour cette transition.

### Q2
#### Solution

À l'entrée dans `Mode_sauvegarde`, **imposer la consigne de vitesse constante `v_mini`**. Dans l'état, **commander la remontée de la visseuse tant que `outil_haut = 0`**. La sortie de l'état sur `outil_haut = 1` met fin à cette commande de remontée et permet le retour en PI.

**II.3.1 — Modèle géométrique direct**

### Q3
#### Solution

Notons $\ell_1$ la longueur de courroie entre A et D, et $\ell_2$ celle du trajet analogue entre I et L. Hors enroulements constants, leurs parties variables sont respectivement $x_1+y_1$ et $x_2+y_2$.

On définit $\sigma_i=+1$ si la rotation positive de $P_i$ **débite** de la courroie sur le trajet $\ell_i$, et $\sigma_i=-1$ si elle en **reprend**. C'est la tangente à la poulie sur l'annexe 1 qui fixe ce signe. Posons $q_i=\sigma_i\Delta\theta_i$ : $q_i$ est une rotation algébrique comptée dans le sens du débit.

$P_2$ bloquée, une rotation de $P_1$ fait passer en D une longueur $R_P|\Delta\theta_1|$, sans glissement. Le trajet AD s'allonge de cette quantité si la courroie est fournie vers A, et se raccourcit sinon. En échangeant les poulies, il vient :

$$\boxed{\Delta x_1+\Delta y_1=R_P q_1}$$

$$\boxed{\Delta x_2+\Delta y_2=R_P q_2}$$

Il s'agit d'une variation de la longueur du **trajet occupé**, non d'une déformation de la courroie.

### Q4
#### Solution

$L_x$ et $L_y$ étant constants, les quatre contraintes sur les variations sont :

$$\begin{aligned}
\Delta x_1+\Delta x_3&=0,\\
\Delta y_1+\Delta y_2&=0,\\
\Delta x_1&=\Delta x_2,\\
\Delta x_3&=\Delta x_4.
\end{aligned}$$

### Q5
#### Solution

L'équation de débit côté A devient $\Delta x_2-\Delta y_2=R_P q_1$. Son addition puis sa soustraction à l'équation côté L donnent le modèle direct :

$$\boxed{\Delta x_2=\frac{R_P}{2}\left(\sigma_1\Delta\theta_1+\sigma_2\Delta\theta_2\right)}$$

$$\boxed{\Delta y_2=\frac{R_P}{2}\left(-\sigma_1\Delta\theta_1+\sigma_2\Delta\theta_2\right)}$$

### Q6
#### Solution

**II.3.2 — Modèle géométrique inverse.** Comme $\sigma_i^2=1$, les rotations à commander sont :

$$\boxed{\Delta\theta_1=\frac{\sigma_1}{R_P}(\Delta x_2-\Delta y_2)}$$

$$\boxed{\Delta\theta_2=\frac{\sigma_2}{R_P}(\Delta x_2+\Delta y_2)}$$

### Q7
#### Solution

Pour $\Delta y_2=0$, il faut $q_1=q_2=\Delta x_2/R_P$. **Les deux moteurs tournent de la même quantité en valeur absolue.** Pour augmenter $x_2$, $P_1$ débite vers A et $P_2$ vers L ; pour diminuer $x_2$, toutes deux reprennent de la courroie. Les signes moteurs sont donc $(\sigma_1,\sigma_2)$ dans le premier cas et $(-\sigma_1,-\sigma_2)$ dans le second. Pour des tangences en miroir et des rotations repérées autour du même axe orienté, deux débits de même signe correspondent à des sens de rotation opposés vus de dessus.

**II.4 — Retour en position initiale**

### Q8
#### Solution

Soient $X_m$ et $Y_m$ les tests d'atteinte de `x_mini` et `y_mini`. Dans le tableau, **débiter** et **reprendre** se rapportent aux trajets AD pour $M_1$, IL pour $M_2$. Tout moteur non bloqué tourne à la vitesse absolue prescrite.

| Tests | Trajectoire à commander | $M_1$ | $M_2$ |
|---|---|---|---|
| Ni $X_m$ ni $Y_m$ | Diagonale, $x_2$ et $y_2$ décroissent également | Bloquer | Reprendre |
| $X_m$ seul | Maintenir $x_2$, diminuer $y_2$ | Débiter | Reprendre |
| $Y_m$ seul | Diminuer $x_2$, maintenir $y_2$ | Reprendre | Reprendre |
| $X_m$ et $Y_m$ | PI atteinte | Bloquer | Bloquer |

Réévaluer les tests jusqu'à la dernière ligne, puis terminer le programme. En particulier, si les deux limites sont atteintes simultanément, **aucun mouvement le long d'un bord n'est nécessaire**.

## Partie III — Commande des axes du manipulateur

**III.1.1 — Raideur équivalente de la courroie**

### Q9
#### Solution

Au nœud mécanique K de translation, relier la **masse $M_t$** représentant E et le port mobile d'un **capteur idéal de position en translation**. La référence de mesure est le bâti 0 : relier à 0 le second port mécanique si le capteur est relatif. Connecter la sortie **position** du capteur à l'**écran temporel**, via un convertisseur de signal physique si la palette le requiert. Le capteur mesure ainsi $x$, et non le déplacement $x_c$ imposé côté poulie. Dans le modèle équivalent, le ressort $K_{\rm eq}$ est **entre** ces deux nœuds.

### Q10
#### Solution

Après la fin de la rampe, à $t=0{,}035\ \mathrm{s}$, $x_c$ est constant. Sans dissipation, l'équation est $M_t\ddot x+K_{\rm eq}(x-x_c)=0$. Si $t_n$ et $t_{n+j}$ désignent deux maxima distants de $j$ périodes :

$$T=\frac{t_{n+j}-t_n}{j}.$$

$$\boxed{K_{\rm eq}=\frac{4\pi^2 M_t}{T^2}}$$

Avec $M_t=1\ \mathrm{kg}$, cela donne $K_{\rm eq}\simeq 39{,}5/T_{\rm s}^2$ en $\mathrm{N\,m^{-1}}$, où $T_{\rm s}$ est la valeur de $T$ en secondes. **La trace de la figure 9 manque : ni la durée ni le retard de la rampe ne donnent $T$.**

**III.1.2 — Modèle de connaissance mécanique**

### Q11
#### Solution

Dans le bâti supposé galiléen, on isole l'ensemble rotor RM–poulie PM. Le moment dynamique sur l'axe fixe en D vaut $J_R\dot\omega_m$. Les couples projetés sont le couple moteur $c_m$, le frottement $-f_1\omega_m$ et le couple résistant de courroie $-R_P t_c$, avec $t_c$ positif lorsque la courroie entraîne E selon $+\vec x$. Les réactions idéales du pivot ne contribuent pas sur son axe.

$$J_R\dot\omega_m=c_m-R_P t_c-f_1\omega_m.$$

En conditions initiales nulles, avec $T_c$ transformée de $t_c$ :

$$\boxed{B_1(p)=\frac{\Omega_m(p)}{C_m(p)-R_P T_c(p)}=\frac{1}{J_Rp+f_1}}$$

Le retour de l'effort en couple vaut **$B_3=R_P$**, le signe moins étant au sommateur. Le non-glissement donne de même $V_c=R_P\Omega_m$ pour le bloc direct $B_2$.

### Q12
#### Solution

Pour les déplacements comptés depuis l'équilibre, la loi du ressort est $t_c=K_{\rm eq}(x_c-x)$. L'entrée du bloc est la **différence de vitesses** ; par conséquent :

$$\boxed{B_4(p)=\frac{T_c(p)}{V_c(p)-V_x(p)}=\frac{K_{\rm eq}}{p}}$$

### Q13
#### Solution

On isole E. Le théorème de la résultante dynamique projeté sur $\vec x$ donne $M_t\dot v_x=t_c-f_2 v_x$. Le poids et les actions idéales de guidage n'ont pas de composante sur la direction horizontale libre ; le frottement visqueux est compté séparément. Ainsi :

$$\boxed{B_5(p)=\frac{V_x(p)}{T_c(p)}=\frac{1}{M_t p+f_2}}$$

### Q14
#### Solution

Posons $k_e=K_{\rm eq}$ et $R=R_P$. L'élimination de $T_c=(M_t p+f_2)V_x$ donne $R\Omega_m=[1+p(M_t p+f_2)/k_e]V_x$. En reportant dans l'équation du rotor :

$$H(p)=\frac{R k_e}{(J_Rp+f_1)[k_e+p(M_t p+f_2)]+R^2 k_e(M_t p+f_2)}.$$

Pour le dénominateur $a_0+a_1p+a_2p^2+a_3p^3$, le tableau est :

| Coefficient | Expression |
|---|---|
| $a_0$ | $k_e(f_1+R^2 f_2)$ |
| $a_1$ | $k_e(J_R+R^2 M_t)+f_1 f_2$ |
| $a_2$ | $J_R f_2+M_t f_1$ |
| $a_3$ | $J_R M_t$ |

### Q15
#### Solution

Soient $p_r$ le pôle réel et $p_\pm$ les pôles conjugués. La justification à lire sur la figure 11 est la séparation entre **un pôle réel stable dominant à basse fréquence** et une paire stable de module nettement supérieur. Pour $|p|$ de l'ordre de $|p_r|$ et petit devant $|p_\pm|$, les facteurs $1-p/p_\pm$ sont assimilés à 1. En conservant le gain statique :

$$\boxed{H_a(p)=\frac{H(0)}{1-p/p_r}}$$

Les coordonnées des pôles ne sont pas lisibles. Cette approximation ne décrit pas les oscillations à la fréquence du mode élastique.

### Q16
#### Solution

À $p$ fixé, on divise le numérateur et le dénominateur de Q14 par $k_e$, puis on fait tendre $k_e$ vers l'infini :

$$\boxed{H_a(p)=\frac{R_P}{f_1+R_P^2 f_2+(J_R+R_P^2 M_t)p}}$$

Le gain $K=R_P/(f_1+R_P^2 f_2)$ et la constante de temps $\tau=(J_R+R_P^2 M_t)/(f_1+R_P^2 f_2)$ sont **indépendants de la raideur**. C'est le modèle à transmission rigide, pas une validation du dépassement de l'axe réel.

**III.2.1 à III.2.3 — Commande des moteurs et précision de positionnement**

### Q17
#### Solution

Soit $n$ le nombre de fentes **par piste**, effacé dans le texte. Le comptage des deux fronts sur les deux voies donne $4n$ points par tour. Le top zéro est un index et non une cinquième série de fronts.

$$\boxed{K_{\rm pos}=\frac{4n}{2\pi}=\frac{2n}{\pi}\ \mathrm{pt\,rad^{-1}}}$$

### Q18
#### Solution

À la position demandée, l'écart du comparateur doit être nul : $K_a X_{\rm cons}=K_{\rm pos}\Theta_m$ pour $X_{\rm cons}=R_P\Theta_m$. D'où :

$$\boxed{K_a=\frac{K_{\rm pos}}{R_P}=\frac{2n}{5\pi}\ \mathrm{pt\,mm^{-1}}}$$

### Q19
#### Solution

L'incrément de translation pour un micro-pas sur l'axe équivalent vaut :

$$\boxed{\delta x=R_P\frac{2\pi}{N_{\rm pas}}=\frac{\pi}{200}\ \mathrm{mm}\simeq0{,}016\ \mathrm{mm}}$$

Même un incrément entier est inférieur à $0{,}05\ \mathrm{mm}$ ; l'erreur d'arrondi au pas le plus proche est au plus $\delta x/2$. **La résolution de commande est compatible avec l'exigence**, indépendamment des erreurs de mesure et des pertes de pas.

**III.2.4 — Boucle tachymétrique**

### Q20
#### Solution

Notons $g_\Omega$ le gain statique de boucle ouverte sans correction, la boucle étant ramenée à retour unitaire en vitesse. Avec un adaptateur étalonné $K_b=K_{\rm vit}$, il vaut $K_m K_{\rm vit}$ pour un gain de correcteur unitaire. Pour un échelon de $1\ \mathrm{rad\,s^{-1}}$, le théorème de la valeur finale donne l'écart en vitesse :

$$\boxed{\varepsilon_{\Omega,\infty}=\frac{1}{1+g_\Omega}\ \mathrm{rad\,s^{-1}}}$$

L'écart au comparateur en unités de mesure serait multiplié par $K_{\rm vit}$. **L'erreur est non nulle : exigence non respectée.** Le gain numérique de la boucle réduite n'est pas lisible sur la figure 15.

### Q21
#### Solution

Le correcteur $C_\Omega(p)=K_{\rm cor}(1+1/(T_i p))$ introduit un intégrateur : le gain de boucle devient infini en continu. **En boucle fermée stable et étalonnée, l'erreur permanente sur un échelon de vitesse devient nulle.** L'action proportionnelle permet d'agir sur la dynamique du transitoire.

### Q22
#### Solution

Sur R4, tracer les horizontales **19 et $21\ \mathrm{rad\,s^{-1}}$** et la verticale $t=30\ \mathrm{ms}$. Retenir exactement les gains pour lesquels la vitesse tend vers $20\ \mathrm{rad\,s^{-1}}$ et reste dans cette bande à partir de $30\ \mathrm{ms}$ au plus tard. Le premier passage à 20 ne suffit pas. Les valeurs candidates et les courbes R4 ne sont pas fournies.

**III.2.5 — Boucle de position**

### Q23
#### Solution

La vitesse est intégrée pour obtenir la position. Pour le modèle de position conduisant au second ordre demandé, on identifie un intégrateur suivi d'un premier ordre. En notant $A>0$ le gain de l'intégrateur et $\tau_b>0$ la constante de temps du pôle supplémentaire :

$$\boxed{H_{{\rm bo},\theta}(p)=\frac{A}{p(1+\tau_b p)}}$$

Tracer l'asymptote à $-20\ \mathrm{dB/décade}$ puis celle à $-40\ \mathrm{dB/décade}$. Leur intersection donne $\omega_b=1/\tau_b$. À une pulsation $\omega_\ell$ sur la première droite, d'ordonnée $G_\ell$ en dB, on a $A=\omega_\ell 10^{G_\ell/20}$. La phase passe de $-90^\circ$ à $-180^\circ$ et vaut $-135^\circ$ à la cassure. **R5 manque pour identifier numériquement $A$ et $\tau_b$.**

### Q24
#### Solution

L'adaptation de Q18 permet de fermer la boucle dans les mêmes unités de position :

$$\boxed{H_{{\rm bf},\theta}(p)=\frac{A}{\tau_b p^2+p+A}}$$

Le gain statique est 1. Par identification à la forme canonique du second ordre :

$$\boxed{\omega_n=\sqrt{\frac{A}{\tau_b}}}$$

$$\boxed{\xi=\frac{1}{2\sqrt{A\tau_b}}}$$

### Q25
#### Solution

Pour un échelon unitaire, la valeur finale vaut 1. Si $4A\tau_b>1$, l'excès du premier maximum au-dessus de 1 est :

$$\boxed{d_1=\exp\!\left(-\frac{\pi\xi}{\sqrt{1-\xi^2}}\right)=\exp\!\left(-\frac{\pi}{\sqrt{4A\tau_b-1}}\right)}$$

Sinon il n'y a pas de dépassement. Le dépassement en pourcentage est $100d_1$. Le critère $d_1<0{,}05$ équivaut à $\xi>\xi_5$, avec $\xi_5=\ln(20)/\sqrt{\pi^2+\ln^2(20)}\simeq0{,}690$. **Sans le produit $A\tau_b$ issu de R5, le dépassement non corrigé ne peut pas être chiffré ni déclaré conforme.**

### Q26
#### Solution

Pour le correcteur de position $C_\theta=k>0$ :

$$\boxed{H_{{\rm bf},\theta{\rm\,cor}}(p)=\frac{kA}{\tau_b p^2+p+kA}}$$

L'amortissement devient $1/(2\sqrt{kA\tau_b})$. Le gain limite est donc :

$$\boxed{k_{\rm lim}=\frac{1}{4\xi_5^2 A\tau_b}\simeq\frac{0{,}525}{A\tau_b}}$$

**Choisir $0<k<k_{\rm lim}$** : à la valeur limite, le dépassement vaut exactement 5 %, et non strictement moins.

### Q27
#### Solution

$H_{{\rm bo},\theta{\rm\,cor}}=kH_{{\rm bo},\theta}$. Translater **tout** le gain de $20\log_{10} k$ dB, sans déplacer la cassure ni modifier les pentes. La courbe réelle passe à environ 3 dB sous l'intersection des asymptotes à $\omega_b$. **La phase réelle et son tracé asymptotique sont inchangés** ; la phase réelle vaut $-90^\circ-\arctan(\tau_b\omega)$, l'arctangente étant exprimée en degrés.

### Q28
#### Solution

Le polynôme caractéristique $\tau_b p^2+p+kA$ est du second degré à coefficients strictement positifs : les deux pôles sont à partie réelle strictement négative. **La boucle fermée est stable.**

La phase n'atteint pas $-180^\circ$ à pulsation finie : **$M_G=+\infty$** pour ce modèle. Au passage réel à 0 dB, posons $u=\tau_b\omega_c$ :

$$u\sqrt{1+u^2}=kA\tau_b.$$

$$\boxed{M_\varphi=90^\circ-\arctan u}$$

Au gain limite de Q26, $u\simeq0{,}475$ et $M_\varphi\simeq64{,}6^\circ$ ; à un gain inférieur, la marge augmente. Sur R5, il faudrait reporter l'abscisse du passage à 0 dB sur la courbe de phase et mesurer l'écart à $-180^\circ$. **Les seuils de 10 dB et de $40^\circ$ sont satisfaits par le modèle corrigé.**

### Q29
#### Solution

La boucle de position conserve un intégrateur en boucle ouverte : en boucle fermée stable, **l'erreur statique sur un échelon de position est nulle** dans le modèle continu. Le choix de Q26 satisfait le dépassement et les marges ; la résolution de commande est suffisante d'après Q19. **Un correcteur proportionnel convient donc en position**, sous l'hypothèse d'une boucle tachymétrique convenablement réglée. Le temps de réponse tachymétrique ne constitue pas, à lui seul, une mesure du temps de transfert entre deux vis.

## Partie IV — Réalisation des guidages en translation du manipulateur

**IV.1 — Modélisation cinématique**

### Q30
#### Solution

| Solides | Liaison |
|---|---|
| Bâti 0 – traverse 1 | **Deux** glissières de direction $\vec x$ en parallèle, une à chaque extrémité de la traverse |
| Traverse 1 – chariot 2 | Une glissière de direction $\vec y$ |
| Chariot 2 – porte-outil 3 | Un encastrement |
| Porte-outil 3 – coulisseau 4 | Une glissière de direction $\vec z$ |
| Coulisseau 4 avec corps de visseuse – broche 5 | Un pivot d'axe $(G_5,\vec z)$ |

### Q31
#### Solution

Sur R8, disposer **deux rails parallèles à $\vec x$**, solidaires de 0 ; relier leurs deux patins aux deux bouts du **même solide 1**. Sur 1, orienter le rail du chariot selon $\vec y$, et lier son patin à 2. Solidariser 3 au plateau de 2 ; porter sur 3 le rail vertical, avec son patin solidaire de 4. Ne représenter ni motorisation ni pivot de broche.

**IV.2 — Liaison entre la traverse et le bâti**

### Q32
#### Solution

Les deux glissières fournissent dix inconnues de liaison, mais l'unique translation libre selon $\vec x$ laisse seulement cinq contraintes indépendantes. D'où **$h=10-5=5$**. Le double guidage améliore la rigidité sous charge déportée. Il exige en contrepartie un montage précis des rails, sous peine de contraintes internes, de frottement excessif ou de coincement.

## Partie V — Compatibilité de l'axe Z embarqué avec le manipulateur

**V.1 et V.2 — Charges admissibles et action mécanique sur le chariot**

### Q33
#### Solution

L'axe $(G_5,\vec z)$ est axe de révolution de la répartition de masse. Il est principal d'inertie, avec égalité des moments transverses et nullité des produits d'inertie :

$$[I(G_5,5)]_{\mathcal B_5}=
\begin{pmatrix}
A_5&0&0\\
0&A_5&0\\
0&0&C_5
\end{pmatrix}.$$

### Q34
#### Solution

Posons $a_x=\dot v_x$ et $a_z=\dot v_z$. Le point $G_5$ est sur l'axe de rotation ; son accélération est $a_x\vec x+a_z\vec z$. Le moment cinétique en $G_5$, égal à $C_5\omega_z\vec z$, est constant dans 0. Le moment dynamique en $G_5$ est donc nul. Par transport en $O_2$ :

$$\boxed{\vec\delta(O_2,5/0)\cdot\vec y=m_5(z_5 a_x-x_5 a_z)}$$

### Q35
#### Solution

On isole $\Sigma=\{3,4,5\}$ dans le référentiel galiléen du bâti, en déplacement sans action de la pièce à visser. Les actions extérieures sont les poids et l'action de 2 sur 3. Cette dernière a pour moment projeté **$-M_{32}$** en $O_2$. Les moments dynamiques centraux sont nuls pour 3 et 4 en translation, et pour 5 d'après Q34. Seuls 4 et 5 accélèrent verticalement.

Le théorème du moment dynamique en $O_2$, projeté sur $\vec y$, donne :

$$-M_{32}+g\sum_{i=3}^{5}m_i x_i
=a_x\sum_{i=3}^{5}m_i z_i-a_z(m_4x_4+m_5x_5).$$

$$\boxed{M_{32}=g\sum_{i=3}^{5}m_i x_i-a_x\sum_{i=3}^{5}m_i z_i+a_z(m_4x_4+m_5x_5)}$$

### Q36
#### Solution

Il faut lire **le maximum de $|M_{32}|$**, et non le point d'ordonnée algébrique la plus grande. Posons $C=g\sum m_i x_i$, $S_z=\sum m_i z_i$ et $B=m_4x_4+m_5x_5$. Puisque $M_{32}=C-S_z a_x+B a_z$ est affine, il suffit de comparer les quatre coins des plages d'accélération. Pour des extrêmes symétriques $\pm a_{x,\max}$ et $\pm a_{z,\max}$ :

$$\boxed{|M_{32}|_{\max}=|C|+a_{x,\max}|S_z|+a_{z,\max}|B|}$$

Prendre les signes de $a_x$ et $a_z$ qui font s'ajouter les trois termes en valeur absolue. Les graduations et la légende de la figure 18 sont extraites, mais pas les droites ; **le couple signé et son ordonnée ne se lisent pas sur ces seules graduations**.

### Q37
#### Solution

Posons $m_\Sigma=m_3+m_4+m_5$ et $m_{45}=m_4+m_5$. La résultante dynamique verticale donne $-Z_{32}-m_\Sigma g=m_{45}a_z$. Avec $L_{32}=N_{32}=0$, le facteur de charge est donc, pour des efforts en N et un moment en $\mathrm{N\,m}$ :

$$\boxed{f_v=\frac{|m_\Sigma g+m_{45}a_z|}{100}+\frac{|M_{32}|}{67}}$$

Avec $m_\Sigma\simeq1\ \mathrm{kg}$ et $|a_z|\le10\ \mathrm{m\,s^{-2}}$, on a $|Z_{32}|\le20\ \mathrm N$ pour cette estimation de masse. En prenant comme enveloppe la fenêtre graduée de la figure 18, de $-2{,}5$ à $+1{,}5\ \mathrm{N\,m}$, pour des tracés non tronqués :

$$f_v\le\frac{20}{100}+\frac{2{,}5}{67}<0{,}24.$$

**Le chargement est compatible avec les guidages dans la configuration étudiée.** Il s'agit d'une majoration suffisante, pas de la valeur exacte au point de Q36 ; la lecture du moment et la répartition de la masse mobile verticale manquent pour cette dernière.

## Bilan

Les deux débits de courroie déterminent indépendamment les deux coordonnées du chariot. L'élasticité ajoute un mode oscillant, absent du modèle mécanique réduit. La correction intégrale en vitesse, puis proportionnelle en position, permet de satisfaire les critères de précision et de stabilité du modèle. Le double guidage est hyperstatique d'ordre 5 ; le facteur de charge peut être contrôlé par majoration sans confondre masse embarquée et masse en accélération verticale. Les sélections numériques qui exigent les courbes originales restent conditionnées à leur lecture.
