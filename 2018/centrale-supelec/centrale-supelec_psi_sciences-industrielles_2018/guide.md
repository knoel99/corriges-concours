# Centrale-Supélec PSI — Sciences industrielles 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Pourquoi déplacer l'outil plutôt que simplement le fixer à la bonne cote ?** Sur une roue usée, l'épaisseur à enlever varie au cours d'un tour. L'effort de coupe fait donc varier la compression de l'outil. Même si le porte-outil suit exactement sa consigne, la pointe ne reste pas au rayon voulu. Cette distinction entre la position mesurée $z_1$ et la position utile $z_2$ explique toute la partie commande.

| Partie | Travail demandé | Notions à mobiliser |
|---|---|---|
| I, Q1 | Comparer deux gammes de maintenance | Décompte des opérations par rame, voiture et roue |
| II, Q2 à Q16 | Passer du contact roue–rouleaux au choix d'un moteur | Mobilité, roulement sans glissement, inertie ramenée, puissance, vitesse de coupe |
| III, Q17 à Q31 | Limiter l'effet d'une perturbation au point de coupe | Second ordre, résonance, réduction de blocs, Bode, correction PI, recherche sur grille, retard |
| IV, Q32 | Vérifier les exigences | Régime permanent, écart crête à crête, marges sur modèle complet |

**Organisation possible des quatre heures** : 10 min pour la prise de connaissance et Q1, 85 min pour la mécanique, 110 min pour la modélisation et la commande, 35 min pour la synthèse et les vérifications. Les Q5, Q8, Q17, Q19 et Q29 sont de bonnes questions de reprise après un blocage. En revanche, il vaut la peine de soigner le signe du moment de coupe à la Q9 et la réduction des blocs à la Q20 : plusieurs résultats en dépendent.

Les traits de certains diagrammes et les cotes du profil simplifié ne sont pas lisibles dans le texte fourni. Pour les Bode, on donne des éléments de tracé et, lorsque c'est possible, un calcul indépendant des valeurs à lire.

## Partie I — Contexte et étude préliminaire

Une durée annoncée pour « toutes les roues » n'a pas à être multipliée par le nombre de roues. C'est l'unité de répétition de chaque opération qui commande le calcul.

### Q1
> [!INDICATION]
> Faire trois colonnes : opérations par rame, par voiture et par roue. Se demander dans quel état la rame doit être rendue à l'exploitant.

#### Solution

La rame va à la maintenance puis revient. Elle est séparée puis réassemblée. Le temps commun est donc $2(t_1+t_2)=90\ \mathrm{min}$.

Sur le tour classique, le démontage prend 4 h **pour la rame** ; il faut ajouter 4 h de remontage et 10 h d'usinage. D'où :

$$t_{i1}=2(t_1+t_2)+2t_3+t_4=19\ \mathrm h\ 30\ \mathrm{min}.$$

Sur le tour en fosse, on usine six roues par voiture. Après les trois premières on retourne la voiture ; après les trois dernières on la remet dans son orientation initiale. Les six voitures demandent ainsi 36 usinages et 12 retournements :

$$t_{i2}=2(t_1+t_2)+6(6t_5+2t_6)=11\ \mathrm h\ 30\ \mathrm{min}.$$

**Gain : $8\ \mathrm h$, soit $8/19{,}5\simeq41\ \%$.** Le gain porte sur l'immobilisation de la rame entière, le critère pertinent pour le trafic.

## Partie II — Analyse de l'entraînement en rotation d'une roue

### II.A — Description fonctionnelle et structurelle du tour en fosse

La voiture est soulevée et immobilisée. Le rail rétractable libère la zone d'usinage. Ce n'est pas l'essieu qui reçoit directement le couple moteur : deux rouleaux transmettent à la roue des efforts tangentiels.

### II.B — Modélisation du dispositif de mise en rotation d'une roue

On étudie le mécanisme **en configuration de travail**. Le mouvement de levage du support n'est pas une mobilité à ajouter à celles demandées.

### Q2
> [!INDICATION]
> Après regroupement des solides imposé par l'énoncé, dresser la liste des rotations possibles. Un contact qui autorise le glissement empêche-t-il l'une de ces rotations ?

> [!INDICATION]
> Utiliser la relation spatiale entre mobilités, inconnues de liaison et nombre de solides mobiles.

#### Solution

La roue tourne autour de $(O_3,\vec y_0)$ ; le premier rouleau tourne autour de $(O_1,\vec y_0)$ et le second autour de $(O_2,\vec y_0)$. Dans chacun des contacts, une telle rotation donne une vitesse tangente au plan de contact. Elle ne viole donc pas la condition de non-pénétration. Tant qu'on n'interdit pas le glissement, **aucune des trois vitesses angulaires n'est déterminée par les deux autres** : $m=3$.

Un pivot parfait transmet cinq composantes d'action mécanique ; un contact sphère-plan parfait sans frottement transmet une force normale. Il y a donc $15+2=17$ inconnues et $3\times6=18$ équations de dynamique. La relation de structure donne :

$$\boxed{h=17-18+3=2}$$

> [!METHODE]
> Compter les mobilités sur le mouvement réellement possible, puis compter les inconnues dans le modèle de liaison. Déduire directement la mobilité du seul nombre d'équations reviendrait à supposer le mécanisme isostatique.

### Q3
> [!INDICATION]
> Écrire la vitesse de chacun des points matériels qui coïncident en $I_i$, l'un appartenant au rouleau et l'autre à la roue.

> [!INDICATION]
> Distinguer le nombre de relations indépendantes entre vitesses angulaires et le nombre de composantes de force que peut transmettre un contact adhérent.

#### Solution

Les conditions vectorielles sont $\vec V(I_1\in re_1/3)=\vec0$ et $\vec V(I_2\in re_2/3)=\vec0$. Pour les projeter, prendre $\vec x_i=\vec y_0\times\vec z_i$. Du centre du rouleau vers le contact, le rayon est orienté selon $+\vec z_i$ ; du centre de la roue vers ce même contact, il est orienté selon $-\vec z_i$. Les vitesses dans le bâti sont donc opposées en expression :

$$\begin{aligned}
\vec V(I_i\in re_i/0)&=R_{re}\omega_{re_i}\vec x_i,\\
\vec V(I_i\in3/0)&=-R\omega_3\vec x_i.
\end{aligned}$$

En égalant les deux, on a $R_{re}\omega_{re1}=-R\omega_3$, puis $R_{re}\omega_{re2}=-R\omega_3$. Choisir $\omega_3$ fixe toutes les vitesses : **$m'=1$**.

Au point adhérent, aucun des trois déplacements relatifs instantanés n'est libre ; les trois rotations restent libres au sens du modèle local de contact ponctuel. On compte trois inconnues de force par contact. Le degré d'hyperstatisme spatial vaut alors :

$$\boxed{h'=15+2\times3-18+1=4}$$

> [!PIEGE]
> On ajoute deux directions tangentielles de réaction **par contact**, mais on ne trouve qu'une nouvelle équation indépendante entre vitesses **par contact**. La vitesse relative suivant l'axe commun des pivots était déjà nulle.

### Q4
> [!INDICATION]
> Si deux moteurs tournent à la même vitesse, quelle combinaison de leurs couples intervient dans la puissance totale ? Chercher ensuite l'hypothèse qui fixe la répartition.

#### Solution

Si l'on augmente le couple d'un moteur d'une quantité et que l'on retranche la même quantité à l'autre, la puissance motrice totale ne change pas à vitesses égales. L'équation du mouvement commun ne permet donc pas, à elle seule, de distinguer les couples individuels.

En revanche, l'annexe retient explicitement **deux couples égaux**. Avec cette hypothèse, il suffit de calculer le total requis pour connaître chacun d'eux. **Le dimensionnement est possible avec le partage imposé, non avec le seul roulement sans glissement.** L'hyperstatisme interdit de prétendre connaître toutes les réactions à partir des seules équations de dynamique ; il n'interdit pas le calcul d'une puissance globale.

### II.C — Motorisation du dispositif de mise en rotation d'une roue

Dans cette partie, $R$ est le rayon de roulement sur les rouleaux, $R_{re}$ le rayon des rouleaux et $R_c$ le rayon instantané de coupe. Un seul de ces trois rayons varie pendant l'opération.

### Q5
> [!INDICATION]
> Pour chaque terme d'énergie cinétique, partir de l'axe sur lequel l'inertie est déjà donnée. Choisir ensuite une vitesse unique.

#### Solution

Le rotor est caractérisé sur l'arbre moteur. En revanche, le réducteur a déjà été remplacé par une inertie équivalente **sur son arbre de sortie**. Le rouleau et cette inertie sont donc à la même vitesse $\omega_{re}$.

$$T(E_1/0)=\tfrac12J_m\omega_m^2+\tfrac12J_{\rm red}\omega_{re}^2+\tfrac12J_{re}\omega_{re}^2.$$

En substituant $\omega_{re}=k\omega_m$ et en identifiant le coefficient de $\omega_m^2/2$ :

$$\boxed{J_{\rm eq}=J_m+k^2(J_{\rm red}+J_{re})}$$

> [!METHODE]
> Pour ramener une inertie, multiplier par le carré du rapport « vitesse de l'inertie / vitesse de référence ». Ici $k=0{,}1$ : une inertie de sortie est vue cent fois plus petite à l'entrée.

### Q6
> [!INDICATION]
> Isoler une chaîne, sans la roue. L'effort défini dans le sujet est celui du rouleau sur la roue : lequel figure dans le bilan de la chaîne ?

#### Solution

La puissance apportée par la machine est $\mathcal C_m\omega_m$. La réaction de la roue sur le rouleau a pour composante tangentielle $-F_{x1}$. Au point $I_1$, la vitesse du rouleau dans le bâti vaut $R_{re}\omega_{re}\vec x_1$ : la puissance de contact sur le rouleau est donc $-F_{x1}R_{re}\omega_{re}$. La normale est perpendiculaire à cette vitesse et le réducteur est sans pertes.

Le théorème de l'énergie cinétique s'écrit :

$$\frac{\mathrm d}{\mathrm dt}\left(\tfrac12J_{\rm eq}\omega_m^2\right)=\mathcal C_m\omega_m-F_{x1}R_{re}k\omega_m.$$

À la vitesse non nulle de fonctionnement :

$$\boxed{F_{x1}=\frac{\mathcal C_m-J_{\rm eq}\dot\omega_m}{kR_{re}}}$$

À vitesse constante, toute la puissance fournie par la machine est transmise à la roue. À accélération positive, une partie accélère d'abord les pièces de la chaîne elle-même.

### Q7
> [!INDICATION]
> Écrire mentalement le bilan précédent avec l'indice 2 et comparer les termes un par un.

#### Solution

Les deux rapports de transmission, rayons et inerties sont égaux. Le roulement sur la même roue impose aux deux rouleaux des vitesses égales à tout instant, donc également des accélérations égales. Enfin, l'égalité des couples est une hypothèse du modèle. Le membre de droite de la Q6 est identique pour les deux chaînes, d'où **$F_{x1}=F_{x2}$**.

> [!PIEGE]
> La loi de Coulomb en adhérence fournit une **inégalité**. Écrire systématiquement $|F_x|=f|F_z|$ reviendrait à supposer un contact à la limite du glissement, ce que le sujet ne demande pas.

### Q8
> [!INDICATION]
> Composer les deux relations de transmission, l'une par réducteur et l'autre par contact extérieur. La géométrie des rouleaux varie-t-elle ?

#### Solution

La relation de contact est $R\omega_3=-R_{re}\omega_{re}$ ; la relation du réducteur est $\omega_{re}=k\omega_m$. Posons :

$$g=\frac{kR_{re}}R=\frac{0{,}1\times0{,}175}{0{,}47}\simeq0{,}0372.$$

On obtient **$\omega_3=-g\omega_m$**. Le support reste fixe pendant l'étude et $R$ n'est pas le rayon variable de coupe : $g$ est constant. La dérivation donne donc **$\dot\omega_m=-\dot\omega_3/g$**. En valeur absolue, la vitesse et l'accélération moteur sont environ 27 fois celles de la roue.

### Q9
> [!INDICATION]
> Projeter le moment dynamique de la roue sur son axe de pivot. Cela élimine la réaction inconnue du pivot.

> [!INDICATION]
> Pour signer le moment de coupe, prendre à la fois le rayon orienté vers le bas et l'action de **l'outil sur la roue**.

#### Solution

La force tangentielle d'un rouleau s'exerce au bout du bras $-R\vec z_i$ et son moment axial vaut $-RF_{xi}$. La composante suivant $\vec x_0$ de l'effort exercé en $C$ **sur la roue** vaut $-f_{cx}$. Avec un bras radial $-R_c\vec z_0$, son moment axial vaut $+R_cf_{cx}$. Il s'oppose bien à la rotation de la roue puisque $\omega_3<0$.

$$J_3\dot\omega_3=R_cf_{cx}-2RF_{x1}.$$

En résolvant pour $F_{x1}$, puis en revenant à l'arbre moteur par la Q6 :

$$\mathcal C_m=J_{\rm eq}\dot\omega_m+\frac{g}{2}(R_cf_{cx}-J_3\dot\omega_3).$$

Finalement :

$$\boxed{\mathcal C_m=(J_{\rm eq}+J_3g^2/2)\dot\omega_m+(g/2)R_cf_{cx}}$$

> [!METHODE]
> Les deux termes fournissent un contrôle du résultat. Le couple de coupe est ramené par un rapport de vitesse, l'inertie par son carré. Le facteur $1/2$ porte sur la roue commune, pas sur les pièces appartenant à chaque chaîne.

### Q10
> [!INDICATION]
> Séparer, dans le couple, une partie constante et une partie dépendant du rayon de coupe.

#### Solution

Notons $D=(J_{\rm eq}+J_3g^2/2)\dot\omega_m$ et $\alpha=gf_{cx}/2$. Le couple $\mathcal C_m=D+\alpha R_c$ est croissant puisque $\alpha>0$. **Pour la fourniture de couple moteur, le cas défavorable est donc le grand rayon $R_M$** : le bras de levier de l'effort de coupe y est maximal.

Si l'accélération était choisie librement, sans supposer un fonctionnement moteur, le signe du couple devrait être vérifié. Le maximum mathématique de sa valeur absolue est $\max(|D+\alpha R_m|,|D+\alpha R_M|)$. L'accélération constante, à elle seule, ne fixe pas le signe d'un couple de freinage.

### Q11
> [!INDICATION]
> La pointe de l'outil et le point matériel de la roue coïncident dans l'espace, mais n'ont pas la même vitesse. Soustraire leurs vitesses dans le bâti.

#### Solution

Le déplacement axial éventuel de $C$ par rapport à $O_3$ ne contribue pas à sa vitesse due à la rotation, car il est parallèle à $\vec y_0$. Le bras radial de la roue est $-R_c\vec z_0$. On a donc :

$$\vec V(C\in3/0)=\omega_3\vec y_0\times(-R_c\vec z_0)=-R_c\omega_3\vec x_0.$$

L'outil avance à la vitesse $V_f\vec u$. Par composition :

$$\boxed{\vec V(C\in{\rm outil}/3)=V_f\vec u+R_c\omega_3\vec x_0}$$

L'avance est dans le plan méridien, sans composante en $\vec x_0$. La définition de la vitesse de coupe donne donc $V_c=-R_c\omega_3$. **Au petit rayon, la roue tourne plus vite en valeur absolue.**

Les repères de la figure B étant effacés, on peut conserver $r_0=R_c(C_0)$ et $r_1=R_c(C_1)$ :

- si l'outil va du grand rayon au petit, $\omega_{C0}=-V_c/R_M$ puis $\omega_{C1}=-V_c/R_m$ ;
- dans le sens inverse, $\omega_{C0}=-V_c/R_m$ puis $\omega_{C1}=-V_c/R_M$.

Cette écriture permet de poursuivre sans choisir arbitrairement le sens de la passe.

### Q12
> [!INDICATION]
> À quoi correspond l'accélération sur un graphe de vitesse en fonction du temps ? Placer les deux valeurs d'extrémité avant de tracer.

#### Solution

L'accélération angulaire est supposée constante. La vitesse est donc une fonction affine dont l'ordonnée initiale est $\omega_{C0}$ et dont la pente se calcule entre les deux extrémités :

$$\boxed{\omega_3(t)=\omega_{C0}+\frac{\omega_{C1}-\omega_{C0}}{t_1}t}$$

Sur le tracé, marquer $0$ et $t_1$ en abscisse. Placer les deux ordonnées **sous** la ligne de vitesse nulle et relier les points par un segment. Si le rayon diminue, le segment descend : une augmentation de la **vitesse en valeur absolue** correspond ici à une accélération algébrique négative de la roue.

### Q13
> [!INDICATION]
> Une avance par radian multipliée par une vitesse angulaire donne une vitesse linéaire. Passer de cette vitesse à la longueur déjà parcourue.

#### Solution

Le vecteur $\vec u$ est dirigé de $C_0$ vers $C_1$. Comme $\omega_3<0$, la vitesse d'avance $-b\omega_3$ est positive et égale à la dérivée de la distance depuis $C_0$. D'où :

$$l(t)=\int_0^t -b\omega_3(s)\,\mathrm ds.$$

L'intégration de la fonction affine de Q12 donne :

$$\boxed{l(t)=-b\left(\omega_{C0}t+\frac{\omega_{C1}-\omega_{C0}}{2t_1}t^2\right)}$$

Le facteur $1/2$ vient de l'aire du triangle sous la variation linéaire de vitesse. Il sera conservé dans le calcul de la durée totale.

### Q14
> [!INDICATION]
> Calculer la même longueur de deux façons : à partir des projections du segment de profil, puis par l'aire sous la vitesse d'avance.

#### Solution

La projection axiale du segment a pour longueur $e$ ; sa projection radiale a pour longueur $R_M-R_m$. Par Pythagore :

$$L=\| \overrightarrow{C_0C_1}\|=\sqrt{e^2+(R_M-R_m)^2}.$$

La vitesse moyenne pour une rampe est la demi-somme des vitesses extrêmes. En substituant $t=t_1$ dans la Q13, on obtient $L=-bt_1(\omega_{C0}+\omega_{C1})/2$. Donc :

$$\boxed{t_1=-\frac{2\sqrt{e^2+(R_M-R_m)^2}}{b(\omega_{C0}+\omega_{C1})}}$$

Le signe de la somme au dénominateur est négatif. La formule donne la même durée si l'on inverse les extrémités du parcours, ce qui constitue un contrôle simple.

### Q15
> [!INDICATION]
> Remplacer la durée dans la pente de Q12. La différence des vitesses multipliée par leur somme donne une différence de carrés.

#### Solution

En utilisant $L$ pour abréger la longueur du segment :

$$\begin{aligned}
\dot\omega_3&=\frac{\omega_{C1}-\omega_{C0}}{t_1}\\
&=\frac{b}{2L}(\omega_{C0}^2-\omega_{C1}^2)\\
&=\frac{bV_c^2}{2L}\left(\frac{1}{r_0^2}-\frac{1}{r_1^2}\right).
\end{aligned}$$

La transmission inverse le signe de l'accélération. Pour un parcours de $R_M$ à $R_m$ :

$$\boxed{\dot\omega_m=\frac{RbV_c^2}{2kR_{re}L}\left(\frac{1}{R_m^2}-\frac{1}{R_M^2}\right)}$$

Pour le parcours inverse, changer le signe. En mètres et secondes, $b=6{,}37\times10^{-5}\ \mathrm{m\,rad^{-1}}$ et $V_c=6{,}67\ \mathrm{m\,s^{-1}}$. Le coefficient $RbV_c^2/(2kR_{re})$ vaut environ $0{,}0380$ en unités SI. Il reste à diviser par $L$ et à multiplier par la différence des inverses des rayons au carré. **Les valeurs de $R_M$, $R_m$ et $e$ ne sont pas lisibles** ; le rayon $R=0{,}47\ \mathrm m$ ne remplace pas ces trois cotes.

> [!METHODE]
> La rampe est le modèle d'accélération demandé : les vitesses de coupe servent à en fixer les extrémités. En cinématique exacte, imposer simultanément la vitesse de coupe constante et l'avance constante par radian sur un segment incliné ne produirait généralement pas une accélération constante.

### Q16
> [!INDICATION]
> Pour la vitesse de rotation, chercher le plus petit rayon de coupe. Pour la puissance du tableau, distinguer ce que la machine consomme de ce qu'elle fournit à l'arbre.

> [!INDICATION]
> Vérifier séparément couple, vitesse et puissance. À défaut de cote numérique, transformer la vérification en une condition sur la cote manquante.

#### Solution

La vitesse moteur correspondant au rayon $R_c$ est $V_c/(gR_c)$. En utilisant le couple maximal de $22\ \mathrm{N\,m}$ donné par le sujet, on obtient le dimensionnement suivant, avec $R_m$ exprimé en mètres :

$$\begin{aligned}
\omega_{m,\max}&=\frac{V_c}{gR_m}\simeq\frac{179}{R_m}\ \mathrm{rad\,s^{-1}},\\
n_{m,\max}&=\frac{60}{2\pi}\omega_{m,\max}\simeq\frac{1710}{R_m}\ \mathrm{tr\,min^{-1}},\\
P_{\rm dim}&=22\,\omega_{m,\max}\simeq\frac{3{,}94}{R_m}\ \mathrm{kW}.
\end{aligned}$$

Le produit des maxima est une **borne de dimensionnement**. On peut aussi calculer la puissance le long de la passe. En multipliant le couple de Q10 par la vitesse correspondant **au même rayon**, on trouve :

$$P_m(R_c)=\frac{f_{cx}V_c}{2}+D\,\frac{V_c}{gR_c}.$$

Le premier terme, puissance de coupe par machine, est constant et vaut $6{,}67\ \mathrm{kW}$. Le second est la puissance d'accélération. Pour connaître le maximum instantané, prendre la plus grande valeur aux deux extrémités ; on dispose de $D=22-gf_{cx}R_M/2$ en fonctionnement moteur.

- **ME_12_08** : ses $15\ \mathrm{N\,m}$ l'éliminent.
- **ME_10_10** : $22{,}5\ \mathrm{N\,m}$ suffisent, mais il ne fournit que $0{,}8\times10=8\ \mathrm{kW}$. Pour couvrir $P_{\rm dim}$, il faudrait $R_m\geq0{,}492\ \mathrm m$.
- **ME_5_15** : il fournit $25\ \mathrm{N\,m}$ et $12\ \mathrm{kW}$ utiles. La puissance de dimensionnement impose $R_m\geq0{,}328\ \mathrm m$ et la limite de $5000\ \mathrm{tr\,min^{-1}}$ impose $R_m\geq0{,}342\ \mathrm m$.

**Test final du choix constructeur : comparer le petit rayon de la figure B à $0{,}342\ \mathrm m$.** S'il est supérieur à ce seuil, les trois conditions sont satisfaites. Les seuls $22\ \mathrm{N\,m}$ ne permettent pas une vérification numérique de la puissance.

## Partie III — Analyse de la commande du dispositif de mise en translation de l'outil

### III.A — Effet de la déformation de l'outil sur la forme de la roue reprofilée

Le critère porte sur les rayons des enveloppes, non sur la norme du déplacement de la pointe. C'est pourquoi le plus grand déplacement mesuré ne produit pas forcément le plus grand défaut.

### Q17
> [!INDICATION]
> Un déplacement radial s'ajoute directement au rayon. Pour un déplacement tangent, construire le triangle entre le centre de la roue, le point initial et le point décalé.

#### Solution

Dans le premier cas, le déplacement est porté par un rayon. L'écart des enveloppes vaut donc **$\Delta u_1=\Delta z_2=5\ \mu\mathrm m$**.

Dans le second cas, le décalage selon $\vec z_0$ est négligé. La distance du centre au point décalé est alors $\sqrt{R^2+\Delta x_2^2}$. Pour calculer la petite différence sans soustraire deux nombres presque égaux, on peut écrire :

$$\Delta u_2=\frac{\Delta x_2^2}{\sqrt{R^2+\Delta x_2^2}+R}.$$

Le dénominateur est pratiquement $2R$. Avec $\Delta x_2=5\times10^{-4}\ \mathrm m$ et $R=0{,}47\ \mathrm m$, on trouve **$\Delta u_2\simeq0{,}27\ \mu\mathrm m$**. Un déplacement tangentiel cent fois plus grand que le déplacement radial produit ainsi un défaut environ dix-neuf fois plus petit : l'effet tangentiel sur le rayon est **du deuxième ordre**.

### III.B — Analyse d'une solution avec un porte-outil fixé au bâti

Le ressort et l'amortisseur travaillent en parallèle. Leurs forces s'ajoutent et dépendent du même déplacement relatif, ici égal à $z_2$ puisque le support est fixe.

### Q18
> [!INDICATION]
> Écrire la résultante suivant $\vec z_0$ : les deux efforts de rappel s'opposent respectivement au déplacement et à la vitesse.

> [!INDICATION]
> Pour la perturbation sinusoïdale, chercher le maximum du **module** de la souplesse. Distinguer l'amplitude de la sinusoïde et la distance entre ses deux extrêmes.

#### Solution

En l'absence de pesanteur, $m_2\ddot z_2=f_c-\lambda\dot z_2-Kz_2$. La transformation de Laplace, à conditions initiales nulles, donne :

$$S(p)=\frac{1}{m_2p^2+\lambda p+K}=\frac{1/K}{1+2\xi_1 p/\omega_1+(p/\omega_1)^2}.$$

On identifie :

| Paramètre | Expression | Valeur |
|---|---:|---:|
| Souplesse statique | $1/K$ | $3{,}57\times10^{-8}\ \mathrm{m\,N^{-1}}$ |
| Pulsation propre | $\sqrt{K/m_2}$ | $188{,}5\ \mathrm{rad\,s^{-1}}$ |
| Amortissement réduit | $\lambda/(2\sqrt{Km_2})$ | $0{,}0500$ |

**Tracé de Bode.** À basse fréquence, partir de $20\log_{10}(1/K)=-148{,}9\ \mathrm{dB}$ en prenant les valeurs numériques en SI. À $\omega_1$, casser l'asymptote et descendre de $40\ \mathrm{dB}$ par décade. La phase asymptotique passe de $0^\circ$ à $-180^\circ$. Pour le tracé réel, placer $-90^\circ$ à $\omega_1$, et un pic de gain proche de $-129\ \mathrm{dB}$ juste avant cette pulsation : l'amortissement est très faible.

En effet, pour $x=\omega/\omega_1$, le carré du dénominateur du module normalisé est $(1-x^2)^2+4\xi_1^2x^2$. Son minimum à fréquence positive est donné par $x^2=1-2\xi_1^2$. On en déduit :

$$\begin{aligned}
\omega_r&=\omega_1\sqrt{1-2\xi_1^2}\simeq188\ \mathrm{rad\,s^{-1}},\\
z_{2m}&=f_{c1}|S(j\omega_r)|=\frac{f_{c1}}{2K\xi_1\sqrt{1-\xi_1^2}}\simeq35{,}8\ \mu\mathrm m.
\end{aligned}$$

La composante constante $f_{c0}$ décale la moyenne de $f_{c0}/K$. Elle ne compte pas dans l'écart entre les deux enveloppes. Cet écart vaut **$2z_{2m}\simeq71{,}5\ \mu\mathrm m$** : même en ne considérant que le régime périodique établi, les $30\ \mu\mathrm m$ autorisés sont dépassés.

> [!PIEGE]
> La pulsation propre, la pulsation de résonance et la pulsation de coupure d'un asservissement sont trois notions différentes. Ici les deux premières sont proches parce que l'amortissement est faible.

### III.C — Analyse des asservissements du porte-outil

### III.C.1 — Modélisation du mouvement pour la commande

Le porte-outil est désormais mobile. Une même suspension exerce deux efforts opposés sur les deux masses ; le couplage dépend de $z_2-z_1$, et non de $z_2$ seul.

### Q19
> [!INDICATION]
> Regrouper dans chaque équation tous les termes qui dépendent de la position à calculer, puis identifier l'entrée de force et le couplage provenant de l'autre masse.

#### Solution

Notons $D_s(p)=K+\lambda p$ la raideur dynamique de la suspension et $B_i(p)=m_i p^2+D_s(p)$. Les équations dans le domaine de Laplace prennent la forme :

$$\begin{aligned}
Z_1&=\frac{1}{B_1}(F_m+D_s Z_2),\\
Z_2&=\frac{1}{B_2}(F_c+D_s Z_1).
\end{aligned}$$

Sur la figure 11, $H_1$ ramène $Z_2$ à une force au premier sommateur et $H_3$ convertit $Z_1$ en force au second. Les blocs $H_2$ et $H_4$ donnent les déplacements :

$$\boxed{H_1=H_3=K+\lambda p}$$

$$\begin{aligned}
H_2&=\frac{1}{m_1p^2+\lambda p+K},\\
H_4&=\frac{1}{m_2p^2+\lambda p+K}.
\end{aligned}$$

### Q20
> [!INDICATION]
> Substituer la seconde équation de Q19 dans la première. Dans la figure 12, la perturbation est ramenée **avant** le bloc commun $N_2$.

#### Solution

En procédant par substitution plutôt qu'en déplaçant les sommateurs, on évite toute ambiguïté de signe :

$$Z_1=H_2 F_m+H_2H_1H_4F_c+H_2H_1H_4H_3Z_1.$$

Après regroupement, le coefficient de $F_m$ est $N_2$ ; le rapport entre le coefficient de $F_c$ et celui de $F_m$ est $N_1$. Par conséquent :

$$\boxed{N_2=\frac{H_2}{1-H_2H_1H_4H_3},\qquad N_1=H_1H_4}$$

Le signe moins du dénominateur provient d'un **retour mécanique additif**. Il ne faut pas lui appliquer de mémoire la formule d'un retour négatif.

### Q21
> [!INDICATION]
> Garder $K+\lambda p$ sous forme factorisée : un terme carré se simplifie exactement dans le dénominateur.

#### Solution

Avec les notations précédentes, $N_2=B_2/(B_1B_2-D_s^2)$. Le développement utile est :

$$B_1B_2-D_s^2=m_1m_2p^4+(m_1+m_2)p^2D_s.$$

On divise par $m_1m_2$ et on pose $1/\mu=1/m_1+1/m_2$ :

$$N_2=\frac{1}{m_1}\frac{p^2+(\lambda/m_2)p+K/m_2}{p^2[p^2+(\lambda/\mu)p+K/\mu]}.$$

Dans un trinôme écrit avec un coefficient de $p^2$ égal à 1, le coefficient de $p$ vaut $2\xi\omega$ et le terme constant vaut $\omega^2$. On lit donc :

$$\begin{aligned}
A&=1/m_1\simeq1{,}81\times10^{-4}\ \mathrm{kg^{-1}},\\
\omega_1&=\sqrt{K/m_2}, & \xi_1&=\lambda/(2\sqrt{Km_2}),\\
\omega_2&=\sqrt{K/\mu}, & \xi_2&=\lambda/(2\sqrt{K\mu}).
\end{aligned}$$

> [!METHODE]
> Vérification physique : aux basses fréquences, les deux masses se déplacent ensemble et la masse vue par l'actionneur vaut $m_1+m_2$. À très haute fréquence, le porte-outil répond essentiellement avec sa propre masse $m_1$. Les deux limites doivent apparaître dans $p^2N_2$.

### Q22
> [!INDICATION]
> Partir du double intégrateur. Franchir ensuite, par ordre croissant de pulsation, la paire de zéros puis la paire de pôles.

#### Solution

Les pulsations calculées sont $\omega_1=188{,}5$ et $\omega_2=201{,}5\ \mathrm{rad\,s^{-1}}$. Il faut tracer **trois morceaux** :

1. Jusqu'à $\omega_1$, les deux trinômes sont assimilés à leurs constantes. Le module est $1/[(m_1+m_2)\omega^2]$, de pente $-40\ \mathrm{dB/décade}$.
2. Entre les cassures, le trinôme du numérateur est assimilé à $p^2$, celui du dénominateur à $\omega_2^2$. Le module asymptotique est **constant**, $A/\omega_2^2$, soit environ $-167\ \mathrm{dB}$.
3. Au-delà de $\omega_2$, les deux trinômes sont assimilés à $p^2$ et le module est $A/\omega^2$, à nouveau de pente $-40\ \mathrm{dB/décade}$.

Pour la phase par paliers, partir de $-180^\circ$, ajouter $180^\circ$ à $\omega_1$, puis retirer $180^\circ$ à $\omega_2$. Le palier formel à $0^\circ$ est très étroit et hors de l'échelle de phase du document réponse. **La courbe réelle**, elle, est la somme de deux transitions continues superposées à $-180^\circ$ :

$$\arg N_2(j\omega)=-180^\circ+\arg(\omega_1^2-\omega^2+2j\xi_1\omega_1\omega)-\arg(\omega_2^2-\omega^2+2j\xi_2\omega_2\omega).$$

On attend un creux de module suivi d'une remontée, et une bosse de phase atteignant environ $-115^\circ$ vers $195\ \mathrm{rad\,s^{-1}}$. Ce sont les repères pour vérifier la cohérence du dessin original : un pic de phase à $0^\circ$ sur la **courbe réelle** ne serait pas cohérent. L'extraction conserve les axes, non cette courbe.

### Q23
> [!INDICATION]
> Comparer numériquement les coefficients des deux trinômes avant de les simplifier. Regarder spécialement ce qui se passe lorsque leur partie réelle change de signe.

#### Solution

Le rapport des pulsations vaut $\sqrt{1+m_2/m_1}\simeq1{,}069$. Les facteurs d'amortissement sont également proches : $0{,}0500$ au numérateur et $0{,}0535$ au dénominateur. En assimilant le quotient des deux trinômes à 1, on obtient :

$$\boxed{N_{2{\rm app}}=A/p^2}$$

Pour le tracé en deuxième couleur, placer par exemple le point $20\log_{10}(A/200^2)\simeq-166{,}9\ \mathrm{dB}$ à $200\ \mathrm{rad\,s^{-1}}$, puis tracer la droite de pente $-40\ \mathrm{dB/décade}$. La phase est partout $-180^\circ$.

À basse fréquence, le rapport « exact / approché » tend vers $m_1/(m_1+m_2)\simeq0{,}875$, écart de seulement $-1{,}16\ \mathrm{dB}$. À haute fréquence, ce rapport tend vers 1. En revanche, autour des cassures, la soustraction $\omega_i^2-\omega^2$ peut être petite pour un trinôme sans l'être pour l'autre. À $200\ \mathrm{rad\,s^{-1}}$, le modèle exact est environ **$2{,}6\ \mathrm{dB}$ au-dessus** du modèle approché, avec une **avance de phase relative d'environ $58^\circ$**. La simplification fournit un modèle de synthèse, pas une preuve des marges finales.

### Q24
> [!INDICATION]
> Un gain proportionnel positif peut déplacer un diagramme de gain. Que fait-il au diagramme de phase ?

#### Solution

Le modèle approché a deux intégrateurs ; sa phase vaut $-180^\circ$. Le correcteur proportionnel donne une boucle ouverte $AK_p/p^2$ de même phase. Même en choisissant $K_p=\omega_c^2/A$ pour couper exactement à la pulsation demandée, la marge vaut $180^\circ-180^\circ=0^\circ$ au lieu de $60^\circ$.

En boucle fermée, le polynôme caractéristique est $p^2+AK_p$. Pour $K_p>0$, ses racines sont imaginaires pures : la réponse libre oscille sans décroître. **Un simple réglage de gain ne résout donc pas le problème.**

### III.C.2 — Calcul des paramètres des correcteurs de la loi de commande

Avec une boucle de vitesse corrigée par PI, on dispose de trois paramètres. Deux exigences fréquentielles en fixent deux ; le dernier degré de réglage sert à réduire le défaut de coupe.

### Q25
> [!INDICATION]
> Additionner les phases des deux facteurs du numérateur et soustraire celle des trois intégrateurs. À la coupure, convertir la marge prescrite en phase de boucle ouverte.

> [!INDICATION]
> Pour résoudre sans ambiguïté de quadrant, utiliser les angles complémentaires des deux arctangentes positives.

#### Solution

Le facteur $j\omega+1/T_i$ a pour argument $\arctan(\omega T_i)$ ; celui de $j\omega+K_p$ vaut $\arctan(\omega/K_p)$. Le dénominateur donne un déphasage déroulé de $-270^\circ$. Ainsi, en radians :

$$\arg H_{\rm BO}(j\omega)=-3\pi/2+\arctan(\omega T_i)+\arctan(\omega/K_p).$$

La cible est $-120^\circ$ à $\omega_c=200\ \mathrm{rad\,s^{-1}}$. La somme des deux arctangentes doit donc valoir $150^\circ$. Posons $u=K_p/\omega_c$ et $v=1/(\omega_c T_i)$. La somme des angles complémentaires donne $\arctan u+\arctan v=30^\circ$. En prenant la tangente :

$$\frac{u+v}{1-uv}=\frac{1}{\sqrt3}.$$

On tire $v=(1-\sqrt3\,u)/(\sqrt3+u)$, puis :

$$\boxed{T_i=\frac{\sqrt3\,\omega_c+K_p}{\omega_c(\omega_c-\sqrt3 K_p)}}$$

Pour un vrai correcteur de position avec intégration en vitesse, le domaine est $0<K_p<\omega_c/\sqrt3\simeq115{,}5\ \mathrm{s^{-1}}$. Au bord supérieur, $1/T_i$ tend vers zéro.

### Q26
> [!INDICATION]
> À la même pulsation que pour la phase, écrire cette fois la condition sur le gain en échelle linéaire.

#### Solution

Le module du produit est le produit des modules. Celui du dénominateur est $\omega^3$ :

$$|H_{\rm BO}(j\omega)|=\frac{AK_v\sqrt{\omega^2+(1/T_i)^2}\sqrt{\omega^2+K_p^2}}{\omega^3}.$$

La condition « $0\ \mathrm{dB}$ » signifie **module égal à 1**. Elle fixe le gain restant de la boucle de vitesse :

$$\boxed{K_v=\frac{\omega_c^3}{A\sqrt{\omega_c^2+(1/T_i)^2}\sqrt{\omega_c^2+K_p^2}}}$$

Pour un choix donné de $K_p$, calculer d'abord $T_i$ par la phase, puis $K_v$ par le module. Dans cet ordre, on ne dérègle pas la phase en ajustant le gain positif $K_v$.

### Q27
> [!INDICATION]
> À cette étape, le gain de position est fixé. Quelle variable doit parcourir la boucle intérieure, et à quel moment doit-on réinitialiser le maximum ?

#### Solution

Le squelette du document réponse fournit la boucle extérieure `pour i allant de 0 à NKp` et le calcul `kp = i * dKp`. À l'intérieur, on calcule le régulateur de ce candidat. On cherche ensuite la plus forte amplitude par unité de force sur toute la bande échantillonnée :

```python
# Algorithme 1 : à l'intérieur de la boucle sur i
ti = Ti(kp)
kv = Kv(kp)
pic = module_S(0.0, kp, ti, kv)
for j in range(1, Nw + 1):
    w = j * dw
    s = module_S(w, kp, ti, kv)
    if s > pic:
        pic = s
```

`module_S` est la fonction de module admise par l'énoncé ; à $\omega=0$ on prend le gain statique par continuité. Les formules de réglage s'emploient dans leur domaine positif ; si l'on inclut $K_p=0$ comme essai limite demandé par le squelette, on utilise les expressions sans division par $K_p$.

Après la boucle intérieure, `pic` est une valeur de $\lvert S_{K_p}\rvert_{\max}$ **sur la grille**. Si le module croît puis décroît, on peut arrêter au premier recul strict. Un balayage complet ne coûte qu'une évaluation par fréquence et évite de dépendre d'un test d'arrêt.

> [!PIEGE]
> Il y a $N_\omega$ intervalles, donc $N_\omega+1$ valeurs. La dernière pulsation $\omega_{\max}$ fait partie des essais.

### Q28
> [!INDICATION]
> Une fois connu le pire défaut pour un réglage, que faut-il conserver pour pouvoir rendre non seulement le meilleur défaut mais aussi le réglage qui l'a produit ?

#### Solution

On cherche le candidat **le moins mauvais dans son pire cas**. Il faut donc minimiser `pic`, et non mémoriser la fréquence où le module est le plus petit.

Avant la boucle extérieure, initialiser `meilleur = float("inf")`. Après l'algorithme 1, au même niveau que le calcul de `kp`, placer :

```python
# Algorithme 2 : toujours à l'intérieur de la boucle sur i
if pic < meilleur:
    meilleur = pic
    kp_opt = kp
    ti_opt = ti
    kv_opt = kv
```

À la sortie de la boucle sur $i$, le minimum demandé est `meilleur` et le réglage est `(kp_opt, ti_opt, kv_opt)`. Si plusieurs candidats ont la même valeur, le test strict conserve le premier. C'est un optimum discret : sans les pas des grilles, on ne peut pas annoncer les trois valeurs exactes que la simulation du sujet a retenues.

> [!METHODE]
> Pour un problème « minimum d'un maximum », le maximum est réinitialisé pour **chaque candidat**, le minimum une **seule fois pour toute la recherche**.

### III.D — Analyse de l'influence du paramètre $b$

Un déplacement de la pointe agit maintenant deux fois : il modifie la passe actuelle, et sa trace sur la surface modifie la passe un tour plus tard. Cette seconde boucle est distincte des boucles de position et de vitesse.

### Q29
> [!INDICATION]
> Transformer séparément le déplacement actuel et le déplacement retardé, puis tenir compte du signe déjà porté par le sommateur de la figure 16.

#### Solution

À historique nul, un retard pur de durée $\tau$ multiplie la transformée par $e^{-\tau p}$. Ainsi :

$$Q=Q_c-Z_2+e^{-\tau p}Z_2=Q_c-(1-e^{-\tau p})Z_2.$$

Dans le schéma à retour négatif, **$H_r=1-e^{-\tau p}$**. Une translation constante de la pointe se retrouve identique au tour précédent : sa contribution à la différence est bien nulle en régime constant, ce que confirme $H_r(0)=0$.

### Q30
> [!INDICATION]
> Suivre une perturbation tout autour de la boucle de la figure 16. À quelles pulsations retrouve-t-on exactement la même phase après un tour de durée $\tau$ ?

#### Solution

De la quantité de matière à l'effort, le gain est $bK_f$ ; de l'effort à la pointe, la fonction est $S$ ; le retour est $H_r$. Le signe moins est celui du comparateur, non un signe à ajouter au produit :

$$L_b(p)=bK_fS(p)(1-e^{-\tau p}).$$

La factorisation fréquentielle du dernier facteur donne :

$$1-e^{-j\omega\tau}=2j\sin(\omega\tau/2)e^{-j\omega\tau/2}.$$

Son module est $2|\sin(\omega\tau/2)|$. Il s'annule à $\omega_n=2\pi n/\tau$. La perturbation sinusoïdale a alors effectué un nombre entier de périodes pendant le tour de roue : sa valeur actuelle et sa valeur retardée sont identiques.

**Vérification pour le tracé** : avec $\tau=1\ \mathrm s$, les zéros dans la fenêtre commencent à $42\pi\simeq131{,}9\ \mathrm{rad\,s^{-1}}$ et finissent à $82\pi\simeq257{,}6\ \mathrm{rad\,s^{-1}}$. Ils sont régulièrement espacés de $2\pi\ \mathrm{rad\,s^{-1}}$. À chaque encoche, le gain tend vers $-\infty$ en dB ; la phase de part et d'autre change de branche de $180^\circ$. Ce ne sont pas autant de résonances mécaniques.

### Q31
> [!INDICATION]
> Une variation de $b$ ne déplace pas les coupures en phase. Repérer tous les passages sur l'axe réel négatif et garder celui où le module est le plus élevé.

> [!INDICATION]
> Ne pas confondre la limite où une oscillation peut se maintenir et une valeur de fonctionnement qui laisse de la marge.

#### Solution

À partir de la courbe tracée pour $b_0=0{,}05/\pi\ \mathrm{mm\,rad^{-1}}$, relever le gain à chaque passage en phase à $-180^\circ$ modulo $360^\circ$. Soit $G_\pi$ la plus élevée de ces ordonnées en dB. Multiplier $b$ par un facteur $a$ remonte tout le diagramme de gain de $20\log_{10}a$. La limite est donc :

$$b_{\rm crit}=b_0\,10^{-G_\pi/20}.$$

**Reconstitution avec les équations.** Les axes seuls de la figure 17 ne donnent pas $G_\pi$. Pour calculer l'ordre de grandeur, travailler à $Z_c=0$. La loi de commande donne $F_m=-C_zZ_1$, où $C_z=(p+K_p)H_{\rm PI}$. La première équation mécanique devient $(B_1+C_z)Z_1=D_s Z_2$. En la reportant dans la seconde :

$$\boxed{S(p)=\frac{1}{B_2(p)-D_s(p)^2/[B_1(p)+C_z(p)]}}$$

Voici par exemple les fonctions nécessaires à l'évaluation numérique. La variable `u` parcourt les $K_p/\omega_c$ admissibles ; on n'a pas besoin de connaître l'indice exact de l'optimum de Q28 pour estimer l'ordre de grandeur. `boucle_pos` est aussi utilisable à la question suivante.

```python
from math import sqrt
from cmath import exp

def reponses(w, u):
    # w > 0 ; 0 < u < 1/sqrt(3)
    wc = 200.0
    m1, m2 = 5522.0, 788.0
    v = (1 - sqrt(3)*u) / (sqrt(3) + u)
    kp = u * wc
    kv = m1 * wc / sqrt((1 + u*u)*(1 + v*v))
    p = 1j * w
    cz = kv * (p + v*wc) * (p + kp) / p
    ds = 28e6 + 14854*p
    b1, b2 = m1*p*p + ds, m2*p*p + ds
    s = 1 / (b2 - ds*ds/(b1 + cz))
    boucle_pos = cz * b2 / (b1*b2 - ds*ds)
    b0 = 0.05e-3 / 3.141592653589793
    boucle_coupe = b0 * 1.5e9 * s * (1 - exp(-p))
    return s, boucle_pos, boucle_coupe
```

En fréquence, chercher les changements de signe de la partie imaginaire de `boucle_coupe` et ne retenir que les passages de partie réelle **strictement négative**, hors zéros de transmission. Le plus défavorable est voisin de $212\ \mathrm{rad\,s^{-1}}$ : le module est de l'ordre de $0{,}0037$ pour $b_0$. Ce résultat varie peu sur la famille de réglages de Q25–Q26. Il correspond à environ $-49\ \mathrm{dB}$ et donne **$b_{\rm crit}\simeq4{,}3\ \mathrm{mm\,rad^{-1}}$**, valeur calculée, non lue sur l'image.

La valeur de coupe imposée $0{,}2/\pi\ \mathrm{mm\,rad^{-1}}$ ne remonte la courbe de référence que de $20\log_{10}4\simeq12\ \mathrm{dB}$. Il reste donc une marge importante pour **cette boucle de coupe**. À l'inverse, à $b_{\rm crit}$ même, la marge est nulle : cette valeur limite n'est pas compatible avec la recherche d'un bon amortissement.

## Partie IV — Synthèse

Il reste à confronter trois objets différents : la boucle ouverte de position, la réponse de la pointe à une force constante et sa réponse à une force oscillante. Une bonne marge de position ne suffit pas, à elle seule, à prouver une bonne précision de coupe.

### Q32
> [!INDICATION]
> Sur le chronogramme à deux échelons, comparer le dernier palier à la **consigne**. Sur le chronogramme oscillant, comparer le maximum au **minimum** après le transitoire.

> [!INDICATION]
> Pour chaque modèle de position, rechercher les passages effectifs à 0 dB avant de lire la phase. La pulsation de synthèse n'est pas nécessairement une coupure du modèle complet.

#### Solution

**1. Précision statique, figure 19.** Avant l'application de l'effort, la commande doit amener l'outil à $0{,}1\ \mathrm{mm}$. Après l'application de l'effort constant, la vitesse est nulle et le correcteur PI peut maintenir une force motrice constante sans erreur de vitesse. À l'équilibre avec $K_p>0$, le porte-outil est donc à $z_1=z_c$. Mais l'outil est comprimé : l'équation de la seconde masse donne $K(z_2-z_1)=f_{c0}$. Le dernier palier attendu est :

$$z_{2,\infty}=0{,}1\ \mathrm{mm}+\frac{1000}{28\times10^6}\ \mathrm m\simeq0{,}1357\ \mathrm{mm}.$$

**L'erreur est $35{,}7\ \mu\mathrm m$ et non zéro** ; elle respecte le seuil de $40\ \mu\mathrm m$.

**2. Défaut, figure 20.** La valeur moyenne est décalée comme précédemment. En régime établi, la demi-amplitude vaut $f_{c1}|S(j\omega_r)|$. Il faut lire toute l'épaisseur de la bande oscillante, ou la calculer :

$$\Delta u=2f_{c1}\max_\omega |S(j\omega)|.$$

Pour satisfaire $30\ \mu\mathrm m$ avec $100\ \mathrm N$, la souplesse maximale doit être inférieure à $1{,}5\times10^{-7}\ \mathrm{m\,N^{-1}}$. En évaluant la première sortie de `reponses` de la Q31, on trouve un pic voisin de $1{,}46\times10^{-7}\ \mathrm{m\,N^{-1}}$ vers $192\ \mathrm{rad\,s^{-1}}$. On attend donc des extrêmes proches de $0{,}121$ et $0{,}150\ \mathrm{mm}$, soit **un défaut d'environ $29\ \mu\mathrm m$**. Le critère est satisfait avec peu de réserve.

**3. Stabilité, figure 18.** Pour le modèle approché, le couple $(200\ \mathrm{rad\,s^{-1}},60^\circ)$ est obtenu par construction. Pour le modèle complet, la boucle ouverte de position utilisée par l'énoncé est $C_zN_2$, au lieu de $C_zN_{2{\rm app}}$. La seconde sortie de `reponses` permet de reconstituer la lecture : rechercher les changements de signe de $|C_zN_2|-1$, puis calculer $180^\circ+\arg(C_zN_2)$ à chacune de ces pulsations.

| Modèle, traversée | Pulsation estimée en $\mathrm{rad\,s^{-1}}$ | Écart de phase à $-180^\circ$ |
|---|---:|---:|
| Approché, descendante | $200$ | $60^\circ$ |
| Complet, première descendante | environ $151$ à $154$ | environ $53$ à $56^\circ$ |
| Complet, remontée du gain | environ $196$ | environ $125^\circ$ |
| Complet, dernière descendante | environ $242$ à $244$ | environ $70^\circ$ |

Ces fourchettes sont des **estimations par les transferts**, en faisant varier le réglage admissible des Q25–Q26, non des mesures de pixels. La remontée intermédiaire résulte du mode mécanique que l'approximation avait pratiquement compensé. Lire la phase exacte à $200\ \mathrm{rad\,s^{-1}}$ et lui ajouter $180^\circ$ donnerait une fausse marge : le gain exact n'y est pas de 0 dB.

**Décision.** À l'avance imposée de $0{,}2/\pi\ \mathrm{mm\,rad^{-1}}$, la boucle de coupe est loin de sa limite. Les prévisions de défaut et d'erreur statique sont compatibles avec le profil demandé. La commande a également un comportement stable dans le modèle complet. En revanche, **si les cibles de marge et de coupure sont lues comme les égalités strictes inscrites dans le diagramme, leur validation est celle du modèle approché seulement**. Il faut distinguer cette réserve sur la synthèse fréquentielle de la conformité des deux critères portant directement sur le profil.

## Bilan

- **Contacts mécaniques** : écrire l'égalité des vitesses au contact pour relier les rotations. Ne pas en déduire une égalité des couples sans hypothèse de partage.
- **Dimensionnement** : ramener les inerties par des rapports de vitesse au carré et vérifier séparément couple, vitesse et puissance utile. Utiliser le rayon de roulement pour la transmission et le rayon de coupe pour la vitesse de la pointe par rapport à la roue.
- **Défaut de profil** : projeter d'abord le déplacement dans la direction qui modifie le rayon. Distinguer ensuite gain statique, amplitude sinusoïdale et écart crête à crête.
- **Asservissement** : régler sur un modèle simple, puis vérifier sur le modèle complet, surtout si une cassure négligée tombe dans la bande de coupure.
- **Retard d'un tour** : la différence entre deux passages explique les zéros régulièrement espacés ; elle crée une boucle de stabilité distincte de la boucle de position.
