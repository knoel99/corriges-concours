# X-ENS MP — Physique 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

**La dynamique de l’Univers** part d’un problème de mesure. En observant une galaxie aujourd’hui, on reçoit une lumière qui en est partie bien plus tôt. Que peut-on apprendre sur l’expansion entre ces deux dates ? Les 29 questions progressent en six parties.

- **Partie 1 (Q1 à Q4).** Passer du décalage des raies d’une galaxie proche à un taux d’expansion.
- **Partie 2 (Q5 à Q14).** Utiliser le théorème de Gauss puis la conservation de l’énergie mécanique pour décider si l’expansion peut s’arrêter.
- **Partie 3 (Q15 et Q16).** Comparer la matière inventoriée à la densité critique et préciser le sens de la densité dans le modèle suivant.
- **Partie 4 (Q17 à Q20).** Utiliser le premier principe sur une sphère qui grandit avec l’Univers.
- **Partie 5 (Q21 à Q24).** Relier pression et dilution du rayonnement, puis calculer l’accélération.
- **Partie 6 (Q25 à Q29).** Déduire deux distances d’une mesure de flux et de spectre, puis interpréter l’accélération observée.

**Gestion des quatre heures.** Sans calculatrice, garder les rapports exacts jusqu’à l’application numérique, demandée à un chiffre significatif. On peut consacrer 20 minutes à la cinématique, 80 minutes à la gravitation, 50 minutes aux parties 3 à 5, puis 75 minutes à la dernière partie. Il reste alors 15 minutes pour revoir les signes, les unités et les sous-questions.

La difficulté se concentre en Q14 et Q25 à Q27. En cas de blocage, les relations (5), (6), (8) et (9) fournies par le sujet permettent de reprendre le raisonnement. Q2, Q4, Q15, Q19, Q21 et Q28 font appel à des calculs courts.

**Notations.** On conserve la normalisation arbitraire $a_0$ du facteur d’échelle. Les grandeurs d’indice $0$ sont évaluées à la date présente $t_0$. Dans les questions sur l’âge, $T_0$ désigne une durée. Le sujet réutilise ensuite ce symbole pour la température actuelle du fond diffus.

## Partie 1 — Hubble : l’Univers est en expansion

La première partie distingue la vitesse relative de deux galaxies et le taux d’expansion commun à toutes. On se place ici dans l’approximation classique demandée pour les objets proches.

**Rappel de cours.** Une onde monochromatique de fréquence $f$ a pour période $1/f$. À la célérité $c$, une crête parcourt une longueur d’onde pendant une période. Il faut préciser à chaque fois quel observateur mesure cette période.

### Q1

> [!INDICATION]
> Choisir l’origine des temps à la première émission. Dessiner deux trajets aboutissant en O et marquer la position de la source au départ de chacun.

> [!INDICATION]
> Pour chaque impulsion, ajouter la durée du trajet à la date de départ. Reprendre la différence des dates d’arrivée pour deux crêtes d’une onde.

#### Solution

**a)** À la première émission, prise pour origine des temps, la galaxie se trouve à la distance $r$. À la seconde, elle se trouve à la distance $r+vT$. Les dates de réception sont donc $r/c$ et $T+(r+vT)/c$. Leur différence sépare le temps entre les départs et le retard de propagation supplémentaire.

$$T'=T+\frac{(r+vT)-r}{c}$$

En simplifiant, on trouve

$$\boxed{T'=T\left(1+\frac vc\right)}$$

**b)** Deux crêtes successives jouent le rôle des deux impulsions. Comme $\lambda=cT$ et $\lambda'=cT'$, on obtient

$$\boxed{\lambda'\simeq\lambda\left(1+\frac vc\right)}$$

Le calcul classique identifie les temps de la source et de l’observateur. Pour la lumière, ce résultat vaut au premier ordre en $v/c$, pour une source proche en mouvement radial pratiquement uniforme avec $v\ll c$.

**c)** En retranchant $\lambda$ puis en divisant par $\lambda$, on trouve

$$\boxed{z\simeq\frac vc}$$

L’éloignement donne bien un décalage vers le rouge.

> [!PIEGE]
> La seconde impulsion quitte une source qui a changé de position. Une fois émise, chaque impulsion voyage à la célérité $c$ dans le référentiel de réception. Le déplacement de la source intervient dans la longueur des trajets. Il faut garder la même célérité pour les deux impulsions.

### Q2

> [!INDICATION]
> Partir de la loi de Hubble. Convertir séparément le kilomètre et le mégaparsec en mètres avant de simplifier les unités.

#### Solution

**a)** Puisque $H_0$ est le rapport d’une vitesse à une longueur,

$$\boxed{[H_0]=\mathsf T^{-1}}$$

**b)** Un mégaparsec vaut $3{,}09\times10^{22}\,\mathrm m$. La conversion donne

$$H_0=\frac{70\times10^3}{3{,}09\times10^{22}}\,\mathrm{s^{-1}}$$

$$\boxed{H_0\simeq2\times10^{-18}\,\mathrm{s^{-1}}}$$

> [!METHODE]
> Conserver la fraction de conversion de $H_0$ sur le brouillon. En Q11, l’erreur relative due à un arrondi prématuré est amplifiée par le passage au carré.

### Q3

> [!INDICATION]
> Écrire dans le même référentiel la loi de Hubble pour A puis pour le nouvel observateur. Utiliser la composition des vitesses.

#### Solution

À un même instant, on retranche les vitesses de deux galaxies entraînées par l’expansion, les axes restant parallèles.

$$\vec v_{A/O'}=\vec v_{A/O}-\vec v_{O'/O}$$

$$\vec v_{A/O'}=H_0\left(\overrightarrow{OA}-\overrightarrow{OO'}\right)$$

$$\boxed{\vec v_{A/O'}=H_0\overrightarrow{O'A}}$$

**La loi est identique en tout point et dans toute direction.** Elle ne désigne aucun centre privilégié.

> [!PIEGE]
> Soustraire les normes des vitesses supposerait les trois points alignés. La relation de Chasles s’applique, elle, à tout triangle formé par les galaxies.

### Q4

> [!INDICATION]
> Identifier ce qui reste fixe lorsqu’on suit la même galaxie sur la figure 2. Dériver son vecteur position.

#### Solution

La coordonnée comobile $\vec\chi$ est constante. La dérivée de $\vec r=a\vec\chi$ est donc $\dot{\vec r}=\dot a\vec\chi$. En identifiant avec la loi (2), on obtient

$$\boxed{H(t)=\frac{\dot a(t)}{a(t)}}$$

> [!METHODE]
> Distinguer une dérivée d’un taux de variation relatif. Multiplier $a$ par une constante modifie sa dérivée, mais laisse son taux relatif inchangé. C’est un moyen de vérifier qu’un résultat observable est indépendant de la normalisation.

## Partie 2 — Évolution du paramètre d’échelle $a(t)$ en cosmologie newtonienne

On suit une galaxie déterminée. La difficulté est de choisir la sphère sur laquelle calculer le champ, puis de reconnaître ce qui se conserve quand cette sphère se dilate.

**Rappel de cours.** Le théorème de Green-Ostrogradski transforme une équation locale en une relation de flux sur une surface fermée $S$ qui borde le volume $V$. La normale est orientée vers l’extérieur.

$$\iint_S \vec g\cdot\mathrm d\vec S=\iiint_V\vec\nabla\cdot\vec g\,\mathrm dV$$

La symétrie sert ensuite à extraire du flux la composante normale du champ. Elle doit être établie avant cette opération.

### Q5

> [!INDICATION]
> Partir du champ d’une masse ponctuelle. Quel est son flux à travers une sphère centrée sur la masse ? Quelle propriété traduit l’existence d’un potentiel ?

#### Solution

Le champ newtonien dérive d’un potentiel, donc son rotationnel est nul. Une masse ponctuelle $M$ produit à la distance $r$ une composante radiale $-GM/r^2$. Le flux sortant sur une sphère centrée sur elle vaut donc $-4\pi GM$. Par superposition, le théorème de Gauss relie le flux à la masse intérieure avec le même coefficient. On obtient les équations locales

$$\boxed{\vec\nabla\times\vec g=\vec 0}$$

$$\boxed{\vec\nabla\cdot\vec g=-4\pi G\rho}$$

### Q6

> [!INDICATION]
> Exploiter la symétrie autour de O avant de choisir une surface de Gauss. Distinguer la masse qui crée le champ de la masse qui le subit.

> [!INDICATION]
> Calculer le flux sur la sphère qui passe par A. Exprimer ensuite position et accélération à l’aide d’un même vecteur comobile.

#### Solution

Avec la coupure sphérique à grande distance admise par l’énoncé, la symétrie impose $\vec g=g_r(r,t)\vec e_r$. Sur la sphère centrée en O passant par A, le théorème de Gauss donne

$$4\pi r^2g_r=-4\pi G M_r$$

$$M_r=\frac{4\pi}{3}\rho r^3$$

Le produit scalaire avec la normale sortante conserve le signe de $g_r$. Les deux égalités donnent donc

$$g_r=-\frac{4\pi G}{3}\rho r$$

Les couches extérieures ne contribuent pas au champ en A. Pour chacune de ces couches, le flux à travers la sphère de rayon $r$ est nul et la composante radiale du champ est constante sur cette sphère. Dans le référentiel supposé galiléen, la masse $m$ se simplifie dans la deuxième loi de Newton. On en déduit

$$\boxed{\ddot{\vec r}=-\frac{4\pi G}{3}\rho\,\vec r}$$

Comme $\ddot{\vec r}=\ddot a\vec\chi$ pour la galaxie suivie,

$$\boxed{\ddot a=-\frac{4\pi G}{3}\rho a}$$

> [!METHODE]
> Une vérification rapide consiste à suivre les puissances de $r$. La masse contenue dans la sphère croît comme le cube du rayon, tandis que l’aire croît comme son carré. À densité uniforme, le champ doit donc s’annuler au centre et croître linéairement en module.

### Q7

> [!INDICATION]
> Suivre une galaxie située sur le bord de la sphère. Comparer sa vitesse radiale à celle de la frontière, puis écrire le bilan de masse.

#### Solution

La sphère de rayon $a(t)\chi$ accompagne le mouvement des galaxies. Aucune ne traverse sa frontière. En l’absence de création ou de perte de masse, **la masse intérieure $M_r$ reste constante**.

$$M_r=\frac{4\pi}{3}\chi^3\rho(t)a^3(t)$$

En comparant à l’instant présent,

$$\boxed{\rho(t)=\rho_0\left(\frac{a_0}{a(t)}\right)^3}$$

> [!PIEGE]
> Une sphère de rayon physique fixé serait traversée par les galaxies. Bien identifier les points de la frontière que l’on suit avant de conserver la quantité de matière qu’elle délimite.

### Q8

> [!INDICATION]
> Éliminer la densité instantanée entre Q6 et Q7. Chercher un facteur qui transforme le produit avec l’accélération en dérivée d’un carré.

> [!INDICATION]
> Pour interpréter la constante, reconstituer l’énergie cinétique de la galaxie à partir de sa vitesse radiale. Appliquer le même facteur à l’autre terme.

#### Solution

Posons $C=8\pi G\rho_0a_0^3/3$. Les deux questions précédentes donnent $\ddot a=-C/(2a^2)$. En multipliant par $2\dot a$, on obtient

$$2\dot a\ddot a=-C\frac{\dot a}{a^2}$$

Le membre de gauche est la dérivée de $\dot a^2$. À droite, la dérivée de $1/a$ contient déjà le signe moins. En ramenant les deux dérivées à gauche, il reste

$$\frac{\mathrm d}{\mathrm dt}\left(\dot a^2-\frac C a\right)=0$$

$$\boxed{K=\dot a^2-\frac{8\pi G}{3}\frac{\rho_0a_0^3}{a}}$$

Le mouvement est radial, avec $\dot r=\chi\dot a$. Multiplier le premier terme par $m\chi^2/2$ redonne l’énergie cinétique. Pour le second terme, on utilise $r=a\chi$ et la masse de Q7.

$$\frac{m\chi^2C}{2a}=\frac{Gm}{r}\,\frac{4\pi}{3}\rho_0a_0^3\chi^3$$

On obtient ainsi

$$\boxed{\frac{m\chi^2}{2}K=\frac12m\dot r^2-\frac{GmM_r}{r}}$$

Le premier terme est l’énergie cinétique de A, le second son énergie potentielle effective dans le champ de la masse intérieure, avec zéro à l’infini. **$K$ a le signe de l’énergie mécanique de ce mouvement radial.**

> [!METHODE]
> Pour passer d’une constante du mouvement à une énergie, commencer par les dimensions. Ici $a$ est sans dimension, donc $K$ a la dimension d’une fréquence au carré. Le facteur de conversion en joules doit apporter une masse et une longueur au carré.

### Q9

> [!INDICATION]
> Évaluer l’intégrale première à deux dates, dont aujourd’hui. À quelle grandeur mesurée peut-on relier la dérivée du facteur d’échelle aujourd’hui ?

#### Solution

Avec $\dot a_0=H_0a_0$, l’évaluation de la constante à l’instant présent donne

$$K=a_0^2\left(H_0^2-\frac{8\pi G}{3}\rho_0\right)$$

En divisant l’égalité de Q8 par $a^2$ et en substituant cette valeur, on obtient l’équation (3).

$$\boxed{\frac{\dot a^2}{a^2}-\frac{8\pi G}{3}\rho_0\frac{a_0^3}{a^3}=\frac{a_0^2}{a^2}\left(H_0^2-\frac{8\pi G}{3}\rho_0\right)}$$

### Q10

> [!INDICATION]
> Dans le vide, repartir de l’équation du second ordre. Fixer les constantes d’intégration avec la valeur et la pente actuelles.

> [!INDICATION]
> Tracer la droite ainsi obtenue. Distinguer l’abscisse de son intersection avec l’axe du temps de l’intervalle séparant cette date du présent.

#### Solution

Pour $\rho_0=0$, l’accélération est nulle. La dérivée $\dot a$ garde sa valeur présente $H_0a_0$, d’où

$$\boxed{a(t)=a_0\left[1+H_0(t-t_0)\right]}$$

L’extrapolation vers le passé annule toutes les distances entre points comobiles à la date

$$\boxed{t'=t_0-\frac{1}{H_0}}$$

C’est l’origine de l’expansion dans ce modèle. Dans le vide strict, cette annulation du facteur d’échelle n’entraîne aucune divergence de la densité de matière.

On en déduit l’âge $T_0=t_0-t'$ d’un Univers vide, qui donne aussi la limite pour un Univers quasi vide.

$$\boxed{T_0=\frac{1}{H_0}}$$

Pour calculer sans machine, l’équivalence fournie à la fin du sujet permet de travailler directement en années. On remplace le mégaparsec par un million de parsecs. Avec cette équivalence approchée,

$$T_0\simeq\frac{10^6}{70\times10^{-6}}\,\mathrm{ans}$$

L’arrondi à un seul chiffre significatif donne

$$\boxed{T_0\simeq1\times10^{10}\,\mathrm{ans}}$$

> [!PIEGE]
> Le paramètre de Hubble évolue même lorsque $\dot a$ est constant. Imposer $H(t)=H_0$ à toute époque conduirait à une exponentielle, incompatible avec l’accélération nulle trouvée dans ce modèle.

### Q11

> [!INDICATION]
> Étudier le signe de l’expression de $\dot a^2$ lorsque le facteur d’échelle croît. Quel terme subsiste à très grande échelle ?

> [!INDICATION]
> Une fois une borne supérieure trouvée pour $a$, revenir à l’accélération pour exclure une approche asymptotique du maximum. Pour l’interprétation, comparer les masses dans un mètre cube.

#### Solution

D’après Q8, $\dot a^2=K+C/a$. Si $K<0$, ce carré ne peut rester positif ou nul que pour $a\leq C/(-K)$. D’après Q9, ce cas correspond à $\rho_0>\rho_c$, avec

$$\boxed{\rho_c=\frac{3H_0^2}{8\pi G}}$$

Pendant l’expansion, l’accélération reste négative et son module est au moins $C/(2a_{\max}^2)$, où $a_{\max}=C/(-K)$. La vitesse s’annule donc en temps fini et change de signe.

Pour l’application numérique, on peut garder $\pi$ sous forme littérale jusqu’à la dernière division. En unités SI, la substitution donne

$$\rho_c=\frac{3}{8\pi\times6{,}67\times10^{-11}}\left(\frac{70\times10^3}{3{,}09\times10^{22}}\right)^2\mathrm{kg\,m^{-3}}$$

On arrondit seulement les résultats finaux.

$$\boxed{\rho_c\simeq9\times10^{-27}\,\mathrm{kg\,m^{-3}}}$$

$$\frac{\rho_c}{m_p}\simeq5\,\mathrm{m^{-3}}$$

Cette densité moyenne correspond à la masse de **quelques protons par mètre cube**.

> [!METHODE]
> Une borne sur la position ne suffit pas à prouver un demi-tour en temps fini. Une borne strictement négative sur l’accélération permet de comparer la vitesse à une droite décroissante qui coupe l’axe du temps.

### Q12

> [!INDICATION]
> Remplacer la densité dans la constante de Q9, puis choisir le signe de la racine à partir de l’observation de Hubble.

> [!INDICATION]
> Regrouper la puissance de $a$ avec $\dot a$ pour reconnaître la dérivée d’une puissance. Comparer ensuite la date d’annulation à celle de Q10.

#### Solution

À la densité critique, $K=0$. Sur la branche en expansion, on prend la racine positive de l’équation de Q8.

$$a^{1/2}\dot a=H_0a_0^{3/2}$$

Le membre de gauche est la dérivée de $2a^{3/2}/3$. L’intégration entre $t_0$ et $t$ donne

$$\frac23\left(a^{3/2}-a_0^{3/2}\right)=H_0a_0^{3/2}(t-t_0)$$

On divise par $2a_0^{3/2}/3$ et on isole $(a/a_0)^{3/2}$ avant d’élever à la puissance $2/3$.

$$\boxed{a(t)=a_0\left[1+\frac32H_0(t-t_0)\right]^{2/3}}$$

Le crochet s’annule à l’origine de l’expansion. L’âge actuel est donc

$$\boxed{T_0=\frac{2}{3H_0}}$$

$$\boxed{T_0\simeq9\times10^9\,\mathrm{ans}}$$

> [!METHODE]
> Pour contrôler la solution, évaluer le facteur d’échelle puis sa dérivée au présent. Vérifier aussi que le temps obtenu est plus court que celui de l’expansion uniforme à même pente actuelle.

### Q13

> [!INDICATION]
> Changer les deux variables à la fois. En dérivant $a_0x(H_0t)$ par rapport à $t$, quel facteur introduit la dérivation d’une composée ?

#### Solution

Posons $x=a/a_0$, $\tau=H_0t$ et $\Omega_0=\rho_0/\rho_c$. La dérivée temporelle de $a$ vaut $a_0H_0\,\mathrm dx/\mathrm d\tau$. Après multiplication de (3) par $x^2/H_0^2$, il vient

$$\boxed{\left(\frac{\mathrm dx}{\mathrm d\tau}\right)^2=1-\Omega_0+\frac{\Omega_0}{x}}$$

À $\tau_0=H_0t_0$, le facteur réduit et sa dérivée par rapport à $\tau$ valent tous deux 1.

### Q14

> [!INDICATION]
> Examiner le domaine où le carré de la vitesse est positif ou nul. Traiter à part le cas où seule la limite à l’infini pourrait annuler la vitesse.

> [!INDICATION]
> Au point de retournement, utiliser le signe de l’accélération. Pour comparer les durées de chaque côté du maximum, regarder le module de la vitesse pour une même valeur de $a$.

> [!INDICATION]
> Lire la légende de l’axe horizontal de la figure 3. Repérer, pour chaque courbe, l’intervalle séparant son premier zéro du présent. Que vaut la pente actuelle commune ?

#### Solution

**a)** Le signe de $K$ est celui de $1-\Omega_0$. Si $\Omega_0<1$, la vitesse d’expansion reste minorée par une constante positive. Pour $\Omega_0=1$, la solution de Q12 croît encore indéfiniment. L’Univers est donc **ouvert pour $\Omega_0\leq1$** au sens de l’énoncé. L’énergie mécanique de A est positive ou nulle, avec vitesse asymptotique nulle au seuil.

Si $\Omega_0>1$, l’énergie est négative. La galaxie est liée et **l’Univers est fermé**. En annulant le membre de droite de Q13, on obtient

$$\boxed{x_{\max}=\frac{\Omega_0}{\Omega_0-1}}$$

On peut contrôler la formule sur la courbe pointillée de la figure 3. Pour $\Omega_0=3$, le sommet est à mi-hauteur entre les graduations 1 et 2, en accord avec la valeur exacte $3/2$.

**b)** Au maximum atteint à $t_m$, la vitesse est nulle et l’accélération strictement négative. La contraction commence. Le changement $t\mapsto 2t_m-t$ change le signe de $\dot a$ et préserve son carré dans (3). Il préserve aussi l’équation de Q6 avec la densité de Q7.

À chaque valeur de $a$ sous le maximum, les vitesses de montée et de descente sont donc opposées, de même module $\sqrt{K+C/a}$. Le temps pour parcourir un même intervalle d’échelle est identique dans les deux sens. Ainsi, pour toute durée $s$ mesurée depuis le maximum et avant la singularité,

$$\boxed{a(t_m+s)=a(t_m-s)}$$

Entre $a=0$ et aujourd’hui, la durée est finie. En effet, sur $0<x\leq1$, la vitesse réduite d’expansion vaut au moins 1 d’après Q13. Si $t'$ est la date initiale, le retour à zéro se produit donc à la date future

$$\boxed{t''=2t_m-t'}$$

La densité diverge alors comme $a^{-3}$.

**c)** D’après Q6, pour toute densité de matière strictement positive et tant que $a>0$,

$$\boxed{\ddot a<0}$$

L’attraction gravitationnelle ralentit l’expansion, même si elle ne suffit pas à l’arrêter. Dans le vide, $\ddot a=0$.

**d)** La figure 3 porte en abscisse $H_0(t-t_0)$. La distance horizontale de l’origine au premier zéro de chaque courbe mesure donc $H_0T_0$. Les zéros se rapprochent du présent lorsque la densité augmente.

Pour la courbe en pointillés, on retient le zéro de gauche. La courbe en trait plein permet de contrôler l’échelle du graphique puisque l’âge réduit exact de l’Univers critique est $2/3$.

Les lectures approchées de l’âge réduit, à un chiffre significatif, sont les suivantes.

- Pour $\Omega_0=0$, la droite en tirets donne $H_0T_0=1$.
- Pour $\Omega_0=0{,}5$, la courbe en traits mixtes donne $H_0T_0\simeq0{,}8$.
- Pour $\Omega_0=1$, la courbe en trait plein donne $H_0T_0\simeq0{,}7$.
- Pour $\Omega_0=3$, la courbe en pointillés donne $H_0T_0\simeq0{,}5$.

En séparant les variables sur la branche croissante de Q13, on retrouve cette dépendance.

$$H_0T_0=\int_0^1\frac{\mathrm dx}{\sqrt{1+\Omega_0(1/x-1)}}$$

Pour $0<x<1$, l’intégrande décroît avec $\Omega_0$. **À $H_0$ fixé, plus l’Univers est dense, plus son âge estimé est court.** Un freinage plus fort implique une expansion passée plus rapide pour aboutir à la même vitesse présente.

> [!PIEGE]
> Au sommet, une équation portant sur une vitesse au carré laisse le choix du signe après l’arrêt. L’accélération issue de la dynamique lève l’ambiguïté. Sur la figure, le zéro situé à droite du présent ne sert donc pas à mesurer l’âge actuel.

## Partie 3 — De quoi est constitué l’Univers ?

La masse détectée par ses effets gravitationnels inclut de la matière qui n’émet pas de lumière visible. On classe les constituants selon leur comportement pendant l’expansion, puis on introduit le rayonnement dans l’équation d’évolution.

**Rappel de cours.** Pour des populations qui occupent le même volume, les masses s’ajoutent. Les masses volumiques s’ajoutent donc aussi. Cette propriété se conserve lorsque l’on rapporte toutes les densités à une référence commune.

## 3.1 — La matière baryonique et la matière noire

### Q15

> [!INDICATION]
> Les deux densités réduites ont le même dénominateur et suivent la même loi de dilution. Combiner leurs contributions avant d’appliquer le critère de Q14.

#### Solution

Les deux composantes se comportent comme de la matière non relativiste. Leurs contributions s’ajoutent.

$$\Omega_M=\Omega_B+\Omega_{\mathrm{DM}}$$

Avec les valeurs $0{,}05$ et $0{,}26$ du sujet,

$$\boxed{\Omega_M\simeq0{,}3}$$

Cette valeur est inférieure à 1. **L’Univers contenant uniquement ces deux composantes est ouvert** d’après Q14.

> [!PIEGE]
> Le critère de Q14 utilise le modèle de matière seule. Il faudra reprendre le calcul de l’accélération quand d’autres composantes entreront dans le bilan.

### Q16

> [!INDICATION]
> Reprendre la constante de Q8. Isoler un quotient qui représente la densité au temps courant grâce à Q7.

#### Solution

La conservation de la masse en Q7 donne $\rho_0a_0^3/a=\rho(t)a^2$. En reportant dans Q8 et en divisant par $a^2$, on retrouve (5).

$$\boxed{\frac{\dot a^2}{a^2}=\frac{8\pi G}{3}\rho(t)+\frac K{a^2}}$$

## 3.2 — Influence de la matière relativiste et du rayonnement sur l’équation de Friedmann-Lemaître

Pour la suite, l’énoncé conserve la forme (5) et y introduit la densité totale d’énergie divisée par $c^2$. Le terme $K/a^2$ est alors lié à la courbure de l’espace.

## Partie 4 — Thermodynamique de l’Univers

Pourquoi une loi de dilution renseigne-t-elle sur une pression ? On revient à l’énergie contenue dans un volume dont la frontière suit l’expansion.

**Rappel de cours.** Pour un système fermé, on compte positivement l’énergie reçue. En négligeant les variations d’énergie mécanique macroscopique dans le bilan interne, le premier principe s’écrit

$$\mathrm dU=\delta Q+\delta W$$

L’adiabaticité impose $\delta Q=0$. La pression extérieure intervient encore par le travail des forces de contact. L’équilibre local permet d’utiliser la pression du fluide à la frontière.

### Q17

> [!INDICATION]
> Choisir pour système le contenu de la sphère comobile. Appliquer le premier principe à une énergie totale et déterminer le signe du travail reçu en expansion.

> [!INDICATION]
> Développer la différentielle du produit de la densité d’énergie par le volume. Il reste à écrire le taux de variation relatif du volume.

#### Solution

Le volume comobile $V=4\pi a^3\chi^3/3$ contient l’énergie interne $U=uV$. L’évolution est adiabatique. À l’équilibre mécanique local, le seul travail reçu est celui des forces de pression. Le premier principe s’écrit

$$\mathrm d(uV)=-P\,\mathrm dV$$

En expansion, le fluide pousse sur son voisinage. Pour une pression positive, il cède donc de l’énergie. En développant le produit, on fait apparaître à la fois la variation de densité et la variation de volume.

$$V\,\mathrm du+u\,\mathrm dV=-P\,\mathrm dV$$

En divisant par $\mathrm dt$ et en regroupant, on obtient

$$V\dot u+(u+P)\dot V=0$$

Or $\dot V/V=3\dot a/a$, donc

$$\boxed{\dot u+3\frac{\dot a}{a}(u+P)=0}$$

> [!PIEGE]
> Un milieu qui se dilate peut perdre de l’énergie par travail même si aucun transfert thermique n’a lieu. On développe le produit $uV$ avant de passer aux densités.

### Q18

> [!INDICATION]
> Convertir la densité d’énergie en densité de masse jusque dans le terme dérivé. Vérifier que la pression et le terme auquel on l’ajoute ont été ramenés à la même unité.

#### Solution

L’équivalence masse-énergie donne $u=\rho c^2$. La célérité $c$ étant constante, on divise la relation de Q17 par $c^2$ pour obtenir (6).

$$\boxed{\dot\rho+3\frac{\dot a}{a}\left(\rho+\frac{P}{c^2}\right)=0}$$

> [!METHODE]
> Un pascal équivaut à un joule par mètre cube. Cette identité explique pourquoi on peut additionner une pression et une densité d’énergie. Elle permet aussi de repérer une puissance de $c$ manquante.

### Q19

> [!INDICATION]
> Dériver à coordonnée comobile fixée la quantité conservée en Q7, appliquée à la seule matière non relativiste.

#### Solution

La masse de matière non relativiste se conserve dans le volume comobile. En dérivant $\rho_Ma^3=\rho_{M0}a_0^3$, on obtient

$$a^3\dot\rho_M+3a^2\dot a\,\rho_M=0$$

$$\boxed{\dot\rho_M=-3\frac{\dot a}{a}\rho_M}$$

### Q20

> [!INDICATION]
> Écrire deux expressions de la variation de la densité de matière. Repérer le terme qui n’apparaît que dans le bilan thermodynamique.

#### Solution

On applique (6) à la matière non relativiste supposée sans échange d’énergie avec les autres composantes. En retranchant le bilan de Q19, il reste

$$3\frac{\dot a}{a}\frac{P_M}{c^2}=0$$

En phase d’expansion, et par continuité en un éventuel instant de retournement,

$$\boxed{P_M=0}$$

C’est l’approximation de matière froide, où l’on néglige l’agitation thermique devant l’énergie de masse.

> [!PIEGE]
> L’expression « non relativiste » concerne les vitesses. C’est l’approximation supplémentaire d’énergie dominée par la masse au repos qui permet de négliger la pression dans le bilan cosmologique.

## Partie 5 — Le rayonnement et la matière relativiste

Le même premier principe s’applique à chaque constituant sans échange avec les autres. Les étapes Q21 et Q22 demandent de préciser ce que l’on compte dans l’énergie avant de comparer les pressions.

**Rappel de cours.** En régime classique, un terme quadratique indépendant de l’énergie apporte en moyenne $k_BT/2$ par particule à l’équilibre. La pression d’un gaz parfait se relie à sa température par la loi des gaz parfaits. Pour le rayonnement, on utilise directement l’équation d’état fournie.

### Q21

> [!INDICATION]
> Compter les degrés de liberté quadratiques de translation d’un atome. Éliminer ensuite la température entre l’énergie interne et la loi des gaz parfaits.

#### Solution

Pour $N$ particules d’un gaz parfait monoatomique classique, les trois degrés de liberté de translation donnent, hors énergie de masse,

$$U=\frac32Nk_BT$$

La loi des gaz parfaits est $PV=Nk_BT$. En éliminant la température et en posant $u=U/V$, il vient

$$\boxed{P=\frac23u}$$

Pour le rayonnement, $P_{\mathrm{em}}=u_{\mathrm{em}}/3$. À densités d’énergie égales, **la pression du gaz est le double de celle du rayonnement**.

La comparaison avec Q20 demande de préciser la référence d’énergie. Ici, $u$ compte la seule agitation thermique. Dans le bilan cosmologique de la matière froide, cette énergie est négligeable devant celle de masse au repos.

### Q22

> [!INDICATION]
> Reporter l’équation d’état des photons dans le bilan d’énergie d’une composante isolée.

> [!INDICATION]
> Chercher une puissance de $a$ qui, multipliée par la densité, donne une quantité de dérivée nulle.

#### Solution

En l’absence d’échange avec les autres constituants, le rayonnement vérifie (6) avec $P_{\mathrm{em}}=\rho_{\mathrm{em}}c^2/3$. D’où

$$\dot\rho_{\mathrm{em}}+4\frac{\dot a}{a}\rho_{\mathrm{em}}=0$$

En multipliant par $a^4$, on reconnaît la dérivée de $a^4\rho_{\mathrm{em}}$. Ainsi

$$\boxed{\rho_{\mathrm{em}}(t)=\rho_{\mathrm{em}0}\left(\frac{a_0}{a(t)}\right)^4}$$

La densité d’énergie $u_{\mathrm{em}}$ suit la même loi. Quand les longueurs doublent, le volume est multiplié par huit, tandis que la densité d’énergie est divisée par seize. L’énergie dans ce volume a donc diminué de moitié. Le bilan par photon de Q26 explique cette perte.

> [!METHODE]
> Si une composante isolée suit $P=w\rho c^2$ avec $w$ constant, remplacer la pression dans (6) ramène le problème à une dérivée logarithmique. On peut ainsi déduire une loi de dilution de l’équation d’état, ou effectuer le calcul inverse.

### Q23

> [!INDICATION]
> Distinguer les deux lois de dilution. Ranger les neutrinos selon l’hypothèse de l’énoncé avant d’utiliser la forme (5).

#### Solution

Les neutrinos sont assimilés au rayonnement par hypothèse. La densité $\rho_R$ suit donc la loi de Q22. On insère dans (5) la somme de cette densité et de celle de la matière non relativiste.

$$\boxed{\frac{\dot a^2}{a^2}=\frac{8\pi G}{3}\left[\rho_{M0}\left(\frac{a_0}{a}\right)^3+\rho_{R0}\left(\frac{a_0}{a}\right)^4\right]+\frac{K}{a^2}}$$

### Q24

> [!INDICATION]
> Faire apparaître la constante $K$ seule avant de dériver l’équation par rapport au temps.

> [!INDICATION]
> Dans quelle phase peut-on simplifier par $\dot a$ ? Après dérivation, revenir aux densités instantanées pour lire le signe.

#### Solution

En multipliant l’équation précédente par $a^2$, on obtient

$$\dot a^2=\frac{8\pi G}{3}\left(\frac{\rho_{M0}a_0^3}{a}+\frac{\rho_{R0}a_0^4}{a^2}\right)+K$$

On dérive par rapport au temps. Le terme constant disparaît. Le coefficient 2 qui apparaît devant le rayonnement provient de la dérivée de $a^{-2}$.

$$2\dot a\ddot a=-\frac{8\pi G}{3}\dot a\left(\frac{\rho_{M0}a_0^3}{a^2}+\frac{2\rho_{R0}a_0^4}{a^3}\right)$$

En expansion, $\dot a>0$, donc on peut diviser par $2a\dot a$. Les lois de dilution donnent alors

$$\boxed{\frac{\ddot a}{a}=-\frac{4\pi G}{3}\left(\rho_M+2\rho_R\right)}$$

Les densités sont positives ou nulles. **Dès que l’une d’elles est non nulle, l’expansion est ralentie**, quel que soit $K$.

> [!PIEGE]
> Une décroissance du paramètre de Hubble ne suffit pas à établir un ralentissement de l’expansion. En dérivant le quotient de Q4, on voit que le signe à étudier est celui de $\dot H+H^2$.

## Partie 6 — L’énergie noire

La mesure porte sur la lumière reçue. Il faut remonter aux propriétés de la source au moment de l’émission, puis déterminer ce que le signe de l’accélération implique pour le contenu de l’Univers.

**Rappel de cours.** Le coefficient du terme de degré deux dans le développement de Taylor de $a$ autour de $t_0$ est $\ddot a_0/2$. Pour le présent, le sujet définit

$$q_0=-\frac{\ddot a_0a_0}{\dot a_0^2}$$

Une mesure limitée au terme linéaire donne la pente actuelle. Pour accéder au terme suivant, il faut des sources assez lointaines pour que la courbure de la relation mesurée soit sensible.

## 6.1 — Mesure du paramètre de décélération

### Q25

> [!INDICATION]
> Sur la figure 4, orienter l’axe de O vers A. Comparer le signe de la variation de coordonnée d’un photon au signe de la longueur du trajet.

> [!INDICATION]
> Utiliser la vitesse de la lumière sur un seul petit trajet. Additionner ensuite les variations de coordonnée avec leurs signes et leurs bornes.

#### Solution

**a)** À l’instant $t$, la séparation physique est le produit de $a(t)$ par la valeur absolue de la différence des coordonnées comobiles. Comme $\mathrm d\chi<0$ vers O,

$$\boxed{A_nA_{n+1}=-a(t)\,\mathrm d\chi}$$

**b)** La lumière parcourt localement cette distance à la célérité $c$. Pendant la traversée, la séparation varie d’une quantité de l’ordre de $|\dot a\,\mathrm d\chi|\,\mathrm dt$, donc du second ordre. Au premier ordre,

$$\boxed{c\,\mathrm dt=-a(t)\,\mathrm d\chi}$$

**c)** Pendant le trajet de $t_1$ à $t_2$, la coordonnée du photon passe de $\chi_A$ à zéro. En intégrant,

$$\int_{\chi_A}^{0}\mathrm d\chi=-c\int_{t_1}^{t_2}\frac{\mathrm dt}{a(t)}$$

$$\boxed{\chi_A=c\int_{t_1}^{t_2}\frac{\mathrm dt}{a(t)}}$$

> [!METHODE]
> Faire le test d’un espace statique. Pour $a$ constant, le produit $a\chi_A$ doit redonner la distance parcourue à la vitesse $c$ pendant le temps de vol.

### Q26

> [!INDICATION]
> Écrire (8) pour les deux impulsions. En soustrayant, repérer les portions communes des intervalles d’intégration.

> [!INDICATION]
> Interpréter les impulsions comme deux crêtes. Convertir leur intervalle de temps en longueur d’onde, puis utiliser la relation de Planck pour un photon.

> [!INDICATION]
> Pour revenir à Q22, distinguer le nombre de photons par unité de volume de l’énergie de chacun. Pour le décalage spectral, préciser la date de réception.

#### Solution

Notons $a_1=a(t_1)$ et $a_2=a(t_2)$.

**a)** Les deux impulsions parcourent la même distance comobile. Après simplification par $c$, leurs relations (8) donnent

$$\int_{t_1}^{t_2}\frac{\mathrm dt}{a(t)}=\int_{t_1+\delta t_1}^{t_2+\delta t_2}\frac{\mathrm dt}{a(t)}$$

On retranche la partie commune. Le petit intervalle perdu au départ est compensé par celui qui s’ajoute à l’arrivée.

$$\int_{t_1}^{t_1+\delta t_1}\frac{\mathrm dt}{a(t)}=\int_{t_2}^{t_2+\delta t_2}\frac{\mathrm dt}{a(t)}$$

Le facteur d’échelle varie de façon négligeable sur chacun de ces deux courts intervalles. Au premier ordre, on peut donc écrire

$$\frac{\delta t_1}{a_1}=\frac{\delta t_2}{a_2}$$

On en déduit le rapport des durées.

$$\boxed{\frac{\delta t_2}{\delta t_1}=\frac{a_2}{a_1}}$$

**b)** Pour deux crêtes successives, les intervalles sont les périodes locales. En multipliant chacune par $c$, on obtient

$$\boxed{\lambda'=\lambda\frac{a_2}{a_1}}$$

**c)** Pour deux points comobiles quelconques séparés de $\Delta\chi$, leur distance physique $D(t)=a(t)|\Delta\chi|$ est multipliée par $a_2/a_1$. Ainsi

$$\boxed{\frac{\lambda'}{\lambda}=\frac{D(t_2)}{D(t_1)}}$$

La longueur d’onde se dilate dans le même rapport que les distances de l’Univers.

**d)** L’énergie d’un photon est $E=hc/\lambda$. Pour une réception aujourd’hui, $t_2=t_0$, ce qui donne

$$\boxed{\frac{E'}{E}=\frac{a_1}{a_0}}$$

**e)** Sans création ni absorption, le nombre moyen de photons dans un volume comobile du rayonnement homogène se conserve. Leur densité numérique décroît comme $a^{-3}$ et leur énergie individuelle comme $a^{-1}$. Leur produit donne

$$\boxed{u_{\mathrm{em}}\propto a^{-4}}$$

On retrouve la dilution établie en Q22.

**f)** Par définition, $1+z=\lambda'/\lambda$. En appliquant le résultat de b) à la réception aujourd’hui, on trouve (9).

$$\boxed{1+z=\frac{a_0}{a(t_1)}}$$

**Vérification pour une source proche.** Posons $\Delta t=t_0-t_1$. Au premier ordre, $a(t_1)\simeq a_0(1-H_0\Delta t)$. La formule précédente donne alors $z\simeq H_0\Delta t$. D’après (8), la distance actuelle est au même ordre $a_0\chi_A\simeq c\Delta t$. En utilisant la loi de Hubble, on retrouve bien $z\simeq v/c$.

> [!PIEGE]
> Les deux impulsions sont très rapprochées à l’émission et à la réception. Leur temps de vol individuel peut être immense. On peut figer le facteur d’échelle dans les deux petits intervalles aux extrémités du trajet seulement.

### Q27

> [!INDICATION]
> Faire deux bilans portant sur le même lot de photons. Distinguer les grandeurs mesurées à l’émission de celles mesurées à la réception.

> [!INDICATION]
> Sur la figure 5, repérer la date à laquelle le front d’onde passe par O. Quelle aire faut-il employer et sur quelle durée l’énergie est-elle reçue ?

> [!INDICATION]
> Comparer le flux obtenu à la définition de la distance de luminosité. Reconstituer ensuite les deux distances physiques à l’aide de la même coordonnée comobile.

#### Solution

**a)** L’énergie émise pendant $\delta t_1$ vaut $N\bar E$. La luminosité est donc

$$\boxed{L=\frac{N\bar E}{\delta t_1}}$$

**b)** En l’absence d’absorption, pour une émission isotrope, les photons se répartissent uniformément sur la sphère de rayon $R=a_2\chi_A$ représentée figure 5. Le flux reçu vaut

$$\boxed{p_s=\frac{N\bar E'}{4\pi R^2\delta t_2}}$$

D’après Q26, $\bar E'/\bar E=a_1/a_2$ et $\delta t_1/\delta t_2=a_1/a_2$. Pour faire apparaître séparément les deux corrections, on introduit la puissance à l’émission.

$$p_s=\frac{L}{4\pi R^2}\frac{\bar E'}{\bar E}\frac{\delta t_1}{\delta t_2}$$

La diminution de l’énergie des photons et celle de leur cadence d’arrivée se cumulent.

$$\boxed{p_s=\frac{L}{4\pi a^2(t_2)\chi_A^2}\left(\frac{a(t_1)}{a(t_2)}\right)^2}$$

**c)** La luminosité intrinsèque étant connue, la mesure de $p_s$ fixe l’unique distance positive

$$\boxed{d_L=\sqrt{\frac{L}{4\pi p_s}}}$$

À la réception aujourd’hui, la comparaison avec b) et la relation (9) donnent

$$\boxed{d_L=a_0\chi_A(1+z)}$$

On en déduit la distance actuelle, puis celle à l’émission, plus petite d’un facteur $1+z$.

$$\boxed{OA(t_0)=\frac{d_L}{1+z}}$$

$$\boxed{OA(t_1)=\frac{d_L}{(1+z)^2}}$$

**Lien avec la mesure de $q_0$.** Pour voir où intervient l’accélération, posons $y=H_0(t_0-t_1)$ et utilisons le développement limité fourni dans le sujet. Le développement de l’inverse de $a(t_1)/a_0$ donne

$$z=y+\left(1+\frac{q_0}{2}\right)y^2+o(y^2)$$

Dans (8), on intègre le développement de $a_0/a(t)$ au premier ordre, ce qui suffit pour obtenir la distance au deuxième ordre.

$$\frac{H_0a_0\chi_A}{c}=y+\frac{y^2}{2}+o(y^2)$$

On multiplie par $1+z$ pour passer à $d_L$. En remplaçant $y$ par $z-(1+q_0/2)z^2+o(z^2)$, il vient

$$\frac{H_0d_L}{c}=z+\frac{1-q_0}{2}z^2+o(z^2)$$

La pente à l’origine permet de mesurer $H_0$ sur la courbe de $d_L$ en fonction de $z$. Le terme quadratique donne ensuite accès à $q_0$. À $H_0$ et décalage spectral fixés, une accélération augmente donc la distance de luminosité par rapport au cas $q_0=0$ dans ce domaine d’approximation.

> [!METHODE]
> Vérifier les unités du flux en watts par mètre carré et le cas limite sans expansion. Si les deux facteurs d’échelle coïncident, les distances à l’émission, à la réception et de luminosité doivent toutes coïncider.

## 6.2 — La constante cosmologique et l’énergie noire

### Q28

> [!INDICATION]
> Traiter séparément la dimension du terme ajouté à (10) et celle de son coefficient. Comparer les multiplicateurs dans (5) et (10) avant de convertir la masse en énergie.

#### Solution

**a)** Dans (10), $\Lambda c^2/3$ a la même dimension que $H^2$, soit l’inverse d’un temps au carré. Par conséquent,

$$\boxed{[\Lambda]=\mathsf L^{-2}}$$

**b)** On identifie le terme supplémentaire à celui d’une densité de masse dans (5).

$$\frac{8\pi G}{3}\rho_\Lambda=\frac{\Lambda c^2}{3}$$

$$\boxed{\rho_\Lambda=\frac{\Lambda c^2}{8\pi G}}$$

**c)** La densité d’énergie s’en déduit en multipliant cette densité de masse par $c^2$.

$$\boxed{u_\Lambda=\frac{\Lambda c^4}{8\pi G}}$$

> [!PIEGE]
> Il y a deux écritures équivalentes de l’équation d’évolution. Si la densité totale inclut déjà le vide, ajouter encore le terme explicite en $\Lambda$ compterait deux fois la même contribution.

### Q29

> [!INDICATION]
> Examiner la dépendance du terme cosmologique en $a$, d’abord dans l’équation de $H^2$, puis dans celle de $\dot a^2$.

> [!INDICATION]
> Reprendre la dérivation de Q24 avec le terme supplémentaire. Se placer seulement ensuite à la date actuelle et utiliser la densité critique de Q11 pour faire apparaître les densités réduites.

> [!INDICATION]
> Pour la pression, étudier le travail reçu quand le volume augmente. Pour l’interaction, isoler la contribution du vide à l’accélération de la galaxie.

#### Solution

**a)** Puisque $\Lambda$, $G$ et $c$ sont constants, les densités de Q28 sont indépendantes du temps.

$$\boxed{\dot u_\Lambda=0}$$

La densité d’énergie du vide ne se dilue donc pas. L’énergie contenue dans un volume comobile est proportionnelle à $a^3$.

**b)** Par rapport à Q24, l’équation pour $\dot a^2$ comporte le terme supplémentaire $\Lambda c^2a^2/3$. En dérivant et en divisant par $2a\dot a$ en phase d’expansion, on obtient

$$\frac{\ddot a}{a}=-\frac{4\pi G}{3}(\rho_M+2\rho_R)+\frac{\Lambda c^2}{3}$$

Avec la densité critique de Q11 et l’identification de Q28,

$$\frac{\ddot a_0}{a_0H_0^2}=\Omega_\Lambda-\frac{\Omega_M}{2}-\Omega_R$$

Par définition, le membre de gauche vaut $-q_0$. Ainsi

$$q_0=\frac{\Omega_M}{2}+\Omega_R-\Omega_\Lambda$$

L’accélération actuelle exige donc

$$\boxed{\Omega_\Lambda>\frac{\Omega_M}{2}+\Omega_R}$$

Les autres densités étant positives, **$\Lambda$ est strictement positive**. La valeur $0{,}69$ donnée pour $\Omega_\Lambda$ satisfait largement l’inégalité, même à la borne haute de la contribution des neutrinos. En effet, la somme $\Omega_R=\Omega_{\mathrm{em}}+\Omega_\nu$ reste inférieure à $2\times10^{-2}$. Le seuil est donc voisin de $0{,}2$.

**c)** Le premier principe appliqué au vide dans un volume comobile donne $\mathrm d(u_\Lambda V)=-P_\Lambda\,\mathrm dV$. Comme $u_\Lambda$ est constante,

$$\boxed{P_\Lambda=-u_\Lambda}$$

La pression du vide est négative et vaut $-\rho_\Lambda c^2$. Quand le volume augmente, le travail reçu est positif. Il apporte exactement le supplément d’énergie qu’exige le maintien de la densité constante.

**d)** Pour la galaxie A, $\ddot{\vec r}=(\ddot a/a)\vec r$. La contribution du vide à son accélération relative à O est donc

$$\boxed{\vec g_\Lambda=\frac{\Lambda c^2}{3}\vec r}$$

Elle est dirigée de O vers A. **L’effet gravitationnel de l’énergie noire est répulsif.** La pression est spatialement uniforme. L’accélération relative vient du terme cosmologique dans l’équation d’évolution et ne requiert aucun gradient local de pression.

> [!METHODE]
> Séparer la contribution de chaque composante à l’accélération avant de faire la somme. La nature attractive ou répulsive d’une contribution se lit sur le sens de l’accélération relative qu’elle produit à elle seule.

## Bilan

**Trois distinctions permettent de retrouver les résultats.**

- **Expansion et accélération.** Le signe de $\dot a$ indique si deux galaxies comobiles s’écartent. Celui de $\ddot a$ décrit la variation de cette vitesse d’éloignement. Le cas critique de Q12 illustre une expansion indéfinie qui ralentit sans cesse.
- **Densité et quantité totale.** Dans une même région comobile, comparer ce que deviennent le volume et son contenu. Cette méthode donne les lois de dilution et explique le signe de la pression du vide.
- **Émission et réception.** Dans un bilan de puissance, préciser l’énergie par photon, la durée et l’aire utilisées. Les deux corrections de Q27 portent sur des grandeurs différentes.

**Comparaison des trois composantes isolées**

- Pour la **matière froide**, la pression est nulle. La densité d’énergie varie comme $a^{-3}$ et l’énergie du volume comobile est constante.
- Pour le **rayonnement et la matière relativiste du sujet**, la pression vaut $u_R/3$. La densité d’énergie varie comme $a^{-4}$ et l’énergie du volume comobile comme $a^{-1}$.
- Pour le **vide**, la pression vaut $-u_\Lambda$. La densité d’énergie reste constante et l’énergie du volume comobile croît comme $a^3$.

**Pour refaire le sujet**, reprendre sans aide le passage du champ gravitationnel à une intégrale première en Q6 à Q8, puis la dérivation de Q24 et sa modification en Q29. Enfin, refaire le bilan de deux impulsions, puis retrouver les deux distances de Q27 à partir de la luminosité, du flux reçu et du décalage spectral.
