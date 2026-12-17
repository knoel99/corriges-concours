# X-ENS PSI — Physique PSI 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, traite de la distribution filaire de l’énergie électrique. La partie A étudie les pertes Joule, la compensation d’une charge inductive, les harmoniques produites par un redresseur et l’élévation de la tension continue par hachage. La partie B établit l’équation d’une corde vibrante et son bilan d’énergie, puis utilise l’analogie avec la ligne pour étudier la rupture d’un câble.

## A — Rendement énergétique du réseau

**A I — Puissance perdue dans la ligne**

### Q1

#### Solution

Dans le modèle de la ligne, la différence entre les courants d’entrée et de sortie alimente principalement les capacités réparties entre les conducteurs et, le cas échéant, les fuites d’isolement. **On peut prendre le même courant aux deux extrémités si ces courants transversaux sont négligeables devant le courant transporté.** Pour une composante sinusoïdale de pulsation $\omega$, la capacité totale $C_\ell$ doit notamment vérifier $\omega C_\ell U\ll I$ lorsque la tension efficace est voisine de $U$ le long de la ligne.

### Q2

#### Solution

Si le courant est pratiquement uniforme, la chute de tension provient de l’impédance série des deux conducteurs. **Elle doit rester faible devant la tension d’alimentation.** En régime sinusoïdal, si $Z_\ell$ est l’impédance série totale, la condition s’écrit

$$|Z_\ell|I\ll U_0$$

Pour une ligne résistive, on retrouve $R_\ell I\ll U_0$. Si le courant est déformé, les chutes harmoniques $|Z_\ell(n\omega)|I_n$ doivent rester faibles au total devant la tension fondamentale $U_0$.

### Q3

#### Solution

Le champ électrique met les porteurs de charge en mouvement. Les interactions microscopiques avec le réseau du conducteur dissipent de l’énergie sous forme thermique. Les fils aller et retour contribuent tous deux à **l’effet Joule**, avec une puissance instantanée totale $R_\ell i(t)^2$.

### Q4

#### Solution

$I$ est **la valeur efficace** du courant, quel que soit le profil périodique de $i$.

$$\boxed{I=\sqrt{\frac{1}{T}\int_0^T i(t)^2\,\mathrm dt}}$$

### Q5

#### Solution

Pour deux fils cylindriques identiques de rayon $r$, de résistivité $\rho$ et parcourus par une densité de courant uniforme, la résistance de boucle vaut $2\rho d/(\pi r^2)$. On en déduit

$$\boxed{K=\frac{2\rho}{\pi r^2}}$$

$K$ dépend donc du matériau, de la température par l’intermédiaire de $\rho$, et de la section. Par exemple, doubler le rayon divise $K$ par quatre dans ce modèle. Pour des conducteurs épais ou à fréquence élevée, l’effet de peau et l’effet de proximité modifient la répartition du courant et augmentent la résistance effective par rapport au régime uniforme.

**A II — Le facteur de puissance**

### Q6

#### Solution

Une installation **linéaire, invariante dans le temps et en régime sinusoïdal forcé** répond à la fréquence de la source. Son impédance complexe fixe l’amplitude et le déphasage du courant. Le réseau européen de basse tension a une fréquence nominale de **50 Hz**, avec **230 V** efficaces entre phase et neutre et **400 V** entre phases.

À 50 Hz, la période vaut $20\ \mathrm{ms}$. Pour une ligne aérienne où la célérité est de l’ordre de $3\times 10^8\ \mathrm{m\,s^{-1}}$, la longueur d’onde est de l’ordre de $6\,000\ \mathrm{km}$. La condition de faible retard $2\pi d/\lambda\ll1$ demande donc $d\ll 10^3\ \mathrm{km}$. Il faut en plus vérifier le courant capacitif de Q1. À 230 V et 50 Hz, ce courant vaut environ $72\ \mathrm{mA}$ par microfarad de capacité totale et doit rester petit devant le courant de charge. La fréquence seule ne fixe donc pas le domaine de validité.

### Q7

#### Solution

La moyenne du produit de la tension et du courant donne $P=U_0 I_0\cos\varphi$. On remplace $I$ par $I_0$ dans $P_L=KdI^2$ et on obtient, pour $P>0$,

$$\boxed{\eta=\frac{1}{1+\dfrac{KdP}{U_0^2\cos^2\varphi}}}$$

### Q8

#### Solution

Rapprocher la production des usages ou raccourcir le trajet réduit les pertes, proportionnelles à $d$. À tension et déphasage fixés, les pertes croissent comme $P^2$, donc réduire la puissance appelée améliore le rendement de la ligne. Si la puissance totale à livrer est imposée, la répartir sur des lignes parallèles à caractéristiques comparables abaisse le courant de chaque ligne. Le levier principal à puissance et distance imposées est **d’élever la tension de transport**. Le courant est alors divisé par le facteur d’élévation et les pertes Joule par son carré. En alternatif, on élève la tension par transformateur à l’entrée de la ligne et on l’abaisse près des utilisateurs. En continu, il faut des convertisseurs, comme ceux de la partie A IV. La tension de transport est limitée en pratique par l’isolement et les décharges dans l’air.

### Q9

#### Solution

La puissance moyenne reçue par la compensation vaut $P_C=U_0I_C\cos\varphi_C$. **Si $I_C$ est non nul, son courant doit être en quadrature avec la tension**. L’avance et le retard d’un quart de période satisfont tous deux cette condition.

### Q10

#### Solution

Avec la tension comme référence de phase, le courant complexe de l’installation a pour partie réelle $P/U_0$ et pour partie imaginaire $(P/U_0)\tan\varphi$. La compensation sans consommation de puissance ne modifie que la partie imaginaire du courant de ligne. **Le rendement est maximal quand cette partie est nulle**, car la norme du courant est alors minimale.

$$\boxed{i_C(t)=-\sqrt{2}\,\frac{P}{U_0}\tan\varphi\,\cos(2\pi f t+\pi/2)}$$

Le courant de ligne efficace est alors $P/U_0$. Le courant de compensation est nul lorsque $\varphi=0$.

### Q11

#### Solution

Un **condensateur en parallèle** fournit un courant complexe $\underline I_C=j\omega C U_0$. En l’identifiant au courant déterminé en Q10, on trouve

$$\boxed{C=-\frac{P\tan\varphi}{2\pi f\,U_0^2}}$$

Cette capacité est positive pour une charge inductive. En pratique, une batterie de condensateurs commutables permet d’adapter la compensation à la charge.

### Q12

#### Solution

La réactance synchrone $X$ est inductive. Les enroulements du stator créent et couplent des flux magnétiques variables, d’où un terme de type $j\omega L$ en régime sinusoïdal. Le module $E$ se règle par le **courant continu d’excitation du rotor**, qui fixe le flux rotorique et donc, à vitesse donnée, l’amplitude de la force électromotrice induite. En régime synchrone le rotor suit le champ tournant du stator. Avec $p$ paires de pôles et une vitesse de rotation $n$ en tours par seconde, la fréquence électrique est $pn=f$.

### Q13

#### Solution

En convention récepteur, la loi des mailles donne

$$\underline U_D=\underline E+jX\underline I_C$$

À l’optimum sans pertes, $\underline I_C=jB$ avec $B=-(P/U_0)\tan\varphi\geq 0$. Le terme $jX\underline I_C$ est réel négatif ou nul, donc $\underline E$ est réel positif.

$$\boxed{E=U_0-\frac{XP}{U_0}\tan\varphi}$$

### Q14

#### Solution

Sur le diagramme de Fresnel, **$\varphi_m$ est l’angle orienté de $\underline U_D$ vers $\underline I_C$**, donc le déphasage du courant de compensation par rapport à la tension. C’est aussi l’angle de l’axe imaginaire positif vers $jX\underline I_C$, ces deux directions ayant tourné de $\pi/2$.

Pour $P_C=0$ et une compensation non nulle à l’optimum, $\underline I_C$ est vertical vers le haut. Tracer $\underline U_D$ horizontal vers la droite depuis l’origine. À partir de sa pointe, prolonger vers la droite d’une longueur $XI_C$ pour placer la pointe de $\underline E$. Le vecteur $jX\underline I_C$ relie la pointe de $\underline E$ à celle de $\underline U_D$ et pointe vers la gauche. **On a $\varphi_m=\pi/2$.** Si le courant est nul, son angle est indéfini et les extrémités de $\underline E$ et $\underline U_D$ coïncident.

### Q15

#### Solution

La partie réelle du courant du moteur est $P_C/U_0$. Le courant total réel vaut donc $(P+P_C)/U_0$ et la minimisation de sa norme impose encore d’annuler sa partie imaginaire. Il vient

$$\underline I_C=\frac{P_C}{U_0}-j\frac{P}{U_0}\tan\varphi$$

La relation des phaseurs donne alors

$$\underline E=U_0-\frac{XP}{U_0}\tan\varphi-j\frac{XP_C}{U_0}$$

Le réglage du module à réaliser est

$$\boxed{E=\sqrt{\left(U_0-\frac{XP}{U_0}\tan\varphi\right)^2+\left(\frac{XP_C}{U_0}\right)^2}}$$

**A III — Le facteur de forme**

### Q16

#### Solution

La force électromotrice $E_0$ dépend de l’état de charge de l’accumulateur. Celui-ci évolue pendant la recharge, sur une durée grande devant la période du réseau. **Sur quelques périodes, on peut traiter $E_0$ comme une constante.**

### Q17

#### Solution

Oui. Le réseau impose sa tension aux bornes alternatives du pont. Du côté continu, l’inductance impose la continuité du courant de la charge et rend ce courant quasi constant à l’échelle des commutations si elle est assez grande. **Le pont relie ainsi une source de tension à une charge de type source de courant.** Les commutations doivent éviter à la fois le court-circuit du réseau et l’ouverture du chemin du courant inductif.

### Q18

#### Solution

Dans un état donné du pont, la variation de courant est l’intégrale de $u_L/L$. Augmenter $L$ réduit donc l’ondulation pour les mêmes tensions et durées de conduction. On choisit $L$ de sorte que

$$\boxed{\Delta I_A<I_{Am}}$$

Une échelle de temps $L/R$ grande devant $T/2$ favorise le lissage. Il faut vérifier la condition sur l’ondulation, en particulier si le courant moyen est faible. Elle suppose un point de fonctionnement de courant moyen positif.

### Q19

#### Solution

**Les interrupteurs 1 et 2 sont complémentaires**. La fermeture des deux court-circuite la source de tension et leur ouverture simultanée coupe le courant du côté gauche de la charge. De même, **3 et 4 sont complémentaires** du côté droit, hors instants de commutation.

### Q20

#### Solution

La continuité de $i_A>0$ impose au moins une voie par bras du pont. En fermer deux dans le même bras relierait directement les deux bornes de la source. **Un seul interrupteur par bras conduit, soit exactement deux en régime établi entre commutations.**

### Q21

#### Solution

Notons $p$ et $n$ les rails supérieur et inférieur du pont, $a$ le milieu du bras gauche et $b$ celui du bras droit. Le courant $i_A$ va de $a$ à $b$. Les deux diodes doivent donc permettre au courant de quitter $b$. **La diode 3 a son anode en $b$ et sa cathode en $p$. La diode 4 a son anode en $b$ et sa cathode en $n$.** La diode conductrice est reliée au rail de plus bas potentiel. Elle est donc la 4 si $u_D>0$ et la 3 si $u_D<0$.

### Q22

#### Solution

On prend $t=0$ à la crête positive de $u_D$. Le courant du réseau vaut $+I_{Am}$ au voisinage de cette crête, $-I_{Am}$ au voisinage de la crête négative et zéro dans les phases de roue libre. Le tableau donne le chronogramme de l’interrupteur 1, avec $u_1=V_p-V_a$.

| Tension du réseau | Courant du réseau | Interrupteurs fermés | $u_1$ | $Ri_1$ |
|---|---|---|---|---|
| $u_D>0$ | $+I_{Am}$ | 1 et 4 | $0$ | $RI_{Am}$ |
| $u_D>0$ | $0$ | 2 et 4 | $u_D$ | $0$ |
| $u_D<0$ | $-I_{Am}$ | 2 et 3 | $u_D$ | $0$ |
| $u_D<0$ | $0$ | 1 et 3 | $0$ | $RI_{Am}$ |

Sur une période, les plages de blocage de 1 sont $[t_1,T/4]$, $[t_2,T-t_2]$ et $[3T/4,T-t_1]$, aux instants de commutation près. La symétrie du tracé donne $t_2\simeq T/2-t_1$. Sur ces plages, $u_1$ suit la sinusoïde $u_D$. Sur les autres plages, $Ri_1$ est sur son plateau positif.

### Q23

#### Solution

Posons $\widehat U=\sqrt 2 U_0$ et $u_*=u_D(t_1)=-u_D(t_2)>0$. Dans le plan $(u_1,i_1)$, le lieu en conduction est le point $(0,I_{Am})$ dans l’approximation de courant constant. Au blocage, il décrit sur l’axe $i_1=0$ les segments $0\leq u_1\leq u_*$ et $-\widehat U\leq u_1\leq-u_*$. La commutation idéale est instantanée.

**L’ouverture doit être commandée alors que le courant est encore positif**, par exemple en $t_1$. Il faut donc un interrupteur commandable au blocage, réalisable par un transistor dans un montage approprié. Le montage doit aussi tenir les deux signes de tension de blocage, par exemple avec une diode en série avec un transistor qui ne bloque pas en inverse.

### Q24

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

### Q25

#### Solution

Le courant tracé vérifie $i(t+T/2)=-i(t)$, donc il n’a ni composante continue ni harmoniques paires. Ses créneaux produisent des harmoniques impaires au-delà du fondamental. Comme la tension est sinusoïdale, l’orthogonalité des harmoniques donne

$$P=U_0I_1\cos\varphi_1$$

La puissance Joule, en revanche, dépend de tous les harmoniques.

$$P_L=Kd\sum_{n\geq1} I_n^2$$

**À même puissance utile et même facteur de déphasage du fondamental, les harmoniques augmentent les pertes et réduisent le rendement.** Dans le tracé, les impulsions sont centrées sur les crêtes de tension. Le fondamental est donc en phase avec celle-ci.

**A IV — L’élévation de la tension**

### Q26

#### Solution

En convention récepteur, $i_C=C\,\mathrm du_C/\mathrm dt$ et $u_{L_e}=L_e\,\mathrm di_e/\mathrm dt$. En régime périodique, $u_C$ et $i_e$ reprennent leur valeur après une période $T_H$. L’intégrale de leur dérivée est donc nulle sur une période.

$$\boxed{\langle i_C\rangle=0}$$

$$\boxed{\langle u_{L_e}\rangle=0}$$

Le même raisonnement donne $\langle u_{L_s}\rangle=0$ et un courant moyen nul dans $C_s$.

### Q27

#### Solution

**Les durées des deux phases de commutation doivent être courtes devant les temps caractéristiques des circuits correspondants.** Sur chaque phase, les tensions des condensateurs et les courants des inductances varient alors peu. Le premier ordre de leur développement temporel donne des grandeurs affines par morceaux. À la pulsation $\omega_H=2\pi/T_H$, des conditions suffisantes sont

$$|Z_C|\ll |Z_{L_e}|$$

$$|Z_C|\ll |Z_{L_s}|$$

$$|Z_{C_s}|\ll |Z_{L_s}|$$

$$|Z_{C_s}|\ll R_S$$

Un choix conservateur est de prendre $T_H$ très petit devant chacune des durées $\sqrt{L_eC}$, $\sqrt{L_sC}$, $\sqrt{L_sC_s}$ et $R_SC_s$. Ces comparaisons correspondent aux couplages réactifs visibles dans les deux circuits équivalents et au temps de décharge de $C_s$ dans la charge.

### Q28

#### Solution

Soient $A$ la borne positive de la source, $B$ le nœud commun à la borne négative de la source et à la borne positive de la sortie, $D$ la borne négative de la sortie, $M$ et $N$ les bornes haute et basse de $C$. $L_e$ relie $A$ à $M$ et $L_s$ relie $D$ à $N$. La branche de sortie $R_S\parallel C_s$ est entre $B$ et $D$.

| Phase | Identification des nœuds | Boucles du circuit équivalent |
|---|---|---|
| $K_1$ fermé, $K_2$ ouvert | $M=B$ | Source et $L_e$ dans une boucle. $C$, $L_s$ et $R_S\parallel C_s$ dans l’autre. |
| $K_1$ ouvert, $K_2$ fermé | $N=B$ | Source, $L_e$ et $C$ dans une boucle. $L_s$ et $R_S\parallel C_s$ dans l’autre. |

### Q29

#### Solution

Les polarités du sujet donnent $u_{L_e}=V_A-V_M$, $u_{L_s}=V_D-V_N$ et $u_C=V_M-V_N$. On remplace les tensions d’ondulation faible par leurs valeurs moyennes. Le chronogramme sur une période est alors

| Intervalle | $u_{L_e}$ | $u_{L_s}$ |
|---|---|---|
| $0<t<\alpha T_H$ | $U_{em}$ | $U_{Cm}-U_{sm}$ |
| $\alpha T_H<t<T_H$ | $U_{em}-U_{Cm}$ | $-U_{sm}$ |

### Q30

#### Solution

En annulant la moyenne de chaque tension du tableau, on obtient successivement

$$U_{Cm}=\frac{U_{em}}{1-\alpha}$$

$$U_{sm}=\alpha U_{Cm}$$

Le gain en tension du modèle idéal est donc

$$\boxed{\frac{U_{sm}}{U_{em}}=\frac{\alpha}{1-\alpha}}$$

**Le montage est survolteur pour $\alpha>1/2$**. À $\alpha=1/2$ le gain vaut un, et en dessous il est abaisseur.

### Q31

#### Solution

Le courant moyen de $C_s$ est nul, d’où $I_{L_s,\mathrm m}=U_{sm}/R_S$. Dans la phase $K_1$, le courant du condensateur $C$ est $-I_{L_s,\mathrm m}$ et dans la phase $K_2$ il est $I_{em}$. Sa moyenne est nulle, d’où

$$(1-\alpha)I_{em}=\alpha I_{L_s,\mathrm m}$$

En remplaçant $I_{L_s,\mathrm m}$, on trouve

$$\boxed{I_{em}=\left(\frac{\alpha}{1-\alpha}\right)^2\frac{U_{em}}{R_S}}$$

Ce résultat exprime aussi la conservation de la puissance moyenne dans l’approximation où la tension de sortie est constante.

### Q32

#### Solution

Le calcul vérifie que les écarts aux moyennes sont suffisamment faibles pour justifier l’approximation. Il permet aussi de dimensionner les composants, de vérifier les valeurs de crête et de contrôler la qualité du filtrage de sortie. Une ondulation de courant trop forte peut notamment invalider l’hypothèse de conduction continue si les interrupteurs n’admettent qu’un sens de courant.

### Q33

#### Solution

$C$ se décharge sous le courant $-I_{L_s,\mathrm m}$ durant $\alpha T_H$, puis se recharge sous $I_{em}$ durant $(1-\alpha)T_H$. L’écart crête à crête s’obtient sur la première phase.

$$u_{C,\max}-u_{C,\min}=\frac{\alpha T_H I_{L_s,\mathrm m}}{C}$$

En utilisant $I_{L_s,\mathrm m}=\alpha U_{Cm}/R_S$, il vient

$$\boxed{\Delta u_C=\frac{\alpha^2 T_H}{2R_SC}}$$

### Q34

#### Solution

**Placer un hacheur réglé à $\alpha>1/2$ avant la ligne**, de façon à élever sa tension et à diminuer le courant pour une puissance donnée. **Placer un second hacheur de même topologie après la ligne**. En négligeant la chute en ligne, un réglage à $1-\alpha$ donne le gain inverse et restitue la tension initiale à l’installation. Si on tient compte de la chute, le rapport cyclique du second hacheur s’ajuste à la tension effectivement reçue.

### Q35

#### Solution

L’égalité imprimée $P_L=U_0 I$ est incohérente avec la figure et le rendement donné. À partir de la tension de l’installation, $U_0 I$ représente la puissance utile. La tension de chute à utiliser dans la puissance dissipée est $KdI$. On conserve donc $P_L=KdI^2$ et le rendement initial.

À puissance utile fixée, les hacheurs idéaux et l’approximation de faible chute donnent $I'=I(1-\alpha)/\alpha$. Il vient

$$\boxed{\eta'=\frac{1}{1+\dfrac{1-\eta}{\eta}\left(\dfrac{1-\alpha}{\alpha}\right)^2}}$$

Pour $\eta=0{,}99$ et $\eta'=0{,}9999$, les rapports pertes sur puissance utile sont respectivement $1/99$ et $1/9999$. On en déduit

$$\left(\frac{1-\alpha}{\alpha}\right)^2=\frac{1}{101}$$

$$\boxed{\alpha=\frac{\sqrt{101}}{1+\sqrt{101}}}$$

$$\alpha\simeq0{,}91$$

## B — Incident dans les lignes

**B I — Analogie avec la corde vibrante**

**B I A — Généralités sur la corde vibrante**

### Q36

#### Solution

On considère une corde homogène, parfaitement souple et initialement horizontale, tendue sous la force $T_0$. On néglige le poids dans le mouvement étudié, les frottements et le déplacement longitudinal au premier ordre. Les déformations sont faibles, en particulier $|\partial_x y|\ll1$. La traction est tangente à la corde et sa norme est uniforme et égale à $T_0$ à l’ordre linéaire.

On définit $\vec T(x,t)$ comme **la force exercée à travers la section d’abscisse $x$ par la partie gauche de la corde sur la partie droite**. Cette force pointe vers la gauche. Avec $y_x=\partial_x y$,

$$\vec T(x,t)\simeq -T_0(\vec e_x+y_x\vec e_y)$$

$$\boxed{T_y=-T_0 y_x}$$

### Q37

#### Solution

Sur l’élément $[x,x+\mathrm dx]$, la résultante verticale vaut $T_y(x,t)-T_y(x+\mathrm dx,t)$. La masse de l’élément vaut $\mu\,\mathrm dx$. Le principe fondamental de la dynamique donne

$$\mu y_{tt}=-\partial_xT_y$$

Avec Q36, on obtient l’équation et la célérité de propagation.

$$\boxed{y_{tt}=c^2 y_{xx}}$$

$$\boxed{c=\sqrt{\frac{T_0}{\mu}}}$$

### Q38

#### Solution

En remplaçant $y$ par $Y_0e^{j(\omega t-kx)}$ dans l’équation d’onde, on obtient

$$\boxed{\omega^2=c^2k^2}$$

Les amplitudes complexes de $T_y$ et de $y_t$ valent respectivement $jkT_0Y_0$ et $j\omega Y_0$ au facteur de phase près. Pour $\omega>0$ et $k\ne 0$,

$$\frac{T_y}{y_t}=\frac{kT_0}{\omega}$$

$$\boxed{Z=\operatorname{sgn}(k)\sqrt{\mu T_0}}$$

Pour $k>0$, la phase constante se déplace vers les $x$ croissants. Pour $k<0$, elle se déplace vers les $x$ décroissants et l’impédance signée change de signe.

### Q39

#### Solution

Sur une branche de dispersion à $\omega>0$, on a $\omega=c|k|$. La vitesse de phase est le rapport $\omega/k$ et la vitesse de groupe est la dérivée $\mathrm d\omega/\mathrm dk$. Il vient

$$\boxed{v_\varphi=\operatorname{sgn}(k)c}$$

$$\boxed{v_g=\operatorname{sgn}(k)c}$$

La vitesse de phase est celle des points de phase constante et la vitesse de groupe celle de l’enveloppe d’un paquet. **La corde idéale est non dispersive**. Un paquet se propageant dans un seul sens conserve sa forme et transporte son énergie dans ce sens à la célérité $c$.

### Q40

#### Solution

L’onde réfléchie se propage vers les $x$ décroissants et a donc un vecteur d’onde opposé à celui de l’onde incidente.

$$\boxed{y_r(x,t)=Y_r e^{j(\omega t+kx)}}$$

Le support est fixe et la condition $y(0,t)=0$ doit être vérifiée à tout instant. La composante réfléchie qui annule la sinusoïde incidente en $x=0$ doit avoir sa pulsation.

### Q41

#### Solution

La condition à l’extrémité s’écrit $(Y_i+Y_r)e^{j\omega t}=0$. Il vient

$$\boxed{r=-1}$$

Par superposition, pour $x<0$,

$$\boxed{y(x,t)=-2jY_i\sin(kx)e^{j\omega t}}$$

**C’est une onde stationnaire**, avec des nœuds aux abscisses $x=m\pi/k$ appartenant à la corde.

**B I B — Analyse énergétique**

### Q42

#### Solution

On pose $v=y_t$. La puissance des tractions extérieures sur la tranche est $T_y(x,t)v(x,t)-T_y(x+\mathrm dx,t)v(x+\mathrm dx,t)$. Sa valeur au premier ordre est $-\partial_x(T_yv)\,\mathrm dx$. Le théorème de la puissance cinétique, avec la puissance intérieure $p_i\,\mathrm dx$, donne donc

$$\partial_t e_c=-\partial_x(T_y v)+p_i$$

Par ailleurs, en multipliant l’équation de la dynamique de Q37 par $v$, on obtient

$$\partial_t e_c=-v\,\partial_x T_y$$

On compare ces deux relations et on développe la dérivée du produit.

$$\boxed{p_i=-T_0\,y_x\,y_{xt}}$$

### Q43

#### Solution

Le résultat de Q42 s’écrit $p_i=-\partial_t e_p$, avec une énergie potentielle linéique dont on fixe la référence à zéro pour la corde droite.

$$\boxed{e_p=\frac{T_0}{2}\left(\frac{\partial y}{\partial x}\right)^2}$$

### Q44

#### Solution

On remplace $p_i$ par $-\partial_t e_p$ dans le bilan de Q42. En posant $P=T_y y_t$, on trouve

$$\boxed{\partial_t(e_c+e_p)=-\partial_xP}$$

$P$ est **le flux de puissance à travers une section**, orienté vers les $x$ croissants. Il joue le rôle du flux du vecteur de Poynting à travers une section. L’équation est une loi locale de conservation de l’énergie, analogue au bilan de Poynting sans dissipation. L’absence de terme de pertes correspond à la corde idéale sans frottement.

### Q45

#### Solution

Posons $A=|Y_i|$ en amplitude de crête, et $\theta=\omega t+\arg Y_i$. La partie réelle de la solution de Q41 vaut

$$y(x,t)=2A\sin(kx)\sin\theta$$

En multipliant $y_t$ par $T_y=-T_0 y_x$, on trouve

$$\boxed{P(x,t)=-T_0 k\omega A^2\sin(2kx)\sin(2\theta)}$$

$$\boxed{\langle P(x,t)\rangle=0}$$

$P$ s’annule à tout instant pour $x=m\pi/(2k)$, avec $m$ entier et $x$ sur la corde. Il s’agit des nœuds ou des ventres de déplacement. Deux de ces points successifs sont séparés de **$\lambda/4$**.

**B II — Section de la ligne**

### Q46

#### Solution

L’inductance linéique $\Lambda$ s’exprime en $\mathrm{H\,m^{-1}}$ et la capacité linéique $\Gamma$ en $\mathrm{F\,m^{-1}}$. Comme $\mathrm H=\Omega\,\mathrm s$ et $\mathrm F=\mathrm s/\Omega$, $Z_C$ s’exprime en ohms et $c$ en mètres par seconde. Leurs dimensions fondamentales sont

$$\boxed{\operatorname{dim}(Z_C)=\mathsf M\mathsf L^2\mathsf T^{-3}\mathsf I^{-2}}$$

$$\boxed{\operatorname{dim}(c)=\mathsf L\mathsf T^{-1}}$$

### Q47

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

### Q48

#### Solution

L’installation doit annuler l’onde réfléchie. Le coefficient de réflexion en tension donné dans l’énoncé s’annule si et seulement si

$$\boxed{Z_D=Z_C}$$

L’installation est alors **adaptée à la ligne**. Seule subsiste l’onde qui progresse vers l’installation.

### Q49

#### Solution

La rupture impose $I(a)=0$, donc une réflexion totale avec coefficient de tension $+1$. Les deux contributions en tension coïncident en $a$. Leur superposition donne

$$U(x)=U(a)\cos[k(a-x)]$$

La relation $\partial_x U=-j\omega\Lambda I$ donne

$$I(x)=j\frac{U(a)}{Z_C}\sin[k(a-x)]$$

Avec les amplitudes de crête définies par le retour réel de $U(x)e^{j\omega t}$, la source impose $U(0)=\sqrt{2}U_0$. Pour $\cos(ka)\ne0$, il vient

$$\boxed{I(0)=j\frac{\sqrt{2}U_0}{Z_C}\tan(ka)}$$

$$\boxed{U(a)=\frac{\sqrt{2}U_0}{\cos(ka)}}$$

En phaseurs efficaces, les deux résultats sont divisés par $\sqrt{2}$.

### Q50

#### Solution

Pour $a=\lambda/4$, on a $ka=\pi/2$. Le tronçon à extrémité ouverte présente l’impédance d’entrée

$$Z_{\mathrm{entrée}}=-jZ_C\cot(ka)$$

**Elle est nulle à un quart d’onde.** Le circuit ouvert à l’extrémité se comporte donc comme un court-circuit à l’entrée. La relation de Q49 impose alors $U(0)=0$ pour toute valeur finie de $U(a)$, ce qui est incompatible avec une source idéale de tension sinusoïdale non nulle. **Le modèle idéal n’a pas de régime sinusoïdal permanent fini à cette longueur.** Au voisinage de l’accord, le modèle prédit de fortes valeurs du courant à l’entrée et de la tension au bout de la ligne. Les pertes et l’impédance de la source limitent ces valeurs dans une ligne réelle.

## Bilan

À puissance donnée, réduire le courant efficace réduit les pertes Joule. On y parvient en élevant la tension de transport ou en compensant le courant réactif. Avec une tension sinusoïdale, les harmoniques du courant s’ajoutent aux pertes Joule et ne contribuent pas à la puissance active. En régime périodique, les bilans de charge et de flux dans les réactances fixent les grandeurs moyennes d’un convertisseur et permettent de contrôler ses ondulations.

Dans le modèle de ligne sans pertes, le flux $ui$ joue le même rôle que le flux mécanique sur la corde. L’adaptation supprime la réflexion. Une rupture crée au contraire une onde réfléchie et peut, à un quart de longueur d’onde, transformer une extrémité ouverte en une impédance d’entrée nulle.





