# X-ENS PSI — Physique PSI 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures, sans document ni calculatrice. Elle suit le convertisseur qui alimente le bobinage d'une table à induction, du signal de commande jusqu'à la température des semi-conducteurs. Les 62 questions sont numérotées dans l'ordre de lecture. Le repère imprimé de chaque question figure sous son titre.

| Partie | Questions | Travail demandé |
|---|---|---|
| I — Structure et commande pleine onde | Q1 à Q10 | Fixer les états du pont, tracer les signaux et établir le bilan de puissance. |
| II — Commande décalée | Q11 à Q18 | Introduire la roue libre et optimiser la distorsion de la tension. |
| III — Étude de la résonance | Q19 à Q28 | Calculer l'impédance du RLC et vérifier la sélection du courant fondamental. |
| IV — Asservissement de puissance | Q29 à Q35 | Choisir le point de fonctionnement et concevoir la mesure. |
| V — Modélisation thermique | Q36 à Q59 | Passer d'un bilan local de diffusion à un circuit thermique puis à une ailette. |
| VI — Pertes dans les interrupteurs | Q60 à Q62 | Évaluer séparément conduction et commutation. |

Les calculs de valeur efficace, de résonance et les premiers bilans thermiques (Q3 à Q9, Q19 à Q23, Q36 à Q41) se traitent avec des formules ou des bilans courts. Les tableaux de commutation de Q2, Q10 et Q11 servent à plusieurs questions. Si le temps manque, les parties V et VI peuvent se commencer avec leur propre schéma et leurs propres données. Pour travailler avec le guidé, chercher chaque réponse, ouvrir l'indication en cas de blocage puis reprendre le calcul avant de lire la solution.

## Partie I — Structure et commande pleine onde

**Rappel de cours** — Une inductance impose la continuité du courant à l'instant d'une commutation. En régime périodique, la bobine et le condensateur idéaux n'absorbent aucune puissance moyenne. Pour lire le schéma du pont, fixer d'abord les tensions des deux points milieux par rapport au rail bas, puis faire les différences de potentiel demandées.

### Q1

*I).1.1 — Nature de la charge.*

> [!INDICATION]
> Chercher dans la charge le composant qui impose la continuité du courant. Examiner séparément le cas où les deux interrupteurs d'un bras sont fermés et celui où ils sont ouverts.

#### Solution

À l'échelle d'une commutation, l'inductance en série impose la continuité de $i$. La charge se comporte donc comme une **source de courant**, alors que l'alimentation est une source idéale de tension. Fermer simultanément les deux interrupteurs d'un bras court-circuiterait cette dernière. Les ouvrir simultanément couperait le passage du courant de charge. **Chaque bras est commandé de façon complémentaire** dans le modèle idéal.

Une charge inductive peut imposer la continuité de son courant tout en laissant celui-ci varier pendant une période. Couper instantanément un courant non nul dans l'inductance idéale exigerait une tension impulsionnelle. Ce raisonnement sur les commutations n'impose aucune valeur constante à $i$.

### Q2

*I).1.2 — Chronogrammes.*

> [!INDICATION]
> Identifier le rail auquel chaque point milieu est raccordé pendant chaque demi-période, puis suivre le sens de circulation du courant dans la source.

#### Solution

La tension $u$ est le potentiel du point milieu gauche moins celui du point milieu droit. La tension $u_1$ est celle du rail supérieur mesurée par rapport au point milieu gauche. Les valeurs suivantes définissent les tracés sur une période, prolongés périodiquement.

| Temps | Interrupteurs passants | $u$ | $u_1$ | $i'$ |
|---|---|---:|---:|---:|
| $0<t<T/2$ | $K_1$ et $K'_2$ | $E$ | $0$ | $i$ |
| $T/2<t<T$ | $K'_1$ et $K_2$ | $-E$ | $E$ | $-i$ |

Le courant $i(t)=I_m\sin(\omega t+\varphi)$ part de $I_m\sin\varphi<0$, s'annule en $t_0=-\varphi/\omega$, puis de nouveau en $T/2+t_0$. Il atteint $I_m$ en $(\pi/2-\varphi)/\omega$, puis $-I_m$ une demi-période plus tard. Le courant $i'$ répète le tronçon du premier demi-cycle tous les $T/2$, avec un saut de $-I_m\sin\varphi$ à $I_m\sin\varphi$ à chaque commutation. Il est négatif au début de chaque demi-période, pendant $t_0$.

Pour vérifier le signe de $i'$, suivre la flèche de référence au niveau du rail haut. Lorsque la charge est reliée à ce rail par sa borne de droite, un courant orienté de gauche à droite entre dans le rail haut. Il correspond alors à un courant algébrique négatif dans la référence de la source.

### Q3

*I).1.3 — Valeur efficace.*

> [!INDICATION]
> Élever le créneau au carré avant d'en faire la moyenne. Ne pas confondre valeur moyenne et valeur efficace.

#### Solution

Comme $u^2(t)=E^2$ presque partout, la moyenne de $u^2$ vaut $E^2$. Ainsi, **$U=E$**.

### Q4

*I).1.4 — Fondamental de la tension.*

> [!INDICATION]
> Garder le terme de rang 1 de la série donnée et identifier la nature de son coefficient devant le sinus.

#### Solution

Le créneau $u$ coïncide avec celui de la décomposition fournie. Son fondamental a une amplitude crête $4E/\pi$, d'où

$$\boxed{U_1=\frac{2\sqrt{2}}{\pi}E}$$

### Q5

*I).1.5.a — Distorsion de la tension.*

> [!INDICATION]
> Diviser les grandeurs efficaces par $E$ avant d'utiliser l'approximation sur $\pi^2$.

#### Solution

En substituant $U$ et $U_1$ dans la définition, on obtient le taux, exprimé en pourcentage.

$$\boxed{\tau_H(u)=100\sqrt{\frac{\pi^2}{8}-1}}$$

Avec $\pi^2\simeq 10$, **$\tau_H(u)\simeq 50\,\%$**.

Pour une tension de moyenne nulle, le carré de la valeur efficace totale est la somme des carrés des valeurs efficaces harmoniques. Le numérateur sous la racine représente donc la somme quadratique des rangs supérieurs. Comme le rapport se fait au fondamental, le taux peut dépasser $100\,\%$ si ce dernier devient suffisamment faible.

### Q6

*I).1.5.b — Distorsion du courant.*

> [!INDICATION]
> Examiner le spectre de la sinusoïde postulée, puis comparer l'impédance du circuit d'un rang harmonique à l'autre.

#### Solution

Le courant supposé purement sinusoïdal donne **$\tau_H(i)=0$**. La charge RLC est sélective. Au voisinage de sa résonance, son impédance est plus faible pour le fondamental que pour les harmoniques supérieurs. Ceux-ci contribuent donc moins au courant qu'à la tension.

### Q7

*I).1.6 — Courant moyen fourni par la source.*

> [!INDICATION]
> Comparer les deux demi-périodes de $i'$ avant d'intégrer. Utiliser à la fois la symétrie du sinus et le changement d'état du pont.

#### Solution

L'opposition de phase entre les deux demi-cycles de $i$ et le changement de signe introduit par le pont donnent deux demi-cycles identiques de $i'$. On intègre le premier, y compris sa partie négative.

$$I'=\frac{I_m}{\pi}\int_0^\pi \sin(\theta+\varphi)\,\mathrm d\theta$$

$$\boxed{I'=\frac{2I_m}{\pi}\cos\varphi}$$

### Q8

*I).1.7 — Puissance absorbée par la charge.*

> [!INDICATION]
> Chercher quelle composante de $u$ produit une moyenne non nulle avec $i$. Vérifier le résultat par le bilan énergétique des trois dipôles.

#### Solution

La puissance instantanée en convention récepteur vaut $ui$. Puisque $i$ est supposé sinusoïdal, seul le fondamental de $u$ contribue à la moyenne.

$$\boxed{P=\frac{2EI_m}{\pi}\cos\varphi}$$

On retrouve **$P=RI_m^2/2$**, car $L$ et $C$ restituent sur une période l'énergie qu'ils emmagasinent et la projection en phase de la maille fondamentale donne $RI_m=(4E/\pi)\cos\varphi$.

L'orthogonalité permet de vérifier le calcul de puissance sans intégrer les valeurs instantanées sur chaque demi-période. Pour un dipôle sinusoïdal, la puissance moyenne est $U_1 I_1\cos\varphi$. Dans l'approximation de cette partie, $I_1=I_m/\sqrt2$.

### Q9

*I).1.8 — Puissance fournie par la source.*

> [!INDICATION]
> Écrire la puissance instantanée débitée par une source de tension constante puis interpréter le signe de son courant au début de chaque demi-période.

#### Solution

La source est à tension constante et $i'$ est orienté dans le sens du courant débité.

$$\boxed{P'=\frac{2EI_m}{\pi}\cos\varphi}$$

**$P'=P$**. Le pont idéal ne dissipe aucune puissance. Quand $i'<0$, l'énergie circule de la charge vers la source.

### Q10

*I).1.9 — Intervalles de conduction.*

> [!INDICATION]
> Placer dans l'ordre les commutations du pont et les passages par zéro de $i$. Sur chaque intervalle, suivre le courant à travers les deux branches sélectionnées.

#### Solution

Dans une diagonale commandée, le transistor conduit pour un courant dirigé du rail haut vers le rail bas à travers la charge. Quand le courant est opposé, la diode antiparallèle du même interrupteur conduit.

| Intervalle angulaire | Intervalle temporel | Composants conducteurs |
|---|---|---|
| $0<\theta<-\varphi$ | $0<t<-\varphi/\omega$ | $D_1$ et $D'_2$ |
| $-\varphi<\theta<\pi$ | $-\varphi/\omega<t<T/2$ | $T_1$ et $T'_2$ |
| $\pi<\theta<\pi-\varphi$ | $T/2<t<T/2-\varphi/\omega$ | $D'_1$ et $D_2$ |
| $\pi-\varphi<\theta<2\pi$ | $T/2-\varphi/\omega<t<T$ | $T'_1$ et $T_2$ |

La commande sélectionne les deux interrupteurs du pont. Le signe du courant indique ensuite lequel des deux composants de chaque interrupteur conduit réellement. La diode peut donc porter le courant alors même que le transistor associé est commandé.

## Partie II — Commande décalée

**Rappel de cours** — Un retard de durée $\beta/\omega$ déphase le fondamental de $-\beta$. Les intervalles pendant lesquels les points milieux sont au même potentiel doivent figurer dans le bilan, même si la tension et la puissance échangée avec la source y sont nulles.

### Q11

*II).1 — Tensions et trajets du courant.*

> [!INDICATION]
> Suivre les connexions des points milieux sur les quatre intervalles délimités par les fronts de commande. Quand ils sont au même potentiel, chercher par quel rail se ferme le trajet du courant.

#### Solution

Le retard de $\beta$ change les états du bras droit comme suit. Le premier et le troisième intervalles correspondent à la roue libre.

| Intervalle de $\theta$ | Interrupteurs passants | $u$ | $u_1$ |
|---|---|---:|---:|
| $[0,\beta[$ | $K_1$, $K_2$ | $0$ | $0$ |
| $[\beta,\pi[$ | $K_1$, $K'_2$ | $E$ | $0$ |
| $[\pi,\pi+\beta[$ | $K'_1$, $K'_2$ | $0$ | $E$ |
| $[\pi+\beta,2\pi[$ | $K'_1$, $K_2$ | $-E$ | $E$ |

Sur $[0,\beta[$, le trajet se referme par le rail haut. Pour $i>0$, il emprunte $T_1$, la charge de gauche à droite, puis $D_2$. Pour $i<0$, il emprunte $T_2$, la charge de droite à gauche, puis $D_1$. Sur $[\pi,\pi+\beta[$, le trajet se referme par le rail bas. Pour $i>0$, il emprunte $D'_1$, la charge de gauche à droite, puis $T'_2$. Pour $i<0$, il emprunte $D'_2$, la charge de droite à gauche, puis $T'_1$.

### Q12

*II).2 — Position du fondamental et du courant.*

> [!INDICATION]
> Chercher un changement d'origine des angles qui rende la tension impaire. Pour le courant, comparer l'argument de l'impédance avant et après décalage.

#### Solution

Après le changement de variable $\alpha=\theta-\beta/2$, le créneau à trois niveaux est impair et possède un plateau positif centré en $\alpha=\pi/2$. Sa projection sur $\cos\alpha$ est nulle et sa projection sur $\sin\alpha$ est positive pour $\beta<\pi$. **Le fondamental est donc une sinusoïde retardée de $\beta/2$ par rapport au fondamental pleine onde**. Son maximum se situe au milieu du plateau positif, en $\theta=(\pi+\beta)/2$. Ses passages par zéro sont en $\beta/2$ et $\pi+\beta/2$.

L'impédance de la charge à la pulsation $\omega$ reste identique, donc la phase du courant par rapport au nouveau fondamental est toujours $\varphi$.

$$\boxed{i(\theta)=I_m\sin(\theta-\beta/2+\varphi)}$$

Pour le tracé, le zéro montant se situe en $\theta=\beta/2-\varphi$, le maximum un quart de période plus loin et le zéro descendant une demi-période plus loin. Les repères sont pris modulo $2\pi$. Pour $\beta=\pi$, la tension et le courant établi sont nuls.

On peut retrouver le déphasage par superposition. Si $w(\theta)=\operatorname{sgn}(\sin\theta)$, le tableau donne

$$u(\theta)=\frac E2\big(w(\theta)+w(\theta-\beta)\big)$$

La somme de deux fondamentaux de même amplitude est sur la bissectrice de leurs phases. La réponse de la charge ajoute ensuite le déphasage relatif $\varphi$.

### Q13

*II).3 — Courant débité par la source.*

> [!INDICATION]
> Reprendre les chemins de Q11. Distinguer une circulation dans la charge d'un transfert d'énergie avec le générateur.

#### Solution

Les trajets de roue libre n'empruntent pas la source. Sur les deux plateaux actifs, le signe dépend de la diagonale.

$$
\boxed{i'(\theta)=
\begin{cases}
0 & \theta\in[0,\beta[\cup[\pi,\pi+\beta[\\
i(\theta) & \theta\in[\beta,\pi[\\
-i(\theta) & \theta\in[\pi+\beta,2\pi[
\end{cases}}
$$

Le tracé répète tous les $\pi$ le segment nul suivi du tronçon sinusoïdal de $[\beta,\pi[$. Dans ce tronçon, le zéro montant apparaît si $\beta/2-\varphi>\beta$. Si les deux angles sont égaux, il coïncide avec le début du plateau.

### Q14

*II).4 — Effets de la commande décalée.*

> [!INDICATION]
> Se demander quelle grandeur électrique on règle à fréquence constante. Examiner aussi ce qui se passe pendant les intervalles où la source n'est pas traversée.

#### Solution

Le décalage donne un **réglage du fondamental et de la puissance à fréquence fixe**. Avec un choix approprié de $\beta$, il réduit la distorsion de la tension. En revanche, il diminue la tension utile et introduit des phases de roue libre, pendant lesquelles le courant peut continuer à circuler dans des composants réels et occasionner des pertes. La distorsion est inférieure à celle de la pleine onde pour $0<\beta<\pi/2$, avec un minimum entre ces deux bornes.

Au voisinage de la résonance et avec un courant quasi sinusoïdal, la puissance est proportionnelle au carré du fondamental de la tension à fréquence fixée. On peut donc agir sur elle par $\beta$ sans déplacer la fréquence dans la courbe de résonance.

### Q15

*II).5 — Valeur efficace de la tension.*

> [!INDICATION]
> Le carré de la tension ne prend que deux valeurs. Déterminer la fraction de période où il est non nul.

#### Solution

$u^2$ vaut $E^2$ sur deux intervalles de longueur angulaire $\pi-\beta$ et zéro ailleurs.

$$\boxed{U'=E\sqrt{1-\frac{\beta}{\pi}}}$$

### Q16

*II).6 — Taux de distorsion de la tension.*

> [!INDICATION]
> Substituer les deux valeurs efficaces dans la définition de la distorsion. Vérifier quand on peut diviser par le fondamental.

#### Solution

On utilise le fondamental efficace fourni par le sujet avec la valeur efficace trouvée à la question précédente.

$$\boxed{\tau_H(u)=100\sqrt{\frac{\pi(\pi-\beta)}{8\cos^2(\beta/2)}-1}}$$

Cette expression est définie pour $0\le\beta<\pi$. À $\beta=\pi$, le signal est nul et le taux, rapporté au fondamental, est indéfini.

### Q17

*II).7 — Minimum de distorsion.*

> [!INDICATION]
> Minimiser le carré du taux après simplification. Factoriser sa dérivée pour faire apparaître la fonction $h$ du tableau.

#### Solution

Minimiser le taux revient à minimiser $g=(\tau_H/100)^2$. Sa dérivée vaut

$$g'(\beta)=\frac{\pi}{8\cos^2(\beta/2)}\left[(\pi-\beta)\tan(\beta/2)-1\right]$$

L'angle optimal vérifie donc

$$\boxed{(\pi-\beta)\tan(\beta/2)=1}$$

Pour $y=(\pi-\beta)/2$, la fonction $h(\beta)$ vaut $2y\cot y$. La dérivée de $y\cot y$ a le signe de $\sin y\cos y-y$, strictement négatif. Ainsi, $h$ croît de $0$ à $2$ et son passage par $1$ donne l'unique minimum. Le tableau place cet angle entre $45^\circ$ et $52{,}5^\circ$. Une interpolation au voisinage de $45^\circ$ donne **$\beta_{\rm opt}\simeq47^\circ$**. En prenant $c(45^\circ)\simeq0{,}69$,

$$\left(\frac{\tau_{H,\min}}{100}\right)^2\simeq\frac{0{,}75}{0{,}69}-1$$

Ainsi **$\tau_{H,\min}\simeq29\,\%$**.

Le zéro de la dérivée seul ne suffit pas à établir un minimum. Ici, le facteur extérieur est positif et $h$ franchit une seule fois la valeur $1$. C'est le passage de la dérivée de négative à positive qui établit le minimum global.

### Q18

*II).8 — Allure de la distorsion.*

> [!INDICATION]
> Utiliser le signe de la dérivée de Q17 et évaluer le taux aux deux extrémités pour caler le tracé.

#### Solution

La courbe décroît depuis $\beta=0$ jusqu'au minimum, puis croît jusqu'à $90^\circ$. Aux deux extrémités, la formule donne exactement $100\sqrt{\pi^2/8-1}$. Les repères suivants permettent de tracer la courbe en reliant les points par une courbe lisse.

| $\beta$ en degrés | $0$ | $30$ | $\simeq 47$ | $60$ | $90$ |
|---|---:|---:|---:|---:|---:|
| $\tau_H$ en pourcentage | $48$ | $32$ | $29$ | $31$ | $48$ |

La valeur $50\,\%$ de Q5 résulte de l'approximation imposée sur $\pi^2$.

## Partie III — Étude de la résonance

**Rappel de cours** — Les impédances complexes s'ajoutent en série. Le module fixe le rapport des amplitudes et l'argument donne le déphasage. Un circuit linéaire traite chaque harmonique indépendamment, ce qui permet de recomposer la réponse dans le domaine temporel.

### Q19

*III).1 — Courant en régime sinusoïdal.*

> [!INDICATION]
> Écrire l'impédance complexe des trois dipôles en série. Utiliser séparément son module et son argument.

#### Solution

Posons $X(\omega)=L\omega-1/(C\omega)$, la réactance de la charge. Son impédance est $Z(\omega)=R+\mathrm jX(\omega)$. Le courant efficace est obtenu en divisant $U$ par le module de $Z$ et le déphasage est l'opposé de l'argument de $Z$.

$$\boxed{I=\frac{U}{\sqrt{R^2+X(\omega)^2}}}$$

$$\boxed{\varphi=-\arctan\!\left(\frac{X(\omega)}R\right)}$$

Le courant instantané vaut **$i(t)=\sqrt2\,I\sin(\omega t+\varphi)$**.

La tension sert de référence de phase. Comme le courant est le quotient de la tension par l'impédance, on soustrait l'argument de l'impédance. La partie réelle $R$ étant strictement positive, l'arctangente utilisée donne directement l'argument dans le bon quadrant.

### Q20

*III).2 — Courbes de résonance et de phase.*

> [!INDICATION]
> Étudier les limites de la réactance et repérer sa traversée de zéro. En déduire les points remarquables des deux courbes.

#### Solution

La réactance est strictement croissante, de $-\infty$ à $+\infty$. Le courant est maximal lorsqu'elle s'annule.

$$\boxed{\omega_0=\frac1{\sqrt{LC}}}$$

$$\boxed{I_{\max}=\frac UR}$$

En échelle linéaire, $I$ part de zéro avec une pente $UC$, croît jusqu'au maximum, puis décroît vers zéro en suivant l'équivalent $U/(L\omega)$ à haute pulsation. La phase décroît continûment de $+\pi/2$ à $-\pi/2$ et coupe l'axe des abscisses en $\omega_0$.

### Q21

*III).3 — Facteur de qualité et bande passante.*

> [!INDICATION]
> Traduire le seuil de coupure par une condition sur la réactance. Comparer directement les deux racines positives obtenues.

#### Solution

En divisant l'impédance par $R$, la partie réactive s'écrit sous la forme $Q(\omega/\omega_0-\omega_0/\omega)$.

$$\boxed{Q=\frac{L\omega_0}{R}}$$

Aux deux points à $I_{\max}/\sqrt2$, on a $|X|=R$. En résolvant les deux équations du second degré et en retenant les racines positives, on obtient

$$\omega_1=\frac{\sqrt{R^2+4L/C}-R}{2L}$$

$$\omega_2=\frac{\sqrt{R^2+4L/C}+R}{2L}$$

Leur différence vaut $R/L$, d'où la bande passante exacte.

$$\boxed{\Delta f=\frac R{2\pi L}}$$

On a aussi **$\Delta f=f_0/Q$**.

Le seuil $I_{\max}/\sqrt2$ correspond à une puissance divisée par deux. Les deux pulsations de coupure ne sont pas équidistantes de $\omega_0$ sur un axe linéaire. C'est leur différence algébrique qui donne la bande passante exacte pour tout $Q$.

### Q22

*III).4 — Courant exact en commande pleine onde.*

> [!INDICATION]
> Appliquer la réponse du circuit à chaque harmonique de la tension, puis vérifier la convention d'amplitude utilisée devant chaque sinus.

#### Solution

En régime périodique établi, on applique la superposition. Pour chaque rang impair $n=2k+1$, le pont impose une amplitude crête de tension $4E/(\pi n)$ et l'impédance à utiliser est $Z(n\omega)$. L'amplitude crête $I_n$ et la phase sont

$$\boxed{I_n=\frac{4E}{\pi n\sqrt{R^2+(n\omega L-1/(n\omega C))^2}}}$$

$$\boxed{\varphi_n=-\arctan\!\left(\frac{n\omega L-1/(n\omega C)}R\right)}$$

Le courant exact est

$$\boxed{i(t)=\sum_{k=0}^{\infty}I_{2k+1}\sin\big((2k+1)\omega t+\varphi_{2k+1}\big)}$$

### Q23

*III).5 — Application numérique.*

> [!INDICATION]
> Calculer le produit $LC$. Pour le facteur de qualité, réutiliser la pulsation obtenue afin de simplifier les facteurs $2\pi$.

#### Solution

Les valeurs du sujet donnent $\sqrt{LC}=0{,}05\times10^{-3}\,\mathrm{s}/(2\pi)$. On en déduit

$$f_0=\frac1{2\pi\sqrt{LC}}$$

$$\boxed{f_0=20\,\mathrm{kHz}}$$

La valeur de $Q$ découle de $Q=2\pi f_0L/R$.

$$\boxed{Q=5}$$

### Q24

*III).6 — Harmoniques à la résonance.*

> [!INDICATION]
> Exprimer la réactance au rang $n$ en fonction de $\omega_0 L$. Aux rangs 3 et 5, comparer la partie réactive et la partie résistive de l'impédance.

#### Solution

Dans cette question, $I_n$ désigne la valeur efficace de l'harmonique de rang $n$, selon la demande de l'énoncé. À $\omega=\omega_0$, sa réactance normalisée vaut $Q(n-1/n)$.

$$\boxed{I_1=\frac{2\sqrt2 E}{\pi R}}$$

$$\boxed{I_3=\frac{2\sqrt2 E}{3\pi R\sqrt{1+(8Q/3)^2}}}$$

$$\boxed{I_5=\frac{2\sqrt2 E}{5\pi R\sqrt{1+(24Q/5)^2}}}$$

Avec $E=150\pi\sqrt2\,\mathrm V$ et $R=20\,\Omega$, **$I_1=30\,\mathrm A$**. Les rapports exacts et leurs approximations en négligeant $1$ devant le carré du terme réactif sont

$$\frac{I_3}{I_1}=\frac1{\sqrt{9+64Q^2}}$$

$$\frac{I_3}{I_1}\simeq\frac1{8Q}$$

$$\frac{I_5}{I_1}=\frac1{\sqrt{25+576Q^2}}$$

$$\frac{I_5}{I_1}\simeq\frac1{24Q}$$

Numériquement, les rapports valent environ **$2{,}5\,\%$ et $0{,}83\,\%$**. Les rangs impairs supérieurs sont encore plus faibles. La tension harmonique décroît en $1/n$ et la réactance inductive croît comme $n$, si bien que le courant décroît en $1/n^2$ à grand rang.

Les deux mécanismes d'atténuation se multiplient. Le pont fournit déjà une amplitude de tension proportionnelle à $1/n$. À grand rang, la charge est essentiellement inductive, ce qui ajoute un facteur $1/n$ dans le courant.

### Q25

*III).7 — Validité de l'approximation sinusoïdale.*

> [!INDICATION]
> Exploiter l'orthogonalité des harmoniques, puis rapporter chaque valeur efficace au fondamental.

#### Solution

Par orthogonalité des harmoniques, on additionne les carrés des valeurs efficaces. En gardant les rangs 3 et 5, on trouve

$$\tau_H(i)\simeq100\sqrt{\left(\frac{I_3}{I_1}\right)^2+\left(\frac{I_5}{I_1}\right)^2}$$

$$\boxed{\tau_H(i)\simeq2{,}6\,\%}$$

**Le courant peut être assimilé à son fondamental à la résonance** avec le seuil de $5\,\%$ demandé.

On peut contrôler la troncature sans calculatrice. Pour $n=2k+1$, la formule efficace de Q24 donne $I_n/I_1\le 1/[Q(n^2-1)]$, lui-même inférieur ou égal à $1/(4Qk^2)$. Ainsi,

$$\sum_{k=3}^\infty (I_{2k+1}/I_1)^2\le\frac{1}{16Q^2}\int_2^\infty x^{-4}\,\mathrm dx$$

Pour $Q=5$, cette borne vaut $1/9600$. En l'ajoutant à la somme quadratique des rangs 3 et 5, on obtient encore un taux inférieur à $2{,}9\,\%$.

### Q26

*III).8 — Courant et tension de part et d'autre de la résonance.*

> [!INDICATION]
> Déterminer si le circuit est globalement capacitif ou inductif. Placer le zéro du sinus par rapport au basculement du créneau.

#### Solution

Sur les deux tracés, $u=+E$ de $0$ à $\pi$ et $u=-E$ de $\pi$ à $2\pi$. Le courant est la sinusoïde $I_m\sin(\theta+\varphi)$.

| Cas | Phase et position du maximum positif | Passage descendant par zéro |
|---|---|---|
| $f<f_0$ | $\varphi>0$, maximum en $\pi/2-\varphi$ | $\pi-\varphi$, avant le basculement de $u$ |
| $f>f_0$ | $\varphi<0$, maximum en $\pi/2-\varphi$ | $\pi-\varphi$, après le basculement de $u$ |

Le zéro montant précède $\theta=0$ dans le premier cas et le suit dans le second. Pour le placer sur une période fermée en $2\pi$, on utilise son angle modulo $2\pi$.

### Q27

*III).9 — Courants du transistor et de la diode de $K_1$.*

> [!INDICATION]
> Restreindre le courant de charge à la fenêtre de commande de $K_1$. Dans cette fenêtre, attribuer les portions à chaque composant selon le sens passant.

#### Solution

Dans la fenêtre $0<\theta<\pi$, $T_1$ porte le courant positif $i$ et $D_1$ porte le courant $-i$ quand $i<0$. Les deux courants sont nuls hors de cette fenêtre. En indiquant les seuls intervalles non nuls, on obtient les tracés suivants.

| Cas | $i_{T_1}(\theta)=I_m\sin(\theta+\varphi)$ | $i_{D_1}(\theta)=-I_m\sin(\theta+\varphi)$ |
|---|---|---|
| $f<f_0$ | $0<\theta<\pi-\varphi$ | $\pi-\varphi<\theta<\pi$ |
| $f>f_0$ | $-\varphi<\theta<\pi$ | $0<\theta<-\varphi$ |

Le courant orienté dans la diode est positif pendant sa conduction, car sa flèche est opposée à celle du transistor. Une portion négative du courant de charge est donc retournée au-dessus de l'axe pour tracer $i_{D_1}$.

### Q28

*III).10 — Extinction naturelle.*

> [!INDICATION]
> Regarder si le zéro du courant du transistor précède ou suit l'ouverture commandée. Relier ce décalage au signe de la phase.

#### Solution

**On choisit $f<f_0$.** Le courant est alors en avance sur la tension. Celui de $T_1$ atteint naturellement zéro en $\pi-\varphi$, avant l'ouverture commandée en $\pi$. La diode $D_1$ prend le relais. Pour $f>f_0$, $T_1$ porte encore un courant positif à l'ouverture.

## Partie IV — Asservissement de puissance

**Rappel de cours** — Un comparateur retranche la mesure à la consigne. Pour déterminer le sens réel de la correction, il faut aussi tenir compte du signe du gain de chaque bloc. Une caractéristique statique se linéarise par sa pente au voisinage du point de fonctionnement.

### Q29

*IV).1 — Commande par la fréquence.*

> [!INDICATION]
> Écrire la puissance dissipée dans la résistance en fonction de la valeur efficace du courant. Isoler la grandeur qui dépend de la fréquence de commande.

#### Solution

En commande pleine onde et dans l'approximation du fondamental utilisée pour la courbe du sujet, $U_1$ est fixé par $E$. Comme $P\simeq RI_1^2$, on a

$$\boxed{P(f)\simeq\frac{U_1^2/R}{1+Q^2(f/f_0-f_0/f)^2}}$$

Changer $f$ change la réactance, donc le courant et la puissance moyenne dissipée dans $R$. **La fréquence commande la puissance sur chacune des branches monotones.**

### Q30

*IV).2 — Fréquences pour la puissance de référence.*

> [!INDICATION]
> Porter la puissance de consigne sur l'axe vertical, puis utiliser la monotonie de chaque branche.

#### Solution

Une horizontale à $3P_{\max}/4$ coupe une fois chaque branche de la courbe donnée. **Deux fréquences sont possibles**, l'une inférieure à $f_0$ et l'autre supérieure. Dans le modèle de Q29, en posant $a=1/(Q\sqrt3)$, elles s'écrivent

$$f_-=\frac{f_0}{2}\big(\sqrt{4+a^2}-a\big)$$

$$f_+=\frac{f_0}{2}\big(\sqrt{4+a^2}+a\big)$$

Avec les valeurs de III, **$f_-\simeq18{,}9\,\mathrm{kHz}$ et $f_+\simeq21{,}2\,\mathrm{kHz}$**.

### Q31

*IV).3 — Sens de la correction.*

> [!INDICATION]
> Supposer que la puissance augmente légèrement. Suivre successivement les variations du signal de mesure, de l'erreur, de la fréquence et de la puissance induite.

#### Solution

Le comparateur donne $e=C_{\rm réf}-P_{\rm mes}$. Si $P$ augmente, $P_{\rm mes}$ augmente après filtrage et $e$ diminue. L'OCT étant de gain positif, il fait alors diminuer $f$.

- Sur la branche $f<f_0$, la baisse de $f$ fait baisser $P$. Cette correction s'oppose à la hausse initiale, et le raisonnement s'inverse pour une baisse initiale. **La branche montante est à choisir**.
- Sur la branche $f>f_0$, la baisse de $f$ fait au contraire monter $P$. Le retour est renforçant et amplifie l'écart tant qu'un régime local stable existe. La stabilité dynamique dépend des gains et de la dynamique de la chaîne.

À $f=f_0$, la pente est nulle. Un point nominal à $P_{\max}$ est possible, mais le retour n'y exerce aucune correction au premier ordre. De plus, une baisse du maximum rendrait la consigne inaccessible. **Le sommet ne convient pas à un asservissement robuste.**

Dans le modèle local avec OCT et onduleur statiques et mesure par un passe-bas de dénominateur $D(s)=1+a_1s+a_2s^2$, le polynôme caractéristique est

$$D_{\rm boucle}(s)=a_2s^2+a_1s+1+K_{\rm OCT}A_0K_m$$

Pour $a_1,a_2>0$, ses deux racines sont à partie réelle strictement négative si $1+K_{\rm OCT}A_0K_m>0$. La branche descendante peut satisfaire cette condition sous faible gain tout en amplifiant la perturbation statique. Le signe du retour et la stabilité dynamique sont donc deux vérifications distinctes.

### Q32

*IV).4 — Gain du multiplieur et des capteurs.*

> [!INDICATION]
> Écrire les deux tensions envoyées au multiplieur et suivre les unités de son gain.

#### Solution

Les capteurs délivrent $k_i i(t)$ et $k_v u(t)$. Leur produit est proportionnel à $p(t)=u(t)i(t)$.

$$s(t)=K_0k_ik_v\,p(t)$$

$$\boxed{\frac{s(t)}{p(t)}=1{,}0\times10^{-3}\,\mathrm{V\,W^{-1}}}$$

Le rapport s'entend là où $p(t)\ne0$.

### Q33

*IV).5 — Spectre et mesure de la puissance moyenne.*

> [!INDICATION]
> Utiliser l'identité produit-somme pour un harmonique impair et un sinus à $f$. Identifier la première raie à atténuer et utiliser la pente asymptotique du filtre.

#### Solution

Notons $K_m=K_0k_ik_v$ et $S_0=2K_m E I_m/\pi$. Le produit de chaque harmonique impair de $u$ par le courant sinusoïdal à $f$ produit des raies de somme et de différence, toutes de rang pair. La composante continue vaut $S_0\cos\varphi$. Pour $m\ge1$, le terme oscillant de fréquence $2mf$ s'écrit

$$s_{2m}(t)=S_0\left[\frac{\cos(2m\omega t-\varphi)}{2m+1}-\frac{\cos(2m\omega t+\varphi)}{2m-1}\right]$$

Le tracé unilatéral en amplitude comporte donc les raies suivantes, sans raie aux fréquences impaires.

| Fréquence | $0$ | $f$ | $2f$ | $3f$ | $4f$ | $\cdots$ |
|---|---:|---:|---:|---:|---:|---|
| Amplitude | $S_0\cos\varphi$ | $0$ | $\dfrac{2S_0}{3}\sqrt{\cos^2\varphi+4\sin^2\varphi}$ | $0$ | $\dfrac{2S_0}{15}\sqrt{\cos^2\varphi+16\sin^2\varphi}$ | Raies paires |

Un **passe-bas** conserve la composante continue. Au-delà de la coupure d'un passe-bas du deuxième ordre, la décroissance asymptotique est de $40\,\mathrm{dB}$ par décade. Pour atténuer la raie à $2f$ d'un facteur $100$ en amplitude, on place donc la coupure environ une décade en dessous.

$$\boxed{f_{c,\max}\simeq\frac f5}$$

La valeur exacte dépend de la forme du filtre. Le bloc de mesure s'écrit

```text
i ─► capteur ki ─┐
                ├─► multiplieur K0 ─► passe-bas G0 = 1 ─► Pmes
u ─► capteur kv ─┘
```

Avec $G_0=1$, le **gain statique de mesure est $K_m=10^{-3}\,\mathrm{V\,W^{-1}}$**.

Le passe-bas doit préserver la moyenne tout en éliminant les ondulations. Pour un Butterworth du deuxième ordre, dont la coupure est définie à $-3\,\mathrm{dB}$, le rapport du module au gain statique vaut $1/\sqrt{1+(f_{\rm signal}/f_c)^4}$. L'inégalité à $f_{\rm signal}=2f$ donne exactement

$$f_c\le\frac{2f}{(10^4-1)^{1/4}}$$

On retrouve pratiquement l'estimation asymptotique du corrigé. À la fréquence $f_-$ de Q30, cela représente environ $3{,}8\,\mathrm{kHz}$.

### Q34

*IV).6 — Schéma bouclé et consigne.*

> [!INDICATION]
> Distinguer la relation statique entre la fréquence réelle et l'entrée de l'OCT du gain local de l'onduleur autour du point choisi.

#### Solution

Le bloc aval de l'OCT est l'onduleur, de gain local $A_0=(\mathrm dP/\mathrm df)_*$ autour du point choisi. Le bloc de retour est le capteur de gain statique $K_m$.

```text
Créf ──► (+) comparateur ── e ──► OCT ── f ──► onduleur A0 ──► P
                (−) ▲                                        │
                    └── Pmes ◄── capteur Km (avec filtre) ◄───┘
```

Écrivons la loi de l'OCT $f=K_{\rm OCT}e$ avec $K_{\rm OCT}>0$. Au point d'équilibre voulu de fréquence $f_*$ sur la branche montante, il faut

$$\boxed{e_\infty=\frac{f_*}{K_{\rm OCT}}}$$

L'erreur est donc non nulle pour l'OCT proportionnel décrit. La tension de consigne doit satisfaire

$$\boxed{C_{\rm réf}=K_mP_{\rm réf}+\frac{f_*}{K_{\rm OCT}}}$$

Le modèle de Q29 et les données de III donnent $P_{\max}\simeq18\,\mathrm{kW}$, soit $K_mP_{\rm réf}\simeq13{,}5\,\mathrm V$. La contribution de l'OCT reste symbolique.

La consigne et la mesure sont deux tensions, ce qui explique le facteur $K_m$ devant la puissance demandée. Un OCT polarisé autour de $f_*$ pourrait être décrit en variations et avoir $e_\infty=0$ au point nominal. Dans ce sujet, la loi donnée est une proportionnalité entre $e$ et la fréquence réelle.

### Q35

*IV).7 — Dérive des composants de la charge.*

> [!INDICATION]
> À fréquence fixée, étudier d'abord la variation de la réactance ou de la puissance. Appliquer ensuite le sens de correction établi pour la branche montante.

#### Solution

Écrivons $X=2\pi fL-1/(2\pi f C)$. Sur la branche choisie, $X<0$. À fréquence fixée, augmenter $L$ ou $C$ augmente $X$, qui se rapproche de zéro pour une faible variation. La puissance augmente et le retour abaisse $f$. Inversement, une baisse de $L$ ou $C$ fait relever $f$. La résonance se déplace, tandis que $P_{\max}\simeq U_1^2/R$ reste inchangée si $R$ est fixé.

Pour une variation de $R$ à fréquence fixée, on a

$$\frac{\partial P}{\partial R}=\frac{U_1^2(X^2-R^2)}{(R^2+X^2)^2}$$

Au point nominal, $X^2=R^2/3$. Une petite hausse de $R$ diminue donc $P$ et conduit la boucle à augmenter $f$. Une petite baisse produit les effets inverses. Une forte augmentation de $R$ réduit $P_{\max}$ et peut rendre la puissance voulue inaccessible. C'est le cas dans ce modèle si $R>4R_{\rm nom}/3$. **Le retour proportionnel atténue les petites perturbations avec un écart résiduel à consigne fixe.**

On peut expliciter l'effet d'une petite perturbation d'un paramètre $q$ parmi $R$, $L$ et $C$. À consigne fixe, $\delta f=-K_{\rm OCT}K_m\delta P$ en régime statique. La différentiation de $P(f,q)$ donne alors

$$\delta P=\frac{(\partial P/\partial q)_*\,\delta q}{1+K_{\rm OCT}K_m A_0}$$

Sur la branche montante, le dénominateur est supérieur à $1$. La perturbation est atténuée d'autant plus que le gain de boucle est grand.

## Partie V — Modélisation thermique

**Rappel de cours** — Dans l'analogie thermique, un écart de température joue le rôle d'une tension et une puissance celui d'un courant. La résistance relie flux et différence de potentiel, tandis que la capacité règle le débit absorbé pendant un transitoire. Pour l'ailette, la conduction longitudinale et l'échange sur la surface sont deux termes du même bilan.

### Q36

*V).1.a — Loi de Fourier.*

> [!INDICATION]
> Le flux est dirigé vers les températures plus basses. Écrire d'abord la loi dans l'espace, puis réduire le gradient à la seule direction utile.

#### Solution

Le vecteur densité de courant thermique vérifie

$$\boxed{\vec j_{\rm th}=-\lambda\nabla T}$$

Le transfert est unidimensionnel suivant $Ox$, donc

$$\boxed{\vec j_{\rm th}=-\lambda\,\frac{\partial T}{\partial x}\,\vec e_x}$$

### Q37

*V).1.b — Équation de diffusion avec source.*

> [!INDICATION]
> Isoler une tranche et compter séparément la puissance qui entre, celle qui sort et celle qui est produite dans son volume.

#### Solution

Le débit thermique selon $+Ox$ vaut $P(x,t)=S j_x(x,t)$. Sur la tranche d'épaisseur $\mathrm dx$, la variation d'énergie interne est la différence entre les puissances entrante et sortante, augmentée de la production interne.

$$\rho c S\,\mathrm dx\,\frac{\partial T}{\partial t}=P(x,t)-P(x+\mathrm dx,t)+P_v S\,\mathrm dx$$

En divisant par le volume et en utilisant Fourier à la limite $\mathrm dx\to0$, on obtient

$$\boxed{\rho c\,\frac{\partial T}{\partial t}=\lambda\,\frac{\partial^2T}{\partial x^2}+P_v}$$

La source volumique doit être multipliée par le volume avant d'être ajoutée au bilan. Avec $T$ en kelvins, chaque terme de l'équation finale est une puissance volumique. Dans un matériau à conductivité variable, la forme issue du bilan s'écrit avec la dérivée du flux, par exemple $\partial_x(\lambda\,\partial_x T)$ à une dimension.

### Q38

*V).2 — Cellule électrothermique.*

> [!INDICATION]
> Associer la chute de température le long de la tranche à une résistance et la variation d'énergie interne à un stockage capacitif.

#### Solution

La puissance $P$ joue le rôle du courant électrique et $T-T_{\rm réf}$ celui de la tension. La chute de température le long de l'élément est, au premier ordre, $P(x,t)\,\mathrm dx/(\lambda S)$, d'où la résistance série

$$\boxed{\mathrm dR_{\rm th}=\frac{\mathrm dx}{\lambda S}}$$

Le débit dérivé dans la branche de stockage est $\rho c S\,\mathrm dx\,\partial T/\partial t$. Comme $T_{\rm réf}$ est constante, il est égal à $\mathrm dC_{\rm th}\,\partial (T-T_{\rm réf})/\partial t$, d'où

$$\boxed{\mathrm dC_{\rm th}=\rho c S\,\mathrm dx}$$

Une capacité thermique s'exprime en $\mathrm{J\,K^{-1}}$, puisqu'il s'agit d'une quantité d'énergie stockée par kelvin d'élévation. Une résistance thermique s'exprime en $\mathrm{K\,W^{-1}}$, puisqu'elle relie un écart de température à un débit de chaleur.

### Q39

*V).3 — Grandeurs linéiques.*

> [!INDICATION]
> Revenir à la définition d'une grandeur par unité de longueur et contrôler les unités.

#### Solution

On divise les valeurs d'une cellule par sa longueur.

$$\boxed{\Lambda_x=\frac1{\lambda S}}$$

$$\boxed{\Gamma_x=\rho c S}$$

Leurs unités respectives sont $\mathrm{K\,W^{-1}\,m^{-1}}$ et $\mathrm{J\,K^{-1}\,m^{-1}}$.

### Q40

*V).4 — Équations de la chaîne.*

> [!INDICATION]
> Appliquer aux bornes d'une cellule la relation constitutive de la résistance et écrire au nœud le bilan des débits de chaleur.

#### Solution

La relation aux bornes de la résistance et le bilan des courants au nœud fournissent, à la limite des petites cellules,

$$\boxed{\frac{\partial T}{\partial x}=-\Lambda_x P}$$

$$\boxed{\frac{\partial P}{\partial x}=-\Gamma_x\frac{\partial T}{\partial t}}$$

### Q41

*V).5 — Retour à l'équation de la chaleur.*

> [!INDICATION]
> Dériver en espace l'équation qui contient la température et remplacer la dérivée du débit thermique par l'autre équation.

#### Solution

On dérive la première équation suivant $x$, avec $\Lambda_x$ constant, et on substitue la seconde.

$$\frac{\partial^2 T}{\partial x^2}=\Lambda_x\Gamma_x\frac{\partial T}{\partial t}$$

Le produit $\Lambda_x\Gamma_x$ vaut $\rho c/\lambda$. On retrouve l'équation homogène.

$$\boxed{\rho c\,\frac{\partial T}{\partial t}=\lambda\,\frac{\partial^2 T}{\partial x^2}}$$

### Q42

*V).6 — Modèle numérique d'un dispositif réel.*

> [!INDICATION]
> Transposer le bilan local à de petits volumes, y compris au voisinage d'une interface entre matériaux.

#### Solution

On **maille le dispositif** en petits volumes adaptés à sa géométrie et aux interfaces entre matériaux. Chaque volume reçoit une capacité $\rho c V$ et, le cas échéant, une production thermique $P_v V$. Les conductances entre volumes sont calculées à partir des dimensions et des conductivités de part et d'autre des interfaces. On impose les conditions de contact, les conditions aux limites et l'état initial, puis on résout numériquement les bilans couplés et on vérifie la convergence en raffinant le maillage.

### Q43

*V).7 — Équation du modèle jonction–boîtier.*

> [!INDICATION]
> Pour lire la relation temporelle, multiplier d'abord le transfert par son dénominateur. Vérifier le résultat par les deux bilans de puissance du schéma.

#### Solution

Posons $\Theta_j=T_j-T_a$, $\Theta_b=T_b-T_a$, $A=R_{jb}R_{ba}C_jC_b$, $B_{\rm imp}=R_{jb}C_b+R_{ba}C_b+R_{ba}C_j$ et $M=R_{jb}R_{ba}C_b$. En remplaçant $\mathrm j\omega$ par l'opérateur de dérivation dans l'expression imprimée, on lit

$$A\ddot\Theta_j+B_{\rm imp}\dot\Theta_j+\Theta_j=(R_{jb}+R_{ba})p+M\dot p$$

Le coefficient de $\dot\Theta_j$ présente une coquille. En effet, le bilan du schéma aux deux nœuds donne

$$C_j\dot\Theta_j=p-\frac{\Theta_j-\Theta_b}{R_{jb}}$$

$$C_b\dot\Theta_b=\frac{\Theta_j-\Theta_b}{R_{jb}}-\frac{\Theta_b}{R_{ba}}$$

En éliminant $\Theta_b$, on obtient l'équation **du circuit représenté**, que l'on utilise dans la suite.

$$\boxed{A\ddot\Theta_j+B\dot\Theta_j+\Theta_j=(R_{jb}+R_{ba})p+M\dot p}$$

$$B=C_j(R_{jb}+R_{ba})+R_{ba}C_b$$

Le gain continu doit correspondre à la traversée de $R_{jb}$ puis de $R_{ba}$. Ce test confirme le terme constant mais ne suffit pas à repérer la coquille sur le terme de dérivation. C'est l'association de chaque capacité à son propre nœud qui permet de déterminer ce coefficient.

### Q44

*V).8 — Réponse indicielle et temps de réponse.*

> [!INDICATION]
> Séparer la solution constante des exponentielles. Calculer la pente initiale au nœud de la jonction avant de faire l'approximation à deux échelles de temps.

#### Solution

Pour $t>0$, $p=P_0$ est constante, et l'équation devient

$$A\ddot\Theta_j+B\dot\Theta_j+\Theta_j=(R_{jb}+R_{ba})P_0$$

Les températures sont continues en $0$. Au tout début, les températures nodales sont égales et toute la puissance est stockée à la jonction. Ainsi $\Theta_j(0)=0$ et $\dot\Theta_j(0^+)=P_0/C_j$. On pose $\Delta_\infty=P_0(R_{jb}+R_{ba})$.

$$\tau_{\rm rapide}=\frac{B-\sqrt{B^2-4A}}2$$

$$\tau_{\rm lente}=\frac{B+\sqrt{B^2-4A}}2$$

$$\boxed{T_j(t)=T_a+\Delta_\infty-a_{\rm rapide}e^{-t/\tau_{\rm rapide}}-a_{\rm lente}e^{-t/\tau_{\rm lente}}}$$

Les conditions initiales donnent

$$a_{\rm rapide}=\frac{P_0/C_j-\Delta_\infty/\tau_{\rm lente}}{1/\tau_{\rm rapide}-1/\tau_{\rm lente}}$$

$$a_{\rm lente}=\Delta_\infty-a_{\rm rapide}$$

Dans la limite $R_{ba}\gg R_{jb}$ et $C_b\gg C_j$, ces expressions donnent $\tau_{\rm rapide}\simeq R_{jb}C_j$, $\tau_{\rm lente}\simeq R_{ba}C_b$, $a_{\rm rapide}\simeq P_0R_{jb}$ et $a_{\rm lente}\simeq P_0R_{ba}$. Numériquement, la montée rapide est d'environ $0{,}75\,\mathrm K$ en quelques fois $25\,\mathrm{ms}$ et la montée lente est d'environ $30\,\mathrm K$ sur une constante de temps de $40\,\mathrm s$. La courbe part de $30\,^\circ\mathrm C$ avec une pente de $30\,\mathrm{K\,s^{-1}}$, présente un épaulement vers $30{,}75\,^\circ\mathrm C$ sur les temps intermédiaires, puis croît vers l'asymptote à $60{,}75\,^\circ\mathrm C$.

Le modèle à temps séparés fournit les points de tracé suivants.

| $t$ | $0$ | $25\,\mathrm{ms}$ | $0{,}10\,\mathrm s$ | $40\,\mathrm s$ | $120\,\mathrm s$ | $+\infty$ |
|---|---:|---:|---:|---:|---:|---:|
| $T_j$ en $^\circ\mathrm C$ | $30{,}00$ | $30{,}49$ | $30{,}81$ | $49{,}71$ | $59{,}26$ | $60{,}75$ |

Le temps de réponse usuel se mesure à $5\,\%$ de **l'élévation finale** $\Delta_\infty$. À cet instant, le mode rapide est négligeable.

$$t_r\simeq\tau_{\rm lente}\ln\!\left(\frac{a_{\rm lente}}{0{,}05\,\Delta_\infty}\right)$$

$$\boxed{t_r\simeq1{,}2\times10^2\,\mathrm s}$$

Si l'on prend littéralement $5\,\%$ de $60{,}75$ sur l'échelle Celsius, le dernier écart permis est $3{,}04\,\mathrm K$ et le modèle à temps séparés donne environ $92\,\mathrm s$. Cette lecture dépend de l'origine de l'échelle.

Pour estimer les deux temps, utiliser leur somme $B$ et leur produit $A$. Quand ils sont très séparés, le plus grand est proche de $B$ et le plus petit est proche de $A/B$, ce qui évite la soustraction de deux nombres presque égaux. Avec les données exactes du circuit, les deux temps valent environ $24{,}4\,\mathrm{ms}$ et $41{,}0\,\mathrm s$. Le temps à $5\,\%$ de l'élévation vaut alors environ $122\,\mathrm s$. Le tracé bénéficie d'un agrandissement des premières dizaines de millisecondes pour faire apparaître l'épaulement initial.

### Q45

*V.9) — Limite thermique de l'interrupteur.*

> [!INDICATION]
> Examiner le circuit thermique quand les températures ont cessé de varier. Suivre le débit de chaleur entre la jonction et l'air.

#### Solution

À l'équilibre, le même débit $P_0$ parcourt successivement $R_{jb}$ et $R_{ba}$. La température de jonction est donc

$$\boxed{T_{j,\infty}=T_a+P_0(R_{jb}+R_{ba})}$$

On obtient $T_{j,\infty}=60{,}75\,^\circ\mathrm C$ avec les valeurs données, soit environ $61\,^\circ\mathrm C$. La montée est monotone et le seuil de $100\,^\circ\mathrm C$ n'est jamais atteint. **L'interrupteur ne sera pas endommagé par cet échauffement selon le modèle.**

### Q46

*V).10 — Réponse aux fluctuations de la puissance.*

> [!INDICATION]
> Distinguer la fréquence de répétition du cycle d'un interrupteur de celle du courant vu par la source. Étudier le transfert à pulsation élevée.

#### Solution

Un interrupteur individuel répète son cycle de pertes à chaque période de commande. **Le fondamental est à $f$** pour la forme de puissance usuelle, sans symétrie de demi-période. Au-dessus de $1\,\mathrm{kHz}$, la pulsation vérifie $\omega\tau_{\rm rapide}\gg1$. Le transfert thermique se ramène alors au quotient des termes de plus hauts degrés de son numérateur et de son dénominateur.

$$H(\mathrm j\omega)\sim\frac1{\mathrm j\omega C_j}$$

À $1\,\mathrm{kHz}$, le gain est d'environ $3{,}2\times10^{-4}\,\mathrm{K\,W^{-1}}$, contre $2{,}05\,\mathrm{K\,W^{-1}}$ en continu. Les rangs supérieurs sont encore plus atténués. La température suit donc essentiellement la **puissance moyenne**, avec une faible ondulation.

Le raisonnement sépare la composante continue du régime périodique. La composante moyenne élève la température de $P_{\rm moyen}(R_{jb}+R_{ba})$. À haute fréquence, la capacité $C_j$ absorbe et restitue l'essentiel de la variation d'énergie au rythme du découpage, d'où la faible amplitude thermique calculée.

### Q47

*V).11.1 — Unité de $h$.*

> [!INDICATION]
> Isoler $h$ dans la loi d'échange et utiliser les unités de puissance, de surface et d'écart de température.

#### Solution

L'écart de température s'exprime en kelvins et la puissance par unité de surface en watts par mètre carré. Ainsi,

$$\boxed{[h]=\mathrm{W\,m^{-2}\,K^{-1}}}$$

### Q48

*V).11.2 — Bilan d'une tranche d'ailette.*

> [!INDICATION]
> Distinguer les deux sections traversées par conduction et la surface latérale qui échange avec l'air.

#### Solution

Soient $S_a=ab$ la section et $\mathcal P=2(a+b)$ le périmètre mouillé. La tranche d'épaisseur $\mathrm dx$ présente une aire latérale $\mathcal P\,\mathrm dx$. À l'état stationnaire, il n'y a ni stockage ni production interne. Avec $F(x)$ la puissance conduite vers $+Ox$,

$$\boxed{F(x)-F(x+\mathrm dx)=h\mathcal P(T(x)-T_a)\,\mathrm dx}$$

La section $ab$ intervient dans la puissance qui circule suivant l'axe. L'échange avec l'air se fait en revanche sur les quatre faces latérales et dépend de leur aire totale, $2(a+b)\,\mathrm dx$. La face terminale intervient séparément dans la condition de bord.

### Q49

*V).11.3 — Équation différentielle de l'ailette.*

> [!INDICATION]
> Diviser le bilan par l'épaisseur de la tranche, puis remplacer le débit par l'expression issue de la loi de Fourier.

#### Solution

La loi de Fourier donne $F(x)=-\lambda' S_a T'(x)$. La limite du bilan de tranche conduit à

$$\boxed{T''(x)-\frac{h\mathcal P}{\lambda' S_a}\big(T(x)-T_a\big)=0}$$

### Q50

*V).11.4 — Longueur caractéristique.*

> [!INDICATION]
> Après avoir soustrait la température de l'air, comparer l'équation à celle d'un profil exponentiel.

#### Solution

Le coefficient de $T-T_a$ a la dimension d'un inverse de longueur au carré. En posant $\theta=T-T_a$, l'équation s'écrit $\theta''=\theta/\delta^2$ avec

$$\boxed{\delta=\sqrt{\frac{\lambda' ab}{2h(a+b)}}}$$

### Q51

*V).11.5 — Profil d'une ailette longue.*

> [!INDICATION]
> Écrire les deux exponentielles possibles et sélectionner la solution compatible avec la température loin de la base.

#### Solution

Pour $L\gg\delta$, on assimile l'ailette à un domaine semi-infini. La solution générale pour $\theta$ est une combinaison de $e^{-x/\delta}$ et $e^{x/\delta}$. La condition $\theta\to0$ à grande distance élimine le terme croissant et $\theta(0)=T_b-T_a$ fixe le coefficient restant.

$$\boxed{T(x)=T_a+(T_b-T_a)e^{-x/\delta}}$$

Le contraste à l'emplanture vaut $40\,\mathrm K$.

La longueur $\delta$ donne une échelle de tracé. À la distance $\delta$, l'écart à l'air a été divisé par $e$ et, à quelques $\delta$, il ne subsiste qu'une petite fraction du contraste initial. La forme exponentielle reste une approximation près de l'extrémité réelle.

### Q52

*V).11.6 — Puissance élémentaire latérale.*

> [!INDICATION]
> Connaissant le profil, appliquer la loi d'échange à la seule aire latérale d'une tranche.

#### Solution

La surface d'échange latérale de la tranche vaut $\mathcal P\,\mathrm dx$. En y appliquant la loi de transfert air–ailette,

$$\boxed{\mathrm dP=h\mathcal P(T_b-T_a)e^{-x/\delta}\,\mathrm dx}$$

### Q53

*V).11.7 — Puissance totale évacuée.*

> [!INDICATION]
> Intégrer la puissance élémentaire. Utiliser le fait que la décroissance se produit sur une distance bien plus petite que $L$.

#### Solution

L'intégrale de $e^{-x/\delta}$ sur $[0,+\infty[$ vaut $\delta$. Pour l'ailette longue,

$$\boxed{P=h\mathcal P\delta(T_b-T_a)}$$

Si l'on arrête l'intégration du profil approché à $L$, elle est multipliée par $1-e^{-L/\delta}$, très proche de l'unité. Le transfert par la face terminale est négligeable dans cette limite.

### Q54

*V).11.8 — Puissance fournie à l'entrée de l'ailette.*

> [!INDICATION]
> Calculer le gradient au contact du boîtier et utiliser la définition de la longueur caractéristique pour comparer les deux expressions.

#### Solution

À l'emplanture, la puissance conduite est $P_0=-\lambda'S_a T'(0)$. Le profil exponentiel donne

$$\boxed{P_0=\frac{\lambda'S_a}{\delta}(T_b-T_a)}$$

Comme $\delta^2=\lambda'S_a/(h\mathcal P)$, **$P_0=P$** dans le modèle de l'ailette longue. Toute la puissance entrante est évacuée à l'état stationnaire.

L'égalité des puissances fournit un contrôle du signe. La température diminue à partir de l'emplanture, donc la dérivée y est négative et la puissance conduite dans le sens $+Ox$ est positive. En régime stationnaire, l'ailette évacue cette puissance par sa surface.

### Q55

*V).11.9 — Résistance thermique.*

> [!INDICATION]
> Former le rapport entre l'écart de température et la puissance évacuée. Le comparer à celui obtenu par Fourier dans un barreau sans perte latérale.

#### Solution

En divisant l'écart de température par la puissance transportée à l'emplanture, on obtient

$$\boxed{R_\infty=\frac{\delta}{\lambda'S_a}}$$

Un barreau de longueur $L$ sans transfert latéral a la résistance axiale $R=L/(\lambda'S_a)$, d'où

$$\boxed{\frac{R_\infty}{R}=\frac{\delta}{L}}$$

### Q56

*V).12 — Condition à l'emplanture.*

> [!INDICATION]
> Au contact supposé idéal, déterminer quelle température est imposée à l'extrémité gauche.

#### Solution

L'emplanture est au contact du boîtier, dont la température est imposée. Avec un contact idéal,

$$\boxed{T(0)=T_b}$$

### Q57

*V).13 — Condition à la face terminale.*

> [!INDICATION]
> Faire le bilan sur la face droite en considérant séparément le débit conduit et le débit cédé à l'air.

#### Solution

La face terminale d'aire $S_a$ échange avec l'air. À l'état stationnaire, la puissance conduite jusqu'à cette face sort par échange avec l'air.

$$F(L)=h S_a\big(T(L)-T_a\big)$$

D'après Fourier,

$$\boxed{T'(L)=-\frac h{\lambda'}\big(T(L)-T_a\big)}$$

La condition terminale relie la dérivée et la valeur de la température au même point. Une extrémité isolée aurait un flux imposé nul. Ici, l'air est en contact avec la face et la loi d'échange s'applique à son aire entière.

### Q58

*V).14 — Profil de température pour une longueur finie.*

> [!INDICATION]
> Prendre $L-x$ comme variable dans la solution générale. Appliquer d'abord la condition de flux de bout, puis la température imposée à la base.

#### Solution

En prenant $L-x$ pour variable, on écrit $\theta(x)=u\cosh((L-x)/\delta)+v\sinh((L-x)/\delta)$. La condition terminale donne $v=\eta u$ avec $\eta=h\delta/\lambda'$. En imposant ensuite $T(0)=T_b$, on obtient

$$\boxed{T(x)=T_a+(T_b-T_a)\frac{\cosh((L-x)/\delta)+\eta\sinh((L-x)/\delta)}{\cosh(L/\delta)+\eta\sinh(L/\delta)}}$$

Le choix de $L-x$ annule l'argument des fonctions hyperboliques à l'extrémité. La valeur et la dérivée y isolent chacune un seul coefficient, ce qui évite de résoudre un système à deux équations comportant des exponentielles de signes opposés.

### Q59

*V).15 — Longueur minimale de l'ailette.*

> [!INDICATION]
> Évaluer le profil à l'extrémité, puis utiliser la monotonie du dénominateur pour passer du seuil à une inégalité sur la longueur.

#### Solution

À $x=L$, le facteur numérateur du profil vaut $1$. Le rapport demandé vaut donc l'inverse de $\cosh(L/\delta)+\eta\sinh(L/\delta)$, qui est croissante avec $L$. La longueur seuil $L_*$ est la solution positive de

$$\boxed{\cosh(L_*/\delta)+\frac{h\delta}{\lambda'}\sinh(L_*/\delta)=20}$$

**L'inégalité stricte est satisfaite pour $L>L_*$.**

## Partie VI — Pertes dans les interrupteurs

**Rappel de cours** — La puissance instantanée dissipée par un composant en convention récepteur est le produit de sa tension par son courant. L'intégrale sur un événement donne une énergie en joules. La puissance moyenne s'obtient en divisant l'énergie par le temps d'observation.

### Q60

*VI).1 — Pertes par conduction.*

> [!INDICATION]
> Dans la fenêtre de commande, placer le zéro de la sinusoïde. Intégrer la puissance de chaque composant sur sa durée de conduction, en rapportant le résultat à la période entière.

#### Solution

Pour $0<\varphi<\pi/2$, l'interrupteur $K_1$ est sollicité de $\theta=0$ à $\theta=\pi$. On trace les deux courants avec les conventions de la figure.

| Courant | Intervalle non nul | Valeur |
|---|---|---|
| $i_{T_1}$ | $0<\theta<\pi-\varphi$ | $I_m\sin(\theta+\varphi)$ |
| $i_{D_1}$ | $\pi-\varphi<\theta<\pi$ | $-I_m\sin(\theta+\varphi)$ |

Le courant transistor part de $I_m\sin\varphi$, atteint $I_m$ en $\pi/2-\varphi$, puis devient nul. Le courant diode part de zéro en $\pi-\varphi$, croît jusqu'à $I_m\sin\varphi$ juste avant $\pi$, puis devient nul. Les deux courants sont nuls sur $]\pi,2\pi[$.

Chaque composant dissipe $V_0$ fois son courant. En intégrant sur son intervalle de conduction et en divisant par $2\pi$, on obtient

$$\boxed{P_{T_1}=\frac{V_0 I_m}{2\pi}(1+\cos\varphi)}$$

$$\boxed{P_{D_1}=\frac{V_0 I_m}{2\pi}(1-\cos\varphi)}$$

$$\boxed{P_{\rm cond}=\frac{V_0I_m}{\pi}}$$

Un calcul de puissance moyenne doit compter les instants où le composant est bloqué. Le dénominateur de chaque moyenne angulaire est donc $2\pi$. Les termes en $\cos\varphi$ se compensent lorsque l'on additionne les pertes du transistor et de sa diode.

### Q61

*VI).2 — Pertes par commutation.*

> [!INDICATION]
> Superposer les deux rampes sur le même intervalle. Multiplier leurs valeurs instantanées et calculer l'aire sous la courbe.

#### Solution

La figure donne une tension qui décroît linéairement de $E$ à zéro et un courant qui augmente linéairement de zéro à $I_0$, tous deux pendant $[0,t_c]$. Le modèle néglige $V_0$ devant $E$ dans cette phase.

$$p(t)=EI_0\frac{t}{t_c}\left(1-\frac{t}{t_c}\right)$$

La courbe de commutation est une parabole concave, nulle en $0$ et $t_c$, de maximum $EI_0/4$ en $t_c/2$. Son aire vaut $EI_0t_c/6$. Avec une fermeture modélisée par période pour le composant,

$$\boxed{P_{\rm com}=\frac{EI_0t_c}{6}f}$$

$$\boxed{P_0=\frac{V_0I_m}{\pi}+\frac{EI_0t_c}{6}f}$$

La forme parabolique vient du recouvrement de la tension et du courant pendant la commutation. Pour intégrer, poser $x=t/t_c$. L'intégrale de $x(1-x)$ sur $[0,1]$ vaut $1/6$, et le changement de variable ramène un facteur $t_c$. Multiplier ensuite l'énergie par la fréquence donne des watts.

### Q62

*VI).3 — Évolution des pertes avec la fréquence.*

> [!INDICATION]
> Séparer dans la puissance moyenne la contribution constante de celle qui dépend de $f$. Pour trouver le seuil, égaler les deux contributions.

#### Solution

La courbe de $P_0$ est une droite d'ordonnée à l'origine $V_0I_m/\pi$ et de pente $EI_0t_c/6$. Avec les données, **$P_{\rm cond}=5{,}0\,\mathrm W$** et la pente est **$0{,}080\,\mathrm{W\,kHz^{-1}}$**.

| $f$ en $\mathrm{kHz}$ | $10$ | $20$ | $30$ |
|---|---:|---:|---:|
| $P_0$ en $\mathrm W$ | $5{,}8$ | $6{,}6$ | $7{,}4$ |

À l'égalité des deux puissances, la fréquence vaut

$$f_{\rm croisement}=\frac{6V_0I_m}{\pi EI_0t_c}$$

$$\boxed{f_{\rm croisement}=62{,}5\,\mathrm{kHz}}$$

Les pertes de commutation dominent au-delà de cette valeur, supérieure à toute la plage demandée, dans le modèle où $I_0$ et $t_c$ sont tenus constants.

## Bilan

Pour tracer un pont, déterminer d'abord le rail connecté à chaque point milieu, puis suivre le courant pour identifier le transistor ou la diode active. Les signes des puissances découlent des références de tension et de courant choisies.

Le RLC série fournit deux outils réutilisables. Le déphasage change de signe à la résonance et fixe la chronologie des commutations. La réponse harmonique donne un critère quantitatif pour remplacer un courant déformé par son fondamental. Refaire Q21 et Q25 permet de s'entraîner à justifier une bande passante et une troncature.

Dans une boucle de puissance, distinguer la pente locale de la caractéristique, le signe du retour et la commande nécessaire en régime établi. Le spectre du produit $ui$ détermine la coupure du filtre de mesure. Les questions Q31 à Q35 permettent de travailler ces trois calculs sur un même schéma.

En thermique, partir des bilans de flux et des conditions aux limites avant de résoudre les équations. Le réseau jonction–boîtier distingue stockage et évacuation, puis l'ailette distingue section conductrice, surface d'échange et face terminale. Pour les pertes, calculer l'énergie d'un événement avant de la convertir en puissance par sa fréquence de répétition.
