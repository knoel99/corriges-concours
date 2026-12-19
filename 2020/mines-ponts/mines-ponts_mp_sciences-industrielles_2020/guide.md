# Mines-Ponts MP — Sciences industrielles 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c3b2129ec5364fe8afcde49a7186733a6af8a44f#diff-0322ec77d7fd2fc11061c1c5b81eff98aa1ec3c0ad1a475c971cb9e6088e0931) |

## Présentation du sujet

Épreuve de Sciences industrielles du concours Mines-Ponts, filière MP, session 2020 : **durée 3 h**, calculatrice et tout dispositif électronique interdits ; énoncé de 16 pages + 3 pages d'annexes, travail reporté sur un **document-réponse de 12 pages** (figures R1 à R4 à compléter). Le sujet porte sur le **manipulateur cartésien FESTO EXCM-30** muni d'un troisième axe Z portant une visseuse, à intégrer dans un poste de vissage automatisé.

**Découpage et notions mobilisées** — 30 questions en trois parties :

- **Partie II — Logique de commande (Q1–Q8)** : diagramme d'états SysML, chronogramme, exigences de sécurité ; modèles géométriques direct et inverse d'une transmission à **courroie unique** (contraintes entre brins, longueur $R_P\,\Delta\theta$ transférée par une poulie motrice) ; algorithme de retour en position initiale.
- **Partie III — Commande des axes (Q9–Q25)** : modélisation discrète de la courroie par **ressorts** (série/parallèle, raideur équivalente) ; fonction de transfert mécanique du 3e ordre et **approximation par pôle dominant** ; asservissements en cascade : boucle **tachymétrique** (erreur statique, correcteur PI) et boucle de **position** (codeur incrémental, adaptateur, correcteur P, diagramme de Bode, marges de gain/phase, dépassement).
- **Partie IV — Compatibilité de l'axe Z (Q26–Q30)** : matrice d'inertie d'un solide de révolution, **moment dynamique**, théorème du moment dynamique sur {porte-outil, coulisseau, visseuse}, torseur d'encastrement, **facteur de charge** des guidages.

**Difficulté et gestion du temps** : 30 questions en 3 h, soit environ 6 minutes par question en moyenne — avancer sans s'arrêter, les questions de calcul direct (Q4, Q5, Q9, Q15–Q17, Q22, Q29, Q30) rapportent vite. Les questions « image » (chronogramme R1, trajectoires R2, courbes R3, Bode R4) se préparent au brouillon en appliquant la méthode donnée ici. **Questions abordables à ne pas manquer** : Q2–Q6 (algèbre simple), Q9 (série/parallèle), Q14 (limite), Q15–Q17 (codeur, un pas), Q26–Q28 (formules de cours).

**Limite de la source** : l'énoncé disponible (16 pages) ne contient ni les annexes 1 à 3 ni le document-réponses (figures R1 à R4). Les figures de l'énoncé (5, 6, 8, 11, 12, 14, 16 et 19) sont exploitées. Pour Q1, Q2, Q7, Q8, Q20, Q21, Q23 et Q24, qui s'appuient sur l'annexe 1 ou sur R1 à R4, la méthode et les résultats littéraux sont donnés et la limite est signalée dans la question.

## Partie II — Établissement de la logique de commande

Cette partie fait le lien entre le cahier des charges de sécurité (tableau 2) et la logique de commande : un **diagramme d'états** (Q1), puis les **modèles géométriques** de la transmission à courroie (Q2–Q6), puis l'**algorithme de retour en position initiale** (Q7–Q8). **Rappel de cours** : un diagramme d'états se lit état par état ; une transition est franchie au front de son événement (`↑dep`, `↑ret_pi`…) si sa condition de garde, entre crochets, est vraie ; pour une transmission à courroie inextensible sans glissement, la longueur totale des brins est conservée, ce qui fournit des contraintes entre leurs variations de longueur.

### Q1
> [!INDICATION]
> Quels sont les états du diagramme (figure 5) et quels événements/fonctions conditionnent chaque transition (tableau 3) ?

> [!INDICATION]
> Quelle est la durée de Prog_RET_PI, et quelles exigences du tableau 2 (Id.1221, Id.1222) ce scénario illustre-t-il ?

#### Solution
Le chronogramme se complète en appliquant, à chaque front des variables d'entrée, les transitions du diagramme d'états (figure 5) :

| État courant | Événement [condition de garde] | État suivant |
|---|---|---|
| Attente | ↑manu | Mode manuel |
| Mode manuel | ↑auto | Attente |
| Attente | ↑ret_pi [`pos_init` fausse] | Retour en PI |
| Retour en PI | ↑pos_init | Attente |
| Attente | ↑dep [`auto` et `pos_init`] | Mode automatique |
| Mode automatique | ↑pos_init [`auto` et `stop`] | Attente |
| Attente | ↑arrêt machine | état final |

Un front qui n'étiquette aucune transition issue de l'état courant, ou dont la condition de garde est fausse, ne change pas l'état. Trois conséquences pour le tracé :

- un appui sur `dep` alors que `pos_init` est fausse laisse le manipulateur en **Attente** ;
- un appui sur `ret_pi` n'est pris en compte que depuis l'état **Attente** ; le manipulateur reste alors en **Retour en PI** pendant les **3 s** d'exécution de `Prog_RET_PI`, puis revient en **Attente** au front montant de `pos_init` ;
- le **Mode automatique** ne se quitte qu'au front montant de `pos_init` (fin d'un cycle), si un arrêt a été demandé (`stop` mémorisée).

Exemple de séquence : Attente → (↑manu) → Mode manuel → (↑auto) → Attente → (↑dep, sans effet car `pos_init` est fausse) → Attente → (↑ret_pi) → Retour en PI pendant 3 s → (↑pos_init) → Attente → (↑dep) → Mode automatique → (↑pos_init avec `stop`) → Attente.

**Conclusion** : l'exigence 1.2.2.1 (Id.1221 du tableau 2) est respectée. La seule transition vers le Mode automatique part de l'état Attente et porte la garde [`auto` et `pos_init`] : l'appui sur `dep` est inopérant tant que le manipulateur n'est pas en position initiale, et il faut d'abord un retour en position initiale (`ret_pi`). L'exigence Id.1222 l'est aussi : `ret_pi` n'agit que depuis l'état Attente, où le manipulateur est immobile.

*Limite* : la figure R1 (chronogrammes des variables d'entrée) ne figure pas dans la source disponible ; les instants des changements d'état se placent sur R1 avec les règles ci-dessus.

> [!METHODE]
> Pour un chronogramme d'états : placer les états en fonction du temps et ne faire changer d'état qu'aux instants d'événements (boutons) en vérifiant la condition de garde ; la conclusion porte sur l'exigence du cahier des charges que le scénario illustre.

> [!PIEGE]
> Un front de `ret_pi` en Mode automatique ou en Mode manuel n'a aucun effet : aucune transition étiquetée `ret_pi` ne part de ces états.

### Q2
> [!INDICATION]
> Quand une poulie de rayon $R_P$ tourne de $\Delta\theta_1$, quelle longueur de courroie fait-elle passer d'un côté à l'autre (hypothèse de non-glissement) ?

> [!INDICATION]
> La portion de courroie comprise entre A et D est formée de quels brins ? Quand P2 est arrêtée, quelle portion de la courroie garde une longueur constante ?

#### Solution
La courroie est inextensible et ne glisse pas sur les poulies : une rotation $\Delta\theta$ d'une poulie motrice fait passer une longueur $R_P\,\Delta\theta$ de courroie d'un côté à l'autre de cette poulie.

Poulie P2 arrêtée, la rotation $\Delta\theta_1 > 0$ de P1 amène une longueur $R_P\,\Delta\theta_1$ de courroie sur la portion comprise entre A et D. Cette portion est formée des brins $\ell_{y1}$ et $\ell_{x1}$ (et d'un enroulement de longueur constante), donc :

$$\boxed{\Delta\ell_{x1} + \Delta\ell_{y1} = R_P\,\Delta\theta_1}$$

En inversant les rôles (P1 arrêtée), la rotation $\Delta\theta_2 > 0$ de P2 retire une longueur $R_P\,\Delta\theta_2$ à la portion comprise entre P2 et l'extrémité L, formée des brins $\ell_{x2}$ et $\ell_{y2}$ :

$$\boxed{\Delta\ell_{x2} + \Delta\ell_{y2} = -R_P\,\Delta\theta_2}$$

*Limite* : le sens de chaque variation (allongement pour P1, raccourcissement pour P2) se lit sur l'annexe 1, absente de la source disponible. Les signes retenus sont ceux qu'impose l'algorigramme de la figure 6, en prenant les coordonnées $x$ et $y$ du chariot croissantes avec $\ell_{x2}$ et $\ell_{y2}$ ; ils sont vérifiés en Q7. Les deux relations sont dans tous les cas de signes opposés : sinon, la commande M1+ et M2+ déplacerait le chariot selon $\vec x$, alors que l'algorigramme l'emploie pour un déplacement selon $\vec y$.

> [!PIEGE]
> Ne pas oublier l'hypothèse de non-glissement poulie/courroie : c'est elle qui donne la longueur $R_P\,\Delta\theta$ transférée par la poulie.

### Q3
> [!INDICATION]
> Quelles sont les quatre contraintes données entre longueurs de brins ($L_x$, $L_y$ constantes) ? Les écrire entre deux positions du chariot.

#### Solution
Les longueurs $L_x$ et $L_y$ sont constantes. Les quatre contraintes géométriques de l'énoncé donnent donc, en variations :

$$\Delta\ell_{x1} + \Delta\ell_{x3} = 0$$

$$\Delta\ell_{y1} + \Delta\ell_{y2} = 0$$

$$\Delta\ell_{x1} = \Delta\ell_{x2}$$

$$\Delta\ell_{x3} = \Delta\ell_{x4}$$

### Q4
> [!INDICATION]
> Remplacer, dans les relations de Q2, $\Delta\ell_{x1}$ et $\Delta\ell_{y1}$ à l'aide des contraintes de Q3 : on obtient un système de deux équations aux deux inconnues $\Delta\ell_{x2}$ et $\Delta\ell_{y2}$.

> [!INDICATION]
> Résoudre par demi-somme et demi-différence.

#### Solution
On reporte $\Delta\ell_{x1} = \Delta\ell_{x2}$ et $\Delta\ell_{y1} = -\Delta\ell_{y2}$ (Q3) dans les relations de Q2 :

$$\Delta\ell_{x2} - \Delta\ell_{y2} = R_P\,\Delta\theta_1$$

$$\Delta\ell_{x2} + \Delta\ell_{y2} = -R_P\,\Delta\theta_2$$

Par demi-somme et demi-différence :

$$\boxed{\Delta\ell_{x2} = \frac{R_P}{2}\,(\Delta\theta_1 - \Delta\theta_2)}$$

$$\boxed{\Delta\ell_{y2} = -\frac{R_P}{2}\,(\Delta\theta_1 + \Delta\theta_2)}$$

> [!METHODE]
> Transmission à courroie unique (structure en H) : chaque coordonnée du chariot dépend des **deux** rotations, l'une de leur différence, l'autre de leur somme. Un seul moteur en rotation produit un déplacement à 45°.

### Q5
> [!INDICATION]
> Inverser le système de Q4 pour exprimer $\Delta\theta_1$ et $\Delta\theta_2$ en fonction de $\Delta\ell_{x2}$ et $\Delta\ell_{y2}$ : les deux équations écrites avant la résolution suffisent.

#### Solution
Les deux équations intermédiaires de Q4 donnent directement les consignes articulaires :

$$\boxed{\Delta\theta_1 = \frac{\Delta\ell_{x2} - \Delta\ell_{y2}}{R_P}}$$

$$\boxed{\Delta\theta_2 = -\frac{\Delta\ell_{x2} + \Delta\ell_{y2}}{R_P}}$$

### Q6
> [!INDICATION]
> Cas particulier $\Delta\ell_{y2} = 0$ : quels signes prennent $\Delta\theta_1$ et $\Delta\theta_2$ ? Quels moteurs tournent, dans quel sens relatif ?

#### Solution
Pour $\Delta\ell_{x2} > 0$ et $\Delta\ell_{y2} = 0$, les relations de Q5 donnent :

$$\Delta\theta_1 = \frac{\Delta\ell_{x2}}{R_P} > 0$$

$$\Delta\theta_2 = -\frac{\Delta\ell_{x2}}{R_P} < 0$$

**Les deux moteurs doivent tourner, du même angle et en sens opposés : M1 dans le sens positif, M2 dans le sens négatif.** Un seul moteur en rotation donnerait $\Delta\ell_{y2} \neq 0$, donc un déplacement en diagonale.

> [!PIEGE]
> Le sens de rotation se déduit du modèle inverse, pas de l'intuition : deux rotations de même sens déplacent ici le chariot le long de la traverse (selon $\vec y$), et non la traverse.

### Q7
> [!INDICATION]
> Pendant le retour en PI, chaque moteur est bloqué ou tourne à $\pm v$ (même $|v|$ pour les deux). Quelles directions de vitesse du chariot cela donne-t-il, d'après Q4 ?

> [!INDICATION]
> Lire l'algorigramme (figure 6) : quelles commandes selon les fins de course fc_x0, fc_y0 ? Où est la position initiale ?

#### Solution
D'après Q4, les trois commandes de l'algorigramme (figure 6), à vitesses de même valeur absolue, produisent les déplacements suivants :

| Commande | $\Delta\theta_1$ | $\Delta\theta_2$ | $\Delta\ell_{x2}$ | $\Delta\ell_{y2}$ | Déplacement du chariot |
|---|---|---|---|---|---|
| M2+ seul | nul | positif | négatif | négatif, égal à $\Delta\ell_{x2}$ | diagonale à 45° vers $x_{mini}$ et $y_{mini}$ |
| M1+ et M2+ | positif | positif | nul | négatif | selon $-\vec y$, traverse immobile |
| M1− et M2+ | négatif | positif | négatif | nul | selon $-\vec x$, chariot immobile sur la traverse |

Ce sont bien les déplacements qu'attend l'algorigramme : M1+ et M2+ sont commandés quand fc_x0 est atteinte, jusqu'à fc_y0 ; M1− et M2+ quand fc_y0 est atteinte, jusqu'à fc_x0.

Depuis la position de la figure R2 (aucune fin de course atteinte), le programme commande d'abord M2+ seul. La trajectoire à tracer est une **ligne brisée** : un **segment à 45°** dirigé vers le coin $(x_{mini}\,;\,y_{mini})$, jusqu'à la première fin de course rencontrée, puis un **segment le long de ce bord** jusqu'à la position initiale :

- si le chariot est plus près du bord $x_{mini}$ que du bord $y_{mini}$, il atteint d'abord fc_x0, puis se déplace selon $-\vec y$ (M1+ et M2+) jusqu'à fc_y0 ;
- sinon, il atteint d'abord fc_y0, puis se déplace selon $-\vec x$ (M1− et M2+) jusqu'à fc_x0.

*Limite* : la figure R2 ne figure pas dans la source disponible ; le cas à retenir dépend de la position de départ qui y est dessinée (comparer ses distances aux deux bords).

### Q8
> [!INDICATION]
> Lister toutes les combinaisons possibles des deux moteurs (chacun bloqué, ou en rotation dans un sens ou dans l'autre) et la direction résultante (utiliser Q4).

> [!INDICATION]
> Suivre chaque branche de l'algorigramme : quelles positions de départ conduisent à chacune ?

#### Solution
Avec chaque moteur bloqué ou en rotation à vitesse de même valeur absolue, Q4 donne huit directions possibles :

| Commande moteurs | $(\Delta\theta_1,\Delta\theta_2)$ | Direction du chariot |
|---|---|---|
| M1+ et M2+ | $(+,+)$ | $-y$ |
| M1− et M2− | $(-,-)$ | $+y$ |
| M1− et M2+ | $(-,+)$ | $-x$ |
| M1+ et M2− | $(+,-)$ | $+x$ |
| M1+ seul | $(+,0)$ | $(+x,-y)$ |
| M1− seul | $(-,0)$ | $(-x,+y)$ |
| M2+ seul | $(0,+)$ | $(-x,-y)$ |
| M2− seul | $(0,-)$ | $(+x,+y)$ |

L'algorigramme n'en emploie que trois : M2+ seul, M1+ et M2+, M1− et M2+. La droite à 45° issue du coin $(x_{mini}\,;\,y_{mini})$ partage l'espace de travail en deux zones, et l'algorigramme traite aussi les départs situés sur les bords. Les autres trajectoires possibles à ajouter sur R2 sont donc :

- depuis l'autre zone : la ligne brisée symétrique (segment à 45°, puis segment le long de l'autre bord) ;
- depuis un point de la droite à 45° issue du coin : un seul segment à 45°, qui aboutit directement à la position initiale ;
- depuis le bord $x_{mini}$ (fc_x0 vraie au départ) : un seul segment selon $-\vec y$ (M1+ et M2+) ;
- depuis le bord $y_{mini}$ (fc_y0 vraie au départ) : un seul segment selon $-\vec x$ (M1− et M2+) ;
- depuis la position initiale (fc_x0 et fc_y0 vraies) : aucun déplacement, le programme se termine aussitôt.

Tous les déplacements se font à vitesse lente (`v_mini`).

> [!PIEGE]
> Le segment à 45° s'arrête à la **première** fin de course atteinte, pas au coin : il faut ensuite longer le bord. Ne pas oublier non plus les départs situés sur un bord, que l'algorigramme traite sans segment à 45°.

## Partie III — Commande des axes du manipulateur

Cette partie enchaîne la **modélisation mécanique** (courroie élastique modélisée par ressorts, Q9–Q14) et l'**asservissement** (boucles tachymétrique et de position, Q15–Q25). **Rappel de cours** : ressorts en série (même force, allongements qui s'ajoutent : $1/k = \sum 1/k_i$) et en parallèle (même déplacement, forces qui s'ajoutent : $k = \sum k_i$) ; torseur cinématique, roulement sans glissement ($X_c = R_P\Theta$) ; transformée de Laplace, FTBO/FTBF ($H_{BF} = H_{BO}/(1+H_{BO})$) ; erreur statique d'un système de classe 0 ($\varepsilon = 1/(1+H_{BO}(0))$ pour un échelon unitaire) ; correcteur PI (classe 1 → erreur nulle) ; codeur incrémental en quadrature (4 fronts par période) ; diagramme de Bode (asymptotes −20 dB/déc par pôle/intégrateur), marges de gain et de phase, critère du revers, forme canonique du 2nd ordre ($\omega_0$, $z$, dépassement nul si $z \geq 1$).

### Q9
> [!INDICATION]
> Cas 2 : le point intermédiaire A est-il soumis à quelle force de chaque côté ? Les déplacements de $k_1$ et $k_2$ s'ajoutent-ils ?

> [!INDICATION]
> Cas 3 : les deux ressorts ont-ils le même déplacement ? Leurs forces s'ajoutent-elles ?

#### Solution
Dans chaque cas, on applique le théorème de la résultante dynamique en projection sur $\vec x$, et on compare à l'équation du cas 1 :

$$m\,\ddot x = F - k\,x$$

**Cas 2 (ressorts en série)** : le point A est de masse nulle, donc la somme des efforts qu'il reçoit est nulle :

$$k_2\,(x - x_1) - k_1\,x_1 = 0$$

Les deux ressorts transmettent ainsi le même effort $T = k_1 x_1 = k_2 (x - x_1)$, et leurs allongements s'ajoutent :

$$x = \frac{T}{k_1} + \frac{T}{k_2}$$

La masse $m$ vérifie $m\,\ddot x = F - T$. Le déplacement $x(t)$ est celui du cas 1, pour le même effort $F$ et les mêmes conditions initiales, si $T = k\,x$, soit :

$$\boxed{k = \frac{k_1 k_2}{k_1 + k_2}}$$

**Cas 3 (ressorts en parallèle)** : les deux ressorts ont le même allongement $x$ et leurs efforts s'ajoutent, $m\,\ddot x = F - k_1 x - k_2 x$, d'où :

$$\boxed{k = k_1 + k_2}$$

> [!PIEGE]
> L'effort transmis par les ressorts n'est pas $F$ : la masse $m$ accélère. Seul le point A, sans masse, transmet intégralement l'effort qu'il reçoit.

### Q10
> [!INDICATION]
> Isoler la poulie PR (masse et inertie négligées) : que donne le théorème du moment dynamique en H, projeté sur $\vec z$, pour les tensions des deux tronçons de courroie qui la sollicitent ?

> [!INDICATION]
> Deux ressorts soumis à la même tension, dont les allongements s'ajoutent : quelle association (Q9) ?

#### Solution
On isole la poulie PR. Actions mécaniques extérieures : l'action du bâti 0 par la liaison pivot d'axe $(H, \vec z)$ ; la tension $T_2$ du tronçon 2 et la tension $T_3$ du tronçon 3, tangentes à la poulie, à la distance $R_P$ de son axe.

Hypothèses : masse et inertie de PR négligées, liaison pivot parfaite (dissipations négligées), courroie de masse négligeable et sans glissement sur la poulie, autres solides indéformables.

Théorème du moment dynamique appliqué à PR en H, en projection sur $\vec z$ : le moment dynamique est nul (inertie négligée) et la liaison pivot parfaite ne transmet aucun moment selon son axe, donc

$$R_P\,(T_2 - T_3) = 0$$

Les tronçons 2 et 3 transmettent le **même effort** ($T_2 = T_3$) et leurs allongements s'ajoutent entre le point K et la poulie motrice : les ressorts $k_{c2}$ et $k_{c3}$ sont **en série**. La poulie PR joue le rôle du point A sans masse du cas 2.

> [!METHODE]
> Pour justifier une association de ressorts, isoler l'élément intermédiaire : s'il est sans masse ni inertie, il transmet le même effort d'un ressort à l'autre (série). Deux ressorts qui relient les deux mêmes solides subissent le même déplacement relatif et leurs efforts s'ajoutent (parallèle).

### Q11
> [!INDICATION]
> Combien de branches élastiques relient le point K de l'ensemble E à la poulie motrice PM sur la figure 8 ?

> [!INDICATION]
> Ces branches transmettent-elles le même effort, ou subissent-elles le même déplacement relatif ?

#### Solution
D'après Q9 (cas 2), les tronçons 2 et 3 en série équivalent à un ressort de raideur $\dfrac{k_{c2}\,k_{c3}}{k_{c2} + k_{c3}}$.

Ce ressort et le tronçon 1 relient tous deux le point K de l'ensemble E à la poulie motrice PM. Pour un déplacement de E par rapport à la jante de PM, l'une des deux branches s'allonge d'autant que l'autre se raccourcit : leurs efforts sur E s'ajoutent. Les deux branches sont **en parallèle** (cas 3), d'où :

$$\boxed{K_{eq} = k_{c1} + \frac{k_{c2}\,k_{c3}}{k_{c2} + k_{c3}}}$$

> [!PIEGE]
> Ne pas oublier le tronçon 1 : la série $k_{c2}$–$k_{c3}$ n'est qu'une des deux branches qui relient K à la poulie motrice.

### Q12
> [!INDICATION]
> Traduire chaque bloc et chaque comparateur de la figure 11 par une équation (conditions initiales nulles).

> [!INDICATION]
> Exprimer successivement $T_c$, $V_c$ puis $C_m$ en fonction de $V_x$, puis ordonner le dénominateur selon les puissances de $p$.

#### Solution
Le schéma-blocs de la figure 11 se lit :

$$\Omega_m = \frac{C_m - R_P\,T_c}{f_1 + J_R\,p}$$

$$V_c = R_P\,\Omega_m$$

$$T_c = \frac{K_{eq}}{p}\,(V_c - V_x)$$

$$V_x = \frac{T_c}{f_2 + M_t\,p}$$

On remonte la chaîne : $T_c = (f_2 + M_t p)\,V_x$, puis $V_c = V_x + \dfrac{p}{K_{eq}}\,T_c$, puis $C_m = (f_1 + J_R p)\,\dfrac{V_c}{R_P} + R_P\,T_c$. D'où :

$$C_m = \frac{(f_1 + J_R p)(K_{eq} + f_2 p + M_t p^2) + R_P^2 K_{eq}(f_2 + M_t p)}{R_P\,K_{eq}}\;V_x$$

En développant le numérateur et en ordonnant selon les puissances de $p$ :

$$\boxed{H(p) = \frac{V_x(p)}{C_m(p)} = \frac{R_P\,K_{eq}}{a_0 + a_1 p + a_2 p^2 + a_3 p^3}}$$

avec :

$$\boxed{a_0 = K_{eq}(f_1 + R_P^2 f_2)}$$

$$\boxed{a_1 = K_{eq}(J_R + R_P^2 M_t) + f_1 f_2}$$

$$\boxed{a_2 = J_R f_2 + f_1 M_t}$$

$$\boxed{a_3 = J_R M_t}$$

> [!PIEGE]
> Ne pas oublier la boucle de retour $R_P$ issue de $T_c$ : l'effort de la courroie freine le moteur. Sans elle, les termes en $R_P^2$ (masse $M_t$ et frottement $f_2$ ramenés à l'axe moteur) disparaissent.

### Q13
> [!INDICATION]
> Sur le lieu des pôles, repérer le pôle le plus proche de l'axe imaginaire (pôle dominant) et la position des deux autres.

#### Solution
La figure 12 montre trois pôles, tous à partie réelle négative : un pôle réel $p_1 \approx -20\ \text{s}^{-1}$ et deux pôles complexes conjugués $p_{2,3} \approx -115 \pm 380\,j\ \text{s}^{-1}$.

Le mode associé à $p_1$ s'éteint en $e^{-20t}$ (constante de temps 50 ms), le mode oscillant des pôles complexes en $e^{-115t}$ (constante de temps 9 ms environ). La partie réelle des pôles complexes est près de six fois plus grande, en valeur absolue, que celle du pôle réel : le mode oscillant s'éteint beaucoup plus vite. Le pôle réel est **dominant**, et on approche $H(p)$ par un premier ordre de même gain statique :

$$H(p) \approx H_a(p) = \frac{K_a}{1+\tau_a p}$$

avec $\tau_a \approx -1/p_1 = 0{,}05$ s. Les pôles complexes sont peu amortis (coefficient d'amortissement voisin de 0,3) : c'est le comportement oscillant résiduel que mentionne la conclusion partielle III.1.3.

> [!METHODE]
> Approximation par pôle dominant : négliger les pôles de partie réelle très grande devant celle du pôle le plus lent ; la FT résultante garde le gain statique.

### Q14
> [!INDICATION]
> Diviser numérateur et dénominateur de H(p) par $K_{eq}$ ; que deviennent $a_i/K_{eq}$ quand $K_{eq} \to \infty$ ?

#### Solution
On divise numérateur et dénominateur de $H(p)$ (Q12) par $K_{eq}$. Quand $K_{eq} \to \infty$ :

$$\begin{aligned} \frac{a_0}{K_{eq}} &= f_1 + R_P^2 f_2 \\ \frac{a_1}{K_{eq}} &\to J_R + R_P^2 M_t \\ \frac{a_2}{K_{eq}},\ \frac{a_3}{K_{eq}} &\to 0 \end{aligned}$$

d'où :

$$\boxed{H_a(p) = \frac{K_a}{1+\tau_a p}}$$

$$\boxed{K_a = \frac{R_P}{f_1+R_P^2 f_2}}$$

$$\boxed{\tau_a = \frac{J_R+R_P^2 M_t}{f_1+R_P^2 f_2}}$$

$K_a$ et $\tau_a$ sont **indépendants de $K_{eq}$** : courroie très raide = inertie ramenée à l'axe moteur $J_R + M_tR_P^2$ et frottement ramené $f_1 + f_2R_P^2$, système du premier ordre.

### Q15
> [!INDICATION]
> Combien de points le codeur délivre-t-il par tour (2 voies × 500 fentes, fronts montants et descendants des deux voies) ? En déduire les points par radian.

#### Solution
Chaque voie fournit un front montant et un front descendant par période de fente ; avec deux voies décalées d'un quart de pas (décodage en quadrature), cela fait 4 points par période, soit $4 \times 500 = 2000$ points par tour :

$$\boxed{K_{pos} = \frac{2000}{2\pi} \approx 318\ \text{pt}\cdot\text{rad}^{-1}}$$

> [!PIEGE]
> 2000 points par **tour**, pas par radian : diviser par $2\pi$.

### Q16
> [!INDICATION]
> $K_a$ doit rendre la consigne $X_C$ (en m) comparable à la mesure $K_{pos}\Theta_m$ (en points) : utiliser $X = R_P\Theta_m$.

#### Solution
L'asservissement est bien réglé si l'écart $\varepsilon_\Theta$ est nul lorsque la sortie $X$ est égale à la consigne $X_C$. D'après la figure 14, $\varepsilon_\Theta = K_a\,X_C - K_{pos}\,\Theta_m$ et $X = R_P\,\Theta_m$. L'écart s'annule pour $X = X_C$ si :

$$\boxed{K_a = \frac{K_{pos}}{R_P} = \frac{2000}{2\pi R_P} \approx 6{,}37\times10^4\ \text{pt}\cdot\text{m}^{-1}}$$

($R_P = 5$ mm, soit environ 64 points par millimètre ; équivalent à $1/R_P = 200$ rad/m si la comparaison se fait en radians.)

> [!PIEGE]
> $K_a$ dépend de $R_P$ (conversion m → rad), pas seulement du codeur. Ne pas le confondre avec le gain $K_a$ de $H_a(p)$ (Q13–Q14) : l'énoncé emploie la même notation pour les deux.

### Q17
> [!INDICATION]
> Un pas vaut $2\pi/N_{pas}$ rad ; le déplacement de la traverse par pas vaut $R_P$ fois cet angle. Comparer au critère 0,05 mm.

#### Solution
$$\Delta x = R_P\,\frac{2\pi}{N_{pas}} = 0{,}005 \times \frac{2\pi}{2000}\ \text{m}$$

$$\boxed{\Delta x \approx 1{,}57\times10^{-5}\ \text{m} \approx 0{,}016\ \text{mm}}$$

Erreur de quantification maximale $\pm\Delta x/2 \approx \pm 0{,}008$ mm. Dans les deux cas $0{,}016\ \text{mm} < 0{,}05\ \text{mm}$ : **exigence Id 1.1.1 respectée** par la seule résolution de la commande.

### Q18
> [!INDICATION]
> Écrire la FTBO de la boucle tachymétrique avec $C_\Omega = 1$ (figure 16) ; appliquer la formule de l'erreur statique pour un échelon unitaire.

#### Solution
Boucle à retour unitaire de la figure 16, sans correction :

$$H_{bo\_\Omega}(p) = \frac{K_m\,K_{vit}}{1+\tau_m p}$$

Elle est de classe 0. Pour un échelon unitaire, le théorème de la valeur finale donne :

$$\boxed{\varepsilon_{\Omega\infty} = \frac{1}{1+H_{bo\_\Omega}(0)} = \frac{1}{1+K_m K_{vit}} \neq 0}$$

**Conclusion** : erreur statique de vitesse non nulle → l'exigence du tableau 5 (nulle) **n'est pas respectée** avec un simple gain.

> [!PIEGE]
> Lire le gain de la chaîne directe sur la figure 16 : c'est $K_m K_{vit}$. L'adaptateur $K_b$ est en amont de la boucle tachymétrique et n'y figure pas.

### Q19
> [!INDICATION]
> Quel terme du correcteur PI ajoute un pôle en $p=0$ à la FTBO (classe 1) ? Que devient alors l'erreur statique pour un échelon ?

#### Solution
Le terme $\frac{1}{T_i p}$ rend la FTBO de **classe 1** (présence d'un intégrateur) :

$$C_\Omega(p) = K_{cor\Omega}\left(1+\frac{1}{T_i p}\right) = K_{cor\Omega}\,\frac{1+T_i p}{T_i p}$$

$$\varepsilon_{\Omega\infty} = \lim_{p\to 0}\frac{1}{1+C_\Omega(p)\,\dfrac{K_m K_{vit}}{1+\tau_m p}} = 0$$

L'action intégrale accumule l'erreur jusqu'à l'annuler : c'est ce qu'exige le cahier des charges (erreur statique de vitesse nulle). L'action proportionnelle, par le zéro en $-1/T_i$, compense à haute fréquence le retard de phase de l'intégrateur : la phase de la FTBO reste comprise entre −180° et −90°, et la boucle reste stable quel que soit $K_{cor\Omega} > 0$.

### Q20
> [!INDICATION]
> Sur les réponses à un échelon de 20 rad/s (figure R3) : quelle valeur finale atteignent toutes les courbes avec le PI ? Où se lit le $t_{5\%}$ (bande à ±5 %) ?

> [!INDICATION]
> Comment la pulsation propre et le coefficient d'amortissement de la boucle fermée varient-ils avec $K_{cor\Omega}$ ?

#### Solution
Avec le PI, **toutes** les courbes atteignent 20 rad/s en régime permanent (erreur statique nulle, quel que soit $K_{cor\Omega}$). Le critère qui départage les gains est donc la rapidité : $t_{5\%} \leq 30$ ms.

Tracés sur R3 : les deux horizontales de la bande à ±5 % de la valeur finale, soit 19 et 21 rad/s, et la verticale $t = 30$ ms. Pour chaque courbe, $t_{5\%}$ est l'instant à partir duquel la réponse reste dans la bande. Conviennent les valeurs de $K_{cor\Omega}$ dont la courbe est entrée dans la bande avant 30 ms et n'en ressort plus.

Sens de variation attendu : en notant $K = K_{cor\Omega}\,K_m\,K_{vit}$, la fonction de transfert en boucle fermée s'écrit

$$\frac{\Omega_m(p)}{\Omega_c(p)} = \frac{K\,(1 + T_i p)}{K + T_i\,(1+K)\,p + T_i \tau_m\,p^2}$$

Sa pulsation propre $\sqrt{K/(T_i \tau_m)}$ croît avec $K$. Son coefficient d'amortissement vaut $\dfrac{1+K}{2}\sqrt{\dfrac{T_i}{K\,\tau_m}}$ ; il est minimal pour $K = 1$, où il vaut $\sqrt{T_i/\tau_m} \approx 0{,}45$ : augmenter le gain accélère la réponse sans la déstabiliser. Ce sont donc les plus grandes valeurs de $K_{cor\Omega}$ proposées qui respectent $t_{5\%} \leq 30$ ms.

*Limite* : la figure R3 ne figure pas dans la source disponible ; les valeurs numériques de $K_{cor\Omega}$ proposées ne sont donc pas connues ici.

> [!PIEGE]
> Ici, un gain élevé ne fait pas osciller la réponse : au-delà de $K = 1$, le coefficient d'amortissement augmente avec le gain.

### Q21
> [!INDICATION]
> Quelles pentes et quelles phases lit-on sur R4 aux basses et aux hautes pulsations ? Qu'en déduire sur la classe et l'ordre de $H_{bo\_\Theta}$ ? Où se lit son gain ?

> [!INDICATION]
> Avec l'adaptateur $K_a$ de Q16, la boucle de position se ramène à un retour unitaire : FTBF = FTBO/(1+FTBO), puis identification à la forme canonique du 2nd ordre (gain, $\omega_0$, $z$).

#### Solution
**Structure.** D'après la figure 14, avec $C_\Theta(p) = 1$, la boucle ouverte de position comprend l'adaptateur $K_b$, la boucle tachymétrique fermée, l'intégration $1/p$ et le gain $K_{pos}$. Corrigée par le PI, la boucle tachymétrique a une erreur statique nulle, donc un gain statique $1/K_{vit}$ entre sa consigne et $\Omega_m$. Bien réglée, elle se comporte comme un premier ordre de constante de temps $\tau$, de l'ordre de 10 ms puisque $t_{5\%} \leq 30$ ms. D'où la forme attendue :

$$\boxed{H_{bo\_\Theta}(p) = \frac{K_{bo}}{p\,(1+\tau p)}}$$

avec $K_{bo} = \dfrac{K_b\,K_{pos}}{K_{vit}}$.

**Diagramme asymptotique sur R4** : pente **−20 dB/déc** à basse fréquence (intégrateur), asymptote qui coupe 0 dB en $\omega = K_{bo}$ ; cassure à $\omega = 1/\tau$ puis **−40 dB/déc**. Phase : −90° avant la cassure, −180° après ; la courbe réelle passe par −135° en $\omega = 1/\tau$. On lit $K_{bo}$ sur l'asymptote basse fréquence ($G_{dB} = 20\log K_{bo} - 20\log\omega$) et $\tau$ comme l'inverse de la pulsation de cassure, avec $\log 2 \approx 0{,}3$, $\log 3 \approx 0{,}5$, $\log 5 \approx 0{,}7$.

**Boucle fermée non corrigée.** Grâce à $K_a = K_{pos}/R_P$ (Q16), $X/X_C = H_{bo\_\Theta}/(1 + H_{bo\_\Theta})$ :

$$\boxed{H_{bf\_\Theta}(p) = \frac{K_{bo}}{\tau p^2 + p + K_{bo}}}$$

Second ordre de gain statique 1, de paramètres caractéristiques :

$$\omega_0 = \sqrt{\frac{K_{bo}}{\tau}}$$

$$z = \frac{1}{2\sqrt{K_{bo}\tau}}$$

*Limite* : la figure R4 ne figure pas dans la source disponible ; les valeurs numériques de $K_{bo}$ et $\tau$, donc les expressions numériques demandées, s'obtiennent en reportant dans ces formules les deux lectures faites sur R4.

> [!METHODE]
> Identifier une FTBO sur un diagramme de Bode : la pente basse fréquence donne la classe, chaque changement de pente une pulsation de cassure, et la valeur de l'asymptote basse fréquence en $\omega = 1$ rad/s le gain.

### Q22
> [!INDICATION]
> Avec $C_\Theta = K_{cor\Theta}$, reprendre Q21 en remplaçant $K_{bo}$ par $K_{cor\Theta}K_{bo}$ ; exprimer $z_{cor}$ en fonction de $K_{cor\Theta}$.

> [!INDICATION]
> Le dépassement est nul si et seulement si $z \geq 1$ : en déduire l'inégalité sur $K_{cor\Theta}$.

#### Solution
$$\boxed{H_{bf\_cor}(p) = \frac{K_{cor\Theta}K_{bo}}{\tau p^2 + p + K_{cor\Theta}K_{bo}}}$$

$$z_{cor} = \frac{1}{2\sqrt{K_{cor\Theta}K_{bo}\tau}}$$

La réponse indicielle d'un second ordre est sans dépassement si et seulement si $z_{cor} \geq 1$, soit $K_{cor\Theta} \leq \dfrac{1}{4K_{bo}\tau}$ :

$$\boxed{K_{cor\Theta,\,max} = \frac{1}{4K_{bo}\tau}}$$

### Q23
> [!INDICATION]
> Multiplier la FTBO par $K_{cor\Theta}$ : que devient le diagramme de Bode (gain et phase) ?

#### Solution
$H_{bo\_cor}(p) = K_{cor\Theta}\,H_{bo\_\Theta}(p)$ : sur R4, superposer le diagramme **translaté verticalement de $20\log K_{cor\Theta}$ dB** sur la courbe de gain ; la phase est inchangée. Allure : mêmes pentes (−20 puis −40 dB/déc), même cassure en $1/\tau$ ; seule la pulsation de coupure à 0 dB est déplacée.

Pour le réglage $K_{cor\Theta} = K_{cor\Theta,\,max}$, on a $K_{cor\Theta}\,K_{bo} = \dfrac{1}{4\tau}$ : l'asymptote basse fréquence coupe l'axe 0 dB en $\omega = \dfrac{1}{4\tau}$, deux octaves avant la cassure. À la cassure, le gain asymptotique vaut $-20\log 4 \approx -12$ dB.

### Q24
> [!INDICATION]
> Stabilité : où sont les racines du dénominateur de la FTBF du second ordre ? Que dit le critère du revers sur le diagramme de Bode ?

> [!INDICATION]
> Marge de phase : se placer à la pulsation où le gain vaut 0 dB ; pour $K_{cor\Theta,\,max}$, poser $u = \omega\tau$.

#### Solution
**Stabilité en boucle fermée.** Le dénominateur de la FTBF est $\tau p^2 + p + K_{cor\Theta} K_{bo}$. Ses deux racines ont pour somme $-1/\tau < 0$ et pour produit $K_{cor\Theta} K_{bo}/\tau > 0$. Elles sont donc à partie réelle strictement négative : le modèle est **stable en boucle fermée pour tout $K_{cor\Theta} > 0$**. Le critère du revers le confirme : la phase de $H_{bo\_cor}(j\omega)$ varie de −90° à −180° sans atteindre −180°.

**Marges** (à mettre en évidence sur R4). La phase n'atteint −180° qu'asymptotiquement : la **marge de gain est infinie**. À la pulsation de coupure à 0 dB, notée $\omega_{c0}$ :

$$\boxed{M_\varphi = 180^\circ + \arg H_{bo\_cor}(j\omega_{c0}) = 90^\circ - \arctan(\omega_{c0}\,\tau)}$$

Pour $K_{cor\Theta} = K_{cor\Theta,\,max}$, la condition $|H_{bo\_cor}(j\omega_{c0})| = 1$ s'écrit, avec $u = \omega_{c0}\,\tau$ :

$$u\,\sqrt{1 + u^2} = \frac{1}{4}$$

Élevée au carré, elle donne $u^4 + u^2 - \dfrac{1}{16} = 0$, d'où :

$$u^2 = \frac{\sqrt{5} - 2}{4} \approx 0{,}06$$

soit $u \approx 0{,}24$ et $\arctan u \approx u \approx 0{,}24$ rad, environ 14° :

$$\boxed{M_\varphi \approx 90^\circ - 14^\circ = 76^\circ}$$

**Conclusion** : $M_G$ infinie, donc supérieure à 10 dB, et $M_\varphi \approx 76^\circ \geq 40^\circ$ : l'exigence de stabilité est respectée. Un gain plus faible augmente encore la marge de phase.

> [!PIEGE]
> Une marge de gain infinie traduit une phase qui n'atteint jamais −180° : sur R4, on la met en évidence en montrant que la courbe de phase ne coupe pas −180°.

### Q25
> [!INDICATION]
> Récapituler les exigences de position du tableau 5 (erreur statique, dépassement, marges) et dire lesquelles sont assurées par la structure, lesquelles par le choix de $K_{cor\Theta}$.

#### Solution
Bilan de la boucle de position avec un correcteur proportionnel $K_{cor\Theta} \leq K_{cor\Theta,\,max}$ :

- **précision** : l'intégrateur $1/p$ de la chaîne directe annule l'erreur statique de position pour une consigne en échelon ; la précision n'est alors limitée que par le pas de la commande, 0,016 mm < 0,05 mm (Q17) ;
- **dépassement** : nul, puisque $z_{cor} \geq 1$ (Q22) ;
- **stabilité** : marge de gain infinie et marge de phase d'au moins 76° (Q24), pour 10 dB et 40° exigés.

**Conclusion** : la commande de la boucle de position avec un correcteur proportionnel est **validée vis-à-vis du cahier des charges** (exigence Id 1.1.1 et critères de stabilité du tableau 5) pour tout gain $0 < K_{cor\Theta} \leq K_{cor\Theta,\,max}$ ; on retient la valeur maximale, qui donne la réponse la plus rapide. Cette conclusion vaut dans le cadre du modèle du second ordre identifié en Q21.

## Partie IV — Compatibilité de l'axe Z embarqué avec le manipulateur

Cette partie est un exercice de **mécanique du solide** : matrice d'inertie (Q26), moment dynamique (Q27), théorème du moment dynamique sur l'ensemble embarqué (Q28), lecture du réseau de droites de la figure 19 (Q29) et critère de dimensionnement des guidages, le **facteur de charge** $f_v$ (Q30). **Rappel de cours** : solide de révolution d'axe $(G,\vec z)$ → matrice d'inertie diagonale $(A, A, C)$ ; moment dynamique $\vec\delta(O,S/0) = \frac{d\vec\sigma(O,S/0)}{dt}\big|_0$ en un point $O$ fixe dans 0, et en tout point $A$, $\vec\delta(A,S/0) = \vec\delta(G,S/0) + \overrightarrow{AG}\wedge m\,\vec a(G/0)$ ; théorème du moment dynamique en O projeté sur un axe ; torseur d'action mécanique réduit en un point ; facteur de charge $f_v = \sum \frac{|\text{composante}|}{\text{composante max admissible}} < 1$.

### Q26
> [!INDICATION]
> Quelles propriétés d'un solide de révolution d'axe $(G_5,\vec z)$ pour la matrice d'inertie (produits d'inertie, égalité de deux moments) ?

#### Solution
Produits d'inertie nuls, moments selon $\vec x_5$ et $\vec y_5$ égaux ($A_5$), moment selon $\vec z$ noté $C_5$ :

$$I(G_5,5) = \begin{pmatrix} A_5 & 0 & 0 \\ 0 & A_5 & 0 \\ 0 & 0 & C_5 \end{pmatrix}_{B_5}$$

### Q27
> [!INDICATION]
> $\vec\Omega(5/0) = \omega_Z\,\vec z$ est constant : que vaut $\frac{d}{dt}(I(G_5,5)\cdot\vec\Omega(5/0))$ ? Quelle formule reste-t-il pour $\vec\delta(O_2,5/0)$ ?

> [!INDICATION]
> Quelle est l'accélération de $G_5$ dans 0 (compositions des mouvements : 1/0 selon x, 4/3 selon z) ? Projeter $\overrightarrow{O_2G_5}\wedge\vec a(G_5/0)$ sur $\vec y$.

#### Solution
$\vec\Omega(5/0) = \omega_Z\,\vec z$, avec $\omega_Z$ constante et $\vec z$ fixe dans 0 : le moment dynamique en $G_5$ est nul.

$$\vec\delta(G_5,5/0) = \frac{d}{dt}\bigl(C_5\,\omega_Z\,\vec z\bigr) = \vec 0$$

Par transport du moment dynamique, il reste :

$$\vec\delta(O_2,5/0) = m_5\,\overrightarrow{O_2G_5}\wedge\vec a(G_5/0)$$

avec $\overrightarrow{O_2G_5} = x_5\vec x + z_5\vec z$. Le point $G_5$ est fixe dans le coulisseau 4, en translation selon $\vec z$ par rapport à l'ensemble {2, 3}, lui-même en translation selon $\vec x$ avec la traverse :

$$\vec a(G_5/0) = \frac{dv_x}{dt}\,\vec x + \frac{dv_z}{dt}\,\vec z$$

Comme $\vec x \wedge \vec z = -\vec y$ et $\vec z \wedge \vec x = \vec y$ :

$$\boxed{\vec\delta(O_2,5/0)\cdot\vec y = m_5\left(z_5\frac{dv_x}{dt} - x_5\frac{dv_z}{dt}\right)}$$

### Q28
> [!INDICATION]
> Quel système isoler pour faire apparaître directement l'action de l'encastrement 2→3 (et faire disparaître les actions internes 4→3, 5→4) ?

> [!INDICATION]
> TMD en $O_2$ projeté sur $\vec y$ : quelles actions extérieures (poids, encastrement) ? Exprimer $M_{32} = -\mathcal{M}_y(\{2\to3\})$.

#### Solution
On isole $S = \{3, 4, 5\}$ (porte-outil, coulisseau avec le corps de visseuse, broche). **Théorème du moment dynamique en $O_2$, projeté sur $\vec y$**, dans le référentiel bâti 0 supposé galiléen :

$$\vec\delta(O_2,S/0)\cdot\vec y = \vec{\mathcal{M}}(O_2, 2\to3)\cdot\vec y + \vec{\mathcal{M}}(O_2, \text{pesanteur}\to S)\cdot\vec y$$

Actions mécaniques extérieures : poids de 3, 4 et 5 ($-m_i g\,\vec z$ appliqués en $G_i$) ; action de l'encastrement 2→3, opposée à l'action 3→2, donc de moment $-M_{32}$ selon $\vec y$ en $O_2$. Hypothèses : solides indéformables, broche à vitesse constante (Q27).

Moment des poids, avec $\vec x \wedge \vec z = -\vec y$ :

$$\sum_i (x_i\vec x + z_i\vec z) \wedge (-m_i g\,\vec z) = g \sum_i m_i x_i\,\vec y$$

Moment dynamique : le porte-outil 3 n'a que l'accélération $\dfrac{dv_x}{dt}\vec x$ ; 4 et 5 ont en plus $\dfrac{dv_z}{dt}\vec z$. Le calcul de Q27, appliqué à chaque solide, donne :

$$\vec\delta(O_2,S/0)\cdot\vec y = \left(\sum_{i=3}^{5} m_i z_i\right)\frac{dv_x}{dt} - (m_4 x_4 + m_5 x_5)\,\frac{dv_z}{dt}$$

D'où :

$$\boxed{M_{32} = g\sum_{i=3}^{5}m_i x_i - \left(\sum_{i=3}^{5}m_i z_i\right)\frac{dv_x}{dt} + (m_4x_4+m_5x_5)\frac{dv_z}{dt}}$$

> [!METHODE]
> Pour un torseur d'encastrement : isoler tout ce qui est embarqué au-dessus de l'encastrement, écrire le TMD scalaire sur l'axe utile, et lire la composante cherchée par changement de signe (action réciproque).

### Q29
> [!INDICATION]
> Sur la figure 19, où $|M_{32}|$ est-il maximal : à l'intérieur du domaine des accélérations ou à ses bords ?

> [!INDICATION]
> À chaque extrémité de l'axe des abscisses, repérer la droite la plus haute et la plus basse à l'aide de la légende (type de trait et valeur de $dv_z/dt$).

#### Solution
La liaison est d'autant plus sollicitée que $|M_{32}|$ est grand. Sur la figure 19, $M_{32}$ est une fonction affine croissante de $\dfrac{dv_x}{dt}$. À $\dfrac{dv_x}{dt}$ fixée, il décroît quand $\dfrac{dv_z}{dt}$ augmente : la droite à $10\ \text{m}\cdot\text{s}^{-2}$ (petits tirets) est la plus basse. Les extremums sont donc aux coins du domaine :

- maximum : $M_{32} \approx +1{,}2\ \text{N}\cdot\text{m}$ pour $\dfrac{dv_x}{dt} = +10$ et $\dfrac{dv_z}{dt} = -10\ \text{m}\cdot\text{s}^{-2}$ ;
- minimum : $M_{32} \approx -2\ \text{N}\cdot\text{m}$ pour $\dfrac{dv_x}{dt} = -10$ et $\dfrac{dv_z}{dt} = +10\ \text{m}\cdot\text{s}^{-2}$.

La condition la plus contraignante est donc :

$$\left(\frac{dv_x}{dt}\,;\,\frac{dv_z}{dt}\right) = (-10\,;\,+10)\ \text{m}\cdot\text{s}^{-2}$$

$$\boxed{M_{32} \approx -2\ \text{N}\cdot\text{m}}$$

Cette lecture est cohérente avec Q28 : les centres d'inertie étant sous $O_2$ ($z_i < 0$), $M_{32}$ croît avec $\dfrac{dv_x}{dt}$.

> [!PIEGE]
> C'est la valeur absolue qui compte : le cas le plus contraignant est ici le minimum (−2 N·m), pas le maximum (+1,2 N·m).

### Q30
> [!INDICATION]
> Formule du facteur de charge $f_v$ ; dans cette configuration, quelles composantes sont nulles ?

> [!INDICATION]
> $Z_{32}$ s'obtient par le théorème de la résultante dynamique appliqué à {3, 4, 5} selon $\vec z$ : comparer le terme d'accélération au poids.

#### Solution
Dans la configuration étudiée, $L_{32} = N_{32} = 0$, donc :

$$f_v = \frac{|Z_{32}|}{Z_{32max}} + \frac{|M_{32}|}{M_{32max}}$$

Le théorème de la résultante dynamique appliqué à $S = \{3, 4, 5\}$, de masse totale $m = 1$ kg, en projection sur $\vec z$, donne (seuls 4 et 5 accélèrent selon $\vec z$) :

$$Z_{32} = -\left(m\,g + (m_4 + m_5)\,\frac{dv_z}{dt}\right)$$

Dans la configuration de Q29, $\dfrac{dv_z}{dt} = +10\ \text{m}\cdot\text{s}^{-2}$ et $m_4 + m_5 \leq m$. Donc $|Z_{32}|$ est compris entre le poids seul, $m\,g = 10$ N, et $m\,(g + 10) = 20$ N. En retenant la borne supérieure :

$$f_v \leq \frac{20}{100} + \frac{2}{67} \approx 0{,}20 + 0{,}03$$

$$\boxed{f_v \approx 0{,}23 < 1}$$

Avec le poids seul, on trouve $f_v \approx 0{,}10 + 0{,}03 = 0{,}13$. **Conclusion** : le facteur de charge reste très inférieur à 1 → les guidages en translation du chariot supportent les actions mécaniques → **l'utilisation de l'EXCM-30 sur le poste de vissage est possible** du point de vue des efforts de liaison.

> [!PIEGE]
> Ne pas oublier la résultante verticale $Z_{32}$ : le poids de l'ensemble embarqué (10 N) et son accélération verticale pèsent ici davantage dans $f_v$ que le moment $M_{32}$.

## Bilan

**Méthodes à retenir** :

- **Modèles géométriques de transmission à courroie (Q2–Q6)** : dériver les contraintes entre longueurs de brins et compter la longueur $R_P\,\Delta\theta$ transférée par chaque poulie motrice ; combiner → $\Delta\ell_{x2} = \frac{R_P}{2}(\Delta\theta_1-\Delta\theta_2)$ et $\Delta\ell_{y2} = -\frac{R_P}{2}(\Delta\theta_1+\Delta\theta_2)$ ; moteurs en sens opposés = déplacement de la traverse, même sens = déplacement du chariot sur la traverse.
- **Logique de commande (Q1, Q7–Q8)** : diagramme d'états (transitions gardées) ; trajectoires de retour limitées aux axes et aux diagonales à 45° quand chaque moteur est bloqué ou tourne à vitesse de même valeur absolue.
- **Ressorts et modélisation mécanique (Q9–Q14)** : série ($1/k = \sum 1/k_i$), parallèle ($k = \sum k_i$) ; isoler l'élément sans masse pour justifier la série ; $K_{eq} = k_{c1} + k_{c2}k_{c3}/(k_{c2}+k_{c3})$ ; FT du 3e ordre, pôle dominant → 1er ordre ; $K_{eq} \to \infty$ → $K_a = R_P/(f_1+R_P^2f_2)$, $\tau_a = (J_R+R_P^2M_t)/(f_1+R_P^2f_2)$ (masse et frottement ramenés à l'axe moteur).
- **Asservissement (Q15–Q25)** : codeur en quadrature (4 fronts/période) → $K_{pos} = 2000/2\pi$ pt/rad, $K_a = K_{pos}/R_P$ ; un pas = 0,016 mm ; erreur statique d'un classe 0 → PI pour l'annuler (classe 1) ; boucle de position $H_{bo} = K_{bo}/[p(1+\tau p)]$, FTBF 2nd ordre, dépassement nul si $K_{cor\Theta} \leq 1/(4K_{bo}\tau)$, stabilité pour tout $K_{cor\Theta}>0$, marge de phase de 76° au gain maximal.
- **Mécanique du solide (Q26–Q30)** : matrice d'inertie d'un solide de révolution ; $\vec\delta(O) = m\overrightarrow{OG}\wedge\vec a(G/0)$ quand $\vec\omega$ est constant et porté par un axe principal d'inertie ; TMD sur l'ensemble embarqué pour le torseur d'encastrement ; facteur de charge $f_v \approx 0{,}23 < 1$.

**Pré-requis à revoir** : cinématique des transmissions à courroie, diagrammes d'états et algorigrammes, associations de ressorts, transformée de Laplace et fonctions de transfert (pôles dominants, formes canoniques), asservissements (FTBO/FTBF, Bode, marges, correcteurs P et PI, codeurs), théorèmes de la mécanique du solide (moment dynamique, torseurs d'encastrement).

**Questions classiques transposables** : Q2–Q6 (modèle géométrique courroie), Q9–Q11 (ressorts), Q12–Q14 (FT mécanique et pôle dominant), Q15–Q17 (codeur et résolution), Q18–Q20 (erreur statique et PI), Q21–Q25 (boucle de position, correcteur P, marges), Q26–Q30 (TMD et facteur de charge).

**Limites** : l'annexe 1 et le document-réponses (R1 à R4) manquent à la source disponible ; pour Q1, Q2, Q7, Q8, Q20, Q21, Q23 et Q24, la méthode et les résultats littéraux sont donnés, et les lectures graphiques (gains sur R3, $K_{bo}$, $\tau$ et marges sur R4) ne sont pas chiffrées.
