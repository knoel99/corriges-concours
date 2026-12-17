# Centrale-Supélec PSI — Sciences industrielles 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve, d’une durée de 4 h avec calculatrice autorisée, étudie le désherbage mécanique d’un rang de vigne par le robot électrique Bakus. Il faut résoudre deux problèmes distincts : maintenir le milieu du robot à moins de 2 cm du rang malgré la dérive des roues, puis retirer la lame à l’approche d’un cep sans perdre la capacité de travailler à 5 km/h. Les Q1 à Q10 concernent le guidage, les Q11 à Q23 le mécanisme intercep et sa commande, les Q24 et Q25 la validation par simulation.

## Partie I — Génération des consignes d’orientation des roues avant et arrière pour le guidage du robot Bakus

**I.A — Changement de variables $(y_{G_2},\theta)\to(y_F,y_R)$**

### Q1
#### Solution

La projection de $\overrightarrow{G_2F}=L\vec x_2$ sur $\vec y_0$ vaut $L\sin\theta$ ; celle de $\overrightarrow{G_2R}$ est son opposée. Au premier ordre en $\theta$, exprimé en radians :

$$\boxed{y_F=y_{G_2}+L\theta}\tag{E1}$$

$$\boxed{y_R=y_{G_2}-L\theta}\tag{E2}$$

Par différence puis par somme :

$$\boxed{\theta=\frac{y_F-y_R}{2L}}\tag{E3}$$

$$y_{G_2}=\frac{y_F+y_R}{2}.$$

Comme $L>0$, la transformation est inversible. **La convergence des deux écarts d’essieu vers zéro équivaut à celle de l’écart du milieu et de l’écart de cap vers zéro.**

**I.B — Modélisation cinématique étendue du robot**

### Q2
#### Solution

Pour $i=F,R$, l’angle de la vitesse réelle avec $\vec x_2$ est $\gamma_i=\delta_i-\beta_i$, puisque $\beta_i$ est orienté de la vitesse vers la roue. Par projection dans la base du sol :

$$\boxed{\dot y_F=V_F\sin(\theta+\delta_F-\beta_F)}$$

$$\boxed{\dot y_R=V_R\sin(\theta+\delta_R-\beta_R)}$$

$$\boxed{\dot x_{G_2}=V_{G_2}\cos(\theta+\gamma_{G_2})}$$

### Q3
#### Solution

Les trois points appartiennent au même châssis. Pour $P=F,R$, le champ des vitesses donne

$$\vec V_P-\vec V_{G_2}=\dot\theta\,\vec z_2\times\overrightarrow{G_2P}.$$

Le second membre est orthogonal à $\vec x_2$, puisque $\overrightarrow{G_2P}$ lui est parallèle. Les trois vitesses ont donc la même projection longitudinale :

$$\boxed{V_{G_2}\cos\gamma_{G_2}=V_F\cos\gamma_F=V_R\cos\gamma_R}$$

### Q4
#### Solution

Posons

$$q=\frac{\tan(\delta_F-\beta_F)+\tan(\delta_R-\beta_R)}{2}.$$

D’après les triangles de la figure A, $q=\tan\gamma_{G_2}$. Dans la configuration étudiée, $\cos\gamma_{G_2}>0$, donc $\cos\gamma_{G_2}=1/\sqrt{1+q^2}$. La Q3 donne les deux expressions exactes :

$$\boxed{V_i=\frac{V_{G_2}}{\cos(\delta_i-\beta_i)\sqrt{1+q^2}},\qquad i\in\{F,R\}}$$

**I.C — Mesure ou estimation des variables du modèle cinématique étendu**

### Q5
#### Solution

**Le codeur absolu fournit l’orientation dès la mise sous tension**, même si la roue a été déplacée pendant l’arrêt. Un codeur incrémental seul donne un déplacement par rapport à une référence à conserver ou à retrouver. Une manœuvre de référencement dans le rang serait contraignante pour un robot autonome et pourrait provoquer un écart de trajectoire à proximité des ceps.

### Q6
#### Solution

En isolant les dérives dans (I.2) et (I.3), en marche avec $V_{G_2}\ne0$, on obtient

$$\boxed{\widehat\beta_i=\theta+\delta_i-\frac{\dot y_i}{V_{G_2}},\qquad i\in\{F,R\}}$$

Les orientations proviennent des codeurs ; les autres termes proviennent des images, du changement de variables et de la dérivation des positions reconstruites.

**I.D — Génération des consignes d’orientation des roues pour l’asservissement latéral et angulaire**

### Q7
#### Solution

Avec $x=x_{G_2}$ croissant, $\dot s=s'\dot x$. En divisant (I.2) et (I.3) par (I.1), puis en dérivant (E3) par rapport à $x$, on trouve

$$\begin{aligned}
y'_F&=\theta+\delta_F-\beta_F,\\
y'_R&=\theta+\delta_R-\beta_R,\\
\theta'&=\frac{y'_F-y'_R}{2L}.
\end{aligned}$$

**La vitesse d’avance n’intervient plus dans ces trois relations spatiales.**

### Q8
#### Solution

L’identification avec la forme canonique d’ordre deux donne

$$\begin{aligned}
K_F&=1,\\
\omega_{0F}&=\sqrt{K_{pF}},\\
\xi_F&=\frac{K_{dF}}{2\sqrt{K_{pF}}}.
\end{aligned}$$

Avec le réglage proposé, $\xi_F=1$ et $\omega_{0F}=K_{dF}/2\simeq2{,}5\ \mathrm{m^{-1}}$. Le pôle spatial est double. Pour la consigne nulle et les conditions initiales données :

$$\boxed{y_F(x)=y_{F0}(1+\omega_{0F}x)e^{-\omega_{0F}x}}$$

```text
yF
yF0 |*---.
    |     `-.
    |        `-.
    |           `----........
  0 +---------------------------> xG2
    0
```

La tangente initiale est horizontale, la courbure initiale est négative puisque $y_F''(0)=-K_{pF}y_{F0}$, et l’asymptote est $y_F=0$. La dérivée est strictement négative pour $x>0$. **Le réglage critique assure un retour rapide sans franchissement du rang par oscillation.**

### Q9
#### Solution

$x_{Fr5\%}$ est la **distance parcourue le long du rang**, en mètres, à partir de laquelle la réponse indicielle reste à moins de 5 % de l’amplitude de l’échelon de sa valeur finale. Pour le retour libre de Q8, le même critère s’écrit $|y_F(x)|\leq0{,}05y_{F0}$ pour toute abscisse ultérieure.

En posant $z=\omega_{0F}x_{Fr5\%}$, l’équation $(1+z)e^{-z}=0{,}05$ donne $z\simeq4{,}74$. Ainsi,

$$\boxed{x_{Fr5\%}\simeq\frac{9{,}49}{K_{dF}}\simeq1{,}9\ \mathrm m}$$

Le rattrapage s’effectue sur environ deux intervalles interceps, ce qui est cohérent avec un rang presque rectiligne et une adhérence lentement variable. Il ne s’agit pas d’un rattrapage complet avant le cep immédiatement suivant.

### Q10
#### Solution

**a.** Notons $g_i=\delta_i-\beta_i$. D’après (I.4), $y_F''=\theta'+g_F'$. En négligeant $g_F'$ et en utilisant (I.5) et (I.6) :

$$\boxed{y_F''\simeq\frac{g_F-g_R}{2L}}$$

**b.** Pour $y_F^*=0$, le modèle (I.7) impose donc

$$\frac{g_F-g_R}{2L}+K_{dF}(\theta+g_F)+K_{pF}y_F=0.$$

Avec $D=1+2LK_{dF}$, la substitution de (E3) donne

$$\delta_F=\beta_F+\frac{\delta_R-\beta_R-(K_{dF}+2LK_{pF})y_F+K_{dF}y_R}{D}.$$

**c et d.** $\delta_R$ est mesuré par codeur ; $y_F,y_R$ sont calculés à partir de $y_{G_2},\theta$ issus des caméras ; les dérives sont estimées par Q6. En assimilant l’angle avant à sa consigne,

$$\boxed{\delta_F^*=C_1\widehat\beta_F+C_2(\delta_R-\widehat\beta_R)+C_3y_F+C_4y_R}$$

avec

$$\begin{aligned}
C_1&=1,\\
C_2&=\frac{1}{D},\\
C_3&=-\frac{K_{dF}+2LK_{pF}}{D},\\
C_4&=\frac{K_{dF}}{D}.
\end{aligned}$$

## Partie II — Optimisation énergétique du mouvement de retrait d’une lame décavaillonneuse, choix d’un actionneur et conception de sa commande

**II.A — Modélisation du mouvement des lames, loi entrée-sortie et estimation de la puissance épargnée**

### Q11
#### Solution

La fermeture du quadrilatère orienté $O_1ABO_3$ s’écrit

$$\overrightarrow{O_1A}+\overrightarrow{AB}+\overrightarrow{BO_3}+\overrightarrow{O_3O_1}=\vec 0,$$

soit

$$-l_1\vec x_1-l_4\vec y_4+l_3\vec x_3-a\vec x_2+b\vec y_2=\vec 0.$$

Les projections sur $\vec x_2$ et $\vec y_2$ sont respectivement

$$\begin{aligned}
-l_1\cos\theta_{10}+l_4\sin\theta_{40}+l_3\cos\theta_{30}-a&=0,\\
-l_1\sin\theta_{10}-l_4\cos\theta_{40}+l_3\sin\theta_{30}+b&=0.
\end{aligned}$$

### Q12
#### Solution

Posons $U=a+l_1\cos\theta_{10}$ et $W=l_1\sin\theta_{10}-b$. En isolant les composantes de $l_3\vec x_3$, puis en sommant leurs carrés, on élimine $\theta_{30}$ :

$$l_3^2=(U-l_4\sin\theta_{40})^2+(W+l_4\cos\theta_{40})^2.$$

On obtient bien $f_1-f_2\sin\theta_{40}-f_3\cos\theta_{40}=0$, avec

$$\begin{aligned}
f_1&=U^2+W^2+l_4^2-l_3^2,\\
f_2&=2l_4U,\\
f_3&=-2l_4W.
\end{aligned}$$

### Q13
#### Solution

Le glisseur du sol est appliqué en $B$. Avec la vitesse approchée donnée et $\vec u_4$ faisant l’angle $\theta_{40}+\alpha_4$ avec $\vec x_0$ :

$$\boxed{P_{\mathrm{sol}\to4/0}\simeq-F_{\mathrm{sol}}V_{a\max}\cos(\theta_{40}+\alpha_4)}$$

La résolution de Q12 avec les longueurs de la figure 6 donne $\theta_{40}\simeq0$ en position déployée et $\theta_{40}\simeq0{,}20\ \mathrm{rad}$ en retrait moyen. À $F_{\mathrm{sol}}$ identique, la réduction du module de la puissance résistante est donc

$$\Delta_{\%}P\simeq100\left(1-\frac{\cos(0{,}65+0{,}20)}{\cos(0{,}65)}\right).$$

**L’économie est d’environ 17 %, supérieure aux 15 % demandés.**

**II.B — Modélisation cinétique du mécanisme intercep et dimensionnement de l’actionneur**

### Q14
#### Solution

La base 2 ne tourne pas par rapport à 0 et $\vec\Omega_{4/2}=\dot\theta_{40}\vec z_2$. Au centre d’inertie, le moment cinétique s’obtient par application de l’opérateur d’inertie à cette vitesse de rotation. D’où

$$\boxed{\vec\sigma_{G_4,4/2}\cdot\vec z_2=I_{zz}\dot\theta_{40}}$$

$$\boxed{T_{4/2}=\frac12 M_4V_G^2+\frac12 I_{zz}\dot\theta_{40}^{\,2}}$$

### Q15
#### Solution

Le pivot en $A$ impose l’égalité des vitesses de 1 et 4 en ce point. La rotation de 1 autour de $O_1$ donne $\vec V_{A,4/2}=-l_1\dot\theta_{10}\vec y_1$. Par transport de $A$ à $G_4$ dans 4 :

$$\boxed{\vec V_{G_4,4/2}=-l_1\dot\theta_{10}\vec y_1+\dot\theta_{40}(x_{G_4}\vec y_4-y_{G_4}\vec x_4)}$$

### Q16
#### Solution

Sur la branche utile de la loi géométrique, $k_\theta=\mathrm d\theta_{10}/\mathrm d\theta_{40}$. Pour deux tableaux NumPy de même taille, comportant au moins deux points et des $\theta_{40}$ strictement monotones sur la branche considérée :

```python
def ktheta(theta40, theta10):
    k = 0.0 * theta40
    k[0] = (theta10[1] - theta10[0]) / (theta40[1] - theta40[0])
    k[-1] = (theta10[-1] - theta10[-2]) / (theta40[-1] - theta40[-2])
    k[1:-1] = (theta10[2:] - theta10[:-2]) / (theta40[2:] - theta40[:-2])
    return k
```

Le tableau renvoyé contient une pente par position, calculée par sécante entre voisins à l’intérieur et de façon unilatérale aux extrémités.

### Q17
#### Solution

En reportant $V_G^2=d^2(\theta_{40})\dot\theta_{40}^{\,2}$ dans Q14 :

$$\boxed{T_{4/2}=\frac12\left[I_{zz}+M_4d^2(\theta_{40})\right]\dot\theta_{40}^{\,2}}$$

### Q18
#### Solution

Le mouvement de 5 par rapport à 6 est une translation de vitesse $-\dot\lambda\vec x_5$. Le produit par la force de 6 sur 5 donne la puissance des inter-efforts :

$$\boxed{P_{5\leftrightarrow6}=F_{\mathrm{mot}}\dot\lambda}$$

Pour la lame, le transport de la vitesse de $A$ à $B$, avec $\overrightarrow{AB}=-l_4\vec y_4$, donne

$$\vec V_{B,4/2}=-l_1\dot\theta_{10}\vec y_1+l_4\dot\theta_{40}\vec x_4.$$

Comme $\vec u_4\cdot\vec y_1=\sin(\theta_{41}+\alpha_4)$, il vient

$$\boxed{P_{\mathrm{sol}\to4/2}=F_{\mathrm{sol}}\left[l_1\dot\theta_{10}\sin(\theta_{41}+\alpha_4)-l_4\dot\theta_{40}\cos\alpha_4\right]}$$

### Q19
#### Solution

Seule la lame contribue à l’énergie cinétique dans l’approximation retenue. Avec $\dot\theta_{40}=k_\lambda(\theta_{40})\dot\lambda$, l’identification du coefficient de $\dot\lambda^2/2$ dans Q17 donne

$$\boxed{M_{\mathrm{eq}}=\left[I_{zz}+M_4d^2(\theta_{40})\right]k_\lambda^2(\theta_{40})}$$

Le $k$ de la question désigne donc $k_\lambda$, de dimension inverse d’une longueur.

### Q20
#### Solution

On isole l’ensemble mobile $\{1,3,4,5,6\}$ dans le référentiel galiléen de 2. Les liaisons parfaites ne dissipent pas de puissance ; les appuis sur 2 et les poids ne travaillent pas. Le théorème de l’énergie cinétique, **à masse équivalente figée** comme demandé, donne

$$M_{\mathrm{eq}}\dot\lambda\ddot\lambda=(F_{\mathrm{mot}}-F_{\mathrm{sol}}k_p)\dot\lambda,$$

d’où, en mouvement et par continuité au démarrage,

$$\boxed{F_{\mathrm{mot}}=M_{\mathrm{eq}}\ddot\lambda+F_{\mathrm{sol}}k_p(\theta_{40})}$$

Pour $k_p\geq0$, le cas dimensionnant est **l’état 1, pendant l’accélération de retrait à $+12\ \mathrm{m\,s^{-2}}$** : les efforts s’ajoutent au lieu de se retrancher. Soit $m$ la valeur tracée de $M_{\mathrm{eq}}/(100\ \mathrm{kg})$. Pour $F_{\mathrm{sol}}=5\ \mathrm{kN}$, il faut choisir la position $\theta_{40}$ qui maximise, sur la course utile,

$$\boxed{\frac{F_{\mathrm{mot}}}{\mathrm{kN}}=1{,}2\,m(\theta_{40})+5\,k_p(\theta_{40})}$$

Les traits des courbes de la figure 9 manquent dans l’extrait : l’angle du maximum et sa valeur précise ne sont pas lisibles. En prenant le haut de l’échelle graduée, 6, comme enveloppe des deux ordonnées, on obtient un **majorant de dimensionnement** de $37{,}2\ \mathrm{kN}$, et non une mesure du pic réel.

### Q21
#### Solution

Le profil de retrait triangulaire, au départ du repos, impose

$$\begin{aligned}
\dot\lambda_{\max}&=12\times0{,}1=1{,}2\ \mathrm{m\,s^{-1}},\\
\Delta\lambda&=\tfrac12\times0{,}2\times1{,}2=0{,}12\ \mathrm m.
\end{aligned}$$

**Choix : vérin 4.** Lui seul dépasse les $1200\ \mathrm{mm\,s^{-1}}$ nécessaires : il atteint $1400\ \mathrm{mm\,s^{-1}}$, contre au plus $1100$ pour les trois autres. Sa course de $400\ \mathrm{mm}$ couvre les $120\ \mathrm{mm}$ demandés et son effort de $50\ \mathrm{kN}$ dépasse même l’enveloppe de Q20.

**II.C — Commande de l’actionneur**

### Q22
#### Solution

Le chronogramme se construit avec $t_v$, début d’une période continue de « vitesse négative » en état 1, et $t_e=t_v+0{,}1\ \mathrm s$ si cette période est assez longue.

| Événement ou intervalle | `déploie` | État actif |
|---|---:|---|
| Arrêt, avant mise en marche | non utilisé | 0 |
| `ON[butée]` ; entrée en attente | 0 | 1 |
| De $t_v$ à $t_e$, avant expiration de la temporisation | 0 | 1 |
| Retour à `!vitesse négative` avant $t_e$ | 0 ; temporisation annulée | 1 |
| Vitesse négative maintenue jusqu’à $t_e$ | 1 | 2 |
| `butée` atteinte pendant le déploiement | 0 à l’entrée en attente | 1 |
| Pas de `butée` après $0{,}25\ \mathrm s$ en déploiement | pas de nouvelle affectation indiquée | 0 |
| `OFF` ou `effort déverrouillage` pendant la commande | non utilisé pour alimenter le vérin | 0 |

La ligne de l’état actif est à 1 et les deux autres à 0. Les fronts du signal d’entrée ne sont pas visibles sur la figure D extraite : on ne peut pas placer ces intervalles sur son axe absolu.

**Les $0{,}1\ \mathrm s$ évitent de redéployer sur un bref retour de la barre**, par exemple lors d’une perte momentanée de contact avec le cep. **Les $0{,}25\ \mathrm s$ limitent le déploiement en boucle ouverte** si la butée n’est pas détectée, notamment en cas d’obstacle ou de défaut de détection. Hors énergie, la transmission réversible peut être entraînée depuis la lame par l’effort extérieur ; le moteur ne maintient donc pas mécaniquement l’outil verrouillé.

### Q23
#### Solution

La boucle porte sur la **vitesse** ; le procédé dans la boucle est $K_{\mathrm{verin}}/(M_{\mathrm{eq}}p)$. Une erreur de traînage nulle exige deux intégrateurs en boucle ouverte. L’intégrateur pur ajouté au procédé donnerait toutefois une équation caractéristique de la forme $p^2+c=0$ avec $c>0$, sans amortissement. On choisit le **correcteur PI** :

$$\boxed{C(p)=K_i\frac{1+T_i p}{T_i p}}$$

Pour des paramètres positifs, le polynôme caractéristique

$$M_{\mathrm{eq}}T_i p^2+K_iK_{\mathrm{verin}}T_i p+K_iK_{\mathrm{verin}}$$

est stable. La boucle ouverte $\mathcal L(p)=C(p)K_{\mathrm{verin}}/(M_{\mathrm{eq}}p)$ est de classe 2. L’erreur permanente sur rampe de vitesse est donc nulle. Le transfert, au signe près, d’une force perturbatrice vers la vitesse est $1/[M_{\mathrm{eq}}p(1+\mathcal L(p))]$ ; il tend vers zéro en basse fréquence. Une force constante est rejetée en régime permanent. Le gain du PI permet de régler la pulsation de coupure.

## Partie III — Synthèse

### Q24
#### Solution

$\beta_i\ne0$ traduit une dérive latérale : la vitesse réelle au train $i$ n’est pas dirigée suivant sa roue. Une variation de $\beta_i$ traduit une évolution de ce glissement au cours de l’avancement. Les deux trains ne subissent pas nécessairement la même dérive.

D’après (I.4) et (I.5),

$$\delta_i=\beta_i-\theta+y_i'.$$

**Une fois le rang suivi avec un cap et des pentes latérales presque nuls, chaque braquage doit reproduire sa propre dérive, avec le même signe et sensiblement la même amplitude.** On attend donc des angles de quelques degrés sur l’échelle de la figure 11, avec un écart transitoire possible dû notamment à la dynamique des orientations. Cette compensation, et non le maintien des roues parallèles au châssis, est le comportement recherché. Les abscisses des changements de glissement et les pics respectifs ne sont pas identifiables dans la figure extraite.

### Q25
#### Solution

- **Angles.** La figure 11 est graduée à l’échelle de $3^\circ$, soit $0{,}052\ \mathrm{rad}$, et la figure 12 à l’échelle de $0{,}1^\circ$ pour le cap, très en deçà des $7^\circ$ admis. Ces ordres de grandeur sont compatibles avec la linéarisation : à $3^\circ$, l’écart de $\cos$ à 1 vaut environ $1{,}4\times10^{-3}$.
- **Variations.** La trajectoire simulée est droite. Pour tester l’autre simplification de Q10, il faut mesurer la pente de $\delta_F-\beta_F$ par rapport à $x_{G_2}$, notamment dans les transitions. Les graduations seules ne suffisent pas à la chiffrer.
- **Précision.** L’ordonnée de $y_{G_2}$ est graduée en **millimètres**, de $-4$ à $+2$ pour les graduations visibles. Une excursion de cet ordre, pour des courbes contenues dans le cadre représenté, respecte largement $|y_{G_2}|\leq20\ \mathrm{mm}$. Les échelles sont ainsi cohérentes avec la validation des gains $(5;\,6{,}25;\,1)$ dans le cas simulé, sans permettre une lecture exacte du maximum.
- **Aptitude au travail.** Cette précision permet de tenir le rang avec le recouvrement de $4\ \mathrm{cm}$ réglé au montage. Associée au retrait commandé par la barre palpeuse, elle est compatible avec le désherbage mécanique à $5\ \mathrm{km\,h^{-1}}$. La distance minimale de $2\ \mathrm{cm}$ entre lame et bord du cep nécessite aussi le réglage du palpeur ; elle ne se déduit pas de la seule position du châssis.

## Bilan

Le guidage compense séparément la dérive avant et arrière ; son modèle avant prescrit un rattrapage à 5 % sur environ $1{,}9\ \mathrm m$. Le mécanisme à quatre barres économise environ 17 % de puissance résistante en retrait moyen. La vitesse de pointe du retrait impose le vérin 4 ; un PI convient à sa boucle de vitesse. La validation du guidage concerne le scénario simulé, tandis que la protection du cep dépend également de la commande séquentielle et du déverrouillage.
