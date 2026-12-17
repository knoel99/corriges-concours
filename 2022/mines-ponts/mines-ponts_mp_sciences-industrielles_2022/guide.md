# Mines-Ponts MP — Sciences industrielles 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b814a41a8a717f49f1318bf7667c7912f487b471#diff-f73c926ddb40c9657c2029a7a5512ea427e5d7c7ac82a7ff324894429fb7e55d) |

## Présentation du sujet

Comment produire un couple autour de l'axe longitudinal d'un bateau alors que les vérins agissent autour d'un axe transversal ? C'est la question mécanique de cette épreuve. La question d'automatique est différente : une fois le couple disponible, comment le commander pour réduire le roulis à la fréquence des vagues ?

La partie 1 décrit le stabilisateur. La partie 2 étudie ses modes de fonctionnement (Q1). La partie 3 part de l'architecture de la boucle, établit les équations du gyroscope et des vérins, puis relie le courant de commande au roulis (Q2–Q15). La partie 4 règle le correcteur et étudie le rejet du couple perturbateur (Q16–Q19).

**Notions à mobiliser :** diagramme d'états, rotations successives, moment cinétique et moment dynamique, fermeture géométrique plane, équilibre d'un système à deux forces, schéma-blocs à deux entrées, identification indicielle et diagrammes de Bode. Les points délicats sont la dérivation dans une base mobile en Q6 et les signes des deux voies en Q14. Un blocage en dynamique n'interdit pas de poursuivre : les équations linéaires sont fournies pour la suite.

**Organisation possible des 3 h, sans calculatrice :** 20 min pour la lecture et Q1–Q2, 65 min pour Q3–Q12, 40 min pour Q13–Q15, 45 min pour la dernière partie et 10 min de vérification. Q4, Q8, Q10 et Q16 se traitent chacune avec un résultat de cours bien choisi.

## 2. Gestion du système

Le pupitre affiche à la fois un état mécanique et un choix de représentation. Passer de la courbe au cadran n'est pas une commande de stabilisation.

### Q1
> [!INDICATION]
> Suivre séparément le mode d'affichage, la commande de rotation et la commande de stabilisation. À chaque événement, partir de l'état juste avant l'appui.

> [!INDICATION]
> Vérifier que le bouton existe à l'écran et que la transition correspondante est autorisée avant de changer une couleur.

#### Solution

Sur le chronogramme, suivre les appuis et les deux temporisations à partir du lancement du volant. Pour chaque colonne, on conserve les informations de la colonne précédente que la transition ne modifie pas.

- L'action **« Initialiser écran »** fait disparaître la barre temporelle et le bouton STAB. Pour ce dernier, la réponse est alors **caché**, pas gris.
- L'affichage initial est le cadran. Le premier appui sur AFF passe en courbe avant S1. Le deuxième remet le cadran avant S6.
- Au lancement de la rotation, ONOFF devient bleu et la barre apparaît. Après 25 min, STAB apparaît en gris. Après 35 min, la barre disparaît.
- Lorsque STAB est visible, chaque appui lance ou arrête la stabilisation et fait passer le bouton de gris à bleu ou de bleu à gris. Le second appui sur ONOFF arrête le volant et ramène l'écran dans l'état d'attente. STAB et la barre sont alors masqués.

| Situation | Affichage | ONOFF | STAB | Barre visible |
|---|---|---|---|---|
| S1 | Courbe | Gris | Caché | Non |
| S2 | Courbe | Bleu | Caché | Oui |
| S3 | Courbe | Bleu | Gris | Oui |
| S4 | Courbe | Bleu | Bleu | Oui |
| S5 | Courbe | Bleu | Gris | Non |
| S6 | Cadran | Bleu | Bleu | Non |
| S7 | Cadran | Gris | Caché | Non |

Entourer le premier appui STAB, entre S2 et S3 avant la fin des 25 min, et le dernier, entre S6 et S7 après l'arrêt du volant. Le bouton est caché aux deux instants.

> [!PIEGE]
> « Non activé », « caché » et « impossible à actionner dans l'état courant » ne sont pas trois façons de dire la même chose. En particulier, un appui impossible ne fait pas alterner les couleurs.

## 3. Modélisation du système de contrôle

**3.1. Architecture du système**

On suit d'abord une information, l'écart de roulis, puis des grandeurs physiques : courant, débit, mouvement des tiges, rotation de Cardan et couple exercé sur le bateau.

### Q2
> [!INDICATION]
> Pour nommer un bloc, chercher dans le texte quelle pièce transforme sa grandeur d'entrée en sa grandeur de sortie. Fermer ensuite la boucle avec le capteur qui mesure effectivement le roulis.

#### Solution

| Repère | Constituant | Transformation |
|---|---|---|
| 1 | Contrôleur électronique | Calcule le courant de commande $i$ à partir de l'écart. |
| 2 | Servo-distributeur | Module le débit $q$ d'alimentation en fonction du courant. |
| 3 | Vérins $a,b$ | Convertissent l'action du fluide en efforts et en translations des tiges. |
| 4 | Structure articulée | Transmet ces efforts à l'enceinte sous forme d'un moment autour de l'axe de Cardan et relie les translations à la rotation. |
| 5 | Bateau | Répond au couple gyroscopique et au couple perturbateur de la mer par un mouvement de roulis. |
| 6 | Centrale inertielle | Mesure l'angle de roulis et fournit l'information de retour. |

Le comparateur forme l'écart $\varepsilon=\alpha_c-\alpha_{\rm mes}$. Dans le bloc déjà renseigné « Enceinte – Volant d'inertie », le mouvement de Cardan du volant en rotation produit un couple suivant l'axe de roulis.

La chaîne qui permet de **régler** le roulis est hydraulique. Le moteur électrique du volant sert à **entretenir** la rotation propre : il ne reçoit pas le courant $i$ destiné au servo-distributeur.

**3.2. Modélisation de la chaîne d'énergie — Stabilisateur gyroscopique et bateau**

### Q3
> [!INDICATION]
> Pour chacune des trois rotations, repérer le vecteur qui ne tourne pas. Dessiner ensuite dans le plan perpendiculaire les deux bases qui font l'angle indiqué.

> [!INDICATION]
> Composer les vitesses angulaires avant de les projeter. Pour la projection finale, c'est l'ancien vecteur longitudinal qu'il faut exprimer dans la nouvelle base.

#### Solution

Dans les trois figures, l'axe commun est normal et sortant. Les directions initiales à placer vers la droite puis vers le haut sont respectivement $(\vec y_0,\vec z_0)$, $(\vec z_1,\vec x_1)$ et $(\vec x_2,\vec y_2)$. On trace chaque angle positif dans le sens trigonométrique vers le premier axe tourné. L'angle de rotation propre est $\gamma$, avec $\dot\gamma=\omega_m$.

| Passage | Vecteur fixe | Directions tournées, exprimées dans l'ancienne base |
|---|---|---|
| $0\to1$, angle $\alpha$ | $\vec x_1=\vec x_0$ | $\vec y_1=\cos\alpha\,\vec y_0+\sin\alpha\,\vec z_0$ ; $\vec z_1=-\sin\alpha\,\vec y_0+\cos\alpha\,\vec z_0$ |
| $1\to2$, angle $\beta$ | $\vec y_2=\vec y_1$ | $\vec z_2=\cos\beta\,\vec z_1+\sin\beta\,\vec x_1$ ; $\vec x_2=\cos\beta\,\vec x_1-\sin\beta\,\vec z_1$ |
| $2\to3$, angle $\gamma$ | $\vec z_3=\vec z_2$ | $\vec x_3=\cos\gamma\,\vec x_2+\sin\gamma\,\vec y_2$ ; $\vec y_3=-\sin\gamma\,\vec x_2+\cos\gamma\,\vec y_2$ |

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

Il n'est pas nécessaire de faire tourner cette matrice de l'angle $\gamma$ : elle est la même dans les bases 2 et 3. En revanche, **rien n'impose $C_3=A_3$**.

### Q5
> [!INDICATION]
> Tracer d'abord la chaîne des trois pivots. Ajouter ensuite les interactions qui subsisteraient dans un bilan même après avoir écrit toutes les réactions de pivot.

#### Solution

| Solides reliés | Liaison | Action supplémentaire entre ces solides |
|---|---|---|
| Terre 0 – bateau 1 | Pivot de modélisation $(O,\vec x_0)$ | Attraction terrestre sur 1 |
| Bateau 1 – enceinte 2 | Pivot $(O,\vec y_1)$ | Modulateur hydraulique : $\vec R_h$ et $C_h\vec y_1$ en $O$ sur 2 |
| Enceinte 2 – volant 3 | Pivot $(O,\vec z_2)$ | Moteur : couple $C_{\rm mot}\vec z_2$ sur 3 |

Il faut compléter ce tracé par l'attraction terrestre sur 3 et par l'action de l'eau sur 1. La Terre exerce sur 1 le poids $-M_1g\vec z_0$ en $G_1$.

Elle exerce sur 3 le poids $-M_3g\vec z_0$ en $O$. Le poids de l'enceinte est négligé.

L'action de l'eau se représente en $O$ par $\vec R_{\rm eau}$ et $C_{\rm eau}\vec x_0$. Pour le modulateur et le moteur, le solide porteur reçoit le torseur opposé à celui indiqué dans le tableau.

> [!METHODE]
> Dans un pivot parfait, c'est le **couple de liaison** projeté sur l'axe libre qui est nul. Un actionneur monté en parallèle du pivot peut précisément fournir un couple sur cet axe.

### Q6
> [!INDICATION]
> Choisir un ensemble qui rend le moteur intérieur. Pour éliminer les inconnues de guidage, utiliser le moment au centre du pivot suivant l'axe libre.

> [!INDICATION]
> La composante du moment cinétique suivant l'axe de Cardan est simple. Mais cet axe tourne par rapport à la Terre : en dérivant un produit scalaire, tenir compte de la dérivée du vecteur de projection.

#### Solution

**Isolement.** On prend l'ensemble enceinte–volant $\{2,3\}$. La liaison 2–3 et le moteur ne figurent plus dans le bilan extérieur. Le pivot 1–2 ne transmet pas de moment autour de $\vec y_1$. Le poids de 3 s'applique en $O$ et les caractéristiques de masse de 2 sont négligées.

La projection sur $\vec y_1$ du moment extérieur en $O$ est donc $C_h$. Le théorème du moment dynamique s'applique en $O$ sans terme de déplacement du point, puisque ce point est fixe dans 0.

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

$$\boxed{I_g\ddot\beta=C_h+h\dot\alpha}$$

avec $I_g=A_3$.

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

Avec $\overrightarrow{OB}=-L\vec x_1+d\vec z_1$ et $\overrightarrow{OA}=e\vec z_2$, la fermeture s'écrit $\overrightarrow{BA}=\overrightarrow{OA}-\overrightarrow{OB}$. Dans la base 1 :

$$\overrightarrow{BA}=(L+e\sin\beta)\vec x_1+(e\cos\beta-d)\vec z_1.$$

Le même vecteur s'écrit $\lambda_a\vec x_{3a}$. Une rotation positive autour de $\vec y_1$ portant $\vec x_1$ vers $-\vec z_1$, les deux projections donnent

$$\begin{aligned}
\lambda_a\cos\gamma_a&=L+e\sin\beta,\\
\lambda_a\sin\gamma_a&=d-e\cos\beta.
\end{aligned}$$

En élevant au carré et en ajoutant, on élimine l'angle :

$$\boxed{\lambda_a=\sqrt{(L+e\sin\beta)^2+(d-e\cos\beta)^2}}.$$

En prenant le rapport, on élimine la longueur. Dans la configuration de la figure 8, $\overrightarrow{BA}$ a une composante strictement positive suivant $\vec x_1$. Son angle est sur la branche principale de l'arctangente :

$$\boxed{\gamma_a=\arctan\!\left(\frac{d-e\cos\beta}{L+e\sin\beta}\right)}.$$

### Q10
> [!INDICATION]
> Isoler plus que la tige : choisir le système pour que les efforts qu'échangent le corps, la tige et l'huile n'aient pas à être calculés.

#### Solution

On isole **l'ensemble du vérin $a$ avec le fluide qu'il contient**. Dans le modèle de masse et d'inertie négligeables du vérin, les actions extérieures à retenir sont :

1. le glisseur de 1 sur le corps, appliqué en $B$, de résultante $\vec R_B$ ;
2. le glisseur de 2 sur la tige, appliqué en $A$, de résultante $-\vec F_a$ puisque $\vec F_a$ a été défini pour l'action de la tige sur 2.

Dans le référentiel galiléen, le théorème de la résultante dynamique donne $\vec R_B=\vec F_a$. Le théorème du moment dynamique en $B$ élimine l'action du bâti et conduit à $\overrightarrow{BA}\times(-\vec F_a)=\vec 0$.

Une force non nulle doit donc être portée par $(BA)$. Le raisonnement pour le vérin $b$ s'obtient avec la liaison au bâti en $D$ et celle à l'enceinte en $C$ :

$$\boxed{\begin{aligned}
\vec F_a&=F_a\vec x_{3a},\\
\vec F_b&=F_b\vec x_{3b}.
\end{aligned}}$$

> [!METHODE]
> La propriété « deux forces opposées de même droite d'action » provient de **deux** équations : la résultante impose l'opposition et le moment impose la droite commune. Elle ne suppose pas que les deux vérins exercent entre eux des forces égales.

### Q11
> [!INDICATION]
> Réduire chaque glisseur au même point $O$. Les deux points mobiles ont des vecteurs position opposés ; rien de tel n'est imposé aux deux scalaires de force.

#### Solution

Le couple utile est la composante du moment sur l'axe de Cardan. Pour le vérin $a$, le bras est $\overrightarrow{OA}=e\vec z_2$.

Seule la composante de $\vec F_a$ suivant $\vec x_2$ contribue. Elle vaut $F_a\cos(\gamma_a-\beta)$.

Comme $\vec z_2\times\vec x_2=\vec y_1$, le moment projeté est positif pour une force positive suivant $\vec x_2$.

Pour le vérin $b$, le bras est $\overrightarrow{OC}=-e\vec z_2$, ce qui change le signe du moment. Par addition :

$$\boxed{C_h=e F_a\cos(\beta-\gamma_a)-e F_b\cos(\beta-\gamma_b)}.$$

Contrôle : si les deux forces sont identiques et parallèles, appliquées en deux points symétriques par rapport à $O$, leur moment total en $O$ doit s'annuler. La différence trouvée le vérifie.

### Q12
> [!INDICATION]
> Examiner l'excursion verticale de la courbe d'inclinaison, pas seulement l'intervalle horizontal de variation de $\beta$. Passer du vérin $a$ au vérin $b$ en utilisant la symétrie du montage.

#### Solution

Avec $\overrightarrow{OD}=-L\vec x_1-d\vec z_1$ et $\overrightarrow{OC}=-e\vec z_2$, la même fermeture qu'en Q9 donne, pour le vérin $b$,

$$\tan\gamma_b=\frac{e\cos\beta-d}{L-e\sin\beta}.$$

Sur les branches correspondant aux deux vérins orientés du bâti vers l'enceinte, cela donne $\gamma_b(\beta)=-\gamma_a(-\beta)$. Sur un intervalle symétrique de $\beta$, la valeur maximale de l'inclinaison en valeur absolue est donc la même pour les deux vérins. Une seule courbe suffit.

Pour $|\beta|\leq45^\circ$, la figure 9 donne $|\gamma_a|\lesssim0{,}1\,\mathrm{rad}$. La symétrie donne la même estimation pour $|\gamma_b|$.

Les tiges restent presque parallèles à $\vec x_1$. On prend alors $\cos(\beta-\gamma_a)\simeq\cos\beta$, de même pour $b$, d'où

$$\boxed{C_h\simeq e\cos\beta\,(F_a-F_b)}.$$

Au voisinage de la position centrale, une linéarisation supplémentaire donne $C_h\simeq e(F_a-F_b)$.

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
\chi&=\frac{V_0}{2B_{\rm huile}Se}.
\end{aligned}$$

Ici $B_{\rm huile}$ est le $B$ de l'équation hydraulique (3). Cette équation dit que le débit disponible pour modifier le couple vaut $Q-Se\Omega_\beta$. Le couplage gyroscopique s'ajoute au couple hydraulique dans l'équation de Cardan et se retranche du couple de mer dans celle du roulis. Les trois écritures utiles sont

$$\begin{aligned}
C_h&=\frac{Q-Se\Omega_\beta}{\chi p},\\
\Omega_\beta&=\frac{C_h+h\Omega_\alpha}{I_g p},\\
\Omega_\alpha&=\frac{p}{D_b(p)}(C_{\rm mer}-h\Omega_\beta).
\end{aligned}$$

Le document-réponse emploie deux fois le bloc $H_3=-h$. Son signal est retranché en amont de $H_2$ et ajouté en amont de $H_4$, ce qui restitue les deux signes ci-dessus.

| Repère | Fonction des ports | Transfert |
|---|---|---|
| $H_1$ | Débit de compression vers couple $C_h$ | $1/(\chi p)$ |
| $H_2$ | Couple total de Cardan vers $\Omega_\beta$ | $1/(I_g p)$ |
| $H_3$ | $\Omega_\alpha$ ou $\Omega_\beta$ vers le couple gyroscopique correspondant | $-h$ |
| $H_4$ | Couple net de roulis vers $\Omega_\alpha$ | $p/D_b(p)$ |
| $H_5$ | Vitesse de roulis vers angle $\alpha$ | $1/p$ |
| $H_6$ | $\Omega_\beta$ vers débit à soustraire de $Q$ | $Se$ |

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
\Omega_\beta&=H_2(C_h-H_3\Omega_\alpha).
\end{aligned}$$

En éliminant $C_h$ et en posant $D=1+H_1H_2H_6$, on obtient

$$D\Omega_\beta=H_1H_2 Q-H_2H_3\Omega_\alpha.$$

Injectons ce résultat dans $\Omega_\alpha=H_4(C_{\rm mer}+H_3\Omega_\beta)$. Après regroupement du terme en $\Omega_\alpha$ à gauche, il vient

$$(D+H_2H_3^2H_4)\Omega_\alpha=H_4D C_{\rm mer}+H_1H_2H_3H_4 Q.$$

La sortie angulaire est $\alpha=H_5\Omega_\alpha$. Dans la forme demandée $\alpha=H_b(Q-H_a C_{\rm mer})$, le coefficient de $Q$ est $H_b$. Celui de $C_{\rm mer}$ est $-H_bH_a$. Ces deux identifications, dans cet ordre, donnent

$$\boxed{H_b=\frac{H_1H_2H_3H_4H_5}{1+H_1H_2H_6+H_2H_3^2H_4}}$$

$$\boxed{H_a=-\frac{1+H_1H_2H_6}{H_1H_2H_3}}.$$

> [!METHODE]
> Un contrôle simple consiste à mettre successivement chacune des deux entrées à zéro. En particulier, avec le débit nul, on doit retrouver la voie complète $-H_bH_a$, pas $H_a$. Le signe dépend du sens des sommateurs ; ici celui du tableau est fixé par l'équation de roulis.

### Q15
> [!INDICATION]
> Séparer les lectures : le plateau renseigne sur le gain ; un éventuel dépassement relatif renseigne sur l'amortissement ; une durée permet ensuite de fixer l'échelle de temps.

> [!INDICATION]
> Marquer sur le tracé la valeur initiale, la valeur finale et, s'il existe, le premier extremum. Un dépassement en pourcentage doit être ramené à une fraction avant d'utiliser un logarithme.

#### Solution

La réponse part de zéro et présente des oscillations amorties autour d'un plateau. On propose un second ordre sous-amorti sans zéro pour modéliser ce comportement.

$$G(p)=\frac{K_G}{1+2\xi p/\omega_0+p^2/\omega_0^2}.$$

Il s'agit d'un **modèle de comportement** : on ne prétend pas que la réduction algébrique de toute l'hydraulique est exactement de degré deux.

1. **Gain.** Tracer l'asymptote horizontale à environ $1{,}8^\circ$. En divisant l'excursion finale par l'échelon de $1\,\mathrm A$, on obtient $K_G\simeq1{,}8^\circ/\mathrm A$, soit $3{,}1\times10^{-2}\,\mathrm{rad\,A^{-1}}$.
2. **Amortissement.** Tracer l'horizontale du premier pic, à environ $3{,}1^\circ$. Le dépassement relatif vaut $d_1\simeq(3{,}1-1{,}8)/1{,}8\simeq0{,}72$. Cette fraction vérifie

   $$d_1=\exp\left(-\frac{\pi\xi}{\sqrt{1-\xi^2}}\right).$$

   On lit sur l'abaque de dépassement $\xi\simeq0{,}10$. On peut aussi calculer $\xi=-\ln(d_1)/\sqrt{\pi^2+(\ln d_1)^2}$.
3. **Pulsation propre.** Tracer la verticale du premier pic et mesurer $t_p\simeq2{,}7\,\mathrm s$ depuis le départ de l'échelon. Ce temps est une demi-pseudo-période.

   $$\boxed{\omega_0=\frac{\pi}{t_p\sqrt{1-\xi^2}}\simeq1{,}2\,\mathrm{rad\,s^{-1}}}.$$

En partie 4, le gain statique de $2\,\mathrm{rad\,A^{-1}}$ est imposé par l'énoncé pour les calculs qui suivent.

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

Notons $L_{\rm ref}$ la FTBO pour $K_{p,\rm ref}=1\,\mathrm{A\,rad^{-1}}$, avec l'avance de phase déjà en place, et $g_{10}=20\log_{10}|L_{\rm ref}(j10)|$. Tracer la verticale à $10\,\mathrm{rad\,s^{-1}}$ et l'horizontale passant par son intersection avec la courbe de module. On lit $g_{10}\simeq-20\,\mathrm{dB}$. Après changement de gain, le niveau devient

$$g_{\rm nouveau}(10)=g_{10}+20\log_{10}\left(\frac{K_p}{K_{p,\rm ref}}\right).$$

L'annulation de ce niveau fixe le réglage :

$$\boxed{K_p=K_{p,\rm ref}\,10^{-g_{10}/20}\simeq10\,\mathrm{A\,rad^{-1}}}.$$

La translation est d'environ $+20\,\mathrm{dB}$, vers le haut. Sur le diagramme de phase, la même verticale donne $\arg L_{\rm ref}(j10)\simeq-115^\circ$. Multiplier le gain de référence par une constante positive conserve cette phase.

$$\boxed{M_\varphi\simeq180^\circ-115^\circ\simeq65^\circ}.$$

La marge lue est légèrement supérieure aux $60^\circ$ visés. Les valeurs d'avance fournies expliquent le choix de cette fréquence : la pulsation de maximum d'avance est $1/(\tau\sqrt a)$, soit environ $9{,}9\,\mathrm{rad\,s^{-1}}$. À $10\,\mathrm{rad\,s^{-1}}$, la phase ajoutée par le correcteur est

$$\varphi_{\rm av}=\arctan(10a\tau)-\arctan(10\tau)\simeq 60^\circ.$$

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

Sur chacun des diagrammes de la figure 11, tracer les verticales aux deux pulsations demandées. Le gain se lit en décibels, vers $-111\,\mathrm{dB}$ et $-134\,\mathrm{dB}$. Si ce gain vaut $g_\omega$, la valeur numérique du rapport d'amplitudes en $\mathrm{rad/(N\,m)}$ est $10^{g_\omega/20}$. La phase se lit directement sur le second diagramme et inclut le signe de la voie de perturbation.

| $\omega$ en $\mathrm{rad\,s^{-1}}$ | Rapport sans stabilisation | Rapport avec stabilisation | Phase sans stabilisation | Phase avec stabilisation |
|---|---|---|---|---|
| 1 | $10^{-90/20}$ | $\simeq10^{-111/20}$ | $-20^\circ$ | $\simeq-20^\circ$ |
| 10 | $10^{-135/20}$ | $\simeq10^{-134/20}$ | $-180^\circ$ | $\simeq-167^\circ$ |

**Interprétation.** Comparer les deux rapports d'amplitudes sur une même ligne, pour un même couple de houle. À $1\,\mathrm{rad\,s^{-1}}$, l'écart de $-21\,\mathrm{dB}$ donne un rapport avec/sans stabilisation de $10^{-21/20}\simeq0{,}09$. L'amplitude de roulis est donc divisée par environ onze. À $10\,\mathrm{rad\,s^{-1}}$, l'écart est d'environ $1\,\mathrm{dB}$ et l'amplitude varie peu.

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

Après le transitoire, sept périodes séparent les crêtes vers $52$ et $96\,\mathrm s$. On lit donc une période $T_{\rm mer}\simeq44/7\,\mathrm s$, soit environ $6{,}3\,\mathrm s$. On obtient **$\omega_{\rm mer}\simeq1\,\mathrm{rad\,s^{-1}}$**. Le repère de $40\,\mathrm s$ sert à choisir les fenêtres avant et après la mise en service.

Dans chaque fenêtre, prendre la moitié de la différence entre maximum et minimum de roulis. Cette construction fonctionne même si le zéro vertical est légèrement décalé. Le facteur $1/2$ s'élimine dans le rapport :

$$\boxed{\rho=\frac{A_{\rm avec}}{A_{\rm sans}}=\frac{\alpha_{\max,\rm avec}-\alpha_{\min,\rm avec}}{\alpha_{\max,\rm sans}-\alpha_{\min,\rm sans}}}.$$

Sur les dernières oscillations avant l'activation, l'écart crête à crête vaut environ $67^\circ$. Après le transitoire, il vaut environ $5{,}7^\circ$. Le quotient, sans dimension, donne **$\rho\simeq0{,}085$**. Environ 8 à 9 % de l'amplitude subsiste, soit une réduction d'environ 92 %. Ce résultat est cohérent avec le rapport lu sur les diagrammes à la même pulsation en Q18.

## Bilan

Trois distinctions résument la démarche :

- **Grande vitesse et petits mouvements.** La rotation propre $\omega_m$ n'est pas linéarisée à zéro. C'est précisément sa valeur élevée qui rend les termes croisés de Cardan et de roulis importants.
- **Géométrie et action mécanique.** La fermeture du triangle de vérin donne une direction ; le bilan à deux forces prouve que l'effort suit cette direction. Il faut les deux résultats pour calculer un bras de levier et un couple.
- **Suivi et rejet.** La précision sur un échelon fixe un gain statique minimal. La coupure et la marge se règlent sur la FTBO ; l'amélioration réellement obtenue en présence des vagues se mesure sur le transfert de perturbation ou par comparaison des oscillations établies.

Pour vérifier un calcul analogue, contrôler le signe du couple sur chacun des deux axes, préciser si la sortie d'un bloc est un angle ou une vitesse, puis revenir à la grandeur physique demandée : ici, l'amplitude résiduelle de roulis pour une même houle.
