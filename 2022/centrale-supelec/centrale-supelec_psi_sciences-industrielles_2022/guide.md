# Centrale-Supélec PSI — Sciences industrielles 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Comment un actionneur qui ne prend pas appui sur la table peut-il réduire le mouvement d’un stabilisateur cardiaque ? La toupie du GyroLock possède un moment cinétique important. En faisant tourner son axe, l’étrier modifie ce moment cinétique et fait apparaître un couple sur le stabilisateur. Il faut à la fois produire **le bon couple** et éviter que l’étrier s’écarte durablement de son orientation utile.

L’épreuve dure **4 heures**, calculatrice autorisée. Les 29 questions suivent trois étapes :

- **I, Q1 à Q4 :** passer d’un déplacement observé au choix d’un axe de rotation. Les outils sont les changements de base et les petits angles.
- **II, Q5 à Q20 :** calculer le couple, régler la boucle qui recentre l’étrier et construire le modèle mécanique. Le point délicat est de distinguer une dérivation dans un repère tournant d’une projection dans ce repère.
- **III, Q21 à Q29 :** déterminer ce que les retours de vitesse et de position peuvent obtenir seuls, puis compenser directement une perturbation estimée. Une borne de déplacement, une marge de phase et le gain d’un correcteur se lisent sur **trois diagrammes différents**.

Une répartition possible est de consacrer 30 minutes à la partie I, 1 h 50 à la partie II et 1 h 20 à la partie III, en conservant 20 minutes de relecture. Q4, Q13, Q15, Q19–Q20 et Q23 restent accessibles même si un calcul antérieur a bloqué. Pour les dernières questions, conserver la loi mécanique donnée en Q18 évite de dépendre d’une erreur de dynamique.

**Document disponible :** l’extrait conserve les modèles et les graduations, mais pas les traces de plusieurs figures. Les solutions indiquent où lire une valeur sur le sujet illustré ; lorsqu’un modèle numérique permet un contrôle indépendant, ce contrôle est fait sans le présenter comme une mesure.

## Partie I — Résultats expérimentaux et modélisation du mécanisme

On cherche d’abord la direction du mouvement à corriger. Le déplacement d’un point, l’axe de rotation responsable et la direction du moment correcteur ne sont pas, en général, une seule et même direction.

### I.A — Mesure du déplacement en bout de stabilisateur

### Q1
> [!INDICATION]
> Repérer sur chaque trace le point le plus haut et le point le plus bas. La limite du cahier des charges concerne-t-elle l’écart entre ces points ou leur position par rapport au zéro ?

#### Solution

La figure 4 concerne le **stabilisateur passif**. Il faudrait reporter pour chaque trace les deux ordonnées extrêmes :

| Trace | Grandeurs à relever | Test à effectuer |
|---|---|---|
| Dorso-ventrale | $u_d^{\min}$ et $u_d^{\max}$ | Les deux sont-elles entre $-2$ et $+2$ mm ? |
| Frontale | $u_f^{\min}$ et $u_f^{\max}$ | Le déplacement frontal reste-t-il dans la tolérance ? |

Un seul dépassement sur le mouvement permanent suffit à invalider le maintien passif. Dans le texte fourni, les chiffres en marge sont **les graduations de l’axe vertical** : on ne peut pas en faire les quatre valeurs demandées.

La suite du sujet retient le mouvement dorso-ventral comme dominant et lui associe une **stabilisation active**. On dispose d’un contrôle physique de ce choix, distinct de l’essai de la figure 4 : avec la compliance mécanique de Q19–Q20, un effort à 6,3 rad·s⁻¹ de 5 N produit à lui seul près de 4,8 mm en l’absence de commande. Le modèle passif ne garantit donc pas les 2 mm.

> [!PIEGE]
> Une oscillation entre $-1{,}5$ et $+1{,}5$ mm aurait une étendue de 3 mm, mais respecterait une exigence de $\pm2$ mm. Toujours identifier la grandeur à comparer au seuil.

### I.B — Formulation du modèle de la liaison entre la table d’opération et le stabilisateur

### Q2
> [!INDICATION]
> Écrire le déplacement comme la différence de deux rayons de longueur $L$. Seul le rayon dans la position courante demande un changement de base.

> [!INDICATION]
> Décomposer d’abord $\vec z_1$ dans la base intermédiaire, puis décomposer le vecteur intermédiaire qui n’appartient pas à la base fixe.

#### Solution

Notons $a=\theta_{1x}$ et $b=\theta_{1y}$. La seconde rotation s’effectue autour de $\vec y'_1$ : une petite rotation positive amène $\vec z'_1$ vers $\vec x_0$. La première rotation s’effectue autour de $\vec x_0$ : elle amène $\vec z_0$ vers $-\vec y_0$. On a donc :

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

Avec $L=300$ mm, un débattement de 1 mm représente $1/300$ rad, soit $3{,}33\times10^{-3}$ rad. Les deux étendues expérimentales ne sont pas lisibles. Si l’information frontale est exclusivement une norme, son étendue donne celle de l’angle en valeur absolue ; pour l’assimiler à $\Delta\theta_{1y}$, il faut que l’angle ne change pas de signe, ou disposer de la projection signée.

L’étude retient une étendue frontale faible devant l’étendue dorso-ventrale : on néglige **$\theta_{1y}$**, et non $\theta_{1x}$. Une fois la rotation autour de $\vec z_0$ également écartée, la liaison cinématique équivalente est un **pivot d’axe $(O_0,\vec x_0)$**.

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
> Si la courbe manque, le sujet fournit en III.A un modèle numérique plus précis du même entraînement. Son enveloppe transitoire permet un contrôle.

#### Solution

La demi-période de la fondamentale de l’essai vaut environ $0{,}333$ s. Le critère d’un ordre de grandeur impose donc un temps de réponse de l’ordre de **33 ms au plus**. Pour un plateau à $2\,000$ degrés par seconde, la bande à 5 % s’étend de $1\,900$ à $2\,100$ degrés par seconde. Le zoom de la figure 7 devrait permettre de dater l’entrée définitive dans cette bande ; la seule échelle de temps ne donne pas cette date.

On peut néanmoins vérifier le dimensionnement. Le second ordre de III.A a un gain unitaire, $\xi=0{,}7$ et $\omega_0=200$ rad·s⁻¹. Pour une entrée en échelon, la valeur absolue de l’écart au plateau, divisée par ce plateau, vérifie :

$$|e_{\mathrm{rel}}(t)|\le \frac{e^{-\xi\omega_0t}}{\sqrt{1-\xi^2}}.$$

Il suffit que le majorant soit passé sous 0,05. On trouve :

$$t_{5\%}\le\frac{-\ln(0{,}05\sqrt{1-\xi^2})}{\xi\omega_0}\simeq 0{,}0238\ \mathrm{s}.$$

Même cette borne conservative est inférieure à 33 ms. Le plateau de vitesse est égal à la consigne dans le modèle ; par ailleurs les pulsations cardiaques sont petites devant $200$ rad·s⁻¹. On peut donc retenir **$K_2=H_2(0)=1$** pour l’étude lente.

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
3. **Théorème :** égaler le moment extérieur en $O_0$ à la somme des moments dynamiques en ce même point.
4. **Projection :** prendre la composante sur l’axe fixe $\vec x_0$. Elle élimine les moments transversaux de liaison. La force de liaison en $O_0$ n’a aucun moment en ce point.

La projection du moment de liaison est $-k\theta_1-f\dot\theta_1$. Pour le cœur, le bras est ici **$L$**, puisque l’on réduit en $O_0$. L’équation scalaire à compléter est :

$$\sum_{i=1}^3\vec\delta(O_0,i/0)\cdot\vec x_0=-k\theta_1-f\dot\theta_1-Lf_c.$$

> [!PIEGE]
> Ne pas ajouter à ce bilan un couple moteur extérieur $c_x$. L’effet gyroscopique se trouve déjà dans le moment dynamique de la toupie ; c’est le changement de membre qui le fera apparaître comme couple de commande.

### Q15
> [!INDICATION]
> Le stabilisateur seul est en rotation autour d’un axe fixe. Quel moment d’inertie faut-il utiliser pour cet axe, sachant que la matrice est donnée au centre de masse ?

#### Solution

L’axe parallèle à $\vec x_0$ passant par $G_1$ a pour moment d’inertie $A_1$. Les deux axes parallèles sont séparés de $L_{G1}$, car $\overrightarrow{O_0G_1}$ est porté par $\vec z_1$. Avec Huygens, le moment d’inertie autour du pivot devient $A_1+m_1L_{G1}^2$.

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
| Amortissement $\xi_1$ | $f/(2\sqrt{kJ_x})$ | $0{,}0308$ |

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

Sur le diagramme complet, on procède ainsi :

1. repérer la pulsation de passage critique à $-180^\circ$ sur la courbe de phase ;
2. reporter cette pulsation sur le diagramme de module et y lire $g_\pi$, en dB ;
3. calculer le facteur qui amène ce niveau à 0 dB.

On obtient la borne :

$$\boxed{K_{p,\mathrm{crit}}=10^{-g_\pi/20}}$$

En cas de plusieurs passages critiques, on retient la première perte de stabilité lorsque le gain augmente depuis la plage stable. La marge exigée étant **strictement** positive, on doit rester en dessous de la borne, non se régler dessus.

Les traces ont disparu de l’extrait. On ne peut pas choisir l’une des graduations comme valeur de $g_\pi$. Reconstituer le diagramme demanderait notamment $K_3$ en valeur numérique et l’emploi du **modèle complet** de $H_2$ indiqué pour cette figure.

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

Graphiquement, on se place à l’ordonnée limite, on rencontre la courbe, puis on redescend vers l’axe des $K_p$ pour lire l’entrée dans la plage admissible. Pour qu’un réglage satisfasse également la stabilité, **cette entrée doit se situer avant $K_{p,\mathrm{crit}}$**. L’égalité de gain avec la limite de déplacement est acceptable ; l’égalité avec la limite de stabilité ne l’est pas.

Les graduations horizontales de la figure 13 indiquent les gains explorés, pas celui où a lieu l’intersection. Sans les tracés des figures 12–13, la comparaison numérique est indécidable.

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

La pulsation propre de l’étrier est de 2,45 rad·s⁻¹ ; la rupture de l’estimateur se trouve à $1/\tau=200$ rad·s⁻¹. La bande $[6{,}3\,;23]$ rad·s⁻¹ se situe entre les deux. On s’attend à la partie intermédiaire du diagramme de Bode, mais la première borne n’est pas extrêmement éloignée de $\omega_m$ : il est utile de chiffrer l’erreur d’approximation.

Posons $a_m=2\xi_m\omega_m$ et $b_m=\omega_m^2$. Le rapport du correcteur exact à son plateau théorique vaut :

$$R(\omega)=\frac{C_a(j\omega)}{L/K_3}=(1+j\tau\omega)(1-b_m/\omega^2-ja_m/\omega).$$

On peut donc calculer le module en multipliant $\sqrt{1+\tau^2\omega^2}$ par $\sqrt{(1-b_m/\omega^2)^2+(a_m/\omega)^2}$. Sur la bande, ces facteurs donnent un module croissant, de 0,897 environ à 0,998. La phase passe de $-17^\circ$ environ à $+2^\circ$ environ. La variation de module est inférieure à 1 dB ; le déphasage résiduel explique qu’on n’obtiendra pas un rejet parfait.

Le choix proportionnel est par conséquent :

$$\boxed{K_a\simeq\frac{L}{K_3}=\frac{0{,}30}{K_3}}$$

En pratique, la lecture demandée consiste à relever le niveau $g_{\mathrm{pl}}$ en dB sur la figure 16 et à le convertir par $K_a\simeq10^{g_{\mathrm{pl}}/20}$, dans les unités de la commande par unité de force, ici $\mathrm{rad\,s^{-1}\,N^{-1}}$. La trace est absente et $B_3\omega_3$ n’est pas chiffré ailleurs. **La forme et la précision de l’approximation sont donc calculables, mais pas la valeur absolue du plateau.**

### Q29
> [!INDICATION]
> Construire une grille de comparaison : pour chaque configuration, repérer le pic mécanique, puis examiner uniquement la bande cardiaque au regard de la limite en décibels.

> [!INDICATION]
> À gains de retour inchangés, distinguer une modification des pôles de boucle d’une diminution de l’effort résiduel. Pour relier les deux figures, convertir le gain en amplitude sous 5 N.

#### Solution

**1. Ce que prédit la mécanique seule.** Il faut partir du transfert en perturbation, non de la boucle ouverte de Q21. En l’absence de commande, le moment cardiaque traverse la mécanique sans compensation :

$$G_{\mathrm{passif}}(p)=-\frac{L^2}{J_xp^2+fp+k}.$$

L’amortissement vaut $0{,}0308$ : un pic marqué au voisinage de 91 rad·s⁻¹ est attendu. Sur la bande cardiaque, la valeur du module monte d’environ $9{,}5\times10^{-4}$ à $1{,}01\times10^{-3}\ \mathrm{m\,N^{-1}}$. Sous 5 N, cela signifie **environ 4,8 à 5,1 mm d’amplitude**, alors que la tolérance n’est que de 2 mm. Être en dessous de la résonance ne suffit donc pas.

**2. Ce que changent les retours.** Pour $H_m\simeq1$, la boucle sans anticipation se lit comme un modèle mécanique de raideur $k+LK_3K_p$ et de coefficient visqueux $f+LK_3K_v$. L’estimation du coefficient d’amortissement correspondant serait :

$$\xi_{\mathrm{eff}}\simeq\frac{f+LK_3K_v}{2\sqrt{J_x(k+LK_3K_p)}}.$$

Le retour de vitesse permet ainsi d’amortir le mode mécanique. Avec l’actionneur complet, le système a plusieurs modes : on ne peut pas lui attribuer sans précaution un unique amortissement de second ordre. De plus, à $K_p,K_v$ inchangés, l’anticipation de la figure 15 ne change pas les pôles de la **boucle de retour**. L’estimateur apporte sa propre dynamique dans la voie d’anticipation. Un pic plus bas du transfert en perturbation n’implique donc pas, à lui seul, des pôles de boucle mieux amortis.

**3. Contrôle de l’atténuation dans le modèle nominal.** Notons $G_s$ le transfert sans anticipation et $G_a$ le transfert avec anticipation. Pour $K_a=L/K_3$, Q25 et Q28 donnent :

$$\frac{G_a(j\omega)}{G_s(j\omega)}=1-\frac{1}{R(\omega)}.$$

Cette relation permet de vérifier l’intérêt du plateau sans connaître la valeur absolue de $K_3$. En effet :

$$\begin{aligned}
\Re R&=1-b_m/\omega^2+\tau a_m,\\
\Im R&=\tau\omega-(a_m+\tau b_m)/\omega.
\end{aligned}$$

Sur la bande, ces expressions donnent $|\Re R-1|<0{,}143$ et $|\Im R|<0{,}262$, donc $|R-1|<0{,}30$. Avec $|R|>0{,}896$, le facteur résiduel $|1-1/R|$ est **inférieur à 0,34**.

Peut-on en déduire un déplacement absolu ? Oui, pour le réglage nominal du modèle de III.C. Sans anticipation, on a :

$$G_s(j\omega)=\frac{-L^2}{D(j\omega)+LK_3(K_p+j\omega K_v)H_m(j\omega)}.$$

Pour $K_p=500$ et $K_v=15$, la partie réelle du produit $(K_p+j\omega K_v)H_m(j\omega)$ a le signe de $K_p(1-b_m/\omega^2)-K_va_m$, positif dès la borne basse et sur toute la bande. Ainsi, pour $K_3>0$, la partie réelle du dénominateur de $G_s$ est au moins $k-J_x\omega^2$. En prenant sa plus petite valeur sur la bande :

$$|G_s(j\omega)|\le \frac{L^2}{k-J_x\,23^2}<1{,}02\times10^{-3}\ \mathrm{m\,N^{-1}}.$$

Après anticipation, on multiplie cette borne par 0,34 ; pour passer au déplacement, on multiplie encore par 5 N. **L’amplitude obtenue est inférieure à 1,8 mm** pour chacun des sinus spécifiés, en fonctionnement nominal stable. Il s’agit d’une borne par le calcul, pas d’une lecture de la figure 18. Un gain seulement « proche » du gain nominal doit être vérifié avec sa valeur effective.

**4. Comment confronter les figures 17 et 18.** Pour un gain fréquentiel $g$ exprimé en dB relativement à $1\ \mathrm{m\,N^{-1}}$, un sinus de 5 N donne une amplitude $5\times10^{g/20}$ en mètres. La courbe avec anticipation doit donc rester sous **$-68$ dB** sur la bande pour garantir l’exigence. Sur le chronogramme, on contrôle les maxima et minima de $y$ **après le transitoire**. Enfin $\theta_2$ peut osciller, mais ne doit pas s’éloigner progressivement de sa référence. Il faut aussi vérifier la taille de ses excursions : *absence de dérive* et *validité des petits angles* sont deux propriétés différentes.

Les traces des figures 17–18 ne sont pas lisibles dans l’extrait : les pics simulés, l’angle maximal et les extrema temporels ne peuvent pas être chiffrés. **Le modèle établit l’intérêt de la compensation et prévoit le respect du déplacement admissible pour le réglage nominal dans la bande spécifiée.** Une validation du réglage effectivement simulé demanderait encore sa marge positive et ses excursions effectives. Une simulation sinusoïdale ne constitue pas une validation clinique pour des battements quelconques.

## Bilan

Trois réflexes sont réutilisables dans d’autres sujets :

- **En mécanique**, préciser où est réduit le moment et dans quel référentiel le vecteur est dérivé. Le bras du cœur vaut $L-L_{G3}$ en Q8 mais $L$ en Q14 ; c’est le même effort.
- **En automatique**, nommer l’entrée, la sortie et les boucles fermées avant de calculer un transfert. La commande de vitesse, la dérive angulaire, la stabilité de position et le déplacement sous effort ont chacun leur transfert.
- **En validation**, traduire d’abord l’exigence en une grandeur mesurable : ici $2$ mm sous $5$ N deviennent $4\times10^{-4}\ \mathrm{m\,N^{-1}}$. Le retour de vitesse traite l’amortissement ; l’anticipation traite l’effort résiduel. Leur succès se juge dans la bande utile et ne dispense pas du contrôle de stabilité.
