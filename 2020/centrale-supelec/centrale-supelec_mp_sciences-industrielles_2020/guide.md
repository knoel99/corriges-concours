# Centrale-Supélec MP — Sciences industrielles 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deux chariots reçoivent la même consigne : cela suffit-il pour que les deux demi-voiles de la Seine Musicale parcourent la même distance ? Le sujet fait tester cette hypothèse à trois niveaux : consigne théorique, simulation sous vent dissymétrique, puis commande corrigée répétée sur une journée. Il faut notamment distinguer **une bonne vitesse finale** et **une bonne position finale**.

| Partie | Questions | Travail principal |
|---|---|---|
| I. Introduction | Q1–Q3 | Passer de la pente d’une courbe d’azimut à l’aire d’un trapèze de vitesse. |
| II. Boucle ouverte | Q4–Q6 | Exploiter une simulation et comparer les résultats aux seuils du cahier des charges. |
| III. Boucle fermée d’un chariot | Q7–Q29 | Ramener efforts et inerties à l’arbre moteur, construire le modèle d’une machine à courant continu, régler un PI. |
| IV. Conclusion | Q30–Q31 | Analyser la dérive en position et le signe d’une correction de synchronisation. |

**Gestion des 4 h.** Un découpage possible est de consacrer 35 min à la prise en main et aux parties I–II, 1 h 35 à la mécanique de III.A, 1 h 15 à la commande de III.B–C et 35 min à la synchronisation et aux vérifications. Les questions de roulement, de résultante verticale et d’adaptation de consigne sont accessibles indépendamment de l’intégration du vent. De même, la FTBO fournie en Q26 permet de reprendre l’automatique sans avoir terminé Q24.

**Notations à surveiller.** Le rayon de la voie intervient dans le passage de l’angle de la voile à la course du chariot ; le rayon du galet intervient dans le passage de la rotation du moteur à cette même course. En automatique, on notera $R_e$ la résistance d’induit. Pour les figures dont seuls les textes et les axes subsistent, les solutions précisent si la valeur est une annotation, un calcul ou un simple recoupement.

## Partie I — Introduction

On étudie d’abord le mouvement du soleil, puis celui de la voile. Le premier fixe une **distance angulaire à rattraper** ; le second doit parcourir cette distance en un temps court sans dépasser une vitesse imposée.

### Q1
> [!INDICATION]
> Sur un diagramme angle–temps, quelle caractéristique géométrique représente une vitesse instantanée ? Ne pas prendre la pente moyenne sur 24 h.

> [!INDICATION]
> Sur la tangente la plus inclinée, choisir deux points assez éloignés. Regarder dans quelle unité est graduée l’abscisse avant de passer à l’intervalle de poursuite.

#### Solution

Sur la portion la plus raide de la courbe d’azimut, on trace une tangente. Pour deux points de cette **tangente**, d’écart vertical $\Delta\varphi$ en degrés et d’écart horizontal $\Delta h$ en heures, la lecture à faire est
$$\Omega_{a\max}\simeq\frac{|\Delta\varphi|}{3600\,|\Delta h|}\quad\text{en degrés par seconde}.$$

Le déplacement réel pendant un quart d’heure est l’intégrale de la vitesse sur ce quart d’heure. Pour dimensionner le déplacement, on utilise la borne
$$|\varphi_a(t+900\,\mathrm{s})-\varphi_a(t)|\le 900\,\mathrm{s}\,\Omega_{a\max}.$$
Elle donne une estimation du déplacement maximal lorsque la pente varie peu près de son maximum sur 15 min.

La figure 3 extraite donne les graduations, mais pas la courbe : aucun couple de points de la tangente ne peut être annoncé comme lu. En revanche, le sujet cite plus loin une course de chariot de 3,20 m sur un rail de 22,750 m de rayon. **Si on l’identifie à la course de dimensionnement**, l’angle correspondant est
$$\varphi_{\mathrm{course}}=\frac{3{,}20}{22{,}750}\frac{180}{\pi}\ {}^\circ\simeq 8{,}06^\circ.$$
On retrouve ainsi un ordre de grandeur de **$8^\circ$ par quart d’heure**, soit environ **$32^\circ/\mathrm h$** ou **$9\times10^{-3}\ {}^\circ/\mathrm{s}$**. Ce recoupement ne remplace pas une mesure précise de la tangente.

### Q2
> [!INDICATION]
> Dessiner séparément les deux triangles et le rectangle central. Quelle grandeur physique a pour unité le produit d’une vitesse angulaire par une durée ?

#### Solution

Le déplacement vaut $\int_{t_0}^{t_3}\Omega(t)\,\mathrm dt$. Sur chacune des rampes, la vitesse moyenne est la moitié de la vitesse maximale. La contribution des deux rampes est donc celle de **3 s à pleine vitesse**, alors que leur durée effective est 6 s :
$$\varphi_{a\max}=2\left(\frac{3\,\mathrm{s}}{2}\Omega_{\max}\right)+d_{\mathrm{cste}}\Omega_{\max}.$$
Il reste à isoler la durée du plateau :
$$\boxed{d_{\mathrm{cste}}=\frac{\varphi_{a\max}}{\Omega_{\max}}-3\,\mathrm{s}}$$
Pour une course d’environ $8{,}06^\circ$ et un plafond de $0{,}18^\circ/\mathrm{s}$, on obtient environ **42 s**. Le résultat positif est cohérent avec un profil comportant bien un plateau.

> [!PIEGE]
> $\Omega_{a\max}$ est la vitesse du soleil, tandis que $\Omega_{\max}$ est la vitesse de palier de la voile. Elles n’ont pas le même rôle : la voile rattrape en moins d’une minute un déplacement accumulé en un quart d’heure.

### Q3
> [!INDICATION]
> Pour obtenir le temps de mouvement, compter cette fois les durées réellement écoulées dans chaque phase.

#### Solution

Les rampes prennent 3 s chacune. En ajoutant leur durée au résultat précédent :
$$\begin{aligned}
d_{\mathrm{totale}}&=d_{\mathrm{cste}}+6\,\mathrm{s},\\
d_{\mathrm{totale}}&=\frac{\varphi_{a\max}}{\Omega_{\max}}+3\,\mathrm{s}.
\end{aligned}$$

À la vitesse maximale autorisée, le plus grand angle qui conduirait à **exactement** 60 s est $(60-3)\times0{,}18=10{,}26^\circ$. La course estimée à environ $8^\circ$ est en dessous de ce seuil : le mouvement dure **environ 48 s**, et la vitesse prescrite n’excède jamais **$0{,}18^\circ/\mathrm{s}$**. Les deux exigences sont donc compatibles **pour la consigne théorique**. Rien n’établit encore que la motorisation reproduit cette consigne.

## Partie II — Analyse de la commande en boucle ouverte du déplacement de la voile solaire

Dans le modèle en boucle ouverte, on agit sur une tension sans corriger la vitesse à partir d’une mesure. Il faut donc examiner la **sortie simulée**, et non réutiliser comme résultat la vitesse limite qui a servi à construire la commande.

### Q4
> [!INDICATION]
> Convertir la course du point $C_G$ en angle au centre. Pour invalider une limite de vitesse instantanée, est-il indispensable de connaître exactement la plus grande pente ?

#### Solution

La figure 9 repère $x=3{,}651$ m à $t=49$ s, soit la course terminale également repérée sans vent en figure 10. Le mouvement s’effectue en **moins de 60 s** : Id 1.2 est vérifiée.

La longueur d’arc vaut $R\varphi_G$ si l’angle est exprimé en radians. Ainsi la course correspond à environ $9{,}20^\circ$. Même en répartissant uniformément cette course sur les 49 s, il faudrait la vitesse
$$\overline{\Omega}=\frac{3{,}651}{22{,}750\times49}\frac{180}{\pi}\ {}^\circ/\mathrm{s}\simeq0{,}188^\circ/\mathrm{s}.$$
Il existe nécessairement un instant où la vitesse est au moins égale à cette moyenne. **Id 1.1 est donc enfreinte.** Si l’on assimile la réponse à un trapèze de 49 s dont les deux rampes durent chacune 3 s, on estime même le palier à $9{,}20/(49-3)\simeq0{,}20^\circ/\mathrm{s}$. Cette dernière estimation n’est pas nécessaire pour conclure.

> [!METHODE]
> Une moyenne supérieure à un plafond suffit à invalider le plafond. À l’inverse, une moyenne inférieure au plafond ne suffit pas à valider une exigence portant sur le maximum.

### Q5
> [!INDICATION]
> L’une des mesures doit porter sur le courant qui traverse effectivement l’induit, l’autre sur une différence de potentiels. En déduire les deux topologies de branchement.

#### Solution

Sur le modèle multiphysique A :

1. Couper un conducteur entre la source et l’induit, puis le refermer **à travers le capteur de courant**. Le même courant traverse alors le capteur et le moteur.
2. Connecter **les deux bornes électriques du capteur de tension aux deux bornes du moteur**, sans interrompre le circuit d’induit.
3. Orienter les capteurs en convention récepteur : courant positif entrant par la borne prise positive pour la tension du moteur. Acheminer les deux **sorties de signal** vers les voies de mesure du modèle, non vers une borne de puissance.

Un capteur de courant idéal a une chute de tension nulle ; un capteur de tension idéal ne prélève pas de courant. Ce câblage permet donc de garder le modèle d’alimentation initial et de calculer ensuite, si nécessaire, la puissance $u_m i_m$ ou l’énergie $\int u_m i_m\,\mathrm dt$.

### Q6
> [!INDICATION]
> Assimiler le chariot abrité à la simulation sans vent et le chariot exposé à l’autre simulation. Comparer des déplacements, pas les dates auxquelles les repères ont été posés.

#### Solution

Les deux chariots partent avec le bon espacement et reçoivent la même commande. Le défaut d’espacement est donc la différence des courses. Après l’arrêt des deux chariots, le chariot non perturbé a parcouru 3,651 m, contre 3,633 m pour le chariot perturbé :
$$|\Delta x_{\mathrm{fin}}|=|3{,}651-3{,}633|\,\mathrm m=18\,\mathrm{mm}.$$
**18 mm dépassent les 15 mm autorisés** : la barre peut être sollicitée en l’absence de panne. La commande en boucle ouverte ne satisfait pas Id 1.5.

Les deux étiquettes sont placées à des instants différents. Elles donnent la séparation **des plateaux** ; la comparaison est bien valable à un même instant dès que les deux chariots sont arrêtés. Pour certifier que 18 mm est aussi le maximum exact sur tout le transitoire, il faudrait comparer les deux courbes à abscisse commune. La non-conformité, elle, est certaine.

## Partie III — Étude de la commande en vitesse d’un chariot central en boucle fermée

### III.A — Modélisation dynamique de la voile

On va construire une équation qui ne fait intervenir qu’une vitesse, celle du moteur. Pour y parvenir, il faut d’abord relier les vitesses, puis ramener les actions mécaniques par leurs puissances et les inerties par leurs énergies cinétiques.

**III.A.1) Modélisation de la transmission mécanique**

### Q7
> [!INDICATION]
> Écrire la vitesse du point du galet qui touche le rail fixe. En déduire le lien entre la vitesse du centre et la vitesse angulaire, puis utiliser le rapport de transmission dans le sens donné.

#### Solution

Au contact géométrique d’un galet en roulement sans glissement sur le rail fixe, la vitesse du point du galet est nulle. La vitesse de translation du centre a donc pour module le produit du rayon par la vitesse angulaire du galet. En orientant les vitesses pour qu’elles soient positives en marche :
$$V_{\mathrm{ch}}=\frac D2\,\omega_r.$$
Le galet est solidaire de l’arbre de sortie, non de l’arbre moteur. Le rapport défini dans le texte est $\omega_r/\omega_m=K_{\mathrm{red}}$. Finalement,
$$\boxed{V_{\mathrm{ch}}=a_m\omega_m},\qquad a_m=\frac D2 K_{\mathrm{red}}.$$
Numériquement, $a_m\simeq5{,}08\times10^{-4}\,\mathrm{m/rad}$ : un radian de rotation du moteur fait avancer le chariot d’environ un demi-millimètre.

### Q8
> [!INDICATION]
> Lire les grandeurs écrites entre les blocs. Le dernier changement de grandeur est-il une multiplication par une constante géométrique ?

#### Solution

Les deux premières cases représentent des rapports instantanés de vitesses. La troisième représente l’intégration de la vitesse pour obtenir le déplacement depuis le départ :

| Entrée | Opération | Sortie |
|---|---|---|
| $\Omega_m(p)$ | multiplier par $K_{\mathrm{red}}=1/512$ | $\Omega_r(p)$ |
| $\Omega_r(p)$ | multiplier par $D/2=0{,}26025$ m | $V_{\mathrm{ch}}(p)$ |
| $V_{\mathrm{ch}}(p)$ | multiplier par $1/p$ | $X_{\mathrm{ch}}(p)$ |

Pour une position initiale prise comme origine, la fonction de transfert complète de cette zone est $X_{\mathrm{ch}}/\Omega_m=a_m/p$. La mesure de vitesse du moteur, utilisée plus loin, se prélève **avant** ces trois blocs.

### III.A.2) Modélisation des perturbations

**a) Détermination de l’effort du vent sur la demi-voile**

### Q9
> [!INDICATION]
> Vérifier l’unité de $f$. Quelle direction le sujet impose-t-il à l’effort réparti lorsque l’on passe d’un point de la voile à un autre ?

#### Solution

$f$ est une force par unité de surface. L’élément de surface reçoit donc la force $f\,\mathrm dS\,\vec u$. Le vent est horizontal et son angle orienté avec $\vec x_v$ est $\alpha$. On en déduit
$$\mathrm d\vec F_{\mathrm{vent}}=fR^2\sin\theta\,\mathrm d\theta\,\mathrm d\varphi\,(\cos\alpha\,\vec x_v+\sin\alpha\,\vec y_v).$$
La direction de cet élément de force **ne varie pas avec $\theta$ ni avec $\varphi$**. Il ne faut ni projeter une deuxième fois la surface pour y appliquer $f$, ni orienter chaque élément de force suivant $\vec e_r$ : ce serait un autre modèle de chargement.

### Q10
> [!INDICATION]
> Pour le moment suivant $\vec z$, quelle partie de $\overrightarrow{OP}$ peut-on supprimer avant même de calculer le produit vectoriel ?

> [!INDICATION]
> Écrire l’angle entre la projection horizontale de $\overrightarrow{OP}$ et la force. Exploiter ensuite la symétrie des bornes en $\varphi$.

#### Solution

Notons $\vec b$ la direction horizontale passant au milieu du secteur sphérique, là où $\varphi=0$. Posons $\beta=(\vec x_v,\vec b)$ pour expliciter la convention du dessin. Pour l’angle polaire associé à $\mathrm dS=R^2\sin\theta\,\mathrm d\theta\,\mathrm d\varphi$, la projection horizontale de $\overrightarrow{OP}$ a pour longueur $R\sin\theta$. Son azimut par rapport à $\vec x_v$ est $\beta+\varphi$, si l’on compte $\varphi$ dans le sens direct. La composante verticale de $\overrightarrow{OP}$ ne produit aucun moment suivant $\vec z$.

La composante cherchée du moment élémentaire est donc
$$\mathrm dM_z=fR^3\sin^2\theta\,\sin(\alpha-\beta-\varphi)\,\mathrm d\theta\,\mathrm d\varphi.$$
Il y a bien **deux facteurs $\sin\theta$** : l’un vient de la surface, l’autre du bras de levier. Les intégrations se séparent :
$$\int_0^{\pi/2}\sin^2\theta\,\mathrm d\theta=\frac{\pi}{4}.$$
Dans le développement du sinus de la différence, le terme en $\sin\varphi$ disparaît par parité ; il reste
$$\int_{-\pi/8}^{\pi/8}\sin(\alpha-\beta-\varphi)\,\mathrm d\varphi
=2\sin(\pi/8)\sin(\alpha-\beta).$$
En notant $K_M=(\pi/2)fR^3\sin(\pi/8)$, le résultat est
$$\boxed{M_z=K_M\sin(\alpha-\beta)}$$

Pour l’azimut sphérique usuel pris à partir de $\vec x_v$, on obtient **$M_z=K_M\sin\alpha$**. Si la figure prend pour méridien médian la direction $\vec y_v$, on a $\beta=\pi/2$ et **$M_z=-K_M\cos\alpha$**. Les axes de la figure 13 n’étant pas visibles dans le texte, cette distinction évite d’attribuer au dessin une orientation non vérifiable.

> [!METHODE]
> Tester le moment pour un vent contenu dans le plan médian : les contributions des points symétriques doivent alors s’annuler. Ce contrôle détecte une confusion entre le sinus et le cosinus de l’angle au plan médian.

### Q11
> [!INDICATION]
> Le glisseur au chariot est défini par équivalence des moments axiaux. Respecter l’ordre « position vectorielle croix force ».

#### Solution

Au point $C_G$, la force équivalente est $F_{\mathrm{vent}}\vec x_{C_G}$. Sa ligne d’action est tangente au rail et $\overrightarrow{OC_G}=R\vec y_{C_G}$. Dans la base directe du chariot,
$$(R\vec y_{C_G}\wedge F_{\mathrm{vent}}\vec x_{C_G})\cdot\vec z=-RF_{\mathrm{vent}}.$$
L’équivalence demandée donne alors
$$\boxed{F_{\mathrm{vent}}=-\frac{K_M}{R}\sin(\alpha-\beta)}$$
soit $-(\pi/2)fR^2\sin(\pi/8)\sin\alpha$ pour le méridien médian $\vec x_v$, et $+(\pi/2)fR^2\sin(\pi/8)\cos\alpha$ pour le méridien médian $\vec y_v$. C’est une **composante signée**, pas nécessairement une quantité positive. C’est également un effort équivalent pour la rotation autour de $Oz$, pas le module de la résultante de toutes les forces de vent.

### Q12
> [!INDICATION]
> Chercher le maximum du module, et non le maximum du moment algébrique. Quel est l’angle entre la direction médiane radiale et le vent dans cette situation ?

#### Solution

Le module est maximal pour $|\sin(\alpha-\beta)|=1$. Le vent doit être **perpendiculaire au plan médian**, donc $\alpha=\beta+\pi/2$ modulo $\pi$. En particulier :

- si $\varphi=0$ est dirigé par $\vec x_v$, on a $\alpha=\pi/2$ modulo $\pi$ ;
- si $\varphi=0$ est dirigé par $\vec y_v$, on a $\alpha=0$ modulo $\pi$.

Le choix du sens dans cette paire de directions permet de prendre le cas résistant pour le mouvement considéré. Dans les deux conventions, la valeur à utiliser pour le dimensionnement est
$$|F_{\mathrm{vent}}|_{\max}=\frac{\pi}{2}\,fR^2\sin(\pi/8)\simeq17{,}0\,\mathrm{kN}.$$
Le produit $fR^2$ est bien homogène à une force. Le moment maximal correspondant autour de l’auditorium est environ $3{,}87\times10^5\,\mathrm{N\,m}$ ; ce n’est pas le couple que doit fournir directement l’arbre moteur.

### b) Détermination du moment de résistance au roulement des galets sur le rail

### Q13
> [!INDICATION]
> Isoler exactement le système demandé. Distinguer son poids de l’action verticale que la voile exerce sur lui.

#### Solution

Le système isolé est le chariot central avec ses galets. Parmi les actions verticales extérieures, on compte :

- les réactions du rail $F_I\vec z$ et $F_J\vec z$ ;
- le poids propre $-m_{cc}g\vec z$ ;
- l’appui de la demi-voile sur ce chariot, de composante $-m_vg/2$.

Le mouvement étant horizontal, la composante verticale de l’accélération du centre d’inertie est nulle, même pendant la montée en vitesse. Le théorème de la résultante dynamique donne donc
$$F_I+F_J-\left(m_{cc}+\frac{m_v}{2}\right)g=0.$$
Le total est le poids d’une masse de $15+60=75$ tonnes, soit **environ 736 kN**. Il n’est pas nécessaire de déterminer $F_I$ et $F_J$ séparément.

> [!PIEGE]
> Les deux contacts représentent déjà les appuis dans le modèle plan. Rajouter un facteur deux pour le second rail ferait porter au rail plus que le poids imposé par le bilan vertical.

### Q14
> [!INDICATION]
> Pour une force verticale, identifier dans $\overrightarrow{CI}$ la composante qui constitue effectivement le bras de levier.

#### Solution

La résultante $F_I\vec z$ passe par le point décalé $I$ ; son moment en $I$ est nul. En $C$ :
$$\vec M_C=\left(\delta\vec x_{C_G}-\frac D2\vec z\right)\wedge F_I\vec z.$$
Le terme vertical est colinéaire à la force ; le terme horizontal est dirigé vers $+\vec x_{C_G}$. On obtient donc
$$\boxed{\vec M_C=-\delta F_I\vec y_{C_G}}$$
Le contrôle physique est immédiat : si le décalage $\delta$ disparaît, la normale ne produit plus de couple sur le galet.

### Q15
> [!INDICATION]
> Le second galet possède le même décalage. Faire la somme des couples avant d’introduire les masses.

#### Solution

Le vecteur $\overrightarrow{DJ}$ est le même que $\overrightarrow{CI}$. La réaction au second appui produit donc
$$\vec M_D=-\delta F_J\vec y_{C_G}.$$
Les moments résistants sur les axes des deux galets sont de même sens. En utilisant la **somme des charges** obtenue en Q13 :
$$\boxed{\vec M_{cc}=-\delta\left(m_{cc}+\frac{m_v}{2}\right)g\vec y_{C_G}}$$
Le module vaut environ **$3{,}68\,\mathrm{kN\,m}$**. Ce résultat ne dépend pas de la répartition exacte de la réaction entre l’avant et l’arrière du chariot : le coefficient $\delta$ est commun.

### Q16
> [!INDICATION]
> Remplacer la masse propre du chariot central par celle du chariot latéral, mais conserver la charge de voile portée par chacun. Vérifier la masse totale une fois les deux contributions réunies.

#### Solution

La charge verticale du chariot latéral correspond à $m_{cl}+m_v/2$. Son moment résistant est
$$\vec M_{cl}=-\delta\left(m_{cl}+\frac{m_v}{2}\right)g\vec y_{C_G}.$$
Son module est environ $3{,}34\,\mathrm{kN\,m}$. À l’échelle d’une demi-voile entière, les deux moitiés de charge reforment $m_v$ :
$$\vec M_{\mathrm{glob}}=-\delta(m_v+m_{cc}+m_{cl})g\vec y_{C_G}.$$
L’application numérique emploie **143 000 kg** et **0,005 m**. Avec $g=9{,}81\,\mathrm{m\,s^{-2}}$, le module est **$7{,}01\,\mathrm{kN\,m}$**, dans le sens $-\vec y_{C_G}$. Ce couple est encore rapporté aux axes des galets, qui tournent beaucoup plus lentement que le moteur.

### III.A.3) Détermination de l’inertie équivalente de la partie mobile

### Q17
> [!INDICATION]
> L’inertie équivalente dépend de l’arbre choisi. Faire apparaître la même vitesse dans tous les termes de l’énergie cinétique donnée.

> [!INDICATION]
> Lors de l’identification, regarder quels termes portent déjà un facteur $1/2$ dans l’expression imprimée.

#### Solution

Reprenons $a_m=K_{\mathrm{red}}D/2$ et $m_\Sigma=m_v+m_{cc}+m_{cl}$. Les translations contribuent par la masse totale, y compris les masses des équipements embarqués. Les rotations propres des galets et des motoréducteurs interviennent en plus. Avec $V_{\mathrm{ch}}=a_m\omega_m$, l’énergie **telle qu’elle est donnée** devient
$$E_c=\left(\frac12m_\Sigma a_m^2+J_gK_{\mathrm{red}}^2+J_{mr}\right)\omega_m^2.$$
Le coefficient entre parenthèses est la **moitié** de l’inertie équivalente :
$$\boxed{J_{\mathrm{eq}}=m_\Sigma\left(\frac D2K_{\mathrm{red}}\right)^2+2J_gK_{\mathrm{red}}^2+2J_{mr}}$$

Le terme de translation vaut environ $0{,}0369\,\mathrm{kg\,m^2}$, celui des galets $0{,}000206\,\mathrm{kg\,m^2}$ et celui des motoréducteurs $0{,}0390\,\mathrm{kg\,m^2}$. Leur somme, environ $0{,}0761\,\mathrm{kg\,m^2}$, correspond à l’expression énergétique de cette question. La partie automatique fournit ses propres données numériques.

> [!METHODE]
> Pour ramener une inertie de rotation d’un arbre à un autre, le rapport de vitesse intervient **au carré**. Pour ramener un couple par égalité des puissances, ce même rapport interviendra à la **puissance un**.

### III.A.4) Détermination de l’équation dynamique de la voile

### Q18
> [!INDICATION]
> Tracer la frontière de l’ensemble $E$. Pour les contacts au rail, distinguer le roulement idéal du moment dû au décalage de la réaction.

> [!INDICATION]
> Au centre d’un galet, examiner séparément la puissance de la résultante verticale et celle du moment transporté.

#### Solution

Sont **dans** $E$ : voile, chariots, galets et motoréducteurs. Sont **hors** de $E$ : la Terre, le rail et l’air. Dans le modèle de déplacement étudié, la barre de remorquage est libre dans son jeu et aucune autre puissance motrice extérieure n’est prescrite.

- **Pesanteur.** Les centres de gravité ne changent pas d’altitude ; la puissance totale des poids est nulle.
- **Rail et guidage idéaux.** La réaction idéale au contact de roulement sans glissement sur le rail fixe a une puissance nulle. Il en est de même des guidages passifs parfaits.
- **Résistance au roulement.** Au centre de chaque galet, la résultante verticale est orthogonale à la vitesse du centre, mais le moment dû à $\delta$ travaille à la vitesse angulaire du galet. On obtient en tout $\vec M_{\mathrm{glob}}\cdot(\omega_r\vec y_{C_G})$.
- **Vent.** Son glisseur équivalent travaille dans la translation à la vitesse $V_{\mathrm{ch}}\vec x_{C_G}$.

Définissons le scalaire **signé** $M_{\mathrm{glob}}=\vec M_{\mathrm{glob}}\cdot\vec y_{C_G}$. Le bilan est
$$\boxed{P_{\mathrm{ext}\to E/\mathcal R_g}=F_{\mathrm{vent}}V_{\mathrm{ch}}+M_{\mathrm{glob}}\omega_r}$$
Le dernier produit est négatif pour la marche de Q16. On pourrait tout aussi bien écrire $-|M_{\mathrm{glob}}|\omega_r$ pour ce sens de marche.

### Q19
> [!INDICATION]
> Le rotor et le stator sont-ils du même côté de la frontière de $E$ ? Pour une paire d’actions opposées, examiner la vitesse relative des deux pièces.

#### Solution

Les liaisons voile–chariots, les pivots et solidarités des galets, ainsi que la transmission entre les pièces de réducteur sont modélisés comme parfaits. Le **total des puissances mutuelles** de chaque liaison passive parfaite est nul. Cela n’empêche pas une pièce de transmettre de la puissance à une autre à l’intérieur de $E$.

Il reste l’interaction active entre le stator et le rotor du moteur commandé. La somme des puissances du couple exercé sur le rotor et du couple opposé sur le stator fait intervenir leur vitesse **relative**, ici $\omega_m$. Le deuxième moteur n’apporte pas de couple commandé ; ses pièces mobiles peuvent néanmoins stocker de l’énergie cinétique. Ainsi
$$\boxed{P_{\mathrm{int}}=C_m\omega_m}$$

> [!PIEGE]
> L’alimentation apporte de l’énergie électrique, mais on dresse un bilan de **puissances mécaniques**. Si l’on compte $C_m\omega_m$ comme puissance de conversion intérieure, il ne faut pas le compter une seconde fois dans les actions mécaniques extérieures.

### Q20
> [!INDICATION]
> Dériver l’énergie cinétique écrite sur l’arbre moteur. Exprimer toutes les puissances avec le même facteur de vitesse.

#### Solution

Pour l’ensemble $E$ dans le référentiel galiléen, le théorème de l’énergie cinétique s’écrit $\mathrm dE_c/\mathrm dt=P_{\mathrm{ext}}+P_{\mathrm{int}}$. Comme l’inertie équivalente est constante,
$$J_{\mathrm{eq}}\omega_m\dot\omega_m=C_m\omega_m+F_{\mathrm{vent}}a_m\omega_m+M_{\mathrm{glob}}K_{\mathrm{red}}\omega_m.$$
L’identification des coefficients de la vitesse donne
$$\boxed{J_{\mathrm{eq}}\dot\omega_m=C_m+\frac D2K_{\mathrm{red}}F_{\mathrm{vent}}+K_{\mathrm{red}}M_{\mathrm{glob}}}$$
C’est l’équation obtenue en mouvement, prolongée aux instants de vitesse nulle sur la phase modélisée. Les coefficients demandés sont :

- **$A=a_m\simeq5{,}08\times10^{-4}$ m** : il transforme une force tangentielle en couple équivalent au moteur ;
- **$B=K_{\mathrm{red}}=1/512$** : il ramène le couple des galets à l’arbre moteur.

Le signe « plus » convient aux **composantes signées**. Par exemple, le couple de Q16 est négatif en marche avant ; multiplié par $B>0$, il diminue bien l’accélération. Avec des modules résistants positifs en entrée, il faudrait changer les signes correspondants dans le bilan.

### Q21
> [!INDICATION]
> Partir du sommateur de couples : toutes ses entrées doivent être exprimées en couples au même arbre. Identifier la conversion que doit subir chacune des perturbations.

#### Solution

La case située sur la branche $M_{\mathrm{glob}}(p)$ porte $K_{\mathrm{red}}$, car le couple de roulement est déjà un couple mais sur les galets. La case de la branche $F_{\mathrm{vent}}(p)$ porte $K_{\mathrm{red}}D/2$, car il faut aussi convertir une force tangentielle. Les deux sorties s’additionnent :
$$C_{\mathrm{pert}}^{\mathrm{alg}}(p)=K_{\mathrm{red}}M_{\mathrm{glob}}(p)+\frac D2 K_{\mathrm{red}}F_{\mathrm{vent}}(p).$$
Le second sommateur, côté moteur, forme alors $C_m+C_{\mathrm{pert}}^{\mathrm{alg}}$. Ce repérage du signe sera important : si l’on appelle plus loin « couple résistant » une entrée **positive lorsqu’elle freine**, cette nouvelle entrée est $C_r=-C_{\mathrm{pert}}^{\mathrm{alg}}$ et elle intervient sur un signe moins.

### III.B — Modélisation de la commande en vitesse d’un chariot central en boucle fermée

Le schéma contient deux retours. La fcem est un effet physique interne au moteur, présent même en l’absence d’asservissement. Le capteur de vitesse constitue le retour construit pour la commande.

### Q22
> [!INDICATION]
> Transformer la loi des mailles et l’équation mécanique avec des conditions initiales nulles. Pour chacune, choisir comme sortie la grandeur obtenue après le bloc.

> [!INDICATION]
> Ne pas confondre les deux tensions proportionnelles à la vitesse du moteur : où sont-elles retranchées ?

#### Solution

Voici la chaîne à reporter sur B, en notant $R_e$ la résistance d’induit.

1. **Consigne et correction.** La consigne $\Omega_c$ traverse $K_a$. Le premier comparateur forme $\varepsilon=K_a\Omega_c-M$. L’écart traverse le correcteur $C(p)$, pour l’instant de gain $C$, donnant $U_c$.
2. **Hacheur.** Le gain $K_h=110$ donne $U_m=K_hU_c$.
3. **Circuit d’induit.** Le retour de fcem apporte $E_m=k_e\Omega_m$ au signe moins du sommateur de tension. Le bloc entre $U_m-E_m$ et $I_m$ est $1/(R_e+Lp)$, par la loi des mailles.
4. **Conversion et dynamique.** Le bloc $k_c$ transforme $I_m$ en $C_m$. S’il n’y a qu’une case entre la tension nette et le couple, on y écrit le produit $k_c/(R_e+Lp)$. Après addition du couple algébrique de perturbation, le bloc $1/(J_{\mathrm{eq}}p)$ délivre $\Omega_m$.
5. **Mesure.** La branche de retour vers le premier comparateur porte $K_{\mathrm{capt}}=1/30\,\mathrm{V\,s\,rad^{-1}}$. La branche en aval vers le déplacement est celle de Q8.

On peut contrôler la partie motrice en retrouvant les deux équations :
$$(R_e+Lp)I_m=U_m-k_e\Omega_m,$$
$$J_{\mathrm{eq}}p\Omega_m=k_cI_m+C_{\mathrm{pert}}^{\mathrm{alg}}.$$
Le $1/p$ mécanique produit ici une **vitesse à partir d’une accélération**. Le $1/p$ de la transmission, en Q8, produit ensuite une **position à partir d’une vitesse**.

### Q23
> [!INDICATION]
> Imposer une vitesse mesurée exactement égale à la vitesse demandée, mais pas nécessairement nulle. Que doit alors afficher le comparateur ?

#### Solution

Les deux entrées du comparateur sont des tensions :
$$\varepsilon(t)=K_a\omega_c(t)-K_{\mathrm{capt}}\omega_m(t).$$
En imposant $\omega_c=\omega_m=\omega$ à une vitesse quelconque, l’écart devient $(K_a-K_{\mathrm{capt}})\omega$. Il est nul pour toute vitesse commune si et seulement si
$$\boxed{K_a=K_{\mathrm{capt}}=\frac{1}{30}\,\mathrm{V\,s\,rad^{-1}}}$$
Alors $\varepsilon=K_{\mathrm{capt}}(\omega_c-\omega_m)$ : le comparateur donne une image proportionnelle de l’erreur **de vitesse**. Ce choix règle la cohérence des échelles, pas la précision intrinsèque de la boucle.

### III.C — Étude des performances de la boucle de vitesse non corrigée

### Q24
> [!INDICATION]
> Annuler la consigne, non le signal du hacheur : le retour de vitesse reste actif sous l’effet d’une perturbation.

> [!INDICATION]
> Éliminer le courant entre la maille électrique et la dynamique. Vérifier le signe en imaginant l’application d’un couple qui freine un moteur.

#### Solution

Choisissons ici $C_r$ **positif lorsque le couple résiste** : c’est la convention qui conduit au signe moins annoncé. La consigne est nulle, donc $U_m=-K_h C K_{\mathrm{capt}}\Omega_m$. La fcem s’ajoute à cet effet de retour dans l’équation du courant :
$$(R_e+Lp)I_m=-(k_e+K_h C K_{\mathrm{capt}})\Omega_m.$$
L’équation mécanique, avec cette convention d’entrée, est
$$J_{\mathrm{eq}}p\Omega_m=k_c I_m-C_r.$$
En la multipliant par $R_e+Lp$ et en remplaçant le terme de courant, on trouve
$$\left[J_{\mathrm{eq}}p(R_e+Lp)+k_c(k_e+K_h C K_{\mathrm{capt}})\right]\Omega_m=-(R_e+Lp)C_r.$$

Notons $d_0=k_c(k_e+K_h C K_{\mathrm{capt}})$ ; on prend $C=1$ pour la boucle non corrigée. On divise par $d_0$ pour obtenir un dénominateur de terme constant 1 :
$$H_{r,\mathrm{res}}(p)=-\frac{(R_e/d_0)(1+(L/R_e)p)}
{1+(R_eJ_{\mathrm{eq}}/d_0)p+(LJ_{\mathrm{eq}}/d_0)p^2}.$$
La lecture des coefficients donne
$$\begin{aligned}
\alpha&=R_e/d_0,\\
\tau&=L/R_e,\\
\gamma&=R_eJ_{\mathrm{eq}}/d_0,\\
\delta&=LJ_{\mathrm{eq}}/d_0.
\end{aligned}$$

Il y a une incompatibilité de notation dans le texte : le couple appelé $C_{\mathrm{pert}}=AF_{\mathrm{vent}}+BM_{\mathrm{glob}}$ en Q20–Q21 est un couple **ajouté**, et non $C_r$. Pour cette entrée littérale, $\Omega_m/C_{\mathrm{pert}}^{\mathrm{alg}}$ est l’opposé de $H_{r,\mathrm{res}}$ ; le signe au numérateur est alors positif. Le sens physique est le même : une perturbation résistante réduit la vitesse.

> [!METHODE]
> Contrôler d’abord le gain statique. À vitesse stabilisée, l’accélération est nulle ; pour compenser une charge positive, il faut un courant moteur supplémentaire. Avec un simple correcteur proportionnel et une consigne inchangée, cela exige une diminution de la vitesse mesurée.

### Q25
> [!INDICATION]
> Le transfert numérique est donné et supposé stable. Quel seul renseignement sur ce transfert faut-il pour connaître la réponse finale à un échelon ?

#### Solution

L’entrée a pour transformée $C_0/p$. Pour la fonction donnée, le gain statique est $H_r(0)=-1/25$. Le théorème de la valeur finale s’applique à la réponse de cette boucle stable :
$$\begin{aligned}
\Delta\omega_m(\infty)&=\lim_{p\to0}p\,H_r(p)\,\frac{C_0}{p},\\
\Delta\omega_m(\infty)&=-\frac{C_0}{25}\ \mathrm{rad\,s^{-1}}
\end{aligned}$$
lorsque $C_0$ est exprimé en $\mathrm{N\,m}$. Comme la consigne n’a pas varié, il subsiste une erreur de vitesse de signe opposé à cette variation. **L’exigence Id 1.4 de rejet permanent n’est pas satisfaite.**

Les coefficients dynamiques du transfert numérique imprimé ne coïncident pas tous avec les données littérales de Q24. Il n’est pas nécessaire de les modifier pour cette question : seul intervient le rapport des termes constants.

### III.C.1) Asservissement avec prise en compte des perturbations

### Q26
> [!INDICATION]
> Identifier la pulsation propre dans le coefficient du terme de degré deux. Décomposer ensuite le PI en un intégrateur et un zéro.

> [!INDICATION]
> Construire d’abord les droites de gain dans les deux domaines de fréquence. Distinguer leur intersection du point de la courbe réelle.

#### Solution

La forme canonique d’un dénominateur du second ordre est $1+(2\xi/\omega_0)p+p^2/\omega_0^2$. Dans la FTBO fournie, il vient
$$\omega_0=(1{,}9\times10^{-5})^{-1/2}\simeq229\,\mathrm{rad\,s^{-1}}.$$
Le réglage demandé impose $T_i=\sqrt{1{,}9\times10^{-5}}\,\mathrm s\simeq4{,}36$ ms. Pour $C=1$, le correcteur se présente sous les deux formes équivalentes
$$C(j\omega)=\frac{1+j\omega T_i}{j\omega T_i}=1+\frac{\omega_0}{j\omega}.$$

**Tracé en gain.** Avant la cassure, l’intégrateur domine : le gain asymptotique est $20\log_{10}(\omega_0/\omega)$. Après la cassure, le terme proportionnel domine : le gain asymptotique est nul en dB. On peut placer sur le document réponse les points suivants, puis les relier par les deux droites :

| $\omega$ en $\mathrm{rad\,s^{-1}}$ | 1 | 10 | 100 | 229 | 1 000 |
|---|---:|---:|---:|---:|---:|
| Gain asymptotique en dB | 47,2 | 27,2 | 7,2 | 0 | 0 |

**Tracé en phase.** L’intégrateur apporte $-90^\circ$ et le zéro apporte $\arctan(\omega T_i)$, en degrés. Les deux asymptotes sont donc $-90^\circ$ en basse fréquence et $0^\circ$ en haute fréquence. Si l’on utilise l’approximation par segments raccordés, on trace un palier jusqu’à environ $23\,\mathrm{rad\,s^{-1}}$, puis une droite de $+45^\circ$ par décade jusqu’à environ $2\,290\,\mathrm{rad\,s^{-1}}$, puis le deuxième palier. À la cassure, la phase exacte vaut $-45^\circ$.

> [!PIEGE]
> À $\omega_0$, les **asymptotes** du gain se coupent à 0 dB, mais le **module réel** du PI vaut $\sqrt{2}$, soit environ $+3$ dB. Pour régler précisément la marge en Q28, il faut employer le module réel.

### Q27
> [!INDICATION]
> Examiner séparément le comportement à très basse fréquence et la phase à la pulsation propre du procédé.

#### Solution

À basse fréquence, l’intégrateur augmente fortement le gain de boucle : c’est l’effet recherché contre une perturbation constante. À haute fréquence, pour $C=1$, le PI tend vers 1 ; il n’ajoute pas le retard constant de $90^\circ$ que laisserait un intégrateur seul.

Le placement du zéro a un intérêt précis. À $\omega=\omega_0$, les termes réels $1$ et $-\omega^2/\omega_0^2$ du dénominateur du procédé se compensent : la phase du procédé vaut $-90^\circ$. En choisissant $1/T_i=\omega_0$, on sait que le PI apporte **à cette même pulsation** $-45^\circ$. La phase de boucle corrigée vaut donc
$$\arg L(j\omega_0)=-135^\circ.$$
Il suffit alors d’ajuster le niveau de gain pour que la coupure à 0 dB y ait lieu. On obtient 45° de marge avec un réglage en gain seul. Il ne s’agit pas d’une annulation des deux pôles du procédé par le zéro du PI.

### Q28
> [!INDICATION]
> Une marge de phase est mesurée au passage à 0 dB. Pour déterminer le réglage limite, commencer cependant la lecture sur le graphe de **phase**, puis reporter la pulsation sur celui de gain.

#### Solution

La phase limite est $-180^\circ+45^\circ=-135^\circ$. Pour un gain $C>0$, multiplier la boucle par $C$ ne modifie pas la phase et translate le gain de $20\log_{10}C$. La question est donc : de combien faut-il descendre la courbe en gain à la pulsation où la phase vaut $-135^\circ$ ?

Cette pulsation est $\omega_0\simeq229\,\mathrm{rad\,s^{-1}}$. Comme les tracés du zoom ne sont pas conservés, calculons son ordonnée avec la FTBO fournie. À $\omega_0$, le module du second ordre vaut $1{,}05/(5\times10^{-3}\omega_0)$ et celui du PI à gain unitaire vaut $\sqrt{2}$. Leur produit est
$$|L_1(j\omega_0)|=\frac{1{,}05\sqrt{2}}{5\times10^{-3}\omega_0}\simeq1{,}29.$$
C’est environ $+2{,}2$ dB. Pour obtenir 0 dB à cette pulsation :
$$\boxed{C_{\mathrm{lim}}=\frac{1}{|L_1(j\omega_0)|}\simeq0{,}77}$$
À ce réglage limite, la marge vaut 45°. En abaissant un peu le gain, la coupure de cette boucle se déplace vers une fréquence où la phase est moins négative : **$C=0{,}75$ est par exemple un réglage admissible**.

### Q29
> [!INDICATION]
> Reprendre les trois lignes du tableau 3. Lesquelles se testent sur le modèle de vitesse d’un seul chariot ? Laquelle porte sur une grandeur intégrée et sur deux chariots ?

#### Solution

- **Id 1.6, stabilité avec marge de phase.** Le passage à 0 dB a été réglé pour obtenir au moins 45° : l’exigence de marge est respectée sur le modèle.
- **Id 1.4, rejet d’une perturbation en échelon.** Dans le calcul de Q24, le terme $K_h C K_{\mathrm{capt}}$ est désormais remplacé par $K_h C(p)K_{\mathrm{capt}}$. Le gain de l’intégrateur diverge quand $p\to0$, alors que le numérateur du transfert de perturbation reste fini. Le gain statique de ce transfert est donc nul. En boucle stable et hors saturation, la variation permanente de vitesse est nulle.
- **Id 1.5, défaut de déplacement inférieur à 15 mm.** Cette exigence ne découle pas des deux précédentes. Deux vitesses peuvent redevenir identiques alors que l’intégrale de leur différence pendant le transitoire est non nulle.

**Conclusion : Id 1.4 et Id 1.6 sont satisfaites ; Id 1.5 reste à vérifier.**

## Partie IV — Conclusion

La grandeur de sécurité n’est pas la vitesse d’un moteur, mais la variation de distance entre les deux chariots. Un signal de comparaison entre eux apporte une information que deux boucles indépendantes n’utilisent pas.

### Q30
> [!INDICATION]
> Imaginer deux chariots à l’arrêt, dont l’un s’est arrêté légèrement plus loin que prévu. Les capteurs de vitesse permettent-ils encore d’observer ce décalage ?

> [!INDICATION]
> Raisonner sur la position en fin de cycle, puis utiliser cette position comme condition initiale du cycle suivant.

#### Solution

Notons $\Delta x$ le défaut par rapport à l’espacement initial des deux chariots. L’incrément de défaut pendant le cycle $k$ est l’aire algébrique
$$e_k=\int_{\text{cycle }k}(V_{\mathrm{ch}1}-V_{\mathrm{ch}2})\,\mathrm dt.$$
Le retour des deux vitesses à zéro arrête l’évolution de $\Delta x$, mais ne l’annule pas. La figure 17 représente un seul cycle et son axe vertical est gradué à l’échelle du millimètre. Ce n’est pas une simulation du trajet complet d’un garage à l’autre.

Si le défaut est initialement nul, après $N$ déplacements on a
$$\Delta x_N=\sum_{k=1}^N e_k.$$
Le cas préoccupant est celui d’un **biais répétitif** : un chariot ayant des caractéristiques un peu différentes peut systématiquement parcourir un peu moins de distance que l’autre. Pour des incréments identiques $e\ne0$, le premier nombre de cycles atteignant ou dépassant la limite est
$$N_{\mathrm{lim}}=\left\lceil\frac{15\,\mathrm{mm}}{|e|}\right\rceil.$$
Sans l’ordonnée terminale de la courbe, on ne peut pas donner un nombre de cycles fiable. En particulier, le sommet de l’axe gradué n’est pas la valeur du résidu. L’argument de conception demeure : **les boucles indépendantes ne garantissent aucune remise à zéro du défaut entre deux mouvements ; il faut limiter la dérive relative sur l’ensemble du trajet.**

### Q31
> [!INDICATION]
> Écrire d’abord l’entrée du correcteur de la deuxième voie comme somme de deux erreurs distinctes. Tester le signe de l’erreur supplémentaire en supposant que la deuxième voie est en retard en vitesse.

#### Solution

La voie 1 conserve son asservissement propre. Dans la voie 2, la consigne adaptée est comparée à la mesure $m_2$. Le second sommateur ajoute la mesure du premier chariot et retranche celle du second. L’entrée du correcteur est donc
$$s_2(t)=\underbrace{K_{\mathrm{adapt}}\omega_c(t)-m_2(t)}_{\text{suivi de consigne}}
+\underbrace{m_1(t)-m_2(t)}_{\text{synchronisation}}.$$
En Laplace, pour des conditions initiales nulles, la commande s’écrit
$$\boxed{U_{c2}(p)=F_{\mathrm{corr}}(p)\left[K_{\mathrm{adapt}}\Omega_c(p)+M_1(p)-2M_2(p)\right]}$$
En temps, il s’agit de l’application de l’**opérateur** $F_{\mathrm{corr}}$ à $s_2$. Pour le PI réglé précédemment et un intégrateur initialement nul, cela signifie
$$u_{c2}(t)=C\left(s_2(t)+\frac{1}{T_i}\int_0^t s_2(\lambda)\,\mathrm d\lambda\right).$$

Si les capteurs ont le même gain positif, $m_1-m_2$ a le signe de $\omega_{m1}-\omega_{m2}$. Une voie 2 **trop lente** reçoit donc une correction supplémentaire positive ; une voie 2 **trop rapide** reçoit une correction supplémentaire négative. À vitesses égales, cette contribution est nulle et l’erreur ordinaire de suivi subsiste seule. Le montage s’oppose ainsi à la formation de nouvelles différences de déplacement. Il ne constitue pas un recalage absolu des positions, puisque l’écart de position lui-même n’est pas mesuré.

## Bilan

Trois distinctions permettent de reconstruire l’essentiel du sujet :

1. **Pente et aire.** La pente d’une courbe de position renseigne sur la vitesse ; l’aire sous une courbe de vitesse renseigne sur le déplacement. Id 1.5 impose de comparer des aires, pas seulement des vitesses finales.
2. **Énergie et puissance.** Le carré du rapport de vitesse sert à ramener une inertie ; le rapport simple sert à ramener un couple. Le signe d’un effort résistant doit être défini une fois, puis conservé de l’équation mécanique au schéma-bloc.
3. **Rejet et synchronisation.** Le PI supprime l’effet permanent d’un échelon de charge sur la vitesse. Le choix de sa cassure et de son gain préserve la marge de phase. La comparaison $m_1-m_2$ traite un autre objectif : empêcher qu’un défaut inter-chariots se construise de cycle en cycle.

Pour contrôler finalement la sécurité de la barre, la grandeur à examiner reste le **maximum du défaut relatif de position sur tout le trajet**, transitoires compris.
