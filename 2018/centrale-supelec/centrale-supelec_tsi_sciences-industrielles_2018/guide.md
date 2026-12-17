# Centrale-Supélec TSI — Sciences industrielles 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment coucher un bagage assez près du tapis d'évacuation, sans le faire monter trop haut ni ralentir le service ? La difficulté est que le même basculeur doit être étudié à trois niveaux : la trajectoire du bagage, la transmission des efforts et le réglage électrique du moteur. Une vitesse calculée en sortie du réducteur dans la première moitié de l'épreuve devient la donnée d'entrée du calcul de fréquence dans la seconde.

- **I et II — Exigences et compacité (Q1–Q5).** On compare deux guidages sur un critère géométrique : la plus grande hauteur atteinte pendant le mouvement.
- **III — Dimensionnement (Q6–Q17).** L'aire d'un profil de vitesse donne le déplacement ; l'équilibre en une configuration défavorable donne le couple. La puissance signée détermine ensuite le type de variateur.
- **IV — Paramétrage (Q18–Q35).** On identifie la machine à partir de sa plaque, puis on cherche le point où couple moteur et couple résistant s'équilibrent à la vitesse voulue. Formule approchée, dichotomie et simulation sont comparées.
- **V — Conclusions (Q36–Q37).** On distingue ce qui reste vrai pour le basculeur réel de ce qui tenait à l'approximation de frottement visqueux.

**Organisation possible des 4 h, calculatrice autorisée.** Consacrer 25 min à la prise en main et à la compacité, 65 min à la partie III, 125 min à la partie IV et 25 min à la synthèse et aux vérifications. Les questions de plaque, de conversion de vitesse et de lecture des paliers restent accessibles même si un calcul de statique a bloqué. Deux notations méritent une place au brouillon : $k$ est le rapport **sortie/entrée** des vitesses ; $\omega$ en partie IV est une pulsation **électrique**, pas la vitesse de l'arbre.

## Partie II — Validation de l’exigence de compacité du DBA

Dans le premier guidage, le bagage tourne autour d'un point fixe. Dans le second, les deux centres de galets suivent des trajectoires imposées par des rampes. On ne peut donc pas réutiliser, pour le second, le rayon de rotation calculé pour le premier.

### Q1
> [!INDICATION]
> Aller de $O$ à $C$ en suivant la base puis le côté du bagage. Quels segments ont la même projection verticale par unité de longueur ?

> [!INDICATION]
> Vérifier la projection du côté $BC$ en imaginant la base horizontale.

#### Solution

Prenons pour angle $\alpha$ l'inclinaison de $OA$ par rapport à l'horizontale. Sur la base, $OA$ et $AB$ s'ajoutent, si bien que la longueur qui tourne devant $O$ jusqu'en $B$ vaut $r+b$. La contribution de cette base à l'altitude est $(r+b)\sin\alpha$.

De $B$ à $C$, on parcourt une longueur $h$ perpendiculairement à la base, vers le haut lorsque $\alpha=0$. Sa contribution à l'altitude est donc $h\cos\alpha$. Au total :

$$\boxed{y_C=(r+b)\sin\alpha+h\cos\alpha}$$

Si l'on mesure plutôt l'angle $\beta$ entre la base et la verticale, on a $\beta=\pi/2-\alpha$ ; l'écriture devient $y_C=(r+b)\cos\beta+h\sin\beta$. Ces deux conventions décrivent le même mouvement.

> [!METHODE]
> Contrôler une projection dans deux positions simples. Ici, base horizontale, $C$ est à la hauteur $h$ ; base verticale, il est à la hauteur $r+b$.

### Q2
> [!INDICATION]
> La distance $OC$ varie-t-elle ? Chercher l'orientation du rayon qui place $C$ le plus haut, ou annuler la dérivée de la réponse précédente.

#### Solution

Lors de la rotation, $C$ décrit un arc de cercle de centre $O$. Son altitude atteint la longueur $OC$ si le rayon passe par la verticale ascendante. Vérifions la position correspondante :

$$\frac{\mathrm dy_C}{\mathrm d\alpha}=(r+b)\cos\alpha-h\sin\alpha$$

L'annulation de cette dérivée donne $\alpha=\arctan((r+b)/h)\simeq60{,}8^\circ$. Cette inclinaison est intermédiaire entre la position de chargement et la fin du basculement ; la dérivée passe du signe positif au signe négatif. Le triangle $OBC$ donne alors

$$y_{C,\max}=\sqrt{1\,200^2+670^2}\ \mathrm{mm}\simeq1\,374\ \mathrm{mm}$$

L'écart, défini ici par « maximum atteint moins maximum autorisé », est **$+114\ \mathrm{mm}$**. **La rotation simple doit être écartée.**

> [!PIEGE]
> Contrôler seulement la hauteur finale ne suffit pas : la diagonale devient verticale avant que le bagage ne soit couché.

### Q3
> [!INDICATION]
> Distinguer le point de contact avec la rampe, le centre du galet et un point peint sur sa périphérie.

#### Solution

Pour le galet $G_1$ sur le guide curviligne, le rayon mené du contact à $C_1$ est normal à la rampe. En chaque position, on obtient donc $C_1$ en se décalant du même rayon suivant la normale locale. **Sa trajectoire est la courbe décalée du profil curviligne de la rampe.** Si une portion de rampe est circulaire, la portion correspondante de trajectoire est un arc concentrique ; il n'est pas nécessaire de supposer tout le guide circulaire.

### Q4
> [!INDICATION]
> Refaire la construction précédente sur la seconde rampe : cette fois, que devient la direction de la normale ?

#### Solution

Sur la rampe rectiligne de $G_2$, la normale ne change pas de direction. En décalant chaque point de la rampe du rayon du galet suivant cette normale, on translate un segment de droite. **$C_2$ suit donc une trajectoire rectiligne, parallèle à la rampe descendante.** La rotation du galet autour de son axe n'affecte pas cette construction.

### Q5
> [!INDICATION]
> La figure 7 représente une altitude et non une élévation par rapport à la position initiale. Quelle ordonnée doit être confrontée aux 1 260 mm ?

#### Solution

La grandeur pertinente est $\max_{0\leq t\leq3\,\mathrm{s}} y_C(t)$, à comparer à $1{,}260\ \mathrm m$ sans retrancher l'altitude initiale. La figure 7 présente le mouvement sur une échelle graduée jusqu'à $1{,}25\ \mathrm m$. **La conclusion recherchée est que le guidage à deux rampes maintient le coin sous la hauteur limite**, à la différence de la rotation simple.

Dans l'extraction, le sommet du trait n'est pas lisible. Une courbe restant dans la plage graduée vérifie bien l'inégalité ; en revanche, **la dernière graduation n'est pas une mesure du maximum** et ne permet pas de chiffrer la marge réelle.

## Partie III — Dimensionnement du moteur

### III.A — Recherche de la vitesse de rotation maximale en vue du dimensionnement de la machine triphasée

Le dimensionnement part de la sortie : c'est la manivelle qui doit accomplir un demi-tour. On remontera ensuite vers l'arbre rapide de la machine.

### Q6
> [!INDICATION]
> Faire le lien entre angle et vitesse angulaire. L'aire à utiliser est-elle celle d'un rectangle de durée 3 s ?

> [!INDICATION]
> Isoler les deux triangles des rampes et le rectangle du palier.

#### Solution

Le réducteur doit délivrer $\pi$ radians entre 0 et $t_3$. Pendant la montée en vitesse, la vitesse moyenne vaut $\omega_{\max}/2$ ; il en est de même pendant la descente. La durée équivalente à pleine vitesse est donc

$$T_{\mathrm{eq}}=\frac{t_1}{2}+(t_2-t_1)+\frac{t_3-t_2}{2}$$

Elle vaut $2{,}5\ \mathrm s$, alors que la durée écoulée est $3\ \mathrm s$. En écrivant $\omega_{\max}T_{\mathrm{eq}}=\pi$, on obtient

$$\boxed{\omega_{\max}=\frac{2\pi}{t_3+t_2-t_1}\simeq1{,}257\ \mathrm{rad\,s^{-1}}}$$

Le second demi-tour utilise la même construction entre $t_4$ et $t_7$. L'attente de $t_3$ à $t_4$ contribue au temps de cycle mais pas à l'angle.

### Q7
> [!INDICATION]
> Avant de calculer, décider lequel des arbres doit tourner le plus vite. Convertir ensuite les radians par seconde en tours par minute.

#### Solution

Le rapport défini par l'énoncé est inférieur à un. Le moteur tourne $107{,}7$ fois plus vite que la manivelle :

$$\omega_{\mathrm{mot,max}}=\frac{\omega_{\max}}{k}\simeq135{,}3\ \mathrm{rad\,s^{-1}}$$

Puisqu'un tour représente $2\pi$ radians, il faut multiplier cette valeur par $60/(2\pi)$ pour obtenir **$N_{\mathrm{mot,max}}\simeq1\,292\ \mathrm{tr\,min^{-1}}$**. Une autre vérification consiste à calculer d'abord la vitesse de la manivelle : $12\ \mathrm{tr\,min^{-1}}$, à multiplier par $107{,}7$.

### III.B — Recherche du couple moteur maximal en vue du dimensionnement de la machine asynchrone

Le calcul est quasi statique : l'accélération des pièces n'intervient pas. L'enjeu est de déterminer le couple sans calculer toutes les réactions de contact.

### Q8
> [!INDICATION]
> Que peut transmettre un contact ponctuel sans frottement ? Réduire chacune des actions à son propre point de contact.

#### Solution

Au premier contact, aucune composante tangentielle n'est transmise et aucun couple de contact n'est appliqué. La force est donc de la forme $N_1\vec x_{11}$. De même, la seconde réaction est portée par $\vec x_{12}$. Dans la notation (résultante ; moment au point de réduction), on a

$$T^{1}_{S_0\to S_1}=(N_1\vec x_{11}\,;\vec 0)_{A_1}$$

$$T^{2}_{S_0\to S_1}=(N_2\vec x_{12}\,;\vec 0)_{A_2}$$

Une force non nulle dont le moment s'annule sur sa droite d'action définit **un glisseur**. C'est le cas de chacune de ces réactions en charge.

### Q9
> [!INDICATION]
> Pour additionner les torseurs, chercher un même point où leurs moments soient faciles à écrire.

#### Solution

Le transport du moment d'une force le long de son support ne le modifie pas. Comme $I$ appartient aux deux normales, le moment en $I$ de chaque action est nul. Le torseur somme réduit en $I$ est donc

$$(N_1\vec x_{11}+N_2\vec x_{12}\,;\vec 0)_I$$

Les deux normales ne sont pas parallèles ; dans la configuration chargée, les forces ne se compensent pas vectoriellement. **La somme est un glisseur de support passant par $I$**, dirigé par la résultante. Il n'est pas nécessaire de connaître $N_1$ et $N_2$ pour déterminer ce point.

### Q10
> [!INDICATION]
> Le pivot en $B$ ne suffit pas, à lui seul, à fixer la direction de l'effort. Isoler la bielle et compter ses actions extérieures.

#### Solution

La bielle n'a pas de poids dans le modèle. Elle subit une action en $D$ et une en $B$, sans moment aux pivots dans le problème plan. L'équilibre de la résultante impose que les forces soient opposées ; l'équilibre du moment impose qu'elles aient le même support. Ce support est nécessairement la droite $(DB)$.

L'action de la bielle sur le chariot s'écrit donc

$$T_{S_2\to S_1}=(\lambda_B\vec x_2\,;\vec 0)_B$$

**La norme demandée est $F_B=|\lambda_B|$**. On garde une composante algébrique $\lambda_B$ tant que le sens de l'effort n'a pas été déterminé.

### Q11
> [!INDICATION]
> Dresser le bilan sur le chariot, bagage et galets inclus. Au point $I$, quelles actions contribuent encore au moment ?

> [!INDICATION]
> Pour la bielle, former le produit vectoriel dans l'ordre « vecteur du point de réduction au point d'application, puis force ».

#### Solution

Les actions extérieures à $S_1$ sont le poids en $G$, l'effort de la bielle en $B$ et les deux réactions des rampes. Ces dernières disparaissent de l'équation des moments en $I$. Le poids est vertical descendant ; son bras de levier signé ne fait donc intervenir que $x_G$. Son moment suivant $\vec z_0$ vaut $-mgx_G$.

Pour la bielle, $\overrightarrow{IB}=L_2\vec x_{12}$, et la projection de $\vec x_{12}\times\vec x_2$ sur $\vec z_0$ vaut $\sin(\alpha_2-\alpha_{12})$. L'équilibre s'écrit

$$L_2\lambda_B\sin(\alpha_2-\alpha_{12})=mgx_G$$

Or $\alpha_2-\alpha_{12}=-105^\circ$ et $x_G>0$. On trouve $\lambda_B<0$ : **le chariot est tiré vers $D$**. En norme,

$$\boxed{F_B=\frac{mgx_G}{L_2\sin(\alpha_{12}-\alpha_2)}}$$

> [!METHODE]
> Prendre les moments au concours de deux réactions inconnues permet de les éliminer toutes les deux, même si ce point n'est pas un pivot du mécanisme.

### Q12
> [!INDICATION]
> Reporter l'effort à l'autre extrémité de la bielle en distinguant bien « sur la bielle » et « par la bielle ». Puis isoler la manivelle.

#### Solution

Sur le chariot, en $B$, la bielle exerce $-F_B\vec x_2$. Sur la manivelle, en $D$, elle exerce donc $+F_B\vec x_2$. Le pivot du bâti en $E$ n'apporte pas de moment suivant $\vec z_0$ en $E$.

Le couple du réducteur intervient directement dans le bilan des moments. Pour l'effort en $D$, le vecteur position est $R\vec x_3$ : sa contribution vaut $RF_B\sin(\alpha_2-\alpha_3)$. La somme des deux moments étant nulle, on obtient bien

$$\boxed{C_{\mathrm{red}}-RF_B\sin(\alpha_3-\alpha_2)=0}$$

### Q13
> [!INDICATION]
> Éliminer $F_B$ entre les deux équilibres. Pour le calcul numérique, utiliser la masse de l'ensemble isolé et non celle du seul bagage.

#### Solution

Le bras de levier de la force sur la manivelle est $R\sin(\alpha_3-\alpha_2)$. En lui appliquant le résultat de Q11 :

$$C_{\mathrm{red}}=mg\,\frac{x_G}{L_2}\,\frac{\sin(\alpha_3-\alpha_2)}{\sin(\alpha_{12}-\alpha_2)}\,R$$

Le poids de l'ensemble est $80\times9{,}81=784{,}8\ \mathrm N$. Avec $x_G/L_2=506/140$ et un angle de $105^\circ$ au dénominateur, l'effort dans la bielle est d'environ $2{,}94\ \mathrm{kN}$. L'angle entre manivelle et bielle est proche d'un angle droit : le bras de levier est presque égal à $0{,}086\ \mathrm m$. Il en résulte **$C_{\mathrm{red}}\simeq252\ \mathrm{N\,m}$**, dans la configuration de couple maximal donnée par le sujet.

### Q14
> [!INDICATION]
> Le réducteur est idéal. Écrire une égalité de puissances plutôt que de mémoriser un rapport de couples.

#### Solution

La puissance que fournit le moteur à l'entrée est celle disponible en sortie :

$$C_m\omega_{\mathrm{mot}}=C_{\mathrm{red}}\omega_r$$

Ainsi $C_m=kC_{\mathrm{red}}$, soit **$2{,}34\ \mathrm{N\,m}$**. Le sens du résultat est cohérent : l'arbre rapide fournit un couple faible, l'arbre lent un couple élevé.

### III.C — Validation du choix de la motorisation du basculeur et détermination des caractéristiques du variateur

Un moteur peut convenir en puissance et exiger néanmoins un dispositif de freinage. C'est pourquoi le signe du tracé à construire est aussi important que sa hauteur.

### Q15
> [!INDICATION]
> Relever vitesse et couple au même instant, chacun avec son axe vertical. Faire le produit au palier avant de tracer les raccordements.

> [!INDICATION]
> Pour deux rampes linéaires partant ensemble de zéro, examiner la puissance à mi-rampe : est-ce la moitié de la puissance de palier ?

#### Solution

Le couple que doit développer la MAS dans le modèle de dimensionnement est le couple signé $C_r$ du diagramme, les effets dynamiques ayant été négligés. La puissance utile à tracer est

$$p(t)=\omega_{\mathrm{mot}}(t)C_r(t)$$

La vitesse de palier est positive aux deux mouvements. Les couples de palier sont opposés. Le niveau de référence est donc $P_0=135{,}3\times2{,}34\simeq316{,}6\ \mathrm W$. Voici le tracé sous forme de tableau, avec des temps en secondes et, pour les raccordements, l'approximation de rampes de couple homologues aux rampes de vitesse :

| Intervalle (s) | $p(t)/P_0$ | Évolution |
|---|---:|---|
| 0 à 0,5 | $(t/0{,}5)^2$ | de 0 à $+1$ |
| 0,5 à 2,5 | $+1$ | palier moteur |
| 2,5 à 3 | $((3-t)/0{,}5)^2$ | de $+1$ à 0 |
| 3 à 5 | 0 | arrêt |
| 5 à 5,5 | $-((t-5)/0{,}5)^2$ | de 0 à $-1$ |
| 5,5 à 7,5 | $-1$ | palier de freinage |
| 7,5 à 8 | $-((8-t)/0{,}5)^2$ | de $-1$ à 0 |

Les paliers et leurs signes proviennent des annotations du document réponse. Si l'on dispose du trait original des rampes de couple, la règle de tracé est, sans hypothèse sur leur forme, le produit point par point.

**Validation :** la puissance utile maximale demandée est d'environ 317 W pour 730 W disponibles au nominal. De plus, le besoin de couple de $2{,}34\ \mathrm{N\,m}$ reste inférieur au couple nominal de $4{,}9\ \mathrm{N\,m}$ et la vitesse demandée reste inférieure à $1\,430\ \mathrm{tr\,min^{-1}}$. Le choix est cohérent avec les hypothèses du sujet.

### Q16
> [!INDICATION]
> Raisonner en puissance mécanique fournie par la machine. Le signe de la vitesse seul ne donne pas le sens du transfert d'énergie.

#### Solution

Entre 0 et 3 s, le produit couple-vitesse est positif lorsque l'arbre tourne. La MAS prélève de l'énergie électrique et fournit du travail au basculeur : **elle est motrice**.

Entre 5 et 8 s, la vitesse reste positive alors que le couple exercé par la MAS est négatif. La machine reçoit du travail du mécanisme et exerce un freinage : **elle fonctionne en génératrice**. Aux extrémités de ces intervalles, l'arrêt de l'arbre annule la puissance mécanique.

### Q17
> [!INDICATION]
> Suivre l'énergie lors du second mouvement jusqu'au bus continu. Distinguer sa réception par le variateur de son éventuel retour au réseau.

#### Solution

Il faut pouvoir imposer des couples des deux signes pour une même vitesse positive. **L'étage côté machine doit donc accepter le fonctionnement moteur et le freinage générateur**, soit deux quadrants mécaniques pour le cycle étudié.

Une réalisation permettant la récupération est la chaîne **réseau triphasé — redresseur actif réversible — bus continu capacitif — onduleur triphasé MLI — MAS**. Pendant le freinage, la puissance revient de la MAS vers le bus puis vers le réseau.

Une autre solution est de garder un **pont de diodes** côté réseau et de placer **un hacheur et une résistance de freinage** sur le bus. Dans ce cas, la puissance revient bien de la machine au variateur, mais elle est dissipée, non rendue au réseau.

> [!PIEGE]
> Le condensateur du bus peut stocker temporairement de l'énergie. À lui seul, il ne constitue pas un moyen d'évacuation répétée de l'énergie de freinage.

## Partie IV — Paramétrage du variateur de vitesse associé à la machine asynchrone du basculeur

### IV.A — Problématique, objectif et démarches d’études

Au palier, la cible est $\Omega_*=135{,}3\ \mathrm{rad\,s^{-1}}$ sur l'arbre de la MAS. Régler la fréquence pour que le **champ tournant** ait exactement cette vitesse ne convient pas : sans différence de vitesse entre le rotor et le champ, le modèle de la MAS ne produit pas le couple demandé.

### IV.B — Détermination des valeurs des paramètres du schéma équivalent d’un enroulement statorique de la MAS

### Q18
> [!INDICATION]
> Interpréter les deux tensions de plaque comme deux tensions entre phases pour deux couplages différents d'une même machine.

#### Solution

Dans le couplage triangle au plus petit niveau de tension de plaque, un enroulement est directement entre deux phases. Sa tension nominale est donc **$230\ \mathrm V$ efficaces**. Sur le réseau de l'énoncé, la tension entre phases vaut $400\ \mathrm V$. En étoile, chaque enroulement reçoit

$$V=\frac{400}{\sqrt{3}}\ \mathrm V\simeq230\ \mathrm V$$

**Il faut coupler le stator en étoile.** C'est cette tension par enroulement, et non 400 V, qui intervient dans le schéma équivalent.

### Q19
> [!INDICATION]
> Lister les premières vitesses synchrones possibles à 50 Hz. En fonctionnement nominal moteur, chercher celle dont la vitesse de plaque est légèrement inférieure.

#### Solution

Avec $p$ paires de pôles, la vitesse synchrone est $60f/p$ en tours par minute. Pour $p=1,2,3$, cela donne respectivement 3 000, 1 500 et $1\,000\ \mathrm{tr\,min^{-1}}$. La valeur $1\,430\ \mathrm{tr\,min^{-1}}$ correspond au fonctionnement légèrement en dessous de $1\,500\ \mathrm{tr\,min^{-1}}$. Le glissement nominal correspondant est $(1\,500-1\,430)/1\,500\simeq4{,}7\,\%$.

Ainsi, **la machine a deux paires de pôles**, soit quatre pôles. Sa vitesse synchrone à 50 Hz est **$N_s=1\,500\ \mathrm{tr\,min^{-1}}$**, soit **$\Omega_s=157{,}1\ \mathrm{rad\,s^{-1}}$**.

### Q20
> [!INDICATION]
> Dans le schéma équivalent, quelle partie de l'impédance consomme de la puissance active ? Ne pas oublier le nombre d'enroulements.

> [!INDICATION]
> Séparer la puissance transmise au rotor et les pertes Joule rotoriques avant de passer de la puissance au couple.

#### Solution

L'impédance par phase a pour partie réelle $R/g$ et pour partie imaginaire $X$. Le carré de la valeur efficace du courant est donc

$$I^2=\frac{V^2}{(R/g)^2+X^2}$$

Aucune perte statorique n'étant prise en compte, la puissance active absorbée par les trois branches est la puissance transmise au rotor :

$$P_{\mathrm{tr}}=3\frac Rg I^2$$

La résistance rotorique réelle ramenée au stator est $R$. Elle représente les pertes Joule $3RI^2$, soit la fraction $g$ de $P_{\mathrm{tr}}$. Le reste est la puissance mécanique utile, puisque les pertes mécaniques sont négligées :

$$C_m\Omega=(1-g)P_{\mathrm{tr}}$$

Mais la vitesse de l'arbre vaut elle-même $(1-g)\Omega_s$. On en déduit $C_m=P_{\mathrm{tr}}/\Omega_s$, relation qui se prolonge au démarrage. En remplaçant le courant :

$$\boxed{C_m=\frac{3V^2}{\Omega_s}\frac{R/g}{(R/g)^2+X^2}}$$

> [!PIEGE]
> $C_m\Omega_s$ est la puissance transmise au rotor ; $C_m\Omega$ est la puissance mécanique. Les confondre revient à effacer les pertes Joule rotoriques.

### Q21
> [!INDICATION]
> Supprimer les divisions par $g$ à l'intérieur de la fraction. Dériver la partie de l'expression qui dépend effectivement du glissement.

#### Solution

Posons $A=3V^2/\Omega_s$, constant à fréquence et tension fixées. La forme équivalente du couple est

$$C_m(g)=A\frac{Rg}{R^2+X^2g^2}$$

Elle présente aussi l'avantage de donner directement $C_m(0)=0$. Sa dérivée est

$$\frac{\mathrm dC_m}{\mathrm dg}=AR\frac{R^2-X^2g^2}{(R^2+X^2g^2)^2}$$

Sur la branche de glissement positif, le couple croît puis décroît : **$g_{\max}=R/X$**. À ce point, $R/g=X$, et la formule de Q20 donne

$$\boxed{C_{\max}=\frac{3V^2}{2\Omega_s X}}$$

Par symétrie impaire, il y a un minimum de couple pour $g=-R/X$. C'est le maximum positif qu'exploite la donnée de plaque.

### Q22
> [!INDICATION]
> Transformer d'abord le rapport de plaque en un couple en newtons-mètres. Utiliser ensuite l'expression au maximum.

#### Solution

Le couple maximal est $2{,}6$ fois le couple nominal, soit $2{,}6\times4{,}9=12{,}74\ \mathrm{N\,m}$. La formule précédente donne

$$X=\frac{3V^2}{2\Omega_s C_{\max}}$$

Avec $V=230\ \mathrm V$ et $\Omega_s=50\pi\ \mathrm{rad\,s^{-1}}$, on obtient **$X\simeq39{,}65\ \Omega$ à 50 Hz**. Ce résultat est une réactance : l'inductance utilisée plus loin est $L=X/(2\pi\times50)\simeq0{,}126\ \mathrm H$.

### Q23
> [!INDICATION]
> Repartir de la définition du glissement et y mettre la vitesse de l'arbre à l'instant du démarrage.

#### Solution

Le champ statorique tourne alors que le rotor est encore immobile. Avec $\Omega=0$, le glissement $(\Omega_s-\Omega)/\Omega_s$ vaut **1**. Dans le schéma par enroulement, $R/g$ devient $R$. Le couple de démarrage est donc

$$\boxed{C_d=\frac{3V^2R}{\Omega_s(R^2+X^2)}}$$

Il ne faut pas appliquer ici l'approximation de faible glissement destinée au voisinage du synchronisme.

### Q24
> [!INDICATION]
> Utiliser le second rapport de couples de la plaque. Après suppression du dénominateur, de quel degré est l'équation en $R$ ?

#### Solution

La valeur de départ est $C_d=1{,}16\times4{,}9=5{,}684\ \mathrm{N\,m}$. À présent $X$ est connu. Multiplions la relation de Q23 par $R^2+X^2$, puis divisons par $C_d$. Avec $H=3V^2/(\Omega_s C_d)$, il reste

$$R^2-HR+X^2=0$$

Ici $H\simeq177{,}75\ \Omega$. Le discriminant est positif et les solutions sont

$$R_\pm=\frac{H\pm\sqrt{H^2-4X^2}}{2}$$

On obtient environ $9{,}34\ \Omega$ et $168{,}4\ \Omega$. Conformément à l'énoncé, **on retient $R\simeq9{,}3\ \Omega$**. Sur la branche utile, une plus petite résistance permet de fournir le couple demandé avec un glissement plus faible, donc une plus petite fraction de la puissance transmise perdue au rotor.

### IV.C — Détermination de l’expression du couple résistant exercé par le mécanisme sur l’arbre de la MAS

### Q25
> [!INDICATION]
> Pour identifier le coefficient d'une loi proportionnelle, lire une paire d'ordonnées au même instant, loin de la vitesse nulle.

#### Solution

Au palier de la figure 15, la vitesse vaut $135{,}3\ \mathrm{rad\,s^{-1}}$ et le couple résistant $2{,}34\ \mathrm{N\,m}$. Dans le modèle $C_r=K_r\omega_{\mathrm{mot}}$, cela impose

$$\boxed{K_r=\frac{2{,}34}{135{,}3}\simeq0{,}0173\ \mathrm{N\,m\,s\,rad^{-1}}}$$

Ce coefficient est **rapporté à l'arbre moteur**. Il modélise la charge pour la portion de cycle étudiée en partie IV ; il ne signifie pas que le poids du chariot est physiquement un frottement visqueux ni que ce même frottement expliquerait la phase génératrice.

### IV.D — Détermination de la valeur de réglage du paramètre fréquence du variateur par résolution simplifiée

### Q26
> [!INDICATION]
> Préciser le signe du couple exercé par la charge sur l'arbre. Écrire le bilan des moments suivant l'axe de rotation.

#### Solution

Toutes les inerties prises en compte sont ramenées à l'arbre de la MAS dans $J_e$. Le moteur applique $C_m$ dans le sens positif choisi, tandis que l'action de la charge sur cet arbre vaut $-C_r$. La dynamique de rotation conduit à

$$J_e\frac{\mathrm d\omega_{\mathrm{mot}}}{\mathrm dt}=C_m-C_r$$

Pendant un palier de vitesse constante, le membre de gauche est nul. **Le point de fonctionnement vérifie $C_m=C_r$** : les couples se compensent, ils ne sont pas nécessairement nuls. La valeur de $J_e$ n'est donc pas nécessaire pour calculer ce point.

### Q27
> [!INDICATION]
> La vitesse mécanique est fixée par le cahier des charges, pas la vitesse synchrone. Écrire le glissement en fonction de la pulsation électrique inconnue.

> [!INDICATION]
> Dans l'approche à tension nominale, éliminer les dénominateurs. Choisir la racine qui reste dans le domaine de l'approximation de faible glissement.

#### Solution

Le couple à équilibrer vaut $C_r=K_r\Omega_*=2{,}34\ \mathrm{N\,m}$. Pour une pulsation électrique $\omega$, le glissement est

$$g=1-\frac{p\Omega_*}{\omega}$$

Avec $V=230\ \mathrm V$ dans la caractéristique simplifiée proposée à ce stade, l'équation de palier est

$$C_r=\frac{3pV^2}{R\omega}\left(1-\frac{p\Omega_*}{\omega}\right)$$

En posant $a=C_r R/(3pV^2)$, on reconnaît $a\omega^2-\omega+p\Omega_*=0$. La bonne racine est la plus petite : quand le couple résistant tend vers zéro, elle tend vers $p\Omega_*$, c'est-à-dire vers le synchronisme à la vitesse souhaitée. On peut la calculer sous la forme

$$\omega=\frac{2p\Omega_*}{1+\sqrt{1-4ap\Omega_*}}$$

Pour $R=9{,}3\ \Omega$ et $p=2$, on obtient **$\omega\simeq275{,}8\ \mathrm{rad\,s^{-1}}$**, soit **$F_{\mathrm{par}}\simeq43{,}90\ \mathrm{Hz}$**. L'autre racine ne correspond ni à un faible glissement ni à la plage du variateur étudiée.

**Influence de l'hypothèse de tension.** Si l'on tient compte dès cette question de la loi $V=K_f\omega/(2\pi)$ explicitée en IV.E, la même approximation de couple donne plutôt

$$\omega=p\Omega_*+\frac{4\pi^2R C_r}{3pK_f^2}$$

Avec le $K_f$ de la question suivante, on trouve $F_{\mathrm{par}}\simeq44{,}14\ \mathrm{Hz}$. Cette distinction permet de comparer ensuite les méthodes à hypothèses identiques.

### IV.E — Détermination de la valeur de réglage du paramètre fréquence du variateur par résolution numérique

On conserve cette fois toute la caractéristique de couple du schéma équivalent. À chaque essai de fréquence, la tension **et** la réactance doivent suivre la fréquence.

### Q28
> [!INDICATION]
> Dans $C_{\max}$, faire apparaître la fréquence deux fois au dénominateur : dans la vitesse du champ et dans la réactance.

#### Solution

Le résultat de Q21 comporte le produit $\Omega_s X$ au dénominateur. Or $\Omega_s=2\pi f/p$ et $X=2\pi fL$. Ainsi,

$$C_{\max}=\frac{3p}{8\pi^2L}\left(\frac Vf\right)^2$$

Faire varier $f$ à rapport $V/f$ constant permet de déplacer la vitesse de synchronisme **sans diminuer la capacité maximale de couple** dans le modèle retenu. Cette propriété suppose que le variateur puisse fournir la tension correspondante.

Au point nominal de l'enroulement :

$$\boxed{K_f=\frac{V_n}{f_n}=\frac{230}{50}\ \mathrm{V\,Hz^{-1}}=4{,}60\ \mathrm{V\,Hz^{-1}}}$$

### Q29
> [!INDICATION]
> Utiliser la forme de Q21, sans $R/g$. Regrouper la fréquence et la vitesse du rotor dans la différence de pulsations qui s'annule au synchronisme.

#### Solution

Notons $d=2\pi f-p\omega_{\mathrm{mot}}$. C'est l'écart de pulsation électrique entre le champ statorique et la rotation du rotor exprimée à l'échelle électrique. Les substitutions utiles sont $g=d/(2\pi f)$ et $gX=Ld$.

Repartons de la caractéristique sous la forme

$$C_m=\frac{3V^2}{\Omega_s}\frac{Rg}{R^2+(gX)^2}$$

Avec $V=K_f f$ et $\Omega_s=2\pi f/p$, les facteurs en $f$ du numérateur se simplifient. On obtient la formule directement programmable :

$$\boxed{C_m(f,\omega_{\mathrm{mot}})=\frac{3pR K_f^2}{4\pi^2}\frac{2\pi f-p\omega_{\mathrm{mot}}}{R^2+L^2(2\pi f-p\omega_{\mathrm{mot}})^2}}$$

> [!METHODE]
> La forme en $d$ reste définie au synchronisme et y donne zéro. Elle évite une division numérique par un glissement nul lorsque l'on trace la courbe complète.

### Q30
> [!INDICATION]
> Identifier la variable de la dichotomie. Est-ce une vitesse pour une fréquence fixée, ou une fréquence pour une vitesse fixée ?

#### Solution

L'inconnue passée à la fonction Python est $F$, en hertz. Pour chaque essai, le moteur est évalué **à la même vitesse cible** $\Omega_*$. On retranche le couple demandé à cette vitesse :

$$\boxed{\texttt{f}(F)=C_m(F,\Omega_*)-K_r\Omega_*}$$

Si ce résidu vaut zéro, il n'y a pas d'accélération à la vitesse cible. Chercher seulement un zéro du couple moteur reviendrait à chercher le synchronisme à vide.

### Q31
> [!INDICATION]
> Réserver `X` à la valeur nominale identifiée à 50 Hz et en déduire `L`. Dans la fonction, utiliser l'inductance constante et la fréquence d'essai.

> [!INDICATION]
> Vérifier que la fonction renvoie un nombre signé, pas le résultat d'un test d'égalité.

#### Solution

Voici le programme correspondant au document réponse. Les valeurs sont entrées en unités SI ; `Kr` est calculé à partir du palier pour éviter un arrondi intermédiaire.

```python
import math

def dichotomie(f, vmin, vmax, epsilon):
    while vmax - vmin >= epsilon:
        vmed = (vmax + vmin) / 2
        if f(vmin) * f(vmed) <= 0:
            vmax = vmed
        else:
            vmin = vmed
    return (vmin + vmax) / 2

V = 230                  # tension nominale par enroulement
p = 2
R = 9.3
X = 39.65                # reactance a 50 Hz
L = X / (2 * math.pi * 50)
omegamot = 135.3
Kr = 2.34 / omegamot
Kf = V / 50

def f(F):
    d = 2 * math.pi * F - p * omegamot
    facteur = 3 * p * R * Kf**2 / (4 * math.pi**2)
    Cm = facteur * d / (R**2 + (L*d)**2)
    Cr = Kr * omegamot
    return Cm - Cr

a = 1
b = 50
epsilon = 0.001
Fpar = dichotomie(f, a, b, epsilon)
print("Fpar = ", Fpar)
```

Le résidu est continu. À 1 Hz, le champ est beaucoup trop lent pour la vitesse cible : le couple moteur calculé est négatif et le résidu aussi. À 50 Hz, le couple fourni à cette même vitesse dépasse le couple demandé. L'intervalle est donc convenablement choisi. À chaque tour de boucle, on conserve une moitié d'intervalle qui encadre un zéro.

### Q32
> [!INDICATION]
> Sur la figure C, distinguer l'abscisse d'intersection des deux courbes et celle à laquelle le couple moteur s'annule. Une seule est directement proportionnelle à la fréquence électrique.

#### Solution

L'intersection donne la vitesse en charge : on doit retrouver $135{,}3\ \mathrm{rad\,s^{-1}}$, pour un couple d'environ $2{,}34\ \mathrm{N\,m}$. À une vitesse un peu supérieure, le couple moteur s'annule. Cette seconde abscisse est $\Omega_s$, car alors $d=0$. Elle est voisine de $138{,}7\ \mathrm{rad\,s^{-1}}$ pour le réglage cherché. La lecture graphique à effectuer est donc $F=p\Omega_s/(2\pi)$, et non $p\Omega_* /(2\pi)$.

La dichotomie chiffre ce que le graphe contrôle. Avec les valeurs de Q31, elle affiche `Fpar =  44.15351104736328`. **Le réglage à retenir est d'environ 44,15 Hz.** Les dernières décimales sont celles du milieu de l'intervalle de dichotomie, pas une précision de la plaque moteur ni de la lecture graphique.

### IV.F — Détermination de la valeur de réglage du paramètre fréquence du variateur par simulation du modèle acausal

### Q33
> [!INDICATION]
> Repérer le côté du réducteur où se trouve l'amortisseur. Écrire la puissance dissipée vue depuis chacun des deux arbres.

#### Solution

Le bloc **Gear Box** doit imposer $\omega_{\mathrm{sortie}}=\omega_{\mathrm{entrée}}/107{,}7$. Le paramètre exprimé en rapport entrée/sortie vaut donc **107,7** ; en convention gain sortie/entrée, ce même réglage s'écrit $1/107{,}7$.

Le coefficient $K_r$ a été identifié avec la vitesse et le couple **du moteur**, tandis que le bloc **Rotational Damper** de la figure 17 agit **après** réduction. Si son coefficient vaut $D$, la puissance qu'il dissipe vaut $D\omega_r^2$. L'équivalence avec la charge ramenée au moteur impose

$$D(k\omega_{\mathrm{mot}})^2=K_r\omega_{\mathrm{mot}}^2$$

On trouve

$$\boxed{D=K_r(107{,}7)^2\simeq201\ \mathrm{N\,m\,s\,rad^{-1}}}$$

> [!PIEGE]
> Le facteur de réduction intervient deux fois : une fois pour transformer le couple, une fois pour transformer la vitesse dont dépend ce couple. Entrer directement $0{,}0173$ dans le bloc de sortie modéliserait une charge beaucoup trop faible.

### Q34
> [!INDICATION]
> Encadrer la vitesse voulue par deux résultats voisins de simulation. Interpoler localement plutôt que de supposer une droite exacte sur toute la plage.

#### Solution

La figure 19 indique environ $131\ \mathrm{rad\,s^{-1}}$ pour 42 Hz et $137\ \mathrm{rad\,s^{-1}}$ pour 44 Hz. La cible est à la fraction $(135{,}3-131)/(137-131)$ de l'intervalle en vitesse. En reportant cette même fraction sur l'intervalle de fréquences :

$$F_{\mathrm{par}}\simeq42+2\frac{135{,}3-131}{137-131}\ \mathrm{Hz}$$

Le résultat de simulation conduit à **environ $43{,}4\ \mathrm{Hz}$**. Il s'agit d'une estimation graphique à partir de valeurs de vitesse arrondies, non d'un réglage déterminé au millième de hertz.

### IV.G — Synthèse des résultats

### Q35
> [!INDICATION]
> Comparer d'abord les résultats dans la même unité, puis rapporter le plus grand écart à la valeur du réglage. Distinguer précision de calcul et pertinence du modèle.

#### Solution

| Méthode | Réglage pour le palier |
|---|---:|
| Partie utile de la caractéristique, tension nominale | 43,90 Hz |
| Caractéristique complète, commande à $V/f$ constant | 44,15 Hz |
| Modèle acausal, interpolation des simulations | environ 43,4 Hz |

Avec la valeur interpolée avant arrondi, l'écart entre simplifié et numérique vaut environ $0{,}25\ \mathrm{Hz}$, celui entre simplifié et simulation environ $0{,}47\ \mathrm{Hz}$, et celui entre numérique et simulation environ $0{,}72\ \mathrm{Hz}$. L'étendue des résultats est donc de l'ordre de **1,7 %** du réglage. Si l'on adopte aussi $V/f$ constant dans le calcul simplifié, celui-ci est à environ $0{,}01\ \mathrm{Hz}$ du calcul numérique : pour cette charge modérée, la linéarisation du couple est bonne.

**L'écart n'est pas préjudiciable au dimensionnement d'un cycle de l'ordre de 8 s.** Il ne faut pas transformer ce constat en garantie chronométrique : pour une spécification stricte, on contrôle sur le mécanisme chargé que l'intégrale de la vitesse de sortie sur chaque mouvement vaut bien $\pi$ dans le temps prévu. Il n'est pas donné de tolérance supplémentaire sur les 8 s.

## Partie V — Conclusions

La simulation du mécanisme complet donne un couple en fonction du temps, là où l'étude du variateur avait utilisé essentiellement un point de palier. Il faut préciser ce que l'on souhaite conserver : le couple maximal admissible, une vitesse instantanée, ou le temps du cycle.

### Q36
> [!INDICATION]
> Séparer le principe du calcul de sa donnée d'entrée. Que devient le glissement si le couple demandé change alors que la fréquence est maintenue ?

#### Solution

**Le principe de calcul n'est pas modifié** : en palier à vitesse constante, la machine doit toujours produire le couple demandé. En revanche, **la loi de charge utilisée pour en déduire la fréquence doit être réexaminée**. Le mécanisme bielle-manivelle n'impose pas nécessairement le même couple à toutes les positions, même lorsque son arbre tourne à la même vitesse.

Pour vérifier une capacité, on peut encore faire le calcul avec le couple maximal défavorable. Mais si la charge réelle est plus faible à une autre position, le glissement y sera plus faible à fréquence donnée ; la vitesse ne sera pas exactement celle calculée au maximum. Pour un palier de vitesse rigoureusement constant, il faut adapter la commande à la charge, par exemple par une régulation de vitesse. Pour un simple objectif de durée, on peut conserver une consigne de palier unique et **vérifier le déplacement effectivement réalisé pendant le cycle**. La figure 20 seule ne fournit pas une nouvelle fréquence chiffrée.

### Q37
> [!INDICATION]
> Distinguer une charge non linéaire mais connue en fonction de la vitesse, et une charge qui dépend aussi de l'angle du mécanisme. Quel calcul répond à chaque difficulté ?

#### Solution

**Résolution numérique.** Si la charge est décrite par une loi non linéaire $C_r(\Omega)$, cette loi peut être évaluée à $\Omega_*$. Il suffit d'utiliser sa valeur dans le résidu $C_m(F,\Omega_*)-C_r(\Omega_*)$. Une recherche de zéro sur la branche utile reste applicable si le résidu est continu et le zéro encadré. La loi peut même provenir d'une table interpolée : il n'est pas nécessaire de savoir inverser analytiquement une caractéristique.

**Modèle acausal.** Si deux positions du chariot conduisent à deux couples différents pour une même vitesse, une seule fonction $C_r(\Omega)$ ne suffit plus. On peut représenter le mécanisme, ou imposer une loi de couple dépendant notamment de sa position, à la place de l'amortisseur linéaire. Le solveur associe équations de la machine, du réducteur, de la charge et des inerties. On fait alors varier la consigne et on observe non seulement un équilibre, mais **les angles parcourus, les écarts de vitesse et le temps du cycle entier**.

## Bilan

- **Compacité :** vérifier le sommet d'une trajectoire sur tout le mouvement. Pour une rotation simple, la longueur d'un rayon peut donner directement l'altitude extrême.
- **Transmission :** l'aire du trapèze donne l'angle ; le choix du point de réduction simplifie la statique ; la conservation de puissance permet de changer d'arbre sans inverser le rapport.
- **Conversion d'énergie :** examiner le signe de $C_m\omega_{\mathrm{mot}}$. Une machine dimensionnée en moteur peut devoir fonctionner en génératrice pendant une autre phase.
- **Réglage :** distinguer vitesse du rotor, vitesse du champ et fréquence électrique. C'est l'intersection des caractéristiques de couples, non la seule vitesse de synchronisme, qui conduit ici à un réglage voisin de **44 Hz**.
- **Validation :** la dichotomie précise le point de fonctionnement d'un modèle ; la simulation du cycle permet de tester si ce modèle et cette consigne satisfont réellement l'exigence temporelle.
