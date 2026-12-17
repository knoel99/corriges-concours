# Centrale-Supélec MP — Sciences industrielles 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pourquoi un robot capable de rouler à la bonne vitesse reste-t-il difficile à guider ? Le parcours initial donne le diagnostic : sans retour des capteurs, l’utilisateur doit corriger lui-même le cap. Le sujet étudie séparément ce que le doigt commande, ce que la mécanique impose et ce que l’asservissement doit corriger.

| Parties | Travail demandé | Notions à mobiliser |
|---|---|---|
| I–II | Comprendre le support et exploiter le premier essai | Exigence, consigne, mesure |
| III–IV | Passer des pixels aux ordres moteurs | Repérage, angles, Python, chaînes d’information et d’énergie |
| V | Relier rotations des moteurs, lacet et avance | Transport des vitesses, fermeture de torseurs, roulement |
| VI | Vérifier une limite de tangage | Barycentre, moment dynamique |
| VII | Identifier le défaut de la boucle de cap et la régler | Premier et deuxième ordres, boucles imbriquées, Bode |
| VIII | Conclure à partir de preuves identifiées | Écarts entre modèle, essai et cahier des charges |

**Gestion des 4 heures.** Réserver du temps aux trois passages qui demandent un schéma ou un brouillon : les torseurs en $A$, les moments en $K$ et la réduction de la boucle gyrométrique. Q3–7 et Q15–22 sont abordables sans calcul long. Ne pas rester bloqué sur Q14 ou Q31 : les coefficients utiles à la suite sont donnés. Garder quelques minutes pour Q37, où le choix du domaine de preuve compte autant que le résultat.

**Lecture de la source.** Les graduations de plusieurs figures ont été extraites sans leurs courbes. Un deuxième ordre connu permet de retrouver un temps de réponse ; il ne permet pas de recréer les points d’un essai réel. Cette distinction intervient notamment en Q29 et Q36.

## Partie I — Présentation du support

**I.A — Description du robot Sphero.** La roue droite et la roue gauche roulent sur la coque, et non sur le sol. Il y a donc deux contacts de nature différente à étudier : roue/coque et coque/sol.

**I.B — Manipulation et déplacement du robot Sphero.** La référence « vers l’avant » est réglée au départ. Un ordre utilisateur comporte deux informations distinctes : une direction, même lorsque le robot doit changer de cap sur place, et une vitesse de translation.

## Partie II — Étude préliminaire et respect de l’exigence 2 de maniabilité

Comparer ce que demanderait le parcours idéal à ce que l’utilisateur doit réellement faire. Les marques de position du robot ne sont pas les sommets de la trajectoire de consigne.

### Q1
> [!INDICATION]
> Sur la figure originale, suivre seulement la ligne « trajectoire théorique ». À quels endroits une consigne qui était correcte sur un tronçon cesse-t-elle de l’être ?

> [!INDICATION]
> Repérer la marche avant initiale. Distinguer le cap absolu d’un tronçon, l’angle du virage qui y conduit et un éventuel clic de démarrage.

#### Solution

Une fois le bon cap imposé, le robot supposé parfait le conserve sur tout tronçon rectiligne. Il n’y a pas lieu de cliquer à nouveau en un point intermédiaire. Notons $C_i$ le cap absolu du tronçon $i$ et $C_0=0^\circ$ le cap initial. Le nombre minimal de **changements** est le nombre de fois où $C_i\ne C_{i-1}$. Cette règle inclut la première orientation si elle diffère de l’orientation initiale.

Pour lire $C_i$, prendre deux points dans l’ordre du parcours et former leur différence de position. Si $\Delta f_i$ est sa projection vers l’avant initial et $\Delta d_i$ sa projection vers la droite, on impose :

$$C_i=\left(\frac{180}{\pi}\operatorname{atan2}(\Delta d_i,\Delta f_i)\right)\bmod 360.$$

Ainsi, revenir sur un tronçon parallèle et de même sens que la marche avant revient à imposer $0^\circ$, quel que soit le virage précédent. **La partie VIII donne trois clics pour le parcours corrigé**, mais elle ne donne pas les orientations des tronçons. La ligne théorique manque dans l’extraction de la figure 5 : ses angles et le décompte exact distinguant démarrage et changement ne sont pas lisibles.

### Q2
> [!INDICATION]
> Compter les actions numérotées plutôt que les positions mesurées. Tenir compte des conditions de l’essai avant d’expliquer les corrections.

#### Solution

On lit les étiquettes de « Clic 1 » à « Clic 8 », soit **huit ordres utilisateur**. Ce ne sont pas huit virages imposés par le parcours : l’utilisateur intervient pour rattraper les défauts de trajectoire. L’énoncé précise que l’essai se déroule sans perturbation et à seulement la moitié de la vitesse maximale. Les interventions ne peuvent donc pas être justifiées par une perturbation mentionnée dans le protocole.

**L’exigence 2 n’est pas satisfaite.** La comparaison finale le confirme : avec le retour de cap, le même exercice peut être conduit en trois clics.

## Partie III — Interfaçage utilisateur / Sphero (exigence 1 de contrôle)

### III.A — Présentation de la technologie des écrans tactiles capacitifs

Le traitement capacitif donne une position de contact dans une matrice. Il ne donne pas directement un cap. On doit passer de la ligne et de la colonne à un vecteur centré, puis de ce vecteur à un angle et à une norme.

### III.B — Interface graphique et respect de l’exigence 1

### Q3
> [!INDICATION]
> Un même facteur de conversion relie chaque longueur en pixels à sa longueur en centimètres. Appliquer cette observation à la diagonale.

#### Solution

Avec des pixels carrés, une diagonale de 1334 colonnes sur 750 lignes a pour longueur, en unités de pixel :

$$d_{\mathrm{px}}=\sqrt{1334^2+750^2}\simeq1530{,}38.$$

La largeur est la fraction $1334/d_{\mathrm{px}}$ de la diagonale physique $d=11{,}938\ \mathrm{cm}$. Le même raisonnement s’applique à la hauteur :

$$\begin{aligned}
\ell&=d\frac{1334}{d_{\mathrm{px}}}\simeq10{,}41\ \mathrm{cm},\\
h&=d\frac{750}{d_{\mathrm{px}}}\simeq5{,}85\ \mathrm{cm}.
\end{aligned}$$

> [!PIEGE]
> Le rapport largeur/hauteur ne donne pas le rapport largeur/diagonale. Additionner 1334 et 750 au dénominateur reviendrait à mesurer un chemin le long de deux bords.

### Q4
> [!INDICATION]
> Diviser une longueur physique par le nombre de pixels sur cette même longueur, sans arrondir au préalable.

#### Solution

On peut prendre le rapport largeur/1334, hauteur/750 ou utiliser directement les diagonales :

$$\boxed{s=\frac{11{,}938}{\sqrt{1334^2+750^2}}\ \mathrm{cm}\simeq7{,}80\times10^{-3}\ \mathrm{cm}}$$

Il s’agit du **côté** d’un pixel. En millimètres on trouve $0{,}0780\ \mathrm{mm}$ ; c’est donc une longueur nettement plus petite que le millimètre.

### Q5
> [!INDICATION]
> La donnée sur le doigt est une aire. Revenir d’abord au côté du carré, puis chercher combien de pas de pixel le couvrent.

#### Solution

L’aire étant $1\ \mathrm{cm^2}$, le côté est $1\ \mathrm{cm}$. En divisant par le résultat de Q4, on obtient environ $128{,}2$ pixels. L’arrondi demandé est **l’entier supérieur**, et non l’entier le plus proche. La surface est donc modélisée par un carré de **129 pixels sur 129 pixels**.

### Q6
> [!INDICATION]
> Le logiciel doit-il connaître tous les points du contour du doigt ou seulement localiser le contact sur le curseur ?

#### Solution

Le curseur de diamètre 170 pixels a une largeur physique de $170s\simeq1{,}33\ \mathrm{cm}$. Il est plus large que le côté de $1\ \mathrm{cm}$ du contact. **Le choix est compatible avec une commande au doigt.**

Cette conclusion porte sur la sélection du curseur. Elle ne repose pas sur une inclusion géométrique du carré tout entier dans le disque : une telle inclusion demanderait de comparer le diamètre du disque à la *diagonale* du carré. Ici, la suite de l’énoncé assimile le centre du curseur au centre du contact.

### III.C — Consignes utilisateur

### Q7
> [!INDICATION]
> Dans `A[i][j]`, quel indice change quand le doigt se déplace vers le bord droit ? Une fois cet indice trouvé, effectuer une translation d’origine, pas une rotation d’axes.

#### Solution

La colonne $j$ est l’abscisse depuis la gauche. La ligne $i$ est l’ordonnée depuis le haut. Le repère centré en $O_c$ conserve ces deux sens positifs. Dans la convention entière de l’interface, on enlève la demi-largeur à la colonne et la demi-hauteur à la ligne :

$$\boxed{X=j-667}$$

$$\boxed{Y=i-375}$$

Ainsi, vers le haut du cadran, $Y$ devient négatif. La question ne demande pas des coordonnées mathématiques à ordonnée positive vers le haut.

### Q8
> [!INDICATION]
> Tester séparément le rayon et l’angle. Quel vecteur doit donner le cap nul ? Quel vecteur doit donner un quart de tour vers la droite ?

> [!INDICATION]
> Une fonction angulaire à deux arguments sait distinguer les quadrants, même lorsqu’une composante du vecteur est nulle. Traiter le centre à part.

#### Solution

La composante vers l’avant est $-Y$ ; la composante vers la droite est $X$. Le rayon vaut $\sqrt{X^2+Y^2}$. Une vitesse de 100 % au rayon 305 conduit à une loi proportionnelle et à l’acceptation du point frontière.

```python
from math import atan2, degrees, hypot

def Get_CV(X, Y):
    r = hypot(X, Y)
    if r > 305:
        return None, None
    if r == 0:
        return 0.0, 0.0
    cap = degrees(atan2(X, -Y)) % 360.0
    vitesse = 100.0 * r / 305.0
    return cap, vitesse
```

Deux vérifications suffisent à détecter une inversion : `Get_CV(0, -305)` renvoie `(0.0, 100.0)` ; `Get_CV(305, 0)` renvoie `(90.0, 100.0)`. Au centre, on renvoie conventionnellement un flottant pour le cap, mais on n’a pas à transmettre un nouvel ordre d’orientation.

> [!METHODE]
> Pour programmer un angle orienté, écrire d’abord les composantes « direction de référence » et « direction d’augmentation de l’angle ». On évite ainsi de corriger après coup le signe d’un angle calculé dans le mauvais repère.

### III.D — Algorithme de commande du Sphero

### Q9
> [!INDICATION]
> Distinguer trois événements : contact dans le cadran, sortie du cadran sans lever le doigt, perte du contact. Les deux derniers ont-ils le même effet sur les moteurs ?

> [!INDICATION]
> Les dernières consignes sont déjà enregistrées sur le robot. Pour les conserver, il n’est pas nécessaire de les mémoriser une deuxième fois dans une variable Python.

#### Solution

Une première boucle attend ou reprend le contact. Une seconde boucle représente le glissement du curseur : tant que le doigt n’est pas levé, le curseur le suit. À l’intérieur de cette boucle, le test du cadran autorise ou interdit l’envoi de nouvelles consignes.

```python
while True:  # tant que le Sphero n'est pas éteint
    A = Get_A()
    while On_cursor(A):
        if On_dial(A):
            X, Y = Get_XY(A)
            C, V = Get_CV(X, Y)
            if V is not None:
                if V > 0.0:
                    Set_heading(C)
                Set_speed(V)
        A = Get_A()
    Set_speed(0.0)
    # Après le relâchement, l'interface replace le curseur au centre.
```

**Trois tests de fonctionnement :** si le doigt passe du cadran à l’extérieur, aucun `Set_speed` ni `Set_heading` n’est effectué ; s’il revient sans être levé, les envois reprennent ; s’il est levé à l’extérieur, la boucle interne se termine et la vitesse est mise à zéro.

> [!PIEGE]
> La nouvelle acquisition `A = Get_A()` doit être faite même hors cadran. Sinon, une fois le bord franchi, le programme peut ne plus détecter ni le retour du doigt ni son relâchement.

## Partie IV — Architecture détaillée du robot Sphero

Une chaîne fonctionnelle se remplit en suivant deux flux différents. Les informations se comparent et se traitent ; l’énergie se module, se convertit et se transmet.

### Q10
> [!INDICATION]
> Partir de la batterie pour la puissance et du doigt pour la consigne. Ajouter ensuite les informations qui reviennent du robot vers le microcontrôleur.

#### Solution

Sur le document réponse, la chaîne représentée ne concerne que la **roue droite**. On peut reporter les éléments suivants :

| Emplacement fonctionnel | Élément et rôle |
|---|---|
| Acquisition de la consigne | Écran tactile du smartphone et application : acquisition du point de contact et calcul du cap et de la vitesse. |
| Entrée radio de la carte | Liaison Bluetooth : les valeurs de consigne sont transmises au robot. |
| Acquisition du comportement | Centrale inertielle : champ magnétique pour la référence de cap, accélérations pour le mouvement, vitesses angulaires par gyromètre. |
| Acquisition du taux de rotation | Pour le module, le capteur est le gyromètre. Un taux pris sur l’arbre moteur correspond à une fonction de mesure de vitesse d’arbre, par exemple un codeur ; le détail matériel de cette case n’est pas conservé dans l’extraction. |
| Traitement | Microcontrôleur : comparaison et calcul donnant l’ordre de pilotage. |
| Alimentation et modulation | Batterie, puis hacheur : l’ordre de pilotage module l’énergie électrique délivrée au moteur. |
| Conversion et transmission | Moteur à courant continu droit, puis engrenage réducteur de l’arbre 3 à la roue 2. |
| Action | Roue motrice droite sur la face interne de la coque ; la coque roule sur le sol. |

La centrale inertielle ne fournit pas d’énergie au moteur. Réciproquement, l’engrenage ne décide pas de la vitesse : il transmet la puissance mécanique avec un rapport de réduction.

## Partie V — Déplacement et réglage de cap du robot Sphero

### V.A — Modélisation et paramétrage

Toute la fermeture se fait dans $\mathcal B_{6'}$. Pour additionner des torseurs cinématiques, il faut aussi exprimer leurs vitesses **au même point**. Le point $A$ est avantageux parce qu’il appartient à l’axe du pivot $2/6$.

### Q11
> [!INDICATION]
> Dans chaque liaison, chercher d’abord le point où la vitesse relative est nulle. Ce point est-il déjà $A$ ?

> [!INDICATION]
> Pour passer de $I$ à $A$, utiliser le vecteur allant de $I$ vers $A$. Attention au sens du mouvement demandé : $1/2$ est l’inverse de $2/1$.

#### Solution

Le champ de vitesses d’un solide vérifie :

$$\vec V_{A}=\vec V_{P}+\vec\Omega\wedge\overrightarrow{PA}.$$

Pour $6/1$, la vitesse est nulle en $O$. Dans le produit vectoriel avec $L\vec x_{6'}$, la composante $p_{61}$ ne contribue pas, car elle est parallèle à $\overrightarrow{OA}$. Il reste $Lr_{61}\vec y_{6'}$.

Pour $2/6$, le pivot d’axe $(A,\vec x_{6'})$ donne directement la rotation $p_{26}\vec x_{6'}$ et la vitesse nulle en $A$.

Pour $1/2$, le roulement sans glissement annule la vitesse en $I$. Il faut transporter **la rotation opposée** à celle de $2/1$ :

$$\vec V_{A,1/2}=(-p_{21}\vec x_{6'}-q_{21}\vec y_{6'}-r_{21}\vec z_{6'})\wedge R\vec z_{6'}.$$

Les trois torseurs, colonnes rotation puis vitesse en $A$, sont donc :

$$\begin{aligned}
\{\mathcal V_{6/1}\}_A&=\begin{pmatrix}p_{61}&0\\0&Lr_{61}\\r_{61}&0\end{pmatrix},\\
\{\mathcal V_{2/6}\}_A&=\begin{pmatrix}p_{26}&0\\0&0\\0&0\end{pmatrix},\\
\{\mathcal V_{1/2}\}_A&=\begin{pmatrix}-p_{21}&-Rq_{21}\\-q_{21}&Rp_{21}\\-r_{21}&0\end{pmatrix}.
\end{aligned}$$

> [!METHODE]
> Vérifier les dimensions colonne par colonne : une composante $Lr_{61}$ est une vitesse en mètres par seconde, pas une vitesse angulaire.

### Q12
> [!INDICATION]
> Utiliser la colonne des rotations. Choisir la projection qui isole le lacet ; il est inutile de résoudre toutes les équations de la fermeture.

#### Solution

La composition de $2/6$ avec $6/1$ donne $2/1$. En ajoutant le mouvement inverse $1/2$, on obtient un torseur nul. Dans la ligne de rotation autour de $\vec z_{6'}$, Q11 donne alors $r_{61}+0-r_{21}=0$. La relation fournie par l’autre fermeture cinématique est précisément une expression de $r_{21}$. Ainsi :

$$\boxed{r_{61}=\lambda(p_{36}-p_{56})}$$

avec $\lambda=kR/(2L)$. Le facteur est sans dimension ; sa valeur fournie pour la suite est $0{,}074$.

### Q13
> [!INDICATION]
> Chercher dans Q11 une ligne de vitesses où figurent à la fois le taux recherché et le taux de lacet maintenant connu.

#### Solution

Dans la colonne des vitesses, la ligne suivant $\vec y_{6'}$ donne :

$$Lr_{61}+Rp_{21}=0.$$

C’est le rapport $L/R$ qui convertit le taux de lacet en composante de rotation $p_{21}$. En remplaçant $r_{61}$, les longueurs se simplifient :

$$\boxed{p_{21}=-\frac{L}{R}r_{61}=-\frac{k}{2}(p_{36}-p_{56})}$$

Le signe négatif vient de la fermeture en vitesse. Il n’est pas encore nécessaire d’utiliser le signe de l’engrenage.

### Q14
> [!INDICATION]
> Revenir à la colonne des rotations, cette fois sur l’axe des roues. Le rapport de réduction est donné en valeur absolue : déterminer le signe à partir du type d’engrènement.

#### Solution

La ligne de rotation suivant $\vec x_{6'}$ donne $p_{61}+p_{26}-p_{21}=0$. Mesurées par rapport au même châssis et sur des axes de même orientation, la roue et la denture d’arbre en engrènement extérieur tournent en sens opposés. Il faut donc prendre $p_{26}=-kp_{36}$. La substitution de Q13 conduit à :

$$\begin{aligned}
p_{61}&=p_{21}+kp_{36},\\
&=-\frac{k}{2}(p_{36}-p_{56})+kp_{36},\\
&=\frac{k}{2}(p_{36}+p_{56}).
\end{aligned}$$

**Le coefficient cherché est $\mu=k/2=0{,}105$.**

> [!METHODE]
> Tester la symétrie du résultat : échanger droite et gauche ne doit pas changer l’avance, mais doit inverser le lacet. C’est bien ce que font une somme et une différence.

### V.B — Comportement des actionneurs pour un changement de cap

### Q15
> [!INDICATION]
> On demande un changement de cap *pur*. Identifier la composante de mouvement qu’on ne veut pas commander en même temps.

#### Solution

Le réglage d’orientation se fait par rotation autour de $\vec z_{6'}$. Il ne doit pas faire tourner le châssis par rapport à la coque autour de l’axe des roues. Dans le torseur de $6/1$, cela s’écrit **$p_{61}=0$**. On ne demande pas d’annuler la composante de lacet.

### Q16
> [!INDICATION]
> Utiliser la loi précédente qui contient la composante à annuler, et non celle du mouvement à produire.

#### Solution

Q14 exprime le tangage relatif par une somme. Puisque $\mu\ne0$, la condition de Q15 impose $p_{36}+p_{56}=0$. Ainsi :

$$\boxed{p_{56}=-p_{36}}$$

Pour des moteurs en rotation, la **différence** de leurs taux n’est alors pas nulle : la même commande qui supprime le tangage produit bien le lacet recherché.

### V.C — Comportement des actionneurs pour un déplacement en ligne droite

### Q17
> [!INDICATION]
> Si le robot doit conserver sa direction, que devient la composante associée au braquage du module ?

#### Solution

Le module ne change pas d’orientation en lacet pendant l’avance rectiligne. Dans le modèle différentiel, cela impose **$r_{61}=0$**. Cela ne signifie pas que le châssis est immobile *par rapport à la coque* : celle-ci tourne pour rouler.

### Q18
> [!INDICATION]
> Traduire l’absence de lacet à l’aide de la fermeture obtenue en Q12.

#### Solution

La loi de Q12 contient $p_{36}-p_{56}$ avec un coefficient non nul. Elle s’annule si et seulement si :

$$\boxed{p_{36}=p_{56}}$$

Les deux taux sont égaux **algébriquement**, donc de même sens. Des taux opposés de même valeur absolue décriraient au contraire le réglage de cap de Q16.

### V.D — Vitesse d’avance et respect de l’exigence 2.3 de déplacement

### Q19
> [!INDICATION]
> Partir du point de vitesse connue sur la coque et remonter vers son centre. Faire explicitement le produit vectoriel avant de choisir le signe de la vitesse.

#### Solution

Le point de la coque qui coïncide avec $K$ a une vitesse nulle dans le repère du sol. De $K$ vers le centre, le vecteur de transport est $+R_s\vec z_s$. Dans la vitesse :

$$\vec V_{O_s,1/0}=\vec\Omega_{1/0}\wedge R_s\vec z_s,$$

la composante suivant $\vec y_s$ provient de $p_{10}\vec x_s$. Comme $\vec x_s\wedge\vec z_s=-\vec y_s$, on trouve :

$$\boxed{v=-R_s p_{10}}$$

> [!PIEGE]
> Le rayon qui intervient est celui de la coque au contact du **sol**, non le rayon $R$ de la petite roue au contact de la coque.

### Q20
> [!INDICATION]
> Cette fois, le mouvement est demandé par rapport au sol. Considérer l’orientation du châssis, pas celle de la coque.

#### Solution

Sur la ligne droite, les axes $\vec x_s$, $\vec x_6$ et $\vec x_{6'}$ sont confondus. La rotation absolue de tangage du châssis a pour taux $\dot\alpha$. Un angle constant peut être non nul, mais sa dérivée est nulle. **On a donc $p_{60}=0$.**

### Q21
> [!INDICATION]
> Décomposer le mouvement du châssis par rapport au sol en passant par la coque.

#### Solution

La composition des rotations s’écrit $\vec\Omega_{6/0}=\vec\Omega_{6/1}+\vec\Omega_{1/0}$. Sur l’axe commun, cela donne $p_{60}=p_{61}+p_{10}$. Compte tenu de Q20 :

$$\boxed{p_{10}=-p_{61}}$$

La rotation relative du module par rapport à la coque compense ainsi la rotation de celle-ci par rapport au sol.

### Q22
> [!INDICATION]
> Enchaîner le roulement de la coque, la composition des rotations puis la loi donnant le tangage relatif. Convertir les tours par minute avant d’appliquer la relation de vitesse.

#### Solution

En Q19, on remplace $p_{10}$ par $-p_{61}$, puis on introduit le résultat de Q14 :

$$\boxed{v=R_s\mu(p_{36}+p_{56})}$$

En ligne droite, les deux moteurs peuvent prendre le même taux maximal. Il ne faut donc pas remplacer la somme par un seul taux sans compenser le facteur 2. Avec $\mu=k/2$ :

$$\begin{aligned}
\omega_{\max}&=1200\frac{2\pi}{60}=40\pi\ \mathrm{rad\,s^{-1}},\\
v_{\max}&=R_sk\omega_{\max}\simeq1{,}95\ \mathrm{m\,s^{-1}}.
\end{aligned}$$

Le résultat est à environ $2{,}4\,\%$ de la valeur annoncée et s’arrondit à $2\ \mathrm{m\,s^{-1}}$ à la précision d’affichage du cahier des charges. **Le choix des moteurs est cinématiquement cohérent pour la vitesse maximale.** En revanche, ce calcul seul ne montre ni qu’une vitesse strictement égale à $2{,}00\ \mathrm{m\,s^{-1}}$ est atteinte, ni que la vitesse réelle est uniforme sur terrain quelconque.

## Partie VI — Comportement en tangage du Sphero (exigences 2.2.1 et 2.2.1.1)

### VI.A — Analyse de l’agencement mécanique du robot

L’étude ne consiste plus à imposer un mouvement par les moteurs. On recherche l’effet de la pesanteur sur le module, d’abord au repos puis à accélération constante.

### Q23
> [!INDICATION]
> Traiter les coordonnées transversales par symétrie. Pour la coordonnée restante, construire un moment statique en donnant un signe à chaque hauteur.

#### Solution

La répartition symétrique place le barycentre sur l’axe $(O_s,\vec z_{6'})$. Les coordonnées $x_g$ et $y_g$ sont donc nulles. La projection verticale de la relation du barycentre s’écrit $Mz_g=\sum_i m_i z_i$. Les hauteurs du tableau sont des longueurs positives ; **seul le système de maintien est au-dessus du centre** et la carte est en $O_s$.

$$z_g=\frac{m_sh_s-2m_bh_b-2m h_m-2m_rh_r-m_ih_i}{M}.$$

Avec les grammes et les millimètres, le numérateur est :

$$8\times9-2\times7\times9-2\times26\times20-2\times1\times15-27\times35=-2069\ \mathrm{g\,mm}.$$

La division par $115\ \mathrm g$ donne **$z_g\simeq-18{,}0\ \mathrm{mm}$**. La carte électronique figure bien dans la masse totale malgré sa contribution nulle au numérateur.

### Q24
> [!INDICATION]
> Imaginer une petite perturbation angulaire à partir de l’arrêt. La ligne d’action du poids passe-t-elle encore par le centre de la coque ?

#### Solution

À l’équilibre, $G$ est sous $O_s$. Si le module s’incline, le poids acquiert un bras de levier et tend à ramener $G$ en position basse. De façon équivalente, la hauteur de $G$ est minimale dans la position de repos : l’équilibre en tangage est **stable par gravité**. L’annulation de $x_g$ et $y_g$ évite un balourd horizontal dans cette position.

> [!PIEGE]
> « Stable » ne signifie pas « sans oscillation ». Un moment de rappel explique le retour vers l’équilibre ; pour prédire le nombre ou la durée des oscillations, il faudrait aussi modéliser l’inertie et la dissipation en transitoire.

### VI.B — Comportement en tangage du module interne

### Q25
> [!INDICATION]
> Tracer mentalement une frontière autour de tout le robot. Ne conserver que les interactions qui la traversent.

#### Solution

Le système comprend la coque, les deux motorisations et le châssis. Les deux actions extérieures retenues sont :

1. **La pesanteur**, de résultante $-Mg\vec z_s$ agissant en $G$.
2. **Le contact avec le sol**, de résultante $T_{01}\vec y_s+N_{01}\vec z_s$ agissant en $K$, sans moment propre en ce point.

Le frottement ne doit pas être supprimé : il permet une action tangentielle au sol sans qu’il y ait glissement. Les efforts entre les roues et la coque, eux, ne traversent pas la frontière d’isolement.

### Q26
> [!INDICATION]
> Quel solide porte la masse dans le modèle simplifié ? Quel est son mouvement si son angle est constant en déplacement rectiligne ?

> [!INDICATION]
> Calculer d’abord le moment dynamique au centre de masse. Pour le transporter en $K$, rechercher la distance verticale entre $K$ et la ligne horizontale passant par $G$.

#### Solution

Les masses et les effets d’inertie des pièces tournantes sont négligés devant ceux du châssis. À angle constant, ce dernier est en translation ; les points $O_s$ et $G$ ont donc la même accélération $a\vec y_s$. Le moment dynamique en $G$ est nul, mais **la résultante dynamique ne l’est pas**.

Pour transporter le torseur dynamique de $G$ en $K$, on utilise :

$$\vec\delta_K=\overrightarrow{KG}\wedge Ma\vec y_s.$$

Le vecteur $\overrightarrow{KG}$ est la somme de $\overrightarrow{KO_s}=R_s\vec z_s$ et de $\overrightarrow{O_sG}=z_g\vec z_6$. Sa composante verticale est $R_s+z_g\cos\alpha$. Sa composante horizontale ne contribue pas au produit vectoriel. On obtient :

$$\boxed{\vec\delta_K=-Ma(R_s+z_g\cos\alpha)\vec x_s}$$

> [!METHODE]
> Quand le point d’écriture est un point de contact instantané, le transport du torseur dynamique depuis $G$ évite de supposer à tort que ce point géométrique est fixe pendant tout le mouvement.

### Q27
> [!INDICATION]
> Choisir le point où la réaction du sol n’intervient pas dans l’équation de moments. Pour le poids, c’est maintenant la distance *horizontale* à sa ligne d’action qui compte.

#### Solution

Dans le repère galiléen du sol, le théorème du moment dynamique identifie $\vec\delta_K$ à la somme des moments extérieurs en $K$. La réaction du sol passe par ce point. Le seul moment extérieur à calculer est celui du poids.

Le repère 6 est obtenu par rotation autour de $\vec x_s$, d’où $\vec z_6=-\sin\alpha\,\vec y_s+\cos\alpha\,\vec z_s$. Le décalage horizontal de $G$ par rapport à $K$ vaut $-z_g\sin\alpha$. En prenant le produit vectoriel avec le poids, il vient :

$$\vec M_K(\text{poids})=Mg z_g\sin\alpha\,\vec x_s.$$

On égale cette expression à celle de Q26 et on simplifie par $M$. Le résultat est :

$$\boxed{a=\frac{-g z_g\sin\alpha}{R_s+z_g\cos\alpha}}$$

Un contrôle de signe est immédiat : $z_g<0$, la hauteur du centre de masse au-dessus du sol est positive, donc une inclinaison $\alpha>0$ dans le sens de la figure correspond bien à une accélération positive.

### Q28
> [!INDICATION]
> Pour conclure par monotonie, il n’est pas nécessaire d’inverser la loi trigonométrique. Évaluer la loi à l’angle limite et comparer deux accélérations.

#### Solution

La valeur limite de l’angle donne :

$$a(40^\circ)=9{,}81\frac{18\sin40^\circ}{74-18\cos40^\circ}\simeq1{,}89\ \mathrm{m\,s^{-2}}.$$

Le rapport de longueurs est sans dimension, ce qui permet de conserver les millimètres au numérateur et au dénominateur. Comme $1{,}5<1{,}89$ et que $a(\alpha)$ croît sur l’intervalle considéré, l’angle nécessaire pour $1{,}5\ \mathrm{m\,s^{-2}}$ est strictement inférieur à $40^\circ$. Une résolution numérique donne environ $29{,}7^\circ$.

**L’exigence 2.2.1.1 est vérifiée pour l’accélération testée et à assiette constante.** La monotonie ne permettrait pas d’affirmer que la limite reste respectée pour toute accélération supérieure.

### VI.C — Conclusion sur l’étude menée

La géométrie et la pesanteur prennent en charge une partie du comportement recherché. Cela explique pourquoi l’étude de commande qui suit peut se concentrer sur le lacet, sans prétendre que l’essai d’arrêt a déjà été réalisé.

## Partie VII — Performances en changement de cap du Sphero (exigence 2.1 de suivi de cap)

### VII.A — Commande en lacet du module interne

Il y a deux retours : un retour de **vitesse angulaire**, local, et un retour de **position angulaire**, externe. Les séparer et écrire l’unité de chaque signal évite les deux erreurs principales de cette partie.

### Q29
> [!INDICATION]
> Écrire la réponse d’un premier ordre à un échelon. Quels éléments peut-on lire avec une horizontale au palier, puis avec une horizontale placée à une fraction déterminée de ce palier ?

#### Solution

Pour une amplitude $U_0$, la réponse vaut :

$$\omega_m(t)=K_mU_0(1-e^{-t/\tau_m}).$$

Le quotient de la vitesse finale par $U_0$ fournit $K_m$. À $t=\tau_m$, la vitesse vaut la fraction $1-e^{-1}\simeq0{,}632$ du palier. L’abscisse de ce point donne directement $\tau_m$. Le palier n’est pas la graduation la plus haute de l’axe vertical.

Ici le tracé n’a pas été conservé. On dispose toutefois d’une seconde information : les coefficients numériques de la boucle fermée. Pour expliciter la reconstitution, posons $G=2\lambda(180/\pi)K_m$. C’est le gain de tension vers vitesse de lacet en degrés par seconde avant fermeture du retour gyrométrique. Le gain du correcteur unité est noté $c_0=1\ \mathrm{V/deg}$. D’après la réduction de Q31 :

$$\begin{aligned}
c_0 b_0&=K_g+\frac{1}{G},\\
\tau_m&=a_0 c_0 G.
\end{aligned}$$

Avec $b_0=0{,}17\ \mathrm s$ et $a_0=0{,}019\ \mathrm{s^2}$, la première relation donne $G\simeq7{,}04\ \mathrm{deg\,s^{-1}\,V^{-1}}$. Finalement :

$$\boxed{K_m\simeq0{,}83\ \mathrm{rad\,s^{-1}\,V^{-1}}}$$

$$\boxed{\tau_m\simeq0{,}13\ \mathrm s}$$

Ce sont des valeurs **compatibles avec le modèle arrondi**, non une lecture directe de la figure 18.

### Q30
> [!INDICATION]
> Suivre le signal depuis l’écart d’angle jusqu’à l’intégrateur. À quel endroit la vitesse est-elle exprimée dans l’unité exigée par la sensibilité du gyromètre ?

> [!INDICATION]
> Vérifier la somme des deux branches moteurs à l’aide de Q12 et Q16, avant d’affecter un signe au sommateur du document réponse.

#### Solution

La figure B se complète dans le sens direct comme suit :

1. Former l’erreur $\varepsilon=\beta_c-\beta$, puis placer $C(p)$ pour produire $U_c$.
2. Former $U=U_c-U_{\mathrm{mes}}$.
3. Envoyer $U$ dans **deux blocs parallèles identiques** $H_m(p)=K_m/(1+\tau_m p)$.
4. Additionner leurs sorties notées $\Omega_m$, puis appliquer le gain mécanique $\lambda$. On obtient $R_{\mathrm{rad}}=2\lambda\Omega_m$.
5. Appliquer $180/\pi$ pour obtenir $R_{\mathrm{deg}}$ en degrés par seconde, puis $1/p$ pour obtenir $\beta$ en degrés.

Les branches de retour se complètent par :

$$\begin{aligned}
U_{\mathrm{mes}}&=K_gR_{\mathrm{deg}},\\
\beta_{\mathrm{retour}}&=1\times\beta.
\end{aligned}$$

Le premier retour va au comparateur de **tension**, le second au comparateur d’**angle**. L’addition des deux sorties moteurs ne contredit pas le différentiel : la transmission physique soustrait $p_{56}$, et, pour ce réglage, $p_{56}=-\omega_m$.

> [!PIEGE]
> Un gain en $\mathrm{V\,s/deg}$ ne peut pas être appliqué directement à une vitesse en $\mathrm{rad/s}$ sans conversion. Placer le gyromètre après l’intégrateur serait aussi faux : il ne mesure pas un angle.

### Q31
> [!INDICATION]
> Fermer d’abord la boucle dont la sortie est une vitesse. N’introduire l’intégrateur que pour fermer ensuite la boucle d’angle.

#### Solution

Avant le retour gyrométrique, la chaîne de $U$ à $R_{\mathrm{deg}}$ vaut $G/(1+\tau_m p)$, avec le gain $G$ de Q29. Le retour négatif de gain $K_g$ donne :

$$\frac{R_{\mathrm{deg}}}{U_c}=\frac{G}{1+\tau_m p+K_gG}.$$

L’intégrateur convertit cette vitesse en position. En incluant le correcteur unité $c_0$, la fonction de boucle ouverte **externe** est :

$$L_0(p)=\frac{c_0G}{p(1+K_gG+\tau_m p)}.$$

Le retour d’angle est unitaire. En appliquant $H=L_0/(1+L_0)$ et en divisant le dénominateur par son terme constant, on trouve :

$$\boxed{H(p)=\frac{1}{1+b_0p+a_0p^2}}$$

avec :

$$\begin{aligned}
a_0&=\frac{\tau_m}{c_0G},\\
b_0&=\frac{1+K_gG}{c_0G}.
\end{aligned}$$

Le numérateur vaut 1 : le gain statique est donc 1. Par identification avec le dénominateur canonique $1+(2\xi/\omega_0)p+p^2/\omega_0^2$, on a $\omega_0=1/\sqrt{a_0}$ et $\xi=b_0/(2\sqrt{a_0})$.

> [!METHODE]
> Conserver le terme constant égal à 1 est utile à trois titres : il rend le gain statique visible, permet l’identification canonique et évite de confondre les coefficients du premier et du deuxième degré.

### Q32
> [!INDICATION]
> L’abaque n’a pas un temps en secondes pour ordonnée. Identifier la pulsation propre et l’amortissement avant de l’utiliser.

#### Solution

On utilise $a_0=0{,}019\ \mathrm{s^2}$ et $b_0=0{,}17\ \mathrm s$ :

$$\begin{aligned}
\omega_0&=\frac{1}{\sqrt{0{,}019}}\simeq7{,}25\ \mathrm{rad\,s^{-1}},\\
\xi&=\frac{0{,}17}{2\sqrt{0{,}019}}\simeq0{,}617.
\end{aligned}$$

À cette abscisse, la valeur du temps réduit à reporter depuis l’abaque est environ $5{,}2$. On peut la retrouver même sans le tracé : en posant $u=\omega_0t$ et $q=\sqrt{1-\xi^2}$, l’erreur relative sur échelon du deuxième ordre vaut :

$$e(u)=e^{-\xi u}\left(\cos(qu)+\frac{\xi}{q}\sin(qu)\right).$$

Le **dernier** passage à $|e|=0{,}05$ a lieu pour $u\simeq5{,}18$. La division par la pulsation propre donne **$t_{r5\%}\simeq0{,}71$ à $0{,}72\ \mathrm s$**.

> [!PIEGE]
> Le premier instant où la sortie atteint 95 % de la consigne n’est pas nécessairement le temps de réponse. Ici elle ressort de la bande par le haut avant d’y rentrer définitivement.

### Q33
> [!INDICATION]
> Établir trois verdicts indépendants : valeur finale, temps de réponse, dépassement. La seule stabilité des pôles suffit-elle au troisième verdict ?

#### Solution

Pour un échelon, le gain statique unitaire d’un système stable donne une sortie finale égale à la consigne. Le critère de **précision** est satisfait.

En revanche, le temps de Q32 est plus de deux fois supérieur à la limite de $0{,}3\ \mathrm s$. Le critère de **rapidité** ne l’est pas. Enfin, le système est mathématiquement stable mais sous-amorti. Le dépassement d’un deuxième ordre sans zéro est ici :

$$D_1=100\exp\left(\frac{-\pi\xi}{\sqrt{1-\xi^2}}\right)\simeq8{,}5\,\%.$$

Le critère « **aucun dépassement** » n’est donc pas atteint. Un gain proportionnel plus grand, à lui seul, tendrait à accélérer la boucle mais à diminuer son amortissement. Une **avance de phase** apporte un paramètre supplémentaire pour augmenter la rapidité tout en conservant de la marge de phase.

### VII.B — Optimisation de la commande en lacet

Les lettres $a$ et $b$ sont réutilisées dans l’énoncé. Pour éviter la confusion, on garde $a_0,b_0$ pour la boucle de Q31 et on note $T_p,T_z$ les deux temps du correcteur.

### Q34
> [!INDICATION]
> Décomposer le correcteur en un zéro et un pôle réels. Lequel intervient le premier lorsque la pulsation augmente ?

> [!INDICATION]
> Pour la phase réelle, soustraire l’argument du dénominateur à celui du numérateur. Examiner le signe obtenu près de la coupure visée.

#### Solution

Le correcteur à gain unitaire est $(1+T_zp)/(1+T_pp)$, avec $T_z=0{,}12\ \mathrm s$ et $T_p=0{,}01\ \mathrm s$. La première cassure est celle du zéro, à $\omega_z\simeq8{,}33\ \mathrm{rad\,s^{-1}}$. La seconde est celle du pôle, à $\omega_p=100\ \mathrm{rad\,s^{-1}}$.

**Tracé du gain sur la figure C :**

| De gauche à droite | Droite à tracer | Justification |
|---|---|---|
| Jusqu’à $\omega_z$ | Horizontale à $0\ \mathrm{dB}$ | Les deux facteurs sont voisins de 1. |
| De $\omega_z$ à $\omega_p$ | Pente $+20\ \mathrm{dB}$ par décade | Seul le zéro contribue à la pente. |
| Au-delà de $\omega_p$ | Horizontale à $+21{,}6\ \mathrm{dB}$ | Les pentes se compensent ; le gain limite vaut $T_z/T_p=12$. |

**Tracé de phase :** en convention asymptotique en marches, placer $0^\circ$, puis $+90^\circ$ entre les deux cassures, puis $0^\circ$. Si l’on utilise les transitions rectilignes sur deux décades, additionner la rampe montante du zéro entre $\omega_z/10$ et $10\omega_z$ et la rampe descendante du pôle entre $\omega_p/10$ et $10\omega_p$.

La phase exacte n’atteint pas $90^\circ$ :

$$\varphi(\omega)=\arctan(T_z\omega)-\arctan(T_p\omega).$$

Elle culminerait vers $28{,}9\ \mathrm{rad\,s^{-1}}$ et vaut déjà **$+44{,}5^\circ$ à la coupure visée de $10\ \mathrm{rad\,s^{-1}}$**. L’intérêt du correcteur est cet apport de phase là où le gain de boucle va traverser $0\ \mathrm{dB}$. Il ne suffit pas de dire qu’il « augmente le gain » : un gain constant ne procurerait pas cet apport.

### Q35
> [!INDICATION]
> Modifier $K_c$ translate la courbe de gain en décibels sans changer la phase. Chercher de combien il faut la déplacer à la pulsation imposée.

#### Solution

Sur la figure 20, il faudrait lire $g_{10}$, gain en dB à $10\ \mathrm{rad\,s^{-1}}$ pour $K_c=1$. La règle de réglage est $20\log_{10}K_c=-g_{10}$.

Comme le trait de Bode ne figure pas dans l’extraction, calculons son ordonnée. Le transfert $H$ de Q31 est en boucle **fermée**. La boucle ouverte correspondante est $H/(1-H)$, à laquelle on applique le correcteur de gain unitaire :

$$L_1(p)=\frac{1+T_zp}{(1+T_pp)p(b_0+a_0p)}.$$

D’où, pour $\omega=10\ \mathrm{rad\,s^{-1}}$ :

$$|L_1(j10)|=\frac{\sqrt{1+(10T_z)^2}}{\sqrt{1+(10T_p)^2}\,10\sqrt{b_0^2+(10a_0)^2}}\simeq0{,}610.$$

Le gain est donc proche de $-4{,}3\ \mathrm{dB}$ et il faut **augmenter** $K_c$. En gain linéaire :

$$\boxed{K_c=\frac{1}{0{,}610}\simeq1{,}64}$$

> [!PIEGE]
> Diviser la pulsation par une constante de temps ou multiplier directement une valeur en décibels par $K_c$ ne règle pas la coupure. La condition physique est $|K_c L_1(j\omega_u)|=1$.

### Q36
> [!INDICATION]
> Tracer mentalement trois horizontales sur la réponse : la consigne, son seuil à 95 % et son seuil à 105 %. Distinguer une lecture sur l’essai d’un calcul sur la boucle corrigée.

> [!INDICATION]
> Pour exploiter le modèle, refermer la boucle de Q35. Ne pas réutiliser l’abaque de Q32 sans vérifier l’ordre du nouveau transfert.

#### Solution

L’essai porte sur un échelon de $10^\circ$. La valeur finale doit donc être $10^\circ$ ; « aucun dépassement » demande que la courbe ne monte jamais au-dessus de ce niveau. La bande à 5 % est $[9{,}5^\circ,10{,}5^\circ]$ : l’instant à comparer à $0{,}3\ \mathrm s$ est celui de l’entrée **définitive** dans cette bande.

Voici ce qu’on peut déterminer indépendamment de la lecture du tracé. Avec le gain réglé en Q35, la fermeture donne :

$$H_c(p)=\frac{K_c(1+T_zp)}{p(b_0+a_0p)(1+T_pp)+K_c(1+T_zp)}.$$

- **Précision.** Le gain statique est 1 ; la valeur finale prévue est $10^\circ$.
- **Dépassement.** Les trois pôles du modèle sont réels négatifs, proches de $-7{,}21$, $-13{,}6$ et $-88{,}2$ en $\mathrm{s^{-1}}$. Pour conclure, il faut aussi tenir compte du zéro. Comme $7{,}21<8{,}33<13{,}6$, la fraction $(p+8{,}33)/[(p+7{,}21)(p+13{,}6)]$ se décompose en deux premiers ordres à coefficients positifs. Le dernier premier ordre a lui aussi une réponse impulsionnelle positive. Leur mise en série donne une réponse indicielle **croissante**.
- **Rapidité.** À titre de vérification numérique, pour $t$ en secondes, l’erreur rapportée à l’échelon est approximativement :

$$\frac{10-\beta(t)}{10}\simeq0{,}312e^{-7{,}21t}+0{,}843e^{-13{,}6t}-0{,}155e^{-88{,}2t}.$$

Elle est voisine de $0{,}05$ à $0{,}30\ \mathrm s$. Ainsi, **le modèle corrigé prévoit une réponse précise, sans dépassement, avec une rapidité à la limite du niveau demandé**. Les arrondis interdisent un verdict au millième de seconde. En particulier, une courbe calculée ne vaut pas validation expérimentale : la trace de la figure 21 est nécessaire pour conclure strictement sur l’essai.

## Partie VIII — Conclusion et synthèse

La conclusion doit être plus courte que la liste des calculs. Il faut choisir un résultat discriminant par exigence et indiquer d’où vient la performance comparée au cahier des charges.

### Q37
> [!INDICATION]
> Préparer une ligne par preuve : identifiant de l’exigence, résultat, origine du résultat. Un calcul mécanique et un essai de parcours ne relèvent pas du même domaine.

> [!INDICATION]
> Comparer deux nombres de clics aide à juger la maniabilité. Cette comparaison donne-t-elle aussi la distance maximale de la trajectoire mesurée à la trajectoire demandée ?

#### Solution

1.2 (Q8–9, S-C) : l’interface commande cap et vitesse. 2.3.2 (Q22, S-C) : vitesse maximale proche de 2 m/s. 2.2.1.1 (Q28, S-C) : tangage inférieur à 40° à l’accélération prescrite. 2.1.1 à 2.1.3 (Q36, S-C) : le modèle corrigé prévoit précision, absence de dépassement et rapidité au seuil. 2 (figures 5 et 22, L-C) : huit clics deviennent trois, la maniabilité s’améliore. 2.3.1 (figure 22, L-C) : la distance maximale reste à confronter aux 25 cm.

> [!METHODE]
> Un écart S-L suppose la comparaison d’un modèle et d’une mesure de la même grandeur, dans les mêmes conditions. Deux essais, avant et après correction, illustrent une amélioration réelle ; ni l’un ni l’autre n’est une simulation.

## Bilan

Trois raisonnements sont transposables à d’autres sujets :

- **Cinématique :** choisir un point où une vitesse est connue, transporter les torseurs au même point, puis ne projeter que l’équation utile. La symétrie droite/gauche fournit ensuite un contrôle indépendant des signes.
- **Dynamique :** distinguer le bras de levier vertical de la force d’inertie associée à l’accélération horizontale et le bras de levier horizontal du poids. Le choix du contact pour écrire les moments élimine la réaction inconnue.
- **Automatique :** réduire les boucles de l’intérieur vers l’extérieur, avec une unité par signal ; juger séparément précision, rapidité et dépassement. Un modèle peut établir une tendance ou un temps prévu, mais seul un essai lisible permet d’annoncer un temps **mesuré**.
