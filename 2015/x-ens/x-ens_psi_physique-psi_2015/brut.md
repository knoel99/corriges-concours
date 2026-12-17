# X-ENS PSI — Physique PSI 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures, sans document ni calculatrice. Elle étudie le convertisseur qui alimente le bobinage d'une table à induction. Les parties I à III établissent les formes d'onde et les conditions de fonctionnement du pont chargé par un RLC série. La partie IV asservit la puissance par la fréquence. Les parties V et VI étudient la température des interrupteurs, l'évacuation de la chaleur par une ailette et les pertes électriques. Les 62 questions sont numérotées dans l'ordre de lecture, avec leur repère d'origine sous chaque titre.

## Partie I — Structure et commande pleine onde

### Q1

*I).1.1 — Nature de la charge.*

#### Solution

À l'échelle d'une commutation, l'inductance en série impose la continuité de $i$. La charge se comporte donc comme une **source de courant**, alors que l'alimentation est une source idéale de tension. Fermer simultanément les deux interrupteurs d'un bras court-circuiterait cette dernière. Les ouvrir simultanément couperait le passage du courant de charge. **Chaque bras est commandé de façon complémentaire** dans le modèle idéal.

### Q2

*I).1.2 — Chronogrammes.*

#### Solution

La tension $u$ est le potentiel du point milieu gauche moins celui du point milieu droit. La tension $u_1$ est celle du rail supérieur mesurée par rapport au point milieu gauche. Les valeurs suivantes définissent les tracés sur une période, prolongés périodiquement.

| Temps | Interrupteurs passants | $u$ | $u_1$ | $i'$ |
|---|---|---:|---:|---:|
| $0<t<T/2$ | $K_1$ et $K'_2$ | $E$ | $0$ | $i$ |
| $T/2<t<T$ | $K'_1$ et $K_2$ | $-E$ | $E$ | $-i$ |

Le courant $i(t)=I_m\sin(\omega t+\varphi)$ part de $I_m\sin\varphi<0$, s'annule en $t_0=-\varphi/\omega$, puis de nouveau en $T/2+t_0$. Il atteint $I_m$ en $(\pi/2-\varphi)/\omega$, puis $-I_m$ une demi-période plus tard. Le courant $i'$ répète le tronçon du premier demi-cycle tous les $T/2$, avec un saut de $-I_m\sin\varphi$ à $I_m\sin\varphi$ à chaque commutation. Il est négatif au début de chaque demi-période, pendant $t_0$.

### Q3

*I).1.3 — Valeur efficace.*

#### Solution

Comme $u^2(t)=E^2$ presque partout, la moyenne de $u^2$ vaut $E^2$. Ainsi, **$U=E$**.

### Q4

*I).1.4 — Fondamental de la tension.*

#### Solution

Le créneau $u$ coïncide avec celui de la décomposition fournie. Son fondamental a une amplitude crête $4E/\pi$, d'où

$$\boxed{U_1=\frac{2\sqrt{2}}{\pi}E}$$

### Q5

*I).1.5.a — Distorsion de la tension.*

#### Solution

En substituant $U$ et $U_1$ dans la définition, on obtient le taux, exprimé en pourcentage.

$$\boxed{\tau_H(u)=100\sqrt{\frac{\pi^2}{8}-1}}$$

Avec $\pi^2\simeq 10$, **$\tau_H(u)\simeq 50\,\%$**.

### Q6

*I).1.5.b — Distorsion du courant.*

#### Solution

Le courant supposé purement sinusoïdal donne **$\tau_H(i)=0$**. La charge RLC est sélective. Au voisinage de sa résonance, son impédance est plus faible pour le fondamental que pour les harmoniques supérieurs. Ceux-ci contribuent donc moins au courant qu'à la tension.

### Q7

*I).1.6 — Courant moyen fourni par la source.*

#### Solution

L'opposition de phase entre les deux demi-cycles de $i$ et le changement de signe introduit par le pont donnent deux demi-cycles identiques de $i'$. On intègre le premier, y compris sa partie négative.

$$I'=\frac{I_m}{\pi}\int_0^\pi \sin(\theta+\varphi)\,\mathrm d\theta$$

$$\boxed{I'=\frac{2I_m}{\pi}\cos\varphi}$$

### Q8

*I).1.7 — Puissance absorbée par la charge.*

#### Solution

La puissance instantanée en convention récepteur vaut $ui$. Puisque $i$ est supposé sinusoïdal, seul le fondamental de $u$ contribue à la moyenne.

$$\boxed{P=\frac{2EI_m}{\pi}\cos\varphi}$$

On retrouve **$P=RI_m^2/2$**, car $L$ et $C$ restituent sur une période l'énergie qu'ils emmagasinent et la projection en phase de la maille fondamentale donne $RI_m=(4E/\pi)\cos\varphi$.

### Q9

*I).1.8 — Puissance fournie par la source.*

#### Solution

La source est à tension constante et $i'$ est orienté dans le sens du courant débité.

$$\boxed{P'=\frac{2EI_m}{\pi}\cos\varphi}$$

**$P'=P$**. Le pont idéal ne dissipe aucune puissance. Quand $i'<0$, l'énergie circule de la charge vers la source.

### Q10

*I).1.9 — Intervalles de conduction.*

#### Solution

Dans une diagonale commandée, le transistor conduit pour un courant dirigé du rail haut vers le rail bas à travers la charge. Quand le courant est opposé, la diode antiparallèle du même interrupteur conduit.

| Intervalle angulaire | Intervalle temporel | Composants conducteurs |
|---|---|---|
| $0<\theta<-\varphi$ | $0<t<-\varphi/\omega$ | $D_1$ et $D'_2$ |
| $-\varphi<\theta<\pi$ | $-\varphi/\omega<t<T/2$ | $T_1$ et $T'_2$ |
| $\pi<\theta<\pi-\varphi$ | $T/2<t<T/2-\varphi/\omega$ | $D'_1$ et $D_2$ |
| $\pi-\varphi<\theta<2\pi$ | $T/2-\varphi/\omega<t<T$ | $T'_1$ et $T_2$ |

## Partie II — Commande décalée

### Q11

*II).1 — Tensions et trajets du courant.*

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

#### Solution

Après le changement de variable $\alpha=\theta-\beta/2$, le créneau à trois niveaux est impair et possède un plateau positif centré en $\alpha=\pi/2$. Sa projection sur $\cos\alpha$ est nulle et sa projection sur $\sin\alpha$ est positive pour $\beta<\pi$. **Le fondamental est donc une sinusoïde retardée de $\beta/2$ par rapport au fondamental pleine onde**. Son maximum se situe au milieu du plateau positif, en $\theta=(\pi+\beta)/2$. Ses passages par zéro sont en $\beta/2$ et $\pi+\beta/2$.

L'impédance de la charge à la pulsation $\omega$ reste identique, donc la phase du courant par rapport au nouveau fondamental est toujours $\varphi$.

$$\boxed{i(\theta)=I_m\sin(\theta-\beta/2+\varphi)}$$

Pour le tracé, le zéro montant se situe en $\theta=\beta/2-\varphi$, le maximum un quart de période plus loin et le zéro descendant une demi-période plus loin. Les repères sont pris modulo $2\pi$. Pour $\beta=\pi$, la tension et le courant établi sont nuls.

### Q13

*II).3 — Courant débité par la source.*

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

#### Solution

Le décalage donne un **réglage du fondamental et de la puissance à fréquence fixe**. Avec un choix approprié de $\beta$, il réduit la distorsion de la tension. En revanche, il diminue la tension utile et introduit des phases de roue libre, pendant lesquelles le courant peut continuer à circuler dans des composants réels et occasionner des pertes. La distorsion est inférieure à celle de la pleine onde pour $0<\beta<\pi/2$, avec un minimum entre ces deux bornes.

### Q15

*II).5 — Valeur efficace de la tension.*

#### Solution

$u^2$ vaut $E^2$ sur deux intervalles de longueur angulaire $\pi-\beta$ et zéro ailleurs.

$$\boxed{U'=E\sqrt{1-\frac{\beta}{\pi}}}$$

### Q16

*II).6 — Taux de distorsion de la tension.*

#### Solution

On utilise le fondamental efficace fourni par le sujet avec la valeur efficace trouvée à la question précédente.

$$\boxed{\tau_H(u)=100\sqrt{\frac{\pi(\pi-\beta)}{8\cos^2(\beta/2)}-1}}$$

Cette expression est définie pour $0\le\beta<\pi$. À $\beta=\pi$, le signal est nul et le taux, rapporté au fondamental, est indéfini.

### Q17

*II).7 — Minimum de distorsion.*

#### Solution

Minimiser le taux revient à minimiser $g=(\tau_H/100)^2$. Sa dérivée vaut

$$g'(\beta)=\frac{\pi}{8\cos^2(\beta/2)}\left[(\pi-\beta)\tan(\beta/2)-1\right]$$

L'angle optimal vérifie donc

$$\boxed{(\pi-\beta)\tan(\beta/2)=1}$$

Pour $y=(\pi-\beta)/2$, la fonction $h(\beta)$ vaut $2y\cot y$. La dérivée de $y\cot y$ a le signe de $\sin y\cos y-y$, strictement négatif. Ainsi, $h$ croît de $0$ à $2$ et son passage par $1$ donne l'unique minimum. Le tableau place cet angle entre $45^\circ$ et $52{,}5^\circ$. Une interpolation au voisinage de $45^\circ$ donne **$\beta_{\rm opt}\simeq47^\circ$**. En prenant $c(45^\circ)\simeq0{,}69$,

$$\left(\frac{\tau_{H,\min}}{100}\right)^2\simeq\frac{0{,}75}{0{,}69}-1$$

Ainsi **$\tau_{H,\min}\simeq29\,\%$**.

### Q18

*II).8 — Allure de la distorsion.*

#### Solution

La courbe décroît depuis $\beta=0$ jusqu'au minimum, puis croît jusqu'à $90^\circ$. Aux deux extrémités, la formule donne exactement $100\sqrt{\pi^2/8-1}$. Les repères suivants permettent de tracer la courbe en reliant les points par une courbe lisse.

| $\beta$ en degrés | $0$ | $30$ | $\simeq 47$ | $60$ | $90$ |
|---|---:|---:|---:|---:|---:|
| $\tau_H$ en pourcentage | $48$ | $32$ | $29$ | $31$ | $48$ |

La valeur $50\,\%$ de Q5 résulte de l'approximation imposée sur $\pi^2$.

## Partie III — Étude de la résonance

### Q19

*III).1 — Courant en régime sinusoïdal.*

#### Solution

Posons $X(\omega)=L\omega-1/(C\omega)$, la réactance de la charge. Son impédance est $Z(\omega)=R+\mathrm jX(\omega)$. Le courant efficace est obtenu en divisant $U$ par le module de $Z$ et le déphasage est l'opposé de l'argument de $Z$.

$$\boxed{I=\frac{U}{\sqrt{R^2+X(\omega)^2}}}$$

$$\boxed{\varphi=-\arctan\!\left(\frac{X(\omega)}R\right)}$$

Le courant instantané vaut **$i(t)=\sqrt2\,I\sin(\omega t+\varphi)$**.

### Q20

*III).2 — Courbes de résonance et de phase.*

#### Solution

La réactance est strictement croissante, de $-\infty$ à $+\infty$. Le courant est maximal lorsqu'elle s'annule.

$$\boxed{\omega_0=\frac1{\sqrt{LC}}}$$

$$\boxed{I_{\max}=\frac UR}$$

En échelle linéaire, $I$ part de zéro avec une pente $UC$, croît jusqu'au maximum, puis décroît vers zéro en suivant l'équivalent $U/(L\omega)$ à haute pulsation. La phase décroît continûment de $+\pi/2$ à $-\pi/2$ et coupe l'axe des abscisses en $\omega_0$.

### Q21

*III).3 — Facteur de qualité et bande passante.*

#### Solution

En divisant l'impédance par $R$, la partie réactive s'écrit sous la forme $Q(\omega/\omega_0-\omega_0/\omega)$.

$$\boxed{Q=\frac{L\omega_0}{R}}$$

Aux deux points à $I_{\max}/\sqrt2$, on a $|X|=R$. En résolvant les deux équations du second degré et en retenant les racines positives, on obtient

$$\omega_1=\frac{\sqrt{R^2+4L/C}-R}{2L}$$

$$\omega_2=\frac{\sqrt{R^2+4L/C}+R}{2L}$$

Leur différence vaut $R/L$, d'où la bande passante exacte.

$$\boxed{\Delta f=\frac R{2\pi L}}$$

On a aussi **$\Delta f=f_0/Q$**.

### Q22

*III).4 — Courant exact en commande pleine onde.*

#### Solution

En régime périodique établi, on applique la superposition. Pour chaque rang impair $n=2k+1$, le pont impose une amplitude crête de tension $4E/(\pi n)$ et l'impédance à utiliser est $Z(n\omega)$. L'amplitude crête $I_n$ et la phase sont

$$\boxed{I_n=\frac{4E}{\pi n\sqrt{R^2+(n\omega L-1/(n\omega C))^2}}}$$

$$\boxed{\varphi_n=-\arctan\!\left(\frac{n\omega L-1/(n\omega C)}R\right)}$$

Le courant exact est

$$\boxed{i(t)=\sum_{k=0}^{\infty}I_{2k+1}\sin\big((2k+1)\omega t+\varphi_{2k+1}\big)}$$

### Q23

*III).5 — Application numérique.*

#### Solution

Les valeurs du sujet donnent $\sqrt{LC}=0{,}05\times10^{-3}\,\mathrm{s}/(2\pi)$. On en déduit

$$f_0=\frac1{2\pi\sqrt{LC}}$$

$$\boxed{f_0=20\,\mathrm{kHz}}$$

La valeur de $Q$ découle de $Q=2\pi f_0L/R$.

$$\boxed{Q=5}$$

### Q24

*III).6 — Harmoniques à la résonance.*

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

### Q25

*III).7 — Validité de l'approximation sinusoïdale.*

#### Solution

Par orthogonalité des harmoniques, on additionne les carrés des valeurs efficaces. En gardant les rangs 3 et 5, on trouve

$$\tau_H(i)\simeq100\sqrt{\left(\frac{I_3}{I_1}\right)^2+\left(\frac{I_5}{I_1}\right)^2}$$

$$\boxed{\tau_H(i)\simeq2{,}6\,\%}$$

**Le courant peut être assimilé à son fondamental à la résonance** avec le seuil de $5\,\%$ demandé.

### Q26

*III).8 — Courant et tension de part et d'autre de la résonance.*

#### Solution

Sur les deux tracés, $u=+E$ de $0$ à $\pi$ et $u=-E$ de $\pi$ à $2\pi$. Le courant est la sinusoïde $I_m\sin(\theta+\varphi)$.

| Cas | Phase et position du maximum positif | Passage descendant par zéro |
|---|---|---|
| $f<f_0$ | $\varphi>0$, maximum en $\pi/2-\varphi$ | $\pi-\varphi$, avant le basculement de $u$ |
| $f>f_0$ | $\varphi<0$, maximum en $\pi/2-\varphi$ | $\pi-\varphi$, après le basculement de $u$ |

Le zéro montant précède $\theta=0$ dans le premier cas et le suit dans le second. Pour le placer sur une période fermée en $2\pi$, on utilise son angle modulo $2\pi$.

### Q27

*III).9 — Courants du transistor et de la diode de $K_1$.*

#### Solution

Dans la fenêtre $0<\theta<\pi$, $T_1$ porte le courant positif $i$ et $D_1$ porte le courant $-i$ quand $i<0$. Les deux courants sont nuls hors de cette fenêtre. En indiquant les seuls intervalles non nuls, on obtient les tracés suivants.

| Cas | $i_{T_1}(\theta)=I_m\sin(\theta+\varphi)$ | $i_{D_1}(\theta)=-I_m\sin(\theta+\varphi)$ |
|---|---|---|
| $f<f_0$ | $0<\theta<\pi-\varphi$ | $\pi-\varphi<\theta<\pi$ |
| $f>f_0$ | $-\varphi<\theta<\pi$ | $0<\theta<-\varphi$ |

### Q28

*III).10 — Extinction naturelle.*

#### Solution

**On choisit $f<f_0$.** Le courant est alors en avance sur la tension. Celui de $T_1$ atteint naturellement zéro en $\pi-\varphi$, avant l'ouverture commandée en $\pi$. La diode $D_1$ prend le relais. Pour $f>f_0$, $T_1$ porte encore un courant positif à l'ouverture.

## Partie IV — Asservissement de puissance

### Q29

*IV).1 — Commande par la fréquence.*

#### Solution

En commande pleine onde et dans l'approximation du fondamental utilisée pour la courbe du sujet, $U_1$ est fixé par $E$. Comme $P\simeq RI_1^2$, on a

$$\boxed{P(f)\simeq\frac{U_1^2/R}{1+Q^2(f/f_0-f_0/f)^2}}$$

Changer $f$ change la réactance, donc le courant et la puissance moyenne dissipée dans $R$. **La fréquence commande la puissance sur chacune des branches monotones.**

### Q30

*IV).2 — Fréquences pour la puissance de référence.*

#### Solution

Une horizontale à $3P_{\max}/4$ coupe une fois chaque branche de la courbe donnée. **Deux fréquences sont possibles**, l'une inférieure à $f_0$ et l'autre supérieure. Dans le modèle de Q29, en posant $a=1/(Q\sqrt3)$, elles s'écrivent

$$f_-=\frac{f_0}{2}\big(\sqrt{4+a^2}-a\big)$$

$$f_+=\frac{f_0}{2}\big(\sqrt{4+a^2}+a\big)$$

Avec les valeurs de III, **$f_-\simeq18{,}9\,\mathrm{kHz}$ et $f_+\simeq21{,}2\,\mathrm{kHz}$**.

### Q31

*IV).3 — Sens de la correction.*

#### Solution

Le comparateur donne $e=C_{\rm réf}-P_{\rm mes}$. Si $P$ augmente, $P_{\rm mes}$ augmente après filtrage et $e$ diminue. L'OCT étant de gain positif, il fait alors diminuer $f$.

- Sur la branche $f<f_0$, la baisse de $f$ fait baisser $P$. Cette correction s'oppose à la hausse initiale, et le raisonnement s'inverse pour une baisse initiale. **La branche montante est à choisir**.
- Sur la branche $f>f_0$, la baisse de $f$ fait au contraire monter $P$. Le retour est renforçant et amplifie l'écart tant qu'un régime local stable existe. La stabilité dynamique dépend des gains et de la dynamique de la chaîne.

À $f=f_0$, la pente est nulle. Un point nominal à $P_{\max}$ est possible, mais le retour n'y exerce aucune correction au premier ordre. De plus, une baisse du maximum rendrait la consigne inaccessible. **Le sommet ne convient pas à un asservissement robuste.**

### Q32

*IV).4 — Gain du multiplieur et des capteurs.*

#### Solution

Les capteurs délivrent $k_i i(t)$ et $k_v u(t)$. Leur produit est proportionnel à $p(t)=u(t)i(t)$.

$$s(t)=K_0k_ik_v\,p(t)$$

$$\boxed{\frac{s(t)}{p(t)}=1{,}0\times10^{-3}\,\mathrm{V\,W^{-1}}}$$

Le rapport s'entend là où $p(t)\ne0$.

### Q33

*IV).5 — Spectre et mesure de la puissance moyenne.*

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

### Q34

*IV).6 — Schéma bouclé et consigne.*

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

### Q35

*IV).7 — Dérive des composants de la charge.*

#### Solution

Écrivons $X=2\pi fL-1/(2\pi f C)$. Sur la branche choisie, $X<0$. À fréquence fixée, augmenter $L$ ou $C$ augmente $X$, qui se rapproche de zéro pour une faible variation. La puissance augmente et le retour abaisse $f$. Inversement, une baisse de $L$ ou $C$ fait relever $f$. La résonance se déplace, tandis que $P_{\max}\simeq U_1^2/R$ reste inchangée si $R$ est fixé.

Pour une variation de $R$ à fréquence fixée, on a

$$\frac{\partial P}{\partial R}=\frac{U_1^2(X^2-R^2)}{(R^2+X^2)^2}$$

Au point nominal, $X^2=R^2/3$. Une petite hausse de $R$ diminue donc $P$ et conduit la boucle à augmenter $f$. Une petite baisse produit les effets inverses. Une forte augmentation de $R$ réduit $P_{\max}$ et peut rendre la puissance voulue inaccessible. C'est le cas dans ce modèle si $R>4R_{\rm nom}/3$. **Le retour proportionnel atténue les petites perturbations avec un écart résiduel à consigne fixe.**

## Partie V — Modélisation thermique

### Q36

*V).1.a — Loi de Fourier.*

#### Solution

Le vecteur densité de courant thermique vérifie

$$\boxed{\vec j_{\rm th}=-\lambda\nabla T}$$

Le transfert est unidimensionnel suivant $Ox$, donc

$$\boxed{\vec j_{\rm th}=-\lambda\,\frac{\partial T}{\partial x}\,\vec e_x}$$

### Q37

*V).1.b — Équation de diffusion avec source.*

#### Solution

Le débit thermique selon $+Ox$ vaut $P(x,t)=S j_x(x,t)$. Sur la tranche d'épaisseur $\mathrm dx$, la variation d'énergie interne est la différence entre les puissances entrante et sortante, augmentée de la production interne.

$$\rho c S\,\mathrm dx\,\frac{\partial T}{\partial t}=P(x,t)-P(x+\mathrm dx,t)+P_v S\,\mathrm dx$$

En divisant par le volume et en utilisant Fourier à la limite $\mathrm dx\to0$, on obtient

$$\boxed{\rho c\,\frac{\partial T}{\partial t}=\lambda\,\frac{\partial^2T}{\partial x^2}+P_v}$$

### Q38

*V).2 — Cellule électrothermique.*

#### Solution

La puissance $P$ joue le rôle du courant électrique et $T-T_{\rm réf}$ celui de la tension. La chute de température le long de l'élément est, au premier ordre, $P(x,t)\,\mathrm dx/(\lambda S)$, d'où la résistance série

$$\boxed{\mathrm dR_{\rm th}=\frac{\mathrm dx}{\lambda S}}$$

Le débit dérivé dans la branche de stockage est $\rho c S\,\mathrm dx\,\partial T/\partial t$. Comme $T_{\rm réf}$ est constante, il est égal à $\mathrm dC_{\rm th}\,\partial (T-T_{\rm réf})/\partial t$, d'où

$$\boxed{\mathrm dC_{\rm th}=\rho c S\,\mathrm dx}$$

### Q39

*V).3 — Grandeurs linéiques.*

#### Solution

On divise les valeurs d'une cellule par sa longueur.

$$\boxed{\Lambda_x=\frac1{\lambda S}}$$

$$\boxed{\Gamma_x=\rho c S}$$

Leurs unités respectives sont $\mathrm{K\,W^{-1}\,m^{-1}}$ et $\mathrm{J\,K^{-1}\,m^{-1}}$.

### Q40

*V).4 — Équations de la chaîne.*

#### Solution

La relation aux bornes de la résistance et le bilan des courants au nœud fournissent, à la limite des petites cellules,

$$\boxed{\frac{\partial T}{\partial x}=-\Lambda_x P}$$

$$\boxed{\frac{\partial P}{\partial x}=-\Gamma_x\frac{\partial T}{\partial t}}$$

### Q41

*V).5 — Retour à l'équation de la chaleur.*

#### Solution

On dérive la première équation suivant $x$, avec $\Lambda_x$ constant, et on substitue la seconde.

$$\frac{\partial^2 T}{\partial x^2}=\Lambda_x\Gamma_x\frac{\partial T}{\partial t}$$

Le produit $\Lambda_x\Gamma_x$ vaut $\rho c/\lambda$. On retrouve l'équation homogène.

$$\boxed{\rho c\,\frac{\partial T}{\partial t}=\lambda\,\frac{\partial^2 T}{\partial x^2}}$$

### Q42

*V).6 — Modèle numérique d'un dispositif réel.*

#### Solution

On **maille le dispositif** en petits volumes adaptés à sa géométrie et aux interfaces entre matériaux. Chaque volume reçoit une capacité $\rho c V$ et, le cas échéant, une production thermique $P_v V$. Les conductances entre volumes sont calculées à partir des dimensions et des conductivités de part et d'autre des interfaces. On impose les conditions de contact, les conditions aux limites et l'état initial, puis on résout numériquement les bilans couplés et on vérifie la convergence en raffinant le maillage.

### Q43

*V).7 — Équation du modèle jonction–boîtier.*

#### Solution

Posons $\Theta_j=T_j-T_a$, $\Theta_b=T_b-T_a$, $A=R_{jb}R_{ba}C_jC_b$, $B_{\rm imp}=R_{jb}C_b+R_{ba}C_b+R_{ba}C_j$ et $M=R_{jb}R_{ba}C_b$. En remplaçant $\mathrm j\omega$ par l'opérateur de dérivation dans l'expression imprimée, on lit

$$A\ddot\Theta_j+B_{\rm imp}\dot\Theta_j+\Theta_j=(R_{jb}+R_{ba})p+M\dot p$$

Le coefficient de $\dot\Theta_j$ présente une coquille. En effet, le bilan du schéma aux deux nœuds donne

$$C_j\dot\Theta_j=p-\frac{\Theta_j-\Theta_b}{R_{jb}}$$

$$C_b\dot\Theta_b=\frac{\Theta_j-\Theta_b}{R_{jb}}-\frac{\Theta_b}{R_{ba}}$$

En éliminant $\Theta_b$, on obtient l'équation **du circuit représenté**, que l'on utilise dans la suite.

$$\boxed{A\ddot\Theta_j+B\dot\Theta_j+\Theta_j=(R_{jb}+R_{ba})p+M\dot p}$$

$$B=C_j(R_{jb}+R_{ba})+R_{ba}C_b$$

### Q44

*V).8 — Réponse indicielle et temps de réponse.*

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

### Q45

*V.9) — Limite thermique de l'interrupteur.*

#### Solution

À l'équilibre, le même débit $P_0$ parcourt successivement $R_{jb}$ et $R_{ba}$. La température de jonction est donc

$$\boxed{T_{j,\infty}=T_a+P_0(R_{jb}+R_{ba})}$$

On obtient $T_{j,\infty}=60{,}75\,^\circ\mathrm C$ avec les valeurs données, soit environ $61\,^\circ\mathrm C$. La montée est monotone et le seuil de $100\,^\circ\mathrm C$ n'est jamais atteint. **L'interrupteur ne sera pas endommagé par cet échauffement selon le modèle.**

### Q46

*V).10 — Réponse aux fluctuations de la puissance.*

#### Solution

Un interrupteur individuel répète son cycle de pertes à chaque période de commande. **Le fondamental est à $f$** pour la forme de puissance usuelle, sans symétrie de demi-période. Au-dessus de $1\,\mathrm{kHz}$, la pulsation vérifie $\omega\tau_{\rm rapide}\gg1$. Le transfert thermique se ramène alors au quotient des termes de plus hauts degrés de son numérateur et de son dénominateur.

$$H(\mathrm j\omega)\sim\frac1{\mathrm j\omega C_j}$$

À $1\,\mathrm{kHz}$, le gain est d'environ $3{,}2\times10^{-4}\,\mathrm{K\,W^{-1}}$, contre $2{,}05\,\mathrm{K\,W^{-1}}$ en continu. Les rangs supérieurs sont encore plus atténués. La température suit donc essentiellement la **puissance moyenne**, avec une faible ondulation.

### Q47

*V).11.1 — Unité de $h$.*

#### Solution

L'écart de température s'exprime en kelvins et la puissance par unité de surface en watts par mètre carré. Ainsi,

$$\boxed{[h]=\mathrm{W\,m^{-2}\,K^{-1}}}$$

### Q48

*V).11.2 — Bilan d'une tranche d'ailette.*

#### Solution

Soient $S_a=ab$ la section et $\mathcal P=2(a+b)$ le périmètre mouillé. La tranche d'épaisseur $\mathrm dx$ présente une aire latérale $\mathcal P\,\mathrm dx$. À l'état stationnaire, il n'y a ni stockage ni production interne. Avec $F(x)$ la puissance conduite vers $+Ox$,

$$\boxed{F(x)-F(x+\mathrm dx)=h\mathcal P(T(x)-T_a)\,\mathrm dx}$$

### Q49

*V).11.3 — Équation différentielle de l'ailette.*

#### Solution

La loi de Fourier donne $F(x)=-\lambda' S_a T'(x)$. La limite du bilan de tranche conduit à

$$\boxed{T''(x)-\frac{h\mathcal P}{\lambda' S_a}\big(T(x)-T_a\big)=0}$$

### Q50

*V).11.4 — Longueur caractéristique.*

#### Solution

Le coefficient de $T-T_a$ a la dimension d'un inverse de longueur au carré. En posant $\theta=T-T_a$, l'équation s'écrit $\theta''=\theta/\delta^2$ avec

$$\boxed{\delta=\sqrt{\frac{\lambda' ab}{2h(a+b)}}}$$

### Q51

*V).11.5 — Profil d'une ailette longue.*

#### Solution

Pour $L\gg\delta$, on assimile l'ailette à un domaine semi-infini. La solution générale pour $\theta$ est une combinaison de $e^{-x/\delta}$ et $e^{x/\delta}$. La condition $\theta\to0$ à grande distance élimine le terme croissant et $\theta(0)=T_b-T_a$ fixe le coefficient restant.

$$\boxed{T(x)=T_a+(T_b-T_a)e^{-x/\delta}}$$

Le contraste à l'emplanture vaut $40\,\mathrm K$.

### Q52

*V).11.6 — Puissance élémentaire latérale.*

#### Solution

La surface d'échange latérale de la tranche vaut $\mathcal P\,\mathrm dx$. En y appliquant la loi de transfert air–ailette,

$$\boxed{\mathrm dP=h\mathcal P(T_b-T_a)e^{-x/\delta}\,\mathrm dx}$$

### Q53

*V).11.7 — Puissance totale évacuée.*

#### Solution

L'intégrale de $e^{-x/\delta}$ sur $[0,+\infty[$ vaut $\delta$. Pour l'ailette longue,

$$\boxed{P=h\mathcal P\delta(T_b-T_a)}$$

Si l'on arrête l'intégration du profil approché à $L$, elle est multipliée par $1-e^{-L/\delta}$, très proche de l'unité. Le transfert par la face terminale est négligeable dans cette limite.

### Q54

*V).11.8 — Puissance fournie à l'entrée de l'ailette.*

#### Solution

À l'emplanture, la puissance conduite est $P_0=-\lambda'S_a T'(0)$. Le profil exponentiel donne

$$\boxed{P_0=\frac{\lambda'S_a}{\delta}(T_b-T_a)}$$

Comme $\delta^2=\lambda'S_a/(h\mathcal P)$, **$P_0=P$** dans le modèle de l'ailette longue. Toute la puissance entrante est évacuée à l'état stationnaire.

### Q55

*V).11.9 — Résistance thermique.*

#### Solution

En divisant l'écart de température par la puissance transportée à l'emplanture, on obtient

$$\boxed{R_\infty=\frac{\delta}{\lambda'S_a}}$$

Un barreau de longueur $L$ sans transfert latéral a la résistance axiale $R=L/(\lambda'S_a)$, d'où

$$\boxed{\frac{R_\infty}{R}=\frac{\delta}{L}}$$

### Q56

*V).12 — Condition à l'emplanture.*

#### Solution

L'emplanture est au contact du boîtier, dont la température est imposée. Avec un contact idéal,

$$\boxed{T(0)=T_b}$$

### Q57

*V).13 — Condition à la face terminale.*

#### Solution

La face terminale d'aire $S_a$ échange avec l'air. À l'état stationnaire, la puissance conduite jusqu'à cette face sort par échange avec l'air.

$$F(L)=h S_a\big(T(L)-T_a\big)$$

D'après Fourier,

$$\boxed{T'(L)=-\frac h{\lambda'}\big(T(L)-T_a\big)}$$

### Q58

*V).14 — Profil de température pour une longueur finie.*

#### Solution

En prenant $L-x$ pour variable, on écrit $\theta(x)=u\cosh((L-x)/\delta)+v\sinh((L-x)/\delta)$. La condition terminale donne $v=\eta u$ avec $\eta=h\delta/\lambda'$. En imposant ensuite $T(0)=T_b$, on obtient

$$\boxed{T(x)=T_a+(T_b-T_a)\frac{\cosh((L-x)/\delta)+\eta\sinh((L-x)/\delta)}{\cosh(L/\delta)+\eta\sinh(L/\delta)}}$$

### Q59

*V).15 — Longueur minimale de l'ailette.*

#### Solution

À $x=L$, le facteur numérateur du profil vaut $1$. Le rapport demandé vaut donc l'inverse de $\cosh(L/\delta)+\eta\sinh(L/\delta)$, qui est croissante avec $L$. La longueur seuil $L_*$ est la solution positive de

$$\boxed{\cosh(L_*/\delta)+\frac{h\delta}{\lambda'}\sinh(L_*/\delta)=20}$$

**L'inégalité stricte est satisfaite pour $L>L_*$.**

## Partie VI — Pertes dans les interrupteurs

### Q60

*VI).1 — Pertes par conduction.*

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

### Q61

*VI).2 — Pertes par commutation.*

#### Solution

La figure donne une tension qui décroît linéairement de $E$ à zéro et un courant qui augmente linéairement de zéro à $I_0$, tous deux pendant $[0,t_c]$. Le modèle néglige $V_0$ devant $E$ dans cette phase.

$$p(t)=EI_0\frac{t}{t_c}\left(1-\frac{t}{t_c}\right)$$

La courbe de commutation est une parabole concave, nulle en $0$ et $t_c$, de maximum $EI_0/4$ en $t_c/2$. Son aire vaut $EI_0t_c/6$. Avec une fermeture modélisée par période pour le composant,

$$\boxed{P_{\rm com}=\frac{EI_0t_c}{6}f}$$

$$\boxed{P_0=\frac{V_0I_m}{\pi}+\frac{EI_0t_c}{6}f}$$

### Q62

*VI).3 — Évolution des pertes avec la fréquence.*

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

Le pont établit une tension alternative dont le spectre peut être ajusté par le retard entre les bras. La résonance sélectionne le fondamental du courant. Le fonctionnement sous la résonance favorise à la fois l'extinction naturelle et la correction de puissance par la fréquence. Le réseau thermique distingue un transitoire rapide à la jonction et un transitoire lent vers l'air, tandis que le modèle d'ailette fixe une longueur utile à partir des échanges latéraux et de la condition terminale.
