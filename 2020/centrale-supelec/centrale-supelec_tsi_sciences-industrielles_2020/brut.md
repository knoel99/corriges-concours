# Centrale-Supélec TSI — Sciences industrielles 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve, d’une durée de 4 heures avec calculatrice autorisée, étudie le transfert d’un produit de 30 kg entre deux convoyeurs. Les 32 questions portent sur la géométrie et la dynamique du robot delta, l’alimentation des moteurs synchrones, la précision de dépose, l’asservissement de position et la comparaison avec un robot cartésien.

## Partie I — Présentation du système

Deux moteurs fixés au bâti entraînent les bras principaux à travers des réducteurs. Les deux chaînes articulées imposent la position du préhenseur ; le double parallélogramme maintient son orientation. La précision absolue de dépose exigée est de ±5 mm, tandis que la répétabilité exigée est de ±0,1 mm.

## Partie II — Exigence fonctionnelle « garantir le mouvement de translation »

### II.A — Élaboration du modèle articulaire inverse

### Q1
#### Solution

Par la chaîne $OABE$, on a $\overrightarrow{OE}=a\vec x_0+b\vec x_1+c\vec x_3$. La projection dans $R_0$ donne :

$$\begin{aligned}
\boxed{x_E=a+b\cos\theta_{10}+c\cos\theta_{30}}\\
\boxed{y_E=b\sin\theta_{10}+c\sin\theta_{30}}
\end{aligned}$$

### Q2
#### Solution

En posant $X=x_E-a$ et $Y=y_E$, on isole les composantes de $\overrightarrow{BE}$ :

$$\begin{aligned}
\boxed{c\cos\theta_{30}=X-b\cos\theta_{10}}\\
\boxed{c\sin\theta_{30}=Y-b\sin\theta_{10}}
\end{aligned}$$

### Q3
#### Solution

La somme des carrés vaut $c^2$. Son développement donne :

$$c^2=X^2+Y^2+b^2-2bX\cos\theta_{10}-2bY\sin\theta_{10}.$$

On obtient donc $\boxed{A\cos\theta_{10}+B\sin\theta_{10}=C}$ avec :

$$\begin{aligned}
A&=2bX,\\
B&=2bY,\\
C&=X^2+Y^2+b^2-c^2.
\end{aligned}$$

### Q4
#### Solution

Soit $R=\sqrt{A^2+B^2}$. Pour $R>0$, on choisit $\sin\varphi=A/R$ et $\cos\varphi=B/R$, soit $\varphi=\operatorname{atan2}(A,B)$. Ainsi $\tan\varphi=A/B$ si $B\ne0$. La formule d’addition du sinus donne :

$$\boxed{\sin(\theta_{10}+\varphi)=\frac{C}{R}}.$$

### Q5
#### Solution

Pour $|C|\le R$, en notant $q=\arcsin(C/R)$, les deux solutions modulo $2\pi$ sont $q-\varphi$ et $\pi-q-\varphi$.

En grandeurs géométriques, soit $\rho=\sqrt{X^2+Y^2}$. L’équation de Q3 équivaut à fixer le cosinus de l’angle entre $\overrightarrow{AE}$ et $\overrightarrow{AB}$. D’où :

$$\boxed{\theta_{10}=\operatorname{atan2}(y_E,x_E-a)\ \pm\ \arccos\!\left(\frac{(x_E-a)^2+y_E^2+b^2-c^2}{2b\sqrt{(x_E-a)^2+y_E^2}}\right)\pmod{2\pi}}.$$

La condition d’accessibilité de cette branche est $|b-c|\le\rho\le b+c$. On retient le signe compatible avec l’assemblage : le signe $+$ pour le coude droit représenté, en continuité avec la pose initiale de Q11.

### Q6
#### Solution

Pour le bras secondaire dirigé de $B$ vers $E$ sous $B$, on utilise le cosinus de Q2 :

$$\boxed{\theta_{30}=-\arccos\!\left(\frac{x_E-a-b\cos\theta_{10}}{c}\right)}.$$

Plus généralement, l’expression $\operatorname{atan2}(y_E-b\sin\theta_{10},\,x_E-a-b\cos\theta_{10})$ fixe le quadrant de $\theta_{30}$ modulo $2\pi$.

### II.B — Élaboration du modèle dynamique

### Q7
#### Solution

Sur le préhenseur et sa charge, le théorème de la résultante dynamique s’écrit :

$$T_{bs1}\vec x_3+T_{bs2}\vec x_4=ma_x\vec x_0+m(a_y+g)\vec y_0.$$

En projetant perpendiculairement à $\vec x_4$, on élimine $T_{bs2}$. Hors alignement des bras secondaires :

$$\boxed{T_{bs1}=m\,\frac{a_x\sin\theta_{40}-(a_y+g)\cos\theta_{40}}{\sin(\theta_{40}-\theta_{30})}}.$$

### Q8
#### Solution

Le bras secondaire 1, de masse négligeable, exerce en $B$ sur le bras principal la force $-T_{bs1}\vec x_3$. Le bilan des moments sur le bras principal en $A$, selon $\vec z_0$, donne :

$$C_1-bT_{bs1}\sin(\theta_{30}-\theta_{10})=0.$$

Ainsi $\boxed{C_1=bT_{bs1}\sin(\theta_{30}-\theta_{10})}$.

### Q9
#### Solution

Avec $r_{ed}=\omega_{m1}/\dot\theta_{10}=35$, le bilan de puissance du motoréducteur parfait est :

$$\frac{\mathrm d}{\mathrm dt}\left(\frac12J_m\omega_{m1}^2\right)=C_{m1}\omega_{m1}-C_1\dot\theta_{10}.$$

Il vient :

$$\boxed{C_{m1}=J_m\dot\omega_{m1}+\frac{C_1}{r_{ed}}}.$$

### Q10
#### Solution

La pente moyenne recherchée sur la première rampe est $\Delta\omega_{m1}/(0{,}10\,\mathrm s)$. Le trait de la figure 4 n’est pas lisible dans l’extraction ; on peut reconstituer la pente. L’accélération verticale vaut $a_y=2/0{,}10=20\,\mathrm{m\,s^{-2}}$. Au départ, à vitesse nulle et dans la configuration droite de Q11, la double dérivation de $y_E$ donne $a_y=b\ddot\theta_{10}$, car $\cos\theta_{30}=0$. Ainsi :

$$\boxed{\dot\omega_{m1}(0^+)=\frac{r_{ed}a_y}{b}=1{,}75\times10^3\ \mathrm{rad\,s^{-2}}}.$$

Sur la rampe, $E$ monte de $0{,}10\,\mathrm m$. À son extrémité, Q5 et Q6 donnent environ $\theta_{10}=14{,}5^\circ$ et $\theta_{30}=-89{,}1^\circ$. La projection de la vitesse sur $\vec x_3$ donne alors :

$$\omega_{m1}=\frac{r_{ed}v\sin\theta_{30}}{b\sin(\theta_{30}-\theta_{10})}\simeq180\ \mathrm{rad\,s^{-1}}.$$

La **pente moyenne équivalente de la première rampe est donc d’environ $+1{,}8\times10^3\ \mathrm{rad\,s^{-2}}$**.

### Q11
#### Solution

On a $a_x=0$ et $a_y=20\,\mathrm{m\,s^{-2}}$. Comme $\theta_{30}=-90^\circ$, la projection horizontale impose $T_{bs2}=0$. Les résultats des Q7 à Q10 donnent :

$$\begin{aligned}
T_{bs1}&=-30(20+9{,}81)=-894{,}3\ \mathrm N,\\
C_1&=0{,}400\times894{,}3=357{,}7\ \mathrm{N\,m},\\
C_{m1}&=5\times10^{-4}\times1750+\frac{357{,}7}{35}.
\end{aligned}$$

$$\boxed{C_{m1}\simeq11{,}1\ \mathrm{N\,m}}.$$

### Q12
#### Solution

Le couple efficace sur le cycle, $4{,}23\,\mathrm{N\,m}$, est inférieur au couple nominal $6{,}37\,\mathrm{N\,m}$. Le couple de pointe de l’ordre de $11\,\mathrm{N\,m}$ est inférieur au maximum de $19{,}1\,\mathrm{N\,m}$. La vitesse du cas défavorable annoncé, $200\,\mathrm{rad\,s^{-1}}$, représente environ $1910\,\mathrm{tr\,min^{-1}}$, en dessous de la vitesse nominale de 3000 et de la vitesse maximale de $6000\,\mathrm{tr\,min^{-1}}$. **Le moteur convient au cycle étudié.**

## Partie III — Exigence fonctionnelle « fournir l’énergie électrique aux moteurs »

### III.A — Tension d’alimentation du moteur

### Q13
#### Solution

Pour trois phases équilibrées, la puissance active associée aux forces électromotrices internes est la somme des trois puissances $EI_s\cos\psi$ :

$$\boxed{P_{em}=3EI_s\cos\psi}.$$

### Q14
#### Solution

Avec $P_{em}=C_m\omega_m$, $E=k_e\omega_s$ et le synchronisme $\omega_s=\omega_m$, il vient :

$$\boxed{C_m=3k_e I_s\cos\psi}.$$

### Q15
#### Solution

Les valeurs $0$ et $\pi$ maximisent la valeur absolue du couple à courant donné, donc minimisent les pertes Joule à couple imposé. Pour une vitesse positive, le couple est moteur à $\psi=0$ et freinant à $\psi=\pi$.

La constante de couple en valeur absolue est $\boxed{k_c=3k_e}$. Avec $I_s$ efficace non signé, $C_m=+k_c I_s$ à $\psi=0$ et $C_m=-k_c I_s$ à $\psi=\pi$.

### Q16
#### Solution

La loi des mailles par phase, en convention récepteur, est :

$$\underline V_s=\underline E+R_s\underline I_s+j\omega L_c\underline I_s.$$

Diagramme de Fresnel pour $\psi=0$, en prenant $\underline I_s$ réel positif :

```text
                             D
                        ↗    ↑
                  V_s ↗      │ ω L_c I_s
                ↗            │
O ───── E ────→ A ─ R_s I_s → B ─→ Re
```

$\underline V_s$ est le vecteur $\overrightarrow{OD}$. Par Pythagore :

$$\boxed{V_s=\sqrt{(E+R_s I_s)^2+(\omega L_c I_s)^2}}.$$

### Q17
#### Solution

Avec $p=5$ paires de pôles et $k_c=1{,}55\,\mathrm{N\,m\,A^{-1}}$ :

$$\begin{aligned}
E&=\frac{k_c}{3}\omega_m\simeq103{,}3\ \mathrm V,\\
I_s&=\frac{C_m}{k_c}\simeq7{,}10\ \mathrm A,\\
\omega&=p\omega_m=1000\ \mathrm{rad\,s^{-1}},\\
f&=\frac{\omega}{2\pi}\simeq159\ \mathrm{Hz}.
\end{aligned}$$

La chute résistive vaut $4{,}97\,\mathrm V$ et la chute inductive $40{,}5\,\mathrm V$. D’après Q16 et pour le couplage étoile :

$$\begin{aligned}
\boxed{V_s\simeq115{,}6\ \mathrm V}\\
\boxed{U_s=\sqrt3\,V_s\simeq200\ \mathrm V}
\end{aligned}$$

### III.B — Tension en amont de l’onduleur du variateur

### Q18
#### Solution

Le fondamental entre phases a pour valeur efficace $0{,}67U_0$. Pour obtenir $200\,\mathrm V$ :

$$\boxed{U_0=\frac{200}{0{,}67}\simeq299\ \mathrm V}.$$

### Q19
#### Solution

Le pont relie à la borne positive la phase de potentiel maximal et à la borne négative celle de potentiel minimal. **Tracer l’enveloppe supérieure des six tensions composées**. En partant du sommet à $t=0$, les arcs sont ceux de $u_{r32},u_{r12},u_{r13},u_{r23},u_{r21},u_{r31}$, puis le motif se répète. Avec l’origine de phase donnée, le tracé est défini par :

$$u_{\mathrm{red}}(t)=\sqrt2\,U_r\cos(\omega_r t-k\pi/3)\qquad\text{pour }|\omega_r t-k\pi/3|\le\pi/6,\quad k\in\mathbb Z.$$

Les six arcs étant identiques à une translation temporelle près, la moyenne vaut :

$$U_{\mathrm{red}}=\frac{6}{2\pi}\int_{-\pi/6}^{\pi/6}\sqrt2\,U_r\cos u\,\mathrm du.$$

$$\boxed{U_{\mathrm{red}}=\frac{3\sqrt2}{\pi}U_r\simeq1{,}35U_r}.$$

### Q20
#### Solution

La loi des mailles donne $u_{\mathrm{red}}-U_0=L\,\mathrm di_L/\mathrm dt$. Sur une période $T$ du régime établi :

$$U_{\mathrm{red}}-U_0=\frac{L}{T}\bigl[i_L(T)-i_L(0)\bigr]=0.$$

Donc $\boxed{U_{\mathrm{red}}=U_0}$, en valeur moyenne.

### Q21
#### Solution

Au minimum de la tolérance, la tension composée vaut $0{,}90\times400=360\,\mathrm V$. La tension de bus disponible est alors :

$$U_{0,\min}=\frac{3\sqrt2}{\pi}\times360\simeq486\ \mathrm V.$$

Elle dépasse les $299\,\mathrm V$ nécessaires. **Même à la tension réseau minimale, l’onduleur dispose d’une tension suffisante pour produire le fondamental demandé.**

## Partie IV — Exigence fonctionnelle « assurer une pose précise »

### Q22
#### Solution

Poser `h10, h20 = np.radians([dtheta10, dtheta20])` avant les boucles. Dans la première boucle de la figure B, insérer avant `axTheta10.plot` :

```python
    dxEsurDtheta10 = (xEsup[1:-1] - xEinf[1:-1]) / (2*h10)
    dxEsurDtheta20 = (xEmid[2:] - xEmid[:-2]) / (2*h20)
    dxE = dxEsurDtheta10*h10 + dxEsurDtheta20*h20
```

La seconde boucle, après construction de `theta10simu`, est :

```python
for theta20 in theta20trace:
    t20 = np.radians(theta20)
    xEinf, _ = MGD(theta10simu, t20 - h20)
    xEmid, _ = MGD(theta10simu, t20)
    xEsup, _ = MGD(theta10simu, t20 + h20)
    dxEsurDtheta10 = (xEmid[2:] - xEmid[:-2]) / (2*h10)
    dxEsurDtheta20 = (xEsup[1:-1] - xEinf[1:-1]) / (2*h20)
    dxE = dxEsurDtheta10*h10 + dxEsurDtheta20*h20
    axTheta20.plot(xEmid[1:-1], dxE)
```

Les dérivées sont en $\mathrm{mm\,rad^{-1}}$ et `dxE` en mm.

### Q23
#### Solution

Pour une même erreur de $1^\circ$ sur les deux bras, le maximum $D$ de $|\mathrm dx_E|$ sur les tracés, reconstituable par le programme B, est d’environ $13{,}78\,\mathrm{mm}$, soit **14 mm à la précision graphique**. Par proportionnalité de la différentielle, le pas admissible côté bras est donc d’environ $(0{,}1/14)^\circ$. Le codeur est côté moteur, en amont de la réduction :

$$\boxed{\delta\theta_{m,\max}\simeq35\,\frac{0{,}1}{14}\,^\circ=0{,}25^\circ}.$$

Il faut un **pas moteur au plus égal à environ un quart de degré** ; le calcul sur les tracés non arrondis donne $0{,}254^\circ$.

### Q24
#### Solution

Pour $n$ périodes gravées par tour, le comptage des deux fronts sur les deux voies donne $4n$ incréments. Avec le pas de $0{,}25^\circ$ retenu graphiquement :

$$\boxed{n_{\min}=\left\lceil\frac{360}{4\times0{,}25}\right\rceil=360\ \text{points par tour}}.$$

Cela représente **1440 incréments comptés par tour**. Si l’on dimensionne strictement sur le maximum numérique non arrondi des seuls tracés de B, on obtient 355 points par tour ; 360 est le choix conservateur issu de la lecture à 14 mm.

### Q25
#### Solution

L’angle de torsion en sortie du réducteur 2 vaut, en minutes d’arc, $358/41\simeq8{,}73$, soit $0{,}1455^\circ$. La sensibilité à la dépose vaut $6\,\mathrm{mm}$ par degré sur cet axe, et le couple de l’axe 1 est négligeable. D’où :

$$\boxed{|\Delta x_E|\simeq6\,\frac{358}{41\times60}=0{,}87\ \mathrm{mm}}.$$

**L’erreur due à la torsion respecte la précision de dépose de ±5 mm.** Il s’agit d’un décalage sous charge, et non d’une mesure de dispersion entre déposes identiques.

## Partie V — Exigence fonctionnelle « gérer le mouvement »

### Q26
#### Solution

Le gain statique du motovariateur vaut :

$$\boxed{K_1=\frac{629}{10}=62{,}9\ \mathrm{rad\,s^{-1}\,V^{-1}}}.$$

La donnée extraite « 217 » est interprétée comme $2^{17}$ incréments par tour **après comptage**. Ainsi :

$$\boxed{K_2=\frac{2^{17}}{2\pi}\simeq2{,}086\times10^4\ \mathrm{rad^{-1}}}.$$

### Q27
#### Solution

La phase de la boucle ouverte est $-90^\circ-\arctan(\omega/\omega_0)$. Une marge de $45^\circ$ demande une phase de $-135^\circ$ à la pulsation de coupure à gain unité : $\omega_c=\omega_0$. À cette pulsation, la condition de module unité s’écrit :

$$\frac{K_1K_2K_3}{\sqrt2\,\omega_0}=1.$$

Donc :

$$\boxed{K_3=\frac{\sqrt2\,\omega_0}{K_1K_2}\simeq1{,}35\times10^{-2}\ \mathrm V}.$$

### Q28
#### Solution

Il faut **diminuer $K_3$** pour augmenter l’amortissement. En effet, le dénominateur fermé est $\tau p^2+p+K_1K_2K_3$, de coefficient d’amortissement $1/(2\sqrt{\tau K_1K_2K_3})$. L’anticipation change le numérateur, pas ce dénominateur. La diminution doit rester compatible avec la borne supérieure de $50^\circ$ de marge de phase.

### Q29
#### Solution

Notons $\theta_c=\theta_{m1c}$, $\theta=\theta_{m1}$ et $G=K_1K_2K_3$. La commande de vitesse est $U_c=K_2K_3(\theta_c-\theta)+K_4p\theta_c$. En la reportant dans la chaîne directe :

$$p(\tau p+1)\theta=G(\theta_c-\theta)+K_1K_4p\theta_c.$$

Par soustraction de la sortie à la consigne :

$$\boxed{\mu(p)=\frac{p(\tau p+1-K_1K_4)}{p(\tau p+1)+K_1K_2K_3}\,\theta_{m1c}(p)}.$$

### Q30
#### Solution

Pour des gains de boucle positifs, le dénominateur du second ordre est stable. Posons $H_\mu=\mu/\theta_c$. Le théorème de la valeur finale appliqué à l’échelon unité puis à la rampe unité donne :

$$\begin{aligned}
\mu_p&=\lim_{p\to0}H_\mu(p)=0,\\
\mu_v&=\lim_{p\to0}\frac{H_\mu(p)}{p}=\frac{1-K_1K_4}{K_1K_2K_3}.
\end{aligned}$$

**L’erreur permanente de position est nulle : l’exigence de 0,1 % est satisfaite.**

### Q31
#### Solution

L’annulation du numérateur de $\mu_v$ donne :

$$\boxed{K_4=\frac{1}{K_1}\simeq1{,}59\times10^{-2}\ \mathrm{V\,s\,rad^{-1}}}.$$

Alors $\boxed{\mu_v=0}$ : **l’exigence sur l’erreur de traînage est satisfaite dans le modèle.**

## Partie VI — Synthèse

### Q32
#### Solution

| Critère | Robot cartésien | Robot delta 2 axes |
|---|---|---|
| Dynamique : avantage | Directions d’effort fixes ; pas d’amplification par alignement de bielles. | Les deux motorisations restent au bâti. L’inertie mobile réduite favorise les fortes accélérations. |
| Dynamique : limite | Le chariot horizontal accélère aussi la motorisation verticale, ce qui augmente l’effort requis. | Les couples et la répartition des efforts entre bras dépendent de la pose ; ils peuvent devenir élevés près d’un alignement. |
| Commande : avantage | Un axe par coordonnée ; la conversion position-course est directe et les commandes sont peu couplées. | L’orientation est maintenue mécaniquement ; deux consignes articulaires suffisent pour piloter le point $E$. |
| Commande : limite | Il faut coordonner les axes pour suivre un trajet composé ; l’axe horizontal reste soumis aux limites de la masse embarquée. | Il faut inverser la géométrie, sélectionner la branche d’assemblage et synchroniser les deux moteurs même pour une translation verticale. |

## Bilan

Le cycle nécessite environ $11{,}1\,\mathrm{N\,m}$ en pointe, mais seulement $4{,}23\,\mathrm{N\,m}$ efficaces. Le réseau fournit la tension nécessaire même à sa limite basse. Un pas de comptage moteur de $0{,}25^\circ$ convient au critère horizontal étudié ; l’erreur élastique à la dépose est d’environ $0{,}87\,\mathrm{mm}$. Dans le modèle asservi, le gain proportionnel règle le compromis marge-amortissement et l’anticipation $K_4=1/K_1$ annule le traînage permanent.
