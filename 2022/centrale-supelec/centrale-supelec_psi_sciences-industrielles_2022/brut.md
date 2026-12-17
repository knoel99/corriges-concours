# Centrale-Supélec PSI — Sciences industrielles 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/342d061d7624a9cb9434f135c3c4125441374cbf#diff-fe2288a41c110464709d26e75055f83f5355b14eb52c8f1f439b2a6464d1c216) |

## Présentation du sujet

Le GyroLock doit limiter à **2 mm en valeur absolue** le déplacement résiduel de la zone à opérer, sous un effort sinusoïdal d’amplitude 5 N et de pulsation comprise entre 6,3 et 23 rad·s⁻¹. La marge de phase doit rester positive. L’épreuve, de 4 h avec calculatrice, comporte 29 questions : choix de la mobilité à compenser, production du couple gyroscopique, puis réglage de la commande.

## Partie I — Résultats expérimentaux et modélisation du mécanisme

### I.A — Mesure du déplacement en bout de stabilisateur

### Q1
#### Solution

On lit sur la figure 4 les ordonnées extrêmes suivantes :

| Déplacement | Minimum | Maximum |
|---|---:|---:|
| Dorso-ventral | $u_d^{\min}\simeq-2{,}3\ \mathrm{mm}$ | $u_d^{\max}\simeq+3{,}7\ \mathrm{mm}$ |
| Frontal signé | $u_f^{\min}\simeq-0{,}36\ \mathrm{mm}$ | $u_f^{\max}\simeq+0{,}24\ \mathrm{mm}$ |

Le déplacement frontal reste dans l’intervalle $[-2\,;+2]\ \mathrm{mm}$. Le déplacement dorso-ventral en sort, ce qui impose une **stabilisation active du mouvement dorso-ventral**.

### I.B — Formulation du modèle de la liaison entre la table d’opération et le stabilisateur

### Q2
#### Solution

Notons $a=\theta_{1x}$ et $b=\theta_{1y}$. On a $\vec z_1=\sin b\,\vec x_0+\cos b\,\vec z'_1$, avec $\vec z'_1=-\sin a\,\vec y_0+\cos a\,\vec z_0$. En retranchant la position de référence :

$$\boxed{\overrightarrow{P_0P}=L\big[\sin b\,\vec x_0-\sin a\cos b\,\vec y_0+(\cos a\cos b-1)\vec z_0\big]}$$

La projection dorso-ventrale et la norme de la projection frontale sont donc :

$$\boxed{u_d=-L\sin a\cos b}$$

$$\boxed{u_f=L\sqrt{\sin^2 b+(\cos a\cos b-1)^2}}$$

### Q3
#### Solution

Au premier ordre, la composante suivant $\vec z_0$ disparaît :

$$\overrightarrow{P_0P}\simeq Lb\,\vec x_0-La\,\vec y_0.$$

Ainsi **$u_d\simeq-L\theta_{1x}$ et $u_f\simeq L|\theta_{1y}|$**. C’est la composante frontale *signée* $u_x=\overrightarrow{P_0P}\cdot\vec x_0$ qui vaut $L\theta_{1y}$ au premier ordre.

$$\Delta\theta_{1x}\simeq\frac{u_d^{\max}-u_d^{\min}}{L}.$$

La trace frontale de la figure 4 prend des valeurs négatives. On utilise son étendue comme celle de la composante signée $u_x$, qui est la seule composante frontale au premier ordre. Avec les lectures de Q1 et $L=300\ \mathrm{mm}$ :

$$\begin{aligned}
\Delta\theta_{1x}&\simeq\frac{3{,}7-(-2{,}3)}{300}=2{,}0\times10^{-2}\ \mathrm{rad},\\
\Delta\theta_{1y}&\simeq\frac{0{,}24-(-0{,}36)}{300}=2{,}0\times10^{-3}\ \mathrm{rad}.
\end{aligned}$$

Le débattement autour de $\vec y'_1$ est environ dix fois plus faible. En négligeant cette rotation et celle autour de $\vec z_0$, il reste une **liaison pivot d’axe $(O_0,\vec x_0)$**.

### Q4
#### Solution

Le couple doit agir sur la mobilité conservée : **son moment est dirigé suivant $\vec x_0$**, en sens opposé au moment perturbateur autour de cet axe.

## Partie II — Effet gyroscopique et modélisation du stabilisateur

### II.A — Étude de l’effet gyroscopique généré par le système GyroLock

### Q5
#### Solution

Le support étant encastré, $\vec\Omega_{3/0}=\dot\theta_3\vec y_2+\dot\theta_2\vec z_2$. Au centre d’inertie, l’application de l’opérateur d’inertie, diagonal dans $\mathcal B_2$, donne :

$$\boxed{\vec\sigma(G_3,3/0)=B_3\dot\theta_3\vec y_2+A_3\dot\theta_2\vec z_2}$$

### Q6
#### Solution

On dérive le moment cinétique dans $\mathcal R_0$. Le vecteur $\vec z_2$ est fixe et la dérivée de $\vec y_2$ vaut $-\dot\theta_2\vec x_2$. D’où :

$$\boxed{\vec\delta(G_3,3/0)=-B_3\dot\theta_2\dot\theta_3\vec x_2+B_3\ddot\theta_3\vec y_2+A_3\ddot\theta_2\vec z_2}$$

### Q7
#### Solution

On isole $\{1,2,3\}$ et on applique le théorème du moment dynamique en $G_3$ dans $\mathcal R_0$ galiléen. Les actions motrices sont intérieures. Avant introduction de l’effort cardiaque, le seul moment extérieur est celui de l’encastrement ; seul le solide (3) contribue au moment dynamique, car (1) est fixe et l’inertie de (2) est négligée.

La projection du résultat de Q6 dans $\mathcal B_1$ donne :

$$\begin{aligned}
L_{01}&=-B_3\dot\theta_2\dot\theta_3\cos\theta_2-B_3\ddot\theta_3\sin\theta_2,\\
M_{01}&=-B_3\dot\theta_2\dot\theta_3\sin\theta_2+B_3\ddot\theta_3\cos\theta_2,\\
N_{01}&=A_3\ddot\theta_2.
\end{aligned}$$

### Q8
#### Solution

En $G_3$, le moment du cœur vaut $\overrightarrow{G_3P}\times f_c\vec y_1=-(L-L_{G3})f_c\vec x_1$. À vitesse de toupie constante, le théorème du moment dynamique projeté sur $\vec x_1$ donne :

$$L_{01}-(L-L_{G3})f_c=-K_3\dot\theta_2\cos\theta_2.$$

Pour annuler $L_{01}$, il faut donc, pour $K_3\cos\theta_2\ne0$ :

$$\boxed{\dot\theta_2=\frac{(L-L_{G3})f_c}{K_3\cos\theta_2}}$$

### Q9
#### Solution

Avec la commande précédente, $M_{01}=-(L-L_{G3})f_c\tan\theta_2$. Il faut donc **maintenir $\theta_2$ proche de zéro** autour de la référence choisie. Comme $N_{01}=A_3\ddot\theta_2$, il faut aussi **limiter l’accélération angulaire** de l’étrier ; ce n’est pas sa vitesse utile qu’il faut annuler.

### Q10
#### Solution

Pour la fondamentale à 1,5 Hz, la demi-période vaut $1/(2\times1{,}5)=0{,}333\ \mathrm{s}$. Le zoom de la figure 7 montre une entrée définitive dans la bande à 5 %, de $1\,900$ à $2\,100\ \mathrm{deg\,s^{-1}}$, après **environ 11 ms**. Le maximum est voisin de $2\,070\ \mathrm{deg\,s^{-1}}$.

Le temps de réponse est environ trente fois plus court que la demi-période. La condition de réactivité est satisfaite. La valeur finale et la consigne valent toutes deux environ $2\,000\ \mathrm{deg\,s^{-1}}$. À l’échelle de temps de l’effort cardiaque, on retient donc **$H_2(p)\simeq K_2\simeq1$**.

### II.B — Réglage du correcteur de la chaine d’asservissement de l’étrier

### Q11
#### Solution

À consigne de position nulle et conditions initiales nulles, $p\theta_2=K_2(U-C\theta_2)$, d’où :

$$\boxed{H_{\theta_2}(p)=\frac{K_2}{p+K_2C(p)}}$$

Les formes normalisées pour les deux correcteurs sont :

$$\begin{aligned}
H_{\theta_2,\mathrm P}(p)&=\frac{1/K_{10}}{1+p/(K_2K_{10})},\\
H_{\theta_2,\mathrm{PI}}(p)&=\frac{p/K_{11}}{1+(K_{10}/K_{11})p+p^2/(K_2K_{11})}.
\end{aligned}$$

Pour des gains positifs, ces boucles sont stables. Pour $U(p)=1/p$, le théorème de la valeur finale donne $H_{\theta_2}(0)$, soit **$1/K_{10}$ pour P et zéro pour PI**. Seul le PI ramène l’étrier à sa position de référence après cette commande constante.

### Q12
#### Solution

Puisque $\Omega_2=p\theta_2$, on obtient le passe-haut du second ordre :

$$\boxed{H_m(p)=\frac{p^2/K_{11}}{1+(K_{10}/K_{11})p+p^2/(K_2K_{11})}}$$

Son dénominateur monique est $p^2+K_2K_{10}p+K_2K_{11}$.

### Q13
#### Solution

L’identification à $p^2+2\xi_m\omega_m p+\omega_m^2$, avec $K_2=1$, donne :

$$\begin{aligned}
K_{10}&=\frac{2\xi_m\omega_m}{K_2}\simeq 1{,}81\ \mathrm{s^{-1}},\\
K_{11}&=\frac{\omega_m^2}{K_2}\simeq 6{,}00\ \mathrm{s^{-2}}.
\end{aligned}$$

### II.C — Comportement dynamique du stabilisateur

### Q14
#### Solution

On isole **$\{1,2,3\}$**. Les actions extérieures sont l’action de la liaison non parfaite en $O_0$ et l’effort cardiaque en $P$ ; la pesanteur est négligée. Les actions entre solides de l’ensemble, couples moteurs compris, sont intérieures.

On applique dans $\mathcal R_0$ le **théorème du moment dynamique en $O_0$, projeté sur $\vec x_0$**. La résultante de liaison en $O_0$ ne contribue pas ; sur l’axe du pivot reste le couple de rappel et de frottement. Le moment du cœur suivant cet axe vaut $-Lf_c$. L’équation à développer est donc :

$$\sum_{i=1}^3\vec\delta(O_0,i/0)\cdot\vec x_0=-k\theta_1-f\dot\theta_1-Lf_c.$$

### Q15
#### Solution

Le moment d’inertie de (1) autour de l’axe fixe du pivot est $A_1+m_1L_{G1}^2$, par le théorème de Huygens. Ainsi :

$$\boxed{\vec\delta(O_0,1/0)\cdot\vec x_0=(A_1+m_1L_{G1}^2)\ddot\theta_1}$$

### Q16
#### Solution

Les coordonnées de $G_3$ étant constantes dans $\mathcal R_1$, on dérive $\overrightarrow{O_0G_3}$ dans $\mathcal R_0$ avec $\vec\Omega_{1/0}=\dot\theta_1\vec x_0$ :

$$\boxed{\vec V(G_3,3/0)=\dot\theta_1(-L_{G3}\vec y_1+H_{G3}\vec z_1)}$$

$$\boxed{\vec\Gamma(G_3,3/0)=\ddot\theta_1(-L_{G3}\vec y_1+H_{G3}\vec z_1)-\dot\theta_1^2(H_{G3}\vec y_1+L_{G3}\vec z_1)}$$

### Q17
#### Solution

Au moment dynamique en $G_3$, on ajoute $\overrightarrow{O_0G_3}\times m_3\vec\Gamma(G_3,3/0)$. L’accélération centripète est colinéaire à $\overrightarrow{O_0G_3}$ ; seule la composante tangentielle contribue au transport. Avec le résultat admis :

$$\boxed{\vec\delta(O_0,3/0)\cdot\vec x_0=\big[A_3+m_3(L_{G3}^2+H_{G3}^2)\big]\ddot\theta_1-c_x}$$

### Q18
#### Solution

La somme des moments dynamiques projetés vaut $J_x\ddot\theta_1-c_x$, avec :

$$\boxed{J_x=A_1+m_1L_{G1}^2+A_3+m_3(L_{G3}^2+H_{G3}^2)}$$

En égalant cette somme au moment extérieur de Q14, on obtient bien $J_x\ddot\theta_1+f\dot\theta_1+k\theta_1=c_x-Lf_c$.

### Q19
#### Solution

Posons $D(p)=J_xp^2+fp+k$. Avec $y\simeq L\theta_1$ et des conditions initiales nulles :

$$Y(p)=\frac{L}{D(p)}\big[C_x(p)-LF_c(p)\big].$$

Le signe moins étant porté par le sommateur de la figure 10, les blocs sont **$H_{\mathrm{pert}}(p)=L$** et **$H_1(p)=L/D(p)$**.

### Q20
#### Solution

La forme canonique est :

$$\boxed{H_1(p)=\frac{K_1}{1+2\xi_1p/\omega_1+(p/\omega_1)^2}}$$

$$\begin{aligned}
K_1&=\frac{L}{k}\simeq 3{,}16\times10^{-3}\ \mathrm{m/(N\,m)},\\
\omega_1&=\sqrt{\frac{k}{J_x}}\simeq 91{,}3\ \mathrm{rad\,s^{-1}},\\
\xi_1&=\frac{f}{2\sqrt{kJ_x}}\simeq 0{,}0307.
\end{aligned}$$

Le système est **stable mais très peu amorti** : le transitoire est oscillatoire et le pic de résonance, proche de 91 rad·s⁻¹, est marqué. Ce pic est au-dessus de la bande fondamentale cardiaque.

## Partie III — Réglage de la loi de commande du stabilisateur

### III.A — Valeur maximale de $K_p$

### Q21
#### Solution

On annule $F_c$ et on garde la boucle de vitesse fermée. Avec $V=pY$, les relations sont $U=K_p\varepsilon-K_vpY$ et $Y=K_3H_mH_1U$. Ainsi :

$$\boxed{H_{\mathrm{BO}}(p)=\frac{K_pK_3H_m(p)H_1(p)}{1+pK_vK_3H_m(p)H_1(p)}}$$

### Q22
#### Solution

Pour $K_p=1$, la phase de la figure 12 passe par $-180^\circ$ vers $134\ \mathrm{rad\,s^{-1}}$. À cette pulsation, le gain vaut $g_\pi\simeq-63\ \mathrm{dB}$. Multiplier par $K_p>0$ translate le gain de $20\log_{10}K_p$ sans changer la phase. À la limite de stabilité :

$$g_\pi+20\log_{10}K_{p,\mathrm{crit}}=0.$$

On obtient $K_{p,\mathrm{crit}}=10^{-g_\pi/20}\simeq1{,}4\times10^3$. La borne correspond à une marge nulle. Le réglage stable doit satisfaire **$0<K_p<K_{p,\mathrm{crit}}$**.

### III.B — Vérification de la valeur de $K_p$

### Q23
#### Solution

En régime sinusoïdal permanent, l’amplitude de $y$ vaut $5|Y(j\omega)/F_c(j\omega)|$ en unités SI. Le gain admissible sur **toute** la bande $[6{,}3\,;23]$ rad·s⁻¹ est donc :

$$\boxed{G_{\max}=\frac{2\times10^{-3}}{5}=4{,}0\times10^{-4}\ \mathrm{m\,N^{-1}}}$$

Cela correspond à **$-68{,}0$ dB** environ, en prenant $1\ \mathrm{m\,N^{-1}}$ comme référence.

### Q24
#### Solution

Sur la figure 13, la courbe décroissante coupe l’horizontale d’ordonnée $4{,}0\times10^{-4}\ \mathrm{m\,N^{-1}}$ à **$K_{p,\min}\simeq2{,}8\times10^3$**. En deçà, le gain maximal dépasse le seuil autorisé.

Cette valeur minimale est supérieure à la borne de stabilité d’environ $1{,}4\times10^3$ trouvée en Q22. **Les retours seuls ne satisfont pas simultanément les exigences de déplacement et de stabilité.**

### III.C — Amélioration des performances par compensation de l’effort cardiaque

### Q25
#### Solution

Pour $Y^*=0$, la commande vaut :

$$U=\frac{C_a}{1+\tau p}F_c-(K_p+pK_v)Y.$$

On la reporte dans $Y=H_1(K_3H_mU-H_{\mathrm{pert}}F_c)$. Il vient :

$$\boxed{H_{F_c}^{\mathrm{est}}(p)=\frac{H_1(p)\left[K_3H_m(p)C_a(p)/(1+\tau p)-H_{\mathrm{pert}}(p)\right]}{1+(K_p+pK_v)K_3H_m(p)H_1(p)}}$$

### Q26
#### Solution

Le rejet parfait dans le modèle impose l’annulation du numérateur :

$$\boxed{C_a(p)=\frac{H_{\mathrm{pert}}(p)(1+\tau p)}{K_3H_m(p)}}$$

En remplaçant $H_{\mathrm{pert}}$ et $H_m$ par les expressions de la partie III.C :

$$\boxed{C_a(p)=\frac{L(1+\tau p)(p^2+2\xi_m\omega_m p+\omega_m^2)}{K_3p^2}}$$

### Q27
#### Solution

Le correcteur est **impropre** : le numérateur est de degré trois, le dénominateur de degré deux. Son gain croît sans borne en haute fréquence ; la dérivation idéale amplifierait le bruit. En basse fréquence, son double pôle en zéro rend la commande très sensible aux biais de l’estimation et expose l’actionneur à la saturation. **L’inverse exact n’est pas implantable tel quel ; il faut limiter la compensation à la bande utile.**

### Q28
#### Solution

La bande cardiaque se situe entre $\omega_m=2{,}45\ \mathrm{rad\,s^{-1}}$ et $1/\tau=200\ \mathrm{rad\,s^{-1}}$. Sur la figure 16, de 6,3 à $23\ \mathrm{rad\,s^{-1}}$, le gain varie d’environ 4,5 à 5,5 dB et la phase reste proche de zéro, entre $-17^\circ$ et $+2^\circ$. Un gain constant positif approche ainsi le correcteur dans la bande utile.

Le plateau intermédiaire, voisin de 5,5 dB, correspond à **$K_a\simeq10^{5{,}5/20}\simeq1{,}9\ \mathrm{rad\,s^{-1}\,N^{-1}}$**. Il représente le facteur $L/K_3$ qui ressort de Q26 lorsque $\omega_m/\omega$ et $\tau\omega$ sont petits.

### Q29
#### Solution

**Résonance.** Sans commande, le transfert effort-déplacement vaut $-L^2/D(p)$. La figure 17 montre un pic d’environ $-36\ \mathrm{dB}$ vers $91\ \mathrm{rad\,s^{-1}}$, cohérent avec le faible amortissement $\xi_1\simeq0{,}031$.

Avec les retours, le pic descend à environ $-56\ \mathrm{dB}$ vers $122\ \mathrm{rad\,s^{-1}}$ sans anticipation et à environ $-55\ \mathrm{dB}$ vers $121\ \mathrm{rad\,s^{-1}}$ avec anticipation. Le retour de vitesse ajoute de l’amortissement. À gains de retour fixés, la voie d’anticipation modifie le transfert en perturbation sans déplacer les pôles de la boucle de retour.

**Bande cardiaque.** En boucle ouverte et en boucle fermée sans anticipation, le gain reste voisin de $-60\ \mathrm{dB}$, soit environ 5 mm d’amplitude sous 5 N. Avec anticipation, il vaut environ $-70\ \mathrm{dB}$ à $6{,}3\ \mathrm{rad\,s^{-1}}$ et remonte au-dessus du seuil de $-68\ \mathrm{dB}$ vers $17{,}5\ \mathrm{rad\,s^{-1}}$.

À $23\ \mathrm{rad\,s^{-1}}$, il atteint environ $-66{,}6\ \mathrm{dB}$, soit $5\times 10^{-66{,}6/20}\ \mathrm m\simeq2{,}3\ \mathrm{mm}$.

**Simulation temporelle.** La figure 18 montre une période d’environ 1 s et une amplitude de $y$ voisine de 1,96 mm en régime établi. C’est du même ordre que les 1,6 mm déduits de la figure 17 sous 5 N à la borne basse. L’exigence de déplacement est satisfaite dans cette simulation. L’étrier oscille sans dérive autour de zéro, avec une amplitude d’environ $54^\circ$, ce qui fragilise l’hypothèse $\theta_2\simeq0$ utilisée en Q17. Le gain $K_p=500$ est inférieur à la limite de stabilité de Q22 pour le modèle du sujet.

**Conclusion.** L’anticipation améliore le maintien au bas de la bande cardiaque. Le réglage représenté dépasse toutefois la limite de déplacement vers le haut de la bande et les grandes excursions de l’étrier limitent la portée du modèle linéarisé.

## Bilan

L’attache flexible se ramène à un pivot élastique et visqueux. La rotation de l’étrier oriente le moment cinétique de la toupie et crée le couple utile $K_3\dot\theta_2$ ; le PI recentre l’étrier sans supprimer sa capacité à produire un couple variable. Le réglage du retour doit concilier amortissement, rejet de l’effort et stabilité. L’anticipation permet de traiter la perturbation dans la bande cardiaque sans exiger à elle seule une augmentation du gain de boucle.
