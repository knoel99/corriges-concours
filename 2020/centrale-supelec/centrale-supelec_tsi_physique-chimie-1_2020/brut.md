# Centrale-Supélec TSI — Physique-chimie 1 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve dure 4 heures, calculatrice autorisée. Ses 45 questions forment quatre parties indépendantes : mesure d'une force et de sa fréquence, détection d'une décélération, récupération de puissance vibratoire, oscillateurs de Wien et à quartz. On utilise l'effet piézoélectrique direct dans les trois premières parties.

Les tensions qui dépendent d'une flèche de schéma sont orientées explicitement ci-dessous : l'extraction conserve les étiquettes des figures mais pas tous leurs traits.

## Partie I — Utilisation en capteur de forces

**I.A — Mesure de l'intensité d'une force s'exerçant sur une lame piézoélectrique**

### Q1
#### Solution

L'ALI idéal a une impédance d'entrée infinie, une impédance de sortie nulle et un gain différentiel en boucle ouverte infini. Ses courants d'entrée sont nuls ; en régime linéaire, $V_+=V_-$.

Explicitons la lecture du montage non inverseur de la figure 1 : la borne haute de la lame attaque l'entrée $+$ par $R_1$, $R_2$ relie la sortie à l'entrée $-$ et $R_3$ relie cette entrée à un potentiel de référence $U_r$. On prend le pied de la lame et la référence de $V_s$ à la masse. Il n'y a pas de chute de tension dans $R_1$, donc $V_+=V_e$. La loi des nœuds en $-$ donne
$$\frac{V_s-V_e}{R_2}+\frac{U_r-V_e}{R_3}=0.$$

Avec $e_1$ orientée de la masse vers le pied de $R_3$, soit $U_r=e_1$, il vient
$$\boxed{V_e=\frac{R_3V_s+R_2e_1}{R_2+R_3}}.$$

Cette lecture est conditionnelle au raccordement et à la polarité indiqués : c'est le **potentiel algébrique** $U_r$ qui intervient dans la loi des nœuds.

### Q2
#### Solution

Avec la convention de Q1, les résistances étant exprimées dans la même unité et les tensions en volts :
$$V_e=\frac{1{,}0\times 6{,}50+6{,}5\times 0{,}100}{6{,}5+1{,}0}.$$
$$\boxed{V_e\simeq 0{,}95\ \mathrm V}$$

### Q3
#### Solution

L'égalité $CV_e=KF$ donne
$$\boxed{F=\frac{CV_e}{K}\simeq 0{,}76\ \mathrm N}.$$
On a utilisé $C/K=0{,}80\ \mathrm{N\,V^{-1}}$ et la tension de Q2.

**I.B — Mesure de la fréquence d'une force excitatrice sinusoïdale s'exerçant sur une lame**

### Q4
#### Solution

La branche d'entrée a pour impédance $Z_e=R_1+1/(j\omega C_1)$, la branche de retour $Z_f=R_2/(1+j\omega R_2C_2)$. Le nœud inverseur est à la masse virtuelle et ne prélève aucun courant, donc $H=-Z_f/Z_e$. En posant $\tau_1=R_1C_1$ et $\tau_2=R_2C_2$, on obtient
$$H(j\omega)=-\frac{j\omega R_2C_1}{(1+j\omega\tau_1)(1+j\omega\tau_2)}.$$

On divise le numérateur et le dénominateur par $j\omega(\tau_1+\tau_2)$ :
$$\boxed{H(j\omega)=-\frac{A}{1+j(\omega/\omega_1-\omega_2/\omega)}}$$
avec
$$\begin{aligned}
A&=\frac{R_2C_1}{\tau_1+\tau_2},\\
\omega_1&=\frac{\tau_1+\tau_2}{\tau_1\tau_2},\\
\omega_2&=\frac{1}{\tau_1+\tau_2}.
\end{aligned}$$

### Q5
#### Solution

Le gain tend vers zéro aussi bien à basse qu'à haute fréquence et il est non nul entre ces limites. C'est un **filtre passe-bande actif du deuxième ordre**.

### Q6
#### Solution

Le module vaut
$$|H|=\frac{A}{\sqrt{1+(\omega/\omega_1-\omega_2/\omega)^2}}.$$
Son maximum $A$ est atteint lorsque le carré s'annule, soit à la pulsation positive
$$\boxed{\omega_m=\sqrt{\omega_1\omega_2}=\frac{1}{\sqrt{R_1C_1R_2C_2}}}.$$

### Q7
#### Solution

Relier les deux voies d'un oscilloscope respectivement à l'entrée et à la sortie, les deux masses à la masse commune du montage. En base de temps, les maxima d'une tension coïncident avec les minima de l'autre : le retard entre maxima est une demi-période modulo une période. En mode XY, pour les signaux centrés, **la trace est un segment de droite de pente négative**.

### Q8
#### Solution

L'opposition de phase impose $H$ réel négatif, donc $\omega=\omega_m$. La tension de la lame a la fréquence de la force puisque $CV_e=KF$. Ainsi
$$f=\frac{1}{2\pi\sqrt{R_1C_1R_2C_2}}.$$
Les deux constantes de temps valent chacune $5{,}0\times10^{-4}\ \mathrm s$. D'où
$$\boxed{f\simeq 3{,}2\times10^2\ \mathrm{Hz}}.$$

## Partie II — Utilisation d'un matériau piézoélectrique dans un airbag

**II.A — Principe d'un accéléromètre**

### Q9
#### Solution

Les forces réelles sont le poids $m\vec g$, la réaction normale du support, la force élastique $-k(x-L_0)\vec u_x$ et le frottement fluide $-\alpha\dot x\,\vec u_x$. Le poids et la réaction se compensent verticalement. Dans le référentiel de la voiture, en translation d'accélération $-a\vec u_x$, il faut ajouter **la force d'inertie d'entraînement $+ma\vec u_x$**.

### Q10
#### Solution

La projection horizontale donne $m\ddot x=-k(x-L_0)-\alpha\dot x+ma$. Comme $L_0$ est constant :
$$\boxed{\ddot X+\frac{\alpha}{m}\dot X+\frac{k}{m}X=a}.$$
L'identification donne
$$\begin{aligned}
\omega_0&=\sqrt{\frac{k}{m}},\\
Q&=\frac{m\omega_0}{\alpha}=\frac{\sqrt{km}}{\alpha}.
\end{aligned}$$

### Q11
#### Solution

Avant le freinage, la longueur du ressort reste égale à sa longueur à vide. Ainsi **$X(t)=0$ pour $t<0$**, et la vitesse relative est nulle.

### Q12
#### Solution

Pour $Q=1/2$, le régime libre est critique : sa racine caractéristique est double et égale à $-\omega_0$. À accélération constante, l'équilibre vérifie $\omega_0^2X_p=a$. L'allure, dans l'approximation où le plateau est établi à l'arrêt, est la suivante :

| Temps | Déplacement $X$ |
|---|---|
| $t<0$ | Nul. |
| De $0$ à $t_0$ | Départ à tangente horizontale, montée sans dépassement, puis plateau. |
| À $t_0$ | $X(t_0)\simeq a/\omega_0^2=ma/k$ et $\dot X(t_0)\simeq0$. |
| Après $t_0$ | Retour apériodique vers zéro, sans saut de position ni de vitesse. |

**La valeur finale est nulle** car, après l'arrêt, la force d'inertie disparaît.

**II.B — Utilisation du matériau piézoélectrique**

### Q13
#### Solution

Avec l'axe orienté dans le sens du mouvement initial, l'accélération moyenne projetée vaut
$$\boxed{\bar a_x=\frac{0-V}{\Delta t}=-1{,}0\times10^1\ \mathrm{m\,s^{-2}}}.$$

### Q14
#### Solution

Pour la même variation de vitesse en $0{,}15\ \mathrm s$ :
$$\boxed{\bar a_x=-\frac{25}{0{,}15}\ \mathrm{m\,s^{-2}}\simeq-1{,}7\times10^2\ \mathrm{m\,s^{-2}}}.$$

### Q15
#### Solution

L'intensité de la force d'inertie est $F_i=mV/\Delta t$. En prenant comme masse inertielle la seule masse donnée, $m=2{,}81\times10^{-3}\ \mathrm{kg}$ :
$$\begin{aligned}
F_{i,\mathrm{freinage}}&\simeq 2{,}8\times10^{-2}\ \mathrm N,\\
F_{i,\mathrm{choc}}&\simeq 4{,}7\times10^{-1}\ \mathrm N.
\end{aligned}$$
Si la masse mobile de la figure 4 est distincte de cette masse de quartz, la force qu'elle transmet dépend de sa propre masse, non précisée.

### Q16
#### Solution

La différence de potentiel en valeur absolue est $U=\chi F_i$. D'où
$$\begin{aligned}
U_{\mathrm{freinage}}&\simeq0{,}17\ \mathrm V,\\
U_{\mathrm{choc}}&\simeq2{,}8\ \mathrm V.
\end{aligned}$$
**Oui :** les niveaux diffèrent d'un facteur voisin de 17 et sont séparés d'environ $2{,}6\ \mathrm V$.

### Q17
#### Solution

L'amortissement critique assure une réponse rapide sans oscillation ni dépassement à un échelon. Un dépassement pourrait simuler le franchissement du seuil de choc. Si la sollicitation cesse avant l'établissement du plateau, **la tension n'atteint pas la valeur stationnaire correspondant à la décélération** : un choc bref peut ne pas être détecté.

**II.C — Détecteur de tension**

### Q18
#### Solution

Orienter le quartz pour obtenir une tension positive lors de la compression étudiée. Utiliser l'ALI en **comparateur sans contre-réaction** : entrée $+$ au quartz, entrée $-$ à un seuil compris entre $0{,}17$ et $2{,}8\ \mathrm V$, masses communes. Par exemple, un pont de $90\ \mathrm{k\Omega}$ vers $+15\ \mathrm V$ et $10\ \mathrm{k\Omega}$ vers la masse fournit
$$U_{\rm ref}=15\,\frac{10}{90+10}\ \mathrm V=1{,}5\ \mathrm V.$$

Relier la sortie à une résistance $R_L$, puis à l'anode de la LED ; relier la cathode à la masse. Mettre une diode ordinaire en antiparallèle sur la LED pour limiter sa tension inverse en saturation négative. Pour $U>U_{\rm ref}$, la sortie commute au niveau haut. En majorant ce niveau par $15\ \mathrm V$, la condition $U_d I\le P_{\max}$ impose
$$R_L\ge\frac{(15\ \mathrm V-U_d)U_d}{P_{\max}}\simeq249\ \Omega.$$
**Choix possible : $R_L=2{,}2\ \mathrm{k\Omega}$.** Au niveau haut idéal, le courant est d'environ $6{,}0\ \mathrm{mA}$ et la LED dissipe environ $11\ \mathrm{mW}$. Au niveau bas, seule la diode de protection conduit. La LED est donc éteinte au freinage et allumée lors du choc modélisé, sous réserve que l'ALI puisse fournir le courant choisi.

## Partie III — Microgénérateur piézoélectrique

**III.A — Équation mécanique**

### Q19
#### Solution

$M\ddot z$ est le **terme d'inertie**, produit de la masse modélisée par l'accélération verticale du centre d'inertie. Il est égal à la résultante des forces projetée sur $Oz$.

### Q20
#### Solution

$-kz$ est une force de rappel élastique : elle modélise la rigidité de la poutre en flexion autour de son équilibre. $-\alpha\dot z$ est une force d'amortissement visqueux équivalente : opposée à la vitesse, elle représente les pertes d'énergie de la vibration.

**III.B — Vibration en régime sinusoïdal forcé**

### Q21
#### Solution

Le remplacement de la dérivation temporelle par $j\omega$ donne $(k-M\omega^2+j\alpha\omega)Z_m=F_0$. Ainsi
$$\boxed{Z_m=\frac{F_0}{k-M\omega^2+j\alpha\omega}}.$$

### Q22
#### Solution

À $\omega_0=\sqrt{k/M}$, la partie réelle du dénominateur s'annule. Il vient $Z_m=-jF_0/(\alpha\omega_0)$, soit
$$\boxed{z(t)=\frac{F_0}{\alpha\omega_0}\sin(\omega_0t)}.$$
Le mouvement est rectiligne vertical, sinusoïdal autour de l'équilibre, en retard d'un quart de période sur la force.

### Q23
#### Solution

En dérivant le déplacement :
$$\boxed{v_z(t)=\frac{F_0}{\alpha}\cos(\omega_0t)}.$$
La vitesse est en phase avec la force.

**III.C — Puissance récupérée**

### Q24
#### Solution

$C_0$ est la **capacité propre de la lame munie de ses électrodes** : les électrodes sont les armatures et le matériau piézoélectrique est leur diélectrique.

### Q25
#### Solution

Le produit $\beta v_z$ a pour unité
$$\frac{\mathrm N}{\mathrm V}\,\frac{\mathrm m}{\mathrm s}=\frac{\mathrm W}{\mathrm V}=\mathrm A.$$
Il est donc homogène à une **intensité électrique**.

### Q26
#### Solution

En orientant la source de courant vers le nœud de tension $V$, la loi des nœuds donne
$$\left(\frac{1}{R}+j\omega_0 C_0\right)V_m=\frac{\beta F_0}{\alpha}.$$
Ainsi
$$\boxed{V_m=\frac{\beta F_0R}{\alpha(1+j\omega_0RC_0)}}.$$

### Q27
#### Solution

$V_m$ étant une amplitude complexe de crête, la puissance moyenne dissipée dans $R$ vaut $|V_m|^2/(2R)$. Donc
$$\boxed{P=\frac{\beta^2 F_0^2 R}{2\alpha^2[1+(\omega_0RC_0)^2]}}.$$
À charge fixée, **$P$ est proportionnelle à $F_0^2$**.

## Partie IV — Oscillateurs

**IV.A — Rôle de la contre-réaction**

Dans cette partie, les tensions des relations de transfert désignent leurs amplitudes complexes. On explicite le signe du retour en comptant $v_e$ comme la tension appliquée $v_1$ moins la tension renvoyée par $K$.

### Q28
#### Solution

Par définition du bloc direct :
$$\boxed{v_s=H(j\omega)v_e}.$$

### Q29
#### Solution

La sortie du quadripôle de retour vaut $K(j\omega)v_s$. L'addition des tensions orientées donne
$$\boxed{v_1=v_e+K(j\omega)v_s}.$$

### Q30
#### Solution

Par substitution, $(1+HK)v_s=Hv_1$. Hors annulation du dénominateur :
$$\boxed{A(j\omega)=\frac{H(j\omega)}{1+H(j\omega)K(j\omega)}}.$$

### Q31
#### Solution

Avec $v_1=0$, l'équation homogène admet $v_s\ne0$ à une pulsation non nulle seulement si
$$\boxed{H(j\omega)K(j\omega)=-1}.$$
Autrement dit, le gain **signé** d'un tour de boucle, ici $-HK$, vaut $+1$.

### Q32
#### Solution

En prenant le module :
$$\boxed{|H(j\omega)|\,|K(j\omega)|=1}\qquad\text{(R1)}.$$

### Q33
#### Solution

En prenant l'argument, pour un entier $n$ :
$$\boxed{\arg H(j\omega)+\arg K(j\omega)=(2n+1)\pi}\qquad\text{(R2)}.$$
Si le signe de soustraction est incorporé dans le bloc de retour, la somme des phases **signe inclus** est au contraire nulle modulo $2\pi$.

**IV.B — Filtre de Wien**

### Q34
#### Solution

Posons $x=\omega RC$. La branche série a pour impédance $Z_s=R+1/(j\omega C)$ et la branche parallèle $Z_p=R/(1+jx)$. La sortie n'étant pas chargée, le diviseur donne $K=Z_p/(Z_s+Z_p)$, soit
$$\boxed{K(j\omega)=\frac{jx}{1-x^2+3jx}=\frac{1}{3+j(x-1/x)}}.$$

### Q35
#### Solution

Le gain est
$$|K|=\frac{1}{\sqrt{9+(x-1/x)^2}}.$$
Comme $x-1/x$ croît de $-\infty$ à $+\infty$ pour $x>0$, l'allure est celle d'une **bosse passe-bande** :

| $\omega$ | Basses pulsations | $1/(RC)$ | Hautes pulsations |
|---|---|---|---|
| $\lvert K\rvert$ | Part de zéro comme $\omega RC$, croît | Maximum $1/3$ | Décroît comme $1/(\omega RC)$ vers zéro |

### Q36
#### Solution

Le dénominateur du module est minimal lorsque $x-1/x=0$, soit $x=1$. Ainsi
$$\boxed{\omega_0=\frac{1}{RC}}.$$
À cette pulsation **$K(j\omega_0)=1/3$**, réel positif ; le gain vaut donc $1/3$.

**IV.C — Filtre de Wien inséré dans le montage à ALI**

### Q37
#### Solution

À $\omega_0$, $1/(\omega_0 C)=R$. Par addition en série :
$$\boxed{Z_s=R(1-j)}.$$

### Q38
#### Solution

Par addition des admittances en parallèle :
$$\boxed{Z_p=\frac{R}{1+j}=\frac{R}{2}(1-j)}.$$

### Q39
#### Solution

Comme $Z_s=2Z_p$, le diviseur donne $v=v_s/3$ en orientant les tensions de sortie et de retour par rapport à la même référence. Ainsi
$$\boxed{\left|\frac{v}{v_s}\right|=\frac13}.$$
C'est le gain à la résonance de la partie IV.B ; l'entrée de l'ALI ne charge pas le filtre.

### Q40
#### Solution

Notons $L$ l'extrémité de $R_1$ opposée à l'entrée inverseuse. Avec la convention de IV.A, son potentiel vaut $v_1$ et $v_e=v_1-v$. Les deux entrées de l'ALI sont au potentiel $v$. La loi des nœuds à l'entrée inverseuse s'écrit
$$\frac{v_e}{R_1}+\frac{v_s-v}{R_2}=0.$$
Par conséquent
$$\boxed{v=v_s+\frac{R_2}{R_1}v_e}.$$

### Q41
#### Solution

En remplaçant $v$ par $v_s/3$ dans Q40, on obtient $-2v_s/3=(R_2/R_1)v_e$, d'où
$$\boxed{H(j\omega_0)=\frac{v_s}{v_e}=-\frac{3R_2}{2R_1}}.$$
Le signe correspond à $v_e$ orientée du nœud de retour vers $L$.

### Q42
#### Solution

À $\omega_0$, la condition $HK=-1$ devient $-R_2/(2R_1)=-1$. Il faut donc
$$\boxed{R_2=2R_1}.$$
**Exemple :** $R_1=10\ \mathrm{k\Omega}$ et $R_2=20\ \mathrm{k\Omega}$. En effet, lorsque $v_1=0$, l'amplificateur non inverseur a le gain $1+R_2/R_1=3$ entre $v$ et $v_s$ ; il compense exactement l'atténuation du filtre.

**IV.D — Modèle électrique du quartz**

### Q43
#### Solution

À basse pulsation, la branche $RLC$ série est dominée par l'impédance de $C$. Elle équivaut asymptotiquement à $C$ en parallèle avec $C_0$ :
$$Z_{AB}\underset{\omega\to0}{\sim}\frac{1}{j\omega(C+C_0)}.$$
Le quartz tend vers un **circuit ouvert**.

À haute pulsation, l'inductance rend la branche série très impédante alors que l'impédance de $C_0$ devient faible :
$$Z_{AB}\underset{\omega\to\infty}{\sim}\frac{1}{j\omega C_0}.$$
Le quartz tend vers un **court-circuit**.

### Q44
#### Solution

Pour $R$ négligeable, l'admittance des deux branches en parallèle conduit à
$$Z_{AB}=\frac{1-LC\omega^2}{j\omega(C+C_0-LCC_0\omega^2)}.$$
Le zéro d'impédance est la **résonance série** :
$$\boxed{\omega_s=\frac{1}{\sqrt{LC}}}.$$
Le zéro d'admittance est l'**antirésonance**, ou résonance parallèle :
$$\boxed{\omega_p=\sqrt{\frac{C+C_0}{LCC_0}}=\omega_s\sqrt{1+\frac{C}{C_0}}}.$$
On a $\omega_p>\omega_s$.

### Q45
#### Solution

Une réactance capacitive a une partie imaginaire négative. D'après Q44, $\operatorname{Im}Z_{AB}$ est négative avant le zéro et après le pôle, positive entre les deux. **Le quartz est capacitif pour**
$$\boxed{0<\omega<\omega_s\quad\text{ou}\quad\omega>\omega_p}.$$

## Bilan

La force se mesure par la charge produite, sa fréquence par l'opposition de phase d'un filtre inverseur. Le seuil de choc doit distinguer deux niveaux de tension **et** être franchi pendant la sollicitation. En récupération d'énergie, c'est le carré de la valeur efficace de la tension qui fixe la puissance dans la charge. En oscillation, le retour doit reproduire le signal après un tour complet, en amplitude comme en phase.
