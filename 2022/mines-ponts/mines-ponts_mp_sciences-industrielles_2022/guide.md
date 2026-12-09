# Mines-Ponts MP — Sciences industrielles 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Comment produire un couple autour de l'axe longitudinal d'un bateau alors que les vérins agissent autour d'un axe transversal ? C'est la question mécanique de cette épreuve. La question d'automatique est différente : une fois le couple disponible, comment le commander pour réduire le roulis à la fréquence des vagues ?

La partie 1 décrit le stabilisateur. La partie 2 étudie ses modes de fonctionnement (Q1). La partie 3 part de l'architecture de la boucle, établit les équations du gyroscope et des vérins, puis relie le courant de commande au roulis (Q2–Q15). La partie 4 règle le correcteur et étudie le rejet du couple perturbateur (Q16–Q19).

**Notions à mobiliser :** diagramme d'états, rotations successives, moment cinétique et moment dynamique, fermeture géométrique plane, équilibre d'un système à deux forces, schéma-blocs à deux entrées, identification indicielle et diagrammes de Bode. Les points délicats sont la dérivation dans une base mobile en Q6 et les signes des deux voies en Q14. Un blocage en dynamique n'interdit pas de poursuivre : les équations linéaires sont fournies pour la suite.

**Organisation possible des 3 h, sans calculatrice :** 20 min pour la lecture et Q1–Q2, 65 min pour Q3–Q12, 40 min pour Q13–Q15, 45 min pour la dernière partie et 10 min de vérification. Q4, Q8, Q10 et Q16 se traitent chacune avec un résultat de cours bien choisi. Dans la source transmise ici, le document-réponse et plusieurs courbes manquent ; on indique les constructions à effectuer sans leur attribuer des lectures fictives.

## 2. Gestion du système

Le pupitre affiche à la fois un état mécanique et un choix de représentation. Passer de la courbe au cadran n'est pas une commande de stabilisation.

### Q1
> [!INDICATION]
> Suivre séparément le mode d'affichage, la commande de rotation et la commande de stabilisation. À chaque événement, partir de l'état juste avant l'appui.

> [!INDICATION]
> Vérifier que le bouton existe à l'écran et que la transition correspondante est autorisée avant de changer une couleur.

#### Solution

Sur le chronogramme, il faut d'abord placer les événements dans l'ordre, y compris les événements de vitesse, qui ne sont pas des appuis. Pour chaque colonne, on conserve les informations de la colonne précédente que la transition ne modifie pas.

- L'action **« Initialiser écran »** fait disparaître la barre temporelle et le bouton STAB. Pour ce dernier, la réponse est alors **caché**, pas gris.
- AFF commute les deux représentations de l'angle mesuré : cadran et courbe. Un appui accepté fait aussi permuter les couleurs gris et bleu du bouton.
- ONOFF commande le lancement ou l'arrêt de la rotation. Un démarrage n'implique pas que le volant ait déjà atteint la vitesse nécessaire. La barre de progression renseigne sur cette attente.
- STAB sert à commander ou arrêter la stabilisation ; la vitesse doit être suffisante pour stabiliser. Un appui accepté change la couleur du bouton. Une demande d'appui sur un bouton absent est à entourer comme impossible et ne modifie pas l'affichage.

L'annexe 1 donne les **fonctions** des boutons, pas la **suite des événements** du document-réponse. Sans cette suite et sans les gardes lisibles de l'annexe 3, aucune affectation précise de l'affichage et des couleurs à S1, …, S7 n'est justifiée.

> [!PIEGE]
> « Non activé », « caché » et « impossible à actionner dans l'état courant » ne sont pas trois façons de dire la même chose. En particulier, un appui impossible ne fait pas alterner les couleurs.

## 3. Modélisation du système de contrôle

**3.1. Architecture du système**

On suit d'abord une information, l'écart de roulis, puis des grandeurs physiques : courant, débit, mouvement des tiges, rotation de Cardan et couple exercé sur le bateau.

### Q2
> [!INDICATION]
> Pour nommer un bloc, chercher dans le texte quelle pièce transforme sa grandeur d'entrée en sa grandeur de sortie. Fermer ensuite la boucle avec le capteur qui mesure effectivement le roulis.

#### Solution

| Élément à placer | Transformation |
|---|---|
| Comparateur | Compare $\alpha_c$ à la mesure $\alpha_{\rm mes}$ et forme $\varepsilon=\alpha_c-\alpha_{\rm mes}$. |
| Contrôleur électronique | Calcule le courant de commande $i$ à partir de l'écart. |
| Servo-distributeur | Module le débit $q$ d'alimentation en fonction du courant. |
| Vérins $a,b$ | Convertissent l'action du fluide en efforts et en translations des tiges. |
| Structure articulée | Transmet ces efforts à l'enceinte sous forme d'un moment autour de l'axe de Cardan et relie les translations à la rotation. |
| Gyroscope | Le mouvement de Cardan du volant en rotation produit un couple suivant l'axe de roulis. |
| Bateau | Répond au couple gyroscopique et au couple perturbateur de la mer par un mouvement de roulis. |
| Centrale inertielle | Mesure l'angle de roulis et fournit l'information de retour. |

La chaîne qui permet de **régler** le roulis est hydraulique. Le moteur électrique du volant sert à **entretenir** la rotation propre : il ne reçoit pas le courant $i$ destiné au servo-distributeur.

**3.2. Modélisation de la chaîne d'énergie — Stabilisateur gyroscopique et bateau**

### Q3
> [!INDICATION]
> Pour chacune des trois rotations, repérer le vecteur qui ne tourne pas. Dessiner ensuite dans le plan perpendiculaire les deux bases qui font l'angle indiqué.

> [!INDICATION]
> Composer les vitesses angulaires avant de les projeter. Pour la projection finale, c'est l'ancien vecteur longitudinal qu'il faut exprimer dans la nouvelle base.

#### Solution

Notons $\theta$ l'angle de rotation propre, avec $\dot\theta=\omega_m$. Les données à reporter sur les trois figures de changement de base sont :

| Passage | Vecteur fixe | Directions tournées, exprimées dans l'ancienne base |
|---|---|---|
| $0\to1$, angle $\alpha$ | $\vec x_1=\vec x_0$ | $\vec y_1=\cos\alpha\,\vec y_0+\sin\alpha\,\vec z_0$ ; $\vec z_1=-\sin\alpha\,\vec y_0+\cos\alpha\,\vec z_0$ |
| $1\to2$, angle $\beta$ | $\vec y_2=\vec y_1$ | $\vec z_2=\cos\beta\,\vec z_1+\sin\beta\,\vec x_1$ ; $\vec x_2=\cos\beta\,\vec x_1-\sin\beta\,\vec z_1$ |
| $2\to3$, angle $\theta$ | $\vec z_3=\vec z_2$ | $\vec x_3=\cos\theta\,\vec x_2+\sin\theta\,\vec y_2$ ; $\vec y_3=-\sin\theta\,\vec x_2+\cos\theta\,\vec y_2$ |

La composition vectorielle ne nécessite pas que les trois rotations aient le même axe :

$$\vec\Omega_{3/0}=\dot\alpha\,\vec x_1+\dot\beta\,\vec y_1+\omega_m\,\vec z_2.$$

Seul le premier vecteur demande un changement de direction dans l'écriture. L'inversion du passage $1\to2$ donne $\vec x_1=\cos\beta\,\vec x_2+\sin\beta\,\vec z_2$. Finalement,

$$\boxed{\vec\Omega_{3/0}=\dot\alpha\cos\beta\,\vec x_2+\dot\beta\,\vec y_2+(\omega_m+\dot\alpha\sin\beta)\vec z_2}.$$

> [!METHODE]
> Pour retrouver un signe sans mémoriser une matrice, considérer une petite rotation positive : autour de $\vec y_1$, le vecteur $\vec z_1$ tourne vers $\vec x_1$, tandis que $\vec x_1$ tourne vers $-\vec z_1$.

### Q4
> [!INDICATION]
> Chercher non seulement un axe principal du volant, mais aussi ce qui permet d'échanger deux diamètres perpendiculaires sans changer la répartition de masse.

#### Solution

La géométrie de révolution et la répartition de masse correspondante rendent équivalentes toutes les directions passant par $O$ et perpendiculaires à $\vec z_2$. Les plans méridiens sont des plans de symétrie : les produits d'inertie sont nuls dans une base constituée de deux diamètres orthogonaux et de l'axe. En outre, une rotation d'un quart de tour échange les diamètres, donc leurs moments d'inertie sont égaux.

$$[I(O,3)]_2=\begin{pmatrix}A_3&0&0\\0&A_3&0\\0&0&C_3\end{pmatrix}.$$

Il n'est pas nécessaire de faire tourner cette matrice de l'angle $\theta$ : elle est la même dans les bases 2 et 3. En revanche, **rien n'impose $C_3=A_3$**.

### Q5
> [!INDICATION]
> Tracer d'abord la chaîne des trois pivots. Ajouter ensuite les interactions qui subsisteraient dans un bilan même après avoir écrit toutes les réactions de pivot.

#### Solution

| Solides reliés | Liaison | Action supplémentaire entre ces solides |
|---|---|---|
| Terre 0 – bateau 1 | Pivot de modélisation $(O,\vec x_0)$ | Attraction terrestre sur 1 |
| Bateau 1 – enceinte 2 | Pivot $(O,\vec y_1)$ | Modulateur hydraulique : $\vec R_h$ et $C_h\vec y_1$ en $O$ sur 2 |
| Enceinte 2 – volant 3 | Pivot $(O,\vec z_2)$ | Moteur : couple $C_{\rm mot}\vec z_2$ sur 3 |

Il faut compléter ce tracé par l'attraction terrestre sur 3 et par l'action de l'eau sur 1. Les poids sont $-M_1g\vec z_0$ en $G_1$ et $-M_3g\vec z_0$ en $O$ ; le poids de l'enceinte est négligé. L'action de l'eau se représente en $O$ par $\vec R_{\rm eau}$ et $C_{\rm eau}\vec x_0$. Pour le modulateur et le moteur, le solide porteur reçoit le torseur opposé à celui indiqué dans le tableau.

> [!METHODE]
> Dans un pivot parfait, c'est le **couple de liaison** projeté sur l'axe libre qui est nul. Un actionneur monté en parallèle du pivot peut précisément fournir un couple sur cet axe.

### Q6
> [!INDICATION]
> Choisir un ensemble qui rend le moteur intérieur. Pour éliminer les inconnues de guidage, utiliser le moment au centre du pivot suivant l'axe libre.

> [!INDICATION]
> La composante du moment cinétique suivant l'axe de Cardan est simple. Mais cet axe tourne par rapport à la Terre : en dérivant un produit scalaire, tenir compte de la dérivée du vecteur de projection.

#### Solution

**Isolement.** On prend l'ensemble enceinte–volant $\{2,3\}$. La liaison 2–3 et le moteur ne figurent plus dans le bilan extérieur. Le pivot 1–2 ne transmet pas de moment autour de $\vec y_1$, le poids de 3 s'applique en $O$, et les caractéristiques de masse de 2 sont négligées. La projection sur $\vec y_1$ du moment extérieur en $O$ est donc $C_h$. Le théorème du moment dynamique s'applique en $O$ sans terme de déplacement du point, puisque $O$ est fixe dans 0.

**Moment cinétique.** Seul le volant intervient. La multiplication de la matrice de Q4 par le vecteur de Q3 donne

$$\vec\sigma_O=A_3\dot\alpha\cos\beta\,\vec x_2+A_3\dot\beta\,\vec y_1+C_3(\omega_m+\dot\alpha\sin\beta)\vec z_2.$$

**Dérivation.** D'une part, $\vec\sigma_O\cdot\vec y_1=A_3\dot\beta$. D'autre part, l'axe de Cardan est entraîné par le roulis : sa dérivée dans 0 vaut $\dot\alpha\,\vec z_1$. Il en résulte

$$\begin{aligned}
C_h&=\left(\frac{\mathrm d\vec\sigma_O}{\mathrm dt}\right)_0\cdot\vec y_1\\
&=\frac{\mathrm d}{\mathrm dt}(\vec\sigma_O\cdot\vec y_1)-\dot\alpha\,\vec\sigma_O\cdot\vec z_1.
\end{aligned}$$

Pour le dernier produit scalaire, utiliser $\vec z_1=-\sin\beta\,\vec x_2+\cos\beta\,\vec z_2$. On trouve

$$\vec\sigma_O\cdot\vec z_1=C_3\omega_m\cos\beta+(C_3-A_3)\dot\alpha\sin\beta\cos\beta.$$

D'où l'équation exacte du modèle :

$$\boxed{A_3\ddot\beta=C_h+C_3\omega_m\dot\alpha\cos\beta+(C_3-A_3)\dot\alpha^2\sin\beta\cos\beta}.$$

> [!PIEGE]
> Écrire seulement $C_h=A_3\ddot\beta$ reviendrait à prendre la dérivée **après** projection comme si l'axe de projection était fixe dans 0. On perdrait ainsi l'effet gyroscopique que l'on cherche à modéliser.

### Q7
> [!INDICATION]
> Distinguer la grande vitesse permanente de la petite vitesse de roulis. Un produit par une constante de fonctionnement n'est pas un produit de deux perturbations.

#### Solution

On se place au voisinage de $\alpha=\beta=0$, avec une petite vitesse de roulis. Dans le terme $C_3\omega_m\dot\alpha\cos\beta$, on remplace $\cos\beta$ par 1 : la partie restante est linéaire en $\dot\alpha$. Le terme proportionnel à $\dot\alpha^2\sin\beta\cos\beta$ n'a pas de partie linéaire. Cela est cohérent avec l'hypothèse $\omega_m\gg|\dot\alpha|$.

En notant $h=C_3\omega_m$, il reste

$$\boxed{I_g\ddot\beta=C_h+h\dot\alpha},\qquad \boxed{I_g=A_3}.$$

L'inertie qui s'oppose à l'accélération de Cardan est **transverse** ; celle qui intervient dans le moment cinétique de rotation propre est **axiale**. Cela explique la présence de deux moments d'inertie distincts dans une même équation.

### Q8
> [!INDICATION]
> Avec le couple hydraulique nul, intégrer l'équation de Cardan une seule fois. C'est la vitesse de Cardan, non la position, qu'il faut éliminer dans l'équation de roulis.

#### Solution

Pour calculer une fonction de transfert, les conditions initiales sont nulles. L'intégration de $I_g\ddot\beta=h\dot\alpha$ donne alors $I_g\dot\beta=h\alpha$ sans constante additionnelle. L'équation de roulis devient

$$I_b\ddot\alpha+f_b\dot\alpha+k_b\alpha=C_{\rm mer}-\frac{h^2}{I_g}\alpha.$$

Le terme gyroscopique se retrouve **avec un signe positif à gauche**, comme une raideur de rappel additionnelle et non comme un frottement. En posant $H=\alpha(p)/C_{\rm mer}(p)$, on obtient

$$\boxed{H(p)=\frac{1}{K+A p+B p^2}}$$

avec

$$\begin{aligned}
K&=k_b+\frac{(C_3\omega_m)^2}{I_g},\\
A&=f_b,\\
B&=I_b.
\end{aligned}$$

Les inerties sont positives ; le rappel et le frottement sont positifs. Pour un polynôme de degré deux, cela suffit : si les pôles sont réels, leur produit est positif et leur somme négative ; s'ils sont conjugués, leur partie réelle est négative. **Le transfert de la mer vers le roulis est stable.**

> [!PIEGE]
> La réponse porte sur le transfert choisi. Elle n'établit pas que le Cardan, laissé libre, revient toujours à une position absolue déterminée.

**Modélisation de la structure articulée**

### Q9
> [!INDICATION]
> Aller du pied fixe $B$ à l'attache mobile $A$ en passant par $O$. Projeter dans la base du bateau : le point $B$ y a des coordonnées constantes.

> [!INDICATION]
> Deux composantes suffisent pour retrouver à la fois la longueur et la direction du vérin. Vérifier le signe de la composante verticale de son vecteur directeur.

#### Solution

Écrivons $\overrightarrow{OB}=-e\vec x_1+d\vec z_1$, ce qui définit les notations de cote $e,d$, et $\overrightarrow{OA}=L\vec z_2$. Le vecteur recherché est $\overrightarrow{BA}=\overrightarrow{OA}-\overrightarrow{OB}$. Dans la base 1 :

$$\overrightarrow{BA}=(e+L\sin\beta)\vec x_1+(L\cos\beta-d)\vec z_1.$$

Le même vecteur s'écrit $\lambda_a\vec x_{3a}$. Une rotation positive autour de $\vec y_1$ portant $\vec x_1$ vers $-\vec z_1$, les deux projections donnent

$$\begin{aligned}
\lambda_a\cos\theta_a&=e+L\sin\beta,\\
\lambda_a\sin\theta_a&=d-L\cos\beta.
\end{aligned}$$

En élevant au carré et en ajoutant, on élimine l'angle :

$$\boxed{\lambda_a=\sqrt{(e+L\sin\beta)^2+(d-L\cos\beta)^2}}.$$

En prenant le rapport, on élimine au contraire la longueur :

$$\boxed{\tan\theta_a=\frac{d-L\cos\beta}{e+L\sin\beta}}.$$

L'équation de tangente s'utilise sur la branche qui oriente le vérin de $B$ vers $A$. Sans choix préalable de quadrant, la même réponse s'écrit $\theta_a=\operatorname{atan2}(d-L\cos\beta,e+L\sin\beta)$.

### Q10
> [!INDICATION]
> Isoler plus que la tige : choisir le système pour que les efforts qu'échangent le corps, la tige et l'huile n'aient pas à être calculés.

#### Solution

On isole **l'ensemble du vérin $a$ avec le fluide qu'il contient**. Dans le modèle de masse et d'inertie négligeables du vérin, les actions extérieures à retenir sont :

1. le glisseur de 1 sur le corps, appliqué en $B$, de résultante $\vec R_B$ ;
2. le glisseur de 2 sur la tige, appliqué en $A$, de résultante $-\vec F_a$ puisque $\vec F_a$ a été défini pour l'action de la tige sur 2.

Le théorème de la résultante donne $\vec R_B=\vec F_a$. Le théorème du moment en $B$ élimine l'action du bâti et conduit à $\overrightarrow{BA}\times(-\vec F_a)=\vec 0$. Une force non nulle doit donc être portée par $(BA)$. Le raisonnement pour le vérin $b$ s'obtient avec la liaison au bâti en $D$ et celle à l'enceinte en $C$ :

$$\boxed{\vec F_a=F_a\vec x_{3a}},\qquad \boxed{\vec F_b=F_b\vec x_{3b}}.$$

> [!METHODE]
> La propriété « deux forces opposées de même droite d'action » provient de **deux** équations : la résultante impose l'opposition et le moment impose la droite commune. Elle ne suppose pas que les deux vérins exercent entre eux des forces égales.

### Q11
> [!INDICATION]
> Réduire chaque glisseur au même point $O$. Les deux points mobiles ont des vecteurs position opposés ; rien de tel n'est imposé aux deux scalaires de force.

#### Solution

Le couple utile est la composante du moment sur l'axe de Cardan. Pour le vérin $a$, le bras est $\overrightarrow{OA}=L\vec z_2$. Seule la composante de $\vec F_a$ perpendiculaire à ce bras contribue ; celle suivant $\vec x_2$ vaut $F_a\cos(\theta_a-\beta)$. Comme $\vec z_2\times\vec x_2=\vec y_1$, le moment projeté est positif pour une force positive suivant $\vec x_2$.

Pour le vérin $b$, le bras est $\overrightarrow{OC}=-L\vec z_2$, ce qui change le signe du moment. Par addition :

$$\boxed{C_h=L F_a\cos(\beta-\theta_a)-L F_b\cos(\beta-\theta_b)}.$$

Contrôle : si les deux forces sont identiques et parallèles, appliquées en deux points symétriques par rapport à $O$, leur moment total en $O$ doit s'annuler. La différence trouvée le vérifie.

### Q12
> [!INDICATION]
> Examiner l'excursion verticale de la courbe d'inclinaison, pas seulement l'intervalle horizontal de variation de $\beta$. Passer du vérin $a$ au vérin $b$ en utilisant la symétrie du montage.

#### Solution

Avec $\overrightarrow{OD}=-e\vec x_1-d\vec z_1$ et $\overrightarrow{OC}=-L\vec z_2$, la même fermeture qu'en Q9 donne, pour le vérin $b$,

$$\tan\theta_b=\frac{L\cos\beta-d}{e-L\sin\beta}.$$

Sur les branches correspondant aux deux vérins orientés du bâti vers l'enceinte, cela donne $\theta_b(\beta)=-\theta_a(-\beta)$. Sur un intervalle symétrique de $\beta$, la valeur maximale de l'inclinaison en valeur absolue est donc la même pour les deux vérins. Une seule courbe suffit.

L'hypothèse simplificatrice à tester est que les tiges restent presque parallèles à $\vec x_1$ : en Q9, cela revient à avoir une composante verticale de $\overrightarrow{BA}$ petite devant sa composante longitudinale. On prend alors $\cos(\beta-\theta_a)\simeq\cos\beta$, de même pour $b$, d'où

$$\boxed{C_h\simeq L\cos\beta\,(F_a-F_b)}.$$

Au voisinage de la position centrale seulement, on peut retenir le bras de levier constant et écrire $C_h\simeq L(F_a-F_b)$. La figure 9 n'est pas graduée dans l'extraction fournie : on ne peut annoncer une borne mesurée sur $\lvert\theta_a\rvert$.

> [!PIEGE]
> Négliger l'inclinaison des **vérins** n'est pas négliger l'angle du **Cardan**. À $45^\circ$, le facteur $\cos\beta$ vaut $1/\sqrt 2$, pas 1.

### Q13
> [!INDICATION]
> Pour chaque équation, choisir quelle grandeur sera la sortie du bloc : couple hydraulique, vitesse de Cardan ou vitesse de roulis. Isoler cette grandeur après passage dans le domaine de Laplace.

> [!INDICATION]
> Dans le débit fourni, distinguer le débit qui fait bouger les tiges et celui qui comprime l'huile. Le couple hydraulique ne dépend pas du débit total seul.

#### Solution

Les conditions initiales sont nulles ; les transformées des deux vitesses sont donc $\Omega_\alpha=p\alpha$ et $\Omega_\beta=p\beta$. Introduisons les notations

$$\begin{aligned}
h&=C_3\omega_m,\\
D_b(p)&=I_b p^2+f_b p+k_b,\\
\chi&=\frac{V_0}{2B_{\rm huile}SL}.
\end{aligned}$$

Ici $B_{\rm huile}$ est le $B$ de l'équation hydraulique (3). Cette équation dit que le débit disponible pour modifier le couple vaut $Q-SL\Omega_\beta$. L'équation de Cardan donne une vitesse à partir de la **somme** des deux couples. L'équation de roulis donne un angle à partir de leur **différence**. Les trois écritures utiles sont donc

$$\begin{aligned}
C_h&=\frac{Q-SL\Omega_\beta}{\chi p},\\
\Omega_\beta&=\frac{C_h+h\Omega_\alpha}{I_g p},\\
\Omega_\alpha&=\frac{p}{D_b(p)}(C_{\rm mer}-h\Omega_\beta).
\end{aligned}$$

Voici un schéma équivalent décrit par ses blocs ; ses indices sont **locaux**, car les emplacements numérotés du document-réponse ne sont pas disponibles.

| Repère | Fonction des ports | Transfert |
|---|---|---|
| $H_1$ | Débit de compression vers couple $C_h$ | $1/(\chi p)$ |
| $H_2$ | Couple total de Cardan vers $\Omega_\beta$ | $1/(I_g p)$ |
| $H_3$ | $\Omega_\beta$ vers couple à soustraire de $C_{\rm mer}$ | $h$ |
| $H_4$ | Couple net de roulis vers $\Omega_\alpha$ | $p/D_b(p)$ |
| $H_5$ | Vitesse de roulis vers angle $\alpha$ | $1/p$ |
| $H_6$ | $\Omega_\beta$ vers débit à soustraire de $Q$ | $SL$ |
| $H_7$ | $\Omega_\alpha$ vers couple à ajouter à $C_h$ | $h$ |

Il faut faire précéder le premier sommateur par $Q=K_{sv}I$. Si un schéma regroupe les deux blocs qui vont du couple net de roulis à l'angle, leur produit est $1/D_b(p)$ : c'est bien la même équation, avec une sortie **position** au lieu d'une sortie **vitesse** intermédiaire.

### Q14
> [!INDICATION]
> Éliminer d'abord le couple hydraulique entre ses deux blocs voisins. Conserver séparées les deux entrées externes : ni le débit ni le couple de mer ne doit être annulé définitivement.

> [!INDICATION]
> Dans la forme finale, le coefficient du couple de mer n'est pas le bloc de perturbation seul : ce signal traverse encore le bloc placé après le sommateur.

#### Solution

Utilisons strictement les fonctions du tableau de Q13, sans les remplacer par des constantes physiques. Les deux premières relations de blocs sont

$$\begin{aligned}
C_h&=H_1(Q-H_6\Omega_\beta),\\
\Omega_\beta&=H_2(C_h+H_7\Omega_\alpha).
\end{aligned}$$

En éliminant $C_h$ et en posant $D=1+H_1H_2H_6$, on obtient

$$D\Omega_\beta=H_1H_2 Q+H_2H_7\Omega_\alpha.$$

Injectons ce résultat dans $\Omega_\alpha=H_4(C_{\rm mer}-H_3\Omega_\beta)$. Après regroupement du terme en $\Omega_\alpha$ à gauche, il vient

$$(D+H_2H_3H_4H_7)\Omega_\alpha=H_4D C_{\rm mer}-H_1H_2H_3H_4 Q.$$

La sortie angulaire est $\alpha=H_5\Omega_\alpha$. Dans la forme demandée $\alpha=H_b(Q-H_a C_{\rm mer})$, le coefficient de $Q$ est $H_b$. Celui de $C_{\rm mer}$ est $-H_bH_a$. Ces deux identifications, dans cet ordre, donnent

$$\boxed{H_b=-\frac{H_1H_2H_3H_4H_5}{1+H_1H_2H_6+H_2H_3H_4H_7}}$$

$$\boxed{H_a=\frac{1+H_1H_2H_6}{H_1H_2H_3}}.$$

> [!METHODE]
> Un contrôle simple consiste à mettre successivement chacune des deux entrées à zéro. En particulier, avec le débit nul, on doit retrouver la voie complète $-H_bH_a$, pas $H_a$. Le signe dépend du sens des sommateurs ; ici celui du tableau est fixé par l'équation de roulis.

### Q15
> [!INDICATION]
> Séparer les lectures : le plateau renseigne sur le gain ; un éventuel dépassement relatif renseigne sur l'amortissement ; une durée permet ensuite de fixer l'échelle de temps.

> [!INDICATION]
> Marquer sur le tracé la valeur initiale, la valeur finale et, s'il existe, le premier extremum. Un dépassement en pourcentage doit être ramené à une fraction avant d'utiliser un logarithme.

#### Solution

Le modèle que l'énoncé propose de retenir après identification est

$$G(p)=\frac{K_G}{1+2\xi p/\omega_0+p^2/\omega_0^2}.$$

Il s'agit d'un **modèle de comportement** : on ne prétend pas que la réduction algébrique de toute l'hydraulique est exactement de degré deux.

1. **Gain.** Tracer l'asymptote horizontale finale. Le gain est le changement d'angle entre le départ et le plateau, en radians, divisé par l'amplitude de l'échelon, ici $1\,\mathrm A$. La seule valeur numérique disponible dans le texte est celle **imposée pour la suite** : $K_G=2\,\mathrm{rad\,A^{-1}}$.
2. **Amortissement.** Pour un premier pic, mesurer l'écart absolu entre pic et plateau, et le diviser par le changement total d'angle. Cette fraction $d_1$ vérifie, pour un second ordre sous-amorti sans zéro,
   
   $$d_1=\exp\left(-\frac{\pi\xi}{\sqrt{1-\xi^2}}\right).$$
   
   On lit $\xi$ sur l'abaque de dépassement ou on calcule $\xi=-\ln(d_1)/\sqrt{\pi^2+(\ln d_1)^2}$.
3. **Pulsation propre.** Si $t_p$ est le temps du premier pic mesuré depuis l'application de l'échelon, $\omega_0=\pi/(t_p\sqrt{1-\xi^2})$. Autre construction : tracer la bande à $\pm5\,\%$ de l'excursion autour du plateau ; relever le **dernier** instant d'entrée dans cette bande. Pour $\xi$ identifié, l'abaque fournit le produit $\omega_0t_{5\%}$, donc $\omega_0$.

Aucun pic, plateau mesuré ou temps caractéristique n'est lisible sur le document transmis. Le gain adopté est connu, mais il ne fixe **ni** $\xi$ **ni** $\omega_0$.

## 4. Performances du système de contrôle

Pour cette partie, on utilise le modèle de procédé à gain statique positif donné dans l'énoncé. Le suivi d'une consigne et la réponse à une perturbation sont deux essais différents : dans chacun, on annule l'autre entrée.

### Q16
> [!INDICATION]
> Écrire le transfert vers l'écart, pas seulement le transfert vers la sortie. Pour une consigne constante, seule la valeur en basse fréquence intervient dans l'erreur permanente.

#### Solution

Pour un retour unitaire et sans couple de mer, on a $I=K_p\varepsilon$, $\alpha=G I$ et $\varepsilon=\alpha_c-\alpha$. En regroupant les termes en $\varepsilon$ :

$$\varepsilon(p)=\frac{\alpha_{c0}}{p(1+K_pG(p))}.$$

Avec un gain proportionnel positif, le dénominateur de boucle fermée du modèle de second ordre garde des coefficients strictement positifs. On peut appliquer le théorème de la valeur finale :

$$\boxed{\varepsilon_\infty=\frac{\alpha_{c0}}{1+K_pK_G}}.$$

La tolérance de 5 % porte sur $|\varepsilon_\infty|/|\alpha_{c0}|$. Pour ramener ce rapport à $1/20$ au plus, il faut $1+K_pK_G\geq 20$. En utilisant le gain du procédé :

$$\boxed{K_{p,\min}=\frac{19}{K_G}=9{,}5\ \mathrm{A\,rad^{-1}}}.$$

> [!PIEGE]
> $K_p$ n'est pas un gain sans dimension : il convertit un écart angulaire en courant. C'est **le produit** $K_pK_G$ qui est sans dimension.

### Q17
> [!INDICATION]
> Sur le Bode tracé pour le gain de référence, tracer la verticale à la pulsation imposée. De combien faudrait-il déplacer le diagramme de module pour que le point correspondant se trouve sur la ligne 0 dB ?

> [!INDICATION]
> Une modification du gain proportionnel positif n'ajoute pas de phase. Lire la phase sur la même verticale, qui sera désormais celle de la coupure.

#### Solution

Notons $L_{\rm ref}$ la FTBO pour $K_{p,\rm ref}=1\,\mathrm{A\,rad^{-1}}$, avec l'avance de phase déjà en place, et $g_{10}=20\log_{10}|L_{\rm ref}(j10)|$. Après changement de gain, le niveau devient

$$g_{\rm nouveau}(10)=g_{10}+20\log_{10}\left(\frac{K_p}{K_{p,\rm ref}}\right).$$

L'annulation de ce niveau fixe le réglage :

$$\boxed{K_p=K_{p,\rm ref}\,10^{-g_{10}/20}}.$$

Un point initialement sous 0 dB conduit bien à **augmenter** le gain. En l'absence du diagramme, on peut aussi écrire la relation analytique suivante, avec $r=10/\omega_0$ lorsque les pulsations sont exprimées en $\mathrm{rad\,s^{-1}}$ :

$$K_p=\frac{\sqrt{(1-r^2)^2+(2\xi r)^2}}{K_G}\sqrt{\frac{1+0{,}27^2}{1+3{,}78^2}}.$$

Elle montre pourquoi le seul gain statique ne suffit pas à déterminer le gain de coupure.

Pour la phase, la vérification graphique est $M_\varphi=180^\circ+\arg L_{\rm ref}(j10)$. On doit donc trouver environ $-120^\circ$ pour la phase de boucle. Les valeurs d'avance fournies expliquent le choix de cette fréquence : la pulsation de maximum d'avance est $1/(\tau\sqrt a)$, soit environ $9{,}9\,\mathrm{rad\,s^{-1}}$. À $10\,\mathrm{rad\,s^{-1}}$, la phase ajoutée est

$$\varphi_{\rm av}=\arctan(10a\tau)-\arctan(10\tau)\simeq 60^\circ.$$

Le procédé stable du second ordre, sans zéro ni retard dans le modèle adopté, a une phase supérieure à $-180^\circ$. On obtient donc **au moins environ $60^\circ$ de marge**, et environ $60^\circ$ si le procédé est déjà près de son asymptote de phase. La lecture précise de cette marge et celle de $g_{10}$ ne peuvent être restituées à partir du texte.

> [!PIEGE]
> Le maximum d'avance du **correcteur** n'est pas, par définition, la marge de phase de la **boucle**. La marge se mesure à une pulsation où le module total vaut 1.

### Q18
> [!INDICATION]
> Identifier l'entrée de la figure 11. Il ne s'agit ni de la consigne ni du courant de commande : utiliser le transfert de perturbation vers le roulis.

> [!INDICATION]
> Vérifier l'unité de l'ordonnée du diagramme de module avant d'appliquer une conversion en décibels.

#### Solution

À consigne nulle, la perturbation entre par la voie $-H_aH_b$ de Q14. La fermeture de la boucle donne

$$H_r(p)=\frac{-H_a(p)H_b(p)}{1+C(p)G(p)}.$$

En régime permanent, un système linéaire stable conserve la pulsation d'une entrée sinusoïdale. Il multiplie son amplitude par le module de son transfert et lui ajoute la phase de ce transfert. Avec $C_{\rm mer}(t)=C_0\sin(\omega t)$ :

$$\boxed{\alpha(t)=C_0\lvert H_r(j\omega)\rvert\sin\big(\omega t+\arg H_r(j\omega)\big)}.$$

Sur chaque diagramme, il faudrait tracer deux verticales : l'une à 1 et l'autre à $10\,\mathrm{rad\,s^{-1}}$. Appelons $m_\omega$ le logarithme décimal de la valeur numérique du module en $\mathrm{rad/(N\,m)}$. Le relevé se présente ainsi :

| Verticale | Amplitude de sortie / amplitude d'entrée en $\mathrm{rad/(N\,m)}$ | Phase de la sortie par rapport au couple |
|---|---|---|
| $1\,\mathrm{rad\,s^{-1}}$ | $10^{m_1}$ | $\arg H_r(j1)$ |
| $10\,\mathrm{rad\,s^{-1}}$ | $10^{m_{10}}$ | $\arg H_r(j10)$ |

Si l'ordonnée donne le module physique, la puissance de dix se lit directement. Si elle donne le niveau en dB référencé à l'unité choisie, l'exposant est le niveau divisé par 20. Il ne faut pas ajouter un signe moins ou un déphasage à la lecture : la phase de $H_r$ inclut déjà le signe de la voie de perturbation.

**Interprétation.** À couple de houle égal, un module plus faible qu'en l'absence de stabilisation signifie des oscillations plus faibles. Dans la boucle réglée, la voie de perturbation est divisée par $1+CG$ : le rejet est particulièrement utile là où ce dénominateur a un grand module. Cela ne signifie pas que le roulis soit nul à toute fréquence. Les ordonnées de la figure 11 et le tableau comparatif ne sont pas visibles ; les deux exposants et les deux angles ne sont donc pas chiffrables.

### Q19
> [!INDICATION]
> Distinguer le repère temporel de mise en service et la durée d'un cycle de houle. Pour une lecture moins sensible à l'épaisseur du trait, compter plusieurs cycles complets.

> [!INDICATION]
> Choisir deux fenêtres où l'amplitude est établie, l'une avant et l'autre après la mise en service. Mesurer la même grandeur dans les deux fenêtres.

#### Solution

Le roulis forcé a la pulsation de la mer avant comme après la mise en service, une fois les transitoires éteints. Si les crêtes aux abscisses $t_1,t_2$ sont séparées par $n$ périodes, on obtient

$$\begin{aligned}
T_{\rm mer}&=\frac{t_2-t_1}{n},\\
\omega_{\rm mer}&=\frac{2\pi n}{t_2-t_1}.
\end{aligned}$$

La seconde grandeur est en $\mathrm{rad\,s^{-1}}$ si les durées sont en secondes. Prendre ensuite, dans chaque fenêtre, la moitié de la différence entre maximum et minimum de roulis. Cette construction fonctionne même si le zéro vertical est légèrement décalé. Le facteur $1/2$ s'élimine dans le rapport :

$$\boxed{\rho=\frac{A_{\rm avec}}{A_{\rm sans}}=\frac{\alpha_{\max,\rm avec}-\alpha_{\min,\rm avec}}{\alpha_{\max,\rm sans}-\alpha_{\min,\rm sans}}}.$$

Le quotient est sans dimension : les amplitudes peuvent rester en degrés si c'est l'unité de la figure 12. Le pourcentage de réduction est $100(1-\rho)$, pas $100\rho$, qui représente le pourcentage d'amplitude **résiduelle**. La seule abscisse fournie, $40\,\mathrm s$, est l'instant d'activation ; faute de la trace, elle ne permet ni de calculer une période ni de comparer deux amplitudes.

## Bilan

Trois distinctions résument la démarche :

- **Grande vitesse et petits mouvements.** La rotation propre $\omega_m$ n'est pas linéarisée à zéro. C'est précisément sa valeur élevée qui rend les termes croisés de Cardan et de roulis importants.
- **Géométrie et action mécanique.** La fermeture du triangle de vérin donne une direction ; le bilan à deux forces prouve que l'effort suit cette direction. Il faut les deux résultats pour calculer un bras de levier et un couple.
- **Suivi et rejet.** La précision sur un échelon fixe un gain statique minimal. La coupure et la marge se règlent sur la FTBO ; l'amélioration réellement obtenue en présence des vagues se mesure sur le transfert de perturbation ou par comparaison des oscillations établies.

Pour vérifier un calcul analogue, contrôler le signe du couple sur chacun des deux axes, préciser si la sortie d'un bloc est un angle ou une vitesse, puis revenir à la grandeur physique demandée : ici, l'amplitude résiduelle de roulis pour une même houle.
