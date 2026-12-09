# Centrale-Supélec MP — Sciences industrielles 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L'exosquelette lombaire Japet comporte deux ceintures et quatre actionneurs. Son but n'est pas d'augmenter la force musculaire : il doit **décharger la colonne tout en laissant l'utilisateur bouger**. Ces deux objectifs conduisent à dimensionner deux grandeurs différentes : la force d'assistance et la course des actionneurs. Sur le banc de mesure de l'effort, les extrémités d'un actionneur sont fixes, mais son mécanisme interne peut toujours comprimer un ressort. Cette distinction explique toute la partie dynamique.

| Partie | Questions | Travail à effectuer |
|---|---|---|
| I — Introduction | Q1–Q2 | Passer de pressions simulées et mesurées à une consigne d'effort. |
| II — Amplitude du déplacement | Q3–Q4 | Relier l'orientation de la ceinture à la distance entre deux attaches. |
| III — Actionneur sur banc | Q5–Q28 | Ramener la mécanique au moteur, régler deux boucles, puis simuler une commande saturée. |
| IV — Synthèse et ouverture | Q29–Q32 | Choisir le bon écart de validation et distinguer un essai bloqué d'un essai perturbé. |

**Organisation des 4 h.** La partie III concentre l'essentiel des calculs. Il est utile de réserver du temps à la réduction des schémas-blocs, puis à la synthèse : quatre lignes argumentées sur un critère mesurable valent mieux qu'une conclusion générale sur la « stabilité ». Les Q14–Q15 et Q24–Q27 restent abordables indépendamment d'une difficulté rencontrée en mécanique. La calculatrice est autorisée.

**Utilisation des figures.** Le texte fourni conserve les équations, le paramétrage géométrique et les constantes des programmes, mais pas tous les tracés. Pour les diagrammes et réponses temporelles, cherchons d'abord si l'équation permet de refaire le calcul. En revanche, aucun modèle ne permet de reconstituer trois **mesures** de pression à partir des seules graduations d'un axe.

## Partie I — Introduction

**I.A et I.B — Présentation générale et pré-dimensionnement des quatre actionneurs.** La simulation biomécanique sert à choisir l'effort, et l'essai avec capteurs sert à estimer le soulagement réellement obtenu. Les ordonnées des deux expériences n'ont pas la même signification.

### Q1
> [!INDICATION]
> Identifier ce que représente l'abscisse commune aux deux graphiques. Comparer le bénéfice obtenu en allant jusqu'à la valeur choisie et le bénéfice supplémentaire qu'apporterait un effort plus grand.

#### Solution

L'abscisse de la figure 3 est la force $F_a$ exercée **par un seul actionneur**, les quatre actionneurs étant simultanément en service. Pour le disque $j$, le gain de pression obtenu en passant de 0 à $F_a$ est $P_j(0)-P_j(F_a)$. Il faut faire cette comparaison sur les deux disques, et pas seulement sur celui dont la pression initiale est la plus élevée.

Le raisonnement justifiant le choix est le suivant : retenir un effort donnant déjà une décharge significative aux deux niveaux, sans augmenter la traction si le gain de pression supplémentaire ne le justifie pas. La valeur sélectionnée par le constructeur est **40 N par actionneur**. Cela correspond à une somme d'intensités de 160 N ; ce n'est pas une force de 40 N à répartir en quatre.

Il faudrait les deux tracés pour situer le changement d'efficacité autour du point choisi. Une pression résiduelle, un pourcentage de baisse ou une pente au voisinage de 40 N ne sont pas lisibles dans l'extrait.

**I.C — Validation expérimentale du pré-dimensionnement des quatre actionneurs linéaires.**

### Q2
> [!INDICATION]
> Que vaut, avant traction, chacune des pressions normalisées ? Délimiter ensuite la fenêtre pendant laquelle le capteur est sous charge et le transitoire initial est exclu.

> [!INDICATION]
> Ne pas confondre la fraction de pression restante et la fraction de pression supprimée.

#### Solution

La normalisation est faite **capteur par capteur**. Si $P_j(0^-)$ est la pression avant la mise en charge à la position $j$, la grandeur tracée est

$$r_j(t)=\frac{P_j(t)}{P_j(0^-)}.$$

Elle vaut initialement 1. Il faut moyenner sur $[0{,}5\,;\,2]$ min : la durée utilisée au dénominateur est **1,5 min**, pas 2 min. La fraction supprimée est le complément à 1 de la fraction restante. Avec $t$ exprimé en minutes :

$$\boxed{d_j=100\left(1-\frac{1}{1{,}5}\int_{0{,}5}^{2} r_j(t)\,\mathrm dt\right)}.$$

On applique le calcul une fois pour l'avant, une fois pour le milieu et une fois pour l'arrière. Sur un tracé presque horizontal, on estime directement la hauteur moyenne ; sur un tracé plus variable, on peut relever des ordonnées équidistantes et estimer l'intégrale par trapèzes. La légende et les graduations de la figure 4 ne suffisent pas à attribuer des valeurs aux trois positions. Une baisse de 25 à 50 %, **objectif** de la partie, correspondrait à des ordonnées moyennes comprises entre 0,75 et 0,50.

> [!PIEGE]
> Les valeurs après 2 min mesurent la récupération après suppression de la traction. Les inclure dans la moyenne ferait porter le résultat sur un autre protocole.

**I.D — Problématique et organisation de l'étude.** On conserve la consigne de 40 N et on cherche maintenant à ne pas limiter le mouvement par une course de vérin insuffisante.

## Partie II — Étude de l'amplitude du déplacement de l'actionneur pour conserver un mouvement naturel

La géométrie se traite dans le plan de la figure 7. Le point $C$ peut monter, et la ceinture peut tourner autour de lui : la hauteur de $D$ ne se réduit donc pas à celle de $C$.

### Q3
> [!INDICATION]
> Les deux attaches du vérin 2 sont connues par rapport à des points de la ceinture basse. Exprimer le vecteur qui les relie sans utiliser l'orientation inconnue du vérin.

> [!INDICATION]
> Décomposer le vecteur porté par la ceinture haute dans la base fixe, puis prendre une norme.

#### Solution

Dans la base $(\vec x,\vec y)$ de la ceinture basse, $E$ a pour coordonnées $(a,0)$ et $C$ a pour coordonnées $(0,h)$. L'angle orienté de $\vec x$ vers $\vec x_3$ est $\varphi$. La fermeture géométrique s'écrit

$$\begin{aligned}
\overrightarrow{ED}
 &=\overrightarrow{EO}+\overrightarrow{OC}+\overrightarrow{CD}\\
 &=-a\vec x+h\vec y+b\vec x_3\\
 &=(b\cos\varphi-a)\vec x+(h+b\sin\varphi)\vec y .
\end{aligned}$$

Comme $\overrightarrow{ED}=l_2\vec y_2$ et que $\vec y_2$ est unitaire, la norme donne

$$\boxed{l_2(t)=\sqrt{(b\cos\varphi(t)-a)^2+(h(t)+b\sin\varphi(t))^2}}.$$

Un contrôle de signe est possible sans calcul : pour un petit $\varphi$ positif, le point $D$, situé à droite de $C$, monte par rapport à $C$. Sa cote verticale doit donc contenir **$+b\sin\varphi$**.

### Q4
> [!INDICATION]
> Inventorier les configurations accessibles depuis la pose sur l'utilisateur, pas seulement depuis la fin de la mise en précontrainte.

> [!INDICATION]
> Pour localiser les extrema, il est plus simple d'étudier le carré de la longueur que la racine carrée.

#### Solution

Développons la relation précédente :

$$l_2^2=a^2+b^2+h^2-2ab\cos\varphi+2bh\sin\varphi.$$

À angle fixé, la dérivée par rapport à $h$ vaut $2(h+b\sin\varphi)$, qui est positive. À hauteur fixée, la dérivée par rapport à $\varphi$ vaut $2b(a\sin\varphi+h\cos\varphi)$, positive entre 0 et $20^\circ$. Il suffit donc d'évaluer la longueur dans les configurations extrêmes prévues par le protocole.

| Configuration | $h$ | $\varphi$ | Longueur $l_2$ |
|---|---:|---:|---:|
| Pose | 100 mm | 0° | $\sqrt{50^2+100^2}\simeq111{,}8$ mm |
| Fin de la précontrainte sans flexion | 150 mm | 0° | $\sqrt{50^2+150^2}\simeq158{,}1$ mm |
| Flexion maximale après précontrainte | 150 mm | 20° | $\sqrt{(150\cos20^\circ-100)^2+(150+150\sin20^\circ)^2}\simeq205{,}4$ mm |

La course utile doit couvrir toute la différence :

$$\boxed{l_{2,\max}-l_{2,\min}\simeq93{,}6\ \mathrm{mm}}.$$

> [!PIEGE]
> La longueur maximale, environ 205 mm, n'est pas la course. Ne prendre que la différence entre la troisième et la deuxième ligne serait également insuffisant : la tige doit déjà se déplacer pour établir la précontrainte.

## Partie III — Élaboration du modèle de connaissance d'un actionneur linéaire placé sur un banc d'essai

**III.A — Étude de la dynamique en configuration de mise en précontrainte.** Le bâti bloque la distance $KH$. La grandeur $y$ n'est pas une variation de cette distance : c'est la **compression du ressort interne**. Le déplacement de l'ensemble 3 rend cette compression possible.

### Q5
> [!INDICATION]
> Isoler le solide en contact avec le capteur du banc. Chercher quelles actions sur ce solide ont une composante suivant la translation du guidage.

#### Solution

Isolons la **tige 4** dans le référentiel galiléen $R_0$. Elle est fixe, donc la somme des forces qui s'exercent sur elle est nulle par le théorème de la résultante dynamique. Adoptons $\vec y_0$ de $K$ vers $H$ ; avec cette convention, la poussée du ressort comprimé sur la tige est dirigée vers $-\vec y_0$.

Au départ $\ell=\ell_0$, donc il n'y a pas de terme constant de précharge à ajouter. À l'instant considéré, la compression est $y=\ell_0-\ell$. Le guidage idéal n'exerce pas d'action dans la direction de sa translation et le poids est perpendiculaire à cette direction. Il reste, sur $\vec y_0$,

$$\vec F_{\rm cap\to4}\cdot\vec y_0-K_{\rm res}y=0.$$

Ainsi **le capteur exerce sur la tige une force de projection $+K_{\rm res}y$**. La force exercée sur le capteur est opposée. Le signal de force du schéma d'asservissement est l'intensité de traction comptée positivement : $f=K_{\rm res}y$.

> [!METHODE]
> Préciser le sens de l'axe et écrire les deux indices « qui agit sur qui ». Le signe d'une projection change si l'on inverse l'axe ou si l'on échange les deux solides ; l'intensité mesurée ne change pas.

### Q6
> [!INDICATION]
> Écrire d'abord la loi des deux pignons dans le référentiel où leurs axes sont fixes. Traiter ensuite, séparément, le réducteur et la conversion rotation–translation.

#### Solution

Les vitesses de contact des dentures sont égales au point de roulement primitif. Pour deux roues à contact extérieur, cela impose des sens de rotation opposés et des vitesses angulaires inversement proportionnelles aux nombres de dents :

$$Z_1\omega_{1/3}+Z_2\omega_{2/3}=0.$$

Le rapport demandé, dans **l'ordre des indices de la question**, vaut donc

$$\boxed{\frac{\omega_{1/3}}{\omega_{2/3}}=-\frac{Z_2}{Z_1}=-1}.$$

En sortie du réducteur, $\omega_{1/3}=\lambda\omega_m$. La vis tourne ainsi à $-\lambda\omega_m$ et le solide 3, qui porte l'ensemble tournant, ne tourne pas par rapport au bâti. Dans la liaison hélicoïdale à pas direct, un tour fait avancer la vis d'un pas. La translation de 3 est celle de la vis suivant son axe :

$$\boxed{\vec V_{J,3/R_0}=-\lambda\frac{\mathrm{pas}}{2\pi}\omega_m\,\vec y_0}.$$

Le facteur $2\pi$ est nécessaire : le pas est fourni en mètres **par tour**, la vitesse moteur en radians par seconde.

### Q7
> [!INDICATION]
> Répartir les solides en deux groupes : ceux dont on conserve l'inertie de rotation, et celui dont on conserve la masse en translation. Ne pas ramener une seconde fois une inertie déjà donnée à la sortie du réducteur.

#### Solution

Pour une rotation, la contribution est $I\omega^2/2$ ; pour une translation pure, elle est $mV^2/2$. Les arbres ont une masse négligeable pour le calcul des énergies de translation, mais le tableau 3 fournit explicitement leurs inerties en rotation. Le carter moteur et le carter réducteur, eux, sont comptés dans $m_3$.

| Élément | Vitesse intervenant dans l'énergie | Énergie cinétique dans $R_0$ |
|---|---|---|
| Arbre moteur | $\omega_m$ | $I_m\omega_m^2/2$ |
| Réducteur et pignon 1, ramenés en sortie | $\lambda\omega_m$ | $I_r\lambda^2\omega_m^2/2$ |
| Vis et pignon 2 | $-\lambda\omega_m$ | $I_V\lambda^2\omega_m^2/2$ |
| Ensemble 3 | $|\lambda\,\mathrm{pas}\,\omega_m/(2\pi)|$ | $m_3(\lambda\,\mathrm{pas}/(2\pi))^2\omega_m^2/2$ |

Le signe d'engrènement est indispensable en cinématique mais disparaît dans l'énergie, qui est quadratique en vitesse.

### Q8
> [!INDICATION]
> Quel coefficient faut-il placer devant la vitesse moteur au carré pour que l'énergie d'un seul rotor fictif égale celle de tout le mécanisme ?

#### Solution

Les seuls termes non nuls sont les quatre termes de la Q7. En particulier, la tige 4 a une masse mais pas de vitesse dans cet essai. L'énergie totale est

$$E_c(\Sigma/R_0)=\frac{\omega_m^2}{2}\left[I_m+\lambda^2(I_r+I_V)+m_3\left(\lambda\frac{\mathrm{pas}}{2\pi}\right)^2\right].$$

Par définition du moment d'inertie équivalent **ramené au moteur** :

$$\boxed{I_{\rm eq}=I_m+\lambda^2(I_r+I_V)+m_3\left(\lambda\frac{\mathrm{pas}}{2\pi}\right)^2}.$$

> [!METHODE]
> Pour ramener une énergie au moteur, multiplier chaque inertie par le carré du rapport de sa vitesse à la vitesse moteur. Une masse en translation se traite de même avec le rapport $V/\omega_m$ ; le terme obtenu a bien pour unité le $\mathrm{kg\,m^2}$.

### Q9
> [!INDICATION]
> Tracer mentalement la frontière de $\Sigma$. Pour chaque action qui la traverse, examiner la vitesse de son point d'application ou le torseur cinématique du solide qui la reçoit.

#### Solution

Le capteur **du banc** ne fait pas partie de $\Sigma$. Son action sur 4 est un glisseur passant par $K$. Sa puissance est le produit scalaire de sa résultante par la vitesse de $K$ sur 4 : ce produit vaut zéro, même quand le capteur détecte un effort important.

Le bâti agit également sur le corps 0. Tout le corps étant fixe, l'action du bâti, même si elle comprend un moment, a une puissance nulle. Enfin, le poids de chaque élément travaille au travers de la vitesse de son centre de masse : les mouvements sont horizontaux et la pesanteur est dirigée suivant $\vec z_0$.

**Toutes les puissances mécaniques galiléennes extérieures sont donc nulles.** Le moteur n'a pas été oublié : le rotor et le carter sont tous deux dans $\Sigma$, de sorte que sa conversion électromécanique apparaîtra dans le bilan intérieur.

### Q10
> [!INDICATION]
> Séparer la conversion électromécanique, le stockage élastique et les pertes. Pour une action mutuelle entre deux solides, c'est la vitesse relative qui intervient dans la puissance intérieure.

#### Solution

Le couple sur le rotor et le couple opposé sur le carter forment une action mutuelle de puissance $c_m\omega_m$ puisque $\omega_m$ est précisément la vitesse rotor/carter. Les liaisons idéales n'ajoutent pas de terme dissipatif. Le modèle de rendement global, en marche motrice, retranche la fraction $1-\eta$ de la puissance mécanique fournie par le moteur.

Pendant la compression, le ressort soustrait de la puissance à la mise en mouvement des solides. La façon de déterminer son signe est de dériver son énergie stockée :

$$E_{\rm el}=\frac12 K_{\rm res}y^2.$$

La contribution élastique au bilan d'énergie **cinétique** vaut donc $-\mathrm dE_{\rm el}/\mathrm dt$. Le bilan intérieur est

$$\begin{aligned}
\mathcal P_{\rm int}
 &=c_m\omega_m-(1-\eta)c_m\omega_m-\frac{\mathrm dE_{\rm el}}{\mathrm dt}\\
 &=\eta c_m\omega_m-K_{\rm res}y\dot y .
\end{aligned}$$

> [!PIEGE]
> Si l'on passe à un bilan d'énergie mécanique totale, il faut déplacer $\dot E_{\rm el}$ au membre de gauche, et non compter une seconde fois une « perte dans le ressort ». Un ressort idéal restitue son énergie.

### Q11
> [!INDICATION]
> La tige est fixe dans le banc mais mobile **par rapport à 3**. Écrire la composition en un même point et utiliser la définition de la compression plutôt que celle de la longueur.

#### Solution

La vitesse au point $K$ du mouvement 4/0 est nulle :

$$\vec V_{K,4/0}=\vec V_{K,4/3}+\vec V_{K,3/0}=\vec 0.$$

Avec l'axe de $K$ vers $H$, lorsque 3 se déplace vers $K$, la longueur du ressort diminue. Ainsi $\vec V_{K,4/3}=-\dot\ell\,\vec y_0=\dot y\,\vec y_0$. Par ailleurs, le champ de vitesses de 3 en translation est uniforme : la vitesse de 3 en $K$ est celle déjà calculée en $J$. Par projection,

$$\dot y-\lambda\frac{\mathrm{pas}}{2\pi}\omega_m=0.$$

La conversion à retenir est donc

$$\boxed{K_{\rm trans}=\lambda\frac{\mathrm{pas}}{2\pi},\qquad \dot y=K_{\rm trans}\omega_m}.$$

### Q12
> [!INDICATION]
> Utiliser la même vitesse généralisée dans les deux membres du théorème de l'énergie cinétique. Le coefficient qui multiplie cette vitesse dans une puissance est un couple ramené à l'arbre.

#### Solution

La dérivée de l'énergie cinétique totale est $I_{\rm eq}\omega_m\dot\omega_m$. Il n'y a pas de puissance extérieure (Q9). En utilisant le bilan intérieur (Q10) et la conversion cinématique (Q11), il vient

$$I_{\rm eq}\omega_m\dot\omega_m=\eta c_m\omega_m-K_{\rm res}yK_{\rm trans}\omega_m.$$

Après simplification par $\omega_m$ en mouvement, puis prolongement de la loi de mouvement par continuité :

$$\boxed{I_{\rm eq}\dot\omega_m=\eta c_m-K_{\rm res}K_{\rm trans}y}.$$

Le coefficient $Q=\eta$ réduit le couple moteur dans ce modèle de pertes. Le coefficient $T=K_{\rm res}K_{\rm trans}$ convertit la compression en couple résistant. On peut vérifier ce dernier résultat par les unités : $K_{\rm res}y$ est une force ; la multiplication par un déplacement par radian fournit un couple.

### Q13
> [!INDICATION]
> Dériver la loi de transmission. Comparer ensuite les termes présents avec ceux de la forme canonique d'un oscillateur du second ordre.

#### Solution

La transmission étant constante, $\dot\omega_m=\ddot y/K_{\rm trans}$. L'équation cherchée s'écrit

$$\boxed{\ddot y+\frac{T K_{\rm trans}}{I_{\rm eq}}y=\frac{QK_{\rm trans}}{I_{\rm eq}}c_m}.$$

Dans la forme canonique, le coefficient de $\dot y$ serait $2\xi\omega_n$ avec $\omega_n^2=T K_{\rm trans}/I_{\rm eq}>0$. Ce terme est absent : **$\xi=0$**.

Pour un échelon $c_m=c_0$ et un départ au repos, la solution est $y(t)=(Q c_0/T)(1-\cos\omega_n t)$. Elle tourne périodiquement autour de la compression d'équilibre sans jamais s'y établir. Le rendement $\eta$ intervient sur l'amplitude de la sollicitation mais ne constitue pas un frottement visqueux dans l'équation obtenue. Cette conclusion concerne la **mécanique seule**, pas le système muni de ses boucles de commande.

**III.B — Étude de l'effort d'assistance nécessaire au soutien lombaire.**

**III.B.1 — Mise en place d'un modèle de connaissance.** La boucle de courant est supposée très rapide. Il reste à distinguer la chaîne qui produit le couple, le retour mécanique dû au ressort et les deux retours de mesure.

### Q14
> [!INDICATION]
> Lire le nom du signal de part et d'autre de chaque gain. En particulier, le signal à l'entrée positive du sommateur mécanique n'est pas le couple moteur seul.

#### Solution

Sous conditions initiales nulles, l'équation mécanique devient $I_{\rm eq}p\Omega_m=Q C_m-C_r$. Le courant d'induit produit le couple $C_m=k_c I_m(p)$. Comme le bloc après le courant fournit directement $Q C_m$, son gain est **$K_3=Q k_c$**.

Le retour mécanique transforme le déplacement $Y$ en couple de charge $C_r$. La loi $C_r=T Y$ donne **$K_5=T$**. Le signe négatif de ce couple est déjà représenté sur le sommateur ; il ne faut pas le reporter une nouvelle fois dans $K_5$.

### Q15
> [!INDICATION]
> La sortie du bloc est un déplacement, et son entrée une vitesse angulaire. Quelle opération temporelle manque-t-il après la conversion cinématique ?

#### Solution

La Q11 fournit la **vitesse** de compression à partir de la vitesse moteur. Or le ressort n'est pas préchargé et $y(0)=0$. La loi de Laplace est donc $pY=K_{\rm trans}\Omega_m$, soit

$$\boxed{H_6(p)=\frac{K_{\rm trans}}p}.$$

Ce bloc comprend un intégrateur. Mettre simplement $K_{\rm trans}$ reviendrait à appliquer la raideur du ressort à une vitesse plutôt qu'à une déformation.

### Q16
> [!INDICATION]
> Imposer une même force non nulle en consigne et en sortie. Que doivent alors valoir les deux signaux effectivement comparés ?

#### Solution

L'**erreur physique** vaut $F_c-F$. L'**écart au comparateur** de la figure 11 est différent, car les deux voies portent des gains :

$$\varepsilon_f=K_{\rm adapt}F_c-K_{\rm capt}Y.$$

À force effectivement obtenue $F=F_c$, la déformation vaut $Y=F_c/K_{\rm res}$. L'écart doit s'annuler quelle que soit la valeur constante de la consigne, pas seulement pour une consigne nulle. Cela fixe

$$\boxed{K_{\rm adapt}=\frac{K_{\rm capt}}{K_{\rm res}}}.$$

Le symbole $K_{\rm trans}$ demandé dans le libellé paraît être une coquille pour $K_{\rm capt}$. Le premier convertit une rotation en translation ; il n'intervient pas dans la comparaison statique de deux images de la force. La figure 14 et la demande explicite de la Q20 lèvent l'ambiguïté.

> [!METHODE]
> Adapter les voies de mesure ne prouve pas encore que la boucle sera précise. Cela garantit seulement que « écart nul au comparateur » et « force obtenue égale à la consigne » correspondent au même équilibre.

**III.B.2 — Réglage de la boucle d'asservissement de la vitesse angulaire du moteur.**

### Q17
> [!INDICATION]
> Pour étudier le suivi de la consigne de vitesse en boucle ouverte, annuler l'autre entrée du schéma. Compter les intégrateurs puis identifier le terme qui relève la phase.

> [!INDICATION]
> La marge de phase se calcule à la coupure en gain, imposée ici par le tableau 4.

#### Solution

À $C_r=0$, la chaîne directe de la figure 12 est le produit du PI, du gain $K_1K_3/R$ et de l'intégrateur mécanique. Avec un retour unitaire :

$$H_{\rm BO\,v}(p)=\frac{K_iK_1K_3}{R I_{\rm eq}}\frac{1+\tau_i p}{\tau_i p^2}.$$

Les deux intégrateurs contribuent chacun pour $-90^\circ$. Le numérateur $1+\mathrm i\tau_i\omega$ contribue pour $+\arctan(\tau_i\omega)$. Ainsi, avec les angles exprimés en degrés :

$$\arg H_{\rm BO\,v}(\mathrm i\omega)=-180^\circ+\arctan(\tau_i\omega).$$

À $10\ \mathrm{rad\,s^{-1}}$ la marge de phase doit être au moins égale à $80^\circ$. On règle au seuil :

$$\boxed{\tau_i=\frac{\tan80^\circ}{10}\simeq0{,}567\ \mathrm s}.$$

Il s'agit d'une **valeur minimale** pour cette coupure, non de l'unique constante de temps possible. Pour le critère de perturbation, le couple résistant constant doit être équilibré par une commande constante. L'action intégrale du PI autorise cette commande non nulle avec une erreur permanente de vitesse nulle ; un correcteur seulement proportionnel exigerait un écart permanent pour produire cette même commande.

### Q18
> [!INDICATION]
> Un gain proportionnel positif déplace la courbe de gain en décibels sans déplacer la courbe de phase. Quelle translation verticale faut-il appliquer au tracé pour $K_i=1$ ?

#### Solution

Soit $A_{10}$ l'ordonnée en dB de la courbe de gain à la coupure souhaitée. La nouvelle ordonnée doit satisfaire $A_{10}+20\log_{10}K_i=0$. On a donc

$$\boxed{K_i=10^{-A_{10}/20}}.$$

On peut contrôler le sens de cette correction sans le graphique : un gain initial positif en dB à la pulsation visée appelle un $K_i$ inférieur à 1. On peut aussi calculer le résultat par le module complexe. À la pulsation $\omega_0$ :

$$|H_{\rm BO\,v}(\mathrm i\omega_0)|=\frac{K_iK_1K_3}{R I_{\rm eq}}\frac{\sqrt{1+(\tau_i\omega_0)^2}}{\tau_i\omega_0^2}.$$

En imposant le module unité et en utilisant la Q17, on trouve

$$\boxed{\frac{K_iK_1K_3}{R I_{\rm eq}}=\omega_0\sin80^\circ\simeq9{,}85\ \mathrm{s^{-1}}}.$$

C'est le **gain groupé** qui est ainsi déterminé. Le texte conserve les graduations mais pas le tracé de la figure 13, et ne donne pas les valeurs du gain moteur-modulateur et de l'inertie nécessaires pour isoler numériquement $K_i$.

**III.B.3 — Simplification du modèle de connaissance.** Pour transformer les schémas-blocs, le moyen le plus sûr est d'introduire un nom pour le signal conservé, puis d'éliminer les autres signaux par les équations.

### Q19
> [!INDICATION]
> Partir de la sortie de $H_2$ et refermer seulement le retour de couple du ressort. La prise de mesure de vitesse doit ensuite restituer la vitesse réelle, même si elle est déplacée sur une ligne portant un déplacement.

#### Solution

Notons $U$ la commande de couple en sortie de $H_2$. Le moteur reçoit $U-K_5Y$. Dans le schéma initial :

$$\begin{aligned}
I_{\rm eq}p\Omega_m&=U-K_5Y,\\
Y&=H_6\Omega_m.
\end{aligned}$$

En éliminant $\Omega_m$, on trouve

$$Y=\frac{H_6}{1+K_5H_6/(I_{\rm eq}p)}\,\frac{U}{I_{\rm eq}p}.$$

La figure 14 a déjà conservé le bloc $1/(I_{\rm eq}p)$. Le facteur qui reste à placer en série est donc

$$\boxed{H_8=\frac{H_6}{1+K_5H_6/(I_{\rm eq}p)}}.$$

Le retour de vitesse part maintenant de $Y$. Pour qu'il n'y ait aucune modification de la vitesse mesurée, il faut $H_9Y=\Omega_m$. Or la relation cinématique $Y=H_6\Omega_m$ reste vraie en présence du ressort :

$$\boxed{H_9=\frac{1}{H_6}}.$$

> [!PIEGE]
> L'entrée de $H_8$ n'est pas la vraie vitesse moteur : c'est le signal fictif $U/(I_{\rm eq}p)$ avant prise en compte du retour de couple. En revanche, $H_9Y$ doit être la vraie vitesse.

### Q20
> [!INDICATION]
> Remplacer la mesure du déplacement par sa valeur en fonction de la force. Chercher un facteur commun aux deux termes du comparateur.

#### Solution

La figure 14 élabore un écart adapté. Avec le résultat de la Q16, cet écart devient

$$K_{\rm adapt}F_c-K_{\rm capt}Y=\frac{K_{\rm capt}}{K_{\rm res}}(F_c-F).$$

La figure 15 calcule d'abord l'écart en newtons $F_c-F$. Le gain juste après ce comparateur doit donc valoir

$$\boxed{K_{10}=\frac{K_{\rm capt}}{K_{\rm res}}}.$$

On ne supprime pas le capteur en adoptant le retour unitaire : on rend son effet par un facteur dans la voie directe.

### Q21
> [!INDICATION]
> Refermer la boucle de vitesse, pas la boucle de force. Repérer si la raideur du ressort est en amont ou en aval du prélèvement de $Y$.

#### Solution

Entre l'écart de vitesse et $Y$, la chaîne directe est $D=H_2H_8/(I_{\rm eq}p)$. Le gain de retour est $H_9$, puisque $K_\Omega=1$. L'équation du sommateur est

$$Y=D(\Omega_c-H_9Y).$$

On en déduit $Y/\Omega_c=D/(1+DH_9)$. Il reste à convertir $Y$ en $F$ par la raideur, **après** cette boucle :

$$\boxed{G(p)=\frac{K_{\rm res}H_2(p)H_8(p)}{I_{\rm eq}p+H_2(p)H_8(p)H_9(p)}}.$$

Le correcteur de force ne figure pas dans ce résultat : $G$ est précisément le procédé qu'il va commander.

**III.B.4 — Analyse des performances de l'asservissement en force.**

### Q22
> [!INDICATION]
> Le gain $K_{\rm cor}$ change la pulsation de coupure sans changer la phase à pulsation fixée. Traduire la marge minimale en phase à ne pas franchir à la coupure.

> [!INDICATION]
> Si le tracé de Bode manque, utiliser la fonction $G$ non simplifiée de la page 11 et le gain d'adaptation fourni plus loin dans le code. Vérifier séparément la marge de gain.

#### Solution

Pour $K_{\rm cor}=1$ la boucle ouverte est $K_{10}G(p)$. Une marge de phase de $60^\circ$ correspond à une phase de $-120^\circ$ à la coupure. La procédure graphique est de chercher cette phase sur le diagramme du bas, puis de reporter la pulsation sur le diagramme du haut : le gain qu'il manque pour atteindre 0 dB est le gain maximal à ajouter.

Faisons le même calcul avec les coefficients de $G$. Posons $D(p)=a_0+a_1p+a_2p^2$ avec les coefficients donnés en III.B.3. La phase de boucle est celle de $G$ :

$$\arg G(\mathrm i\omega)=-90^\circ+\arctan(\tau_i\omega)-\arg D(\mathrm i\omega).$$

On prend l'argument du nombre complexe $a_0-a_2\omega^2+\mathrm i a_1\omega$ **dans son quadrant**. Avec $\tau_i=0{,}567\ \mathrm{s}$, la phase atteint $-120^\circ$ vers $10{,}4\ \mathrm{rad\,s^{-1}}$. À cette pulsation $\omega_*$, le module se calcule par

$$|G(\mathrm i\omega_*)|=\frac{1{,}2\times10^{-5}\sqrt{1+(\tau_i\omega_*)^2}}{\omega_*\sqrt{(a_0-a_2\omega_*^2)^2+(a_1\omega_*)^2}}.$$

Avec $K_{10}=0{,}0277$ (figure 19), le gain initial à cette pulsation est proche de $-75\ \mathrm{dB}$. La limite en gain naturel est

$$\boxed{K_{\rm cor,lim}\simeq\frac{1}{1{,}77\times10^{-4}}\simeq5{,}65\times10^3}.$$

Pour la marge de gain, on cherche un passage à $-180^\circ$. Or la partie réelle de $D(\mathrm i\omega)/(1+\mathrm i\tau_i\omega)$ est

$$\frac{a_0+(\tau_i a_1-a_2)\omega^2}{1+\tau_i^2\omega^2}>0.$$

Le déphasage de $G$ n'atteint donc pas $-180^\circ$ à pulsation finie ; la marge de gain est infinie par convention. **C'est la marge de phase qui limite le réglage.** La suite emploie 5400, compatible avec la lecture graphique et en deçà de la limite issue de la fonction arrondie.

> [!PIEGE]
> Ne pas recommencer ce réglage avec l'équation d'ordre réduit de la Q24 : elle est introduite pour la résolution temporelle ultérieure, pas pour remplacer le diagramme de la Q22.

### Q23
> [!INDICATION]
> Distinguer « arriver assez vite à la consigne » de « ne jamais faire monter la traction trop brutalement ». Ces deux exigences ne se lisent pas de la même manière sur une courbe.

#### Solution

Le tableau 5 impose à la fois un temps de réponse maximal et une **borne sur la pente de montée**. La figure 11 règle la dynamique des boucles mais ne comporte aucun bloc qui limite la vitesse demandée au moteur. Un échelon de 40 N peut ainsi produire une demande initiale de vitesse très grande. Le critère non modélisé comme limitation physique est celui des **$100\ \mathrm{N\,s^{-1}}$**.

Sur la réponse expérimentale de la figure 17, il faut examiner la **portion la plus raide**. Si la montée est une rampe, on choisit deux points éloignés sur sa partie rectiligne et on évalue $\Delta f/\Delta t$. Si la pente varie, c'est sa valeur maximale qu'il faut comparer à 100. Par exemple, parcourir 10 N en moins de $0{,}10\ \mathrm{s}$ montrerait nécessairement une infraction à la borne.

La figure extraite ne conserve pas la rampe expérimentale. La limitation introduite ensuite est cohérente avec l'intention de représenter une montée réelle limitée, mais sa présence **dans le modèle suivant** ne démontre pas, à elle seule, le respect expérimental du critère.

**III.B.5 — Amélioration du modèle : mise en place d'une limitation en vitesse angulaire.** Une saturation agit sur un signal dans le domaine temporel. On conserve l'équation différentielle de la partie linéaire et on recalcule l'entrée de cette partie à partir de l'état courant.

### Q24
> [!INDICATION]
> Nommer les deux composantes de l'état. La dérivée de la première est déjà une composante de l'état ; seule la dérivée de la seconde demande l'équation du procédé.

#### Solution

Écrivons $E_1=f$ et $E_2=\dot f$. Par définition, $\dot E_1=E_2$. L'équation simplifiée $\ddot f+18\dot f=1{,}18\omega_c$ fournit l'autre dérivée :

$$G(E,\omega_c,t)=\begin{pmatrix}E_2\\1{,}18\omega_c-18E_2\end{pmatrix}.$$

La condition initiale est $E(0)=(0,0)^{\mathsf T}$. La loi n'a pas de dépendance explicite en $t$, mais elle dépend de l'entrée $\omega_c$ qui sera calculée dans la boucle de retour. À ce stade il ne faut donc pas remplacer $\omega_c$ par une constante arbitraire.

### Q25
> [!INDICATION]
> Respecter l'ordre des composantes du vecteur d'état, et renvoyer ses deux **dérivées**, pas l'état au pas suivant.

#### Solution

```python
def G(E, wc, t):
    f, df = E
    ddf = 1.18 * wc - 18.0 * df
    return [float(df), ddf]
```

Le premier élément renvoyé est une vitesse de variation de force, le second une accélération de variation de force. L'intégrateur numérique se chargera d'avancer dans le temps. L'argument `t` respecte la signature demandée, même si l'expression de `ddf` ne l'utilise pas directement.

### Q26
> [!INDICATION]
> Dans le comparateur extérieur, quelle composante de `E` a la même unité que `Fcons` ? Parcourir ensuite les blocs jusqu'à l'entrée de `G`.

#### Solution

Le signal de retour est la force, donc `E[0]`, et non `E[1]` qui est sa dérivée. Sans limitation, les deux gains multiplient simplement l'erreur :

```python
def FBFsl(E, t):
    Fcons = 40.0
    K10 = 0.0277
    Kcor = 5400.0
    erreur = Fcons - E[0]
    wc = Kcor * K10 * erreur
    return G(E, wc, t)
```

Pour un départ au repos, le signe de la demande est positif : la commande doit augmenter la compression. Inverser les termes de `erreur` changerait la contre-réaction en réaction positive.

### Q27
> [!INDICATION]
> Calculer d'abord la demande que produirait le correcteur seul. Ne modifier que ce signal et prévoir les deux sens de déplacement.

#### Solution

```python
def FBFal(E, t):
    Fcons = 40.0
    K10 = 0.0277
    Kcor = 5400.0
    wcmax = 1250.0
    demande = Kcor * K10 * (Fcons - E[0])
    wc = max(-wcmax, min(wcmax, demande))
    return G(E, wc, t)
```

Si la demande est comprise entre les bornes, elle est inchangée. Au-dessus de la borne supérieure, le moteur reçoit `wcmax` ; au-dessous de la borne inférieure, il reçoit `-wcmax`. À l'instant initial de l'essai à 40 N, la demande non limitée vaut environ $5983\ \mathrm{rad\,s^{-1}}$ : le limiteur agit donc effectivement dès le début.

> [!PIEGE]
> Il ne faut ni écrêter la force obtenue à 40 N, ni imposer directement `E[1] = 100`. Ces modifications supprimeraient une partie de la dynamique que l'on veut précisément tester.

### Q28
> [!INDICATION]
> Relever une valeur finale, un maximum, un temps d'entrée **définitive** dans une bande, et une pente maximale. Quels critères du tableau 5 ne sont pas des lectures temporelles ?

> [!INDICATION]
> Pour refaire la simulation sans la figure, séparer la phase où la commande est saturée de celle où elle redevient proportionnelle à l'erreur. Au changement de régime, la force et sa dérivée sont continues.

#### Solution

Le gain sur l'erreur est $k=5400\times0{,}0277=149{,}58$. La commande est d'abord saturée à $1250\ \mathrm{rad\,s^{-1}}$. Durant cette phase, $v=\dot f$ vérifie $\dot v+18v=1{,}18\times1250$ et part de zéro. D'où

$$\begin{aligned}
v(t)&=v_L(1-\mathrm e^{-18t}),\\
f(t)&=v_L\left(t-\frac{1-\mathrm e^{-18t}}{18}\right),\\
v_L&=\frac{1{,}18\times1250}{18}\simeq81{,}94\ \mathrm{N\,s^{-1}}.
\end{aligned}$$

La valeur $v_L$ est aussi une **borne globale** de la pente positive : même après la première phase, l'entrée de l'équation de $v$ ne peut pas dépasser $1{,}18\times1250$. La montée ne peut donc pas atteindre $100\ \mathrm{N\,s^{-1}}$.

La désaturation a lieu lorsque $k(40-f)=1250$. À cet instant $t_s\simeq0{,}442\ \mathrm{s}$, l'erreur restante vaut $e_s\simeq8{,}36\ \mathrm N$ et la pente vaut $v_s\simeq81{,}9\ \mathrm{N\,s^{-1}}$. En régime proportionnel, l'erreur $e=40-f$ vérifie

$$\ddot e+18\dot e+1{,}18k e=0.$$

Pour reproduire les chiffres, on peut évaluer la solution amortie ci-dessous avec $u=t-t_s$ et $\omega_d=\sqrt{1{,}18k-9^2}\simeq9{,}77\ \mathrm{rad\,s^{-1}}$ :

$$e(t_s+u)=\mathrm e^{-9u}\left(e_s\cos(\omega_du)+\frac{9e_s-v_s}{\omega_d}\sin(\omega_du)\right).$$

Les oscillations suivantes sont trop petites pour déclencher à nouveau la saturation. La réponse du modèle se compare alors au tableau 5 :

| Exigence | Comment l'évaluer à 40 N | Résultat calculé |
|---|---|---|
| Id1.1, dépassement | Comparer le pic à 41 N | 40,73 N environ, soit 1,8 % : conforme |
| Id1.2, précision | Comparer l'erreur finale à 0,4 N | La solution amortie tend vers $e=0$ : conforme |
| Id1.3, temps de réponse | Chercher la dernière entrée dans $[38,42]\ \mathrm N$ | Environ 0,53 s, donc moins de 1 s : conforme |
| Id1.3, pente maximale | Comparer $\max\dot f$ à 100 N/s | Environ 82 N/s : conforme |

**Le modèle avec limitation satisfait les exigences temporelles pour l'échelon de 40 N.** Les marges de phase et de gain sont des caractéristiques de boucle ouverte linéaire ; on ne les déduit pas de la réponse saturée de la figure 21.

> [!METHODE]
> La largeur de la bande de temps de réponse, la limite de dépassement et l'erreur permanente admissible donnent ici trois seuils différents : 2 N, 1 N et 0,4 N. Les calculer avant de lire la courbe évite de juger trois critères avec la même bande.

## Partie IV — Synthèse et ouverture de l'étude

**IV.A — Validation du modèle de connaissance et de la commande optimisée.** Un bon accord entre deux courbes ne répond à une question de validation que si l'on sait ce que représente chacune des deux courbes.

### Q29
> [!INDICATION]
> Déterminer d'abord si l'on cherche à vérifier la fidélité d'un modèle ou la conformité d'une commande. Dans le second cas, l'un des deux termes de la comparaison doit provenir du cahier des charges.

> [!INDICATION]
> Exploiter le rôle attribué à la figure 22 par le texte, puis choisir un écart pour lequel on peut donner des critères chiffrés.

#### Solution

La figure 23 distingue le commanditaire C (attendu), le laboratoire L (mesuré) et la simulation S (calculé). La figure 22 confronte S et L sur le même banc, pour quatre amplitudes de consigne. Le texte précise que **cet accord valide le modèle de connaissance**. Mais deux réponses pourraient être très proches l'une de l'autre et toutes deux trop lentes : **S–L ne suffit pas à valider la commande vis-à-vis des exigences.**

Choisissons **l'écart S–C**. La commande est celle de la figure 18, avec les réglages de la figure 20. Le tableau 1 demande 40 N par actionneur, avec une flexibilité inférieure à 2,5 % ; le tableau 5 précise les exigences sur la réponse. Dans la configuration de précontrainte :

- la force simulée s'établit à 40 N : la précision finale demandée est respectée ;
- la force maximale simulée est proche de 40,73 N, inférieure aux 41 N autorisés en dépassement ;
- le temps de réponse est d'environ 0,53 s contre une limite de 1 s ;
- la plus grande pente est proche de 82 N/s contre une limite de 100 N/s.

Ces valeurs sont celles du calcul de la Q28. **La comparaison à C valide la commande au point de fonctionnement nominal**, sur le modèle dont la confrontation à L est donnée comme satisfaisante.

Que peut-on étendre aux quatre essais ? Pour le vérifier sans inventer de lecture graphique, on peut faire varier la consigne dans la fonction de Cauchy de la Q27. Voici un calcul reproductible des pics du **modèle simplifié** :

```python
import numpy as np
from scipy.integrate import odeint

def pic(Fcons):
    def cauchy(E, t):
        demande = 5400.0 * 0.0277 * (Fcons - E[0])
        wc = max(-1250.0, min(1250.0, demande))
        return G(E, wc, t)

    t = np.linspace(0.0, 2.0, 20001)
    etats = odeint(cauchy, [0.0, 0.0], t)
    return etats[:, 0].max()
```

| Consigne | Pic calculé | Dépassement relatif approximatif |
|---:|---:|---:|
| 10 N | 10,54 N | 5,4 % |
| 20 N | 20,71 N | 3,6 % |
| 30 N | 30,73 N | 2,4 % |
| 40 N | 40,73 N | 1,8 % |

La saturation empêche d'obtenir les quatre réponses par simple changement d'échelle. Un dépassement inférieur à 1 N n'est pas nécessairement inférieur à 2,5 % de **chaque** consigne. Si l'on imposait cette dernière condition sur toute la série d'essais, on ne pourrait pas conclure à une conformité générale. Ces pics ne sont pas présentés comme des mesures sur la figure 22.

**IV.B — Étude du système perturbé.** La nouvelle entrée n'est pas appliquée au moteur. Elle agit directement sur la déformation qui détermine l'effort.

### Q30
> [!INDICATION]
> Lire le sommateur où apparaît $Y_{\rm pert}$, et non celui de consigne. Deux grandeurs additionnées doivent être de même nature physique.

#### Solution

Sur la figure 24, la perturbation s'ajoute au déplacement issu de la transmission. La somme est ensuite multipliée par la raideur pour donner une force. Ainsi **$y_{\rm pert}$ est une longueur, exprimée en mètres dans le SI**.

Lorsque le patient fléchit le tronc, les points de fixation ne restent plus à distance constante. Le mouvement relatif des ceintures peut imposer, le long d'un actionneur, une variation de compression du ressort qui ne provient pas d'une rotation commandée du moteur. C'est cette contribution cinématique extérieure que peut représenter $y_{\rm pert}$.

L'objectif est de passer de « l'actionneur établit 40 N sur un banc bloqué » à « l'actionneur sait-il **maintenir** cette assistance quand l'utilisateur bouge ? ». Cela relève du **rejet de perturbation** et non d'un changement de consigne en force.

### Q31
> [!INDICATION]
> Distinguer la mise en charge initiale de ce qui se produit après l'introduction de la perturbation. Séparer aussi une excursion transitoire du retour éventuel à la valeur prescrite.

> [!INDICATION]
> À un équilibre sous déplacement imposé constant, examiner successivement la vitesse réelle du moteur, l'erreur d'entrée du PI, puis l'erreur de force.

#### Solution

La légende situe la perturbation à $t=0{,}8\ \mathrm{s}$. **Avant cette date**, l'actionneur répond à l'échelon non perturbé ; pour le modèle précédent, il est déjà dans la bande de réponse à 5 %. **Pendant la variation de déplacement**, la compression totale change et la force reçoit la contribution directe $K_{\rm res}y_{\rm pert}$. Si la force devient trop grande, l'erreur de force devient négative et le moteur est commandé de façon à diminuer la compression qu'il produit lui-même ; si la force baisse, l'action correctrice est inverse.

**Après stabilisation du déplacement**, sous réserve que la course et la commande permettent l'équilibre, le moteur peut compenser ce décalage de position. Sa vitesse finale est nulle. Pour que l'état du PI de vitesse soit constant, son erreur d'entrée doit être nulle, donc la consigne de vitesse doit également être nulle. La loi proportionnelle de force suivie de la saturation symétrique ne donne zéro que pour une erreur de force nulle. La valeur finale attendue est ainsi **40 N**, même si la position finale du mécanisme a changé.

Pour juger la figure 26, il faudrait relever le minimum, le maximum et la durée de l'écart après $0{,}8\ \mathrm{s}$. Pour l'exigence Id1 du tableau 1, un écart de plus de 1 N à 40 N sortirait de la tolérance. Une valeur finale correcte ne garantit donc pas que l'assistance reste dans la tolérance **tout au long du mouvement**. Dans le texte disponible, ni le profil temporel de la figure 25 ni les excursions de la figure 26 ne sont lisibles : on peut expliquer le rejet attendu, pas certifier l'amplitude du transitoire simulé.

> [!PIEGE]
> La borne sur la vitesse commandée au moteur borne la pente de force dans le modèle non perturbé de la Q28. Un déplacement extérieur qui varie rapidement agit aussi sur la force : il ne passe pas par ce limiteur de commande.

### Q32
> [!INDICATION]
> Pour confronter S et L, il faut pouvoir reproduire sur le banc **les mêmes entrées** que dans la simulation. Quelle entrée change entre la figure 22 et la figure 26 ?

#### Solution

**Pour le cas perturbé, non.** La configuration d'essai de III.A impose un point $H$ fixe et un capteur supposé indéformable en $K$, fixe lui aussi. Elle permet de demander au moteur de comprimer le ressort interne mais pas d'imposer, en plus, un mouvement relatif des attaches reproduisant $y_{\rm pert}(t)$. Sans cette entrée de laboratoire, il n'existe pas de mesure comparable à la figure 26 pour évaluer S–L.

Il faudrait, par exemple, monter l'une des attaches sur un axe mobile commandé en position, mesurer le déplacement imposé et enregistrer la force sous la même consigne de 40 N. **Pour la précontrainte sans cette perturbation, en revanche, le banc permet bien l'étude de S–L** : c'est l'objet des essais de la figure 22.

## Bilan

- **Dimensionner une course** : prendre la norme du vecteur entre attaches, puis chercher maximum et minimum sur le protocole complet. Le déplacement de précontrainte compte autant que la flexion.
- **Passer de la cinématique à la dynamique** : choisir une seule vitesse de référence pour l'énergie cinétique ; conserver le signe des puissances motrice et élastique. Une extrémité fixe peut transmettre une force sans fournir de puissance.
- **Régler des boucles imbriquées** : régler d'abord la vitesse, identifier les grandeurs réellement mesurées, puis régler la force. La phase détermine où placer la coupure ; le gain détermine comment l'y placer.
- **Simuler une limitation** : borner la commande à chaque évaluation de la fonction de Cauchy, pas l'état calculé. Vérifier séparément le pic, l'erreur finale, la pente et le temps de réponse.
- **Conclure avec la bonne comparaison** : S–L établit la fidélité d'un modèle pour un essai donné ; S–C ou L–C juge une performance par rapport à une exigence. Aucune de ces comparaisons sur un banc à extrémités fixes ne constitue, à elle seule, un essai de mouvement du patient.
