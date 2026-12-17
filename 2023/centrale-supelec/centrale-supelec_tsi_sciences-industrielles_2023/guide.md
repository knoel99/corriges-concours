# Centrale-Supélec TSI — Sciences industrielles 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b5f9c35c1104585d6a62eb3e7cb023dd60cf109e#diff-c2d2665bcb4ba382d614ad56221e1a854eb55a280469a299dd4219687433f8b1) |

## Présentation du sujet

Un codeur peut indiquer la position du moteur à mieux qu’un vingtième de degré sans pour autant situer la charge à un centimètre près. Le sujet CAROCA explique cet écart : entre le moteur et la charge se trouvent un réducteur, un tambour et un câble qui change à la fois d’inclinaison et de longueur sous tension. L’étude associe donc la mécanique du déplacement à la mesure et à la commande.

| Partie | Questions | Travail à effectuer |
|---|---|---|
| I | Q1–Q3 | Passer d’une attitude plane aux longueurs des câbles ; identifier la commande redondante. |
| II | Q4–Q11 | Relier vitesses, énergie, couple d’un moteur et effort de suspension. |
| III | Q12–Q21 | Comparer trois incertitudes, puis fusionner deux mesures d’inclinaison. |
| IV | Q22–Q28 | Suivre les tensions du réseau au stator et l’énergie de la charge vers le bus lors du freinage. |
| V | Q29–Q34 | Construire la boucle ouverte, lire une marge et évaluer les erreurs permanentes. |
| VI | Q35 | Comparer deux architectures pour déplacer une charge dans l’espace. |

**Organisation des 4 heures.** Une répartition possible est de consacrer 25 min à la prise en main et à I, 45 min à II, 60 min à III, 40 min à IV, 50 min à V, puis 20 min à VI et à la relecture. Les difficultés se concentrent en Q8 (inertie variable), Q16 (effort par câble) et Q20 (indices temporels). Les Q9, Q12–Q13 et Q27–Q30 sont accessibles même si une démonstration précédente manque. La calculatrice est autorisée.

Pour les figures à compléter, les équations, points de tracé, gardes de transition et cellules de tableau ci-dessous sont directement transposables sur le document réponse.

## Partie I — Gestion de l’attitude de la plate-forme dans le plan médian

La géométrie utilise trois directions différentes : l’horizontale fixe, le bord de la plate-forme et la direction d’un câble. Le choix de la base de projection permet de garder les trois distinctes.

**I.A — Relations entre longueurs des câbles et angles d’inclinaison des câbles et de la plate-forme**

### Q1
> [!INDICATION]
> Parcourir la boucle dans l’ordre indiqué. Pour chacun des deux câbles, vérifier si l’on va du point d’accroche vers la poulie ou dans le sens opposé.

> [!INDICATION]
> À gauche, l’angle du câble supérieur se lit depuis la verticale ; à droite, il se lit depuis l’horizontale. Faire les deux projections séparément.

#### Solution

$\vec u_1$ pointe vers $C$, donc vers la gauche et le haut. Le premier vecteur de la fermeture va de $C$ vers $M_1$. Ses composantes sont donc $+\lambda_1\sin\alpha_1$ et $-\lambda_1\cos\alpha_1$.

Le bord $M_1M_3$ a pour direction $\vec x_4$, tournée de $\beta$ depuis $\vec x_0$.

Enfin, le parcours de $M_3$ vers $D$ est dans le sens de $\vec u_3$.

En projetant la somme de ces trois vecteurs, on doit retrouver un déplacement de $2L$ vers la droite et aucun déplacement vertical :
$$\boxed{\lambda_1\sin\alpha_1+2\ell\cos\beta+\lambda_3\cos\alpha_3=2L}$$
$$\boxed{-\lambda_1\cos\alpha_1+2\ell\sin\beta+\lambda_3\sin\alpha_3=0}$$

> [!METHODE]
> Vérifier une fermeture en imaginant le parcours réel : ici on descend le long du premier brin, puis on remonte le long du dernier. Leurs composantes verticales dans l’équation ne peuvent pas avoir le même signe.

**I.B — Relations entre longueurs des câbles et attitude de la plate-forme**

### Q2
> [!INDICATION]
> Exprimer d’abord le déplacement du coin supérieur gauche vers le centre dans la base liée à la plate-forme.

> [!INDICATION]
> Après projection, isoler les termes contenant l’inclinaison du câble. Quelle opération élimine cette inclinaison sans avoir à la calculer ?

#### Solution

Le déplacement de $M_1$ à $G$ a pour composantes $\ell$ et $-h$ dans la base de la plate-forme. La composante horizontale de $\vec y_4$ est $-\sin\beta$. Ainsi
$$\overrightarrow{M_1G}=(\ell\cos\beta+h\sin\beta)\vec x_0+(\ell\sin\beta-h\cos\beta)\vec y_0.$$
Le parcours depuis $A$ commence par la montée de $2H$ jusqu’à $C$. On lui ajoute le trajet le long du câble utilisé en Q1, puis le déplacement précédent :
$$\begin{aligned}
x&=\lambda_1\sin\alpha_1+\ell\cos\beta+h\sin\beta,\\
y&=2H-\lambda_1\cos\alpha_1+\ell\sin\beta-h\cos\beta.
\end{aligned}$$

En posant $f_1(\beta)=\ell\cos\beta+h\sin\beta$ et $f_2(\beta)=2H+\ell\sin\beta-h\cos\beta$, il reste $x-f_1=\lambda_1\sin\alpha_1$ et $y-f_2=-\lambda_1\cos\alpha_1$. On élève au carré, on additionne, puis on prend la racine positive, puisqu’il s’agit d’une longueur :
$$\boxed{\lambda_1(x,y,\beta)=\sqrt{(x-f_1(\beta))^2+(y-f_2(\beta))^2}}$$

> [!METHODE]
> Contrôle à plate-forme horizontale : pour $\beta=0$, on doit retrouver comme côtés du triangle du câble $x-\ell$ et $2H-y-h$. Ce test détecte notamment une confusion entre coin supérieur et coin inférieur.

**I.C — Mise en place du modèle inverse**

### Q3
> [!INDICATION]
> Distinguer le nombre de paramètres de l’attitude du nombre d’actionneurs. Pour justifier l’indépendance, observer le triangle formé par les deux câbles de gauche et le bord gauche.

#### Solution

Un solide dans le plan a deux coordonnées de translation et un angle d’orientation. Chaque longueur tendue impose une contrainte scalaire. Il en faut donc au moins trois indépendantes. On peut aussi voir pourquoi trois suffisent **localement** : fixer les deux distances de $C$ à $M_1$ et $M_2$ rend indéformable le triangle $CM_1M_2$. Sur une branche d’assemblage donnée, l’ensemble n’est plus libre que de tourner autour de $C$. Fixer une distance à $D$ lève en général cette dernière liberté.

On impose donc **trois longueurs en position**, en configuration non singulière. La géométrie détermine alors la longueur compatible du quatrième câble équivalent. On commande ses deux moteurs **en effort** de manière coordonnée pour maintenir les deux brins sous tension pendant le mouvement.

> [!PIEGE]
> Redondant ne veut pas dire inutile. Laisser le quatrième tambour libre peut donner du mou ; lui imposer une longueur incompatible avec les trois autres peut au contraire provoquer une surtension mécanique.

## Partie II — Commande des moteurs pour une évolution rectiligne de la plate-forme dans le plan médian

On étudie désormais un seul mouvement : montée verticale, plate-forme horizontale et centrée. Les deux brins équivalents supérieurs sont symétriques. Ils représentent **quatre rotors actifs**, nombre à conserver dans le bilan de puissance.

### Q4
> [!INDICATION]
> La distance horizontale du coin à la poulie ne varie pas. La dénivelée varie dans le sens opposé à la montée.

> [!INDICATION]
> Après dérivation, combiner les deux lignes pour faire apparaître une somme de carrés de sinus et de cosinus.

#### Solution

La dérivée de $\lambda_1\sin\alpha_1=L-\ell$ est nulle, alors que celle de $\lambda_1\cos\alpha_1=2H-y-h$ vaut $-\dot y$. On obtient
$$\begin{aligned}
\dot\lambda_1\sin\alpha_1+\lambda_1\dot\alpha_1\cos\alpha_1&=0,\\
\dot\lambda_1\cos\alpha_1-\lambda_1\dot\alpha_1\sin\alpha_1&=-\dot y.
\end{aligned}$$
En multipliant la première ligne par $\sin\alpha_1$ et la seconde par $\cos\alpha_1$, l’addition fait disparaître les termes en $\dot\alpha_1$ :
$$\boxed{\dot\lambda_1=-\dot y\cos\alpha_1}$$
En multipliant la première par $\cos\alpha_1$ et en retranchant la seconde multipliée par $\sin\alpha_1$, on trouve
$$\boxed{\lambda_1\dot\alpha_1=\dot y\sin\alpha_1}$$
Les signes ont une lecture géométrique : à la montée, le câble raccourcit mais s’incline davantage par rapport à la verticale.

**II.A — Étude de l’évolution dynamique**

### Q5
> [!INDICATION]
> Passer de l’arbre moteur à l’arbre du tambour, puis de la vitesse de rotation du tambour à celle du câble à sa périphérie.

#### Solution

Le réducteur donne une vitesse de sortie de module $\rho\omega_m$ en montée. Sans glissement et pour un rayon constant $R$, le tambour avale une longueur $R\rho\omega_m$ par unité de temps. Or $\lambda_1$ représente la longueur **libre**, non la longueur enroulée :
$$\boxed{\dot\lambda_1=-R\rho\omega_m}$$
Ici $R\rho=1{,}5\ \mathrm{mm}$ : un radian parcouru par le moteur en montée raccourcit le câble de $1{,}5\ \mathrm{mm}$ dans ce modèle.

### Q6
> [!INDICATION]
> Inventorier les énergies des éléments dont l’inertie n’est pas négligée. Les écrire ensuite avec une seule vitesse généralisée.

#### Solution

Les quatre vitesses angulaires ont le même carré : chaque rotor apporte $J_m\omega_m^2/2$. La plate-forme ne bascule pas et apporte seulement une énergie de translation $M\dot y^2/2$. Poulies, tambours, câbles et réducteurs ne contribuent pas au bilan inertiel retenu.

D’après Q4 et Q5, le rapport entre vitesse verticale et vitesse moteur dépend de l’angle :
$$r(\alpha_1)=\frac{\dot y}{\omega_m}=\frac{R\rho}{\cos\alpha_1}.$$
Par substitution :
$$\begin{aligned}
E_c(\Sigma/R_0)&=\tfrac12(4J_m)\omega_m^2+\tfrac12 M r^2\omega_m^2\\
&=\tfrac12 J_{\text{éq}}\omega_m^2.
\end{aligned}$$
$$\boxed{J_{\text{éq}}=4J_m+M\frac{R^2\rho^2}{\cos^2\alpha_1}}$$

> [!METHODE]
> Pour « ramener » une masse à un arbre de rotation, identifier les énergies cinétiques. Le quotient des vitesses intervient **au carré** ; $Mr^2$ a bien la dimension d’une inertie.

### Q7
> [!INDICATION]
> Faire le bilan des puissances qui traversent la frontière mécanique : entraînements, pesanteur, appuis. Comparer le signe de la puissance des moteurs de droite à celui des moteurs de gauche.

#### Solution

Pour les arbres tournant dans le sens de référence, la puissance reçue est $C_m\omega_m$. Pour les arbres symétriques, elle est $(-C_m)(-\omega_m)$, donc identique. La puissance totale fournie par les actions motrices est $4C_m\omega_m$. La force de pesanteur est opposée à la vitesse verticale en montée ; sa puissance est $-Mg\dot y$. Les réactions des appuis fixes parfaits ne travaillent pas.

En remplaçant $\dot y$ par $r\omega_m$ :
$$\mathcal P_{\mathrm{ext}}=(4C_m-Mgr)\omega_m.$$
Le coefficient recherché, en $\mathrm{N\,m}$, est
$$\boxed{\mathcal C=4C_m-Mg\,\frac{R\rho}{\cos\alpha_1}}$$

### Q8
> [!INDICATION]
> Appliquer le théorème de l’énergie cinétique à tout l’ensemble. Avant de dériver, repérer ce qui varie dans l’inertie équivalente.

> [!INDICATION]
> Dériver le rapport cinématique en fonction de l’angle, puis multiplier par la vitesse de variation de cet angle.

#### Solution

Les pertes sont négligées : la dérivée de l’énergie cinétique de Q6 est égale à la puissance de Q7. La dérivation complète donne
$$J_{\text{éq}}\omega_m\dot\omega_m+\tfrac12\dot J_{\text{éq}}\omega_m^2=(4C_m-Mgr)\omega_m.$$
Calculons le terme variable :
$$\begin{aligned}
\dot r&=r\tan\alpha_1\,\dot\alpha_1,\\
\tfrac12\dot J_{\text{éq}}&=Mr\dot r.
\end{aligned}$$
En simplifiant l’équation de puissance par $\omega_m$ pendant le mouvement et en isolant le couple d’un seul des moteurs :
$$\boxed{C_m=\tfrac14\left[(4J_m+Mr^2)\dot\omega_m+Mr^2\tan\alpha_1\,\dot\alpha_1\omega_m+Mgr\right]}$$
Le premier terme provient de l’accélération angulaire, le deuxième du changement de géométrie, le dernier du poids. L’expression se prolonge par continuité aux extrémités de la phase de mouvement.

> [!PIEGE]
> Le rayon du tambour est constant, mais $r$ n’est pas ce rayon : il relie la vitesse du moteur à la vitesse **verticale de la charge**. Oublier sa dérivée supprime un terme dynamique.

**II.B — Évolution du couple moteur sur une phase d’accélération / décélération de la plate-forme**

### Q9
> [!INDICATION]
> L’aire sous la vitesse est le déplacement. Utiliser cette aire et la pente du premier segment pour déterminer les deux inconnues du triangle.

> [!INDICATION]
> Pour construire le deuxième arc de position, on peut raisonner sur la distance qui reste à parcourir avant l’arrêt.

#### Solution

**Cadre de la figure B.** Notons $a_y=0{,}5\ \mathrm{m\,s^{-2}}$. Démarrant du repos, la charge atteint la vitesse $a_y T/2$ au bout du premier plateau d’accélération. L’aire du triangle, de base $T$ et de hauteur $V_{\max}$, doit valoir $1\ \mathrm m$. Il vient :
$$\begin{aligned}
d&=\frac12 T\frac{a_yT}{2},\\
T&=2\sqrt{d/a_y}\simeq2{,}83\ \mathrm s,\\
V_{\max}&=\sqrt{a_y d}\simeq0{,}707\ \mathrm{m\,s^{-1}}.
\end{aligned}$$
On marque le changement de phase à $1{,}41\ \mathrm s$. La vitesse monte linéairement, puis redescend linéairement jusqu’à zéro. Pour la position, la hauteur initiale est celle du **centre** : $h=0{,}50\ \mathrm m$, et non zéro.

| Courbe de B | Première moitié | Seconde moitié |
|---|---|---|
| Vitesse | $\dot y=a_yt$ | $\dot y=a_y(T-t)$ |
| Position | $y=h+a_yt^2/2$ | $y=h+d-a_y(T-t)^2/2$ |

Les trois points à placer sur la courbe de position sont $(0\,;\,0{,}50)$, $(1{,}41\,;\,1{,}00)$ et $(2{,}83\,;\,1{,}50)$ en secondes et mètres. La concavité change au point intermédiaire **sans cassure de la tangente** : la vitesse y est continue. La vitesse maximale reste inférieure à la limite de $1\ \mathrm{m\,s^{-1}}$.

```text
Vitesse verticale (m/s)
 0,707 |                *
       |              ** **
       |            **     **
       |           *         *
       |         **           **
       |        *               *
       |      **                 **
       |    **                     **
       |   *                         *
       | **                           **
     0 |*                               *
       ++---------------+---------------+>
        0             1,41            2,83  t (s)

Hauteur du centre G (m)
   1,5 |                           ******
       |                        ***
       |                     ***
       |                   **
       |                 **
     1 |                *
       |              **
       |            **
       |         ***
       |      ***
   0,5 |******
       ++---------------+---------------+>
        0             1,41            2,83  t (s)
```

### Q10
> [!INDICATION]
> À l’équilibre, quels termes du couple de Q8 subsistent lorsque toutes les dérivées cinématiques sont nulles ?

#### Solution

L’accélération du rotor est nulle ; la géométrie ne change pas. Il subsiste le couple qui s’oppose à l’effet du poids :
$$\boxed{C_{m,\mathrm{stat}}=\frac{Mg\,r}{4}=\frac{MgR\rho}{4\cos\alpha_1}}$$
Ce couple n’est pas nul quand la vitesse est nulle. C’est la **puissance mécanique** de maintien qui est alors nulle. Le couple doit d’autant plus augmenter que le câble est proche de l’horizontale.

### Q11
> [!INDICATION]
> Redessiner le triangle rectangle constitué du brin libre, de sa projection horizontale et de la différence de cote entre ses extrémités.

#### Solution

La base horizontale du triangle vaut $u=L-\ell$ ; sa hauteur vaut $v=2H-y-h$, car le bord supérieur est à la cote $y+h$. Il en résulte :
$$\begin{aligned}
\lambda_1&=\sqrt{u^2+v^2},\\
\cos\alpha_1&=\frac{v}{\sqrt{u^2+v^2}}.
\end{aligned}$$
Les deux efforts équivalents ont des projections verticales égales. La somme de ces projections doit reprendre $Mg$. En remplaçant le cosinus dans l’équation d’équilibre :
$$\boxed{F_1=F_3=\frac{Mg}{2}\,\frac{\sqrt{(L-\ell)^2+(2H-y-h)^2}}{2H-y-h}}$$
La cote fixe $2H$ est nécessaire dans l’expression même si elle n’est pas rappelée dans la liste de longueurs de la question.

> [!PIEGE]
> $F_1$ n’est pas la tension à appliquer à chacun des deux tambours de ce côté. C’est la résultante associée au brin **équivalent** de la figure 5. Cette distinction servira au calcul d’allongement.

## Partie III — Analyse de l’influence des différentes sources d’incertitude sur le positionnement de la plate-forme

Une erreur de longueur n’est pas encore une erreur de hauteur. On calculera d’abord l’effet au niveau du câble, puis on appliquera le facteur de sensibilité géométrique. Le second volet de la partie traite d’une mesure d’attitude effectuée sur la plate-forme elle-même.

**III.A — Analyse de deux sources d’incertitude sur le positionnement de la plate-forme**

**III.A.1 — Estimation de l’incertitude due à la résolution du codeur**

### Q12
> [!INDICATION]
> Compter les événements électriques détectés pour le passage d’une fente. Le codeur est côté moteur, pas côté tambour.

#### Solution

Pour une période de la piste optique, chaque voie présente un front montant et un front descendant. Deux voies donnent donc quatre événements. Le nombre de points par tour est $8192$, ce qui est cohérent avec l’unité de comptage sur 13 bits mentionnée plus loin.

On retient le pas entier comme borne de résolution :
$$\boxed{\Delta\theta_{\mathrm{cod}}=\frac{360^\circ}{4\times2048}\simeq0{,}0439^\circ}$$
Le tambour tourne quarante fois moins que le moteur. La longueur de l’arc pour un point codeur est donc
$$\boxed{\Delta\lambda_{\mathrm{cod}}=60\,\frac{1}{40}\,\frac{2\pi}{8192}\ \mathrm{mm}\simeq0{,}00115\ \mathrm{mm}}$$
Il s’agit d’environ $1{,}15\ \mathrm{\mu m}$, pas de $1{,}15\ \mathrm{mm}$.

### Q13
> [!INDICATION]
> Vérifier de quel arbre le constructeur donne le déplacement angulaire. Une minute d’angle n’est pas un centième de degré.

#### Solution

Les dix minutes d’angle désignent le jeu maximal **en sortie**. Pour convertir en arc de câble, il suffit donc de multiplier l’angle en radians par $R$ :
$$\begin{aligned}
\Delta\theta_{\mathrm{sortie}}&=\frac{10}{60}\,\frac{\pi}{180}\ \mathrm{rad},\\
\Delta\lambda_{\text{réd}}&=60\,\frac{\pi}{1080}\ \mathrm{mm}.
\end{aligned}$$
On obtient **$0{,}175\ \mathrm{mm}$ de jeu linéaire maximal**. Il serait incorrect d’appliquer à nouveau le rapport $1/40$.

### Q14
> [!INDICATION]
> Inverser la relation différentielle entre longueur et hauteur. Où un même petit déplacement vertical produit-il le changement de longueur le moins perceptible ?

#### Solution

Dans le modèle local $\lvert\Delta\lambda_1\rvert\simeq\lvert\Delta y\rvert\cos\alpha_1$, c’est le **petit** cosinus qui est défavorable pour retrouver la hauteur à partir de la longueur. Or $u$ est fixe et $v$ diminue pendant la montée : le câble se rapproche de l’horizontale. Le cas défavorable est donc la fin du déplacement.

La figure A donne la hauteur de portique $2H=3\ \mathrm m$ et sa longueur $2L=7\ \mathrm m$. Dans le plan, le bord de la plate-forme mesure $2\ell=1{,}5\ \mathrm m$ et sa hauteur $2h=1\ \mathrm m$. Pour $y=1{,}5\ \mathrm m$ :
$$\begin{aligned}
u&=2{,}75\ \mathrm m,\\
v&=1{,}00\ \mathrm m,\\
\frac{1}{\cos\alpha_1}&=\frac{\sqrt{u^2+v^2}}{v}\simeq2{,}926.
\end{aligned}$$
L’angle est voisin de $70^\circ$. En appliquant le même facteur aux résultats des deux questions précédentes :
$$\boxed{\Delta y_{\mathrm{cod}}\simeq0{,}00337\ \mathrm{mm}}$$
$$\boxed{\Delta y_{\text{réd}}\simeq0{,}511\ \mathrm{mm}}$$
Le jeu domine la quantification, mais même la somme des deux bornes est inférieure à $0{,}52\ \mathrm{mm}$. **Au regard de $10\ \mathrm{mm}$, ces deux effets ne nécessitent pas à eux seuls une correction de commande.**

> [!METHODE]
> Comparer les erreurs à l’exigence **dans son unité et à son point d’application** : ici des millimètres verticaux au centre de la plate-forme, et non des degrés au moteur.

**III.A.2 — Estimation de l’incertitude due à l’allongement des câbles**

### Q15
> [!INDICATION]
> Relier contrainte normale et déformation relative. Pour la section, utiliser le modèle de cylindre plein demandé, malgré la structure tressée réelle.

#### Solution

En traction axiale, la contrainte moyenne est $F/S$. Selon la loi de Hooke, elle est égale au module de Young multiplié par la déformation relative $\Delta\lambda/\lambda$. D’où :
$$\boxed{\Delta\lambda=\frac{F\lambda}{ES}}$$
Le diamètre du câble est $9\ \mathrm{mm}$, donc
$$S=\frac{\pi}{4}(9\times10^{-3})^2\simeq6{,}36\times10^{-5}\ \mathrm{m^2}.$$
Avec une force en newtons, une longueur en mètres et $E$ en pascals, l’allongement obtenu est en mètres. Le produit $ES$ est ici voisin de $6{,}50\times10^6\ \mathrm N$.

### Q16
> [!INDICATION]
> Partir de l’effort par câble matériel, puis appliquer la majoration demandée. Ce sont deux opérations différentes.

> [!INDICATION]
> La longueur libre diminue pendant que la traction augmente. Pour choisir la position la plus défavorable, étudier leur produit, pas un seul de ses facteurs.

#### Solution

En montée centrée, deux paires supérieures portent la plate-forme. L’effort individuel dans chaque câble d’une paire est donc, dans le modèle :
$$F_{\mathrm{ind}}=\frac{F_1}{2}=\frac{Mg}{4\cos\alpha_1}.$$
La simulation des autres configurations conduit à prendre $F_{\mathrm{dim}}=2F_{\mathrm{ind}}$ pour évaluer la déformation. Il faut ensuite chercher le maximum de $F_{\mathrm{dim}}\lambda_1$. En reprenant le triangle de Q11 :
$$\begin{aligned}
F_{\mathrm{dim}}\lambda_1&=\frac{Mg}{2}\frac{\lambda_1^2}{v}\\
&=\frac{Mg}{2}\left(v+\frac{u^2}{v}\right).
\end{aligned}$$
Entre le bas et le haut, $v$ passe de $2$ à $1\ \mathrm m$. Sur tout cet intervalle, $1-u^2/v^2$ est négatif. Le terme entre parenthèses augmente donc **quand $v$ décroît** : on se place en haut, même si le câble y est plus court.

À cette position, $\lambda_1\simeq2{,}926\ \mathrm m$ et $F_{\mathrm{ind}}\simeq4{,}42\ \mathrm{kN}$. La force de calcul vaut $8{,}84\ \mathrm{kN}$. D’où :
$$\begin{aligned}
\Delta\lambda_{\mathrm{rdm}}&=\frac{F_{\mathrm{dim}}\lambda_1}{ES}\simeq3{,}98\ \mathrm{mm},\\
\Delta y_{\mathrm{rdm}}&\simeq\frac{3{,}98}{\cos\alpha_1}\ \mathrm{mm}\simeq11{,}6\ \mathrm{mm}.
\end{aligned}$$
Le facteur $1/\cos\alpha_1$ est lui aussi maximal en haut. **Le seuil de $10\ \mathrm{mm}$ peut être dépassé** : une consigne d’enroulement purement géométrique est insuffisante. Le codeur peut mesurer parfaitement la rotation sans mesurer l’allongement du brin libre.

> [!PIEGE]
> Ne pas doubler la résultante de Q11 puis l’appliquer à une section de diamètre $9\ \mathrm{mm}$. On attribuerait à un seul câble la charge de sa paire avant même d’appliquer la majoration de calcul.

**III.B — Détection d’un défaut de positionnement**

### Q17
> [!INDICATION]
> Écrire la grandeur à l’entrée de l’intégrateur de la figure 7. Ne pas confondre la sortie de l’intégrateur avec sa dérivée.

#### Solution

La boucle compare l’angle accélérométrique à l’estimation courante ; l’écart est multiplié par $K_f$. On ajoute la vitesse gyrométrique à cette correction de vitesse angulaire. À conditions initiales nulles, le schéma s’écrit
$$p\widehat\Theta=K_f(\Theta_{\mathrm{acc}}-\widehat\Theta)+\Omega_{\mathrm{gyro}}.$$
On déplace $-K_f\widehat\Theta$ dans le membre de gauche. Puisque le système est linéaire, on peut lire séparément le coefficient de chaque entrée :
$$\widehat\Theta=\frac{K_f}{p+K_f}\Theta_{\mathrm{acc}}+\frac{1}{p+K_f}\Omega_{\mathrm{gyro}}.$$
Ainsi **$H_a=K_f/(p+K_f)$ et $H_g=1/(p+K_f)$**. Le premier rapport relie deux angles ; le second transforme une vitesse angulaire en angle et a la dimension d’un temps.

### Q18
> [!INDICATION]
> Comparer l’entrée du bloc supérieur sur les deux schémas. La figure 8 fait apparaître un intégrateur avant le bloc dont on cherche le transfert.

#### Solution

Le produit du nouvel intégrateur et de $H_1$ doit reproduire $H_g$. On impose donc $H_1/p=H_g$. Pour la voie accélérométrique, aucune intégration n’a été ajoutée : $H_2=H_a$. En posant $\tau_f=1/K_f$ :
$$\begin{aligned}
H_1(p)&=\frac{\tau_f p}{1+\tau_f p},\\
H_2(p)&=\frac{1}{1+\tau_f p}.
\end{aligned}$$
La constante de temps $\tau_f$ est en secondes et le pôle est $-K_f$. La pulsation de cassure vaut $K_f$ en $\mathrm{rad\,s^{-1}}$, soit une fréquence $K_f/(2\pi)$ en hertz.

Le gain de $H_1$ aux hautes fréquences et celui de $H_2$ aux basses fréquences valent tous deux 1, sans unité.

> [!METHODE]
> Le mot « complémentaire » se vérifie sur les **transferts** : $H_1+H_2=1$. Si les deux voies fournissaient exactement le même angle, leur combinaison le restituerait sans déformation. Ce ne sont pas les gains en décibels qu’il faut additionner.

### Q19
> [!INDICATION]
> Prendre le module en $p=j\omega$, puis comparer la pulsation à la cassure. Marquer aussi le point où les deux termes du dénominateur ont le même module.

#### Solution

Prenons $s=\omega/K_f$, sans dimension. Les modules valent $s/\sqrt{1+s^2}$ pour $H_1$ et $1/\sqrt{1+s^2}$ pour $H_2$. Sur un axe horizontal logarithmique, les asymptotes sont donc :

| Fonction | Avant $K_f$ | Après $K_f$ | Type |
|---|---|---|---|
| $H_1$ sur $\Theta_{\mathrm{gyro}}$ | droite $20\log_{10}s$, pente $+20\ \text{dB/décade}$ | horizontale à $0\ \mathrm{dB}$ | passe-haut |
| $H_2$ sur $\Theta_{\mathrm{acc}}$ | horizontale à $0\ \mathrm{dB}$ | droite $-20\log_{10}s$, pente $-20\ \text{dB/décade}$ | passe-bas |

Les deux segments de chaque asymptote se rencontrent au point $(K_f,0\ \mathrm{dB})$. Pour tracer les courbes réelles, passer **sous** ce point : à la cassure, chaque module vaut $1/\sqrt2$. Quelques ordonnées réelles :

| $\omega/K_f$ | $0{,}1$ | $1$ | $10$ |
|---|---:|---:|---:|
| $20\log_{10}\lvert H_1\rvert$ ($\mathrm{dB}$) | $-20{,}04$ | $-3{,}01$ | $-0{,}04$ |
| $20\log_{10}\lvert H_2\rvert$ ($\mathrm{dB}$) | $-0{,}04$ | $-3{,}01$ | $-20{,}04$ |

La voie accélérométrique donne la référence lente sans transmettre tout son bruit rapide ; la voie gyrométrique intégrée suit les variations rapides sans imposer à la sortie sa dérive à long terme.

Les points `.` figurent les asymptotes, les étoiles `*` les courbes réelles et les `x` les portions confondues à l’échelle du tracé.

```text
Gain de H1 (passe-haut) (dB)
     0 |                ......xxxxxxxxxxx
       |               .  ****
    -3 |             ..***
       |            . *
       |           .**
       |          x*
    -9 |         x
       |        x
       |      xx
       |     x
   -15 |    x
       |   x
       | .x
       |x*
   -21 |
       ++---------------+---------------+>
        0,1             1              10  ω/K_f (log)

Gain de H2 (passe-bas) (dB)
     0 |xxxxxxxxxxx......
       |           ****  .
    -3 |               ***..
       |                  * .
       |                   **.
       |                     *x
    -9 |                       x
       |                        x
       |                         xx
       |                           x
   -15 |                            x
       |                             x
       |                              x.
       |                               *x
   -21 |
       ++---------------+---------------+>
        0,1             1              10  ω/K_f (log)
```

### Q20
> [!INDICATION]
> Revenir à l’équation différentielle de Q17. Pour vérifier une discrétisation, préciser l’indice temporel choisi pour chaque grandeur du membre de droite.

> [!INDICATION]
> Comparer l’équation exacte qui donnerait les parenthèses demandées avec un pas d’Euler progressif. Les deux constructions peuvent être du même ordre sans être identiques.

#### Solution

En notant $\hat\theta$ l’angle estimé, l’équation continue est
$$\dot{\hat\theta}=\omega_{\mathrm{gyro}}+K_f(\theta_{\mathrm{acc}}-\hat\theta).$$

**Récurrence sous la forme du sujet.** Approchons la dérivée par la variation depuis le dernier échantillon, et évaluons la correction d’angle avec les grandeurs à l’instant $n$ :
$$\hat\theta_n-\hat\theta_{n-1}=T_e\omega_{\mathrm{gyro},n}+K_fT_e(\theta_{\mathrm{acc},n}-\hat\theta_n).$$
Le dernier terme contient l’angle nouveau. Après regroupement et division par $1+K_fT_e$, on obtient exactement
$$\hat\theta_n=\mathcal A(\hat\theta_{n-1}+T_e\omega_{\mathrm{gyro},n})+\mathcal B\theta_{\mathrm{acc},n},$$
avec
$$\boxed{\mathcal A=\frac{1}{1+K_fT_e}}$$
$$\boxed{\mathcal B=\frac{K_fT_e}{1+K_fT_e}}$$
Ces coefficients sont sans dimension et leur somme vaut 1. La parenthèse est la prédiction d’angle par le gyromètre ; l’autre terme la corrige d’après l’accéléromètre.

**Nuance sur « Euler explicite ».** L’équation qui vient d’être résolue utilise un Euler **arrière**. Sa mise en œuvre est explicite après isolement de $\hat\theta_n$, mais l’Euler explicite au sens numérique évaluerait la dérivée au début du pas :
$$\hat\theta_n=(1-K_fT_e)\hat\theta_{n-1}+T_e\omega_{\mathrm{gyro},n-1}+K_fT_e\theta_{\mathrm{acc},n-1}.$$
Dans cette dernière équation, le coefficient de la vitesse est $T_e$. Pour des signaux réguliers, décaler les échantillons d’entrée d’un pas dans les termes en $T_e$ modifie la formule à l’ordre $T_e^2$. Remplacer $T_e$ par $(1-K_fT_e)T_e$ a le même ordre d’effet.

Les poids $\mathcal A\simeq1-K_fT_e$ et $\mathcal B\simeq K_fT_e$ conviennent donc au premier ordre.

### Q21
> [!INDICATION]
> Traiter séparément les trois zones pointillées : définition des poids, condition temporelle, mise à jour des angles. Vérifier les unités avant de coder une multiplication par le temps.

#### Solution

**Figure C — définition des poids.** La période `Te` est fournie en microsecondes alors que `Tau = 0.1` est la constante de temps en secondes. Les lignes à inscrire avec la forme rationnelle sont :

```text
A = 1 / (1 + Kf * Te * 1e-6)
B = 1 - A
```

La période est de $2\ \mathrm{ms}$ et $K_f=10\ \mathrm{s^{-1}}$. Le produit $K_fT_e$ vaut $0{,}02$. On obtient **$A\simeq0{,}98039$ et $B\simeq0{,}01961$**.

Avec les poids tronqués au premier ordre de Q20, les valeurs seraient respectivement $0{,}98$ et $0{,}02$.

**Transition Attente → Traitement.** `Dt` et `Te` sont ici dans la même unité.

```text
when(Dt >= Te)
```

Le franchissement du seuil déclenche la transition, y compris si l’horloge est consultée un peu après l’échéance. L’action de sortie `Tn = t` mémorise l’instant pour le prochain calcul de durée.

**Entrée dans Traitement.** On applique à chaque axe la récurrence au pas nominal `Te`, utilisé aussi dans les coefficients $A$ et $B$.

```text
Angle_X = A * (Angle_X + GyrX * Te * 1e-6) + B * AccX
Angle_Y = A * (Angle_Y + GyrY * Te * 1e-6) + B * AccY
Angle_Z = A * (Angle_Z + GyrZ * Te * 1e-6) + B * AccZ
```

> [!PIEGE]
> Les termes ajoutés doivent tous être des angles. La légende de C suppose que les variables accélérométriques contiennent **déjà des angles déduits des mesures**. Des accélérations brutes en $\mathrm{m\,s^{-2}}$ ne pourraient pas être insérées dans ces trois sommes.

## Partie IV — Étude de l’exigence « fournir l’énergie électrique aux moteurs »

Le calcul suit trois niveaux : f.é.m. d’une phase, tension entre deux phases du moteur, puis tension du bus continu. Dans la seconde moitié de la partie, le sens du transfert d’énergie s’inverse et c’est la capacité de stockage du bus qui devient déterminante.

**IV.A — Détermination de la tension d’alimentation du moteur synchrone**

### Q22
> [!INDICATION]
> Chercher ce qui maximise le couple en valeur absolue sans augmenter le courant. Pour classer un point dans un quadrant, fixer les axes et distinguer signe du couple et signe de la puissance.

#### Solution

Le courant efficace est positif. Pour obtenir un couple de module imposé, la loi du sujet demande d’autant moins de courant que $|\cos\psi|$ est grand. Les choix $0$ et $\pi$ exploitent tout le courant pour le couple. Les pertes Joule $3R_s I_s^2$ sont ainsi minimales pour le couple demandé.

Plaçons la vitesse en abscisse et le couple en ordonnée. Si l’on conserve l’écriture **signée sur un axe fixe** $C_m=k_tI_s\cos\psi$, $\psi=0$ donne le demi-plan $C_m>0$ et $\psi=\pi$ le demi-plan $C_m<0$. Pour distinguer moteur et frein dans chaque demi-plan, on utilise le signe de $C_m\omega_m$ :

| Quadrant | Signe de $\omega_m$ | Signe de $C_m$ | $\psi$ dans la loi de couple signée | Fonctionnement |
|---|---|---|---|---|
| I | $+$ | $+$ | $0$ | moteur |
| II | $-$ | $+$ | $\pi$ n’intervient pas : $\psi=0$ | générateur |
| III | $-$ | $-$ | $\pi$ | moteur |
| IV | $+$ | $-$ | $\pi$ | générateur |

Il existe une précaution pour la marche arrière. Si « en phase avec la f.é.m. » est pris littéralement **par rapport à la f.é.m. réelle après inversion du mouvement**, l’identité à conserver avec des modules efficaces positifs est
$$C_m\omega_m=3EI_s\cos\psi.$$
Dans cette convention de phase, $\psi=0$ signifie *puissance motrice* (I, III) et $\psi=\pi$ *puissance génératrice* (II, IV) ; le sens de rotation intervient lorsqu’on en déduit le couple algébrique. Pour la rotation positive des Q23–Q24, on retrouve sans ambiguïté I pour $0$ et IV pour $\pi$.

### Q23
> [!INDICATION]
> Prendre le courant comme axe réel du diagramme. Quelles tensions s’ajoutent sur cet axe ? Quelle chute de tension est en quadrature ?

#### Solution

Le modèle par phase est une f.é.m. en série avec une résistance et une inductance. En notation complexe de valeurs efficaces,
$$\underline V_s=\underline E+R_s\underline I_s+j\omega L_c\underline I_s.$$
Pour $\psi=0$, le vecteur de f.é.m. est orienté comme le vecteur courant. On fait une construction de Fresnel bout à bout :

```text
                              C   extrémité de V_s
                           ↗  ↑
                        ↗     │  BC : chute inductive
                     ↗        │
 O ───────────────→ A ──────→ B     direction du courant
        OA : E       AB : chute résistive
```

Le vecteur tension est $\overrightarrow{OC}$. Sa projection horizontale vaut $E+R_sI_s$, sa projection verticale vaut $\omega L_cI_s$. Par Pythagore :
$$\boxed{V_s=\sqrt{(E+R_sI_s)^2+(\omega L_c I_s)^2}}$$

> [!PIEGE]
> Même lorsque $I_s$ est en phase avec $E$, il ne l’est pas nécessairement avec $V_s$. Ajouter arithmétiquement les trois valeurs efficaces surestimerait la tension requise.

### Q24
> [!INDICATION]
> La constante de tension du tableau se réfère à une vitesse en tours par minute et à une mesure entre deux phases à vide.

> [!INDICATION]
> Distinguer la vitesse mécanique du rotor et la pulsation électrique à utiliser dans la réactance.

#### Solution

La vitesse de rotation correspondant à $224{,}5\ \mathrm{rad\,s^{-1}}$ vaut $60\omega_m/(2\pi)\simeq2144\ \mathrm{tr\,min^{-1}}$. La f.é.m. est proportionnelle à cette vitesse. Pour le stator en étoile, il faut en outre diviser la tension entre phases par $\sqrt3$ pour obtenir la f.é.m. simple :
$$E=\frac{134}{\sqrt3}\frac{60\omega_m}{2\pi\times1000}\simeq165{,}9\ \mathrm V.$$
Le courant qui donne $5\ \mathrm{N\,m}$ avec $\cos\psi=1$ est
$$I_s=\frac{5}{2{,}22}\simeq2{,}25\ \mathrm A.$$

La machine a quatre paires de pôles : il y a quatre périodes électriques par tour mécanique. La pulsation électrique est donc $898\ \mathrm{rad\,s^{-1}}$ et la fréquence
$$f=\frac{4\omega_m}{2\pi}\simeq142{,}9\ \mathrm{Hz}.$$
Le bilan de conversion donne aussi $C_m\omega_m=3EI_s$ pour $\psi=0$. La puissance mécanique est égale à la puissance électrique convertie, de contribution $EI_s$ par phase. On retrouve $E\simeq166\ \mathrm V$ à la précision des constantes constructeur.

Ainsi $R_sI_s\simeq2{,}55\ \mathrm V$ et $\omega L_c I_s\simeq24{,}3\ \mathrm V$. La première chute doit être ajoutée à $E$ **avant** le calcul de la norme. On trouve :
$$\boxed{V_s\simeq170{,}1\ \mathrm V\text{ par phase}}$$
$$\boxed{U_s=\sqrt3 V_s\simeq295\ \mathrm V\text{ entre phases}}$$
Comme contrôle, la tension composée en charge est légèrement supérieure à celle à vide à la même vitesse, voisine de $287\ \mathrm V$.

**IV.B — Analyse de la tension délivrée par le variateur**

### Q25
> [!INDICATION]
> En régime périodique, intégrer sur une période la tension d’une inductance de liaison. Puis choisir le cas du réseau qui donne le moins de tension au moteur.

#### Solution

Dans une liaison idéale avec lissage série, la différence entre la tension redressée et la tension du bus est la tension de l’inductance. Sur une période $T_r$ de régime établi, sa moyenne vaut
$$\langle u_L\rangle=\frac{L}{T_r}\big[i(t+T_r)-i(t)\big]=0.$$
Il n’y a donc pas de chute **moyenne** entre la sortie redressée et le bus. Le modèle lissé donne
$$\boxed{U_0=\langle u_{\mathrm{red}}\rangle=\frac{3\sqrt2}{\pi}U_r}$$

Le cas défavorable est le réseau à $-10\,\%$, soit $360\ \mathrm V$ entre phases. Il donne $U_{0,\min}\simeq486\ \mathrm V$. Il ne faut pas comparer directement ce nombre à $295\ \mathrm V$ : le premier concerne le continu, le second le fondamental alternatif entre phases. Après application du rapport MLI, la tension disponible est
$$U_{\mathrm{fond,dispo}}=0{,}67\,U_{0,\min}\simeq326\ \mathrm V.$$
**La tension nécessaire de $295\ \mathrm V$ est accessible**, même lorsque le réseau est en bas de sa tolérance.

**IV.C — Justification de la présence de la résistance de freinage $R_F$**

### Q26
> [!INDICATION]
> Suivre l’énergie lorsque la charge entraîne le moteur et non l’inverse. Que se passe-t-il si l’amont ne peut pas reprendre cette énergie ?

#### Solution

Pendant une descente freinée, la machine renvoie de l’énergie électrique vers le bus continu. Le pont de diodes du redresseur de la figure 9 bloque le retour vers le réseau. L’énergie récupérée charge le condensateur et élève la tension du bus. Le transistor $T_F$ connecte alors $R_F$, qui **dissipe l’excédent par effet Joule et limite la tension du bus**.

### Q27
> [!INDICATION]
> Faire le bilan entre le début et la fin de la descente. Préciser si la réponse concerne la charge entière ou un seul entraînement.

#### Solution

À vitesses initiale et finale égales, il n’y a pas de variation nette d’énergie cinétique. En l’absence de pertes, toute la diminution d’énergie potentielle est récupérable électriquement. Le sujet a déjà réparti la masse entre les quatre moteurs : $154\ \mathrm{kg}$ est la masse équivalente pour **un** entraînement.

$$\boxed{W_{\text{réc,1}}=154\,g d\simeq1{,}51\times10^3\ \mathrm J}$$

Pour la plate-forme entière, le résultat serait quatre fois supérieur, soit environ $6{,}04\ \mathrm{kJ}$. C’est le premier chiffre qui permet une comparaison avec le condensateur d’un motovariateur.

### Q28
> [!INDICATION]
> Le condensateur n’est pas vide au début de la descente. Comparer deux énergies de stockage plutôt que de calculer seulement celle à la tension limite.

#### Solution

L’énergie électrostatique à la tension $U$ est $CU^2/2$. La tension initiale est $540\ \mathrm V$ et sa valeur maximale autorisée est $1{,}1\times540=594\ \mathrm V$. Avec $C=2\times10^{-3}\ \mathrm F$ :
$$\begin{aligned}
W_{\mathrm{initial}}&=\tfrac12 C(540)^2=291{,}6\ \mathrm J,\\
W_{\mathrm{limite}}&=\tfrac12 C(594)^2\simeq352{,}8\ \mathrm J,\\
\Delta W_C&=W_{\mathrm{limite}}-W_{\mathrm{initial}}\simeq61{,}2\ \mathrm J.
\end{aligned}$$
La marge disponible représente à peine $4\,\%$ de l’énergie récupérée en Q27. **Le stockage capacitif ne suffit pas ; il faut évacuer l’excédent, ici par la résistance de freinage.**

> [!PIEGE]
> La variation pertinente est proportionnelle à $U_f^2-U_i^2$, pas à $(U_f-U_i)^2$.

## Partie V — Étude de l’asservissement de la longueur d’un câble pour gérer le mouvement

La boucle interne du motovariateur est déjà modélisée par un premier ordre entre tension de commande et vitesse. La boucle étudiée maintenant est une **boucle de position** : l’intégration de la vitesse et le capteur de position doivent figurer dans son gain de boucle.

### Q29
> [!INDICATION]
> Le module d’un premier ordre est divisé par $\sqrt2$ à sa pulsation de coupure. Dans quelle unité la bande passante est-elle donnée ?

#### Solution

Pour un transfert $b/(1+\tau p)$, le module normalisé est $1/\sqrt{1+\tau^2\omega^2}$. La condition de coupure est donc $\tau\omega_c=1$. La donnée est une fréquence et non une pulsation :
$$\boxed{\tau=\frac{1}{2\pi\times200}\ \mathrm s\simeq796\ \mathrm{\mu s}}$$
La valeur proposée est cohérente avec la bande passante à $-3\ \mathrm{dB}$.

### Q30
> [!INDICATION]
> Écrire les deux termes comparés en points lorsque les deux angles en radians sont égaux.

#### Solution

L’écart au comparateur vaut $\varepsilon=K_a\theta_c-c\theta$. Quand il s’annule, on a $\theta=(K_a/c)\theta_c$. Pour que cela signifie « angle réel égal à l’angle demandé » quelle que soit la consigne, le quotient doit valoir 1 :
$$\boxed{K_a=c=1304\ \mathrm{point\,rad^{-1}}}$$
On dispose alors de l’identité $\varepsilon=c(\theta_c-\theta)=c\mu$. Elle servira en Q33 pour passer de l’écart en points à l’erreur en radians.

### Q31
> [!INDICATION]
> Partir de l’écart, parcourir la chaîne puis revenir au comparateur. L’adaptateur de consigne est-il sur ce parcours ?

> [!INDICATION]
> Construire d’abord la contribution de l’intégrateur seul. Ajouter celle du premier ordre pour le gain **et** pour la phase.

#### Solution

**Fonction à inscrire figure D.** Sur le tour de boucle, on rencontre le correcteur $a$, le motovariateur, l’intégrateur vitesse-position, puis le capteur $c$. L’adaptateur $K_a$ est extérieur à ce parcours. En convertissant les millivolts de $a$ en volts :
$$\begin{aligned}
K&=0{,}0434\times31{,}4\times1304\simeq1777\ \mathrm{s^{-1}},\\
H_{\mathrm{bo}}(j\omega)&=\frac{K}{j\omega(1+j\tau\omega)}.
\end{aligned}$$

**Construction du gain.** La cassure est à $\omega_b=1/\tau\simeq1{,}256\times10^3\ \mathrm{rad\,s^{-1}}$. À basse pulsation, le premier ordre a un module normalisé proche de 1 : la droite du gain est donc celle de $K/\omega$, de pente $-20\ \text{dB/décade}$. À haute pulsation, le module est équivalent à $K/(\tau\omega^2)$, ce qui donne $-40\ \text{dB/décade}$. Leur jonction a pour ordonnée
$$G_{\mathrm{as}}(\omega_b)=20\log_{10}(K\tau)\simeq+3{,}01\ \mathrm{dB}.$$
À cette même pulsation, le facteur du premier ordre abaisse le gain réel de $3{,}01\ \mathrm{dB}$ par rapport à l’asymptote. **La courbe réelle passe donc pratiquement par $0\ \mathrm{dB}$ à la cassure.**

**Construction de la phase.** L’intégrateur donne $-90^\circ$ partout. Le premier ordre fait progressivement perdre $90^\circ$ supplémentaires. Les niveaux asymptotiques sont donc $-90^\circ$ et $-180^\circ$.

Pour l’approximation en trois segments, placer la transition de $\omega_b/10$ à $10\omega_b$. Elle a une pente de $-45^\circ$ par décade et passe par $-135^\circ$ à $\omega_b$.

Les expressions réelles à utiliser entre ces repères sont :
$$\begin{aligned}
G&=20\log_{10}(K/\omega)-10\log_{10}(1+(\omega/\omega_b)^2),\\
\varphi&=-90^\circ-\arctan(\omega/\omega_b)
\end{aligned}$$
avec l’arctangente en degrés. Pour reporter les deux courbes réelles sur les axes logarithmiques de D :

| $\omega$ ($\mathrm{rad\,s^{-1}}$) | Gain ($\mathrm{dB}$) | Phase |
|---:|---:|---:|
| $10$ | $45{,}0$ | $-90{,}5^\circ$ |
| $100$ | $25{,}0$ | $-94{,}6^\circ$ |
| $1000$ | $2{,}86$ | $-128{,}5^\circ$ |
| $1256$ | $\simeq0$ | $-135^\circ$ |
| $10^4$ | $-33{,}1$ | $-172{,}8^\circ$ |
| $10^5$ | $-73{,}0$ | $-179{,}3^\circ$ |

Les points `.` figurent les asymptotes, les étoiles `*` les courbes réelles et les `x` les portions confondues à l’échelle du tracé.

```text
Gain (dB)
       |xx
    40 |  xxx
       |     xx
       |       xxx
       |          xxx
    20 |             xxx
       |                xx
       |                  xxx
       |                     xx.
     0 |                       *.
       |                        *x
       |                          xx
       |                            x
   -20 |                             xx
       |                               x
       |                                x
       |                                 xx
   -40 |                                   x
       |                                    x
       |                                     xx
       |                                       x
   -60 |                                        xx
       |                                          x
       |                                           x
       |                                            x
       ++----------+----------+----------+----------+>
        10^1     10^2       10^3       10^4       10^5  ω (rad/s, log)

Phase (°)
   -90 |xxxxxxxxx....
       |         ****x
       |              xx
  -105 |                x*
       |                 .*
       |                  .*
  -120 |                   .x
       |                     x
       |                      x
  -135 |                       x
       |                        x
       |                         x.
  -150 |                          *.
       |                           *.
       |                            *.
  -165 |                             *x.
       |                               *x
       |                                 x*****
  -180 |                                  .....xxxxxx
       ++----------+----------+----------+----------+>
        10^1     10^2       10^3       10^4       10^5  ω (rad/s, log)
```

> [!PIEGE]
> La cassure du premier ordre est définie par son propre dénominateur. Le passage à $0\ \mathrm{dB}$ dépend, lui, du gain total. Leur quasi-coïncidence dans cet exercice est le résultat du choix de $a$, non une propriété générale.

### Q32
> [!INDICATION]
> Se placer à la pulsation où le **module réel** vaut 1. Lire la phase à cette même abscisse.

#### Solution

Sur D, le gain réel traverse $0\ \mathrm{dB}$ à environ $1{,}26\times10^3\ \mathrm{rad\,s^{-1}}$. L’argument est alors voisin de $-135^\circ$. La distance à $-180^\circ$ vaut
$$\boxed{M_\varphi\simeq180^\circ-135^\circ=45^\circ}$$
Le réglage prescrit convient. On peut le contrôler sans lecture graphique : pour une phase de $-135^\circ$, il faut $\tau\omega=1$. À cette pulsation le module est $abc\tau/\sqrt2$ ; l’imposer égal à 1 redonne $a=\sqrt2/(bc\tau)\simeq43{,}4\ \mathrm{mV\,point^{-1}}$.

### Q33
> [!INDICATION]
> Utiliser Q30 pour écrire la chaîne directe depuis l’erreur en radians, puis remplacer la sortie dans la définition de cette erreur.

#### Solution

La chaîne de $\varepsilon$ vers $\Theta$ vaut $ab/[p(1+\tau p)]$. L’écart à son entrée étant $c\mu$, la sortie vérifie
$$\Theta=H_{\mathrm{bo}}\mu.$$
Mais la consigne se décompose en $\Theta_c=\Theta+\mu$. En substituant, on obtient
$$\boxed{\mu(p)=\frac{1}{1+H_{\mathrm{bo}}(p)}\,\Theta_c(p)}$$
Le numérateur serait $H_{\mathrm{bo}}$ pour le transfert de la consigne vers la **sortie**. Ici on cherche le transfert de la consigne vers l’**erreur**.

### Q34
> [!INDICATION]
> Introduire successivement l’image d’un échelon puis celle d’une rampe dans Q33. Vérifier la stabilité avant d’utiliser le théorème de la valeur finale.

> [!INDICATION]
> Pour interpréter le « pourcentage » de poursuite, regarder la dimension du quotient de l’erreur d’angle par la pente de consigne.

#### Solution

Le transfert de la consigne vers l’erreur peut s’écrire
$$\frac{\mu(p)}{\Theta_c(p)}=\frac{p(1+\tau p)}{\tau p^2+p+K}.$$
Le trinôme du dénominateur est du second degré à coefficients strictement positifs : ses pôles sont dans le demi-plan gauche. Le régime permanent de l’erreur se calcule par $\lim_{p\to0}p\mu(p)$ pour les deux entrées étudiées.

**Échelon.** Avec $\Theta_c=\theta_0/p$, on trouve
$$\mu_p=\theta_0\lim_{p\to0}\frac{p(1+\tau p)}{\tau p^2+p+K}=0.$$
La position commandée est atteinte sans erreur permanente dans ce modèle. Le critère de $0{,}1\,\%$ est satisfait pour l’échelon.

**Rampe.** Avec $\Theta_c=\omega_0/p^2$, un facteur $p$ de plus se simplifie. Il vient
$$\boxed{\mu_v=\omega_0\lim_{p\to0}\frac{1+\tau p}{\tau p^2+p+K}=\frac{\omega_0}{abc}}$$
L’application numérique exploitable sans fixer la pente est
$$\frac{\mu_v}{\omega_0}\simeq5{,}63\times10^{-4}\ \mathrm s.$$
Le mouvement suit donc la rampe avec un retard équivalent de $0{,}563\ \mathrm{ms}$. À $1\ \mathrm{rad\,s^{-1}}$, cela représente une erreur d’angle de $0{,}000563\ \mathrm{rad}$ et non une erreur de vitesse de cette valeur.

**Comparaison à l’exigence.** Pour une pente non nulle, le critère se rapporte à la consigne angulaire instantanée $\theta_c(t)=\omega_0t$. En régime établi,
$$\frac{|\mu_v|}{|\theta_c(t)|}=\frac{1}{Kt}\simeq\frac{5{,}63\times10^{-4}\ \mathrm s}{t}.$$
L’erreur relative tend vers zéro. En régime établi, le seuil de $0{,}1\,\%$ est respecté pour $t>1/(0{,}001K)\simeq0{,}563\ \mathrm s$.

> [!METHODE]
> Une boucle de position avec un intégrateur peut annuler l’erreur permanente sur échelon tout en gardant un décalage constant sur rampe. Sur cette dernière, le moteur finit par tourner à la bonne vitesse : c’est sa **position** qui reste en retard.

## Partie VI — Synthèse

La dernière comparaison concerne les deux machines complètes. La restriction au plan médian était un choix d’étude de CAROCA, pas une limitation de ses mobilités dans l’espace.

### Q35
> [!INDICATION]
> Comparer les mouvements commandables, les masses à accélérer et les infrastructures qui supportent ces masses. Pour le mode manuel, se demander si les mouvements demandés correspondent directement aux actionneurs.

#### Solution

**À reporter figure E, un mot ou un nombre par case :**

| Critères | Robot à câbles | Robot portique |
|---|---|---|
| Nombre de degrés de liberté du robot | 6 | 3 |
| Performances dynamiques en translation | Élevées | Moindres |
| Coût de l’infrastructure génie civil | Faible | Élevé |
| Facilité de pilotage manuel | Difficile | Facile |

Le robot à câbles commande l’attitude spatiale, soit trois translations et trois rotations. Ses moteurs restent sur la structure fixe et il n’a pas à accélérer une poutre roulante pour déplacer la charge. Les appréciations de performances et de coût sont **comparatives** : le portique exige notamment deux longs rails porteurs, mais ses trois mouvements de translation se commandent séparément. Pour le robot à câbles, un déplacement manuel dans une seule direction peut déjà demander d’agir sur plusieurs treuils tout en maintenant les tensions.

## Bilan

- **De la géométrie à la commande :** dessiner le triangle du brin supérieur suffit à retrouver aussi bien le rapport de vitesses que le facteur d’amplification des erreurs. Plus le câble est proche de l’horizontale, plus l’effort et la sensibilité verticale augmentent.
- **Du modèle équivalent au dimensionnement :** sommer les puissances des quatre moteurs, puis revenir à l’effort d’un seul câble pour la résistance des matériaux. C’est cette distinction qui conduit à un allongement d’environ $4\ \mathrm{mm}$, correspondant à près de $12\ \mathrm{mm}$ sur la hauteur.
- **De la mesure à l’estimation :** un bon codeur ne mesure ni le jeu en sortie ni la déformation du câble. Le filtre complémentaire utilise la voie lente pour la référence d’angle et la voie rapide pour les variations.
- **De l’alimentation au freinage :** disposer d’assez de tension pour monter ne signifie pas pouvoir stocker l’énergie restituée en descente. Les vérifications portent sur des grandeurs et des sens de transfert différents.
- **De la boucle ouverte à l’exigence :** la marge se lit au passage réel à $0\ \mathrm{dB}$, la précision permanente à basse fréquence. Une bonne marge de position moteur ne dispense jamais de vérifier la position de la charge.
