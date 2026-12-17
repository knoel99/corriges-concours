# X-ENS PSI — Physique PSI 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, pose 50 questions sur les lignes de distribution électrique. Les deux parties sont largement indépendantes. La partie A suit le courant, depuis la charge jusqu’à la ligne, pour comprendre les pertes, les compenser et réduire le courant transporté. La partie B construit une analogie entre la corde et une ligne pour interpréter la réflexion et une rupture de câble.

La partie A mobilise les phaseurs, la puissance moyenne, Fourier et les bilans périodiques des convertisseurs. Les Q14, Q22 à Q24 et Q28 à Q29 demandent aussi de traduire une figure ou un chronogramme. Pour la partie B, les outils principaux sont la dynamique locale de la corde, l’équation d’onde, la superposition et le bilan d’énergie. Les signes dépendent du sens choisi pour la traction et le courant.

En travaillant en temps limité, commencez par un ensemble cohérent tel que Q1 à Q15 ou Q36 à Q45. Dans la partie A, le calcul des puissances et celui des moyennes de commutation se prêtent à des réponses courtes et justifiées. Dans la partie B, un schéma de la section de corde fait gagner du temps sur les signes, et les expressions fournies permettent d’aborder Q48 à Q50 même si le bilan de la corde a pris du retard. Cherchez d’abord chaque question, puis utilisez l’indication si le calcul reste bloqué.

## A — Rendement énergétique du réseau

**A I — Puissance perdue dans la ligne**

Les premières questions établissent le modèle à partir duquel on calculera les pertes. Les deux approximations sur la ligne portent sur des phénomènes distincts.

**Rappel de cours.** Le courant a la même intensité en tout point d’une branche série. Une dérivation capacitive reçoit le courant $C\,\mathrm du/\mathrm dt$, même quand l’isolant ne présente aucune fuite de conduction. Dans un fil de section $S$ et de longueur $d$, la résistance en régime uniforme est $\rho d/S$. La valeur efficace compare l’effet thermique d’un courant périodique à celui d’un courant continu.

### Q1

> [!INDICATION]
> Imaginez le schéma d’une ligne réelle en y ajoutant les branches vers l’autre conducteur. Écrivez la loi des nœuds pour un tronçon, puis pour l’ensemble de la ligne.

#### Solution

Dans le modèle de la ligne, la différence entre les courants d’entrée et de sortie alimente principalement les capacités réparties entre les conducteurs et, le cas échéant, les fuites d’isolement. **On peut prendre le même courant aux deux extrémités si ces courants transversaux sont négligeables devant le courant transporté.** Pour une composante sinusoïdale de pulsation $\omega$, la capacité totale $C_\ell$ doit notamment vérifier $\omega C_\ell U\ll I$ lorsque la tension efficace est voisine de $U$ le long de la ligne.

> [!PIEGE]
> Une ligne courte rend vraisemblable un faible retard. À charge très faible, son courant capacitif peut néanmoins être comparable au courant de sortie. Il faut vérifier le rapport des courants.

### Q2

> [!INDICATION]
> Gardez le même courant aux deux extrémités et appliquez la loi des mailles. Comparez l’ordre de grandeur du terme de ligne à celui de la tension imposée.

#### Solution

Si le courant est pratiquement uniforme, la chute de tension provient de l’impédance série des deux conducteurs. **Elle doit rester faible devant la tension d’alimentation.** En régime sinusoïdal, si $Z_\ell$ est l’impédance série totale, la condition s’écrit

$$|Z_\ell|I\ll U_0$$

Pour une ligne résistive, on retrouve $R_\ell I\ll U_0$. Si le courant est déformé, les chutes harmoniques $|Z_\ell(n\omega)|I_n$ doivent rester faibles au total devant la tension fondamentale $U_0$.

### Q3

> [!INDICATION]
> Cherchez le mécanisme microscopique associé à une résistance traversée par un courant, puis additionnez les contributions du fil aller et du fil retour.

#### Solution

Le champ électrique met les porteurs de charge en mouvement. Les interactions microscopiques avec le réseau du conducteur dissipent de l’énergie sous forme thermique. Les fils aller et retour contribuent tous deux à **l’effet Joule**, avec une puissance instantanée totale $R_\ell i(t)^2$.

### Q4

> [!INDICATION]
> Identifiez ce qui est moyenné lorsque vous passez de la puissance instantanée à la puissance perdue moyenne. Demandez-vous quel courant continu produirait le même échauffement.

#### Solution

$I$ est **la valeur efficace** du courant, quel que soit le profil périodique de $i$.

$$\boxed{I=\sqrt{\frac{1}{T}\int_0^T i(t)^2\,\mathrm dt}}$$

> [!METHODE]
> Pour un courant en créneaux, répartissez l’intégrale de $i^2$ par plages de temps. Deux créneaux de signes opposés peuvent annuler la moyenne de $i$ tout en chauffant le conducteur.

### Q5

> [!INDICATION]
> Partez de la résistance d’un fil homogène, puis séparez les propriétés du matériau des paramètres géométriques. Examinez ensuite à quelle hypothèse la fréquence peut faire échec.

#### Solution

Pour deux fils cylindriques identiques de rayon $r$, de résistivité $\rho$ et parcourus par une densité de courant uniforme, la résistance de boucle vaut $2\rho d/(\pi r^2)$. On en déduit

$$\boxed{K=\frac{2\rho}{\pi r^2}}$$

$K$ dépend donc du matériau, de la température par l’intermédiaire de $\rho$, et de la section. Par exemple, doubler le rayon divise $K$ par quatre dans ce modèle. Pour des conducteurs épais ou à fréquence élevée, l’effet de peau et l’effet de proximité modifient la répartition du courant et augmentent la résistance effective par rapport au régime uniforme.

**A II — Le facteur de puissance**

Toute cette sous-partie se traite à une seule fréquence. Choisissez la tension comme référence de phase pour les raisonnements sur la compensation.

**Rappel de cours.** En convention récepteur, la puissance active est la partie réelle de $\underline U\,\underline I^*$ en phaseurs efficaces. Pour la tension prise réelle, le courant en phase fixe la puissance active. La composante en quadrature échange de l’énergie avec la source au cours d’une période et ne fournit aucun travail moyen. L’impédance de la bobine est $j\omega L$ et l’admittance du condensateur est $j\omega C$. Dans un diagramme de Fresnel, multiplier par $j$ fait tourner le phaseur de $\pi/2$ dans le sens direct.

### Q6

> [!INDICATION]
> Raisonnez sur la réponse forcée d’un dipôle décrit par une impédance. Pour la ligne, comparez le temps de parcours du signal à la période du réseau et estimez aussi le courant dérivé par la capacité.

#### Solution

Une installation **linéaire, invariante dans le temps et en régime sinusoïdal forcé** répond à la fréquence de la source. Son impédance complexe fixe l’amplitude et le déphasage du courant. Le réseau européen de basse tension a une fréquence nominale de **50 Hz**, avec **230 V** efficaces entre phase et neutre et **400 V** entre phases.

À 50 Hz, la période vaut $20\ \mathrm{ms}$. Pour une ligne aérienne où la célérité est de l’ordre de $3\times 10^8\ \mathrm{m\,s^{-1}}$, la longueur d’onde est de l’ordre de $6\,000\ \mathrm{km}$. La condition de faible retard $2\pi d/\lambda\ll1$ demande donc $d\ll 10^3\ \mathrm{km}$. Il faut en plus vérifier le courant capacitif de Q1. À 230 V et 50 Hz, ce courant vaut environ $72\ \mathrm{mA}$ par microfarad de capacité totale et doit rester petit devant le courant de charge. La fréquence seule ne fixe donc pas le domaine de validité.

### Q7

> [!INDICATION]
> Exprimez la puissance active et la puissance Joule avec le même courant efficace. Éliminez ensuite le courant en prenant la puissance livrée comme donnée.

#### Solution

La moyenne du produit de la tension et du courant donne $P=U_0 I_0\cos\varphi$. On remplace $I$ par $I_0$ dans $P_L=KdI^2$ et on obtient, pour $P>0$,

$$\boxed{\eta=\frac{1}{1+\dfrac{KdP}{U_0^2\cos^2\varphi}}}$$

> [!PIEGE]
> En utilisant les valeurs de crête de la tension et du courant, la formule de puissance moyenne comporte un facteur $1/2$. Les valeurs efficaces absorbent ce facteur.

### Q8

> [!INDICATION]
> Comparez les effets de la distance, de la puissance appelée et de la tension sur le rapport $P_L/P$. Pour le transport, cherchez comment agir sur la tension de la ligne en conservant celle du récepteur.

#### Solution

Rapprocher la production des usages ou raccourcir le trajet réduit les pertes, proportionnelles à $d$. À tension et déphasage fixés, les pertes croissent comme $P^2$, donc réduire la puissance appelée améliore le rendement de la ligne. Si la puissance totale à livrer est imposée, la répartir sur des lignes parallèles à caractéristiques comparables abaisse le courant de chaque ligne. Le levier principal à puissance et distance imposées est **d’élever la tension de transport**. Le courant est alors divisé par le facteur d’élévation et les pertes Joule par son carré. En alternatif, on élève la tension par transformateur à l’entrée de la ligne et on l’abaisse près des utilisateurs. En continu, il faut des convertisseurs, comme ceux de la partie A IV. La tension de transport est limitée en pratique par l’isolement et les décharges dans l’air.

> [!METHODE]
> Précisez la grandeur maintenue constante avant de comparer les pertes. À même courant, élever la tension augmente la puissance transportée. À même puissance, elle réduit le courant.

### Q9

> [!INDICATION]
> Prenez la tension comme référence et calculez la moyenne du produit tension-courant. Cherchez l’orientation des phaseurs de courant qui annule cette moyenne.

#### Solution

La puissance moyenne reçue par la compensation vaut $P_C=U_0I_C\cos\varphi_C$. **Si $I_C$ est non nul, son courant doit être en quadrature avec la tension**. L’avance et le retard d’un quart de période satisfont tous deux cette condition.

### Q10

> [!INDICATION]
> Distinguez la composante du courant source qui fournit la puissance active et celle que la compensation peut modifier.

> [!INDICATION]
> Dans le plan complexe, représentez les courants de la charge et de la compensation par leurs projections. Cherchez le point le plus proche de l’origine parmi les courants source accessibles.

#### Solution

Avec la tension comme référence de phase, le courant complexe de l’installation a pour partie réelle $P/U_0$ et pour partie imaginaire $(P/U_0)\tan\varphi$. La compensation sans consommation de puissance ne modifie que la partie imaginaire du courant de ligne. **Le rendement est maximal quand cette partie est nulle**, car la norme du courant est alors minimale.

$$\boxed{i_C(t)=-\sqrt{2}\,\frac{P}{U_0}\tan\varphi\,\cos(2\pi f t+\pi/2)}$$

Le courant de ligne efficace est alors $P/U_0$. Le courant de compensation est nul lorsque $\varphi=0$.

> [!METHODE]
> La minimisation revient à réduire la norme d’un vecteur dont la projection horizontale est fixée. Ce raisonnement se réemploie pour une compensation qui absorbe une puissance active connue.

### Q11

> [!INDICATION]
> Cherchez un dipôle passif dont la loi constitutive dérive la tension pour donner le courant. Identifiez ensuite la composante correspondante au courant recherché.

#### Solution

Un **condensateur en parallèle** fournit un courant complexe $\underline I_C=j\omega C U_0$. En l’identifiant au courant déterminé en Q10, on trouve

$$\boxed{C=-\frac{P\tan\varphi}{2\pi f\,U_0^2}}$$

Cette capacité est positive pour une charge inductive. En pratique, une batterie de condensateurs commutables permet d’adapter la compensation à la charge.

### Q12

> [!INDICATION]
> Distinguez les enroulements du stator et l’excitation du rotor. Reliez la vitesse mécanique de rotation à la vitesse de rotation du champ et au nombre de paires de pôles.

#### Solution

La réactance synchrone $X$ est inductive. Les enroulements du stator créent et couplent des flux magnétiques variables, d’où un terme de type $j\omega L$ en régime sinusoïdal. Le module $E$ se règle par le **courant continu d’excitation du rotor**, qui fixe le flux rotorique et donc, à vitesse donnée, l’amplitude de la force électromotrice induite. En régime synchrone le rotor suit le champ tournant du stator. Avec $p$ paires de pôles et une vitesse de rotation $n$ en tours par seconde, la fréquence électrique est $pn=f$.

> [!PIEGE]
> La vitesse synchrone fixe la fréquence électrique. Augmenter le courant d’excitation agit sur le flux, donc sur le module de la force électromotrice, sans changer la fréquence en régime synchrone.

### Q13

> [!INDICATION]
> Écrivez la loi des mailles en convention récepteur. Appliquez-la au courant optimal de Q10 en prenant bien garde à l’effet de deux multiplications successives par $j$.

#### Solution

En convention récepteur, la loi des mailles donne

$$\underline U_D=\underline E+jX\underline I_C$$

À l’optimum sans pertes, $\underline I_C=jB$ avec $B=-(P/U_0)\tan\varphi\geq 0$. Le terme $jX\underline I_C$ est réel négatif ou nul, donc $\underline E$ est réel positif.

$$\boxed{E=U_0-\frac{XP}{U_0}\tan\varphi}$$

### Q14

> [!INDICATION]
> Comparez le rayon qui porte le courant au rayon qui porte $jX\underline I_C$. Repérez l’angle en les comparant aux axes associés.

> [!INDICATION]
> Repartez de la loi des mailles pour choisir l’origine et l’extrémité de chaque vecteur de la construction. Utilisez la Q9 pour placer le courant du moteur sans pertes.

#### Solution

Sur le diagramme de Fresnel, **$\varphi_m$ est l’angle orienté de $\underline U_D$ vers $\underline I_C$**, donc le déphasage du courant de compensation par rapport à la tension. C’est aussi l’angle de l’axe imaginaire positif vers $jX\underline I_C$, ces deux directions ayant tourné de $\pi/2$.

Pour $P_C=0$ et une compensation non nulle à l’optimum, $\underline I_C$ est vertical vers le haut. Tracer $\underline U_D$ horizontal vers la droite depuis l’origine. À partir de sa pointe, prolonger vers la droite d’une longueur $XI_C$ pour placer la pointe de $\underline E$. Le vecteur $jX\underline I_C$ relie la pointe de $\underline E$ à celle de $\underline U_D$ et pointe vers la gauche. **On a $\varphi_m=\pi/2$.** Si le courant est nul, son angle est indéfini et les extrémités de $\underline E$ et $\underline U_D$ coïncident.

> [!METHODE]
> Pour commencer le dessin, placez les deux extrémités de la somme vectorielle. Attachez ensuite le vecteur que vous connaissez en grandeur et en direction de façon à fermer le triangle.

### Q15

> [!INDICATION]
> Fixez la composante en phase du courant du moteur par sa consommation. Annulez ensuite la composante en quadrature totale, puis prenez le module du phaseur de la force électromotrice.

#### Solution

La partie réelle du courant du moteur est $P_C/U_0$. Le courant total réel vaut donc $(P+P_C)/U_0$ et la minimisation de sa norme impose encore d’annuler sa partie imaginaire. Il vient

$$\underline I_C=\frac{P_C}{U_0}-j\frac{P}{U_0}\tan\varphi$$

La relation des phaseurs donne alors

$$\underline E=U_0-\frac{XP}{U_0}\tan\varphi-j\frac{XP_C}{U_0}$$

Le réglage du module à réaliser est

$$\boxed{E=\sqrt{\left(U_0-\frac{XP}{U_0}\tan\varphi\right)^2+\left(\frac{XP_C}{U_0}\right)^2}}$$

> [!PIEGE]
> Le moteur réel ajoute du courant en phase. Sa propre puissance figure donc dans le courant total, même quand le courant réactif de l’installation est intégralement compensé.

**A III — Le facteur de forme**

L’étude du redresseur commence avec une charge à courant quasi constant. Les chemins de conduction déterminent le courant prélevé sur le réseau, puis la tension de la bobine permet de vérifier si ce premier modèle est cohérent.

**Rappel de cours.** Une inductance sous tension finie ne peut subir de saut de courant, de même qu’un condensateur sous courant fini ne peut subir de saut de tension. Une diode idéale passante impose la même tension à son anode et à sa cathode. Bloquée, elle supporte une tension anode-cathode négative. Pour une décomposition de Fourier en valeurs efficaces, le carré de la valeur efficace totale est la somme du carré de la moyenne et des carrés des valeurs efficaces harmoniques.

### Q16

> [!INDICATION]
> Comparez le temps d’évolution de l’état de charge à la durée d’observation d’un chronogramme. Identifiez la propriété de la batterie qui fait varier sa force électromotrice.

#### Solution

La force électromotrice $E_0$ dépend de l’état de charge de l’accumulateur. Celui-ci évolue pendant la recharge, sur une durée grande devant la période du réseau. **Sur quelques périodes, on peut traiter $E_0$ comme une constante.**

### Q17

> [!INDICATION]
> Identifiez ce que le réseau impose et ce que l’inductance rend continu. Reprenez les deux interdictions de commutation associées aux sources idéales.

#### Solution

Oui. Le réseau impose sa tension aux bornes alternatives du pont. Du côté continu, l’inductance impose la continuité du courant de la charge et rend ce courant quasi constant à l’échelle des commutations si elle est assez grande. **Le pont relie ainsi une source de tension à une charge de type source de courant.** Les commutations doivent éviter à la fois le court-circuit du réseau et l’ouverture du chemin du courant inductif.

### Q18

> [!INDICATION]
> Sur une phase, intégrez la loi de la bobine pour relier le battement de courant à $L$. Comparez le battement admissible à la distance entre courant moyen et courant nul.

#### Solution

Dans un état donné du pont, la variation de courant est l’intégrale de $u_L/L$. Augmenter $L$ réduit donc l’ondulation pour les mêmes tensions et durées de conduction. On choisit $L$ de sorte que

$$\boxed{\Delta I_A<I_{Am}}$$

Une échelle de temps $L/R$ grande devant $T/2$ favorise le lissage. Il faut vérifier la condition sur l’ondulation, en particulier si le courant moyen est faible. Elle suppose un point de fonctionnement de courant moyen positif.

> [!METHODE]
> Un premier majorant sur une durée $\Delta t$ est $\Delta t\,\max|u_L|/L$. Il permet d’évaluer si le choix de $L$ est compatible avec le courant minimal recherché.

### Q19

> [!INDICATION]
> Isolez un bras du pont. Examinez séparément ce qui se produirait si les deux interrupteurs de ce bras étaient fermés ou s’ils étaient ouverts.

#### Solution

**Les interrupteurs 1 et 2 sont complémentaires**. La fermeture des deux court-circuite la source de tension et leur ouverture simultanée coupe le courant du côté gauche de la charge. De même, **3 et 4 sont complémentaires** du côté droit, hors instants de commutation.

### Q20

> [!INDICATION]
> Le chemin du courant doit traverser le bras gauche et le bras droit. Comptez les chemins admissibles dans chacun en tenant compte de la contrainte de Q19.

#### Solution

La continuité de $i_A>0$ impose au moins une voie par bras du pont. En fermer deux dans le même bras relierait directement les deux bornes de la source. **Un seul interrupteur par bras conduit, soit exactement deux en régime établi entre commutations.**

> [!PIEGE]
> Le courant du réseau peut être nul alors que le courant de charge reste positif. En roue libre, le courant de charge emprunte deux interrupteurs raccordés au même rail.

### Q21

> [!INDICATION]
> Repérez le sens du courant dans la branche de la charge. Au nœud droit, déduisez dans quel sens le courant doit traverser chaque diode si elle assure le retour.

#### Solution

Notons $p$ et $n$ les rails supérieur et inférieur du pont, $a$ le milieu du bras gauche et $b$ celui du bras droit. Le courant $i_A$ va de $a$ à $b$. Les deux diodes doivent donc permettre au courant de quitter $b$. **La diode 3 a son anode en $b$ et sa cathode en $p$. La diode 4 a son anode en $b$ et sa cathode en $n$.** La diode conductrice est reliée au rail de plus bas potentiel. Elle est donc la 4 si $u_D>0$ et la 3 si $u_D<0$.

### Q22

> [!INDICATION]
> Repérez d’abord les alternances et les intervalles sur lesquels le courant secteur est nul. Cela donne les fenêtres de transfert et de roue libre.

> [!INDICATION]
> Dans chaque fenêtre, imposez la diode passante, puis remontez le sens du courant de charge. Déduisez la tension de 1 de la position du nœud entre 1 et 2.

#### Solution

On prend $t=0$ à la crête positive de $u_D$. Le courant du réseau vaut $+I_{Am}$ au voisinage de cette crête, $-I_{Am}$ au voisinage de la crête négative et zéro dans les phases de roue libre. Le tableau donne le chronogramme de l’interrupteur 1, avec $u_1=V_p-V_a$.

| Tension du réseau | Courant du réseau | Interrupteurs fermés | $u_1$ | $Ri_1$ |
|---|---|---|---|---|
| $u_D>0$ | $+I_{Am}$ | 1 et 4 | $0$ | $RI_{Am}$ |
| $u_D>0$ | $0$ | 2 et 4 | $u_D$ | $0$ |
| $u_D<0$ | $-I_{Am}$ | 2 et 3 | $u_D$ | $0$ |
| $u_D<0$ | $0$ | 1 et 3 | $0$ | $RI_{Am}$ |

Sur une période, les plages de blocage de 1 sont $[t_1,T/4]$, $[t_2,T-t_2]$ et $[3T/4,T-t_1]$, aux instants de commutation près. La symétrie du tracé donne $t_2\simeq T/2-t_1$. Sur ces plages, $u_1$ suit la sinusoïde $u_D$. Sur les autres plages, $Ri_1$ est sur son plateau positif.

> [!METHODE]
> Une table des états permet de reconstruire exactement les deux courbes demandées. Dans chaque colonne de tension, vérifiez le signe de la flèche avant de remplacer un nœud par le potentiel du rail.

### Q23

> [!INDICATION]
> Sur le chronogramme, séparez les instants où la tension de l’interrupteur est nulle de ceux où son courant est nul. Regardez le signe de la tension au blocage.

> [!INDICATION]
> À un front de courant, demandez-vous si l’ouverture serait spontanée pour un dipôle à conduction unidirectionnelle ou s’il faudrait la commander.

#### Solution

Posons $\widehat U=\sqrt 2 U_0$ et $u_*=u_D(t_1)=-u_D(t_2)>0$. Dans le plan $(u_1,i_1)$, le lieu en conduction est le point $(0,I_{Am})$ dans l’approximation de courant constant. Au blocage, il décrit sur l’axe $i_1=0$ les segments $0\leq u_1\leq u_*$ et $-\widehat U\leq u_1\leq-u_*$. La commutation idéale est instantanée.

**L’ouverture doit être commandée alors que le courant est encore positif**, par exemple en $t_1$. Il faut donc un interrupteur commandable au blocage, réalisable par un transistor dans un montage approprié. Le montage doit aussi tenir les deux signes de tension de blocage, par exemple avec une diode en série avec un transistor qui ne bloque pas en inverse.

### Q24

> [!INDICATION]
> Déterminez la tension aux bornes de la charge pour les deux types de chemins du courant. Soustrayez ensuite les tensions du modèle d’accumulateur.

> [!INDICATION]
> Intégrez la tension de la bobine sur la période à partir de la hauteur et de la largeur des sommets visibles. Quelle valeur de l’intégrale la périodicité du courant impose-t-elle ?

#### Solution

Notons $v$ la tension appliquée par le pont à la charge. Le tableau de Q22 donne $v=|u_D|$ durant les impulsions de courant secteur et $v=0$ durant la roue libre. Le chronogramme de $u_L$ s’obtient en abaissant celui de $v$ de la constante $E_0+RI_{Am}$.

$$\boxed{u_L=v-E_0-RI_{Am}}$$

Dans les impulsions, il suit donc les sommets de la sinusoïde redressée. Il présente un plateau à $-E_0-RI_{Am}$ entre les impulsions. Pour une demi-largeur angulaire $\theta=2\pi f t_1$ de chaque impulsion, la moyenne de $v$ vaut

$$\langle v\rangle=\frac{2\widehat U}{\pi}\sin\theta$$

La figure donne environ dix divisions pour $\widehat U$, cinq pour $E_0$ et une pour $RI_{Am}$. La tension aux fronts vaut environ $0{,}60\widehat U$, d’où $\sin\theta\simeq0{,}80$. On obtient $\langle v\rangle\simeq0{,}51\widehat U$ et $\langle u_L\rangle\simeq-0{,}09\widehat U$. **Le courant ne peut donc pas être périodique avec la moyenne tracée**, puisque $\langle u_L\rangle$ devrait être nulle.

À instants de commutation fixés, il faut **diminuer $I_{Am}$** et imposer le bilan moyen

$$\boxed{RI_{Am}=\langle v\rangle-E_0}$$

On rétablit ensuite l’ondulation en résolvant l’équation de la charge en régime périodique et on vérifie que le courant reste positif.

$$L\frac{\mathrm di_A}{\mathrm dt}+Ri_A=v-E_0$$

> [!PIEGE]
> L’approximation $i_A\simeq I_{Am}$ permet de calculer des tensions de premier ordre, mais elle ne dispense pas du bilan volt-seconde. Une petite ondulation périodique a nécessairement une dérivée de moyenne nulle.

### Q25

> [!INDICATION]
> Utilisez la symétrie à une demi-période, puis l’orthogonalité des harmoniques. Quels termes contribuent au produit moyen avec la tension ? Quels termes contribuent au carré moyen du courant ?

#### Solution

Le courant tracé vérifie $i(t+T/2)=-i(t)$, donc il n’a ni composante continue ni harmoniques paires. Ses créneaux produisent des harmoniques impaires au-delà du fondamental. Comme la tension est sinusoïdale, l’orthogonalité des harmoniques donne

$$P=U_0I_1\cos\varphi_1$$

La puissance Joule, en revanche, dépend de tous les harmoniques.

$$P_L=Kd\sum_{n\geq1} I_n^2$$

**À même puissance utile et même facteur de déphasage du fondamental, les harmoniques augmentent les pertes et réduisent le rendement.** Dans le tracé, les impulsions sont centrées sur les crêtes de tension. Le fondamental est donc en phase avec celle-ci.

> [!METHODE]
> Pour quantifier la pénalité harmonique, calculez d’abord le courant efficace de la forme d’onde entière. Comparez-le ensuite à celui du fondamental qui fournit la puissance mesurée.

**A IV — L’élévation de la tension**

On étudie d’abord les deux positions des interrupteurs pour trouver les valeurs moyennes. On revient ensuite aux variations durant une période pour vérifier le modèle et appliquer le gain à la ligne.

**Rappel de cours.** La moyenne de la tension d’une inductance est nulle en régime périodique de courant. La moyenne du courant d’un condensateur est nulle en régime périodique de tension. Cela se déduit en intégrant les lois constitutives sur un cycle. Pour l’ondulation, l’aire sous le chronogramme de tension d’une bobine donne une variation de flux, et celle sous le chronogramme de courant d’un condensateur donne une variation de charge.

### Q26

> [!INDICATION]
> Écrivez les lois de la capacité et de l’inductance. Intégrez sur une période en identifiant les grandeurs qui reprennent exactement leur valeur initiale.

#### Solution

En convention récepteur, $i_C=C\,\mathrm du_C/\mathrm dt$ et $u_{L_e}=L_e\,\mathrm di_e/\mathrm dt$. En régime périodique, $u_C$ et $i_e$ reprennent leur valeur après une période $T_H$. L’intégrale de leur dérivée est donc nulle sur une période.

$$\boxed{\langle i_C\rangle=0}$$

$$\boxed{\langle u_{L_e}\rangle=0}$$

Le même raisonnement donne $\langle u_{L_s}\rangle=0$ et un courant moyen nul dans $C_s$.

### Q27

> [!INDICATION]
> Considérez la durée de chaque état d’interrupteur comme une fenêtre d’observation. Cherchez les temps naturels du réseau réactif actif dans chaque fenêtre et le temps de décharge de la sortie.

> [!INDICATION]
> Pour traduire ces comparaisons en impédances, évaluez les impédances inductives et capacitives à la pulsation de découpage.

#### Solution

**Les durées des deux phases de commutation doivent être courtes devant les temps caractéristiques des circuits correspondants.** Sur chaque phase, les tensions des condensateurs et les courants des inductances varient alors peu. Le premier ordre de leur développement temporel donne des grandeurs affines par morceaux. À la pulsation $\omega_H=2\pi/T_H$, des conditions suffisantes sont

$$|Z_C|\ll |Z_{L_e}|$$

$$|Z_C|\ll |Z_{L_s}|$$

$$|Z_{C_s}|\ll |Z_{L_s}|$$

$$|Z_{C_s}|\ll R_S$$

Un choix conservateur est de prendre $T_H$ très petit devant chacune des durées $\sqrt{L_eC}$, $\sqrt{L_sC}$, $\sqrt{L_sC_s}$ et $R_SC_s$. Ces comparaisons correspondent aux couplages réactifs visibles dans les deux circuits équivalents et au temps de décharge de $C_s$ dans la charge.

> [!PIEGE]
> Une période courte contrôle la variation sur chaque phase. Il reste à comparer le battement obtenu à la moyenne de la grandeur, en particulier si le rapport cyclique approche une extrémité de son domaine.

### Q28

> [!INDICATION]
> Nommez les nœuds avant de simplifier le circuit. Dans chacun des deux états, fusionnez les nœuds reliés par l’interrupteur fermé et effacez la branche de l’interrupteur ouvert.

#### Solution

Soient $A$ la borne positive de la source, $B$ le nœud commun à la borne négative de la source et à la borne positive de la sortie, $D$ la borne négative de la sortie, $M$ et $N$ les bornes haute et basse de $C$. $L_e$ relie $A$ à $M$ et $L_s$ relie $D$ à $N$. La branche de sortie $R_S\parallel C_s$ est entre $B$ et $D$.

| Phase | Identification des nœuds | Boucles du circuit équivalent |
|---|---|---|
| $K_1$ fermé, $K_2$ ouvert | $M=B$ | Source et $L_e$ dans une boucle. $C$, $L_s$ et $R_S\parallel C_s$ dans l’autre. |
| $K_1$ ouvert, $K_2$ fermé | $N=B$ | Source, $L_e$ et $C$ dans une boucle. $L_s$ et $R_S\parallel C_s$ dans l’autre. |

### Q29

> [!INDICATION]
> Déterminez d’abord les potentiels des bornes de $C$ et des bornes de sortie par rapport au point milieu des interrupteurs. Conservez les flèches du schéma pour écrire chaque tension de bobine.

#### Solution

Les polarités du sujet donnent $u_{L_e}=V_A-V_M$, $u_{L_s}=V_D-V_N$ et $u_C=V_M-V_N$. On remplace les tensions d’ondulation faible par leurs valeurs moyennes. Le chronogramme sur une période est alors

| Intervalle | $u_{L_e}$ | $u_{L_s}$ |
|---|---|---|
| $0<t<\alpha T_H$ | $U_{em}$ | $U_{Cm}-U_{sm}$ |
| $\alpha T_H<t<T_H$ | $U_{em}-U_{Cm}$ | $-U_{sm}$ |

> [!METHODE]
> Refaites le calcul en prenant le potentiel de $B$ nul. Les potentiels des deux bornes de sortie se lisent alors directement, ce qui rend les signes du tableau faciles à vérifier.

### Q30

> [!INDICATION]
> Utilisez un bilan volt-seconde pour deux inductances. Éliminez la tension intermédiaire et examinez la dépendance du gain au rapport cyclique.

#### Solution

En annulant la moyenne de chaque tension du tableau, on obtient successivement

$$U_{Cm}=\frac{U_{em}}{1-\alpha}$$

$$U_{sm}=\alpha U_{Cm}$$

Le gain en tension du modèle idéal est donc

$$\boxed{\frac{U_{sm}}{U_{em}}=\frac{\alpha}{1-\alpha}}$$

**Le montage est survolteur pour $\alpha>1/2$**. À $\alpha=1/2$ le gain vaut un, et en dessous il est abaisseur.

### Q31

> [!INDICATION]
> Commencez à la sortie, où le courant moyen du condensateur est connu. Revenez ensuite au condensateur de transfert et faites le bilan des charges reçues durant les deux phases.

#### Solution

Le courant moyen de $C_s$ est nul, d’où $I_{L_s,\mathrm m}=U_{sm}/R_S$. Dans la phase $K_1$, le courant du condensateur $C$ est $-I_{L_s,\mathrm m}$ et dans la phase $K_2$ il est $I_{em}$. Sa moyenne est nulle, d’où

$$(1-\alpha)I_{em}=\alpha I_{L_s,\mathrm m}$$

En remplaçant $I_{L_s,\mathrm m}$, on trouve

$$\boxed{I_{em}=\left(\frac{\alpha}{1-\alpha}\right)^2\frac{U_{em}}{R_S}}$$

Ce résultat exprime aussi la conservation de la puissance moyenne dans l’approximation où la tension de sortie est constante.

> [!PIEGE]
> Les courants moyens d’entrée et de sortie peuvent différer. Chaque courant de phase dans $C$ est pondéré par le temps pendant lequel cette phase dure.

### Q32

> [!INDICATION]
> Demandez-vous quelles décisions de dimensionnement dépendent du maximum et du minimum d’une grandeur autant que de sa valeur moyenne.

#### Solution

Le calcul vérifie que les écarts aux moyennes sont suffisamment faibles pour justifier l’approximation. Il permet aussi de dimensionner les composants, de vérifier les valeurs de crête et de contrôler la qualité du filtrage de sortie. Une ondulation de courant trop forte peut notamment invalider l’hypothèse de conduction continue si les interrupteurs n’admettent qu’un sens de courant.

### Q33

> [!INDICATION]
> Tracez le signe du courant de $C$ sur chaque phase. Entre deux extrema, reliez la variation de tension à la charge algébrique et relisez le facteur deux de la définition.

#### Solution

$C$ se décharge sous le courant $-I_{L_s,\mathrm m}$ durant $\alpha T_H$, puis se recharge sous $I_{em}$ durant $(1-\alpha)T_H$. L’écart crête à crête s’obtient sur la première phase.

$$u_{C,\max}-u_{C,\min}=\frac{\alpha T_H I_{L_s,\mathrm m}}{C}$$

En utilisant $I_{L_s,\mathrm m}=\alpha U_{Cm}/R_S$, il vient

$$\boxed{\Delta u_C=\frac{\alpha^2 T_H}{2R_SC}}$$

> [!PIEGE]
> Le problème définit une demi-ondulation relative. Le calcul à partir de la pente et de la durée fournit d’abord l’écart crête à crête.

### Q34

> [!INDICATION]
> Séparez le trajet en trois étapes, de la source à la ligne puis de la ligne à l’installation. Cherchez deux réglages dont le produit des gains restitue la tension voulue.

#### Solution

**Placer un hacheur réglé à $\alpha>1/2$ avant la ligne**, de façon à élever sa tension et à diminuer le courant pour une puissance donnée. **Placer un second hacheur de même topologie après la ligne**. En négligeant la chute en ligne, un réglage à $1-\alpha$ donne le gain inverse et restitue la tension initiale à l’installation. Si on tient compte de la chute, le rapport cyclique du second hacheur s’ajuste à la tension effectivement reçue.

### Q35

> [!INDICATION]
> Écrivez les pertes de ligne en fonction du courant, puis reliez le changement de courant au gain du premier hacheur pour la même puissance livrée.

> [!INDICATION]
> Exprimez les deux rendements à partir du rapport pertes sur puissance utile. Travaillez avec les fractions exactes données par les pourcentages avant d’estimer le rapport cyclique.

#### Solution

L’égalité imprimée $P_L=U_0 I$ est incohérente avec la figure et le rendement donné. À partir de la tension de l’installation, $U_0 I$ représente la puissance utile. La tension de chute à utiliser dans la puissance dissipée est $KdI$. On conserve donc $P_L=KdI^2$ et le rendement initial.

À puissance utile fixée, les hacheurs idéaux et l’approximation de faible chute donnent $I'=I(1-\alpha)/\alpha$. Il vient

$$\boxed{\eta'=\frac{1}{1+\dfrac{1-\eta}{\eta}\left(\dfrac{1-\alpha}{\alpha}\right)^2}}$$

Pour $\eta=0{,}99$ et $\eta'=0{,}9999$, les rapports pertes sur puissance utile sont respectivement $1/99$ et $1/9999$. On en déduit

$$\left(\frac{1-\alpha}{\alpha}\right)^2=\frac{1}{101}$$

$$\boxed{\alpha=\frac{\sqrt{101}}{1+\sqrt{101}}}$$

$$\alpha\simeq0{,}91$$

> [!METHODE]
> Travailler avec $P_L/P$ permet de comparer deux rendements élevés sans assimiler $1-\eta$ à $P_L/P$. Ici cette distinction donne un facteur de gain $\sqrt{101}$ au lieu de 10.

## B — Incident dans les lignes

**B I — Analogie avec la corde vibrante**

**B I A — Généralités sur la corde vibrante**

On obtient une équation d’onde locale avant de traiter la réflexion à une extrémité. Gardez la convention de traction choisie au départ pour tout le bilan énergétique.

**Rappel de cours.** Dans une onde harmonique, fixer la phase $\omega t-kx$ permet de suivre une crête. Une condition au bord est une contrainte à satisfaire à tout instant. On l’impose à la somme des ondes dans le cas d’une réflexion, et la superposition reste valide dans le modèle linéaire.

### Q36

> [!INDICATION]
> Isolez mentalement la partie droite de la corde par une coupure. Identifiez le sens dans lequel la partie gauche la tire et projetez la tangente au premier ordre.

#### Solution

On considère une corde homogène, parfaitement souple et initialement horizontale, tendue sous la force $T_0$. On néglige le poids dans le mouvement étudié, les frottements et le déplacement longitudinal au premier ordre. Les déformations sont faibles, en particulier $|\partial_x y|\ll1$. La traction est tangente à la corde et sa norme est uniforme et égale à $T_0$ à l’ordre linéaire.

On définit $\vec T(x,t)$ comme **la force exercée à travers la section d’abscisse $x$ par la partie gauche de la corde sur la partie droite**. Cette force pointe vers la gauche. Avec $y_x=\partial_x y$,

$$\vec T(x,t)\simeq -T_0(\vec e_x+y_x\vec e_y)$$

$$\boxed{T_y=-T_0 y_x}$$

> [!PIEGE]
> Inverser la traction revient à changer le signe de $T_y$. Si l’on adopte cette convention, il faut aussi changer le signe dans l’expression de la puissance orientée pour garder le sens du transfert.

### Q37

> [!INDICATION]
> Appliquez le principe fondamental de la dynamique à une tranche. Donnez aux deux efforts le bon sens avant de remplacer leur différence par une dérivée spatiale.

#### Solution

Sur l’élément $[x,x+\mathrm dx]$, la résultante verticale vaut $T_y(x,t)-T_y(x+\mathrm dx,t)$. La masse de l’élément vaut $\mu\,\mathrm dx$. Le principe fondamental de la dynamique donne

$$\mu y_{tt}=-\partial_xT_y$$

Avec Q36, on obtient l’équation et la célérité de propagation.

$$\boxed{y_{tt}=c^2 y_{xx}}$$

$$\boxed{c=\sqrt{\frac{T_0}{\mu}}}$$

### Q38

> [!INDICATION]
> Faites agir les dérivées sur l’exponentielle complexe. Choisissez ensuite une pulsation positive et suivez une crête pour interpréter le signe de $k$.

#### Solution

En remplaçant $y$ par $Y_0e^{j(\omega t-kx)}$ dans l’équation d’onde, on obtient

$$\boxed{\omega^2=c^2k^2}$$

Les amplitudes complexes de $T_y$ et de $y_t$ valent respectivement $jkT_0Y_0$ et $j\omega Y_0$ au facteur de phase près. Pour $\omega>0$ et $k\ne 0$,

$$\frac{T_y}{y_t}=\frac{kT_0}{\omega}$$

$$\boxed{Z=\operatorname{sgn}(k)\sqrt{\mu T_0}}$$

Pour $k>0$, la phase constante se déplace vers les $x$ croissants. Pour $k<0$, elle se déplace vers les $x$ décroissants et l’impédance signée change de signe.

### Q39

> [!INDICATION]
> Partez des définitions de vitesse de phase et de vitesse de groupe. Dérivez la dispersion séparément sur chacun des deux domaines de signe de $k$.

#### Solution

Sur une branche de dispersion à $\omega>0$, on a $\omega=c|k|$. La vitesse de phase est le rapport $\omega/k$ et la vitesse de groupe est la dérivée $\mathrm d\omega/\mathrm dk$. Il vient

$$\boxed{v_\varphi=\operatorname{sgn}(k)c}$$

$$\boxed{v_g=\operatorname{sgn}(k)c}$$

La vitesse de phase est celle des points de phase constante et la vitesse de groupe celle de l’enveloppe d’un paquet. **La corde idéale est non dispersive**. Un paquet se propageant dans un seul sens conserve sa forme et transporte son énergie dans ce sens à la célérité $c$.

> [!PIEGE]
> Sur la branche $k<0$, la pente de $\omega(k)$ est négative. Gardez le signe lors de l’interprétation de la vitesse de groupe.

### Q40

> [!INDICATION]
> Imposez un mouvement vers les $x$ décroissants à la phase de l’onde réfléchie. Utilisez la condition en $x=0$ à tout instant pour déterminer ce qu’elle impose au facteur temporel.

#### Solution

L’onde réfléchie se propage vers les $x$ décroissants et a donc un vecteur d’onde opposé à celui de l’onde incidente.

$$\boxed{y_r(x,t)=Y_r e^{j(\omega t+kx)}}$$

Le support est fixe et la condition $y(0,t)=0$ doit être vérifiée à tout instant. La composante réfléchie qui annule la sinusoïde incidente en $x=0$ doit avoir sa pulsation.

### Q41

> [!INDICATION]
> À quelle somme d’amplitudes se réduit la condition au bord ? Combinez ensuite les exponentielles spatiales et cherchez où le déplacement s’annule pour tout temps.

#### Solution

La condition à l’extrémité s’écrit $(Y_i+Y_r)e^{j\omega t}=0$. Il vient

$$\boxed{r=-1}$$

Par superposition, pour $x<0$,

$$\boxed{y(x,t)=-2jY_i\sin(kx)e^{j\omega t}}$$

**C’est une onde stationnaire**, avec des nœuds aux abscisses $x=m\pi/k$ appartenant à la corde.

**B I B — Analyse énergétique**

La tranche de corde est déformable. Il faut tenir compte des puissances aux deux extrémités et de l’énergie stockée par la déformation.

**Rappel de cours.** Une énergie linéique s’exprime en joules par mètre. Sa dérivée temporelle a la même dimension que la dérivée spatiale d’une puissance. Le bilan pourra donc être lu comme la variation de l’énergie d’une tranche sous l’effet de la différence entre le flux entrant à gauche et le flux sortant à droite.

### Q42

> [!INDICATION]
> Calculez la puissance extérieure sur chaque face comme le produit de l’effort et de la vitesse locale. Leur différence porte sur un produit de deux fonctions.

> [!INDICATION]
> Comparez ce bilan au bilan obtenu en multipliant l’équation locale de la dynamique par la vitesse. Identifiez le terme dû au gradient de vitesse.

#### Solution

On pose $v=y_t$. La puissance des tractions extérieures sur la tranche est $T_y(x,t)v(x,t)-T_y(x+\mathrm dx,t)v(x+\mathrm dx,t)$. Sa valeur au premier ordre est $-\partial_x(T_yv)\,\mathrm dx$. Le théorème de la puissance cinétique, avec la puissance intérieure $p_i\,\mathrm dx$, donne donc

$$\partial_t e_c=-\partial_x(T_y v)+p_i$$

Par ailleurs, en multipliant l’équation de la dynamique de Q37 par $v$, on obtient

$$\partial_t e_c=-v\,\partial_x T_y$$

On compare ces deux relations et on développe la dérivée du produit.

$$\boxed{p_i=-T_0\,y_x\,y_{xt}}$$

> [!METHODE]
> Le terme d’effort intérieur apparaît en développant la dérivée du produit entre traction et vitesse. Ce calcul distingue le transfert à travers la frontière du stockage à l’intérieur.

### Q43

> [!INDICATION]
> Reconnaissez dans le produit trouvé la dérivée temporelle d’un carré. Choisissez la configuration de référence de l’énergie de déformation.

#### Solution

Le résultat de Q42 s’écrit $p_i=-\partial_t e_p$, avec une énergie potentielle linéique dont on fixe la référence à zéro pour la corde droite.

$$\boxed{e_p=\frac{T_0}{2}\left(\frac{\partial y}{\partial x}\right)^2}$$

### Q44

> [!INDICATION]
> Additionnez les bilans d’énergie cinétique et de déformation. Interprétez la dérivée spatiale comme le bilan des puissances à gauche et à droite d’une tranche.

#### Solution

On remplace $p_i$ par $-\partial_t e_p$ dans le bilan de Q42. En posant $P=T_y y_t$, on trouve

$$\boxed{\partial_t(e_c+e_p)=-\partial_xP}$$

$P$ est **le flux de puissance à travers une section**, orienté vers les $x$ croissants. Il joue le rôle du flux du vecteur de Poynting à travers une section. L’équation est une loi locale de conservation de l’énergie, analogue au bilan de Poynting sans dissipation. L’absence de terme de pertes correspond à la corde idéale sans frottement.

### Q45

> [!INDICATION]
> Prenez d’abord la partie réelle du déplacement, puis dérivez. Réduisez les produits trigonométriques pour distinguer le facteur spatial du facteur temporel.

> [!INDICATION]
> Pour les zéros permanents, cherchez les positions qui annulent le facteur spatial à elles seules. Reliez leur espacement au nombre d’onde.

#### Solution

Posons $A=|Y_i|$ en amplitude de crête, et $\theta=\omega t+\arg Y_i$. La partie réelle de la solution de Q41 vaut

$$y(x,t)=2A\sin(kx)\sin\theta$$

En multipliant $y_t$ par $T_y=-T_0 y_x$, on trouve

$$\boxed{P(x,t)=-T_0 k\omega A^2\sin(2kx)\sin(2\theta)}$$

$$\boxed{\langle P(x,t)\rangle=0}$$

$P$ s’annule à tout instant pour $x=m\pi/(2k)$, avec $m$ entier et $x$ sur la corde. Il s’agit des nœuds ou des ventres de déplacement. Deux de ces points successifs sont séparés de **$\lambda/4$**.

> [!PIEGE]
> La puissance instantanée est un produit de grandeurs réelles. Prenez les parties réelles avant de multiplier et ne confondez pas un flux moyen nul avec un flux instantané identiquement nul.

**B II — Section de la ligne**

L’analogie repose sur la forme des équations locales et sur la puissance. Elle permet de distinguer une charge adaptée, une extrémité ouverte et l’impédance mesurée à une certaine distance du bout de la ligne.

**Rappel de cours.** Dans un modèle sans pertes, les éléments série et parallèle stockent de l’énergie. Une inductance stocke une énergie proportionnelle au carré du courant et un condensateur au carré de la tension. La célérité et l’impédance caractéristique proviennent des paramètres linéiques, tandis que l’impédance d’entrée dépend aussi de la longueur et de la terminaison.

### Q46

> [!INDICATION]
> Réduisez les produits et quotients de henrys et de farads en ohms et en secondes. Gardez le facteur par unité de longueur dans les deux paramètres.

#### Solution

L’inductance linéique $\Lambda$ s’exprime en $\mathrm{H\,m^{-1}}$ et la capacité linéique $\Gamma$ en $\mathrm{F\,m^{-1}}$. Comme $\mathrm H=\Omega\,\mathrm s$ et $\mathrm F=\mathrm s/\Omega$, $Z_C$ s’exprime en ohms et $c$ en mètres par seconde. Leurs dimensions fondamentales sont

$$\boxed{\operatorname{dim}(Z_C)=\mathsf M\mathsf L^2\mathsf T^{-3}\mathsf I^{-2}}$$

$$\boxed{\operatorname{dim}(c)=\mathsf L\mathsf T^{-1}}$$

### Q47

> [!INDICATION]
> Écrivez les deux lois de Kirchhoff sur la cellule, puis passez à la limite quand sa taille tend vers zéro.

> [!INDICATION]
> Mettez les équations de la corde et de la ligne côte à côte. Choisissez les correspondances de sorte que le produit effort-vitesse se transforme en puissance électrique orientée.

#### Solution

Pour la cellule de longueur $\mathrm dx$, la loi des mailles sur l’inductance série et la loi des nœuds au condensateur transversal donnent, à la limite continue,

$$\partial_x u=-\Lambda\partial_t i$$

$$\partial_x i=-\Gamma\partial_t u$$

Pour la corde, l’équation de la dynamique donne $\partial_x T_y=-\mu\partial_t y_t$ et la dérivation de la relation $T_y=-T_0y_x$ donne $\partial_x y_t=-T_0^{-1}\partial_t T_y$. L’analogie qui associe la traction à la tension électrique est donc

| Corde | Ligne |
|---|---|
| Vitesse transverse $y_t$ | Courant $i$ |
| Traction transverse $T_y$ | Tension $u$ |
| Pente $y_x=-T_y/T_0$ | $-\Gamma u$ |
| Tension mécanique $T_0$ | Inverse de la capacité linéique $1/\Gamma$ |
| Masse linéique $\mu$ | Inductance linéique $\Lambda$ |
| Énergie cinétique linéique $e_c$ | Énergie magnétique linéique $\Lambda i^2/2$ |
| Énergie potentielle linéique $e_p$ | Énergie électrique linéique $\Gamma u^2/2$ |
| Puissance transférée $P$ | Puissance orientée $ui$ |

Le signe de la puissance est ainsi conservé par l’analogie, et le rapport $T_y/y_t$ correspond à $u/i$.

> [!METHODE]
> Utilisez les signes des flux en dernier contrôle du tableau. Une traction dirigée selon la convention de Q36 et une vitesse donnent un produit comparable à $ui$.

### Q48

> [!INDICATION]
> Examinez le rapport de l’amplitude réfléchie sur l’amplitude incidente. Quel facteur peut l’annuler en tout point, indépendamment de la position ?

#### Solution

L’installation doit annuler l’onde réfléchie. Le coefficient de réflexion en tension donné dans l’énoncé s’annule si et seulement si

$$\boxed{Z_D=Z_C}$$

L’installation est alors **adaptée à la ligne**. Seule subsiste l’onde qui progresse vers l’installation.

### Q49

> [!INDICATION]
> Traduisez la rupture par une condition sur le courant au bout du tronçon alimenté. Cherchez la forme spatiale de la tension en prenant l’origine de phase spatiale à la rupture.

> [!INDICATION]
> Utilisez la tension imposée par la source pour déterminer la constante d’amplitude. Vérifiez si vous manipulez des phaseurs efficaces ou des amplitudes de crête.

#### Solution

La rupture impose $I(a)=0$, donc une réflexion totale avec coefficient de tension $+1$. Les deux contributions en tension coïncident en $a$. Leur superposition donne

$$U(x)=U(a)\cos[k(a-x)]$$

La relation $\partial_x U=-j\omega\Lambda I$ donne

$$I(x)=j\frac{U(a)}{Z_C}\sin[k(a-x)]$$

Avec les amplitudes de crête définies par le retour réel de $U(x)e^{j\omega t}$, la source impose $U(0)=\sqrt{2}U_0$. Pour $\cos(ka)\ne0$, il vient

$$\boxed{I(0)=j\frac{\sqrt{2}U_0}{Z_C}\tan(ka)}$$

$$\boxed{U(a)=\frac{\sqrt{2}U_0}{\cos(ka)}}$$

En phaseurs efficaces, les deux résultats sont divisés par $\sqrt{2}$.

> [!PIEGE]
> Une rupture impose un nœud de courant au bout de la ligne. La tension à ce même point peut être grande, puisque les deux contributions se superposent en phase.

### Q50

> [!INDICATION]
> Évaluez le déphasage accumulé sur un quart de longueur d’onde. Examinez à la fois le rapport tension-courant à l’entrée et la compatibilité avec la tension qu’y impose la source.

#### Solution

Pour $a=\lambda/4$, on a $ka=\pi/2$. Le tronçon à extrémité ouverte présente l’impédance d’entrée

$$Z_{\mathrm{entrée}}=-jZ_C\cot(ka)$$

**Elle est nulle à un quart d’onde.** Le circuit ouvert à l’extrémité se comporte donc comme un court-circuit à l’entrée. La relation de Q49 impose alors $U(0)=0$ pour toute valeur finie de $U(a)$, ce qui est incompatible avec une source idéale de tension sinusoïdale non nulle. **Le modèle idéal n’a pas de régime sinusoïdal permanent fini à cette longueur.** Au voisinage de l’accord, le modèle prédit de fortes valeurs du courant à l’entrée et de la tension au bout de la ligne. Les pertes et l’impédance de la source limitent ces valeurs dans une ligne réelle.

> [!METHODE]
> À la résonance idéale, vérifiez les conditions aux limites avant de conclure à une valeur du courant. Une expression qui diverge quand on s’approche de l’accord signale ici l’incompatibilité du régime harmonique fini à l’accord.

## Bilan

- **Puissance et rendement.** Identifiez d’abord les grandeurs fixées au point d’utilisation. La puissance active en régime sinusoïdal fixe une projection du courant efficace. La compensation agit sur l’autre projection. Pour un courant déformé, utilisez l’orthogonalité de Fourier pour séparer les composantes contribuant à la puissance active et celles qui ajoutent des pertes Joule.
- **Convertisseurs.** Dessinez un circuit équivalent par état et repérez les conventions de tension et de courant. Les moyennes des tensions inductives et des courants capacitifs sont nulles en régime périodique. Les mêmes lois, intégrées sur une phase, donnent la différence entre deux extrema et aident à contrôler la continuité de conduction.
- **Ondes et énergie.** Choisissez l’orientation des efforts et du flux avant de passer au calcul. Appliquez les conditions aux limites aux grandeurs réellement imposées, le déplacement à un appui de corde et le courant à une coupure de ligne. Une réflexion complète crée deux composantes progressives opposées dont la superposition peut être stationnaire.
- **Questions à refaire.** Q10 et Q15 pour la construction de Fresnel. Q22 à Q25 pour le passage des états du pont au spectre. Q26 à Q33 pour associer circuit, valeurs moyennes et ondulations. Q42 à Q45 pour passer de la dynamique à la conservation locale. Q47 à Q50 pour distinguer impédance caractéristique, impédance de la charge et impédance d’entrée.

Pour vérifier un calcul sans machine, revenez à un ordre de grandeur. Les rapports de Q24 sont directement lisibles sur le quadrillage et le facteur de gain en Q35 est proche de 10. Les vérifications de signe sont tout aussi discriminantes. Une moyenne de tension inductive non nulle indique que le courant dérive. Une impédance purement imaginaire en régime harmonique indique un échange réversible d’énergie.
