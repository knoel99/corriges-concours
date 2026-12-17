# Mines-Ponts PSI — Sciences industrielles 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Que faut-il stabiliser pour filmer depuis une poignée mobile ? Pas la position du photographe : on veut justement pouvoir se déplacer en travelling. C'est **l'orientation de la caméra** que l'on veut préserver. Le sujet fait étudier successivement la manière de la maintenir par la pesanteur, de la mesurer, puis de la corriger par des moteurs.

| Partie | Questions | Travail principal |
|---|---|---|
| I. Stabilisateurs passif et actif | Q1–Q11 | Passer d'une condition cinématique à une condition d'équilibre, puis à une équation dynamique ; comparer rotule et train de pivots. |
| II. Chaîne d'information | Q12–Q18 | Exprimer un même vecteur dans plusieurs bases ; distinguer angles, dérivées d'angles et mesures gyrométriques. |
| III. Équilibrage | Q19–Q20 | Utiliser le barycentre et les symétries pour régler les axes dans le bon ordre. |
| IV. Performances | Q21–Q33 | Distinguer poursuite d'une consigne et rejet d'une perturbation ; calculer stabilité, précision et marges. |

**Gestion des 4 h sans calculatrice.** Un découpage possible est de consacrer environ 75 min à la première partie, 45 min à la deuxième, 25 min à la troisième et 80 min à la dernière, en gardant 15 min pour relire. Q1–Q3, Q8–Q10, Q19 et Q24–Q25 sont de bons points d'entrée. Si le développement de la matrice de Q13 bloque, sa dernière ligne suffit pour reprendre à Q14. De même, écrire correctement les trois équations de Q27 débloque presque toute la fin de l'épreuve.

Dans l'extraction fournie, les textes des exigences et les données massiques sont exploitables, mais pas tous les dessins de montage ni les courbes. Le guide donne les conventions de calcul, sans transformer une hypothèse de repérage en lecture de figure.

## Partie I — Analyse mécanique des stabilisateurs passif et actif

Dans l'étude passive, trois notions doivent rester distinctes : **une attitude admissible**, **un équilibre** et **un équilibre avec rappel**. La partie active reprend la mobilité de rotation, mais la réalise à l'aide d'axes motorisés.

**A — Stabilisateur de type passif : principe et réglage**

### Q1
> [!INDICATION]
> Une caméra verticale peut-elle encore tourner sans perdre sa verticalité ? Raisonner d'abord sur la direction de son axe vertical.

> [!INDICATION]
> Réduire tous les torseurs au centre commun de la liaison avant de les soustraire.

#### Solution

Si $\vec Z_0$ est aussi un vecteur lié au support, sa dérivée dans le référentiel du sol est $\vec\Omega(2/0)\times\vec Z_0=\vec 0$. Il ne reste donc qu'une composante possible de rotation absolue, suivant la verticale. En revanche, aucun dispositif n'empêche la poignée d'emporter le point $O$ en translation. Le torseur demandé en a) est

$$
\{\mathcal V(2/0)\}=
\left\{\begin{array}{l}
\omega_z(2/0)\vec Z_0\\
v_x(1/0)\vec X_0+v_y(1/0)\vec Y_0+v_z(1/0)\vec Z_0
\end{array}\right\}_O .
$$

En b), la composition des mouvements s'écrit $\{\mathcal V(2/0)\}=\{\mathcal V(2/1)\}+\{\mathcal V(1/0)\}$. Les vitesses linéaires en $O$ se retranchent exactement. Il vient

$$
\{\mathcal V(2/1)\}=
\left\{\begin{array}{l}
-\omega_x(1/0)\vec X_0-\omega_y(1/0)\vec Y_0+
[\omega_z(2/0)-\omega_z(1/0)]\vec Z_0\\
\vec 0
\end{array}\right\}_O .
$$

Une **rotule de centre $O$** permet au support de compenser deux rotations indésirables du porteur, tout en laissant libre la rotation relative autour de la verticale. Si le lacet de la caméra doit suivre celui du porteur, le terme entre crochets est nul. Le modèle instantané ne nécessite alors que **deux rotations d'inclinaison** : liaison sphérique à doigt ou deux pivots concourants de type Cardan convenablement disposés.

> [!PIEGE]
> Trouver une composante de rotation nulle à un instant ne prouve pas qu'une liaison la bloque. C'est la condition imposée à tous les mouvements admissibles qui permet de choisir le modèle.

### Q2
> [!INDICATION]
> Isoler le support et la caméra ensemble : les efforts de fixation de la caméra restent-ils dans le bilan extérieur ?

> [!INDICATION]
> Pour distinguer stabilité et simple équilibre, imaginer une petite inclinaison à partir de la verticale.

#### Solution

L'interaction caméra-support est intérieure à $E$. Restent **deux actions mécaniques** : celle de la Terre, de résultante $-m_cg\vec Z_0$ appliquée en $G_c$, et celle de la poignée, de résultante $\vec R$ en $O$. La rotule parfaite ne transmet pas de couple. Dans une modélisation à deux rotations, il n'y a pas non plus de couple de liaison suivant les directions d'inclinaison libres.

L'équilibre des forces impose $\vec R=m_cg\vec Z_0$. L'équilibre des moments autour de $O$ impose que la ligne d'action du poids contienne $O$ :

$$\overrightarrow{OG_c}\times(-m_cg\vec Z_0)=\vec 0.$$

Le réglage à l'aide des rainures horizontales doit donc **mettre $G_c$ à la verticale de $O$**. Il n'a pas encore réglé la stabilité. Avec la caméra au-dessus de la poignée, incliner un peu le support **abaisse** $G_c$. La pesanteur tend à poursuivre le basculement. L'équilibre est **instable**, même si le moment est rigoureusement nul dans la configuration représentée. Le contrepoids de 2.1 est nécessaire pour obtenir une position basse du centre de gravité de l'ensemble mobile.

### Q3
> [!INDICATION]
> Placer le barycentre de deux masses ponctuelles sur un axe orienté : les deux distances à $O$ ont-elles le même signe ?

#### Solution

Sur l'axe $\vec Z_2$, la caméra a pour cote $+L_c$ et le contrepoids pour cote $-L_{cp}$. Le support sans masse n'ajoute rien au numérateur ni au dénominateur de la formule du barycentre. Posons

$$
\begin{aligned}
M&=m_c+m_{cp},\\
D&=m_{cp}L_{cp}-m_cL_c .
\end{aligned}
$$

Le centre de gravité est donné par $\overrightarrow{OG}=-(D/M)\vec Z_2$. On veut que la verticale initiale corresponde à la position **la plus basse** de $G$, et non la plus haute. Il faut et il suffit que $D>0$, soit

$$\boxed{m_{cp}L_{cp}>m_cL_c.}$$

On peut le vérifier avec l'énergie potentielle $U=-gD\cos\varphi$ : sa dérivée seconde en zéro est $gD$. La condition concerne l'inclinaison ; la pesanteur ne sélectionne toujours pas un cap.

> [!METHODE]
> Pour un pendule composé, la différence des **moments de masse** détermine le sens du rappel. L'inertie, qui interviendra dans le mouvement, fait au contraire intervenir des distances au carré et des contributions toutes positives.

### Q4
> [!INDICATION]
> Prendre les moments en $O$ élimine la réaction de liaison. Mais $O$ est-il un point fixe du référentiel galiléen ?

> [!INDICATION]
> Pour chacune des masses, séparer l'accélération de $O$, l'accélération tangentielle relative et le terme dirigé suivant le rayon.

#### Solution

Choisissons une rotation directe autour de $\vec Y_0$, telle que $\vec Z_2=\sin\varphi\,\vec X_0+\cos\varphi\,\vec Z_0$. Pour les deux masses, écrivons $\overrightarrow{OG_i}=\ell_i\vec Z_2$ avec $\ell_c=L_c$ et $\ell_{cp}=-L_{cp}$. Les sommes utiles sont

$$
\begin{aligned}
\sum_i m_i\ell_i&=-D,\\
\sum_i m_i\ell_i^2&=J=m_cL_c^2+m_{cp}L_{cp}^2 .
\end{aligned}
$$

**Bilan extérieur.** Il comprend les poids de la caméra et du contrepoids, et l'action de la poignée en $O$. Cette dernière n'a pas de moment autour de l'axe étudié. Le moment des poids projeté sur $\vec Y_0$ vaut $\sum_i m_i g\ell_i\sin\varphi=-Dg\sin\varphi$.

**Théorème.** Dans le référentiel galiléen, le moment dynamique en $O$ est égal au moment des actions extérieures en $O$. Pour une masse, le moment dynamique est $\overrightarrow{OG_i}\times m_i\vec a(G_i/0)$ :

- l'accélération $a(t)\vec X_0$ de $O$ contribue pour $m_i\ell_i a(t)\cos\varphi$ en projection sur $\vec Y_0$ ;
- la rotation contribue pour $m_i\ell_i^2\ddot\varphi$ ;
- l'accélération normale relative est parallèle à $\overrightarrow{OG_i}$ : son moment en $O$ est nul.

Il en résulte $J\ddot\varphi-Da(t)\cos\varphi=-Dg\sin\varphi$. Sous la forme demandée :

$$
\begin{aligned}
Q_1&=m_cL_c^2+m_{cp}L_{cp}^2,\\
Q_2&=(m_{cp}L_{cp}-m_cL_c)g\sin\varphi,\\
Q_3&=(m_{cp}L_{cp}-m_cL_c)\cos\varphi .
\end{aligned}
$$

> [!PIEGE]
> Écrire directement « moment extérieur $=J\ddot\varphi$ » oublierait l'accélération du point de suspension. On perdrait alors précisément le terme qui rend la caméra sensible aux mouvements du porteur.

### Q5
> [!INDICATION]
> Tester la solution candidate $\varphi(t)=0$ dans l'équation, plutôt que de chercher à résoudre cette équation pour un mouvement quelconque du porteur.

#### Solution

Si $G=O$, le moment de masse $D$ est nul. C'est le **cas limite** du réglage de Q3 : il n'y a pas de stabilité par rappel. L'équation impose seulement $\ddot\varphi=0$. Avec vitesse angulaire initiale nulle, la caméra conserve son orientation malgré la translation accélérée.

Si $G$ est au-dessous de $O$, $D>0$. Tant que la caméra serait verticale, le membre de rappel serait nul, alors que le membre d'excitation serait $Da(t)$. Elle ne peut donc pas rester verticale si $a(t)\ne0$. A la verticale, $\ddot\varphi=Da(t)/J$ indique le sens du départ.

**Réponses : a) non, l'attitude n'est pas modifiée ; b) oui, elle l'est.** Une vitesse horizontale constante, à la différence d'une accélération, ne fournit pas cette excitation.

### Q6
> [!INDICATION]
> Linéariser autour de la verticale stable, puis lire le gain statique avant de tracer l'asymptote haute fréquence.

> [!INDICATION]
> Après lecture d'un gain en décibels, revenir au rapport d'amplitudes. La sortie obtenue en unités SI n'est pas encore en degrés.

#### Solution

Au premier ordre, $\sin\varphi\simeq\varphi$ et $\cos\varphi\simeq1$. Il vient $J\ddot\varphi+Dg\varphi=Da$. La condition $D>0$ permet de définir une pulsation propre réelle :

$$\boxed{\omega_0=\sqrt{\frac{g(m_{cp}L_{cp}-m_cL_c)}{m_cL_c^2+m_{cp}L_{cp}^2}}.}$$

Sous conditions initiales nulles, la fonction de transfert de l'accélération horizontale vers l'angle est

$$\boxed{\frac{\Phi(p)}{A(p)}=\frac{1/g}{1+p^2/\omega_0^2}.}$$

Le gain statique $1/g$ se retrouve sans transformée de Laplace : pour une accélération constante, le modèle linéarisé admet la position d'équilibre $\varphi=a/g$. Pour le tracé, mettre la pulsation en abscisse logarithmique et le gain SI en décibels en ordonnée :

| Domaine | Asymptote du gain | Construction |
|---|---|---|
| $\omega<\omega_0$ | $-20\,\mathrm{dB}$ | Horizontale jusqu'à $\omega_0$ |
| $\omega>\omega_0$ | $-20-40\log_{10}(\omega/\omega_0)$ en dB | Demi-droite issue du point précédent, passant par $-60\,\mathrm{dB}$ en $10\omega_0$ |

Les asymptotes se coupent ; le **diagramme réel** présente une résonance infinie en $\omega_0$, puisque le modèle n'a pas d'amortissement.

A la fréquence de travail, le rapport $\omega_a/\omega_0$ vaut 10. Le module est donc environ cent fois plus petit que le gain statique. On obtient

$$
\begin{aligned}
\Delta\varphi&\simeq \frac{a_0}{g}\left(\frac{\omega_0}{\omega_a}\right)^2,\\
&\simeq 5\times10^{-4}\ \mathrm{rad},\\
&\simeq 0{,}029^\circ .
\end{aligned}
$$

**L'amplitude forcée respecte la limite de $0{,}5^\circ$.** Le module exact hors résonance aurait donné un diviseur 99 au lieu de 100. Cette vérification est faite pour la pulsation imposée : le modèle non amorti ne permet pas de garantir la disparition d'une oscillation libre, ni le respect du seuil pour n'importe quelle impulsion.

### Q7
> [!INDICATION]
> Répondre à chaque ligne par un test différent : moment du poids à la verticale, sens de ce moment après un petit écart, puis moment lié à l'accélération de $O$.

#### Solution

Pour un système initialement vertical et au repos :

| Comportement du document-réponse | $G$ au-dessus de $O$ | $G$ au-dessous de $O$ | $G$ confondu avec $O$ |
|---|---|---|---|
| Attitude conservée en phase statique idéale ? | Oui | Oui | Oui |
| Équilibre stable avec rappel ? | Non | Oui | Indifférent |
| Attitude modifiée en translation accélérée ? | Oui | Oui | Non |

Dans la première ligne, même une masse **exactement** à l'aplomb au-dessus de l'appui a un moment de poids nul. La deuxième ligne précise ce que la première ne dit pas : au moindre écart, la position haute est déstabilisante. Si par « attitude assurée » on entend une verticale privilégiée et stabilisée, **seul $G$ sous $O$ l'assure**. A centre confondu, la position initiale est conservée, quelle qu'elle soit.

**B — Stabilisateur de type actif**

### Q8
> [!INDICATION]
> Pour chaque paire de solides voisins, donner une droite, pas seulement un nom de mouvement. Utiliser les définitions distinctes de $O$ et de $O'$ dans D6.

#### Solution

La base 1 porte le premier axe. La caméra est fixée sur 4 et ne constitue pas un quatrième axe commandé. On rencontre successivement :

| Liaison | Mouvement autorisé | Droite commune |
|---|---|---|
| Pivot 1–2 | Lacet, angle $\psi$ | Axe vertical de la base $(O,\vec Z_1)$ ; $\vec Z_2=\vec Z_1$ |
| Pivot 2–3 | Roulis, angle $\theta$ | $(O,\vec Y_2)$ ; $\vec Y_3=\vec Y_2$ et $O'$ appartient à cette droite |
| Pivot 3–4 | Tangage, angle $\varphi$ | $(O',\vec X_3)$ ; $\vec X_4=\vec X_3$ |

L'axe de tangage est bien la direction qui n'a pas à être centrée lors du réglage en $y_c,z_c$ de Q20. Dans la géométrie primaire de la nacelle, **les trois droites concourent**, car $O=O'$. Après les réglages de position, il est préférable de conserver les deux noms de points.

### Q9
> [!INDICATION]
> En perspective, commencer par les trois droites d'axes. Le symbole d'un pivot peut glisser sur sa propre droite sans changer la liaison modélisée.

#### Solution

Voici une représentation spatiale à angles nuls. La direction oblique est celle du troisième axe, et non une liaison dans le plan des deux autres.

```text
                            ↑ Z1 = Z2   lacet
                            │
                          [1:2]
                            ⋮
                            O········[2:3]····→ Y2 = Y3   roulis
                          ╱
                       [3:4]── (4) support, caméra bridée
                       ↙
                 X3 = X4   tangage
```

$[i:j]$ est le symbole textuel du pivot joignant les solides $i,j$. Les symboles sont déportés sur les droites pour ne pas se masquer en $O$. Pour reporter le schéma sur le document-réponse, relier le côté 2 du premier pivot au côté 2 du deuxième, puis le côté 3 du deuxième au côté 3 du dernier ; terminer par la caméra sur 4. C'est ainsi qu'on distingue la **chaîne série de corps** des **trois droites concourantes**. La perspective préimprimée n'étant pas lisible dans l'extraction, on peut restituer ces incidences mais pas vérifier l'orientation de la feuille.

### Q10
> [!INDICATION]
> Suivre l'axe du dernier pivot quand on fait tourner le pivot intermédiaire. Chercher quand deux commandes élémentaires produisent la même direction de rotation absolue.

#### Solution

Dans le plan normal à l'axe de roulis, l'axe de tangage a pour direction $\vec X_3=c_\theta\vec X_2-s_\theta\vec Z_2$. Pour $\theta=\pm90^\circ$, il est donc colinéaire à $\vec Z_2=\vec Z_1$, axe de lacet. Comme les axes sont concourants dans la géométrie étudiée, lacet et tangage sont alors portés par la même droite.

Les trois moteurs peuvent encore tourner, mais **l'espace des vitesses angulaires accessibles n'est plus que de dimension deux**. Il ne s'agit pas d'un moteur mécaniquement coincé. D5-a impose $\lvert\theta\rvert\le89^\circ$ : l'axe intermédiaire peut s'approcher de cette configuration, pas l'atteindre dans la plage prescrite.

**Pas de blocage de Cardan pour la liaison sphérique passive.** On pourrait choisir des coordonnées angulaires singulières pour décrire son orientation ; cela ne ferait pas disparaître une mobilité physique de la rotule.

### Q11
> [!INDICATION]
> L'hyperstaticité porte sur le modèle détaillé des paliers. Comparer le nombre d'inconnues transmises par tous les contacts au nombre qu'exige leur liaison équivalente.

#### Solution

Un mouvement relatif de pivot a un seul degré de liberté : cinq contraintes indépendantes suffisent entre les deux solides. Si plusieurs liaisons élémentaires directes réalisent cette même fonction en parallèle, leurs inconnues statiques s'ajoutent, mais le rang des contraintes reste cinq. Si $N_s$ est la somme des inconnues pour le tangage, **$h=N_s-5$**. Si $N'_s$ est la somme dans l'encadré en traits mixtes, **$h'=N'_s-5$**, aussi bien pour le lacet que pour le roulis.

Pour exploiter le dessin original, il faut traduire chaque symbole : trois inconnues de force pour une rotule, deux pour une linéaire annulaire, cinq inconnues pour un pivot. Par exemple, deux rotules de centres distincts réalisant un pivot donnent $3+3-5=1$ ; une rotule et une linéaire annulaire convenablement disposées donnent $3+2-5=0$. Ce sont **deux décomptes différents pour une même mobilité globale**. La figure 9 extraite ne permet pas de choisir le décompte effectif.

Pour la sphère-sphère passive, il n'y a qu'une liaison. Trois réactions indépendantes correspondent à trois translations interdites, donc **$h=0$**. L'absence d'hyperstaticité ne signifie pas absence d'efforts, mais absence d'efforts de montage dus à la redondance entre plusieurs guidages.

## Partie II — Analyse de la chaîne d'information de la caméra stabilisée

Deux opérations sont souvent confondues : une rotation **modifie la base**, un changement de composantes **décrit le même vecteur dans la nouvelle base**. Définir une fois le sens des matrices évite de changer à tort les signes des mesures.

**A — Orientation de la caméra par rapport à la base**

### Q12
> [!INDICATION]
> Dans chaque vue plane, identifier l'axe qui ne bouge pas. Écrire ensuite les deux axes tournés dans la base précédente en utilisant le sens direct.

#### Solution

Adoptons la convention $[v]_i=R_{ij}[v]_j$. La première colonne de $R_{ij}$ est donc le nouveau vecteur $\vec X_j$ vu dans l'ancienne base, et de même pour les deux autres colonnes. Notons $c_u=\cos u$, $s_u=\sin u$.

- Vue normale à $\vec Z_1=\vec Z_2$ : $\vec X_1$ tourne vers $\vec X_2$ de $\psi$ ; par exemple $\vec X_2=c_\psi\vec X_1+s_\psi\vec Y_1$.
- Vue normale à $\vec Y_2=\vec Y_3$ : $\vec Z_2$ tourne vers $\vec Z_3$ de $\theta$ ; $\vec Z_3=s_\theta\vec X_2+c_\theta\vec Z_2$.
- Vue normale à $\vec X_3=\vec X_4$ : $\vec Y_3$ tourne vers $\vec Y_4$ de $\varphi$ ; $\vec Y_4=c_\varphi\vec Y_3+s_\varphi\vec Z_3$.

Les trois matrices sont :

$$
R_{12}=\begin{pmatrix}
c_\psi&-s_\psi&0\\s_\psi&c_\psi&0\\0&0&1
\end{pmatrix}.
$$

$$
R_{23}=\begin{pmatrix}
c_\theta&0&s_\theta\\0&1&0\\-s_\theta&0&c_\theta
\end{pmatrix}.
$$

$$
R_{34}=\begin{pmatrix}
1&0&0\\0&c_\varphi&-s_\varphi\\0&s_\varphi&c_\varphi
\end{pmatrix}.
$$

> [!METHODE]
> Dans le plan normal à $\vec Y$, la paire directe est $(\vec Z,\vec X)$ et non $(\vec X,\vec Z)$. C'est un moyen de retrouver les signes de la rotation intermédiaire sans mémoriser la matrice.

### Q13
> [!INDICATION]
> Chaîner les passages en suivant les indices : partir d'une colonne de composantes dans 4 et arriver à une colonne de composantes dans 1.

#### Solution

Pour passer de 4 à 3 on applique $R_{34}$, puis $R_{23}$ et enfin $R_{12}$. La première opération est donc celle de la matrice écrite **à droite** du produit. Le résultat est

$$
R_{14}=\begin{pmatrix}
c_\psi c_\theta & c_\psi s_\theta s_\varphi-s_\psi c_\varphi & c_\psi s_\theta c_\varphi+s_\psi s_\varphi\\
s_\psi c_\theta & s_\psi s_\theta s_\varphi+c_\psi c_\varphi & s_\psi s_\theta c_\varphi-c_\psi s_\varphi\\
-s_\theta & c_\theta s_\varphi & c_\theta c_\varphi
\end{pmatrix}.
$$

Par exemple, la première colonne ne dépend pas de $\varphi$ : l'axe $\vec X_4$ est justement l'axe du dernier pivot. A angles nuls on retrouve l'identité. Ces deux vérifications portent sur des propriétés géométriques indépendantes du développement du produit. Dans la suite on note $R=R_{14}$ ; la matrice de passage inverse est **$R^{\mathsf T}$**, les deux bases étant orthonormées.

### Q14
> [!INDICATION]
> Le vecteur pesanteur est connu dans 1, pas dans 4. Quelle ligne ou colonne de la matrice faut-il pour ses trois projections ?

#### Solution

Notons $S$ la matrice **fixe de montage** qui écrit une mesure de la carte dans $\mathcal B_4$. En prenant directement $(X,Y,Z)=(\vec X_4,\vec Y_4,\vec Z_4)$, on a $S=I$. S'il y a permutation ou changement de sens sur la vue D2, la mesure réordonnée est $\tilde a=S(a_X,a_Y,a_Z)^{\mathsf T}$.

Les composantes terrestres sont $(0,0,G_Z)$ avec $G_Z=-g$. On multiplie leur colonne par $R^{\mathsf T}$ ; cela revient à prendre la dernière ligne de $R$. En repérage direct les trois équations s'écrivent

$$
\begin{aligned}
a_X&=-G_Z\sin\theta,\\
a_Y&=G_Z\cos\theta\sin\varphi,\\
a_Z&=G_Z\cos\theta\cos\varphi .
\end{aligned}
$$

Avec une carte montée autrement, les membres de gauche sont $\tilde a_x,\tilde a_y,\tilde a_z$. Le test à angles nuls donne bien une seule composante, égale à $-g$, sur la verticale orientée vers le haut.

La première équation donne l'angle de roulis dans la plage prescrite. Comme $\cos\theta>0$ dans cette plage, les deux autres donnent le sinus et le cosinus du tangage après division par $G_Z\cos\theta$. En revanche, **aucune équation ne contient $\psi$**. Les trois nombres ne constituent pas trois informations angulaires indépendantes : leur norme est déjà imposée égale à $g$.

### Q15
> [!INDICATION]
> Séparer le champ magnétique en une composante verticale et une composante horizontale. Projeter sur un axe qui reste horizontal après le mouvement de lacet.

#### Solution

L'accéléromètre fournit la verticale, mais ne fournit aucune direction particulière dans le plan horizontal. Or le champ $\vec M=M\cos\gamma\,\vec X_1-M\sin\gamma\,\vec Z_1$ contient une composante nord horizontale, non nulle à Paris.

Une projection permet même d'isoler le cap sans redévelopper la matrice. L'axe $\vec Y_2$ reste horizontal ; vu depuis 1, son produit scalaire avec $\vec X_1$ vaut $-\sin\psi$. Vu depuis 4, cet axe est $\vec Y_3=c_\varphi\vec Y_4-s_\varphi\vec Z_4$. Écrivons la même mesure $\vec M\cdot\vec Y_2$ des deux manières, avec $\tilde m=S(m_X,m_Y,m_Z)^{\mathsf T}$ :

$$\boxed{c_\varphi\tilde m_y-s_\varphi\tilde m_z=-M\cos\gamma\sin\psi.}$$

$\varphi$ est connu par la pesanteur, $M$ est aussi la norme du champ mesuré et $\cos64^\circ\ne0$. On obtient $\sin\psi$, qui détermine $\psi$ sur $[-90^\circ,90^\circ]$. Plus généralement, connaître les images de **deux vecteurs non colinéaires** fixe aussi celle de leur produit vectoriel, donc toute l'orientation du solide.

**B — Mesure des vitesses angulaires de rotation**

### Q16
> [!INDICATION]
> Distinguer les axes gravés sur la carte des axes des trois pivots. Faire la correspondance d'abord à angles nuls, en reportant le repère du bord $AB$.

#### Solution

A $\psi=\theta=\varphi=0$, les trois bases mobiles coïncident avec celle de la base. La direction verticale est celle du lacet ; les deux directions horizontales sont celles du pivot intermédiaire et du pivot terminal. Dans l'identification directe des axes de mesure et de ceux du support, le tableau est

| Voie | Direction à l'origine | Nom de l'axe |
|---|---|---|
| $X$ | $\vec X_4=\vec X_3$ | Tangage |
| $Y$ | $\vec Y_4=\vec Y_2$ | Roulis |
| $Z$ | $\vec Z_4=\vec Z_1$ | Lacet |

Pour lire la correspondance **physique** si $S\ne I$, il faut orienter la face de la carte vers le haut, identifier sur cette face la direction parallèle au bord $AB$, puis regarder à quel pivot le même bord est parallèle sur le support. L'autre direction dans le plan se déduit par perpendicularité. Par exemple, si la voie $Y$ est celle que le montage met suivant $\vec X_4$, c'est elle qui porte le tangage, non la voie $X$. Le dessin du boîtier n'est pas lisible ici ; les **directions mécaniques** du tableau ne dépendent pas de ce détail de montage.

### Q17
> [!INDICATION]
> La carte est fixée après le dernier pivot. Chercher une droite qui appartient simultanément au solide portant la carte et au solide précédent.

#### Solution

La carte est solidaire de 4 ; le dernier mouvement élémentaire de 4 par rapport à 3 tourne précisément autour de $\vec X_3=\vec X_4$. Ainsi, **la voie du gyromètre portée par $\vec X_4$ reste colinéaire à l'axe de tangage**. C'est $X$ pour $S=I$, ou, sans hypothèse de lettrage, la voie « tangage » déterminée au zéro en Q16.

Les deux autres directions de la carte tournent autour de cet axe quand on change le tangage. Une voie qui mesurait uniquement le roulis au zéro peut donc aussi mesurer une contribution du lacet dans une position inclinée.

### Q18
> [!INDICATION]
> Écrire la vitesse angulaire totale comme somme de trois vecteurs portés par trois axes articulaires différents.

> [!INDICATION]
> Dans la vue plane demandée, on a changé la position de tangage. Cela ne veut pas dire que les vitesses instantanées des deux autres articulations doivent être imposées nulles.

#### Solution

La composition des vitesses de rotation donne

$$
\vec\Omega(4/1)=\dot\psi\,\vec Z_1+\dot\theta\,\vec Y_2+\dot\varphi\,\vec X_3 .
$$

Dans la position étudiée, le roulis est nul. On regarde le plan perpendiculaire à $\vec X_4$, avec $\vec Y_4,\vec Z_4$ comme directions du capteur après prise en compte du montage. Le roulis $\vec Y_3$ est à l'angle $-\varphi$ de $\vec Y_4$, et le lacet $\vec Z_3=\vec Z_1$ à l'angle $-\varphi$ de $\vec Z_4$. Plus précisément,

$$
\begin{aligned}
\vec Y_2&=c_\varphi\vec Y_4-s_\varphi\vec Z_4,\\
\vec Z_1&=s_\varphi\vec Y_4+c_\varphi\vec Z_4 .
\end{aligned}
$$

Les trois composantes de la mesure $\tilde\omega=S(\omega_x,\omega_y,\omega_z)^{\mathsf T}$ sont alors

$$
\begin{aligned}
\tilde\omega_x&=\dot\varphi,\\
\tilde\omega_y&=c_\varphi\dot\theta+s_\varphi\dot\psi,\\
\tilde\omega_z&=-s_\varphi\dot\theta+c_\varphi\dot\psi .
\end{aligned}
$$

En inversant la rotation plane, on obtient les grandeurs utiles aux asservissements :

$$
\begin{aligned}
\dot\psi&=s_\varphi\tilde\omega_y+c_\varphi\tilde\omega_z,\\
\dot\theta&=c_\varphi\tilde\omega_y-s_\varphi\tilde\omega_z,\\
\dot\varphi&=\tilde\omega_x .
\end{aligned}
$$

**Portée du calcul.** A roulis non nul, $\vec Z_1$ a une composante $-s_\theta$ suivant $\vec X_4$. La projection dans le plan précédent est réduite d'un facteur $c_\theta$. Il faut donc diviser l'expression de $\dot\psi$ par $c_\theta$ et écrire $\dot\varphi=\tilde\omega_x+s_\theta\dot\psi$. La difficulté à convertir les vitesses près de $\cos\theta=0$ est la traduction algébrique du blocage de Cardan.

## Partie III — Analyse des caractéristiques mécaniques de la nacelle de caméra

Le réglage se fait hors tension, en commençant du côté de la caméra. Chaque pivot doit être équilibré avec **tout ce qu'il entraîne**, pas seulement le solide situé immédiatement après lui.

### Q19
> [!INDICATION]
> Ne pas chercher seulement une position où le solide ne tourne pas. L'équilibrage doit supprimer le couple de pesanteur autour du pivot quelle que soit la position.

#### Solution

Le moment du poids autour de l'axe est le scalaire $(\overrightarrow{MG_s}\times m\vec g)\cdot\vec u$. Il est nul indépendamment de l'orientation de la pesanteur par rapport au solide si $\overrightarrow{MG_s}$ est colinéaire à $\vec u$. Réciproquement, s'il existe une distance non nulle entre $G_s$ et l'axe, on peut orienter le système de façon que le poids ait un bras de levier autour de cet axe. Ainsi,

$$\boxed{G_s\in(M,\vec u).}$$

Deux solutions pratiques :

1. **Déplacer une masse déjà présente**, par exemple faire coulisser la caméra dans deux rainures transversales à l'axe puis la brider.
2. **Corriger la répartition de matière**, par exemple ajouter un contrepoids du côté opposé au déport de $G_s$, ou retirer de la matière du côté trop chargé.

> [!PIEGE]
> Un essai avec l'axe exactement vertical ne démontre pas l'équilibrage : dans cette seule orientation du pivot, même un poids excentré a un moment nul autour de la verticale.

### Q20
> [!INDICATION]
> Pour le tangage, écrire le barycentre dans la base de 4 avec origine $O'$. Quelles composantes de ce barycentre doivent être nulles ? Laquelle est libre ?

> [!INDICATION]
> Après chaque réglage, remplacer les solides déjà équilibrés par leur masse totale en leur barycentre. Utiliser alors le plan de symétrie massique du solide suivant.

#### Solution

**Tangage.** L'axe 3–4 voit tourner le support 4 **avec** la caméra complète. Il faut donc calculer $G_{4c}$, non $G_c$ seul. Notons $(u_c,v_c,w_c)$ les projections du vecteur entre le point d'accroche $O_c$ et le centre de gravité de la caméra sur les axes de 4. Les deux vecteurs à pondérer sont

$$
\begin{aligned}
\overrightarrow{O'G_4}&=-a_4\vec X_4-c_4\vec Z_4,\\
\overrightarrow{O'G_c}&=(x_c+u_c)\vec X_4+(y_c+v_c)\vec Y_4+(z_c+w_c)\vec Z_4 .
\end{aligned}
$$

La somme de ces vecteurs affectés des masses respectives vaut $(m_c+m_4)\overrightarrow{O'G_{4c}}$. Pour un barycentre sur l'axe de tangage, deux équations suffisent :

$$
\begin{aligned}
m_c(y_c+v_c)&=0,\\
-m_4c_4+m_c(z_c+w_c)&=0 .
\end{aligned}
$$

Par conséquent $y_c=-v_c$ et $z_c=m_4c_4/m_c-w_c$. En prenant les axes de la caméra alignés et orientés comme ceux de 4, les composantes à utiliser sont $v_c=b_c$ et $w_c=c_c$. Avec les masses dans une même unité et les longueurs en millimètres :

$$
\begin{aligned}
y_c&=-20\ \mathrm{mm},\\
z_c&=\frac{350}{1000}\times4-48=-46{,}6\ \mathrm{mm}.
\end{aligned}
$$

Cela fait $-2{,}0\,\mathrm{cm}$ et $-4{,}66\,\mathrm{cm}$ si l'on remplit les cases du document-réponse libellées en centimètres. En cas de montage avec un repère caméra différent, il faut projeter $\overrightarrow{O_cG_c}$ avant d'effectuer cette substitution.

La composante **le long de l'axe** n'est pas annulée :

$$\boxed{\overrightarrow{O'G_{4c}}=\frac{m_c(x_c+u_c)-m_4a_4}{m_c+m_4}\vec X_4.}$$

Ici $u_c=a_c$ pour les axes alignés de même sens. Il ne faut pas attribuer une valeur à $x_c$ qui n'est pas donnée.

**Roulis.** Ajouter à la masse précédente celle de 3. Le vecteur obtenu pour $G_{4c}$ est porté par $\vec X_4=\vec X_3$. Or $G_3$ est déjà dans le plan $(O',\vec X_3,\vec Y_3)$. Il n'y a donc aucune composante en $Z_3$ à compenser. Un décalage suivant $X_3$ permet de mettre $G_{34c}$ sur $\vec Y_3$, sans défaire l'équilibrage du tangage.

**Lacet.** $G_{34c}$ réglé est sur l'axe de roulis ; $O$ et $O'$ appartiennent à cet axe. Le vecteur $\overrightarrow{OG_{34c}}$ est donc porté par $\vec Y_2$. Comme $G_2$ est dans le plan $(O,\vec Y_2,\vec Z_2)$, le nouveau barycentre n'a pas d'écart en $X_2$. Il reste à corriger sa position en $Y_2$.

| Ordre | Pivot à équilibrer | Masses participant au barycentre | Réglage $X_i$ | Réglage $Y_i$ | Réglage $Z_i$ |
|---|---|---|---|---|---|
| 1 | Tangage | 4 + caméra | — | P | P |
| 2 | Roulis | 3 + 4 + caméra | P | — | — |
| 3 | Lacet | 2 + 3 + 4 + caméra | — | P | — |

> [!METHODE]
> L'ordre intérieur puis extérieur permet de déplacer un sous-ensemble déjà équilibré comme un tout. Centrer d'abord le lacet puis déplacer la caméra sur son support risquerait d'annuler le travail fait sur le lacet.

## Partie IV — Déterminer les performances globales de la caméra stabilisée

En **pilotage**, l'entrée intéressante est la consigne. En **stabilisation**, c'est la perturbation. Le même dénominateur de boucle fermée apparaîtra dans les deux modes, mais les numérateurs seront différents : on ne peut pas lire le rejet de perturbation sur la seule FTBF de poursuite.

**A — Étude du mode pilotage**

### Q21
> [!INDICATION]
> Une rampe qui s'arrête au palier peut se construire par soustraction de deux rampes qui, séparément, ne s'arrêtent jamais.

> [!INDICATION]
> Le tracé demandé est une réponse à l'échelon. Pour retrouver le transfert correspondant, diviser la transformée de la sortie par celle de cet échelon.

#### Solution

Soit $e_0>0$ l'amplitude de l'échelon. Pour atteindre cette valeur à la pente $a$, le palier commence en $t_0=e_0/a$. Avec $U$ l'échelon unité, la consigne aménagée s'écrit

$$\alpha_a^*(t)=a\,tU(t)-a(t-t_0)U(t-t_0).$$

Sa transformée est $a(1-e^{-t_0p})/p^2$. L'entrée étant $e_0/p$, les trois traitements sont

$$
\begin{aligned}
A_1(p)&=1,\\
A_2(p)&=\frac{1-e^{-t_0p}}{t_0p},\\
A_3(p)&=\frac{1}{1+\tau p}.
\end{aligned}
$$

L'énoncé prend $a=1$. Le transfert $A_2$ produit la rampe de durée **choisie** ; pour imposer la même pente à toutes les amplitudes il faudrait adapter $t_0$, ou utiliser un limiteur de pente.

Pour $i=3$, le tracé à droite du bloc est l'exponentielle $\alpha_a^*(t)=e_0(1-e^{-t/\tau})$ après l'instant du saut :

```text
angle
 e0  ························  asymptote
                      _______
                  ___/
 0,63 e0 ······●
             _/
           _/
  0  ─────┴─────────────────→ t
          0    τ
```

La tangente en zéro, de pente $e_0/\tau$, coupe l'asymptote en $t=\tau$. Contrairement à la rampe raccordée au palier, cette consigne ne subit pas de rupture de pente à une date de fin.

**B — Étude du schéma bloc et du comportement de l'axe de tangage**

### Q22
> [!INDICATION]
> Partir de la sortie angle et remonter d'un bloc. La grandeur qui entre dans un intégrateur de position permet de reconnaître la grandeur mesurée par le gyromètre.

#### Solution

On trouve les correspondances suivantes :

| Code ou signal | Sens physique et expression |
|---|---|
| Mécanisme de tangage non codé en D4 | Après le gain $K_m$, transfert $A/(1+\tau_m p)$ vers la vitesse et $A/[p(1+\tau_m p)]$ vers la position. Depuis $\mathrm{Com}$, inclure aussi $K_m$. |
| $C_{\circ T}$ | Correcteur de l'écart de position, ici le gain $K_P$. |
| $g_1$ | Vitesse du moteur, égale à la vitesse du tangage puisqu'il n'y a pas de réducteur. |
| $K_{d\alpha T}$ | Gain $K_D$ qui multiplie la vitesse mesurée. |
| $K_{mT}$ | Gain moteur noté $K_m$ dans le modèle local. |

Le lien temporel est **$g_1(t)=\dot\varphi(t)$**. L'intégrateur produit la position ; la voie de vitesse n'en contient pas. Le retour de position $\mathrm{Mes}_\varphi$ est unitaire et se retranche de la consigne. En revanche, le signal $K_Dg_1$ **s'ajoute** au signal issu de $K_P$.

### Q23
> [!INDICATION]
> Fermer la petite boucle de vitesse avant d'étudier la grande boucle de position. Lire le signe sur le sommateur, pas dans le nom « retour dérivé ».

#### Solution

Notons $\varepsilon=\varphi_a^*-\varphi$. Le moteur et sa charge donnent $g_1=\mathrm{Com}/(1+\tau_m p)$ car $K_mA=1$. Le sommateur positif impose $\mathrm{Com}=K_P\varepsilon+K_Dg_1$. En regroupant les termes en vitesse, on trouve

$$(1-K_D+\tau_m p)g_1=K_P\varepsilon.$$

Pour la FTBO de position, la petite boucle reste fermée et l'on va de l'écart $\varepsilon$ au signal de mesure. L'intégrateur donne

$$\boxed{L(p)=\frac{K_P}{p(1-K_D+\tau_m p)}.}$$

La boucle extérieure est à retour unitaire **négatif** ; sa FTBF est $L/(1+L)$. Posons, pour réutiliser son polynôme caractéristique,

$$F(p)=\tau_m p^2+(1-K_D)p+K_P.$$

Alors

$$\boxed{\frac{\varphi}{\varphi_a^*}=\frac{K_P}{F(p)}.}$$

Le préfiltre est situé **avant** le comparateur. La sortie rapportée à $\varphi^*$ est donc $A_i(p)K_P/F(p)$, mais $A_i$ ne figure pas dans $L$.

> [!PIEGE]
> Remplacer $1-K_D$ par $1+K_D$ conduit à une conclusion opposée sur le rôle du réglage. Ici, augmenter un $K_D$ positif réduit l'amortissement du modèle.

### Q24
> [!INDICATION]
> Pour un polynôme de degré deux, appliquer le critère sur les coefficients puis examiner séparément la valeur frontière.

#### Solution

Avec $A_1=1$, on doit placer les racines de $F$ dans le demi-plan de partie réelle strictement négative. Pour un polynôme du second ordre à coefficient dominant positif, le critère de Hurwitz demande que les deux autres coefficients soient strictement positifs. Ici $\tau_m>0$ et $K_P>0$ ; reste

$$\boxed{1-K_D>0.}$$

La réponse à inscrire est **borne $K_{D,\max}=1$, avec $K_D$ strictement inférieur à cette borne**. Pour $K_D=1$, l'équation $\tau_m p^2+K_P=0$ donne deux oscillations non amorties, et non une stabilité stricte.

### Q25
> [!INDICATION]
> Identifier le second ordre à sa forme canonique. L'absence de pôles instables n'interdit pas le dépassement.

#### Solution

La normalisation de $F$ par $\tau_m$ donne $p^2+2\xi\omega_n p+\omega_n^2$. On lit

$$
\begin{aligned}
\omega_n&=\sqrt{K_P/\tau_m}=\sqrt{50}\ \mathrm{rad\,s^{-1}},\\
\xi&=\frac{1-K_D}{2\sqrt{K_P\tau_m}}=\frac{1}{4\sqrt2}.
\end{aligned}
$$

L'amortissement est positif mais nettement inférieur à 1. Les pôles sont $-5/4\pm j\,5\sqrt{31}/4$ en $\mathrm{s^{-1}}$. Pour cette FTBF de position, **second ordre sans zéro et sans préfiltre**, l'échelon produit une réponse oscillante autour de la valeur finale. Le premier dépassement relatif est $\exp(-\pi/\sqrt{31})$, de l'ordre de $57\,\%$. La stabilité obtenue en Q24 n'est donc pas suffisante pour 1.12.

### Q26
> [!INDICATION]
> Vérifier séparément la valeur finale, l'allure de l'arrivée et l'absence de dépassement. Un filtre lent n'efface pas les pôles complexes de la boucle interne.

> [!INDICATION]
> Si la courbe n'est pas disponible, on peut démontrer la monotonie en étudiant le signe de la vitesse après l'échelon de position.

#### Solution

La FTBF entre la consigne brute et l'angle devient

$$
T_3(p)=\frac{25}{(p+1/2)(p^2+2{,}5p+50)} .
$$

Son gain statique vaut 1. Après l'ordre de $10^\circ$ à $t=1\,\mathrm{s}$, la position visée est donc atteinte asymptotiquement, sans erreur permanente. Le pôle réel en $-1/2$ est plus lent que la paire de pôles de Q25 : la fin du déplacement suit une exponentielle de constante de temps $2\,\mathrm{s}$.

Pour vérifier que la caméra **ne dépasse jamais** la consigne, posons $u=t-1$, $e_0=10^\circ$ et $\beta=5\sqrt{31}/4$. La vitesse après un échelon est $e_0$ fois la réponse impulsionnelle de $T_3$. La décomposition utile est

$$
T_3(p)=\frac{25}{49}\left(\frac{1}{p+1/2}-\frac{p+2}{(p+5/4)^2+\beta^2}\right).
$$

Pour $u\ge0$ on en déduit

$$
\frac{\dot\varphi}{e_0}=\frac{25}{49}e^{-u/2}
\left[1-e^{-3u/4}\left(\cos\beta u+\frac{3}{4\beta}\sin\beta u\right)\right].
$$

L'expression trigonométrique est inférieure ou égale à $1+3u/4$, lui-même inférieur ou égal à $e^{3u/4}$. La vitesse est donc positive pour $u>0$ et tend vers zéro. Le départ n'a pas de temps mort, même si la pente à l'instant précis de l'ordre est nulle ; le modèle donne déjà environ $6{,}2^\circ$ de déplacement deux secondes après l'ordre. La fin est progressive, sans franchissement des $10^\circ$. **La réponse est compatible avec le départ rapide et l'arrivée lente sans dépassement de 1.12**, dont le texte ne fixe pas de temps de départ chiffré.

> [!METHODE]
> Le préfiltre améliore ici la **trajectoire de consigne**. La boucle interne reste sous-amortie : il ne faudrait pas attribuer la même amélioration au rejet d'une perturbation injectée après le filtre.

### Q27
> [!INDICATION]
> En stabilisation, travailler en écarts à l'orientation de consigne. La consigne est alors nulle, même si l'orientation physique mémorisée ne l'est pas.

> [!INDICATION]
> La perturbation s'ajoute à une vitesse, avant l'intégrateur. Écrire les signaux dans l'ordre proposé par l'énoncé.

#### Solution

Le signal $e_1$ est la vitesse **après** addition de la perturbation à la contribution moteur. Ainsi

$$e_1=P_e+\frac{\mathrm{Com}}{1+\tau_m p}.$$

L'intégrateur produit $\varphi=e_1/p$. La consigne d'écart étant nulle, l'erreur de position est $e_2=-e_1/p$. Enfin,

$$e_3=K_Pe_2+K_De_1=\mathrm{Com}.$$

Il vient $\mathrm{Com}=(K_D-K_P/p)e_1$. En remplaçant $e_1$ par sa première expression puis en isolant $\mathrm{Com}$, on obtient

$$
[p(1+\tau_m p)-K_Dp+K_P]\mathrm{Com}
=(K_Dp-K_P)(1+\tau_m p)P_e .
$$

Le crochet est bien $F(p)$, déjà obtenu en poursuite. Le transfert demandé porte sur la **commande**, et non sur l'angle :

$$\boxed{\mathrm{Stab}(p)=\frac{(K_Dp-K_P)(1+\tau_m p)}{\tau_m p^2+(1-K_D)p+K_P}.}$$

### Q28
> [!INDICATION]
> Le gain d'un transfert en zéro donne sa réponse finale à un échelon unité à condition que le régime final existe.

#### Solution

La boucle a été réglée avec $K_D<1$ et $K_P>0$ ; les pôles de $F$ sont stables. Pour $P_e=1/p$, on peut donc appliquer le théorème de la valeur finale :

$$
\lim_{t\to\infty}\mathrm{com}(t)
=\lim_{p\to0}p\,\mathrm{Stab}(p)\frac{1}{p}
=-1 .
$$

La perturbation fournit en permanence une contribution de vitesse $+1$. La commande se fixe à $-1$ ; le gain statique de la chaîne moteur étant 1, elle fournit exactement la vitesse opposée au sommateur. **La caméra cesse de tourner.** On ne peut pas encore en conclure qu'elle s'arrête à l'angle prescrit : c'est l'objet de Q30.

### Q29
> [!INDICATION]
> Pour mesurer la FTBO, neutraliser l'entrée perturbatrice ; pour mesurer le transfert de perturbation, refermer la boucle et neutraliser l'entrée de consigne.

#### Solution

**Boucle ouverte.** Ouvrir au comparateur de position ne revient pas à ouvrir aussi la boucle de vitesse. Avec $P_e=0$, le chemin de $e_2$ vers la position mesurée est exactement celui de Q23 :

$$\boxed{\frac{\mathrm{Mes}_\varphi}{e_2}=\frac{K_P}{p(1-K_D+\tau_m p)}.}$$

**Perturbation en boucle fermée.** A consigne nulle, $\mathrm{Com}=-K_P\varphi+K_Dp\varphi$. Réinjectons cette relation dans l'équation de vitesse $p\varphi=P_e+\mathrm{Com}/(1+\tau_m p)$. Il vient

$$[\tau_m p^2+(1-K_D)p+K_P]\varphi=(1+\tau_m p)P_e.$$

Par conséquent,

$$\boxed{\mathrm{Pert}(p)=\frac{1+\tau_m p}{F(p)}.}$$

Le facteur $1+\tau_m p$ au numérateur tient au point d'injection de $P_e$, **après** la dynamique moteur. Une perturbation ajoutée à la consigne n'aurait pas ce transfert.

### Q30
> [!INDICATION]
> En régime permanent la vitesse est nulle. Quelle erreur le correcteur proportionnel doit-il alors recevoir pour maintenir la commande trouvée en Q28 ?

#### Solution

Par la valeur finale, pour un échelon unitaire de perturbation :

$$\boxed{\varphi(\infty)=\lim_{p\to0}\mathrm{Pert}(p)=\frac{1}{K_P}.}$$

Le bilan statique donne le même résultat et l'explique. La vitesse étant nulle, le retour en $K_D$ ne contribue plus à la commande. Il faut que $K_Pe_2=-1$, donc que $e_2=-1/K_P$. Or l'erreur vaut consigne moins mesure : l'angle est décalé de **$+1/K_P$**. Pour une perturbation unitaire exprimée en $\mathrm{rad\,s^{-1}}$ et $K_P=10\,\mathrm{s^{-1}}$, cela représente $0{,}1\,\mathrm{rad}$.

> [!PIEGE]
> L'intégrateur de vitesse en position ne suffit pas à supprimer cette erreur de régulation. Pour juger de la précision, il faut préciser **l'entrée** considérée et **l'endroit** où elle agit dans la boucle.

### Q31
> [!INDICATION]
> Un gain proportionnel positif translate le diagramme de gain mais ne change pas le diagramme de phase. Rechercher le gain admissible à la pulsation où la phase atteint la limite.

> [!INDICATION]
> Vérifier le tableau en recalculant au moins un module à partir de l'expression placée en tête de ligne. Vérifier également le seuil demandé dans le corps de Q31 puis celui écrit dans D5-a.

#### Solution

Avec les valeurs numériques de $K_D$ et $\tau_m$,

$$L(j\omega)=K_P\,\frac{2}{j\omega(1+0{,}4j\omega)}.$$

La phase vaut $-90^\circ-\arctan(0{,}4\omega)$. Elle n'atteint $-180^\circ$ qu'à la limite de fréquence infinie, où le module tend vers zéro. La **marge de gain est infinie** : la condition de $5\,\mathrm{dB}$ n'impose pas de borne supplémentaire à $K_P$.

**Réponse à la consigne « en utilisant les données ci-dessous ».** Pour une marge d'au moins $20^\circ$, le croisement à $0\,\mathrm{dB}$ ne doit pas se produire à une phase inférieure à $-160^\circ$. Le tableau place cette phase vers $7\,\mathrm{rad\,s^{-1}}$ avec un gain avant réglage de $-3\,\mathrm{dB}$. On peut translater le gain vers le haut de $3\,\mathrm{dB}$ au plus. Cela donne

$$\boxed{K_{P,\max}^{\rm tableau}\simeq10^{3/20}\simeq1{,}4\ \mathrm{s^{-1}}.}$$

**Vérification du tableau.** Le gain réel avant multiplication par $K_P$ est

$$20\log_{10}\frac{2}{\sqrt{1+(0{,}4\omega)^2}}-20\log_{10}\omega .$$

La ligne numérique paraît avoir omis le dernier terme : par exemple, à $\omega=5$, le premier terme est proche de $-1\,\mathrm{dB}$ comme dans le tableau, **mais l'intégrateur apporte aussi $-14\,\mathrm{dB}$**. Cette différence change le résultat, pas seulement son dernier chiffre.

Pour imposer une marge $\mu$ au modèle, on résout $\arctan(0{,}4\omega_\mu)=90^\circ-\mu$. Le module, strictement décroissant en fréquence pour $K_P>0$, doit être au plus égal à 1 à cette pulsation. La borne exacte est donnée par

$$
\begin{aligned}
\omega_\mu&=\frac{\cot\mu}{0{,}4},\\
K_{P,\max}^{\rm modèle}&=\frac{\omega_\mu}{2}\sqrt{1+(0{,}4\omega_\mu)^2}.
\end{aligned}
$$

| Critère appliqué à la FTBO | Pulsation limite approximative | Gain maximal approximatif |
|---|---|---|
| $\mu=20^\circ$ (texte de Q31) | $6{,}87\,\mathrm{rad\,s^{-1}}$ | $10\,\mathrm{s^{-1}}$ |
| $\mu=40^\circ$ (exigence 1.14 en D5-a) | $2{,}98\,\mathrm{rad\,s^{-1}}$ | $2{,}32\,\mathrm{s^{-1}}$ |

Ainsi $1{,}4\,\mathrm{s^{-1}}$ est bien le **résultat de lecture demandé**, mais pas le maximum mathématique de la FTBO donnée. De plus, valider le seuil de $20^\circ$ ne valide pas à lui seul le seuil de $40^\circ$ du diagramme d'exigences.

### Q32
> [!INDICATION]
> Sur un tracé portant plusieurs signaux, identifier celui dont l'unité est le degré. Examiner le régime permanent et aussi les premières crêtes.

> [!INDICATION]
> Le résultat de Q28 renseigne le comportement aux fréquences très basses. Quelle précaution faut-il prendre avant de l'appliquer à une sinusoïde ?

#### Solution

L'exigence porte sur **l'angle non désiré de la caméra**, et non sur l'amplitude admissible de la commande. La vérification consiste à relever le maximum et le minimum de $\varphi$ autour de la position prescrite. Tous deux doivent rester dans la bande $\pm0{,}1^\circ$. Pour une sinusoïde centrée, cela correspond à une amplitude crête-à-crête au plus égale à $0{,}2^\circ$, à condition que le transitoire ne fasse pas sortir de la bande.

En régime forcé, pour $P_e(t)=P_0\sin(\omega t)$, l'amplitude prédite est

$$
\Phi_0=P_0\lvert\mathrm{Pert}(j\omega)\rvert
=P_0\frac{\sqrt{1+(\tau_m\omega)^2}}
{\sqrt{(K_P-\tau_m\omega^2)^2+[(1-K_D)\omega]^2}} .
$$

Si l'on utilise les radians, la limite à comparer à $\Phi_0$ est $\pi/1800\,\mathrm{rad}$. Sans les valeurs du tracé ou de l'entrée, il n'est pas possible de déclarer que le seuil est, ou non, franchi.

Pour la commande, Q28 donne $\mathrm{Stab}(0)=-1$. Si la perturbation varie assez lentement, la caméra passe par des régimes proches de la compensation statique : **un maximum positif de $P_e$ appelle une commande voisine d'un minimum négatif**. La dynamique du moteur et les écarts de position modifient cette amplitude et ce déphasage à fréquence non négligeable. Pour les calculer exactement, on utilise $\mathrm{Stab}(j\omega)$ ; on n'impose pas $\mathrm{com}(t)=-P_e(t)$ à tout instant.

### Q33
> [!INDICATION]
> Une oscillation résiduelle permanente à la fréquence de la perturbation et une oscillation qui disparaît pendant le transitoire ne renseignent pas sur le même aspect du réglage.

#### Solution

La comparaison doit se faire pour **une même perturbation** et après vérification des échelles des deux tracés. Relever l'excursion angulaire maximale, l'amplitude forcée après établissement et la décroissance des oscillations transitoires. L'amélioration fonctionnelle recherchée est d'abord de diminuer le mouvement visible sur l'image, donc l'excursion de $\varphi$ par rapport à la bande de 1.13. Une commande moteur plus grande n'est pas en soi une dégradation de cette exigence.

On peut rattacher les observations possibles aux réglages :

- **Moindre amplitude à très basse fréquence.** On a $\Phi_0/P_0\simeq1/K_P$ ; une augmentation de $K_P$ explique un meilleur rejet dans ce domaine.
- **Oscillations libres plus amorties.** A $K_P$ fixé, diminuer $K_D$ accroît le coefficient de $p$ dans $F$. Le sens de cette modification tient au signe positif du sommateur de vitesse.
- **Identification si le transitoire est mesurable.** Déterminer la pulsation propre $\omega_n$ et l'amortissement $\xi$ permet de remonter à $K_P=\tau_m\omega_n^2$, puis à $K_D=1-2\xi\tau_m\omega_n$. Une seule baisse d'amplitude à fréquence non précisée ne suffit pas à identifier ces deux paramètres.

Le préfiltre de consigne n'est pas une explication de l'amélioration en stabilisation à consigne constante. **Les tracés manquants empêchent de trancher entre les réglages possibles et d'annoncer une amélioration mesurée.**

## Bilan

- **Mécanique :** pour la poignée, séparer moment de masse, inertie et moment des actions extérieures. $D$ fixe le rappel **et** le couplage à l'accélération ; $J$ fixe la réponse angulaire à un moment donné. En prenant les moments en un point mobile, conserver l'accélération de ce point.
- **Cinématique et mesure :** donner le sens d'une matrice avant de la multiplier. Un vecteur vertical ne peut renseigner sur le cap. Les composantes du gyromètre sont celles d'un unique vecteur rotation ; les vitesses articulaires en sont les coefficients suivant des axes qui ne restent pas tous orthogonaux.
- **Équilibrage :** mettre le centre de gravité sur une **droite**, non nécessairement sur un point. Passer au barycentre de l'ensemble supérieur seulement après avoir équilibré l'ensemble intérieur.
- **Automatique :** distinguer retour de vitesse positif, retour de position négatif et préfiltre hors boucle. Refaire le bilan statique est un moyen rapide de contrôler les valeurs finales. Enfin, un tableau numérique et une formule ne constituent pas deux validations indépendantes s'ils ne décrivent pas le même module.
