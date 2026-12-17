# Centrale-Supélec PSI — Sciences industrielles 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Bakus enjambe un rang de vigne : ses caméras observent le rang, ses quatre roues sont orientables et une barre palpeuse détecte les ceps pour commander le retrait d’une lame. Deux écarts de **2 cm** interviennent, mais ce ne sont pas les mêmes grandeurs. Le premier est une borne supérieure pour l’écart du **milieu du robot** au rang. Le second est une borne inférieure pour la distance de **l’enveloppe de la lame** au bord du cep. Les deux études du sujet sont nécessaires pour passer de l’une à l’autre.

| Partie | Questions | Travail à effectuer |
|---|---|---|
| I. Guidage | Q1–Q10 | Relier positions et cap, distinguer orientation d’une roue et direction de sa vitesse, estimer une dérive, commander un déplacement en fonction de la distance parcourue. |
| II. Outil intercep | Q11–Q23 | Fermer une chaîne géométrique, calculer une puissance puis une masse équivalente, sélectionner un vérin, étudier un diagramme d’états et une boucle de vitesse. |
| III. Synthèse | Q24–Q25 | Comparer les grandeurs simulées aux hypothèses du modèle et aux seuils du cahier des charges. |

**Organisation possible des 4 h :** 10 min de lecture des notations, 85 min sur I, 115 min sur II, 20 min sur III et 10 min de relecture. La calculatrice est autorisée. Les Q5–Q7, Q14, Q16–Q17 et le critère de vitesse de Q21 sont accessibles même si un calcul précédent n’a pas abouti. Les difficultés principales sont le signe de la dérive, le changement de variable indépendante et le choix du référentiel pour les puissances.

## Partie I — Génération des consignes d’orientation des roues avant et arrière pour le guidage du robot Bakus

Le modèle « bicyclette » remplace chaque essieu par une roue médiane. On cherche d’abord deux grandeurs simples à commander. On établit ensuite ce que doit faire une roue quand la direction dans laquelle elle **roule effectivement** n’est plus celle dans laquelle elle **pointe**.

**I.A — Changement de variables $(y_{G_2},\theta)\to(y_F,y_R)$**

### Q1
> [!INDICATION]
> Décomposer le déplacement de l’origine au centre de l’essieu avant en passant par le milieu du châssis. Faire la même construction vers l’arrière.

> [!INDICATION]
> Chercher ce que sélectionnent la somme, puis la différence, des deux ordonnées.

#### Solution

Le milieu $G_2$ est à la distance $L$ de chacun des deux essieux. Vers l’avant, le déplacement relatif est $L\vec x_2$ ; vers l’arrière, il est $-L\vec x_2$. Comme $\theta$ est mesuré de $\vec x_0$ vers $\vec x_2$, la composante de $\vec x_2$ sur $\vec y_0$ vaut $\sin\theta$. Avant toute approximation,

$$\begin{aligned}
y_F&=y_{G_2}+L\sin\theta,\\
y_R&=y_{G_2}-L\sin\theta.
\end{aligned}$$

On linéarise le sinus, et non les distances :

$$\boxed{y_F=y_{G_2}+L\theta}\tag{E1}$$

$$\boxed{y_R=y_{G_2}-L\theta}\tag{E2}$$

La moyenne des deux ordonnées vaut $y_{G_2}$. Leur différence mesure la rotation :

$$\boxed{\theta=\frac{y_F-y_R}{2L}}\tag{E3}$$

L’ajout d’un même écart aux deux essieux translate le milieu du robot sans modifier son cap. Au contraire, deux écarts opposés traduisent une rotation autour du milieu. Les relations inverses existent puisque $2L$ est l’empattement, non nul. **Annuler les deux nouvelles variables annule donc bien les deux anciennes, et réciproquement.**

> [!PIEGE]
> Commander seulement la moyenne ne suffit pas. Le milieu peut être sur le rang tandis que l’avant et l’arrière se trouvent de part et d’autre de celui-ci.

**I.B — Modélisation cinématique étendue du robot**

### Q2
> [!INDICATION]
> Parcourir les directions dans l’ordre : axe du rang, axe du châssis, axe de la roue, direction de la vitesse. Vérifier le sens de définition de chaque angle.

#### Solution

Pour un essieu $i$, l’angle de l’axe du châssis à l’axe de la roue vaut $\delta_i$. Pour aller ensuite de la roue vers la vitesse, il faut parcourir **l’opposé** de $\beta_i$. L’angle de la vitesse avec le rang est donc $\theta+\delta_i-\beta_i$.

Les ordonnées sont mesurées dans la base du sol. Leur dérivée est la composante latérale de la vitesse réelle, et non de la vitesse qu’on aurait en roulement sans dérive :

$$\begin{aligned}
\dot y_F&=V_F\sin(\theta+\delta_F-\beta_F),\\
\dot y_R&=V_R\sin(\theta+\delta_R-\beta_R).
\end{aligned}$$

Pour le milieu, la question porte au contraire sur une composante **longitudinale**. L’angle entre $\vec x_0$ et $\vec V_{G_2}$ vaut $\theta+\gamma_{G_2}$ :

$$\boxed{\dot x_{G_2}=V_{G_2}\cos(\theta+\gamma_{G_2})}$$

### Q3
> [!INDICATION]
> Les points $F$ et $R$ désignent ici des points du châssis. Appliquer la relation de transport des vitesses sur ce solide, sans hypothèse de contact avec le sol.

#### Solution

Le mouvement plan du châssis a pour vitesse de rotation $\dot\theta\vec z_2$. Au point avant,

$$\vec V_F=\vec V_{G_2}+\dot\theta\vec z_2\times L\vec x_2.$$

La correction de vitesse est portée par $\vec y_2$ ; elle ne change pas la projection sur $\vec x_2$. Au point arrière, le même calcul avec $-L\vec x_2$ donne la correction opposée, également sans projection sur $\vec x_2$. D’où

$$\vec V_{G_2}\cdot\vec x_2=\vec V_F\cdot\vec x_2=\vec V_R\cdot\vec x_2.$$

En exprimant chaque projection à partir de la direction de la vitesse correspondante :

$$\boxed{V_{G_2}\cos\gamma_{G_2}=V_F\cos\gamma_F=V_R\cos\gamma_R}$$

> [!METHODE]
> C’est l’équiprojectivité du champ des vitesses : les vitesses en deux points d’un solide ont même projection sur la droite qui les joint. Cela ne signifie pas qu’elles ont même norme.

### Q4
> [!INDICATION]
> La relation donnée entre les trois tangentes permet d’éliminer l’angle au milieu. Pour revenir au cosinus, choisir son signe d’après le domaine de fonctionnement.

#### Solution

La Q3 donne $V_F=V_{G_2}\cos\gamma_{G_2}/\cos\gamma_F$. L’expression relative à $R$ se déduit en remplaçant seulement l’indice du dénominateur. Il reste à faire disparaître les trois angles $\gamma$.

Pour les deux essieux, on a déjà $\gamma_i=\delta_i-\beta_i$. Pour le milieu, introduisons la demi-somme

$$q=\tfrac12\left[\tan(\delta_F-\beta_F)+\tan(\delta_R-\beta_R)\right].$$

La géométrie du centre instantané de rotation donne $\tan\gamma_{G_2}=q$. L’identité $1+\tan^2\gamma=1/\cos^2\gamma$, avec le cosinus positif dans le fonctionnement étudié, donne

$$\begin{aligned}
V_F&=\frac{V_{G_2}}{\cos(\delta_F-\beta_F)\sqrt{1+q^2}},\\
V_R&=\frac{V_{G_2}}{\cos(\delta_R-\beta_R)\sqrt{1+q^2}}.
\end{aligned}$$

Ces expressions n’ont pas nécessité de linéarisation. C’est **ensuite** que les cosinus peuvent être remplacés par 1 au premier ordre. Les trois vitesses ont alors la même valeur à cet ordre, mais les petites différences de **direction** restent essentielles dans les équations latérales.

**I.C — Mesure ou estimation des variables du modèle cinématique étendu**

### Q5
> [!INDICATION]
> Imaginer une coupure d’alimentation au milieu d’un rang. Que sait-on de l’angle avant le premier mouvement de roue au redémarrage ?

#### Solution

Un codeur incrémental donne des impulsions au cours d’un déplacement. Un comptage relatif ne fournit l’angle courant que si l’origine est connue et si aucun déplacement n’a échappé au comptage. Un codeur absolu associe au contraire un code à la position angulaire elle-même, dans sa plage de mesure.

**Au démarrage, le calculateur peut donc connaître les braquages sans déplacer les roues pour prendre une origine.** C’est utile sur un robot autonome susceptible d’être arrêté dans la vigne : une reprise avec une orientation supposée fausse ou une manœuvre de référencement compromettrait le guidage près des ceps. La mesure en sortie de réducteur porte de surcroît sur l’orientation à piloter.

### Q6
> [!INDICATION]
> Dans chacune des deux équations latérales, identifier le terme que l’on ne mesure pas. Les deux isolements algébriques sont indépendants.

#### Solution

Prenons l’équation avant. La vitesse latérale divisée par la vitesse d’avance donne, au premier ordre, la direction de déplacement par rapport au rang. La différence entre la direction commandée géométriquement et cette direction réelle révèle la dérive. Le même raisonnement vaut à l’arrière :

$$\begin{aligned}
\widehat\beta_F&=\theta+\delta_F-\frac{\dot y_F}{V_{G_2}},\\
\widehat\beta_R&=\theta+\delta_R-\frac{\dot y_R}{V_{G_2}}.
\end{aligned}$$

Côté capteurs, les codeurs mesurent les orientations. Le traitement des images fournit le cap, l’écart du milieu et la vitesse ; les formules de Q1, puis une dérivation temporelle, fournissent les vitesses latérales des essieux. **Le chapeau distingue l’estimation obtenue par ce calcul d’une mesure directe du glissement.**

> [!PIEGE]
> Cette estimation ne fonctionne pas à l’arrêt. Même à très basse vitesse, une erreur sur la dérivée d’une position peut être fortement amplifiée par la division.

**I.D — Génération des consignes d’orientation des roues pour l’asservissement latéral et angulaire**

### Q7
> [!INDICATION]
> Écrire une grandeur observée au cours du temps sous la forme $s(x_{G_2}(t))$. Quel facteur apparaît en la dérivant ?

#### Solution

Notons $x=x_{G_2}$. Sur une portion parcourue en marche avant, on peut employer $x$ comme variable indépendante. La règle de dérivation composée donne

$$\frac{\mathrm ds}{\mathrm dt}=\frac{\mathrm ds}{\mathrm dx}\frac{\mathrm dx}{\mathrm dt}.$$

Dans le modèle linéarisé (I.1), $\dot x=V_{G_2}$. Le facteur qui multiplie chacun des membres de droite de (I.2) et (I.3) disparaît donc dans la dérivée spatiale. Enfin, (E3) est une relation géométrique que l’on peut dériver directement en $x$ :

$$\begin{aligned}
y_F'&=\theta+\delta_F-\beta_F,\\
y_R'&=\theta+\delta_R-\beta_R,\\
\theta'&=\frac{y_F'-y_R'}{2L}.
\end{aligned}$$

On commande désormais la manière dont le robot revient sur le rang **par mètre parcouru**. Il n’a pas été nécessaire de supposer une vitesse rigoureusement constante pour effectuer ce changement.

### Q8
> [!INDICATION]
> Reconnaître l’équation différentielle canonique du second ordre en remplaçant le temps par une longueur. Examiner son polynôme caractéristique avec le réglage imposé.

> [!INDICATION]
> La réponse demandée n’est pas un échelon croissant : la consigne est nulle, mais le système ne part pas de sa position d’équilibre.

#### Solution

Dans la forme canonique, les coefficients de $y_F'$ et $y_F$ sont $2\xi_F\omega_{0F}$ et $\omega_{0F}^2$. Pour une consigne constante, la solution constante vaut la consigne : le gain statique $K_F$ est unitaire. D’où

$$\begin{aligned}
\omega_{0F}&=\sqrt{K_{pF}},\\
\xi_F&=\frac{K_{dF}}{2\sqrt{K_{pF}}}.
\end{aligned}$$

Le réglage donne un amortissement critique, $\xi_F=1$. La pulsation **spatiale** vaut $\omega_{0F}=K_{dF}/2\simeq2{,}5\ \mathrm{m^{-1}}$. Le polynôme caractéristique a une racine double $-\omega_{0F}$. La réponse libre s’écrit donc $(A+Bx)e^{-\omega_{0F}x}$. À l’origine, la condition en position fixe $A=y_{F0}$ ; la condition de tangente horizontale fixe $B=\omega_{0F}y_{F0}$. Finalement,

$$\boxed{y_F(x)=y_{F0}(1+\omega_{0F}x)e^{-\omega_{0F}x}}$$

Voici des points permettant de tracer l’allure sans abaque :

| $x$ (m) | 0 | 0,40 | 0,80 | 1,20 | 1,90 |
|---|---:|---:|---:|---:|---:|
| $y_F/y_{F0}$ | 1 | 0,736 | 0,406 | 0,199 | 0,050 |

La courbe quitte le point $(0,y_{F0})$ avec une tangente horizontale et une courbure négative, change de concavité à $x=1/\omega_{0F}$, puis rejoint asymptotiquement l’axe horizontal par au-dessus. En effet,

$$y_F'(x)=-y_{F0}\omega_{0F}^2x e^{-\omega_{0F}x}.$$

Le choix critique est à la limite entre un rattrapage apériodique lent et un régime oscillant. **Il faut corriger rapidement une dérive sans transporter l’outil alternativement de part et d’autre du rang.**

### Q9
> [!INDICATION]
> Transposer la définition « pour tout instant ultérieur » à une trajectoire. Pour éviter de prendre 5 % de zéro, choisir comme référence l’amplitude de la variation.

#### Solution

Pour le modèle indiciel (I.8) partant du repos, la valeur finale est $y_{F0}$. On cherche la première abscisse à partir de laquelle $|y_F-y_{F0}|$ ne dépasse plus $0{,}05y_{F0}$. Pour la réponse libre de Q8, c’est l’écart résiduel à zéro, rapporté à l’écart initial, qui doit passer sous 5 %. L’erreur normalisée a la même expression dans les deux cas.

La décroissance étant monotone, il suffit de calculer l’abscisse d’un seul franchissement. Avec $z=\omega_{0F}x$ :

$$(1+z)e^{-z}=0{,}05.$$

La racine positive est voisine de $4{,}74$ ; une lecture d’abaque arrondie à $5$ donnerait pratiquement la même distance. Comme $\omega_{0F}=K_{dF}/2$,

$$\boxed{x_{Fr5\%}\simeq\frac{9{,}49}{K_{dF}}\simeq1{,}90\ \mathrm m}$$

L’unité est le mètre, non la seconde. Les ceps sont séparés de 1 à 1,2 m : la correction demande environ 1,6 à 1,9 intervalle interceps. C’est une distance courte à l’échelle d’un rang de faible courbure. Le réglage est donc pertinent pour le guidage, sans imposer à celui-ci de réagir à chaque cep comme s’il s’agissait d’un nouveau virage.

> [!METHODE]
> La règle des « trois constantes de temps » concerne la réponse d’un premier ordre. Ici, le facteur qui multiplie l’exponentielle dans la réponse critique change la distance à 5 %.

### Q10
> [!INDICATION]
> Introduire les orientations effectives des vitesses par rapport au châssis. Dériver d’abord (I.4) sans substituer le modèle du second ordre.

> [!INDICATION]
> Après substitution dans (I.7), regrouper tous les termes contenant l’orientation effective avant. Ne remplacer le cap par les ordonnées qu’à la fin.

#### Solution

**a. Accélération spatiale.** Posons $g_i=\delta_i-\beta_i$. La dérivée de (I.4) contient deux termes : $y_F''=\theta'+g_F'$. Le sujet ne suppose pas le cap constant ; il suppose négligeable la dérivée de **la différence** $g_F$. Il reste donc $\theta'$. Par (I.6), la différence des pentes avant et arrière élimine le terme commun de cap :

$$y_F''\simeq\frac{g_F-g_R}{2L}.$$

**b. Condition imposée à la roue avant.** Au point de fonctionnement recherché, la consigne est $y_F^*=0$, mais l’écart réel $y_F$ doit être conservé dans le calcul. La commande sert précisément à le corriger. Les substitutions successives donnent

$$\begin{aligned}
0&=\frac{g_F-g_R}{2L}+K_{dF}(\theta+g_F)+K_{pF}y_F,\\
(1+2LK_{dF})g_F&=g_R-2LK_{dF}\theta-2LK_{pF}y_F,\\
(1+2LK_{dF})g_F&=g_R-(K_{dF}+2LK_{pF})y_F+K_{dF}y_R .
\end{aligned}$$

L’angle géométrique à donner à la roue est $\delta_F=\beta_F+g_F$.

**c. Grandeurs disponibles.** Dans cette boucle, $\delta_R$ est une **mesure** et non la consigne arrière. Les codeurs et les images alimentent les **estimations** $\widehat\beta_F,\widehat\beta_R$. Les ordonnées $y_F,y_R$ sont **reconstruites** à partir des deux variables de pose mesurées par vision. Si l’orientation avant suit parfaitement sa consigne, on peut écrire

$$\delta_F^*=C_1\widehat\beta_F+C_2(\delta_R-\widehat\beta_R)+C_3y_F+C_4y_R.$$

**d. Coefficients.** En notant $D=1+2LK_{dF}$ :

$$\begin{aligned}
C_1&=1,\\
C_2&=D^{-1},\\
C_3&=-(K_{dF}+2LK_{pF})D^{-1},\\
C_4&=K_{dF}D^{-1}.
\end{aligned}$$

> [!METHODE]
> Deux contrôles sont rapides. $C_3$ et $C_4$ sont en $\mathrm{m^{-1}}$ puisqu’ils multiplient des distances. Et si le robot est aligné sur le rang avec une dérive arrière déjà compensée, la consigne avant compense exactement la dérive avant.

## Partie II — Optimisation énergétique du mouvement de retrait d’une lame décavaillonneuse, choix d’un actionneur et conception de sa commande

La lame ne recule pas en translation pure : le quadrilatère articulé la fait aussi tourner. On calcule d’abord l’effet de cette rotation sur la puissance de traction, **par rapport au sol**. On dimensionne ensuite le vérin en étudiant le mouvement du mécanisme **par rapport au robot**.

**II.A — Modélisation du mouvement des lames, loi entrée-sortie et estimation de la puissance épargnée**

### Q11
> [!INDICATION]
> Suivre les quatre côtés du quadrilatère en respectant les vecteurs orientés donnés. Attention : le côté porté par la lame est défini suivant un axe des ordonnées local.

#### Solution

En partant de $O_1$, on atteint successivement $A$, $B$, $O_3$, puis on revient en $O_1$. La somme des déplacements est nulle :

$$\overrightarrow{O_1A}+\overrightarrow{AB}+\overrightarrow{BO_3}+\overrightarrow{O_3O_1}=\vec 0.$$

Dans les bases les plus naturelles pour chaque côté, cette relation s’écrit

$$-l_1\vec x_1-l_4\vec y_4+l_3\vec x_3-a\vec x_2+b\vec y_2=\vec 0.$$

Pour projeter, les bases 0 et 2 ont la même orientation. Les composantes de $\vec x_i$ sont le cosinus et le sinus de $\theta_{i0}$. Celles de $\vec y_4$, obtenues par un quart de tour, sont $-\sin\theta_{40}$ et $\cos\theta_{40}$. D’où

$$\begin{aligned}
-l_1\cos\theta_{10}+l_4\sin\theta_{40}+l_3\cos\theta_{30}-a&=0,\\
-l_1\sin\theta_{10}-l_4\cos\theta_{40}+l_3\sin\theta_{30}+b&=0.
\end{aligned}$$

Un contrôle de signe consiste à placer la lame à $\theta_{40}=0$ : le déplacement de $A$ vers $B$ doit alors avoir une composante longitudinale nulle et une composante latérale égale à $-l_4$.

### Q12
> [!INDICATION]
> Le solide 3 a une orientation inconnue mais une longueur connue. Quelle opération combine ses deux projections en faisant disparaître son orientation ?

#### Solution

Posons $U=a+l_1\cos\theta_{10}$ et $W=l_1\sin\theta_{10}-b$. En déplaçant dans chaque équation les termes autres que ceux de la barre 3 :

$$\begin{aligned}
l_3\cos\theta_{30}&=U-l_4\sin\theta_{40},\\
l_3\sin\theta_{30}&=W+l_4\cos\theta_{40}.
\end{aligned}$$

La somme des carrés des membres de gauche vaut $l_3^2$, quelle que soit la position. Dans les membres de droite, les deux carrés trigonométriques en $\theta_{40}$ se regroupent également. On obtient

$$U^2+W^2+l_4^2-l_3^2-2l_4U\sin\theta_{40}+2l_4W\cos\theta_{40}=0.$$

En identifiant avec les **deux signes moins** du sujet :

$$\begin{aligned}
f_1&=a^2+b^2+l_1^2+l_4^2-l_3^2+2al_1\cos\theta_{10}-2bl_1\sin\theta_{10},\\
f_2&=2l_4(a+l_1\cos\theta_{10}),\\
f_3&=2l_4(b-l_1\sin\theta_{10}).
\end{aligned}$$

Pour utiliser l’équation numérique écrite avec le **cosinus en premier**, il faut donc prendre $\lambda_1=f_3$, $\lambda_2=f_2$ et $\lambda_3=f_1$. C’est la position déployée qui permet de sélectionner la branche d’assemblage pertinente.

### Q13
> [!INDICATION]
> La puissance d’un glisseur s’évalue au produit scalaire de sa force et de la vitesse de son point d’application. Construire l’angle entre ces deux directions.

> [!INDICATION]
> Comparer les puissances résistantes en valeur absolue, rapportées à celle de la position de référence.

#### Solution

Le sol applique la force $-F_{\mathrm{sol}}\vec u_4$ en $B$. L’orientation de $\vec u_4$ par rapport à l’axe d’avance se compose de la rotation $\theta_{40}$ de la lame et de l’angle fixe $\alpha_4$. Avec l’approximation sur la vitesse de $B$ **par rapport à 0** on a donc

$$P_{\mathrm{sol}\to4/0}\simeq-F_{\mathrm{sol}}V_{a\max}\cos(\theta_{40}+\alpha_4).$$

La puissance est négative : le sol s’oppose à l’avance. Pour retrouver les angles malgré l’absence de trait lisible sur la courbe extraite, on utilise directement la fermeture de Q12. En millimètres, les couples $(U,W)$ valent environ $(260,48)$ pour $\theta_{10}=0{,}87$ et $(334,-64)$ pour $\theta_{10}=0{,}30$. La résolution de l’équation sur la branche déployée donne :

| Position | $\theta_{40}$ (rad, approché) | Projection $\cos(\theta_{40}+\alpha_4)$ |
|---|---:|---:|
| Déployée | voisine de 0 | 0,80 |
| Retrait moyen | 0,20 | 0,66 |

Le facteur commun $F_{\mathrm{sol}}V_{a\max}$ s’élimine si l’on compare à intensité de force identique. Avec les angles avant arrondi des projections :

$$\boxed{100\left(1-\frac{|P_{\mathrm{moyen}}|}{|P_{\mathrm{déployé}}|}\right)\simeq17\ \%}$$

Le seuil de 15 % est franchi. **La rotation de la lame diminue la composante résistante suivant l’avance.** Le pourcentage porte sur cette puissance, pas sur la consommation électrique totale du robot.

**II.B — Modélisation cinétique du mécanisme intercep et dimensionnement de l’actionneur**

### Q14
> [!INDICATION]
> Au centre d’inertie, séparer l’énergie due à la translation de ce point et celle due à la rotation du solide autour de lui.

#### Solution

Le robot est en translation uniforme : le référentiel de 2 est galiléen, et ses axes ne tournent pas par rapport à 0. La vitesse angulaire de la lame par rapport à 2 est portée par l’axe commun $\vec z_2=\vec z_4$ et sa composante vaut $\dot\theta_{40}$.

Au centre d’inertie, $\vec\sigma_{G_4,4/2}=\mathcal I_{G_4}\vec\Omega_{4/2}$. La question demande seulement la projection selon l’axe de la rotation, d’où

$$\vec\sigma_{G_4,4/2}\cdot\vec z_2=I_{zz}\dot\theta_{40}.$$

Il n’est pas nécessaire que $\vec z_2$ soit un axe principal pour écrire **cette projection**. Dans la partie de rotation de l’énergie, le produit scalaire avec $\vec\Omega_{4/2}$ sélectionne à nouveau cette même composante :

$$\boxed{T_{4/2}=\frac12 M_4\|\vec V_{G_4,4/2}\|^2+\frac12 I_{zz}\dot\theta_{40}^{\,2}}$$

### Q15
> [!INDICATION]
> Le centre d’inertie n’est pas un centre de pivot. Partir d’un point de la lame dont la vitesse se détermine aussi à l’aide d’une autre pièce.

#### Solution

Le point $A$ est commun aux solides 1 et 4 en liaison pivot. Sur 1, il est facile d’obtenir sa vitesse puisque $O_1$ est fixe par rapport à 2 :

$$\vec V_{A,1/2}=\dot\theta_{10}\vec z_2\times(-l_1\vec x_1)=-l_1\dot\theta_{10}\vec y_1.$$

Sur 4, on part de cette vitesse et on la transporte jusqu’au centre d’inertie :

$$\vec V_{G_4,4/2}=\vec V_{A,1/2}+\dot\theta_{40}\vec z_2\times\overrightarrow{AG_4}.$$

Les coordonnées de $\overrightarrow{AG_4}$ sont constantes dans la base 4 ; le produit vectoriel transforme $\vec x_4$ en $\vec y_4$ et $\vec y_4$ en $-\vec x_4$. D’où

$$\boxed{\vec V_{G_4,4/2}=-l_1\dot\theta_{10}\vec y_1+\dot\theta_{40}(x_{G_4}\vec y_4-y_{G_4}\vec x_4)}$$

> [!METHODE]
> Pour une expression vectorielle, nul besoin de développer tous les vecteurs dans une seule base. Ici, conserver les axes locaux rend visibles la contribution du déplacement de $A$ et celle de la rotation autour de $A$.

### Q16
> [!INDICATION]
> La géométrie ne dépend pas de la vitesse à laquelle on parcourt la course. Chercher une pente sur la courbe échantillonnée et vérifier quel angle doit être au dénominateur.

#### Solution

Sur la branche où on peut exprimer $\theta_{10}$ en fonction de $\theta_{40}$, la dérivation composée donne

$$\dot\theta_{10}=\frac{\mathrm d\theta_{10}}{\mathrm d\theta_{40}}\,\dot\theta_{40}.$$

Pour approcher la pente au point d’indice $i$ intérieur, on utilise la sécante entre les points $i-1$ et $i+1$. En bout de tableau, on utilise les deux premières ou les deux dernières valeurs. Le code ci-dessous conserve une valeur de $k_\theta$ par angle d’entrée du tableau `theta40`.

```python
def ktheta(theta40, theta10):
    # Tableaux NumPy sur une branche monotone, au moins deux points.
    k = 0.0 * theta40
    k[1:-1] = (theta10[2:] - theta10[:-2]) / (theta40[2:] - theta40[:-2])
    k[0] = (theta10[1] - theta10[0]) / (theta40[1] - theta40[0])
    k[-1] = (theta10[-1] - theta10[-2]) / (theta40[-1] - theta40[-2])
    return k
```

Le pas de $\theta_{10}$ est imposé par le programme, mais celui de $\theta_{40}$ ne l’est pas ; le dénominateur doit utiliser les **abscisses effectivement calculées**. Le rapport est signé : en retrait, l’angle de la barre 1 diminue alors que celui de la lame augmente. Si la courbe complète comporte plusieurs branches, il faut travailler sur la branche physique utilisée et ne pas différentier à travers un retournement.

### Q17
> [!INDICATION]
> Reprendre l’expression au centre d’inertie et y remplacer le carré de la vitesse. Quel facteur cinématique devient commun aux deux énergies ?

#### Solution

Le calcul géométrique a ramené la norme de la vitesse de $G_4$ à une seule vitesse angulaire :

$$V_G^2=d^2(\theta_{40})\dot\theta_{40}^{\,2}.$$

La partie de translation apporte donc $M_4d^2(\theta_{40})$ au coefficient inertiel, et la partie de rotation apporte $I_{zz}$. Ainsi,

$$\boxed{T_{4/2}=\frac12\big[I_{zz}+M_4d^2(\theta_{40})\big]\dot\theta_{40}^{\,2}}$$

Le coefficient entre crochets est en $\mathrm{kg\,m^2}$. C’est une inertie ramenée à l’angle $\theta_{40}$, qui peut varier avec la configuration ; ce n’est pas encore la masse ramenée à la tige du vérin.

### Q18
> [!INDICATION]
> Pour la puissance interne au vérin, utiliser la vitesse relative au point où la force est donnée. Pour la puissance du sol, identifier à nouveau le point d’application et le référentiel demandé.

> [!INDICATION]
> Transporter la vitesse calculée en $A$ jusqu’à $B$. Dans la projection sur $\vec u_4$, l’un des angles est constant et l’autre dépend du mouvement relatif de 4 et 1.

#### Solution

**Vérin.** Le vecteur $\overrightarrow{V_1V_2}$ est orienté suivant $\vec x_5$. Dans le mouvement relatif de 5 par rapport à 6, l’allongement éloigne $V_1$ de $V_2$, donc la vitesse relative de $V_1$ vaut $-\dot\lambda\vec x_5$. La somme des puissances des actions réciproques s’évalue en multipliant l’action de 6 sur 5 par cette vitesse relative. Les deux signes moins se compensent :

$$\boxed{P_{5\leftrightarrow6}=F_{\mathrm{mot}}\dot\lambda}$$

**Sol.** Cette fois le mouvement est rapporté à **2**. On ne peut donc pas réutiliser la vitesse approchée par $V_{a\max}\vec x_0$ à la Q13. En transportant sur 4,

$$\begin{aligned}
\vec V_{B,4/2}&=\vec V_{A,4/2}+\dot\theta_{40}\vec z_2\times(-l_4\vec y_4),\\
\vec V_{B,4/2}&=-l_1\dot\theta_{10}\vec y_1+l_4\dot\theta_{40}\vec x_4.
\end{aligned}$$

La projection de $\vec u_4$ sur $\vec x_4$ vaut $\cos\alpha_4$. Sa projection sur $\vec y_1$ est le sinus de l’angle allant de $\vec x_1$ à $\vec u_4$, soit $\sin(\theta_{41}+\alpha_4)$. Le produit de la vitesse par $-F_{\mathrm{sol}}\vec u_4$ donne

$$\boxed{P_{\mathrm{sol}\to4/2}=F_{\mathrm{sol}}\big[l_1\dot\theta_{10}\sin(\theta_{41}+\alpha_4)-l_4\dot\theta_{40}\cos\alpha_4\big]}$$

### Q19
> [!INDICATION]
> Pour passer d’une inertie ramenée à un angle à une masse ramenée à une course, conserver la même énergie cinétique. Quelle relation relie les deux vitesses ?

#### Solution

Les masses et inerties autres que celles de la lame sont négligées. Le membre de gauche de Q17 représente donc toute l’énergie à prendre en compte. On veut l’écrire avec la **vitesse linéaire** du vérin plutôt qu’avec la vitesse angulaire de la lame.

La relation de la figure 9 est $\dot\theta_{40}=k_\lambda(\theta_{40})\dot\lambda$. Comme la vitesse est élevée au carré dans l’énergie, le facteur de transmission l’est aussi. Par identification avec $M_{\mathrm{eq}}\dot\lambda^2/2$ :

$$\boxed{M_{\mathrm{eq}}(\theta_{40})=\big[I_{zz}+M_4d^2(\theta_{40})\big]k_\lambda^2(\theta_{40})}$$

> [!PIEGE]
> Deux rapports de transmission apparaissent dans le sujet. $k_\theta$ convertit un angle en angle ; il est sans dimension. Le facteur noté $k$ dans cette question est $k_\lambda$ : son carré convertit bien les $\mathrm{kg\,m^2}$ en $\mathrm{kg}$.

### Q20
> [!INDICATION]
> Choisir un système qui contient les deux parties du vérin et tous les solides mobiles. Le bilan de puissance évite de calculer séparément les réactions aux pivots.

> [!INDICATION]
> Distinguer l’équation avec paramètres figés de celle où la masse dépendrait encore de la course. Pour le dimensionnement, comparer les signes des contributions du sol et de l’inertie.

#### Solution

**Bilan.** On isole $\{1,3,4,5,6\}$ ; inclure la barre 3 de masse négligée rend ses liaisons avec les autres pièces mobiles internes. Le repère de 2 est galiléen. Les réactions des pivots fixes de 2 ont une puissance nulle, les inter-efforts des liaisons parfaites n’en dissipent pas, et les poids sont normaux au mouvement. Restent la puissance motrice interne du vérin et la puissance extérieure du sol. Le théorème de l’énergie cinétique donne

$$\frac{\mathrm d}{\mathrm dt}\left(\frac12M_{\mathrm{eq}}\dot\lambda^2\right)=(F_{\mathrm{mot}}-F_{\mathrm{sol}}k_p)\dot\lambda.$$

On évalue les paramètres à la configuration de dimensionnement et on les **fige**, conformément à l’énoncé. On obtient en simplifiant, puis en prolongeant la relation aux instants de vitesse nulle :

$$\boxed{F_{\mathrm{mot}}=F_{\mathrm{sol}}k_p+M_{\mathrm{eq}}\ddot\lambda}$$

**Choix de la phase.** En accélération de retrait, le moteur doit à la fois vaincre l’effort résistant et accélérer la masse équivalente. En décélération de retrait ou pendant l’accélération négative de déploiement, les contributions se retranchent. Pour $k_p\geq0$, à paramètres figés, ni $|F_{\mathrm{sol}}k_p-12M_{\mathrm{eq}}|$ ni $|F_{\mathrm{sol}}k_p-10M_{\mathrm{eq}}|$ ne dépassent $F_{\mathrm{sol}}k_p+12M_{\mathrm{eq}}$. **On dimensionne donc sur l’état 1 en accélération positive.**

**Exploitation numérique.** Avec $m=M_{\mathrm{eq}}/(100\ \mathrm{kg})$, les deux ordonnées utiles de la figure 9 sont $m$ et $k_p$. Au seuil de $5\ \mathrm{kN}$, on doit chercher la position

$$\theta_{40,\mathrm{crit}}\in\underset{\theta_{40}\ \text{sur la course utile}}{\operatorname{arg\,max}}\big[1{,}2\,m(\theta_{40})+5\,k_p(\theta_{40})\big].$$

La valeur du crochet à cette position est l’effort en **kN**. Il faut combiner deux lectures à la **même abscisse** pour obtenir un pic physique. Les traits de la figure 9 ne sont pas restitués : l’angle critique et l’effort de pic ne peuvent être annoncés. On peut néanmoins exploiter l’échelle pour sélectionner un vérin. En enveloppant chaque ordonnée par 6, haut de l’échelle graduée, on trouve

$$F_{\mathrm{enveloppe}}=(1{,}2\times6+5\times6)\ \mathrm{kN}=37{,}2\ \mathrm{kN}.$$

Cette enveloppe, sous l’hypothèse usuelle de courbes contenues dans le cadre, ne requiert pas que les deux maxima coïncident.

> [!PIEGE]
> Si l’on conservait la variation de $M_{\mathrm{eq}}$ pendant le mouvement, la dérivation de l’énergie ferait apparaître dans l’effort un terme supplémentaire $\tfrac12(\mathrm dM_{\mathrm{eq}}/\mathrm d\lambda)\dot\lambda^2$. Ce n’est pas le modèle à paramètres figés employé pour le choix du vérin et la boucle de vitesse.

### Q21
> [!INDICATION]
> Tracer mentalement la vitesse correspondant aux deux phases d’accélération constante. La hauteur et l’aire du profil testent deux colonnes différentes du tableau.

#### Solution

Pendant le premier dixième de seconde, la vitesse augmente de $12\times0{,}1=1{,}2\ \mathrm{m\,s^{-1}}$. Pendant le dixième suivant, elle revient à zéro. La course effectuée est l’aire du triangle de vitesse :

$$\Delta\lambda=\frac{0{,}2\times1{,}2}{2}\ \mathrm m=120\ \mathrm{mm}.$$

Les quatre références offrent une course suffisante. Le critère discriminant est la vitesse : il faut **1200 mm/s**, et non la vitesse moyenne du mouvement, qui n’en est que la moitié. Le vérin 3, malgré un effort admissible de $100\ \mathrm{kN}$, manque déjà de vitesse ; les deux premiers sont encore plus lents.

**Le vérin 4** permet $1400\ \mathrm{mm\,s^{-1}}$, une course de $400\ \mathrm{mm}$ et $50\ \mathrm{kN}$. Il satisfait donc simultanément la course, la vitesse et l’effort, même en retenant le majorant de Q20. La longueur fixe $\lambda_0$ n’est pas à ajouter au déplacement demandé dans le contrôle de la course.

**II.C — Commande de l’actionneur**

### Q22
> [!INDICATION]
> Commencer par les états principaux : lequel alimente le vérin en vitesse asservie, lequel le déploie, lequel coupe l’alimentation ? Suivre ensuite les sous-états qui élaborent `déploie`.

> [!INDICATION]
> Démarrer chaque temporisation à l’entrée dans l’état qui la porte. Vérifier si un autre événement fait quitter cet état avant la fin du délai.

#### Solution

L’événement « vitesse négative » concerne la **barre palpeuse**, pas la tige du vérin. Il indique un retour de la barre, interprétable comme une fin de contact avec le cep. Le passage au déploiement ne doit pas suivre le premier instant de ce retour sans vérification.

Voici le chronogramme sous forme événementielle. Le triplet de la dernière colonne donne les niveaux des trois lignes `ÉTAT 0`, `ÉTAT 1`, `ÉTAT 2`, dans cet ordre. Il remplace les abscisses de fronts illisibles dans la figure D.

| Instant ou condition | Ligne « vitesse négative » | Ligne `déploie` | Triplet des états |
|---|---|---:|---|
| Arrêt avant mise en marche | entrée indifférente | non utilisée | $(1,0,0)$ |
| `ON` avec `butée` vraie : entrée en attente | selon l’entrée | 0 | $(0,1,0)$ |
| Front de retour à $t_v$, puis maintien pendant moins de $0{,}1\ \mathrm s$ | 1 | 0 | $(0,1,0)$ |
| Interruption du retour avant la fin du délai | 0 | 0 | $(0,1,0)$ |
| Retour continu depuis $t_v$, à $t_e=t_v+0{,}1\ \mathrm s$ | 1 à l’expiration | 1 | $(0,0,1)$ |
| Déploiement jusqu’à la butée | selon l’entrée | 1 | $(0,0,1)$ |
| Butée détectée à temps, nouvelle entrée en attente | selon l’entrée | 0 | $(0,1,0)$ |
| À défaut de butée, à $t_e+0{,}25\ \mathrm s$ | selon l’entrée | pas de remise à zéro spécifiée par cet événement | $(1,0,0)$ |

Un `OFF` ou un `effort déverrouillage` provoque la sortie de la commande vers l’état 0. Un nouveau front de vitesse négative après une interruption doit être daté à nouveau : les intervalles brefs ne se cumulent pas.

**Rôle des délais.** Les $0{,}1\ \mathrm s$ filtrent un retour furtif de la barre et retardent le redéploiement, pour éviter que la lame ne rentre dans un cep encore voisin. À la vitesse maximale, le robot parcourt environ $0{,}14\ \mathrm m$ pendant ce délai. Les $0{,}25\ \mathrm s$ servent de durée limite au déploiement en boucle ouverte si l’information de fin de course n’arrive pas. On évite ainsi de poursuivre une poussée en cas de blocage ou de non-détection de butée.

**Rôle de la réversibilité.** Une coupure de courant supprime l’action motrice, mais ne suffirait pas si la transmission était mécaniquement irréversible. Ici, l’effort du sol ou d’un obstacle peut entraîner le mécanisme depuis la lame vers le vérin désalimenté. L’outil peut donc céder après détection du seuil, au lieu de rester maintenu en position de travail.

### Q23
> [!INDICATION]
> Identifier la sortie effectivement rebouclée. Compter ensuite les intégrateurs nécessaires pour suivre une rampe de cette grandeur sans erreur permanente.

> [!INDICATION]
> Deux candidats peuvent convenir au seul comptage des intégrateurs. Les départager à l’aide du polynôme caractéristique en boucle fermée.

#### Solution

La sortie rebouclée est $\dot\lambda$. L’intégrateur situé après cette sortie sur la figure 10 sert à calculer la position $\lambda$ ; **il ne compte pas dans la classe de la boucle de vitesse**. Avec un retour unitaire, la boucle ouverte vaut

$$\mathcal L(p)=C(p)\frac{K_{\mathrm{verin}}}{M_{\mathrm{eq}}p}.$$

Un gain pur ou le réseau à avance de phase proposé n’ajoute aucun intégrateur : la classe reste égale à 1. Pour une rampe de vitesse, l’erreur permanente serait finie mais non nulle. Un intégrateur pur ajouté porterait bien la classe à 2, mais laisserait deux pôles imaginaires purs en boucle fermée dans ce modèle sans frottement. On n’obtiendrait pas de retour amorti à l’équilibre.

On choisit donc le **PI**. Avec $K_i,T_i>0$ :

$$C(p)=K_i\frac{1+T_i p}{T_i p}.$$

La boucle ouverte a deux intégrateurs et un zéro. Le polynôme de la boucle fermée s’écrit

$$M_{\mathrm{eq}}T_i p^2+K_iK_{\mathrm{verin}}T_i p+K_iK_{\mathrm{verin}}.$$

Il est d’ordre deux, à coefficients strictement positifs : les pôles ont une partie réelle négative. On peut alors raisonner en régime permanent :

- pour une consigne $A/p^2$, l’erreur est $(A/p^2)/(1+\mathcal L)$. Comme la boucle ouverte se comporte en $1/p^2$ à basse fréquence, la limite de $p$ fois cette erreur est nulle ;
- pour une perturbation de force opposée au mouvement, le transfert force-vitesse est $-1/[M_{\mathrm{eq}}p(1+\mathcal L)]$. Il se comporte comme un multiple de $p$ au voisinage de zéro : une force constante ne modifie pas la vitesse finale, et une force très lentement variable est atténuée ;
- en modifiant $K_i$ on déplace la coupure en gain de la boucle ouverte ; $T_i$ permet aussi de placer le zéro qui apporte l’amortissement.

Les critères demandés sont compatibles avec ce correcteur. Le réglage mécanique du palpeur reste nécessaire : une boucle de vitesse précise exécute la consigne, mais ne décide pas à elle seule où commence le retrait.

## Partie III — Synthèse

Les angles de dérive décrivent la perturbation ; les braquages décrivent la réaction du robot ; l’écart $y_{G_2}$ permet de juger le résultat. Ces trois lectures ne sont pas interchangeables. Dans l’extrait fourni, les échelles des figures 11 et 12 subsistent, mais pas les courbes nécessaires à une mesure précise des pics ou des pentes.

### Q24
> [!INDICATION]
> Comparer chaque angle de roue à la dérive du **même** essieu. Que devrait devenir la direction de la vitesse réelle lorsque le suivi du rang est établi ?

#### Solution

Si $\beta_F$ est nul, la vitesse avant est dirigée suivant la roue avant. Si $\beta_F$ devient non nul, le train avant dérive latéralement : l’axe de roulement et la direction du déplacement réel font un angle. Le raisonnement est le même à l’arrière. Une augmentation, une stabilisation ou une diminution d’un angle de dérive traduit respectivement un ripage angulaire qui augmente, se maintient ou diminue. Une dérive nulle renseigne sur la direction de la vitesse, pas sur un éventuel patinage longitudinal.

Pour décider si le robot réagit dans le bon sens, revenons à l’équation spatiale :

$$\delta_i-\beta_i=y_i'-\theta.$$

Dans le régime recherché, le robot est presque parallèle au rang et les ordonnées changent peu ; le second membre est alors petit. **Le braquage doit donc évoluer comme la dérive du même train : même signe, variations voisines, amplitude voisine.** C’est ainsi que la direction *réelle* de déplacement reste proche du rang. Une différence entre les deux dérives peut nécessiter deux commandes différentes.

Les angles de la figure 11 sont présentés sur une échelle de quelques degrés. On s’attend à un écart transitoire entre les signaux : les dispositifs d’orientation ne sont pas instantanés, leur constante de temps est voisine de $0{,}2\ \mathrm s$. À $5\ \mathrm{km\,h^{-1}}$, cela correspond à une distance caractéristique de suivi d’environ $0{,}28\ \mathrm m$. Ce comportement de compensation est conforme à l’objectif. On ne peut en revanche ni dater les phases de glissement ni mesurer un retard effectif entre les tracés dans la transcription de la figure 11.

> [!PIEGE]
> « Compenser » ne signifie pas $\delta_i=-\beta_i$. Avec la convention de l’énoncé, c’est la **différence** des deux angles qui entre dans la direction du déplacement.

### Q25
> [!INDICATION]
> Séparer trois vérifications : amplitude des angles, variation de la différence d’angles négligée à Q10, écart de position par rapport à la tolérance. Vérifier les unités de chaque axe.

> [!INDICATION]
> Pour conclure sur le désherbage, distinguer ce qui est validé par la simulation de guidage de ce qui doit encore être assuré par le réglage de l’outil.

#### Solution

**1. Linéarisation des angles.** Les graduations de la figure 11 vont jusqu’à un ordre de grandeur de $3^\circ$ pour les dérives et les braquages. La figure 12 présente le cap sur une échelle de l’ordre de $0{,}1^\circ$, contre une limite de modèle de $7^\circ$. Pour situer quantitativement la précision d’une linéarisation, à $3^\circ$, soit environ $0{,}0524\ \mathrm{rad}$,

$$\begin{aligned}
1-\cos(3^\circ)&\simeq1{,}37\times10^{-3},\\
\frac{|0{,}05236-\sin(3^\circ)|}{0{,}05236}&\simeq4{,}6\times10^{-4}.
\end{aligned}$$

Les échelles sont donc cohérentes avec des cosinus pris égaux à 1 et des sinus pris égaux aux angles en radians. Le fait que les braquages compensent les dérives rend en outre les orientations effectives petites en régime de suivi. Les graduations ne sont toutefois pas des relevés des extrema individuels.

**2. Lenteur des variations.** La trajectoire de référence simulée est droite, ce qui satisfait l’hypothèse géométrique. Pour la simplification dynamique de Q10, la quantité à vérifier est la variation spatiale de $g_F=\delta_F-\beta_F$. Sur les tracés d’origine, il faudrait relever, en particulier dans les zones de variation rapide,

$$\frac{g_F(x_2)-g_F(x_1)}{x_2-x_1}$$

en radians par mètre et apprécier le terme ainsi négligé dans $y_F''=\theta'+g_F'$. Deux courbes qui varient ensemble peuvent donner une faible dérivée de leur différence. Inversement, une petite amplitude sur un graphique de 60 m ne prouve pas que la pente est petite en tout point. **Cette vérification locale ne peut pas être chiffrée avec les seules graduations.**

**3. Précision du guidage.** Les graduations visibles pour le déplacement vont de $-4$ à $+2$ en **mm**. L’ordre de grandeur représenté est de quelques millimètres ; la tolérance est de $20\ \mathrm{mm}$ de chaque côté. Une excursion de 4 mm, par exemple, ne représente qu’un cinquième de la limite. Pour des courbes contenues dans ce cadre, **l’exigence 1.1.3 est respectée dans le cas simulé**. Cela appuie le réglage $K_{dF}=5\ \mathrm{m^{-1}}$, $K_{pF}=6{,}25\ \mathrm{m^{-2}}$ et le choix arrière $K_{dR}=1$ du sujet. Ce n’est pas une certification pour toute pente ou tout sol.

**4. Fonction de désherbage.** Avec un recouvrement réglé à $4\ \mathrm{cm}$, cette tenue du milieu du robot permet de conserver le travail sous le rang. La partie II apporte ce que la simulation du châssis ne montre pas : l’actionneur a la vitesse nécessaire pour le retrait, le PI peut suivre la consigne issue du palpeur et le pilotage prévoit un déverrouillage en cas de surcharge. **Avec le réglage du palpeur et de l’outil, l’ensemble est donc apte au désherbage envisagé à $5\ \mathrm{km\,h^{-1}}$ dans les conditions étudiées.** L’écart entre lame et cep ne se lit pas sur la courbe de $y_{G_2}$.

## Bilan

- **Guidage :** utiliser la somme des ordonnées pour la translation et leur différence pour le cap. Distinguer ensuite trois angles : orientation du châssis, braquage de roue et direction de la vitesse réelle.
- **Automatique spatiale :** un modèle d’ordre deux garde sa forme canonique, mais son échelle de réponse est une longueur. Les $1{,}9\ \mathrm m$ obtenus se comparent à l’espacement des ceps.
- **Mécanique :** fermer la chaîne en vecteurs avant de projeter ; éliminer un angle intermédiaire en conservant une longueur ; employer le bon référentiel pour convertir une force en puissance.
- **Dimensionnement :** ramener l’énergie au mouvement du vérin, puis vérifier séparément effort, vitesse et course. Ici, c’est la vitesse demandée qui élimine trois références sur quatre.
- **Validation :** une classe de boucle ne suffit pas sans stabilité, et une bonne précision de guidage ne suffit pas sans évitement de l’obstacle. Chaque conclusion doit être rattachée à la grandeur effectivement contrôlée.
