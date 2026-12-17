# Mines-Ponts PSI — Sciences industrielles 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fb6e23d9119b7ba6fa54c9e1642ed4fa27f5eef1#diff-bad2f0029f4cbce9fd9cd7b3d868d0cf7f3bcc4db3457e247f812e776cd9cdae) |

## Présentation du sujet

L’épreuve, d’une durée de 4 h sans calculatrice, étudie un des trois pendules du sismomètre martien VBB. Les questions portent sur son réglage d’équilibre et son mécanisme de positionnement (Q1 à Q11), sa sensibilité mécanique à une accélération du sol (Q12 à Q22), puis sa régulation par deux bobines de contre-réaction (Q23 à Q30).

## 2 — Réglage de la position d’équilibre du pendule

**2.1 — Compensation de la gravité terrestre**

### Q1
#### Solution

On isole $S=\{2+3\}$ dans le référentiel terrestre supposé galiléen pour l’essai statique. Les actions extérieures sont les poids de (2) et de (3), la réaction de guidage du bâti et l’action de rappel du système ressort/articulation. La réaction de pivot parfait n’a pas de moment sur l’axe de rotation ; le terme de frottement visqueux est nul au repos.

L’annexe 2 donne $\overrightarrow{O_1G_2}=a\vec y_2$ et $\overrightarrow{O_1G_3}=-b\vec y_2$. Le théorème du moment statique en $O_1$, projeté sur $\vec z_1$, donne :

$$
\boxed{(aM_2-bm_3)g_T\sin\alpha_{\rm eq}+C_0-k(\alpha_{\rm eq}-\alpha_0)=0.}
$$

### Q2
#### Solution

À angle d’équilibre identique, le couple de rappel est identique. Il faut égaler les moments de pesanteur du pendule équipé sur Terre et du pendule seul sur Mars :

Les deux moments ont le même facteur $\sin\alpha_{\rm eq}$. En égalant leurs coefficients, on obtient :

$$
g_T(aM_2-bm_3)=g_MaM_2.
$$

$$
\boxed{b m_3=aM_2\left(1-\frac{g_M}{g_T}\right).}
$$

Le moment du contrepoids s’oppose à l’excès de moment du poids du pendule sur Terre.

**2.2 — Conception d’un mécanisme de translation du centre d’inertie du pendule**

### Q3
#### Solution

Le graphe relie les deux sommets (2) et (4) par quatre arêtes en parallèle. La figure 5 donne **deux pivots glissants** d’axe $(M,\vec y_2)$ pour les portées de gauche et **deux pivots glissants** d’axe $(N,\vec y_2)$ pour celles de droite. Le nombre de boucles indépendantes est :

$$
\boxed{\gamma=4-2+1=3.}
$$

### Q4
#### Solution

Le seul mouvement de (4) par rapport à (2) est la translation selon $\vec y_2$, donc $m_u=1$. Aucun solide intermédiaire ne peut se déplacer, d’où $m_i=0$.

La glissière équivalente impose cinq contraintes indépendantes. Chaque pivot glissant a deux degrés de liberté et apporte quatre contraintes élémentaires. Le nombre de contraintes redondantes vaut donc :

$$
\boxed{h=4\times4-5=11.}
$$

Les appuis redondants répartissent les efforts et rigidifient le guidage, notamment pour supporter les sollicitations du transport et du lancement. Ils exigent en contrepartie un alignement précis des portées pour éviter le coincement.

### Q5
#### Solution

Le contact sans jeu associe des faces d’appui de normale $\vec y_5$ et des flancs plans. Côté arbre (5), les flancs ont pour normale $\vec x_5$ et la rainure suit $\vec z_5$. Côté vis (v), les flancs ont pour normale $\vec z_5$ et la rainure suit $\vec x_5$. Chaque contact est une glissière orientée selon la longueur de la rainure.

Sur la perspective, relier (5) à (N) par le symbole de glissière parallèle à $\vec z_5$, puis (N) à (v) par le symbole parallèle à $\vec x_5$. Placer les deux symboles sur les faces opposées de la noix.

### Q6
#### Solution

La composition des deux translations permet tout décalage transversal compatible avec les courses des rainures, **entre arbres parallèles**. Elle ne procure ni translation axiale ni liberté angulaire relative.

| Défaut, dans l’ordre du cahier-réponses | Rattrapé ? |
|---|---|
| Basculement $\delta\theta_x$ autour de $\vec x_2$ | NON |
| Décalage $\delta\ell_z$ suivant $\vec z_1$ | OUI |
| Basculement $\delta\theta_z$ autour de $\vec z_1$ | NON |
| Décalage $\delta\ell_x$ suivant $\vec x_2$ | OUI |
| Décalage axial $\delta\ell_y$ suivant $\vec y_2$ | NON |

**2.3 — Validation de la précision du positionnement du centre d’inertie du pendule**

### Q7
#### Solution

La liaison équivalente (4)/(2) étant une glissière, **$\omega_{4/2}=0$**, même pendant le déplacement de (4). Dans le référentiel du porte-satellites (5), la relation d’engrènement entre le soleil (7) et la couronne intérieure (4), par l’intermédiaire du satellite (6), donne :

$$
Z_7(\omega_{7/2}-\omega_{5/2})=-Z_4(\omega_{4/2}-\omega_{5/2}).
$$

Par conséquent :

$$
\begin{aligned}
k&=\frac{Z_7}{Z_7+Z_4}\\
 &=\frac{12}{12+36}\\
 &=\frac14.
\end{aligned}
$$

### Q8
#### Solution

Les rapports des quatre étages identiques en série se multiplient :

$$
\boxed{k_g=k^4=\frac{1}{256}.}
$$

### Q9
#### Solution

Un pas moteur représente $1/N_m$ tour à l’entrée ; la vis tourne de $k_g/N_m$ tour, puisque le joint d’Oldham est homocinétique. En valeur absolue :

$$
\boxed{d_v=\frac{p_vk_g}{N_m}.}
$$

Avec $p_v=0{,}35\ \mathrm{mm/tr}$ et $N_m=20\ \mathrm{pas/tr}$, on trouve **$d_v\simeq 0{,}068\ \mathrm{\mu m}$ par pas**. Cet incrément est très inférieur à $3\ \mathrm{\mu m}$ : la résolution théorique est compatible avec l’exigence 1.1, hors jeux et autres erreurs mécaniques.

### Q10
#### Solution

Un **jeu d’inversion** dans les engrenages du réducteur ou dans le système vis-écrou convient. Au changement de sens, il faut passer du contact sur un flanc au contact sur le flanc opposé avant de transmettre à nouveau le mouvement.

### Q11
#### Solution

On compare le déplacement mesuré après inversion au déplacement idéal déduit du nombre de pas depuis le point de retournement. Dans le cas d’un palier de rattrapage de jeu de $\Delta n$ pas, l’écart de position par rapport à cette référence vaut :

$$
\boxed{e_{\rm inv}=d_v|\Delta n|.}
$$

La figure 10 situe le premier palier de reprise du jeu entre $0{,}6$ et $1{,}2\ \mathrm{s}$. La vis reste vers $2{,}1\ \mathrm{\mu m}$ alors que le compteur passe d’environ $+31$ à $0$ pas.

L’écart vaut donc environ $31\times0{,}068\ \mathrm{\mu m}$, soit $2{,}1\ \mathrm{\mu m}$. Il est inférieur à $3\ \mathrm{\mu m}$. **L’exigence 1.1 est vérifiée avec le jeu mesuré.**

## 3 — Caractérisation dynamique de l’ensemble mobile

**3.1 — Modélisation dynamique de l’ensemble mobile en réponse à un séisme**

### Q12
#### Solution

Les produits d’inertie $I_{xz}$ et $I_{yz}$ sont très petits devant les moments diagonaux, contrairement à $I_{xy}$. C’est cohérent avec une **symétrie approchée par rapport au plan $(O_1,\vec x_2,\vec y_2)$**. Avec cette idéalisation :

$$
\overline I_{O_1,S}=
\begin{pmatrix}
I_{xx}&-I_{xy}&0\\
-I_{xy}&I_{yy}&0\\
0&0&I_{zz}
\end{pmatrix}_{(\vec x_2,\vec y_2,\vec z_1)}.
$$

### Q13
#### Solution

L’annexe 4 donne $\overrightarrow{O_1G}=d\vec y_2$ et $\vec V_O=V_x\vec x_1+V_y\vec y_1$, vitesse de $O_1$ dans $R_0$.

Pour un point matériel $P$ de $S$, on a $\vec V_{P/R_0}=\vec V_O+\dot\alpha\vec z_1\wedge\overrightarrow{O_1P}$. On intègre ce champ dans la définition du moment cinétique :

$$
\vec\sigma_{O_1,S/R_0}=\int_S\overrightarrow{O_1P}\wedge\vec V_{P/R_0}\,\mathrm dm.
$$

$$
\vec\sigma_{O_1,S/R_0}=\overline I_{O_1,S}\dot\alpha\vec z_1+M\overrightarrow{O_1G}\wedge\vec V_O.
$$

Avec $\vec x_2=\cos\alpha\,\vec x_1+\sin\alpha\,\vec y_1$, on obtient :

$$
\boxed{\vec\sigma_{O_1,S/R_0}=\big[I_{zz}\dot\alpha-dM(V_x\cos\alpha+V_y\sin\alpha)\big]\vec z_1.}
$$

### Q14
#### Solution

En $O_1$ mobile, la relation entre les moments dynamique et cinétique s’écrit :

$$
\vec\delta_{O_1,S/R_0}=\left.\frac{\mathrm d\vec\sigma_{O_1,S/R_0}}{\mathrm dt}\right|_{R_0}+M\vec V_O\wedge\vec V_{G/R_0}.
$$

La dérivée de $\vec x_2$ dans $R_0$ vaut $\dot\alpha\vec y_2$. En projection sur $\vec z_1$, la dérivée du moment cinétique de Q13 apporte donc le terme $-dM\dot\alpha\,\vec V_O\cdot\vec y_2$. Comme $\vec V_{G/R_0}=\vec V_O-d\dot\alpha\vec x_2$, le terme correctif apporte son opposé. Il reste :

$$
\boxed{\vec\delta_{O_1,S/R_0}\cdot\vec z_1=I_{zz}\ddot\alpha-dM\gamma_{x_2}.}
$$

Le scalaire recherché est **la projection de l’accélération du bâti**, et non la dérivée de la vitesse projetée dans la base tournante :

$$
\boxed{\gamma_{x_2}=\vec a_{O_1/R_0}\cdot\vec x_2=\dot V_x\cos\alpha+\dot V_y\sin\alpha.}
$$

### Q15
#### Solution

On isole $S=\{2+3\}$ et on applique dans le référentiel galiléen $R_0$ le théorème du moment dynamique en $O_1$, projeté sur $\vec z_1$.

Les poids compensés fournissent $aM_2g_M\sin\alpha$. Le couple de rappel vaut $C_0-k(\alpha-\alpha_0)$ et la liaison pivot contribue par son moment visqueux $-\mu\dot\alpha$. Les autres composantes du moment de liaison disparaissent en projection. Il vient :

$$
I_{zz}\ddot\alpha+\mu\dot\alpha+k(\alpha-\alpha_0)=aM_2g_M\sin\alpha+dM\gamma_{x_2}+C_0.
$$

**L’équation n’est pas linéaire en $\alpha$**, du fait de $\sin\alpha$, même en traitant $\gamma_{x_2}$ comme une entrée indépendante.

### Q16
#### Solution

Au premier ordre, $\sin(\alpha_0+\Delta\alpha)\simeq\sin\alpha_0+\cos\alpha_0\,\Delta\alpha$. À l’équilibre choisi, $aM_2g_M\sin\alpha_0+C_0=0$. Les termes constants s’éliminent :

$$
\boxed{I_{zz}\Delta\ddot\alpha+\mu\Delta\dot\alpha+k\Delta\alpha=aM_2g_M\cos\alpha_0\,\Delta\alpha+dM\gamma_{x_2}.}
$$

### Q17
#### Solution

Posons $K_e=k-aM_2g_M\cos\alpha_0$. La transformation de Laplace à conditions initiales nulles donne, sous forme normalisée :

$$
\boxed{\frac{\alpha(p)}{\gamma_{x_2}(p)}=\frac{dM/K_e}{1+(\mu/K_e)p+(I_{zz}/K_e)p^2}.}
$$

Avec $I_{zz}>0$ et $\mu>0$, la condition de stabilité asymptotique est **$k>aM_2g_M\cos\alpha_0$**. Le ressort doit compenser, en raideur, l’effet déstabilisant de la pesanteur sur le pendule inversé.

### Q18
#### Solution

Par identification au dénominateur $1+2\xi p/\omega_0+p^2/\omega_0^2$ :

$$
\begin{aligned}
A&=\frac{dM}{K_e},\\
\omega_0&=\sqrt{\frac{K_e}{I_{zz}}},\\
\xi&=\frac{\mu}{2\sqrt{I_{zz}K_e}}.
\end{aligned}
$$

Le gain $A$ est en $\mathrm{rad\,s^2\,m^{-1}}$, la pulsation $\omega_0$ en $\mathrm{rad\,s^{-1}}$ et $\xi$ sans dimension.

**3.2 — Choix du couple ressort/articulation pour le système**

### Q19
#### Solution

Sur Mars, sans contrepoids, le premier moment de masse est noté $dM$. Pour $\alpha_{\rm eq}=\alpha_0$ :

$$
\boxed{C_0=-dMg_M\sin\alpha_0=-8{,}8\times10^{-3}\ \mathrm{N\,m}.}
$$

On a utilisé $dM=4{,}4\times10^{-3}\ \mathrm{kg\,m}$, $g_M=4\ \mathrm{m\,s^{-2}}$ et $\sin 30^\circ=1/2$.

### Q20
#### Solution

Avec $k_g^\ast=dMg_M\cos\alpha_0$ la contribution gravitaire en raideur, les deux conditions sont :

$$
\begin{aligned}
k-k_g^\ast&>0,\\
\frac{dM}{k-k_g^\ast}&>A_{\min},\qquad A_{\min}=2\ \mathrm{rad\,s^2\,m^{-1}}.
\end{aligned}
$$

Ainsi, $k_g^\ast<k<k_g^\ast+dM/A_{\min}$. Avec la valeur tabulée $k_g^\ast=15\times10^{-3}\ \mathrm{N\,m\,rad^{-1}}$, la plage est :

$$
\boxed{15<\frac{k}{10^{-3}\ \mathrm{N\,m\,rad^{-1}}}<17{,}2.}
$$

### Q21
#### Solution

Sur la figure A, tracer les horizontales à $k=15$ et $k=17{,}2\ \mathrm{mN\,m\,rad^{-1}}$, puis la verticale à $-C_0=8{,}8\ \mathrm{mN\,m}$. Parmi les points strictement entre les deux horizontales, entourer le point situé à la plus petite distance horizontale de cette verticale. L’identification du point reste à vérifier sur le nuage de la figure A.

### Q22
#### Solution

Sur la figure B, tracer les verticales à $0{,}06$ et à $3\ \mathrm{rad\,s^{-1}}$ ainsi que l’horizontale à $10\ \mathrm{dB}$. Le seuil doit être atteint sur tout l’intervalle.

Sur la figure B, le gain reste au moins égal à $10\ \mathrm{dB}$ entre les deux verticales. **L’exigence 2.2 est satisfaite.** Le pic de résonance vers $3\ \mathrm{rad\,s^{-1}}$ amplifie fortement les composantes proches de cette pulsation. En l’état, le pendule privilégie ces composantes et donne une mesure insatisfaisante des mouvements du sol dans la bande visée.

## 4 — Performances de l’asservissement

### Q23
#### Solution

Pour $U_C=0$, on a $\varepsilon=-U$. Le couple HF est donc $-K_1K_Hp\,U/(1+\tau_Hp)$. En ajoutant le couple perturbateur $dM\gamma_{x_2}$ à l’entrée du pendule, on obtient :

$$
\boxed{H_\gamma(p)=\frac{dM K_D(1+\tau_Hp)}{(K+Jp^2)(1+\tau_Hp)+K_1K_HK_Dp}.}
$$

Après division du numérateur et du dénominateur par $K$, les coefficients demandés sont :

$$
\begin{aligned}
K_{\rm HF}&=\frac{dM K_D}{K},\\
a_1&=\tau_H,\\
b_1&=\tau_H+\frac{K_1K_HK_D}{K},\\
b_2&=\frac JK,\\
b_3&=\frac{J\tau_H}{K}.
\end{aligned}
$$

### Q24
#### Solution

Soit $p$ un pôle de partie réelle positive ou nulle. Le dénominateur vaut $K>0$ en $p=0$. En divisant l’équation caractéristique par $p(1+\tau_Hp)$, on obtiendrait :

$$
Jp+\frac Kp+\frac{K_1K_HK_D}{1+\tau_Hp}=0.
$$

Les deux premiers termes ont une partie réelle positive ou nulle. Le troisième a une partie réelle strictement positive puisque $\operatorname{Re}(1+\tau_Hp)\geq1$ et $K_1K_HK_D>0$. La somme ne peut donc pas s’annuler. Tous les pôles ont une partie réelle strictement négative pour tout $K_1$ de la gamme demandée.

À $0{,}05\ \mathrm{s}$, la paire complexe a un amortissement d’environ $0{,}16$ et produit une résonance. À $0{,}5$ et $5\ \mathrm{s}$, le gain ne présente aucun pic sur la figure 12.

La coupure à $-3\ \mathrm{dB}$ est proche de $0{,}64\ \mathrm{rad\,s^{-1}}$ dans le premier de ces deux cas et de $0{,}069\ \mathrm{rad\,s^{-1}}$ dans le second. **Le meilleur réglage proposé pour 3.1 est $K_1=0{,}5\ \mathrm{s}$.**

### Q25
#### Solution

Pour ce réglage, les deux autres pôles sont $-0{,}64$ et $-9{,}32\ \mathrm{s^{-1}}$. L’annexe 5 donne $\tau_H=0{,}001\ \mathrm{s}$, soit un zéro à $-1000\ \mathrm{s^{-1}}$, voisin du pôle rapide $p_1$ de la table 4. Le rapport des deux facteurs rapides est assimilable à 1 dans la bande étudiée. Il reste :

$$
\boxed{H_\gamma(p)\simeq\frac{dM K_D}{K(1+\tau_2p)(1+\tau_3p)}.}
$$

$$
\begin{aligned}
\tau_2&=\frac{1}{0{,}64}\ \mathrm{s}\simeq 1{,}56\ \mathrm{s},\\
\tau_3&=\frac{1}{9{,}32}\ \mathrm{s}\simeq 0{,}107\ \mathrm{s}.
\end{aligned}
$$

La première constante de temps est environ quinze fois la seconde.

### Q26
#### Solution

Pour un échelon d’accélération d’amplitude $\gamma_0$, le système stable donne $U(\infty)=H_\gamma(0)\gamma_0=(dM K_D/K)\gamma_0$. L’écart final $\varepsilon(\infty)=-U(\infty)$ n’est donc pas nul : **3.2 n’est pas satisfaite**.

La fonction de Q25 est un passe-bas de module décroissant. Sur la figure 12, la courbe pour $K_1=0{,}5\ \mathrm{s}$ dépasse $110\ \mathrm{dB}$ sous $0{,}06\ \mathrm{rad\,s^{-1}}$, puis passe sous ce seuil vers $0{,}7$ à $0{,}8\ \mathrm{rad\,s^{-1}}$. L’amplification dépasse donc le seuil en dehors de la bande visée et reste insuffisante sur une partie de cette bande. **L’exigence 3.3 échoue.**

### Q27
#### Solution

L’intégrateur du correcteur BF est placé en amont du sommateur où entre le couple perturbateur. Il rend le gain de boucle infini à fréquence nulle, alors que le trajet direct de l’accélération vers la tension a un gain fini. Pour une boucle fermée stable, le transfert de l’accélération perturbatrice vers la tension tend donc vers zéro lorsque $p$ tend vers zéro. **L’écart statique en réponse à un échelon d’accélération devient nul. La chaîne BF permet de satisfaire 3.2.**

### Q28
#### Solution

En ouvrant le retour et en annulant la perturbation :

$$
\boxed{H_{\rm BO}(p)=\frac{K_4K_BK_D(1+\tau_4p)}{Kp(1+\tau_Bp)(1+\tau_2p)(1+\tau_3p)}.}
$$

Le pôle à l’origine est conservé pour la précision statique. L’annexe 5 donne $\tau_B=0{,}10\ \mathrm{s}$ et Q25 donne $\tau_2\simeq1{,}56\ \mathrm{s}$ et $\tau_3\simeq0{,}107\ \mathrm{s}$. La plus grande constante de temps est $\tau_2$. Le zéro $-1/\tau_4$ compense donc le pôle non nul $-1/\tau_2$ si :

$$
\boxed{\tau_4=\tau_2\simeq1{,}56\ \mathrm{s}.}
$$

### Q29
#### Solution

Le transfert à examiner n’est pas $H_{\rm BO}$ mais le transfert de perturbation en boucle fermée :

$$
\frac{U(p)}{\gamma_{x_2}(p)}=\frac{dM K_D}{K(1+\tau_2p)(1+\tau_3p)}\,\frac{1}{1+H_{\rm BO}(p)}.
$$

Sur la figure C, tracer les horizontales à $110$ et $120\ \mathrm{dB}$ et les verticales à $0{,}06$ et $3\ \mathrm{rad\,s^{-1}}$. Les trois courbes restent sous $120\ \mathrm{dB}$. Les intersections avec le seuil de $110\ \mathrm{dB}$ donnent les bandes approximatives suivantes.

| $K_4$ ($\mathrm{s^{-1}}$) | Bande à au moins $110\ \mathrm{dB}$ ($\mathrm{rad\,s^{-1}}$) |
|---:|---:|
| $10^{-4}$ | $[0{,}01\,;\,3]$ |
| $10^{-3}$ | $[0{,}06\,;\,3]$ |
| $10^{-2}$ | $[0{,}2\,;\,3]$ |

**On retient $K_4=10^{-3}\ \mathrm{s^{-1}}$.** Sa bande est la plus proche de celle de l’exigence 3.3 et le plafond de l’exigence 3.4 est respecté.

### Q30
#### Solution

Le transfert de l’accélération du sol vers la tension réalise un **filtre passe-bande** : le retour intégral rejette les composantes très lentes et le pendule atténue les hautes fréquences. La tension privilégie ainsi les séismes de la bande VBB, plutôt que les dérives journalières ou saisonnières et les vibrations rapides hors bande. Le retour HF évite en outre qu’une résonance du pendule domine la mesure.

## Bilan

Le contrepoids égalise les moments de pesanteur à l’équilibre, tandis que le train épicycloïdal donne une résolution nominale de $0{,}068\ \mathrm{\mu m}$ par pas. La sélection mécanique impose à la fois une précontrainte et une plage **ouverte** de raideurs. En régulation, le choix $K_1=0{,}5\ \mathrm{s}$ répond au compromis amortissement–rapidité ; l’action intégrale BF complète le dispositif en annulant l’écart statique. La résolution théorique, la sensibilité statique et la stabilité ne remplacent pas les trois vérifications expérimentales ou graphiques du jeu, du gain dans la bande et du risque de saturation.
