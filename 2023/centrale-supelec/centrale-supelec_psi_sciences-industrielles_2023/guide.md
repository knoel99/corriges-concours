# Centrale-Supélec PSI — Sciences industrielles 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L'exosquelette Atalante doit parfois **laisser bouger** une articulation : en renforcement musculaire, si le patient double son effort, le déplacement final doit doubler. Pendant la marche guidée, il faut au contraire **imposer la position** du pied, y compris lorsque le mouvement d'une articulation perturbe l'autre. Cette différence explique pourquoi on peut conserver le même asservissement de couple, mais pas la même loi de calcul des couples de référence.

L'épreuve dure **4 heures, calculatrice autorisée**. Ses quatre parties s'enchaînent :

- **I, Q1–Q5 :** passer de l'erreur de chaque pivot à l'erreur du talon par une linéarisation géométrique.
- **II, Q6–Q13 :** construire les équations du mouvement d'une chaîne de deux solides, puis exploiter un modèle linéarisé dans le domaine de Laplace.
- **III, Q14–Q31 :** régler un PI pour produire le couple demandé ; utiliser ensuite les couples comme nouvelles entrées pour régler le comportement mécanique apparent des articulations.
- **IV, Q32 :** interpréter des réponses temporelles au regard des deux exercices, qui n'ont ni la même entrée ni le même critère de réussite.

**Organisation possible.** Consacrer environ 30 minutes à la partie I et 65 minutes à la partie II ; réserver près de deux heures à la partie III et garder une vingtaine de minutes pour la synthèse et la relecture. Les deux calculs où il est utile de poser des notations intermédiaires sont le transport du moment dynamique (Q8) et la fermeture de la boucle de courant (Q16). Un blocage en mécanique ne doit pas empêcher d'aborder l'automatique : le modèle linéarisé de Q12, l'inertie de Q16 et le système différentiel de Q23 sont fournis. Pour les questions graphiques, on distingue ci-dessous les **valeurs calculées**, les **ordres de grandeur accessibles sur les axes** et les **lectures qui nécessiteraient le tracé original**.

## Partie I — Mise en évidence de la problématique lors d'une marche en ligne droite

On cherche ici une sensibilité géométrique : combien de millimètres le talon perd-il en précision si chaque axe perd la même fraction de radian ? La distinction entre angle relatif du genou et orientation absolue du tibia commande tout le calcul.

### Q1
> [!INDICATION]
> Suivre le chemin de la hanche au talon par le genou. Regarder dans quel sens l'annexe B donne chacun des deux vecteurs.

> [!INDICATION]
> Projeter chaque segment avec son orientation par rapport au buste, et non avec l'angle du seul pivot qui le précède.

#### Solution

L'annexe donne $\overrightarrow{BA}$ suivant $+\vec z_2$ et $\overrightarrow{DB}$ suivant $+\vec z_3$. Pour aller de $A$ à $D$, il faut les deux vecteurs opposés :

$$\overrightarrow{AD}=-L_2\vec z_2-L_3\vec z_3.$$

Une rotation d'angle $\gamma$ autour de $+\vec x_1$ transforme $\vec z_1$ en $-\sin\gamma\,\vec y_1+\cos\gamma\,\vec z_1$. L'angle vaut $\theta_1$ pour la cuisse, mais $\theta_1+\theta_2$ pour le tibia. D'où :

$$\boxed{Y=L_2\sin\theta_1+L_3\sin(\theta_1+\theta_2)}$$

$$\boxed{Z=-L_2\cos\theta_1-L_3\cos(\theta_1+\theta_2)}$$

> [!METHODE]
> Contrôle géométrique : avec les deux angles nuls, le talon doit être à la verticale sous la hanche. Les formules donnent bien $Y=0$ et $Z=-(L_2+L_3)$.

### Q2
> [!INDICATION]
> Écrire la somme des deux angles dans la position perturbée avant de faire un développement limité.

#### Solution

Posons $\psi_0=\theta_{1,0}+\theta_{2,0}$ et $\delta=\Delta\theta$. La hanche est décalée de $\delta$ ; le genou est également décalé de $\delta$ **par rapport à la cuisse**. Les différences exactes sont donc :

$$\Delta Y=L_2[\sin(\theta_{1,0}+\delta)-\sin\theta_{1,0}]+L_3[\sin(\psi_0+2\delta)-\sin\psi_0],$$

$$\Delta Z=-L_2[\cos(\theta_{1,0}+\delta)-\cos\theta_{1,0}]-L_3[\cos(\psi_0+2\delta)-\cos\psi_0].$$

Au premier ordre, l'accroissement d'une fonction est le produit de sa dérivée au point de départ par l'accroissement de son argument. Il vient :

$$\boxed{\Delta Y\simeq\delta(L_2\cos\theta_{1,0}+2L_3\cos\psi_0)}$$

$$\boxed{\Delta Z\simeq\delta(L_2\sin\theta_{1,0}+2L_3\sin\psi_0)}$$

> [!PIEGE]
> Le facteur 2 ne porte pas sur la longueur de la cuisse. Il vient de la variation de l'orientation **absolue** du dernier segment.

### Q3
> [!INDICATION]
> La norme ne dépend pas du choix des axes de projection. Chercher l'angle entre les deux contributions au déplacement.

#### Solution

Le petit déplacement est la somme de deux vecteurs tangents aux rotations, l'un suivant $\vec y_2$ de coefficient $L_2\delta$, l'autre suivant $\vec y_3$ de coefficient $2L_3\delta$. L'angle entre ces directions vaut $\theta_{2,0}$. Par produit scalaire, au premier ordre pour le déplacement :

$$\Delta_{YZ}^2\simeq\delta^2\big[L_2^2+(2L_3)^2+2L_2(2L_3)\cos\theta_{2,0}\big].$$

D'où :

$$\boxed{\Delta_{YZ}\simeq|\Delta\theta|\sqrt{L_2^2+4L_3^2+4L_2L_3\cos\theta_{2,0}}}$$

Une rotation d'ensemble de la jambe change les projections de l'erreur sur l'horizontale et la verticale, mais ne change pas sa norme. Cela explique la disparition de $\theta_{1,0}$.

### Q4
> [!INDICATION]
> Mettre le seuil et les quatre graduations dans la même unité. C'est le respect du seuil pendant tout le pas qui importe.

#### Solution

Le cahier des charges impose $S_D$ inférieur à $5\,\mathrm{mm}$, soit $0{,}5\,\mathrm{cm}$. Les plages d'ordonnées de la figure 5 sont très étroites, ce qui suffit pour trancher sans lecture fine des maximums :

| $S_\theta$ proposé | Ordre de grandeur de $S_D$ d'après la figure 5 | Comparaison à $5\,\mathrm{mm}$ |
|---|---:|---|
| $0{,}01\,\mathrm{rad}$ | $2{,}88\,\mathrm{mm}$ | en dessous |
| $0{,}02\,\mathrm{rad}$ | $5{,}75\,\mathrm{mm}$ | au-dessus |
| $0{,}03\,\mathrm{rad}$ | $8{,}63\,\mathrm{mm}$ | au-dessus |
| $0{,}04\,\mathrm{rad}$ | $11{,}5\,\mathrm{mm}$ | au-dessus |

**La réponse graphique est $0{,}01\,\mathrm{rad}$.** Il s'agit de la plus grande valeur **proposée** qui convient sur la figure, pas d'une détermination continue du seuil exact.

Un contrôle indépendant révèle une incohérence du sujet : d'après Q3, la sensibilité est au moins $|2L_3-L_2|$, soit $0{,}70\,\mathrm{m}$ par radian avec l'annexe B. Même cette borne basse donne $7\,\mathrm{mm}$ à $0{,}01\,\mathrm{rad}$. Il ne faut donc pas présenter les ordonnées du tableau comme une application numérique de Q3 avec cette annexe. Le sujet demande explicitement de poursuivre avec $0{,}01\,\mathrm{rad}$.

### Q5
> [!INDICATION]
> Quelle propriété de la courbe suffit à mettre en défaut une exigence d'erreur maximale : une moyenne non nulle, ou le franchissement d'une borne ?

#### Solution

Il faut encadrer l'erreur de poursuite de la hanche par deux droites horizontales, à $+0{,}01$ et $-0{,}01\,\mathrm{rad}$. Un seul point hors de cette bande suffit à mettre en défaut le critère sur cet axe, même si l'erreur revient ensuite à zéro. Le texte qui suit la figure 6 indique que l'essai met en évidence cette insuffisance ; l'extraction ne permet pas de donner une amplitude ou une date de pic.

**On ne peut pas garantir la précision avec les axes commandés séparément.** Il faut examiner comment l'accélération ou le chargement d'un segment intervient dans le couple nécessaire à l'autre. Cela ne signifie pas que l'essai ait constaté une chute : le résultat porte sur la garantie de précision.

## Partie II — Élaboration et analyse d'un modèle dynamique de l'exosquelette

La pointe du talon était le bon point pour l'exigence géométrique. Pour la dynamique, il faut localiser les **centres d'inertie**, puis choisir un **point de calcul des moments** qui élimine les réactions de liaison inconnues.

**II.A — Comportement dynamique de l'exosquelette**

### Q6
> [!INDICATION]
> Écrire $\overrightarrow{BG_3}$ en passant par $D$. Comparer ses deux composantes à celles d'un vecteur porté par $-\vec z'_3$.

#### Solution

Le vecteur $\overrightarrow{BD}$ vaut $-L_3\vec z_3$. En ajoutant le vecteur qui va du talon au centre d'inertie, on obtient :

$$\overrightarrow{BG_3}=l_0\vec y_3-(L_3-l_3)\vec z_3.$$

Dans la base de 3, la projection de $-L_0\vec z'_3$ vaut $L_0\sin\alpha$ suivant $\vec y_3$ et $-L_0\cos\alpha$ suivant $\vec z_3$. On en déduit la distance par la norme et l'angle par le rapport des composantes :

$$\boxed{L_0=\sqrt{l_0^2+(L_3-l_3)^2}\simeq0{,}320\,\mathrm m}$$

$$\boxed{\alpha=\arctan\!\left(\frac{l_0}{L_3-l_3}\right)\simeq0{,}675\,\mathrm{rad}\simeq38{,}7^\circ}$$

Le signe de l'angle est déterminé : le centre d'inertie se trouve du côté $+\vec y_3$ par rapport à l'axe du tibia.

### Q7
> [!INDICATION]
> Exprimer la position de $G_3$ par rapport à un point fixe de 1. Chaque vecteur de cette expression tourne-t-il à la même vitesse ?

> [!INDICATION]
> Pour un repère tournant autour de $\vec x_1$, dériver d'abord le vecteur $\vec z$, puis le vecteur $\vec y$ qui apparaît.

#### Solution

La chaîne de position est $\overrightarrow{AG_3}=-L_2\vec z_2-L_0\vec z'_3$. Posons $\phi=\theta_1+\theta_2+\alpha$, angle absolu de la base primée. Pour un repère d'angle absolu $\gamma$, les règles de dérivation dans 1 sont :

$$\begin{aligned}
\frac{\mathrm d\vec z}{\mathrm dt}\bigg|_1&=-\dot\gamma\,\vec y,\\
\frac{\mathrm d\vec y}{\mathrm dt}\bigg|_1&=\dot\gamma\,\vec z.
\end{aligned}$$

Comme $A$ est fixe dans 1, la première dérivée donne $\vec v_{G_3,3/1}=L_2\dot\theta_1\vec y_2+L_0\dot\phi\,\vec y'_3$. La seconde donne :

$$\boxed{\vec a_{G_3,3/1}=L_2(\ddot\theta_1\vec y_2+\dot\theta_1^2\vec z_2)+L_0(\ddot\phi\,\vec y'_3+\dot\phi^2\vec z'_3)}$$

Le premier groupe est l'accélération du genou $B$ ; le second est dû à la rotation du segment $BG_3$. On a $\dot\phi=\dot\theta_1+\dot\theta_2$ puisque $\alpha$ est constant.

> [!PIEGE]
> Les termes normaux portent un signe positif devant $\vec z_2$ et $\vec z'_3$ : ils sont dirigés vers les centres de rotation, alors que les vecteurs de position ont été écrits suivant les directions opposées.

### Q8
> [!INDICATION]
> Commencer au centre d'inertie, où la composante du moment dynamique sur l'axe de rotation est immédiate.

> [!INDICATION]
> Dans le transport en $A$, séparer les accélérations tangentielles des accélérations normales. Les produits entre vecteurs de deux bases différentes ne sont pas nuls en général.

#### Solution

L'axe $\vec x_1=\vec x_3$ est principal en $G_3$. Le moment cinétique en ce point est $I_{x3}\dot\phi\,\vec x_1$ et le moment dynamique projeté vaut $I_{x3}\ddot\phi$. Pour le transporter en $A$, il faut lui ajouter le moment de la résultante dynamique :

$$\vec\delta_{A,3/1}=\vec\delta_{G_3,3/1}+\overrightarrow{AG_3}\mathbin{\times}m_3\vec a_{G_3,3/1}.$$

Posons $\beta=\theta_2+\alpha$, angle entre les bases 2 et $3'$. Les termes contenant une accélération tangentielle projetée avec un bras de levier de l'autre segment contiennent $\cos\beta$. Pour les termes normaux, $\vec z_2\times\vec z'_3=\sin\beta\,\vec x_1$ ; l'ordre des vecteurs change le signe. En posant $h=m_3L_2L_0$, on obtient avant regroupement :

$$\begin{aligned}
\vec\delta_{A,3/1}\cdot\vec x_1
&=(I_{x3}+m_3L_0^2)\ddot\phi+m_3L_2^2\ddot\theta_1\\
&\quad+h\cos\beta\,(\ddot\theta_1+\ddot\phi)
+h\sin\beta\,(\dot\theta_1^2-\dot\phi^2).
\end{aligned}$$

Avec $J=I_{x3}+m_3L_0^2$ et $\ddot\phi=\ddot\theta_1+\ddot\theta_2$, les coefficients sont :

$$\begin{aligned}
A_1&=J+m_3L_2^2+2h\cos\beta,\\
A_2&=J+h\cos\beta,\\
A_3&=h\sin\beta,\\
A_4&=-h\sin\beta.
\end{aligned}$$

> [!METHODE]
> Test utile : si le genou est bloqué, 3 tourne autour de $A$ à la seule vitesse $\dot\theta_1$. Les deux termes en vitesse au carré doivent s'annuler dans le moment en $A$ ; c'est bien le cas car $A_3+A_4=0$.

### Q9
> [!INDICATION]
> Quel isolement rend internes à la fois le couple au genou et les efforts de liaison en $B$ ? Quel axe élimine ensuite la réaction du pivot de hanche ?

#### Solution

1. **Isolement :** prendre la jambe mobile entière $\{2,3\}$. Le buste reste extérieur.
2. **Actions extérieures :** les poids appliqués en $G_2$ et $G_3$, la liaison pivot en $A$, le couple moteur de hanche et celui du patient à la hanche. Il n'y a pas d'action du sol. Les actions réciproques au genou sont intérieures.
3. **Théorème :** dans le référentiel galiléen 1, écrire le théorème du moment dynamique en $A$ suivant $\vec x_1$. Le pivot parfait ne transmet pas de moment sur cet axe.
4. **Équation :** si $Y_{G_i}$ désigne l'abscisse de $G_i$ par rapport à $A$ suivant $\vec y_1$, on a :

$$C_1+C_{\mathrm{hanche}}-g(m_2Y_{G_2}+m_3Y_{G_3})=I_{x2}\ddot\theta_1+\vec\delta_{A,3/1}\cdot\vec x_1.$$

C'est une équation à une seule inconnue motrice, $C_1$. Isoler uniquement la cuisse aurait fait apparaître des inconnues de liaison au genou.

### Q10
> [!INDICATION]
> Pour le moment du poids projeté sur $\vec x_1$, il suffit de connaître la distance horizontale algébrique entre $A$ et la verticale passant par le centre d'inertie.

#### Solution

Le centre d'inertie de la cuisse est décrit à partir de $B$ : $\overrightarrow{BG_2}=l_2\vec z_2$. Sa distance à $A$ vaut donc $d=L_2-l_2$. Les deux bras de levier algébriques sont :

$$\begin{aligned}
Y_{G_2}&=d\sin\theta_1,\\
Y_{G_3}&=L_2\sin\theta_1+L_0\sin\phi.
\end{aligned}$$

Le moment de la pesanteur dans Q9 est négatif lorsque ces abscisses sont positives. En le passant au membre contenant le couple à fournir, on fait apparaître le terme de compensation :

$$G_h=g\big[(m_2d+m_3L_2)\sin\theta_1+m_3L_0\sin\phi\big].$$

On remplace alors le moment dynamique de 3 par le développement de Q8 :

$$\begin{aligned}
C_1&=(I_{x2}+J+m_3L_2^2+2h\cos\beta)\ddot\theta_1+(J+h\cos\beta)\ddot\theta_2\\
&\quad+h\sin\beta\,[\dot\theta_1^2-(\dot\theta_1+\dot\theta_2)^2]+G_h-C_{\mathrm{hanche}}.
\end{aligned}$$

Un couple patient qui aide au mouvement réduit le couple moteur à fournir, d'où son signe négatif.

> [!PIEGE]
> Les inerties ne sont pas toutes données au centre d'inertie. $I_{x2}$ est fourni en $A$ ; lui ajouter $m_2d^2$ compterait deux fois le transport. En revanche, $I_{x3}$ est donné en $G_3$.

### Q11
> [!INDICATION]
> Construire la première ligne de chaque matrice avec $C_1$ et la seconde avec $C_2$. Développer la différence des carrés de vitesses avant de factoriser.

#### Solution

Les coefficients de $\ddot\theta_1$ et $\ddot\theta_2$ donnent directement les colonnes de la matrice d'inertie :

$$M_1=\begin{pmatrix}I_{x2}+J+m_3L_2^2+2h\cos\beta&J+h\cos\beta\\J+h\cos\beta&J\end{pmatrix}.$$

Pour les vitesses, le développement à la hanche donne $-h\sin\beta\,(2\dot\theta_1\dot\theta_2+\dot\theta_2^2)$, alors qu'au genou on a $h\sin\beta\,\dot\theta_1^2$. Une factorisation est :

$$M_2=h\sin\beta\begin{pmatrix}-\dot\theta_2&-(\dot\theta_1+\dot\theta_2)\\\dot\theta_1&0\end{pmatrix}.$$

Il reste les termes indépendants des dérivées et les couples du patient :

$$C=g\begin{pmatrix}(m_2d+m_3L_2)\sin\theta_1+m_3L_0\sin\phi\\m_3L_0\sin\phi\end{pmatrix},$$

$$M_3=\begin{pmatrix}-1&0\\0&-1\end{pmatrix}.$$

On a obtenu la forme demandée $C_a=M_1\ddot\Theta+M_2\dot\Theta+C+M_3C_p$. Le couplage est explicite : par exemple, accélérer uniquement le genou modifie en général le couple demandé à la hanche.

> [!METHODE]
> Vérifier une proposition de $M_2$ en multipliant par la colonne des vitesses. Deux matrices différentes peuvent convenir. Pour $M_1$, la symétrie des termes hors diagonale est un contrôle utile du calcul des moments.

**II.B — Analyse du modèle dynamique**

### Q12
> [!INDICATION]
> Annuler le couple de hanche ne bloque pas la hanche. Conserver l'équation de la première ligne pour éliminer son angle.

> [!INDICATION]
> Dans la forme demandée, le coefficient constant du dénominateur est 1 ; la normalisation se fait après le calcul du déterminant.

#### Solution

Avec des conditions initiales nulles, la transformation de Laplace remplace la dérivation par la multiplication par $p$. On obtient un système de la forme :

$$\begin{pmatrix}P_{11}&P_{12}\\P_{21}&P_{22}\end{pmatrix}\begin{pmatrix}\Theta_1\\\Theta_2\end{pmatrix}=\begin{pmatrix}0\\C_2\end{pmatrix},$$

avec :

$$\begin{aligned}
P_{11}&=3{,}4p^2-11{,}5p+108{,}2,\\
P_{12}&=2{,}6p^2-19{,}2p+5{,}2,\\
P_{21}&=2{,}6p^2+7{,}7p+15{,}9,\\
P_{22}&=1{,}9p^2+17{,}1.
\end{aligned}$$

Multiplier la seconde ligne par $P_{11}$ et lui retrancher la première multipliée par $P_{21}$ élimine $\Theta_1$. Le résultat est :

$$H_{L4}(p)=\frac{P_{11}}{P_{11}P_{22}-P_{12}P_{21}}.$$

Le terme constant du dénominateur est $108{,}2\times17{,}1-5{,}2\times15{,}9=1767{,}54$. Son coefficient de plus haut degré est $3{,}4\times1{,}9-2{,}6^2=-0{,}30$. En conservant les coefficients intermédiaires avant arrondi :

$$H_{L4}(p)=\frac{108{,}2-11{,}5p+3{,}4p^2}{1767{,}54+68{,}59p+356{,}70p^2+8{,}05p^3-0{,}30p^4}.$$

Il faut diviser **numérateur et dénominateur** par $1767{,}54$. On lit alors :

| Coefficient | Valeur | Coefficient | Valeur |
|---|---:|---|---:|
| $a_0$ | $0{,}0612$ | $b_1$ | $0{,}0388$ |
| $a_1$ | $-0{,}00651$ | $b_2$ | $0{,}2018$ |
| $a_2$ | $0{,}00192$ | $b_3$ | $0{,}00455$ |
| | | $b_4$ | $-0{,}000170$ |

### Q13
> [!INDICATION]
> Distinguer les valeurs qui annulent le numérateur de celles qui annulent le dénominateur. Lesquelles déterminent les modes libres ?

#### Solution

Un pôle à partie réelle strictement positive produit un mode dont l'amplitude croît exponentiellement. C'est le cas de $p_2=+50{,}5\,\mathrm{s^{-1}}$, qui n'est pas compensé par un zéro. Même une petite excitation peut donc éloigner la position de celle prévue.

**Le fonctionnement en boucle ouverte n'est pas stable.** Une rétroaction convenablement réglée est nécessaire ; la seule présence d'une rétroaction ne suffirait pas à démontrer la stabilité.

> [!PIEGE]
> Un zéro dans le demi-plan droit peut rendre la commande plus difficile, mais ce n'est pas un pôle instable. Ici le pôle réel positif suffit pour conclure, indépendamment des valeurs précises des zéros.

## Partie III — Conception et analyse de lois de commande de l'exosquelette

La partie III.A se place au niveau d'un **motoréducteur** : une consigne de couple produit-elle presque immédiatement un couple réel ? La partie III.B change de niveau : supposant le couple disponible, lequel faut-il demander ? Ces deux boucles ne régulent pas la même grandeur.

**III.A — Conception de l'asservissement en couple d'un actionneur**

**III.A.1 — Modèle dynamique d'un axe**

### Q14
> [!INDICATION]
> Reprendre la dérivation de Q7 en choisissant maintenant la cuisse pour solide de référence. Quel point de la chaîne est alors fixe ?

#### Solution

Le pivot $B$ est fixe dans la cuisse et $\overrightarrow{BG_3}=-L_0\vec z'_3$. L'orientation relative de la base primée varie à la vitesse $\dot\theta_2$. La vitesse est donc $L_0\dot\theta_2\vec y'_3$ et l'accélération :

$$\boxed{\vec a_{G_3,3/2}=L_0\ddot\theta_2\vec y'_3+L_0\dot\theta_2^2\vec z'_3}$$

On retrouve Q7 sans le transport du point $B$ et sans les dérivées de $\theta_1$.

### Q15
> [!INDICATION]
> Choisir $B$ comme point de moment. L'inertie nécessaire est-elle celle fournie dans l'annexe, ou celle autour d'un axe parallèle ?

#### Solution

La cuisse est fixe par rapport au buste galiléen. On isole 3. Les couples moteur et patient s'appliquent autour de l'axe de genou ; la réaction du pivot n'a pas de composante de moment sur cet axe. Le bras de levier algébrique du poids est $L_0\sin(\theta_2+\alpha)$. Par le théorème du moment dynamique :

$$C_2+C_{\mathrm{genou}}-m_3gL_0\sin(\theta_2+\alpha)=I_{B,x3}\ddot\theta_2.$$

Le théorème de Huygens donne l'inertie par rapport à l'axe du pivot. On identifie ainsi les deux termes de $C_2=A_{\mathrm{eq}}\ddot\theta_2+C_r$ :

$$\boxed{A_{\mathrm{eq}}=I_{x3}+m_3L_0^2=0{,}08+18(0{,}20^2+0{,}25^2)=1{,}925\,\mathrm{kg\,m^2}}$$

$$\boxed{C_r=m_3gL_0\sin(\theta_2+\alpha)-C_{\mathrm{genou}}}$$

Le terme $C_r$ n'est pas un frottement : il rassemble la compensation de la pesanteur et la contribution du patient avec son signe. Pour les réglages numériques suivants, la valeur imposée est $2{,}0\,\mathrm{kg\,m^2}$.

**III.A.2 — Élaboration de la commande en couple de l'actionneur**

### Q16
> [!INDICATION]
> Il y a deux retours différents : celui de la force contre-électromotrice dans le moteur, puis celui de la mesure du courant au comparateur. Les traiter dans cet ordre.

> [!INDICATION]
> À perturbation nulle, éliminer $\Omega_m$ pour obtenir la relation entre $U_m$ et $I_m$. Introduire seulement ensuite le PI.

#### Solution

Reprenons le bloc mécanique **tel qu'il est écrit** en annexe C et notons $J_b=rA_{\mathrm{eq}}$ son coefficient devant $p$. Les équations du procédé sont :

$$\begin{aligned}
C_m&=k_iI_m,\\
J_b p\,\Omega_m&=C_m,\\
(R_m+L_mp)I_m&=U_m-k_e\Omega_m.
\end{aligned}$$

En éliminant la vitesse, puis en multipliant par $p$, on trouve :

$$\left(L_mp^2+R_mp+\frac{k_ek_i}{J_b}\right)I_m=pU_m.$$

Or la tension est issue de la différence entre la consigne adaptée et la mesure :

$$pU_m=K(1+Tp)(K_1C_{\mathrm{ref}}-K_{\mathrm{capi}}I_m).$$

En regroupant les termes en $I_m$ puis en multipliant la sortie courant par $k_i$, on obtient le transfert en couple moteur :

$$H_C(p)=\frac{K_1k_iK(1+Tp)}{L_mp^2+(R_m+KK_{\mathrm{capi}}T)p+KK_{\mathrm{capi}}+k_ek_i/J_b}.$$

Appelons $D=KK_{\mathrm{capi}}+k_ek_i/J_b$ le terme constant. Après division par $D$, le coefficient de $p^2$ vaut $1/\omega_c^2$ et celui de $p$ vaut $2\xi_c/\omega_c$. L'identification complète est :

$$\begin{aligned}
K_c&=\frac{K_1k_iK}{D},\\
T_c&=T,\\
\omega_c&=\sqrt{\frac{D}{L_m}},\\
\xi_c&=\frac{R_m+KK_{\mathrm{capi}}T}{2\sqrt{L_mD}}.
\end{aligned}$$

> [!PIEGE]
> La sortie de $H_C$ est $C_m$, pas $C_2$, et le retour est pris sur $I_m$, pas sur la position. Ni le facteur de multiplication du couple par le réducteur ni l'intégration donnant l'angle ne doivent être ajoutés au numérateur de $H_C$.

### Q17
> [!INDICATION]
> Utiliser la règle de temps de réponse donnée dans l'énoncé pour viser une pulsation propre. Parmi les expressions de Q16, repérer celle qui permet de régler cette pulsation sans connaître $T$.

#### Solution

La durée cible est $0{,}1\,\mathrm{ms}$, soit $10^{-4}\,\mathrm s$. Pour le modèle critique sans le zéro, la règle proposée donne :

$$\omega_c^\star\simeq\frac{5}{10^{-4}}=5{,}0\times10^4\,\mathrm{rad\,s^{-1}}.$$

Le réglage doit réaliser $D=L_m(\omega_c^\star)^2$. Or $L_m=0{,}49\times10^{-3}\,\mathrm H$ et $J_b=0{,}01\times2{,}0=0{,}020\,\mathrm{kg\,m^2}$ dans le bloc de l'annexe. Il vient :

$$\boxed{K=\frac{L_m(\omega_c^\star)^2-k_ek_i/J_b}{K_{\mathrm{capi}}}\simeq1{,}225\times10^6\,\mathrm{s^{-1}}}$$

La grande valeur de $K$ s'explique par le carré de la pulsation visée. Dans l'écriture du PI retenue, $K$ est le coefficient du terme intégral $K/p$, pas le gain proportionnel du correcteur.

### Q18
> [!INDICATION]
> Une fois la pulsation fixée, quel coefficient du polynôme caractéristique règle la nature des pôles ?

#### Solution

Le régime apériodique critique d'un dénominateur du second ordre correspond à $\xi_c=1$. Le coefficient de $p$ doit donc vérifier :

$$R_m+KK_{\mathrm{capi}}T=2\sqrt{L_mD}.$$

En utilisant $D=L_m(\omega_c^\star)^2$, on obtient :

$$\boxed{T=\frac{2L_m\omega_c^\star-R_m}{KK_{\mathrm{capi}}}\simeq38{,}1\,\mathrm{\mu s}}$$

Le dénominateur normalisé devient $(1+p/\omega_c^\star)^2$. Cette conclusion porte sur les pôles, pas encore sur la monotonie de la réponse : le numérateur contient toujours $1+Tp$.

### Q19
> [!INDICATION]
> Raisonner en régime permanent en identifiant les deux arbres du réducteur. Lequel porte la grandeur de consigne ?

#### Solution

La consigne est celle du couple désiré **sur l'articulation**. Pour un réducteur idéal, la vitesse de sortie vaut $r$ fois la vitesse moteur ; la conservation de la puissance impose que le couple de sortie vaille $1/r$ fois le couple moteur. Pour transmettre à l'articulation la totalité de la consigne, le moteur doit donc en fournir la fraction $r$.

On impose $H_C(0)=r$ dans la formule de Q16 :

$$\boxed{K_1=\frac{rD}{k_iK}\simeq1{,}12\times10^{-2}\,\mathrm{V/(N\,m)}}$$

L'unité correspond à une consigne ramenée dans l'unité de la mesure $K_{\mathrm{capi}}I_m$. Après le réducteur, le gain statique entre $C_{\mathrm{ref}}$ et $C_2$ vaut bien 1.

### Q20
> [!INDICATION]
> Examiner séparément trois propriétés de la réponse : la valeur finale, la position des pôles et la durée avant de rester définitivement dans la bande à 5 %.

> [!INDICATION]
> Pour vérifier le résultat sans le tracé, conserver le zéro du PI dans la fonction de transfert réellement obtenue.

#### Solution

La figure 10 correspond à une consigne de $1\,\mathrm{N\,m}$ et à une sortie **après** réduction. Avec les gains déterminés, le transfert à utiliser est :

$$\frac{C_2(p)}{C_{\mathrm{ref}}(p)}=\frac{1+Tp}{(1+p/\omega_c)^2}.$$

Les traits des courbes ne figurent pas dans le texte extrait. La réponse indicielle se reconstitue en divisant cette expression par $p$ puis en revenant au temps. Pour $x=\omega_ct$ et une sortie exprimée en $\mathrm{N\,m}$, sa valeur numérique est :

$$y(x)=1+\big[(\omega_cT-1)x-1\big]e^{-x}.$$

- **Précision.** L'exponentielle s'éteint et $y$ tend vers 1. L'écart relatif permanent est nul, donc inférieur à $1\,\%$.
- **Stabilité et allure.** Les deux pôles sont confondus à $-\omega_c$. Le régime des pôles est bien critique. Mais $\omega_cT\simeq1{,}91$ : le terme devant l'exponentielle change de signe. La sortie dépasse le plateau, avec un maximum calculé d'environ $1{,}11\,\mathrm{N\,m}$. Si « apériodique critique » est interprété comme la demande d'une montée sans dépassement, cette allure n'est pas obtenue.
- **Rapidité.** Sur le zoom, il faudrait lire la **dernière** intersection avec les bords de la bande à 5 %. Dans le modèle elle a lieu sur le bord supérieur, lorsque $[(\omega_cT-1)x-1]e^{-x}=0{,}05$. La solution sur la branche descendante est $x\simeq3{,}94$, d'où $t_{r,5\,\%}\simeq0{,}079\,\mathrm{ms}$. Le résultat est du bon ordre de grandeur et plus rapide que la cible, mais pas dans sa tolérance bilatérale de $\pm10\,\%$.

> [!METHODE]
> Une règle de synthèse appliquée à un modèle simplifié ne vaut pas vérification. Ici l'approximation consistait à retirer un zéro ; il faut donc précisément le remettre pour vérifier le temps de réponse.

**III.A.3 — Vérification de la cohérence de la commande en couple sur l'exosquelette**

### Q21
> [!INDICATION]
> Pour chaque paire de modèles, préciser ce que l'on a changé et ce que l'on mesure. Puis comparer l'écart à une échelle pertinente, pas à zéro au sens strict.

#### Solution

**Figure 11 : influence du moteur asservi sur le mouvement.** Mod1 utilise le modèle mécanique soumis directement à la commande en couple, Mod2 y intercale les actionneurs asservis. L'écart est représenté à l'échelle de quelques $10^{-10}\,\mathrm{rad}$. C'est négligeable devant la tolérance de position $10^{-2}\,\mathrm{rad}$.

**Figure 12 : influence de la mécanique couplée sur le couple produit.** Cette fois, on conserve la commande du moteur et on compare l'axe isolé Mod3 à l'axe intégré au modèle couplé Mod2. L'échelle de l'écart est de quelques $10^{-5}\,\mathrm{N\,m}$ pour une consigne de $1\,\mathrm{N\,m}$. Ce sont des ordres de grandeur tirés des échelles, non des maximums lus avec précision.

**Conclusion :** sur les durées et pour l'entrée testées, la boucle de couple est assez rapide pour être transparente à l'échelle du mouvement du patient. Dans la suite on peut prendre $C_a\simeq C_{\mathrm{ref}}$. Cela n'autorise pas à négliger le couplage dans le **calcul** de $C_{\mathrm{ref}}$ ; c'est seulement la conversion de cette consigne en couple réel qui peut être simplifiée.

**III.B — Synthèse de la loi de commande de l'exosquelette**

**III.B.1 — Formulation d'un modèle pour la synthèse de la loi de commande**

### Q22
> [!INDICATION]
> Égaler le couple prédit par la mécanique et celui demandé par la loi interne. Quels termes figurent à l'identique dans les deux membres ?

#### Solution

La loi interne fournit les termes $M_2\dot\Theta+C$ calculés avec l'état du système. Lorsqu'on l'injecte dans le modèle, ces termes se simplifient. Il reste :

$$M_1\ddot\Theta+M_3C_p=M_1U.$$

La multiplication **à gauche** par $M_1^{-1}$ donne :

$$\ddot\Theta=U-M_1^{-1}M_3C_p.$$

Par identification :

$$\boxed{M=-M_1^{-1}M_3}$$

Avec $M_3=-I_2$, la contribution du patient à l'accélération devient $+M_1^{-1}C_p$. Le terme dépend en général de la configuration ; compenser les termes de vitesse et de pesanteur ne fait pas disparaître l'action volontaire du patient.

### Q23
> [!INDICATION]
> Prendre la colonne de la matrice des efforts qui correspond au seul couple patient variable. Transformer ensuite chaque ligne de l'équation différentielle.

#### Solution

Le couple de hanche du patient ne varie pas dans l'exercice considéré. Le vecteur des variations de couple a donc sa première composante nulle, et la seconde colonne de la matrice donnée multiplie $C_g$. Avec des variations initiales nulles, les relations de Laplace sont :

$$\boxed{p^2\tilde\theta_1(p)=2338\tilde\theta_2(p)+9{,}93C_g(p)+U_1(p)}$$

$$\boxed{(p^2+2921)\tilde\theta_2(p)=12{,}9C_g(p)+U_2(p)}$$

La première ligne contient l'angle du genou. En revanche, la seconde ne contient pas l'angle de hanche. Cette dissymétrie simplifiera la recherche des gains croisés.

### Q24
> [!INDICATION]
> Étudier d'abord le mouvement libre du genou. Puis imaginer le genou immobile et une vitesse initiale non nulle à la hanche.

#### Solution

Le système homogène est triangulaire ; son polynôme caractéristique est :

$$P_{\mathrm{libre}}(p)=p^2(p^2+2921).$$

Le genou peut osciller indéfiniment à la pulsation $\sqrt{2921}\simeq54{,}0\,\mathrm{rad\,s^{-1}}$ : il n'y a aucun amortissement. Il y a en outre deux pôles en zéro. Avec un genou immobile et une commande nulle, toute vitesse initiale de la hanche se conserve et fait croître linéairement son angle. Même en partant du repos, une commande $u_1$ constante non nulle peut engendrer un angle non borné.

**Le système non corrigé ne revient pas à l'équilibre ; il n'est pas non plus stable au sens entrée bornée-sortie bornée.**

> [!PIEGE]
> « Aucun pôle de partie réelle strictement positive » ne signifie pas « asymptotiquement stable ». Il faut examiner les pôles sur l'axe imaginaire, et ici notamment le double intégrateur.

**III.B.2 — Dimensionnement de la loi de commande pour le renforcement musculaire**

### Q25
> [!INDICATION]
> Pour obtenir un ressort apparent, que doit-il rester du déplacement une fois que le patient maintient un couple constant ? Comparer avec la fonction d'une intégrale de l'écart.

#### Solution

Une raideur est le rapport du **couple** au **déplacement final**. À raideur finie, un couple patient non nul doit donc laisser un déplacement non nul tant qu'il est maintenu. Puisque la consigne de position vaut zéro, cela demande justement une erreur de position permanente.

Une intégrale de cet écart ne peut conserver une valeur finie en régime établi que si son entrée tend vers zéro dans ce régime constant. Si la boucle converge, elle ramènera donc la position à sa consigne malgré le couple patient. Le comportement statique sera celui d'un axe qui refuse le déplacement, et non celui du ressort prescrit. **On écarte l'intégrale de position dans le mode renforcement.**

### Q26
> [!INDICATION]
> Remplacer l'erreur par son expression avant d'écrire les commandes $U_1$ et $U_2$. Rassembler ensuite les termes portant le même angle.

#### Solution

En renforcement, la référence de chaque angle et celle de sa dérivée sont nulles. Le correcteur fournit donc un retour négatif de position et de vitesse :

$$\begin{aligned}
U_1&=-(K_{p11}+pK_{v11})\tilde\theta_1-K_{p12}\tilde\theta_2,\\
U_2&=-K_{p21}\tilde\theta_1-(K_{p22}+pK_{v22})\tilde\theta_2.
\end{aligned}$$

On substitue ces deux lignes dans Q23. Dans chaque équation, on laisse à droite l'angle **de l'autre articulation**, car la question veut rendre visible la transmission croisée. Les polynômes devant l'angle propre à chaque ligne sont :

$$\begin{aligned}
D_1(p)&=p^2+K_{v11}p+K_{p11},\\
D_2(p)&=p^2+K_{v22}p+2921+K_{p22}.
\end{aligned}$$

On lit les quatre transferts dans les deux expressions :

$$\tilde\theta_1=\underbrace{\frac{9{,}93}{D_1}}_{H_{C1}}C_g+\underbrace{\frac{2338-K_{p12}}{D_1}}_{H_{C2}}\tilde\theta_2,$$

$$\tilde\theta_2=\underbrace{\frac{12{,}9}{D_2}}_{H_{C3}}C_g+\underbrace{\frac{-K_{p21}}{D_2}}_{H_{C4}}\tilde\theta_1.$$

À ce stade il n'est ni nécessaire ni avantageux d'inverser un système complet pour n'exprimer les angles qu'en fonction du couple.

### Q27
> [!INDICATION]
> Pour supprimer une transmission à toute fréquence, agir sur son numérateur. Distinguer le couplage déjà présent dans le modèle et celui que le correcteur pourrait introduire.

#### Solution

La transmission $\tilde\theta_2\to\tilde\theta_1$ s'annule lorsque la commande compense le terme $2338\tilde\theta_2$ qui était présent dans la première ligne. Il faut donc :

$$\boxed{K_{p12}=2338\,\mathrm{s^{-2}}}$$

Aucun angle de hanche n'intervenait dans la seconde ligne du modèle. Pour ne pas en introduire par le correcteur, il faut :

$$\boxed{K_{p21}=0}$$

Le système est alors découplé **en angles**. Un effort au genou peut toujours produire deux déplacements, car il intervient directement dans les deux équations par les coefficients $9{,}93$ et $12{,}9$. La question suivante vise précisément à rendre l'un de ces deux déplacements très petit.

### Q28
> [!INDICATION]
> Vérifier le sens du rapport dans chaque gain statique. Un transfert angle/couple est-il une raideur ou son inverse ?

> [!INDICATION]
> Régler d'abord les termes constants des deux dénominateurs. Identifier ensuite les coefficients de $p$ avec ceux du polynôme monique d'un second ordre.

#### Solution

En renforcement, la raideur demandée par l'annexe A est $k_g=5\,\mathrm{N\,m\,rad^{-1}}$ au genou. Pour le déplacement de la hanche sous le même couple de genou, on demande $k_h=200k_g=1000\,\mathrm{N\,m\,rad^{-1}}$. Après découplage, les gains statiques sont donc à régler comme suit :

$$\begin{aligned}
H_{C1}(0)&=\frac{9{,}93}{K_{p11}}=\frac{1}{k_h},\\
H_{C3}(0)&=\frac{12{,}9}{2921+K_{p22}}=\frac{1}{k_g}.
\end{aligned}$$

Le premier terme constant doit valoir $9930\,\mathrm{s^{-2}}$ et le second $64{,}5\,\mathrm{s^{-2}}$. Cela donne :

$$\boxed{K_{p11}=9930\,\mathrm{s^{-2}}}$$

$$\boxed{K_{p22}=64{,}5-2921=-2856{,}5\,\mathrm{s^{-2}}}$$

Pour le réglage dynamique, le dénominateur monique de référence est $p^2+2\xi\omega p+\omega^2$. La pulsation propre du transfert de hanche est donc $\omega_1=\sqrt{9930}\simeq99{,}6\,\mathrm{rad\,s^{-1}}$. Celle du transfert de genou est $\omega_3=\sqrt{64{,}5}\simeq8{,}03\,\mathrm{rad\,s^{-1}}$. Les coefficients de vitesse valent :

$$\boxed{K_{v11}=2\xi\omega_1\simeq139{,}5\,\mathrm{s^{-1}}}$$

$$\boxed{K_{v22}=2\xi\omega_3\simeq11{,}2\,\mathrm{s^{-1}}}$$

> [!PIEGE]
> Ne pas rejeter $K_{p22}$ parce qu'il est négatif. C'est **$2921+K_{p22}$** qui joue le rôle de $\omega_3^2$. On diminue la raideur déjà présente dans le modèle linéarisé pour que le genou puisse céder suffisamment à l'effort.

### Q29
> [!INDICATION]
> Compter les paramètres libres une fois imposés le découplage, les deux gains statiques et les deux amortissements.

#### Solution

À amortissement fixé, le temps de réponse d'un second ordre sans zéro varie comme l'inverse de sa pulsation propre. Or, dans Q28, la raideur fixe à elle seule $\omega_1^2$ ou $\omega_3^2$, car le numérateur de chaque transfert couple-angle est déjà imposé. Le gain dérivé est ensuite entièrement déterminé par l'amortissement.

**Les deux équations sont découplées, mais la rapidité n'est pas un réglage supplémentaire indépendant pour chacun des axes.** On pourrait changer un gain dérivé sans modifier l'autre axe ; on perdrait alors l'amortissement demandé sur l'axe modifié.

**III.B.3 — Analyse de la loi de commande pour la rééducation à la proprioception de la verticalité et de la marche**

### Q30
> [!INDICATION]
> Dans ce nouvel exercice, l'entrée utile n'est plus l'effort. Se demander quelle commande le PD fournirait à l'arrêt si les deux erreurs de position étaient exactement nulles.

#### Solution

Le réglage précédent réalise une **relation entre un effort et un déplacement**, et non une loi de poursuite de trajectoire. Dans le modèle linéarisé de Q23, à variation d'effort patient nulle, un angle de genou non nul demande une commande non nulle pour équilibrer le terme de position. Si les références sont constantes et exactement atteintes, les entrées proportionnelle et dérivée du PD sont toutes deux nulles : ce correcteur ne peut fournir cette commande d'équilibre sans laisser d'écart. En mouvement, il doit de plus produire les accélérations nécessaires au suivi.

**Le seuil de $0{,}01\,\mathrm{rad}$ en poursuite n'est donc pas garanti par le réglage de raideur.** L'action intégrale envisagée pour la proprioception permet, si la boucle est stabilisée, de conserver une commande d'équilibre alors même que l'erreur de position est revenue à zéro.

> [!PIEGE]
> L'argument n'est pas « tout PD a nécessairement une erreur de position sur un échelon ». Cela dépend aussi du procédé. Il faut notamment distinguer une **variation** de couple patient nulle dans le modèle linéarisé et un couple **total** nul dans le modèle compensé exact. Dans ce dernier cas, $\ddot\Theta=U$ ; si l'on réemploie les anciens gains, le gain de genou négatif n'est plus compensé par un terme de raideur du procédé et n'assure pas le rappel vers la consigne.

### Q31
> [!INDICATION]
> Identifier d'abord la boucle qui a été ouverte : la boucle de hanche est déjà fermée. Pour chaque marge, c'est sur un diagramme que l'on repère la pulsation, et sur l'autre que l'on lit la marge.

> [!INDICATION]
> Distinguer ce que les marges renseignent (stabilité et éloignement de la limite d'instabilité) de ce qui détermine l'erreur permanente ou l'erreur sur une trajectoire.

#### Solution

Le transfert à étudier est $L(p)=\tilde\theta_2(p)/\tilde\varepsilon_2(p)$ dans la configuration indiquée en annexe D.

1. **Marge de phase.** Repérer une pulsation $\omega_u$ telle que le gain soit nul **en dB**, c'est-à-dire que le module vaille 1. Reporter cette pulsation sur la courbe de phase. La marge signée est :
   
   $$M_\varphi=180^\circ+\arg L(j\omega_u).$$

2. **Marge de gain.** Repérer une pulsation $\omega_\pi$ où la phase vaut $-180^\circ$. Reporter cette pulsation sur la courbe de gain. La marge en décibels est :
   
   $$M_{G,\mathrm{dB}}=-20\log_{10}|L(j\omega_\pi)|.$$

3. **Interprétation.** Dans le cas d'un croisement unique usuel et sans pôle ouvert dans le demi-plan droit, des marges positives correspondent à une boucle fermée stable. Si plusieurs croisements existent, il faut examiner leurs sens et appliquer le critère du revers au lieu de choisir arbitrairement une lecture. L'annexe A n'impose pas de valeurs numériques minimales de marge.
4. **Précision.** Pour un retour unitaire, le transfert de la consigne vers l'erreur est $1/(1+L)$. Si la boucle est stable et que l'intégrale donne un gain de boucle infini en très basse fréquence, l'erreur finale pour une consigne constante est nulle. En revanche, le suivi du pas de marche dépend du gain aux fréquences **du mouvement** ; des marges positives ne prouvent pas à elles seules la précision de $5\,\mathrm{mm}$.

**Limite décisive :** l'annexe D extraite contient les axes et leurs graduations, mais pas les deux courbes. Ni $\omega_u$, ni $\omega_\pi$, ni même les signes des marges ne s'en déduisent. Le verdict numérique et la conclusion inconditionnelle de stabilité nécessitent l'annexe graphique.

## Partie IV — Synthèse

La dernière question se lit en identifiant d'abord l'entrée de chaque essai. Sur la figure 14 c'est un couple : on contrôle une raideur. Sur la figure 15 ce sont des angles : on contrôle une erreur de suivi.

### Q32
> [!INDICATION]
> Pour le premier essai, prédire les plateaux à partir du couple d'essai. Pour le second, comparer chaque sortie à sa propre consigne et non à la consigne de l'autre axe.

> [!INDICATION]
> Distinguer la convergence finale, la borne sur l'erreur au cours d'un ralliement et la preuve d'équilibre pendant toute une marche.

#### Solution

**Renforcement musculaire, figure 14.** En divisant le couple patient par les raideurs dimensionnées, on prévoit :

| Axe observé | Couple appliqué au genou | Déplacement final calculé |
|---|---:|---:|
| Hanche | $1\,\mathrm{N\,m}$ | $1/1000=0{,}001\,\mathrm{rad}$ |
| Genou | $1\,\mathrm{N\,m}$ | $1/5=0{,}20\,\mathrm{rad}$ |

Ces valeurs se situent aux niveaux indiqués par les échelles des deux graphes. Les deux transferts ont des pôles stables et le même amortissement ; la hanche, de pulsation propre plus élevée, atteint plus vite son petit déplacement final. L'angle du genou est 200 fois plus grand : **le modèle permet un mouvement volontaire du genou, de raideur $5\,\mathrm{N\,m\,rad^{-1}}$, avec une influence limitée sur la hanche.** Il ne faut pas comparer $0{,}20\,\mathrm{rad}$ à la tolérance de poursuite de la marche : dans cet essai, c'est le déplacement souhaité sous effort.

**Proprioception, figure 15.** La vérification consiste à comparer les sorties aux consignes $0{,}014\,\mathrm{rad}$ pour la hanche et $0{,}009\,\mathrm{rad}$ pour le genou. Des réponses qui se stabilisent sur ces plateaux valident le ralliement sans erreur permanente, comme attendu d'une action intégrale efficace en boucle stable. Les courbes ne sont pas restituées dans l'extraction : les consignes sont connues, mais on ne peut pas les présenter comme deux plateaux *mesurés*, ni chiffrer un dépassement.

**Portée de la conclusion.** En position finale, si les consignes sont exactement atteintes, le talon rejoint sa position désirée par la géométrie de Q1. Pour certifier la précision pendant un pas, il faut au contraire comparer $D(t)$ à $D_{\mathrm{ref}}(t)$ à chaque instant, ou utiliser le critère angulaire imposé dans la partie I. Ainsi, pour un échelon de hanche de $0{,}014\,\mathrm{rad}$ appliqué depuis zéro, l'écart initial dépasse nécessairement $0{,}01\,\mathrm{rad}$, même si la convergence finale est excellente. **Le comportement de raideur est vérifié par le modèle ; le ralliement en proprioception est l'objectif cohérent de la seconde loi, mais une garantie d'équilibre sur toute la marche ne résulte pas de ce seul essai.**

## Bilan

Trois méthodes sont transposables à d'autres systèmes articulés :

- **Passer d'une exigence globale à une sensibilité locale.** Écrire d'abord la position exacte, puis différencier en respectant la convention d'angles relatifs. Un contrôle sur les unités et une borne géométrique simple permettent de repérer un résultat numérique incohérent.
- **Choisir l'isolement pour éliminer des inconnues.** Pour le couple de hanche, isoler toute la jambe et prendre le moment en $A$ ; pour le couple de genou, isoler le dernier segment et prendre le moment en $B$. Le bon isolement évite de calculer les forces dans les pivots.
- **Associer chaque critère à la bonne fonction de transfert.** La raideur se lit sur le gain statique *couple/déplacement*, la précision de poursuite sur l'erreur, les marges sur la boucle ouverte, le temps de réponse sur la réponse fermée complète. Le même intégrateur qui gâcherait un exercice de renforcement peut être utile au ralliement d'une position.
