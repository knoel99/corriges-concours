# Mines-Ponts PSI — Sciences industrielles 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L’épreuve, d’une durée de 4 h sans calculatrice, étudie un des trois pendules du sismomètre martien VBB. Les questions portent sur son réglage d’équilibre et son mécanisme de positionnement (Q1 à Q11), sa sensibilité mécanique à une accélération du sol (Q12 à Q22), puis sa régulation par deux bobines de contre-réaction (Q23 à Q30).

Le texte fourni ne comprend ni les cinq annexes ni le Cahier Réponses. Pour les lectures graphiques manquantes, les constructions et critères de décision sont donnés sans leur attribuer de valeurs fictives.

## 2 — Réglage de la position d’équilibre du pendule

**2.1 — Compensation de la gravité terrestre**

### Q1
#### Solution

On isole $S=\{2+3\}$ dans le référentiel terrestre supposé galiléen pour l’essai statique. Les actions extérieures sont les poids de (2) et de (3), la réaction de guidage du bâti et l’action de rappel du système ressort/articulation. La réaction de pivot parfait n’a pas de moment sur l’axe de rotation ; le terme de frottement visqueux est nul au repos.

Notons $s_3=\overrightarrow{O_1G_3}\cdot\vec y_2$ la cote **algébrique** du contrepoids. Le théorème du moment statique en $O_1$, projeté sur $\vec z_1$, donne :

$$\boxed{(aM_2+s_3m_3)g_T\sin\alpha_{\rm eq}+C_0-k(\alpha_{\rm eq}-\alpha_0)=0.}$$

Si $b$ désigne la distance positive du contrepoids portée par $-\vec y_2$, le premier moment de masse dans cette équation est $aM_2-bm_3$.

### Q2
#### Solution

À angle d’équilibre identique, le couple de rappel est identique. Il faut égaler les moments de pesanteur du pendule équipé sur Terre et du pendule seul sur Mars :

$$g_T(aM_2+s_3m_3)=g_MaM_2.$$

Avec $b$ **distance positive du côté opposé** à $G_2$, on obtient :

$$\boxed{b m_3=aM_2\left(1-\frac{g_M}{g_T}\right).}$$

Si $b$ désigne au contraire la **cote algébrique** $s_3$ sur $\vec y_2$, la même réponse s’écrit $b m_3=aM_2(g_M/g_T-1)$. Le moment du contrepoids doit s’opposer à l’excès de moment du poids du pendule sur Terre.

**2.2 — Conception d’un mécanisme de translation du centre d’inertie du pendule**

### Q3
#### Solution

Le graphe a deux sommets, (2) et (4), reliés directement par quatre arêtes en parallèle. Les axes des deux tiges sont $(M,\vec y_2)$ et $(N,\vec y_2)$, avec deux portées par tige. Le nombre de boucles indépendantes est :

$$\boxed{\gamma=4-2+1=3.}$$

Pour des portées cylindriques longues, inscrire **deux pivots glissants** d’axe $(M,\vec y_2)$ et **deux pivots glissants** d’axe $(N,\vec y_2)$. Une portée représentée par un guidage cylindrique court doit en revanche être étiquetée **linéaire annulaire**, de centre celui de la portée et de direction $\vec y_2$. Les symboles de la figure 5 ne sont pas lisibles dans l’extraction.

### Q4
#### Solution

Le seul mouvement de (4) par rapport à (2) est la translation selon $\vec y_2$. Il n’y a pas de solide intermédiaire :

$$\boxed{m_u=1,\qquad m_i=0.}$$

La glissière équivalente impose cinq contraintes indépendantes. Si $f_i$ est le nombre de degrés de liberté de la liaison $i$, le degré d’hyperstatisme vaut donc :

$$\boxed{h=\sum_{i=1}^{4}(6-f_i)-5.}$$

**Quatre pivots glissants donnent $h=11$** ; quatre linéaires annulaires donnent $h=3$. Plus généralement, avec $r$ pivots glissants et $4-r$ linéaires annulaires, $h=3+2r$. La valeur à inscrire dépend des symboles de Q3.

Les appuis redondants répartissent les efforts et rigidifient le guidage, notamment pour supporter les sollicitations du transport et du lancement. Ils exigent en contrepartie un alignement précis des portées pour éviter le coincement.

### Q5
#### Solution

Le contact tenon-rainure sans jeu ne laisse subsister qu’une translation suivant la rainure. Le schéma à tracer est donc la chaîne suivante :

**(5) — glissière suivant la rainure d’entrée — (N) — glissière suivant la rainure de sortie — (v).**

Les deux directions sont **orthogonales**, l’une suivant $\vec x_5$, l’autre suivant $\vec z_5$, dans le plan normal à l’axe des arbres $\vec y_5=\vec y_2$. L’affectation des deux noms d’axe aux faces d’entrée et de sortie se fait sur la vue éclatée, dont les rainures ne sont pas visibles ici.

### Q6
#### Solution

La composition des deux translations permet tout décalage transversal compatible avec les courses des rainures, **entre arbres parallèles**. Elle ne procure ni translation axiale ni liberté angulaire relative.

| Défaut élémentaire | Rattrapé par le joint idéal sans jeu ? |
|---|---|
| Décalage suivant $\vec x_5$ | OUI |
| Décalage suivant $\vec z_5$ | OUI |
| Décalage axial suivant $\vec y_5$ | NON |
| Inclinaison relative autour de $\vec x_5$ | NON |
| Inclinaison relative autour de $\vec z_5$ | NON |

Cette règle permet le report sur les cinq propositions, dont l’ordre et les dessins ne sont pas fournis. La rotation motrice commune ne constitue pas une liberté de rotation **relative** entre les plateaux.

**2.3 — Validation de la précision du positionnement du centre d’inertie du pendule**

### Q7
#### Solution

La liaison équivalente (4)/(2) étant une glissière, **$\omega_{4/2}=0$**, même pendant le déplacement de (4). Dans le référentiel du porte-satellites (5), la relation d’engrènement entre le soleil (7) et la couronne intérieure (4), par l’intermédiaire du satellite (6), donne :

$$Z_7(\omega_{7/2}-\omega_{5/2})=-Z_4(\omega_{4/2}-\omega_{5/2}).$$

Par conséquent :

$$\boxed{k=\frac{Z_7}{Z_7+Z_4}=\frac{12}{12+36}=\frac14.}$$

### Q8
#### Solution

Les rapports des quatre étages identiques en série se multiplient :

$$\boxed{k_g=k^4=\frac{1}{256}.}$$

### Q9
#### Solution

Un pas moteur représente $1/N_m$ tour à l’entrée ; la vis tourne de $k_g/N_m$ tour, puisque le joint d’Oldham est homocinétique. En valeur absolue :

$$\boxed{d_v=\frac{p_vk_g}{N_m}.}$$

Avec $p_v=0{,}35\ \mathrm{mm/tr}$ et $N_m=20\ \mathrm{pas/tr}$, on trouve **$d_v\simeq 0{,}068\ \mathrm{\mu m}$ par pas**. Cet incrément est très inférieur à $3\ \mathrm{\mu m}$ : la résolution théorique est compatible avec l’exigence 1.1, hors jeux et autres erreurs mécaniques.

### Q10
#### Solution

Un **jeu d’inversion** dans les engrenages du réducteur ou dans le système vis-écrou convient. Au changement de sens, il faut passer du contact sur un flanc au contact sur le flanc opposé avant de transmettre à nouveau le mouvement.

### Q11
#### Solution

On compare le déplacement mesuré après inversion au déplacement idéal déduit du nombre de pas depuis le point de retournement. Dans le cas d’un palier de rattrapage de jeu de $\Delta n$ pas, l’écart de position par rapport à cette référence vaut :

$$\boxed{e_{\rm inv}=d_v|\Delta n|.}$$

On peut aussi lire directement cet écart en micromètres entre la loi idéale prolongée et la courbe mesurée. Le critère est $e_{\rm inv}\leq 3\ \mathrm{\mu m}$, soit un jeu équivalent ne dépassant pas $3/0{,}06836\simeq 43{,}9$ pas. **Les courbes et graduations de la figure 10 manquent : ni l’erreur mesurée ni la validation expérimentale ne sont déterminables.**

## 3 — Caractérisation dynamique de l’ensemble mobile

**3.1 — Modélisation dynamique de l’ensemble mobile en réponse à un séisme**

### Q12
#### Solution

Les produits d’inertie $I_{xz}$ et $I_{yz}$ sont très petits devant les moments diagonaux, contrairement à $I_{xy}$. C’est cohérent avec une **symétrie approchée par rapport au plan $(O_1,\vec x_2,\vec y_2)$**. Avec cette idéalisation :

$$\overline I_{O_1,S}=
\begin{pmatrix}
I_{xx}&-I_{xy}&0\\
-I_{xy}&I_{yy}&0\\
0&0&I_{zz}
\end{pmatrix}_{(\vec x_2,\vec y_2,\vec z_1)}.$$

### Q13
#### Solution

Soient $M$ la masse de $S$, $G$ son centre d’inertie, avec $\overrightarrow{O_1G}=d\vec y_2$, et $X,Y$ les coordonnées de translation de $O_1$ selon $\vec x_1,\vec y_1$. Ce point a pour vitesse $\vec V_O=\dot X\vec x_1+\dot Y\vec y_1$ dans $R_0$. Le moment cinétique au point mobile $O_1$ vaut :

$$\vec\sigma_{O_1,S/R_0}=\overline I_{O_1,S}\dot\alpha\vec z_1+M\overrightarrow{O_1G}\wedge\vec V_O.$$

Avec $\vec x_2=\cos\alpha\,\vec x_1+\sin\alpha\,\vec y_1$, on obtient :

$$\boxed{\vec\sigma_{O_1,S/R_0}=\big[I_{zz}\dot\alpha-dM(\dot X\cos\alpha+\dot Y\sin\alpha)\big]\vec z_1.}$$

### Q14
#### Solution

Pour un point $O_1$ lié au solide, le moment dynamique est la somme du terme d’entraînement $M\overrightarrow{O_1G}\wedge\vec a_{O_1/0}$, du terme $\overline I_{O_1,S}\ddot\alpha\vec z_1$ et du terme gyroscopique. Ce dernier est nul car $\vec z_1$ est axe principal en $O_1$. Ainsi :

$$\boxed{\vec\delta_{O_1,S/R_0}\cdot\vec z_1=I_{zz}\ddot\alpha-dM\gamma_{x_2}.}$$

Le scalaire recherché est **la projection de l’accélération du bâti**, et non la dérivée de la vitesse projetée dans la base tournante :

$$\boxed{\gamma_{x_2}=\vec a_{O_1/0}\cdot\vec x_2=\ddot X\cos\alpha+\ddot Y\sin\alpha.}$$

### Q15
#### Solution

On isole $S=\{2+3\}$ dans le référentiel galiléen $R_0$. On égale en $O_1$ la projection sur $\vec z_1$ du moment dynamique de Q14 à celle de la somme des moments extérieurs. Les poids compensés fournissent $aM_2g_M\sin\alpha$, et le système ressort/articulation fournit $C_0-k(\alpha-\alpha_0)-\mu\dot\alpha$. La réaction idéale de pivot est éliminée. Il vient :

$$I_{zz}\ddot\alpha+\mu\dot\alpha+k(\alpha-\alpha_0)=aM_2g_M\sin\alpha+dM\gamma_{x_2}+C_0.$$

**L’équation n’est pas linéaire en $\alpha$**, du fait de $\sin\alpha$, même en traitant $\gamma_{x_2}$ comme une entrée indépendante.

### Q16
#### Solution

Au premier ordre, $\sin(\alpha_0+\Delta\alpha)\simeq\sin\alpha_0+\cos\alpha_0\,\Delta\alpha$. À l’équilibre choisi, $aM_2g_M\sin\alpha_0+C_0=0$. Les termes constants s’éliminent :

$$\boxed{I_{zz}\Delta\ddot\alpha+\mu\Delta\dot\alpha+k\Delta\alpha=aM_2g_M\cos\alpha_0\,\Delta\alpha+dM\gamma_{x_2}.}$$

### Q17
#### Solution

Posons $K_e=k-aM_2g_M\cos\alpha_0$. La transformation de Laplace à conditions initiales nulles donne, sous forme normalisée :

$$\boxed{\frac{\alpha(p)}{\gamma_{x_2}(p)}=\frac{dM/K_e}{1+(\mu/K_e)p+(I_{zz}/K_e)p^2}.}$$

Avec $I_{zz}>0$ et $\mu>0$, la condition de stabilité asymptotique est **$k>aM_2g_M\cos\alpha_0$**. Le ressort doit compenser, en raideur, l’effet déstabilisant de la pesanteur sur le pendule inversé.

### Q18
#### Solution

Par identification au dénominateur $1+2\xi p/\omega_0+p^2/\omega_0^2$ :

$$\begin{aligned}
A&=\frac{dM}{K_e},\\
\omega_0&=\sqrt{\frac{K_e}{I_{zz}}},\\
\xi&=\frac{\mu}{2\sqrt{I_{zz}K_e}}.
\end{aligned}$$

Le gain $A$ est en $\mathrm{rad\,s^2\,m^{-1}}$, la pulsation $\omega_0$ en $\mathrm{rad\,s^{-1}}$ et $\xi$ sans dimension.

**3.2 — Choix du couple ressort/articulation pour le système**

### Q19
#### Solution

Sur Mars, sans contrepoids, le premier moment de masse est noté $dM$. Pour $\alpha_{\rm eq}=\alpha_0$ :

$$\boxed{C_0=-dMg_M\sin\alpha_0=-8{,}8\times10^{-3}\ \mathrm{N\,m}.}$$

On a utilisé $dM=4{,}4\times10^{-3}\ \mathrm{kg\,m}$, $g_M=4\ \mathrm{m\,s^{-2}}$ et $\sin 30^\circ=1/2$.

### Q20
#### Solution

Avec $k_g^\ast=dMg_M\cos\alpha_0$ la contribution gravitaire en raideur, les deux conditions sont :

$$\begin{aligned}
k-k_g^\ast&>0,\\
\frac{dM}{k-k_g^\ast}&>A_{\min},\qquad A_{\min}=2\ \mathrm{rad\,s^2\,m^{-1}}.
\end{aligned}$$

Ainsi, $k_g^\ast<k<k_g^\ast+dM/A_{\min}$. Avec la valeur tabulée $k_g^\ast=15\times10^{-3}\ \mathrm{N\,m\,rad^{-1}}$, la plage est :

$$\boxed{15<\frac{k}{10^{-3}\ \mathrm{N\,m\,rad^{-1}}}<17{,}2.}$$

### Q21
#### Solution

Sur la figure A, tracer les deux droites à $k$ constant, **$15$ et $17{,}2\ \mathrm{mN\,m\,rad^{-1}}$**, puis la droite **$-C_0=8{,}8\ \mathrm{mN\,m}$**. Parmi les points strictement dans la bande de raideur, retenir celui qui est sur la droite de précontrainte ou le plus proche de la valeur idéale de $-C_0$. **L’identification du couple parmi les 16 points exige la figure A**, non fournie.

### Q22
#### Solution

Sur la figure B, tracer les verticales $\omega=0{,}06$ et $3\ \mathrm{rad\,s^{-1}}$ ainsi que l’horizontale $10\ \mathrm{dB}$. La condition est :

$$\boxed{\min_{0{,}06\leq\omega\leq 3}20\log_{10}\left|\frac{\alpha(j\omega)}{\gamma_{x_2}(j\omega)}\right|\geq 10\ \mathrm{dB}}$$

avec les valeurs numériques exprimées dans les unités du sujet. Le gain statique supérieur à 2 ne suffit pas à établir cette inégalité. **Sans la figure B ou les paramètres du couple retenu, on ne peut pas statuer sur le seuil dans toute la bande.** Même un gain partout suffisant ne garantit pas une mesure satisfaisante : la résonance du pendule que la partie 4 vise à éliminer privilégie certaines fréquences et amplifie les excursions angulaires.

## 4 — Performances de l’asservissement

### Q23
#### Solution

Pour $U_C=0$, on a $\varepsilon=-U$. Le couple HF est donc $-K_1K_Hp\,U/(1+\tau_Hp)$. En ajoutant le couple perturbateur $dM\gamma_{x_2}$ à l’entrée du pendule, on obtient :

$$\boxed{H_\gamma(p)=\frac{dM K_D(1+\tau_Hp)}{(K+Jp^2)(1+\tau_Hp)+K_1K_HK_Dp}.}$$

Après division du numérateur et du dénominateur par $K$, les coefficients demandés sont :

$$\begin{aligned}
K_{\rm HF}&=\frac{dM K_D}{K},\\
a_1&=\tau_H,\\
b_1&=\tau_H+\frac{K_1K_HK_D}{K},\\
b_2&=\frac JK,\\
b_3&=\frac{J\tau_H}{K}.
\end{aligned}$$

### Q24
#### Solution

Les trois lignes de la table 4 ont des pôles à partie réelle strictement négative. Pour justifier la stabilité **sur l’intervalle entier**, un franchissement de l’axe imaginaire exigerait un zéro $j\omega$ du dénominateur de Q23. Sa partie réelle imposerait $K-J\omega^2=0$, puis sa partie imaginaire imposerait $K_1K_HK_D\omega=0$, ce qui est impossible. Le coefficient dominant est constant et les pôles varient continûment avec $K_1$ : la stabilité est conservée.

À $0{,}05\ \mathrm{s}$, la paire complexe a un amortissement d’environ $0{,}16$ et produit une résonance. À $0{,}5$ et $5\ \mathrm{s}$, les pôles sont réels ; le pôle et le zéro rapides se compensent approximativement. La coupure à $-3\ \mathrm{dB}$ est proche de $0{,}64\ \mathrm{rad\,s^{-1}}$ dans le premier cas, contre $0{,}069\ \mathrm{rad\,s^{-1}}$ dans le second. **Le meilleur réglage proposé pour 3.1 est $K_1=0{,}5\ \mathrm{s}$.**

### Q25
#### Solution

Pour ce réglage, les pôles lents sont $-0{,}64$ et $-9{,}32\ \mathrm{s^{-1}}$. Le zéro $-1/\tau_H$ est voisin du pôle rapide $p_1$ : en effet $1/\tau_H=b_2/b_3=-(p_1+p_2+p_3)$, de l’ordre de $10^3\ \mathrm{s^{-1}}$ d’après la table. Le rapport des facteurs rapides est assimilable à 1 dans la bande étudiée. Il reste :

$$\boxed{H_\gamma(p)\simeq\frac{dM K_D}{K(1+\tau_2p)(1+\tau_3p)}.}$$

$$\begin{aligned}
\tau_2&=\frac{1}{0{,}64}\ \mathrm{s}\simeq 1{,}56\ \mathrm{s},\\
\tau_3&=\frac{1}{9{,}32}\ \mathrm{s}\simeq 0{,}107\ \mathrm{s}.
\end{aligned}$$

La première constante de temps est environ quinze fois la seconde.

### Q26
#### Solution

Pour un échelon d’accélération d’amplitude $\gamma_0$, le système stable donne $U(\infty)=H_\gamma(0)\gamma_0=(dM K_D/K)\gamma_0$. L’écart final $\varepsilon(\infty)=-U(\infty)$ n’est donc pas nul : **3.2 n’est pas satisfaite**.

La fonction de Q25 est un passe-bas de module décroissant. Si elle atteint $110\ \mathrm{dB}$ dans la bande utile, elle atteint aussi ce niveau aux fréquences plus basses. L’amplification ne peut donc pas être limitée à la bande demandée : **3.3 n’est pas satisfaite**.

### Q27
#### Solution

L’intégrateur du correcteur BF rend le gain de boucle infini à fréquence nulle. Pour une boucle fermée stable, le transfert de l’accélération perturbatrice vers la tension tend alors vers zéro lorsque $p$ tend vers zéro. **L’écart statique en réponse à un échelon d’accélération devient nul : la chaîne BF permet de satisfaire 3.2.**

### Q28
#### Solution

En ouvrant le retour et en annulant la perturbation :

$$\boxed{H_{\rm BO}(p)=\frac{K_4K_BK_D(1+\tau_4p)}{Kp(1+\tau_Bp)(1+\tau_2p)(1+\tau_3p)}.}$$

Le pôle à l’origine est conservé pour la précision statique. Le zéro $-1/\tau_4$ doit compenser le **pôle fini le plus lent**. Comme $\tau_2>\tau_3$ :

$$\boxed{\tau_4=\max(\tau_2,\tau_B).}$$

Ainsi **$\tau_4\simeq1{,}56\ \mathrm{s}$ si $\tau_B\leq\tau_2$** ; sinon il faut choisir $\tau_4=\tau_B$. La valeur de $\tau_B$ de l’annexe 5 n’apparaît pas dans le texte fourni.

### Q29
#### Solution

Le transfert à examiner n’est pas $H_{\rm BO}$ mais le transfert de perturbation en boucle fermée :

$$\frac{U(p)}{\gamma_{x_2}(p)}=\frac{dM K_D}{K(1+\tau_2p)(1+\tau_3p)}\,\frac{1}{1+H_{\rm BO}(p)}.$$

Tracer sur la figure C les horizontales **110 et 120 dB** et les verticales **$0{,}06$ et $3\ \mathrm{rad\,s^{-1}}$**. Retenir la courbe dont le maximum est strictement inférieur à $120\ \mathrm{dB}$ et dont la bande à au moins $110\ \mathrm{dB}$ coïncide le mieux avec la bande demandée. **Les courbes et les valeurs candidates de $K_4$ manquent : on ne peut pas nommer le gain retenu.**

### Q30
#### Solution

Le transfert de l’accélération du sol vers la tension réalise un **filtre passe-bande** : le retour intégral rejette les composantes très lentes et le pendule atténue les hautes fréquences. La tension privilégie ainsi les séismes de la bande VBB, plutôt que les dérives journalières ou saisonnières et les vibrations rapides hors bande. Le retour HF évite en outre qu’une résonance du pendule domine la mesure.

## Bilan

Le contrepoids égalise les moments de pesanteur à l’équilibre, tandis que le train épicycloïdal donne une résolution nominale de $0{,}068\ \mathrm{\mu m}$ par pas. La sélection mécanique impose à la fois une précontrainte et une plage **ouverte** de raideurs. En régulation, le choix $K_1=0{,}5\ \mathrm{s}$ répond au compromis amortissement–rapidité ; l’action intégrale BF complète le dispositif en annulant l’écart statique. La résolution théorique, la sensibilité statique et la stabilité ne remplacent pas les trois vérifications expérimentales ou graphiques du jeu, du gain dans la bande et du risque de saturation.
