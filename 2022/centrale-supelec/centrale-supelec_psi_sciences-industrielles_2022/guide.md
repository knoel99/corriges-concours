# Centrale-Supélec PSI — Sciences industrielles 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/342d061d7624a9cb9434f135c3c4125441374cbf#diff-0f2c8873e331848316b68ba2305212da4f075e365be4ef5c4ea7689bcfd90233) |

## Présentation du sujet

Comment un actionneur qui ne prend pas appui sur la table peut-il réduire le mouvement d’un stabilisateur cardiaque ? La toupie du GyroLock possède un moment cinétique important. En faisant tourner son axe, l’étrier modifie ce moment cinétique et fait apparaître un couple sur le stabilisateur. Il faut à la fois produire **le bon couple** et éviter que l’étrier s’écarte durablement de son orientation utile.

L’épreuve dure **4 heures**, calculatrice autorisée. Les 29 questions suivent trois étapes :

- **I, Q1 à Q4 :** passer d’un déplacement observé au choix d’un axe de rotation. Les outils sont les changements de base et les petits angles.
- **II, Q5 à Q20 :** calculer le couple, régler la boucle qui recentre l’étrier et construire le modèle mécanique. Le point délicat est de distinguer une dérivation dans un repère tournant d’une projection dans ce repère.
- **III, Q21 à Q29 :** déterminer ce que les retours de vitesse et de position peuvent obtenir seuls, puis compenser directement une perturbation estimée. Une borne de déplacement, une marge de phase et le gain d’un correcteur se lisent sur **trois diagrammes différents**.

Une répartition possible est de consacrer 30 minutes à la partie I, 1 h 50 à la partie II et 1 h 20 à la partie III, en conservant 20 minutes de relecture. Q4, Q13, Q15, Q19–Q20 et Q23 restent accessibles même si un calcul antérieur a bloqué. Pour les dernières questions, conserver la loi mécanique donnée en Q18 évite de dépendre d’une erreur de dynamique.

## Partie I — Résultats expérimentaux et modélisation du mécanisme

On cherche d’abord la direction du mouvement à corriger. Le déplacement d’un point, l’axe de rotation responsable et la direction du moment correcteur ne sont pas, en général, une seule et même direction.

### I.A — Mesure du déplacement en bout de stabilisateur

### Q1
> [!INDICATION]
> Repérer sur chaque trace le point le plus haut et le point le plus bas. La limite du cahier des charges concerne-t-elle l’écart entre ces points ou leur position par rapport au zéro ?

#### Solution

La figure 4 concerne le **stabilisateur passif**. On relève pour chaque trace les deux ordonnées extrêmes :

| Trace | Minimum | Maximum |
|---|---:|---:|
| Dorso-ventrale | $u_d^{\min}\simeq-2{,}3\ \mathrm{mm}$ | $u_d^{\max}\simeq+3{,}7\ \mathrm{mm}$ |
| Frontale signée | $u_f^{\min}\simeq-0{,}36\ \mathrm{mm}$ | $u_f^{\max}\simeq+0{,}24\ \mathrm{mm}$ |

On compare les quatre ordonnées à l’intervalle $[-2\,;+2]\ \mathrm{mm}$. La trace frontale y reste. Le mouvement dorso-ventral en sort à ses deux extrêmes, d’où la nécessité d’une **stabilisation active dans cette direction**.

> [!PIEGE]
> Une oscillation entre $-1{,}5$ et $+1{,}5$ mm aurait une étendue de 3 mm, mais respecterait une exigence de $\pm2$ mm. Toujours identifier la grandeur à comparer au seuil.

### I.B — Formulation du modèle de la liaison entre la table d’opération et le stabilisateur

### Q2
> [!INDICATION]
> Écrire le déplacement comme la différence de deux rayons de longueur $L$. Seul le rayon dans la position courante demande un changement de base.

> [!INDICATION]
> Décomposer d’abord $\vec z_1$ dans la base intermédiaire, puis décomposer le vecteur intermédiaire qui n’appartient pas à la base fixe.

#### Solution

Notons $a=\theta_{1x}$ et $b=\theta_{1y}$.

La seconde rotation s’effectue autour de $\vec y'_1$. Une petite rotation positive amène $\vec z'_1$ vers $\vec x_0$. La première rotation s’effectue autour de $\vec x_0$ et amène $\vec z_0$ vers $-\vec y_0$. On a donc :

$$\begin{aligned}
\vec z_1&=\sin b\,\vec x_0+\cos b\,\vec z'_1,\\
\vec z'_1&=-\sin a\,\vec y_0+\cos a\,\vec z_0.
\end{aligned}$$

En écrivant $\overrightarrow{P_0P}=L(\vec z_1-\vec z_0)$, on obtient :

$$\boxed{\overrightarrow{P_0P}=L\big[\sin b\,\vec x_0-\sin a\cos b\,\vec y_0+(\cos a\cos b-1)\vec z_0\big]}$$

La projection sur $\vec y_0$ est un **scalaire signé** :

$$u_d=-L\sin a\cos b.$$

Le déplacement frontal est défini autrement : on enlève la composante dorso-ventrale et on prend la **norme**. Les composantes suivant $\vec x_0$ et $\vec z_0$ étant orthogonales :

$$u_f=L\sqrt{\sin^2 b+(\cos a\cos b-1)^2}.$$

> [!METHODE]
> Vérifier la configuration de référence avant de poursuivre : pour $a=b=0$, les trois composantes du déplacement doivent s’annuler. Un terme constant suivant $\vec z_0$ révélerait que l’on a calculé une position plutôt qu’un déplacement.

### Q3
> [!INDICATION]
> Linéariser les composantes du vecteur avant de calculer la norme de sa projection. Quel renseignement sur un angle est perdu en prenant cette norme ?

> [!INDICATION]
> Un débattement est une différence entre deux positions extrêmes. Pour convertir une étendue mesurée en angle, exprimer le bras de levier et le déplacement dans la même unité.

#### Solution

Au premier ordre, $\sin a\simeq a$, $\sin b\simeq b$ et les cosinus valent 1. Le raccourcissement apparent suivant $\vec z_0$ est du second ordre. Restent deux composantes :

$$\overrightarrow{P_0P}\simeq L\theta_{1y}\vec x_0-L\theta_{1x}\vec y_0.$$

On en tire **$u_d\simeq-L\theta_{1x}$**. Pour la norme frontale, le terme dominant est **$L|\theta_{1y}|$**, et non une fonction linéaire signée de l’angle. Si l’on désigne par $u_x$ la composante suivant $\vec x_0$, alors $u_x\simeq L\theta_{1y}$.

Le signe moins échange le maximum et le minimum pour le mouvement dorso-ventral, mais ne change pas leur écart. Pour deux déplacements signés, la conversion est :

$$\begin{aligned}
\Delta\theta_{1x}&\simeq\frac{u_d^{\max}-u_d^{\min}}{L},\\
\Delta\theta_{1y}&\simeq\frac{u_x^{\max}-u_x^{\min}}{L}.
\end{aligned}$$

La figure 4 fournit un signal frontal signé, puisqu’il prend des valeurs négatives. Au premier ordre, on utilise donc l’étendue de ce signal pour celle de la composante $u_x$. Avec les lectures de Q1 et $L=300\ \mathrm{mm}$ :

$$\begin{aligned}
\Delta\theta_{1x}&\simeq\frac{3{,}7-(-2{,}3)}{300}=2{,}0\times10^{-2}\ \mathrm{rad},\\
\Delta\theta_{1y}&\simeq\frac{0{,}24-(-0{,}36)}{300}=2{,}0\times10^{-3}\ \mathrm{rad}.
\end{aligned}$$

Le débattement **$\Delta\theta_{1y}$** vaut environ un dixième de $\Delta\theta_{1x}$. On néglige donc la rotation autour de $\vec y'_1$. Une fois la rotation autour de $\vec z_0$ également écartée, la liaison cinématique équivalente est un **pivot d’axe $(O_0,\vec x_0)$**.

> [!PIEGE]
> Une petite rotation autour de $\vec x_0$ déplace l’extrémité principalement suivant $\vec y_0$. Négliger le déplacement suivant $\vec x_0$ ne revient donc pas à négliger la rotation autour de $\vec x_0$.

### Q4
> [!INDICATION]
> Considérer le moment qui peut agir sur l’unique mobilité du pivot retenu, et non la direction de déplacement de son extrémité.

#### Solution

La seule coordonnée angulaire conservée est la rotation autour de **$\vec x_0$**. Le moment de compensation doit être porté par cet axe. Pour un effort $f_c\vec y_1$ appliqué au bout d’un bras $L\vec z_1$, le moment perturbateur en $O_0$ est dirigé suivant $-\vec x_0$ si $f_c>0$ ; le moment demandé au GyroLock est alors de sens positif.

## Partie II — Effet gyroscopique et modélisation du stabilisateur

On change deux fois de modèle. En II.A, immobiliser le support permet d’identifier les actions transmises à la table. En II.C, la souplesse du support est réintroduite pour prévoir le déplacement que produisent ces actions. Les points de réduction des moments doivent être relus à chaque étape.

### II.A — Étude de l’effet gyroscopique généré par le système GyroLock

### Q5
> [!INDICATION]
> Composer les vitesses angulaires de la toupie et de l’étrier. Choisir la base où les deux axes instantanés et les coefficients d’inertie sont connus.

#### Solution

Le support (1) est fixe dans cette partie. L’étrier tourne autour de $\vec z_2$ et la toupie tourne relativement à l’étrier autour de $\vec y_2$. La composition des vitesses angulaires donne :

$$\vec\Omega_{3/0}=\dot\theta_2\vec z_2+\dot\theta_3\vec y_2.$$

Au centre d’inertie, la relation de cours est $\vec\sigma(G_3,3/0)=\mathcal I(G_3,3)\vec\Omega_{3/0}$. La symétrie de révolution permet d’utiliser la matrice d’inertie **dans $\mathcal B_2$**, sans exprimer les rotations propres de la toupie dans $\mathcal B_3$. On trouve :

$$\boxed{\vec\sigma(G_3,3/0)=B_3\dot\theta_3\vec y_2+A_3\dot\theta_2\vec z_2}$$

### Q6
> [!INDICATION]
> Au centre d’inertie, dériver le moment cinétique par rapport au référentiel galiléen. Parmi les deux vecteurs de base présents, lequel change de direction dans ce référentiel ?

#### Solution

Les coefficients du moment cinétique sont exprimés dans une base tournante. La règle de dérivation d’un vecteur $\vec u$ est :

$$\left(\frac{\mathrm d\vec u}{\mathrm dt}\right)_0=\left(\frac{\mathrm d\vec u}{\mathrm dt}\right)_2+\vec\Omega_{2/0}\times\vec u.$$

Le premier terme appliqué à $\vec\sigma$ donne les deux termes d’accélération angulaire. Le second ne porte que sur la composante suivant $\vec y_2$ puisque $\vec\Omega_{2/0}$ est colinéaire à $\vec z_2$. Comme $\vec z_2\times\vec y_2=-\vec x_2$, il vient :

$$\boxed{\vec\delta(G_3,3/0)=-B_3\dot\theta_2\dot\theta_3\vec x_2+B_3\ddot\theta_3\vec y_2+A_3\ddot\theta_2\vec z_2}$$

> [!METHODE]
> Le terme gyroscopique peut exister à **vitesses angulaires constantes**. Il traduit une variation de direction du moment cinétique, pas nécessairement une variation de sa norme.

### Q7
> [!INDICATION]
> Isoler un ensemble assez grand pour que les actions des deux moteurs disparaissent du bilan extérieur. Dans quelle base les trois moments inconnus sont-ils définis ?

#### Solution

On isole **le support, l’étrier et la toupie**. Les liaisons entre eux et les couples moteurs ne traversent pas la frontière du système. La pesanteur est négligée et l’action cardiaque ne sera ajoutée qu’à la question suivante. Il reste l’action de (0) sur (1), donnée en $G_3$.

Dans le référentiel galiléen, le moment de cette action au point $G_3$ est égal au moment dynamique total en ce point. Le support est immobile et l’étrier a une inertie négligeable : le résultat de Q6 constitue le membre dynamique entier. Il reste un **changement de base**, avec :

$$\begin{aligned}
\vec x_2&=\cos\theta_2\vec x_1+\sin\theta_2\vec y_1,\\
\vec y_2&=-\sin\theta_2\vec x_1+\cos\theta_2\vec y_1.
\end{aligned}$$

Par identification :

$$\begin{aligned}
L_{01}&=-B_3\dot\theta_2\dot\theta_3\cos\theta_2-B_3\ddot\theta_3\sin\theta_2,\\
M_{01}&=-B_3\dot\theta_2\dot\theta_3\sin\theta_2+B_3\ddot\theta_3\cos\theta_2,\\
N_{01}&=A_3\ddot\theta_2.
\end{aligned}$$

Pour $\theta_2=0$ et une vitesse de toupie constante, le terme en produit de vitesses est entièrement porté par l’axe voulu : c’est un contrôle des projections.

### Q8
> [!INDICATION]
> Le point de réduction du torseur de l’encastrement n’est pas $O_0$. Transporter l’action cardiaque au même point avant de sommer les moments.

> [!INDICATION]
> Écrire le bilan avec les deux actions extérieures, puis imposer l’annulation de la composante demandée.

#### Solution

Le transport du glisseur cardiaque emploie le vecteur :

$$\overrightarrow{G_3P}=(L-L_{G3})\vec z_1-H_{G3}\vec y_1.$$

La composante en $\vec y_1$ est parallèle à la force et ne contribue pas au moment. Le moment en $G_3$ du cœur sur le stabilisateur a donc pour projection $-(L-L_{G3})f_c$ sur $\vec x_1$. Le bilan de Q7 devient, avec $\dot\theta_3=\omega_3$ :

$$L_{01}-(L-L_{G3})f_c=-B_3\omega_3\dot\theta_2\cos\theta_2.$$

On identifie $K_3=B_3\omega_3$ et on impose $L_{01}=0$ :

$$\boxed{\dot\theta_2=\frac{(L-L_{G3})f_c}{K_3\cos\theta_2}}$$

Le fonctionnement doit rester éloigné de $\cos\theta_2=0$ : dans cette orientation, le couple gyroscopique n’a plus de composante utile suivant $\vec x_1$.

### Q9
> [!INDICATION]
> Examiner séparément le terme dû à l’orientation de l’étrier et celui dû à la variation de sa vitesse.

#### Solution

À vitesse de toupie constante, le moment parasite suivant $\vec y_1$ est $-c_x\sin\theta_2$. Si la compensation selon $\vec x_1$ est assurée, il vaut aussi $-(L-L_{G3})f_c\tan\theta_2$. Dans le voisinage de la référence choisie, il faut donc **$|\theta_2|\ll1$ rad**.

Suivant $\vec z_1$, le moment parasite est $A_3\ddot\theta_2$. On veut **une accélération angulaire assez faible** pour que ce moment soit négligeable. Il ne s’agit pas d’imposer $\ddot\theta_2=0$ à tout instant : un effort cardiaque variable demande une vitesse de compensation variable.

### Q10
> [!INDICATION]
> Convertir la fréquence en demi-période avant de comparer les temps. Sur une réponse indicielle, chercher la dernière sortie de la bande à 5 %, non le premier passage par la consigne.

> [!INDICATION]
> Sur le zoom de la figure 7, calculer les limites de la bande à partir du plateau, puis vérifier si le dépassement fait ressortir la courbe de cette bande.

#### Solution

La demi-période de la fondamentale de l’essai vaut $1/(2\times1{,}5)\simeq0{,}333\ \mathrm{s}$. Le critère d’un ordre de grandeur donne donc un temps de réponse de l’ordre de **33 ms au plus**.

Pour un plateau à $2\,000\ \mathrm{deg\,s^{-1}}$, la bande à 5 % s’étend de $1\,900$ à $2\,100\ \mathrm{deg\,s^{-1}}$. Sur le zoom de la figure 7, la vitesse atteint la limite inférieure environ **11 ms** après l’échelon. Son maximum, voisin de $2\,070\ \mathrm{deg\,s^{-1}}$, reste dans la bande. Le temps de réponse est environ trente fois plus court que la demi-période, ce qui valide le critère.

La vitesse se stabilise à la valeur de consigne, environ $2\,000\ \mathrm{deg\,s^{-1}}$. Le rapport valeur finale sur amplitude de l’échelon donne **$K_2=H_2(0)\simeq1$**. La rapidité mesurée permet de substituer ce gain à l’entraînement pour l’étude de l’effort cardiaque.

> [!PIEGE]
> Remplacer un actionneur rapide par un gain n’est pas une identité à toute fréquence. La figure 12 réintroduit précisément sa dynamique pour l’étude de stabilité.

### II.B — Réglage du correcteur de la chaine d’asservissement de l’étrier

### Q11
> [!INDICATION]
> L’échelon ne porte pas sur la consigne de position : repérer le point d’injection de $U$. Écrire d’abord la vitesse en fonction de la position mesurée et de cette entrée.

> [!INDICATION]
> Normaliser chaque dénominateur, puis examiner la valeur finale de l’angle, sous réserve de stabilité de la boucle.

#### Solution

La consigne angulaire est nulle. La correction est donc $-C(p)\theta_2(p)$ et s’ajoute à $U(p)$ à l’entrée de la chaîne de vitesse. En conditions initiales nulles :

$$p\theta_2=K_2(U-C\theta_2).$$

Le transfert cherché est $K_2/(p+K_2C(p))$. En **correction proportionnelle**, la forme de premier ordre est :

$$H_{\theta_2,\mathrm P}(p)=\frac{1/K_{10}}{1+p/(K_2K_{10})}.$$

Pour un échelon unitaire et des gains positifs, la valeur finale est son gain statique $1/K_{10}$. L’étrier ne tourne pas indéfiniment, mais il **conserve un angle non nul**, ce que le sujet veut éviter.

En **correction PI**, on multiplie d’abord numérateur et dénominateur par $p$, puis on normalise par $K_2K_{11}$ :

$$H_{\theta_2,\mathrm{PI}}(p)=\frac{p/K_{11}}{1+(K_{10}/K_{11})p+p^2/(K_2K_{11})}.$$

Les coefficients du dénominateur du second ordre sont positifs. On peut appliquer le théorème de la valeur finale à $\theta_2(p)=H_{\theta_2,\mathrm{PI}}(p)/p$ : **$\theta_2(+\infty)=0$**. L’intégrale de l’erreur permet de conserver une correction qui équilibre $U$ alors même que l’erreur angulaire est redevenue nulle.

### Q12
> [!INDICATION]
> Seule la sortie change par rapport à Q11. Passer de la position à la vitesse dans le domaine de Laplace.

#### Solution

En conditions initiales nulles, $\Omega_2=p\theta_2$. Le transfert de vitesse est donc $pH_{\theta_2,\mathrm{PI}}$. D’où :

$$\boxed{H_m(p)=\frac{p^2/K_{11}}{1+(K_{10}/K_{11})p+p^2/(K_2K_{11})}}$$

C’est un **passe-haut** du second ordre, avec un double zéro en $p=0$. Sous la forme à dénominateur monique, son numérateur est $K_2p^2$ et son dénominateur est $p^2+K_2K_{10}p+K_2K_{11}$. Ainsi, la commande de vitesse lente est rejetée pour éviter la dérive, mais une variation suffisamment rapide est transmise, dans le domaine où l’approximation de Q10 est valable.

### Q13
> [!INDICATION]
> Identifier les coefficients de deux polynômes écrits avec le même coefficient de $p^2$.

#### Solution

Le dénominateur monique de référence est $p^2+2\xi_m\omega_m p+\omega_m^2$. Son coefficient de $p$ fixe $K_{10}$ et son terme constant fixe $K_{11}$ :

$$\begin{aligned}
K_{10}&=\frac{2\xi_m\omega_m}{K_2}\simeq 1{,}81\ \mathrm{s^{-1}},\\
K_{11}&=\frac{\omega_m^2}{K_2}\simeq 6{,}00\ \mathrm{s^{-2}}.
\end{aligned}$$

Les unités sont celles d’un correcteur qui transforme une erreur d’angle en consigne de vitesse : les termes $K_{10}$ et $K_{11}/p$ doivent être homogènes.

### II.C — Comportement dynamique du stabilisateur

La liaison n’est plus un encastrement. Le support tourne autour de $\vec x_0$ ; le centre de masse de la toupie peut donc accélérer **même si ses coordonnées dans le support ne varient pas**.

### Q14
> [!INDICATION]
> Choisir le système isolé de sorte à ne pas avoir à calculer les couples moteurs. Chercher ensuite un point et une direction de projection qui éliminent les inconnues de liaison inutiles.

#### Solution

1. **Ensemble isolé :** $\{1,2,3\}$ dans le référentiel galiléen de la table.
2. **Actions extérieures :** l’action de la table par la liaison en $O_0$ et l’action du cœur par la force $f_c\vec y_1$ en $P$. La pesanteur est négligée. Les moteurs ne créent pas d’action extérieure sur cet ensemble.
3. **Théorème du moment dynamique.** Égaler le moment extérieur en $O_0$ à la somme des moments dynamiques en ce même point.
4. **Projection :** prendre la composante sur l’axe fixe $\vec x_0$. Elle élimine les moments transversaux de liaison. La force de liaison en $O_0$ n’a aucun moment en ce point.

La projection du moment de liaison est $-k\theta_1-f\dot\theta_1$. Pour le cœur, le bras est ici **$L$**, puisque l’on réduit en $O_0$.

L’équation scalaire à compléter est :

$$\sum_{i=1}^3\vec\delta(O_0,i/0)\cdot\vec x_0=-k\theta_1-f\dot\theta_1-Lf_c.$$

> [!PIEGE]
> Ne pas ajouter à ce bilan un couple moteur extérieur $c_x$. L’effet gyroscopique se trouve déjà dans le moment dynamique de la toupie ; c’est le changement de membre qui le fera apparaître comme couple de commande.

### Q15
> [!INDICATION]
> Le stabilisateur seul est en rotation autour d’un axe fixe. Quel moment d’inertie faut-il utiliser pour cet axe, sachant que la matrice est donnée au centre de masse ?

#### Solution

L’axe parallèle à $\vec x_0$ passant par $G_1$ a pour moment d’inertie $A_1$. Les deux axes parallèles sont séparés de $L_{G1}$, car $\overrightarrow{O_0G_1}$ est porté par $\vec z_1$.

Avec Huygens, le moment d’inertie autour du pivot devient $A_1+m_1L_{G1}^2$.

La projection du moment cinétique sur l’axe est ce moment d’inertie multiplié par $\dot\theta_1$. Comme le point et l’axe sont fixes dans le référentiel galiléen, sa dérivée donne :

$$\boxed{\vec\delta(O_0,1/0)\cdot\vec x_0=(A_1+m_1L_{G1}^2)\ddot\theta_1}$$

### Q16
> [!INDICATION]
> Partir du vecteur position donné. Ses deux coefficients sont constants, mais ses deux vecteurs unitaires ne le sont pas dans $\mathcal R_0$.

> [!INDICATION]
> Dans l’accélération, séparer le terme en accélération angulaire de celui en carré de vitesse angulaire. Le second doit être dirigé vers l’axe de rotation.

#### Solution

Le vecteur position est $\vec r=H_{G3}\vec y_1+L_{G3}\vec z_1$. Le paramétrage impose sa constance dans $\mathcal R_1$ : la rotation propre de la toupie ne déplace pas son centre par rapport à ce repère. On emploie les dérivées :

$$\begin{aligned}
\left(\frac{\mathrm d\vec y_1}{\mathrm dt}\right)_0&=\dot\theta_1\vec z_1,\\
\left(\frac{\mathrm d\vec z_1}{\mathrm dt}\right)_0&=-\dot\theta_1\vec y_1.
\end{aligned}$$

Il en résulte :

$$\vec V(G_3,3/0)=\dot\theta_1(-L_{G3}\vec y_1+H_{G3}\vec z_1).$$

Une seconde dérivation donne, composante par composante :

$$\boxed{\vec\Gamma(G_3,3/0)=(-L_{G3}\ddot\theta_1-H_{G3}\dot\theta_1^2)\vec y_1+(H_{G3}\ddot\theta_1-L_{G3}\dot\theta_1^2)\vec z_1}$$

On retrouve bien une vitesse perpendiculaire à $\vec r$ et une contribution centripète $-\dot\theta_1^2\vec r$. Ces deux vérifications fixent les signes sans qu’il soit nécessaire de revenir à la base fixe.

### Q17
> [!INDICATION]
> Transporter le moment du torseur dynamique du centre d’inertie au point fixe. Quelle composante de l’accélération a un moment nul en $O_0$ ?

#### Solution

La résultante dynamique est $m_3\vec\Gamma(G_3,3/0)$. La relation de transport est :

$$\vec\delta(O_0,3/0)=\vec\delta(G_3,3/0)+\vec r\times m_3\vec\Gamma(G_3,3/0).$$

Le produit vectoriel du rayon par l’accélération centripète est nul. Pour l’accélération tangentielle de Q16, la projection du produit sur $\vec x_0$ vaut $m_3(H_{G3}^2+L_{G3}^2)\ddot\theta_1$. On ajoute la projection au centre d’inertie, $A_3\ddot\theta_1-c_x$, admise dans les conditions de fonctionnement du sujet :

$$\boxed{\vec\delta(O_0,3/0)\cdot\vec x_0=\big[A_3+m_3(H_{G3}^2+L_{G3}^2)\big]\ddot\theta_1-c_x}$$

### Q18
> [!INDICATION]
> Rassembler, dans le théorème de Q14, tous les coefficients de la même accélération angulaire. Conserver séparément le terme qui dépend de la commande de l’étrier.

#### Solution

Le stabilisateur apporte l’inertie de Q15. L’étrier n’en apporte pas dans le modèle, et la toupie apporte l’inertie de Q17. On identifie :

$$\boxed{J_x=A_1+m_1L_{G1}^2+A_3+m_3(H_{G3}^2+L_{G3}^2)}$$

Le membre dynamique est $J_x\ddot\theta_1-c_x$. En déplaçant le terme gyroscopique vers le membre des excitations, on trouve :

$$J_x\ddot\theta_1+f\dot\theta_1+k\theta_1=c_x-Lf_c.$$

Le signe relatif a une interprétation immédiate : pour annuler l’excitation angulaire de ce modèle autour de $O_0$, le couple commandé doit compenser le moment de la force cardiaque.

### Q19
> [!INDICATION]
> Passer dans le domaine de Laplace, puis repérer sur le schéma à quel endroit est effectué le passage d’un angle à un déplacement. Vérifier aussi où est placé le signe de la perturbation.

#### Solution

Le sens choisi pour $y$ est l’opposé de la projection sur $\vec y_0$ : pour la mobilité retenue, $y=L\sin\theta_1\simeq L\theta_1$. Avec des conditions initiales nulles, le dénominateur mécanique est $D(p)=J_xp^2+fp+k$. La loi de mouvement devient :

$$Y(p)=\frac{L}{D(p)}[C_x(p)-LF_c(p)].$$

La lecture de la figure 10 fournit alors :

$$\begin{aligned}
H_{\mathrm{pert}}(p)&=L,\\
H_1(p)&=\frac{L}{J_xp^2+fp+k}.
\end{aligned}$$

> [!METHODE]
> Suivre les unités dans la chaîne : $H_{\mathrm{pert}}$ transforme une force en moment et $H_1$ un moment en déplacement. Le transfert de la force au déplacement sans commande contient donc **deux facteurs $L$**, d’origines différentes.

### Q20
> [!INDICATION]
> Normaliser le dénominateur pour obtenir 1 comme terme constant. Identifier séparément le coefficient de $p^2$ et celui de $p$.

#### Solution

En divisant numérateur et dénominateur par $k$, on identifie la forme :

$$H_1(p)=\frac{K_1}{1+2\xi_1p/\omega_1+(p/\omega_1)^2}.$$

Les paramètres caractéristiques sont :

| Paramètre | Expression | Valeur |
|---|---|---|
| Gain statique $K_1$ | $L/k$ | $3{,}16\times10^{-3}\ \mathrm{m/(N\,m)}$ |
| Pulsation propre $\omega_1$ | $\sqrt{k/J_x}$ | $91{,}3\ \mathrm{rad\,s^{-1}}$ |
| Amortissement $\xi_1$ | $f/(2\sqrt{kJ_x})$ | $0{,}0307$ |

Les pôles ont une partie réelle négative : un faible amortissement n’est pas une instabilité. En revanche, le transitoire est très oscillatoire. En fréquence, le facteur de résonance $1/(2\xi_1\sqrt{1-\xi_1^2})$ vaut environ 16 par rapport au gain statique. La résonance se trouve près de 91 rad·s⁻¹ : elle importe pour la **commande**, même si elle ne se situe pas dans la bande des fondamentales cardiaques.

## Partie III — Réglage de la loi de commande du stabilisateur

Deux performances vont imposer des contraintes différentes sur le même gain. La stabilité se discute à partir du **transfert de boucle**. Le déplacement admissible se discute à partir du **transfert de la perturbation à la sortie en boucle fermée**.

### III.A — Valeur maximale de $K_p$

### Q21
> [!INDICATION]
> Ouvrir seulement le retour de position. La mesure de vitesse intervient-elle toujours dans la commande ? Annuler l’entrée de perturbation pour calculer le transfert demandé.

#### Solution

L’entrée de la chaîne étudiée est $\varepsilon$, non $Y^*$. Quand la boucle de position est ouverte, on a encore un retour de vitesse $K_vV$. Pour $F_c=0$ et $V=pY$ :

$$\begin{aligned}
U&=K_p\varepsilon-pK_vY,\\
Y&=H_1K_3H_mU.
\end{aligned}$$

L’intégrateur situé entre vitesse et position a compensé le facteur $p$ de $pH_1$ sur le trajet direct. En éliminant $U$, on trouve :

$$\boxed{\frac{Y(p)}{\varepsilon(p)}=\frac{K_pK_3H_m(p)H_1(p)}{1+pK_vK_3H_m(p)H_1(p)}}$$

> [!PIEGE]
> Il n’y a pas de terme en $K_p$ au dénominateur de ce transfert. Un tel terme apparaîtra quand on refermera la boucle de position.

### Q22
> [!INDICATION]
> Se demander ce que devient chacun des deux tracés de Bode quand on multiplie la boucle ouverte par un réel positif. Rechercher la situation limite où le point critique est atteint.

#### Solution

La figure 12 est établie pour $K_v=15$ et **$K_p=1$**. Pour un nouveau $K_p>0$, chaque ordonnée du diagramme de gain augmente de $20\log_{10}K_p$ dB, mais les phases restent les mêmes.

Sur le diagramme, on procède ainsi :

1. repérer la pulsation de passage à $-180^\circ$ sur la courbe de phase, environ $134\ \mathrm{rad\,s^{-1}}$ ;
2. à la même abscisse, lire le gain $g_\pi\simeq-63\ \mathrm{dB}$ ;
3. calculer le facteur qui translate ce gain jusqu’à 0 dB.

On obtient la borne :

$$\boxed{K_{p,\mathrm{crit}}=10^{-g_\pi/20}\simeq1{,}4\times10^3}$$

À cette borne, le gain vaut 0 dB pour une phase de $-180^\circ$. La marge exigée étant **strictement** positive, le réglage doit satisfaire $0<K_p<K_{p,\mathrm{crit}}$.

### III.B — Vérification de la valeur de $K_p$

### Q23
> [!INDICATION]
> Pour un sinus, relier l’amplitude de sortie à l’amplitude d’entrée par le module du transfert. Exprimer les déplacements en mètres avant de calculer le rapport.

#### Solution

Si $f_c(t)=F\sin\omega t$, la sortie permanente d’un système linéaire stable est un sinus de même pulsation, d’amplitude $F|Y(j\omega)/F_c(j\omega)|$. Ici $F=5$ N et la borne d’amplitude est $0{,}002$ m. Il faut donc, à **chaque pulsation** de la bande cardiaque :

$$\left|\frac{Y(j\omega)}{F_c(j\omega)}\right|\le \frac{0{,}002}{5}.$$

La borne est **$G_{\max}=4{,}0\times10^{-4}\ \mathrm{m\,N^{-1}}$**. Pour la figure 13 on la conserve en unités linéaires ; pour la figure 17 on prendra $20\log_{10}(4{,}0\times10^{-4})\simeq-68{,}0$ dB, le gain étant exprimé en $\mathrm{m\,N^{-1}}$.

### Q24
> [!INDICATION]
> L’ordonnée de la figure 13 contient déjà une maximisation sur les fréquences. Il ne reste à faire varier qu’un paramètre.

#### Solution

Pour chaque valeur de $K_p$, la figure 13 retient la **pire** valeur du module effort-déplacement sur la bande utile. Appelons-la $G(K_p)$. La question ne demande pas le minimum de $G$ ; elle demande le plus petit gain de commande acceptable :

$$K_{p,\min}=\inf\{K_p>0:G(K_p)\le 4{,}0\times10^{-4}\ \mathrm{m\,N^{-1}}\}.$$

Graphiquement, on trace l’horizontale d’ordonnée $4{,}0\times10^{-4}\ \mathrm{m\,N^{-1}}$. Son intersection avec la courbe décroissante se trouve à **$K_{p,\min}\simeq2{,}8\times10^3$**. À partir de cette abscisse, le déplacement calculé respecte l’exigence 1.1.

La limite de stabilité lue en Q22 est d’environ $1{,}4\times10^3$, donc inférieure à $K_{p,\min}$. Il n’existe pas de valeur de $K_p$ qui respecte simultanément les deux exigences avec ces seuls retours.

### III.C — Amélioration des performances par compensation de l’effort cardiaque

Au lieu de demander au seul retour de position de corriger un déplacement déjà produit, on cherche à injecter un couple qui s’oppose immédiatement au moment perturbateur. Ce couple est calculé à partir d’une **estimation** de l’effort, dont il faut conserver la dynamique.

### Q25
> [!INDICATION]
> Écrire deux équations : l’une pour la commande de l’étrier, l’autre pour le déplacement. La perturbation apparaît deux fois avec deux chemins différents.

> [!INDICATION]
> Regrouper les termes multipliant $Y$ d’un côté et les termes multipliant $F_c$ de l’autre.

#### Solution

Dans la figure 15, l’estimation est $\widehat F_c=F_c/(1+\tau p)$. La consigne de position est nulle, donc position et vitesse interviennent toutes deux en rétroaction négative :

$$U=C_a\widehat F_c-(K_p+pK_v)Y.$$

Le déplacement résulte de la différence entre le couple gyroscopique et le moment du cœur :

$$Y=H_1(K_3H_mU-H_{\mathrm{pert}}F_c).$$

Après substitution, la réponse en perturbation est :

$$\boxed{H_{F_c}^{\mathrm{est}}(p)=\frac{H_1(p)\left[\dfrac{K_3H_m(p)C_a(p)}{1+\tau p}-H_{\mathrm{pert}}(p)\right]}{1+(K_p+pK_v)K_3H_m(p)H_1(p)}}$$

> [!METHODE]
> Mettre provisoirement $C_a=0$. On doit retrouver une réponse cardiaque de signe négatif avec le dénominateur des retours de vitesse et de position. Ce test détecte une erreur de signe sur le trajet perturbateur.

### Q26
> [!INDICATION]
> Pour rejeter une perturbation sans attendre une erreur de position, comparer les deux couples à l’entrée de la mécanique. Leurs chemins incluent-ils tous deux l’estimateur ?

#### Solution

L’annulation de la réponse pour toute perturbation imposerait que les deux chemins issus de $F_c$ s’annulent exactement au sommateur. Comme le chemin direct via $H_{\mathrm{pert}}$ est déjà affecté d’un signe moins, le correcteur recherché doit réaliser une **égalité**, non une opposition de signe supplémentaire :

$$\frac{K_3H_m(p)C_a(p)}{1+\tau p}=H_{\mathrm{pert}}(p).$$

On isole $C_a$ puis on remplace $H_m$ par le modèle de III.C :

$$\begin{aligned}
C_a(p)&=\frac{H_{\mathrm{pert}}(p)(1+\tau p)}{K_3H_m(p)},\\
C_a(p)&=\frac{L}{K_3}\frac{(1+\tau p)(p^2+2\xi_m\omega_m p+\omega_m^2)}{p^2}.
\end{aligned}$$

Les gains $K_p$ et $K_v$ ne figurent pas dans ce calcul : ils règlent la réaction aux erreurs résiduelles, alors qu’ici on a équilibré les couples **avant** la mécanique.

### Q27
> [!INDICATION]
> Étudier le comportement de l’inverse idéal aux deux extrémités de l’axe fréquentiel. Penser aux effets d’un bruit rapide et d’un petit biais constant de l’estimateur.

#### Solution

**À haute fréquence**, le correcteur se comporte comme $(L/K_3)\tau p$. C’est la conséquence de l’inversion de l’estimateur du premier ordre. Le numérateur étant d’un degré supérieur au dénominateur, le transfert est **impropre** : il demanderait une dérivation idéale de gain non borné. Le bruit de mesure serait amplifié.

**À basse fréquence**, le double zéro de $H_m$ est devenu un double pôle de $C_a$ en zéro. Une erreur lente ou un biais dans l’effort estimé peut donc engendrer de très grandes commandes et des saturations. Physiquement, demander durablement un couple gyroscopique constant tout en gardant l’étrier centré est contradictoire : ce couple demanderait une vitesse d’étrier non nulle dans la durée.

**L’inversion exacte sur toutes les fréquences n’est pas une solution implantable.** Il reste pertinent de chercher une approximation sur la seule bande où il faut rejeter l’effort cardiaque.

### Q28
> [!INDICATION]
> Placer sur le même axe les deux limites de pulsation cardiaque et les pulsations caractéristiques de l’étrier et de l’estimateur.

> [!INDICATION]
> Pour remplacer un correcteur par un réel positif, examiner à la fois la variation du module et l’écart de phase à zéro dans la bande retenue.

#### Solution

La bande cardiaque, de 6,3 à $23\ \mathrm{rad\,s^{-1}}$, se trouve entre la pulsation propre de l’étrier de $2{,}45\ \mathrm{rad\,s^{-1}}$ et la rupture de l’estimateur à $1/\tau=200\ \mathrm{rad\,s^{-1}}$. Sur cette bande, la figure 16 donne un gain d’environ 4,5 à 5,5 dB et une phase d’environ $-17^\circ$ à $+2^\circ$. Cette faible variation de gain et cette phase proche de zéro justifient l’approximation par un gain positif.

Posons $a_m=2\xi_m\omega_m$ et $b_m=\omega_m^2$. Le rapport du correcteur exact à son plateau théorique vaut :

$$R(\omega)=\frac{C_a(j\omega)}{L/K_3}=(1+j\tau\omega)(1-b_m/\omega^2-ja_m/\omega).$$

On peut donc calculer le module en multipliant $\sqrt{1+\tau^2\omega^2}$ par $\sqrt{(1-b_m/\omega^2)^2+(a_m/\omega)^2}$. Sur la bande, ces facteurs donnent un module croissant, de 0,897 environ à 0,998. La phase passe de $-17^\circ$ environ à $+2^\circ$ environ. La variation de module est inférieure à 1 dB ; le déphasage résiduel explique qu’on n’obtiendra pas un rejet parfait.

En prenant le niveau du plateau intermédiaire, environ 5,5 dB, le choix proportionnel est :

$$\boxed{K_a\simeq10^{5{,}5/20}\simeq1{,}9\ \mathrm{rad\,s^{-1}\,N^{-1}}}$$

Le plateau traduit le facteur $L/K_3$ de Q26 lorsque $\omega_m/\omega$ et $\tau\omega$ sont petits.

### Q29
> [!INDICATION]
> Construire une grille de comparaison : pour chaque configuration, repérer le pic mécanique, puis examiner uniquement la bande cardiaque au regard de la limite en décibels.

> [!INDICATION]
> À gains de retour inchangés, distinguer une modification des pôles de boucle d’une diminution de l’effort résiduel. Pour relier les deux figures, convertir le gain en amplitude sous 5 N.

#### Solution

**1. Ce que prédit la mécanique seule.** Il faut partir du transfert en perturbation, non de la boucle ouverte de Q21. En l’absence de commande, le moment cardiaque traverse la mécanique sans compensation :

$$G_{\mathrm{passif}}(p)=-\frac{L^2}{J_xp^2+fp+k}.$$

L’amortissement vaut $0{,}0307$. La figure 17 confirme un pic marqué d’environ $-36\ \mathrm{dB}$ au voisinage de $91\ \mathrm{rad\,s^{-1}}$. Dans la bande cardiaque, le gain est voisin de $-60\ \mathrm{dB}$, ce qui correspond à **environ 4,8 à 5,1 mm d’amplitude** sous 5 N. La tolérance de 2 mm est dépassée, même à des pulsations inférieures à la résonance.

**2. Ce que changent les retours.** Pour $H_m\simeq1$, la boucle sans anticipation se lit comme un modèle mécanique de raideur $k+LK_3K_p$ et de coefficient visqueux $f+LK_3K_v$. L’estimation du coefficient d’amortissement correspondant serait :

$$\xi_{\mathrm{eff}}\simeq\frac{f+LK_3K_v}{2\sqrt{J_x(k+LK_3K_p)}}.$$

Le retour de vitesse permet ainsi d’amortir le mode mécanique. Le pic en boucle fermée sans anticipation est d’environ $-56\ \mathrm{dB}$ vers $122\ \mathrm{rad\,s^{-1}}$, près de 20 dB plus bas que le pic passif. Avec anticipation, on relève environ $-55\ \mathrm{dB}$ vers $121\ \mathrm{rad\,s^{-1}}$.

À gains de retour fixés, l’anticipation de la figure 15 ne change pas les pôles de la boucle de retour. Elle modifie le chemin de la perturbation, ce qui explique la différence de hauteur entre les deux pics en boucle fermée sans changement de l’amortissement des pôles de retour.

**3. Respect du déplacement admissible en fréquence.** Sur la bande cardiaque, le gain en boucle fermée sans anticipation reste voisin de $-60\ \mathrm{dB}$, soit près de 5 mm sous 5 N. Avec anticipation, il vaut environ $-69{,}8\ \mathrm{dB}$ à $6{,}3\ \mathrm{rad\,s^{-1}}$. Après son minimum voisin de $-70\ \mathrm{dB}$, il remonte et franchit la limite de $-68\ \mathrm{dB}$ vers $17{,}5\ \mathrm{rad\,s^{-1}}$.

À la borne haute de $23\ \mathrm{rad\,s^{-1}}$, on lit environ $-66{,}6\ \mathrm{dB}$. En multipliant le gain linéaire par 5 N, on trouve :

$$5\times 10^{-66{,}6/20}\ \mathrm m\simeq2{,}3\ \mathrm{mm}.$$

Le seuil de 2 mm est donc dépassé dans le haut de la bande.

**4. Comparaison avec la simulation temporelle.** Sur la figure 18, on lit une période voisine de 1 s, correspondant à la borne basse de pulsation, et des extrema établis de $y$ voisins de $\pm1{,}96\ \mathrm{mm}$. La figure 17 donne, à cette pulsation et sous 5 N, une amplitude d’environ 1,6 mm. Les amplitudes sont du même ordre et respectent toutes deux la limite, avec une faible marge sur la figure 18. Le sujet précise que le gain d’anticipation simulé est proche de la valeur calculée.

L’étrier oscille autour de zéro sans dérive, avec une amplitude d’environ $54^\circ$ en régime établi. À une telle amplitude, $\cos\theta_2$ descend vers 0,59, ce qui fragilise l’hypothèse de petits angles de Q17. Le gain $K_p=500$ est inférieur à la borne de stabilité de Q22, et la voie d’anticipation ne déplace pas les pôles du retour dans le modèle de la figure 15.

**Conclusion.** L’anticipation améliore le maintien et permet de respecter l’exigence dans le bas de la bande cardiaque. Les courbes du sujet montrent un dépassement vers le haut de cette bande. L’amplitude de rotation de l’étrier invite en outre à vérifier les résultats avec un modèle qui conserve la dépendance du couple à l’angle.

## Bilan

Trois réflexes sont réutilisables dans d’autres sujets :

- **En mécanique**, préciser où est réduit le moment et dans quel référentiel le vecteur est dérivé. Le bras du cœur vaut $L-L_{G3}$ en Q8 mais $L$ en Q14 ; c’est le même effort.
- **En automatique**, nommer l’entrée, la sortie et les boucles fermées avant de calculer un transfert. La commande de vitesse, la dérive angulaire, la stabilité de position et le déplacement sous effort ont chacun leur transfert.
- **En validation**, traduire d’abord l’exigence en une grandeur mesurable : ici $2$ mm sous $5$ N deviennent $4\times10^{-4}\ \mathrm{m\,N^{-1}}$. Le retour de vitesse traite l’amortissement ; l’anticipation traite l’effort résiduel. Leur succès se juge dans la bande utile et ne dispense pas du contrôle de stabilité.
