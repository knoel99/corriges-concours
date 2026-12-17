# Mines-Ponts MP — Sciences industrielles 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b313b9a3a3436d6af7f76c2e8edee5a02f5e87dc#diff-bc72086247c0a1f4907c1ee48c25275cdad71b4b1e1f1f09566ee161aa502e12) |

## Présentation du sujet

Sujet « Le sismomètre SEIS » de l'épreuve de Sciences industrielles Mines-Ponts MP 2023 (11 pages, 26 questions). La sonde InSight, posée sur Mars le 26 novembre 2018, embarque le sismomètre SEIS : deux sismomètres indépendants (VBB et SP) protégés par un bouclier thermique et une coque, le VBB étant constitué de trois systèmes pendulaires identiques enfermés dans une sphère en titane sous vide et sensibles à la bande [0,01 ; 0,5] Hz. Chaque système associe un pendule inversé à un bâti, avec une articulation à lamelles (axe de rotation, très faible amplitude, sans jeu), un ressort à lame souple recourbé en demi-cercle qui exerce un moment de rappel, un mécanisme de réglage à distance du centre d'inertie (masselotte) et des bobines de contre-réaction HF et BF.

Découpage et notions mobilisées :

- **Partie 2 — Réglage de la position d'équilibre (Q1–Q2)** : statique du solide (PFS, moment en un point, projection), moment de précontrainte du ressort, exigence 1.1 (moment de ±0,9 N·mm sur l'axe de rotation) ;
- **Partie 3 — Sensibilité intrinsèque (Q3–Q10)** : moments cinétique et dynamique en un point mobile dans un référentiel galiléen, équation du mouvement non linéaire puis linéarisée, transformée de Laplace, fonction de transfert du second ordre, stabilité, gain d'amplification mécanique A, pulsation propre et amortissement, diagramme de Bode, exigences 2.1 ($A>2\ \mathrm{rad\,m^{-1}\,s^2}$) et 2.2 (gain $\geq10\ \mathrm{dB}$ sur $[0{,}06\,;3]\ \mathrm{rad\,s^{-1}}$) ;
- **Partie 4 — Asservissement (Q11–Q18)** : schéma-blocs, FTBO/FTBF, pôles et stabilité, choix de correcteurs ($K_1$, correcteur PI $K_4(1+\tau_4 p)/p$), compensation de pôle, écart statique, exigences 3.1 à 3.4, type de filtre réalisé ;
- **Partie 5 — Insensibilité au bruit (Q19–Q22)** : trois systèmes à 120° en azimut, matrice de passage P et son inverse, recombinaison des mesures, impact d'un bruit commun $\varepsilon$, choix de l'inclinaison $\alpha_0$ ;
- **Partie 6 — Filtrage et stockage (Q23–Q25)** : théorème de Shannon, fréquences d'échantillonnage, numérisation sur 24 bits, capacité mémoire et autonomie de stockage ;
- **Partie 7 — Synthèse (Q26)**.

## Partie 2 — Réglage de la position d'équilibre du pendule

### Q1
#### Solution
On isole le pendule (2) dans le référentiel du sol, supposé galiléen en l'absence de séisme. D'après l'annexe 2, il subit trois actions extérieures.

- Le poids $-M g_M\vec y_1$ appliqué en $G$ a pour moment axial $(d\vec y_2\wedge(-M g_M\vec y_1))\cdot\vec z_1=dM g_M\sin\alpha_{eq}$.
- L'ensemble ressort et articulation exerce le couple de rappel de moment axial $C_0-k(\alpha_{eq}-\alpha_0)$.
- La réaction du bâti au pivot en $O_1$ comporte un moment visqueux $-\mu\dot\alpha$ selon $\vec z_1$, nul à l'équilibre.

À l'équilibre ($\alpha = \alpha_{eq}$, pendule immobile), on applique le Principe Fondamental de la Statique (théorème du moment statique) au point O1, projeté sur $\vec{z_1}$ :

$$
0 = C_0 - k(\alpha_{eq}-\alpha_0) + dM g_M \sin\alpha_{eq}
$$

$$
\boxed{C_0 = k(\alpha_{eq}-\alpha_0) - dM g_M \sin\alpha_{eq}}
$$

En particulier, si $\alpha_{eq} = \alpha_0$ : $C_0 = -dM g_M\sin\alpha_0$ (la précontrainte du ressort compense exactement le moment de pesanteur du pendule inversé).

### Q2
#### Solution
La cote $c=18\ \mathrm{mm}$ de la figure 3 relie les deux butées. Le déplacement algébrique $\ell$ de la masselotte de masse $m=60\ \mathrm{g}$ le long de $\vec y_2$ varie donc entre les positions $\pm9\ \mathrm{mm}$ autour du centre. La variation du moment du poids selon $\vec z_1$ vaut

$$
\Delta C=m g_M\ell\sin\alpha_0.
$$

Avec $\alpha_{eq}=\alpha_0=30^\circ$ et $g_M\simeq 4\ \mathrm{m\,s^{-2}}$, on obtient en N·mm

$$
\begin{aligned}
\max|\Delta C|&=m g_M\frac{c}{2}\sin\alpha_0\\
&=0{,}060\times4\times9\times0{,}5\\
&=\boxed{1{,}08\ \mathrm{N\,mm}}.
\end{aligned}
$$

La plage de réglage de $-1{,}08$ à $+1{,}08\ \mathrm{N\,mm}$ couvre les $\pm0{,}9\ \mathrm{N\,mm}$ demandés. **L'exigence 1.1 est satisfaite.**

## Partie 3 — Sensibilité intrinsèque d'un pendule à un séisme

### Q3
#### Solution
Le pivot est mobile dans $R_0$. On pose $\vec V=\vec V(O_1,1/R_0)=V_x\vec x_1+V_y\vec y_1$. Puisque le bâti est en translation, tout point $P$ du pendule vérifie

$$
\vec V(P,2/R_0)=\vec V+\dot\alpha\,\vec z_1\wedge\overrightarrow{O_1P}.
$$

Dans l'intégrale du moment cinétique en $O_1$, la translation donne $M\overrightarrow{O_1G}\wedge\vec V$. La rotation donne $J\dot\alpha\,\vec z_1$ car $\vec z_1$ est axe principal d'inertie en $O_1$ (annexe 3). Avec $\overrightarrow{O_1G}=d\vec y_2$, on obtient

$$
\begin{aligned}
\vec\sigma(O_1,2/R_0)&=J\dot\alpha\,\vec z_1+dM\vec y_2\wedge\vec V\\
&=\boxed{\big[J\dot\alpha-dM(V_x\cos\alpha+V_y\sin\alpha)\big]\vec z_1}.
\end{aligned}
$$

### Q4
#### Solution
En $O_1$ mobile, la relation entre les deux moments s'écrit dans $R_0$

$$
\vec\delta(O_1,2/R_0)=\left.\frac{\mathrm d\vec\sigma(O_1,2/R_0)}{\mathrm dt}\right|_{R_0}
+\vec V\wedge M\vec V(G,2/R_0).
$$

Avec $\vec V(G,2/R_0)=\vec V-d\dot\alpha\,\vec x_2$ et $\dot{\vec x}_2=\dot\alpha\,\vec y_2$, la projection donne

$$
\begin{aligned}
\dot{\vec\sigma}\cdot\vec z_1&=J\ddot\alpha-dM\big(\dot{\vec V}\cdot\vec x_2+\dot\alpha\,\vec V\cdot\vec y_2\big),\\
\big(\vec V\wedge M\vec V(G,2/R_0)\big)\cdot\vec z_1&=dM\dot\alpha\,\vec V\cdot\vec y_2 .
\end{aligned}
$$

Les termes en $\dot\alpha$ s'annulent, d'où

$$
\boxed{\begin{aligned}
\vec\delta(O_1,2/R_0)\cdot\vec z_1&=J\ddot\alpha-dM\gamma_{x2},\\
\gamma_{x2}&=\dot V_x\cos\alpha+\dot V_y\sin\alpha.
\end{aligned}}
$$

$\vec{x_2}$ est bien la direction de sensibilité : seules les accélérations du sol projetées sur $\vec{x_2}$ agissent sur le pendule.

### Q5
#### Solution
On isole le pendule (2) dans le référentiel galiléen $R_0$. D'après le théorème du moment dynamique en $O_1$, la somme des moments extérieurs projetés sur $\vec z_1$ est égale à la projection calculée en Q4. On reprend le bilan de Q1 avec le moment visqueux $-\mu\dot\alpha$ du pivot. En reportant le terme $-dM\gamma_{x2}$ du moment dynamique au second membre, on retrouve l'équation (1) du sujet.

$$
J\ddot{\alpha}(t) + \mu\dot{\alpha}(t) + k(\alpha(t)-\alpha_0) = dM g_M\sin\alpha(t) + dM\gamma_{x2}(t) + C_0
$$

Même en considérant $\gamma_{x2}$ comme une entrée donnée, le moment du poids fait intervenir $\sin\alpha$, fonction non linéaire de l'angle. Le frottement visqueux, lui, est proportionnel à la vitesse angulaire.

### Q6
#### Solution
On pose $\alpha = \alpha_0 + \Delta\alpha$ avec $\Delta\alpha \ll \alpha_0$, et $\sin\alpha \approx \sin\alpha_0 + \cos\alpha_0\,\Delta\alpha$. À l'équilibre en $\alpha_0$ sans séisme, Q1 donne $C_0 = -dM g_M\sin\alpha_0$. En substituant dans (eq. 1), les termes constants se compensent :

$$
\boxed{J\Delta\ddot{\alpha}(t) + \mu\Delta\dot{\alpha}(t) + k\Delta\alpha(t) = dM g_M\cos\alpha_0\,\Delta\alpha(t) + dM\gamma_{x2}(t)}
$$

(eq. 2).

### Q7
#### Solution
On note $\alpha(p)$ la transformée de $\Delta\alpha(t)$, comme dans le sujet. En posant $K=k-dM g_M\cos\alpha_0$, la transformation de Laplace de (2) à conditions initiales nulles donne

$$
\frac{\alpha(p)}{\gamma_{x2}(p)}=\frac{dM}{Jp^2+\mu p+K}.
$$

En divisant par $K$ pour $K\ne0$, on obtient la forme canonique

$$
\boxed{\begin{aligned}
H(p)&=\frac{A}{1+\dfrac{\mu}{K}p+\dfrac{J}{K}p^2},\\
A&=\frac{dM}{K}.
\end{aligned}}
$$

Condition de stabilité (système du second ordre : tous les coefficients strictement positifs, avec $J>0$ et $\mu>0$) :

$$
\boxed{K > 0 \iff k > dM g_M\cos\alpha_0}
$$

**Rôle stabilisateur du ressort.** Sa raideur doit dépasser la pente $dM g_M\cos\alpha_0$ du moment du poids à l'équilibre. Le couple résultant s'oppose alors à tout petit écart angulaire et les frottements amortissent le mouvement.

### Q8
#### Solution
On identifie le dénominateur de Q7 à $1+(2\xi/\omega_0)p+p^2/\omega_0^2$.

$$
\boxed{A = \frac{dM}{k - dM g_M\cos\alpha_0}}
$$

$$
\boxed{\omega_0 = \sqrt{\frac{k - dM g_M\cos\alpha_0}{J}}}
$$

$$
\boxed{\xi = \frac{\mu}{2\sqrt{J(k - dM g_M\cos\alpha_0)}}}
$$

($A$ est en $\mathrm{rad\cdot s^2\cdot m^{-1}}$, cohérent avec l'exigence 2.1.)

### Q9
#### Solution
Comme $A=dM/K$, on cherche à rendre $K$ aussi petit que possible tout en gardant $K>0$. Pour $0<k\leq dM g_M$, la limite de stabilité est accessible. Sur $[0^\circ,90^\circ]$, il faut alors choisir

$$
\boxed{\alpha_0\ \longrightarrow\ \alpha_c=\arccos\!\left(\frac{k}{dM g_M}\right)\quad\text{par valeurs supérieures}.}
$$

Ainsi $K\to0^+$ et $A\to+\infty$. **Il n'y a pas de maximum fini en régime stable**, car à l'angle critique un pôle est nul. C'est le cas pertinent si l'exigence 2.1 est vérifiée à $30^\circ$. Avec $g_M\simeq4\ \mathrm{m\,s^{-2}}$, elle donne

$$
\frac{k}{dM g_M}=\cos 30^\circ+\frac{1}{g_M A(30^\circ)}<\frac{\sqrt3}{2}+\frac18<1.
$$

Si au contraire $k>dM g_M$, la stabilité est assurée même à $\alpha_0=0$ et le gain y est maximal.

### Q10
#### Solution
Sur la figure A, tracer l'horizontale à $10\ \mathrm{dB}$ et les verticales aux graduations $6\times10^{-2}$ et $3\times10^0\ \mathrm{rad\,s^{-1}}$ de l'axe logarithmique.

Entre ces verticales, le gain $20\log_{10}|H(j\omega)|$ est au niveau du seuil de $10\ \mathrm{dB}$ en bas de bande, s'élève jusqu'au pic de résonance et reste au-dessus du seuil à la borne haute. **L'exigence 2.2 est satisfaite à la précision du tracé.**

## Partie 4 — Optimisation de la réponse par un asservissement

### Q11
#### Solution
La consigne est nulle, donc $\varepsilon=-U=-K_D\alpha$. D'après la figure 4, $C_{HF}$ désigne le moment fourni par la bobine. Les équations sont

$$
\begin{aligned}
C_{HF}(p)&=\frac{K_1 K_H p}{1+\tau_H p}\,\varepsilon(p),\\
(K+Jp^2)\alpha(p)&=dM\gamma_{x2}(p)+C_{HF}(p).
\end{aligned}
$$

On élimine les grandeurs intermédiaires et l'on obtient

$$
H_\gamma(p) = \frac{U(p)}{\gamma_{x2}(p)} = \frac{dM\,K_D\,(1+\tau_H p)}{(K+Jp^2)(1+\tau_H p) + K_1 K_H K_D\,p}
$$

En divisant numérateur et dénominateur par $K$ :

$$
\boxed{H_\gamma(p) = K_{HF}\,\frac{1+a_1 p}{1+b_1 p+b_2 p^2+b_3 p^3}}
$$

avec :

$$
\boxed{\begin{aligned}
K_{HF}&=\frac{dM K_D}{K},\\
a_1&=\tau_H,\\
b_1&=\tau_H+\frac{K_1 K_H K_D}{K},\\
b_2&=\frac JK,\\
b_3&=\frac{J\tau_H}{K}.
\end{aligned}}
$$

### Q12
#### Solution
**Stabilité.** La table 4 donne des pôles à partie réelle strictement négative pour les trois réglages proposés. Pour couvrir tout l'intervalle, considérons le dénominateur de Q11 avant normalisation,

$$
D(p)=(K+Jp^2)(1+\tau_H p)+K_1K_HK_Dp.
$$

Comme $D(0)=K>0$, zéro n'est pas un pôle. Si $p\ne0$ et $\operatorname{Re}p\geq0$, alors

$$
\frac{D(p)}{p(1+\tau_H p)}=Jp+\frac Kp+\frac{K_1K_HK_D}{1+\tau_H p}.
$$

Les deux premiers termes ont une partie réelle positive ou nulle. Celle du dernier est strictement positive car elle vaut $K_1K_HK_D(1+\tau_H\operatorname{Re}p)/|1+\tau_H p|^2$ et tous les gains sont positifs. La somme ne peut donc pas s'annuler. **Tous les pôles ont une partie réelle strictement négative pour tout $K_1\in[0{,}05\,;5]\ \mathrm s$.**

**Choix de $K_1$.** Sur la figure 5, le réglage à $0{,}05\ \mathrm s$ produit un pic de résonance vers $2{,}3\ \mathrm{rad\,s^{-1}}$. Les deux autres courbes décroissent sans pic.

À 3 dB sous le plateau d'environ 113,3 dB, on lit une coupure voisine de $0{,}64\ \mathrm{rad\,s^{-1}}$ pour $0{,}5\ \mathrm s$, contre environ $0{,}07\ \mathrm{rad\,s^{-1}}$ pour $5\ \mathrm s$.

Pour maximiser la bande passante sans résonance (exigence 3.1), on retient donc

$$
\boxed{K_1 = 0{,}5\ \mathrm{s}}
$$

### Q13
#### Solution
Pour $K_1=0{,}5\ \mathrm s$, l'annexe 4 donne $\tau_H=10^{-3}\ \mathrm s$. Le zéro $-1/\tau_H$ coïncide, à la précision de la table 4, avec le pôle rapide $p_1\simeq-1000\ \mathrm{s^{-1}}$. Le rapport $(1+\tau_H p)/(1-p/p_1)$ est donc assimilable à 1 dans la bande étudiée.

Pour les deux autres pôles de la table 4, on obtient

$$
\begin{aligned}
\tau_2&=-1/p_2=1/0{,}64\simeq1{,}56\ \mathrm s,\\
\tau_3&=-1/p_3=1/9{,}32\simeq0{,}107\ \mathrm s.
\end{aligned}
$$

Le rapport $\tau_2/\tau_3\simeq14{,}6$ justifie $\tau_2\gg\tau_3$. Le gain statique étant inchangé, il reste

$$
\boxed{H_\gamma(p)\simeq\frac{dM K_D}{K}\,\frac{1}{(1+\tau_2p)(1+\tau_3p)}.}
$$

### Q14
#### Solution
**Exigence 3.2.** Pour un échelon d'accélération d'amplitude $\gamma_0\ne0$, la boucle HF est stable et $\varepsilon=-U$. Le théorème de la valeur finale donne

$$
\begin{aligned}
\varepsilon(\infty)&=-\lim_{p\to0}p\,H_\gamma(p)\frac{\gamma_0}{p}\\
&=-\frac{dM K_D}{K}\gamma_0\ne0.
\end{aligned}
$$

Il reste un déplacement angulaire $\Delta\alpha(\infty)=dM\gamma_0/K$. **L'exigence 3.2 n'est pas satisfaite.**

**Exigence 3.3.** Sur la figure 5, la courbe en tirets pour $K_1=0{,}5\ \mathrm s$ est à environ 113 dB à $0{,}06\ \mathrm{rad\,s^{-1}}$. Elle descend sous 110 dB vers $0{,}69\ \mathrm{rad\,s^{-1}}$ et n'atteint qu'environ 99,3 dB à $3\ \mathrm{rad\,s^{-1}}$. Le gain est donc insuffisant sur le haut de la bande et reste élevé sous sa borne basse. **L'exigence 3.3 n'est pas satisfaite.**

### Q15
#### Solution
Le correcteur proportionnel-intégral $K_4(1+\tau_4p)/p$ place un intégrateur **en amont du point d'entrée de la perturbation** $dM\gamma_{x2}$. Pour un échelon d'accélération, la bobine BF peut ainsi maintenir le couple constant qui compense la perturbation, même lorsque l'écart est nul. En régime permanent stable, un écart constant non nul ferait croître indéfiniment la sortie de l'intégrateur. L'écart tend donc vers zéro et le pendule revient à l'équilibre, conformément à l'exigence 3.2.

### Q16
#### Solution
On ouvre la boucle de la figure 6 en annulant la perturbation. Le gain $dM$ est extérieur à la boucle. Le moment $C_{BF}(p)$ est la sortie de la bobine, de transfert $K_B/(1+\tau_Bp)$. Le produit des blocs donne

$$
\boxed{H_{BO}(p)=\frac{U(p)}{\varepsilon(p)}=\frac{K_4 K_B K_D}{K}\,\frac{1+\tau_4p}{p(1+\tau_Bp)(1+\tau_2p)(1+\tau_3p)}.}
$$

D'après l'annexe 4 et Q13, $\tau_B=0{,}10\ \mathrm s$, $\tau_3\simeq0{,}107\ \mathrm s$ et $\tau_2\simeq1{,}56\ \mathrm s$. Le pôle non nul le plus lent est donc $-1/\tau_2$. Pour le compenser par le zéro $-1/\tau_4$ du PI tout en conservant l'intégrateur, il faut choisir

$$
\boxed{\tau_4 = \tau_2 \approx 1{,}56\ \mathrm{s}}
$$

### Q17
#### Solution
Sur le diagramme de gain de la figure B, tracer les verticales à $0{,}06$ et $3\ \mathrm{rad\,s^{-1}}$ ainsi que les horizontales à 110 et 120 dB. Le gain doit atteindre 110 dB dans la seule bande utile (3.3) et rester **strictement inférieur à 120 dB à toute pulsation** (3.4).

Les trois courbes restent sous 120 dB. Pour distinguer les réglages, on compare notamment le franchissement du seuil de 110 dB à la borne basse de la bande.

| $K_4$ en $\mathrm{s^{-1}}$ | Comparaison au gabarit de la figure B |
|---|---|
| $10^{-4}$ | L'amplification s'étend trop loin vers les basses fréquences, sous $0{,}06\ \mathrm{rad\,s^{-1}}$. |
| $10^{-3}$ | Le seuil est atteint au voisinage de $0{,}06\ \mathrm{rad\,s^{-1}}$. La bande amplifiée est la plus proche de l'intervalle demandé. |
| $10^{-2}$ | Une partie des basses fréquences utiles est atténuée. |

Le meilleur compromis graphique est donc

$$
\boxed{K_4=10^{-3}\ \mathrm{s^{-1}}.}
$$

Le modèle réduit de la figure 6 ne reproduit toutefois pas ce gabarit en haut de bande. D'après Q11 et Q13, $b_1\simeq\tau_H+\tau_2+\tau_3$. Avec les données de l'annexe 4, on en déduit

$$
K\simeq\frac{K_1K_HK_D}{\tau_2+\tau_3}\simeq1{,}33\times10^{-3}\ \mathrm{N\,m\,rad^{-1}}.
$$

À $3\ \mathrm{rad\,s^{-1}}$, Q16 donne alors $|H_{BO}(3j)|\simeq1{,}7\times10^{-3}$ pour le réglage retenu. Comme $U=H_\gamma\gamma_{x2}-H_{BO}U$, le gain de $H_\gamma/(1+H_{BO})$ reste proche des 99,3 dB de Q14 à cette borne. Le choix graphique est donc un compromis.

### Q18
#### Solution
En basse fréquence, l'intégrateur de la chaîne BF ramène le pendule à l'équilibre et $U/\gamma_{x2}$ tend vers zéro. En haute fréquence, le pendule mécanique atténue le signal et ce transfert tend aussi vers zéro. Le pendule asservi réalise donc un **filtre passe-bande**. Il privilégie les secousses martiennes de la bande visée $[0{,}01\,;0{,}5]\ \mathrm{Hz}$ tout en atténuant les dérives thermiques journalières et saisonnières et le bruit de haute fréquence.

## Partie 5 — Insensibilité des pendules au bruit environnant

### Q19
#### Solution
D'après l'annexe 5, la verticale est $\vec y_0$. L'azimut $\beta_i$ est mesuré de $\vec z_0$ vers $\vec x_0$. La direction de sensibilité du pendule $i$ s'écrit donc

$$
\cos\alpha_0\big(\sin\beta_i\,\vec x_0+\cos\beta_i\,\vec z_0\big)+\sin\alpha_0\,\vec y_0.
$$

Les produits scalaires avec l'accélération donnent les lignes de $P$ dans l'ordre $(x_0,y_0,z_0)$. Les six termes à compléter sont ceux des deux dernières colonnes.

$$
P=\begin{pmatrix}
\cos\alpha_0\sin\beta_u & \sin\alpha_0 & \cos\alpha_0\cos\beta_u\\
\cos\alpha_0\sin\beta_v & \sin\alpha_0 & \cos\alpha_0\cos\beta_v\\
\cos\alpha_0\sin\beta_w & \sin\alpha_0 & \cos\alpha_0\cos\beta_w
\end{pmatrix}
$$

### Q20
#### Solution
Avec $\beta_u = 0^\circ$, $\beta_v = 120^\circ$, $\beta_w = 240^\circ$ :

$$
P=\begin{pmatrix}
0 & \sin\alpha_0 & \cos\alpha_0\\
\frac{\sqrt3}{2}\cos\alpha_0 & \sin\alpha_0 & -\frac12\cos\alpha_0\\
-\frac{\sqrt3}{2}\cos\alpha_0 & \sin\alpha_0 & -\frac12\cos\alpha_0
\end{pmatrix}
$$

### Q21
#### Solution
On mesure $\vec{\Gamma}^{\,*}\cdot\vec{u} = \gamma_u + \varepsilon$, et de même selon $\vec{v}$ et $\vec{w}$, donc :

$$
P\begin{pmatrix}\gamma_{x0}^*\\ \gamma_{y0}^*\\ \gamma_{z0}^*\end{pmatrix} = \begin{pmatrix}\gamma_u+\varepsilon\\ \gamma_v+\varepsilon\\ \gamma_w+\varepsilon\end{pmatrix}
$$

On reprend la matrice inverse donnée page 9 dans l'ordre $(x_0,y_0,z_0)$.

$$
P^{-1}=\begin{pmatrix}
0 & \frac{1}{\sqrt3\cos\alpha_0} & -\frac{1}{\sqrt3\cos\alpha_0}\\
\frac{1}{3\sin\alpha_0} & \frac{1}{3\sin\alpha_0} & \frac{1}{3\sin\alpha_0}\\
\frac{2}{3\cos\alpha_0} & -\frac{1}{3\cos\alpha_0} & -\frac{1}{3\cos\alpha_0}
\end{pmatrix}
$$

Le produit par le vecteur des mesures bruitées donne

$$
\begin{aligned}
\gamma_{x0}^*&=\frac{\gamma_v-\gamma_w}{\sqrt3\cos\alpha_0},\\
\gamma_{y0}^*&=\frac{\gamma_u+\gamma_v+\gamma_w+3\varepsilon}{3\sin\alpha_0},\\
\gamma_{z0}^*&=\frac{2\gamma_u-\gamma_v-\gamma_w}{3\cos\alpha_0}.
\end{aligned}
$$

Les trois mesures sans bruit vérifient $(\gamma_u,\gamma_v,\gamma_w)^T=P(\gamma_{x0},\gamma_{y0},\gamma_{z0})^T$. Le bruit commun ajoute à chaque composante $\varepsilon$ multiplié par la somme des coefficients de la ligne correspondante de $P^{-1}$. Ainsi

$$
\boxed{\begin{aligned}
\gamma_{x0}^*&=\gamma_{x0},\\
\gamma_{y0}^*&=\gamma_{y0}+\frac{\varepsilon}{\sin\alpha_0},\\
\gamma_{z0}^*&=\gamma_{z0}.
\end{aligned}}
$$

**Seule la composante verticale $y_0$ est affectée.** Le bruit commun s'annule sur les deux composantes horizontales $x_0$ et $z_0$.

### Q22
#### Solution
Pour $0<\alpha_0<90^\circ$, l'amplitude du bruit sur $y_0$ vaut $|\varepsilon|/\sin\alpha_0$. Pour un bruit non nul, elle décroît vers $|\varepsilon|$ lorsque

$$
\boxed{\alpha_0\longrightarrow90^\circ.}
$$

À $90^\circ$, les trois directions de sensibilité se confondent avec $\vec y_0$ et $\det P=\frac{3\sqrt3}{2}\cos^2\alpha_0\sin\alpha_0=0$. **Cette limite est incompatible avec une mesure dans les trois directions.** Elle donne en outre $A=dM/k$, le gain le plus faible sur le domaine stable considéré en Q9.

Le compromis retenu est

$$
\boxed{\alpha_0=30^\circ.}
$$

Les trois directions sont alors indépendantes, le gain mécanique est supérieur à celui obtenu à $90^\circ$ et l'erreur verticale vaut $2\varepsilon$.

## Partie 6 — Filtrage et stockage des données mesurées

### Q23
#### Solution
Théorème de Shannon : il faut $f_e \geq 2 f_{max}$ pour éviter le repliement de spectre. Avec $f_v = 1$ Hz et $f_p = 0{,}1$ Hz :

$$
\boxed{\begin{aligned}
f_{ev\,\min}&=2f_v=2\ \mathrm{Hz},\\
f_{ep\,\min}&=2f_p=0{,}2\ \mathrm{Hz}.
\end{aligned}}
$$

### Q24
#### Solution
Chaque système VBB fournit deux voies (vitesse $u_v$ échantillonnée à $f_{ev} = 20$ Hz, position $u_p$ à $f_{ep} = 1$ Hz), soit $3 \times (20+1) = 63$ échantillons par seconde, numérisés sur 24 bits. Sur 24 h ($86\,400$ s) :

$$
N_{bits} = 63 \times 24 \times 86\,400 = 1{,}306368\times10^{8}\ \mathrm{bits}
$$

$$
\boxed{C = \frac{1{,}306368\times10^{8}}{8} = 1{,}63296\times10^{7}\ \mathrm{o} \approx 16{,}3\ \mathrm{Mo} \; (15{,}6\ \mathrm{Mio})}
$$

### Q25
#### Solution
Les autres instruments représentent 98,6 Mo par jour, soit au total $98{,}6 + 16{,}3 = 114{,}9$ Mo/jour. Avec une carte de 500 Mo :

$$
\boxed{N_{jours} = \frac{500}{114{,}9} \approx 4{,}35 \ \Rightarrow\ 4\ \text{jours complets de stockage}}
$$

## Partie 7 — Synthèse

### Q26
#### Solution
Trois éléments qui permettent au sismomètre VBB de donner une mesure fidèle de la vitesse et de la position du sol dans toutes les directions, en s'affranchissant des défauts de positionnement et du bruit environnant (avec leur rôle) :

1. **Les trois systèmes pendulaires disposés à 120° en azimut** fournissent trois projections indépendantes. La recombinaison par $P^{-1}$ restitue les trois composantes et élimine le bruit commun sur les deux horizontales. Sur la verticale $y_0$, il reste $\varepsilon/\sin\alpha_0$.
2. **Le réglage à distance de l'équilibre** par la masselotte de 60 g sur une course de 18 mm fournit un moment réglable de $\pm1{,}08\ \mathrm{N\,mm}$. Il compense les défauts d'inclinaison du sol martien lorsque les pieds réglables ne suffisent pas.
3. **L'asservissement par les bobines HF et BF** amortit la résonance, ramène le pendule à l'équilibre en régime permanent et atténue les dérives thermiques lentes. Dans la bande utile, une première intégration de la tension image de l'accélération donne un signal de vitesse, puis une seconde fournit un signal de position (figure 8).

(Protection complémentaire : la sphère sous vide et le bouclier thermique isolent l'instrument du vent et des variations de température.)

## Bilan

- **Statique/dynamique du pendule inversé** : PFS/TMD en O1 projeté sur $\vec{z_1}$ ; précontrainte $C_0 = k(\alpha_{eq}-\alpha_0) - dM g_M\sin\alpha_{eq}$ ; réglage par la masselotte : $\pm m g_M(c/2)\sin\alpha_0 = \pm 1{,}08\ \mathrm{N\,mm}$ (exigence 1.1 validée).
- **Sensibilité au séisme** : $\gamma_{x2} = \vec{\Gamma}(O_1,1/R_0)\cdot\vec{x_2}$. L'équation est non linéaire (terme en $\sin\alpha$), puis linéarisée en $\alpha_0$.
- FT du second ordre $H(p) = \dfrac{A}{1+\frac{\mu}{K}p+\frac{J}{K}p^2}$ avec $K = k - dM g_M\cos\alpha_0$ ; stabilité $K>0$ (rôle stabilisateur du ressort).
- **Gain et dynamique.** $A=dM/K$, $\omega_0=\sqrt{K/J}$ et $\xi=\mu/(2\sqrt{JK})$. Le gain croît sans borne lorsque $K$ tend vers zéro par valeurs positives.
- **Asservissement HF.** $H_\gamma(p) = K_{HF}\dfrac{1+a_1 p}{1+b_1 p+b_2 p^2+b_3 p^3}$ est stable pour toute la gamme. Avec $K_1=0{,}5\ \mathrm s$, on évite la résonance tout en maximisant la bande passante parmi les réglages admissibles. Les constantes de temps conservées sont $\tau_2\simeq1{,}56\ \mathrm s$ et $\tau_3\simeq0{,}107\ \mathrm s$.
- **Asservissement complet.** La HF seule laisse un écart statique et un gain insuffisant en haut de bande. Le PI en amont de la perturbation annule l'écart statique avec une boucle stable. On choisit $\tau_4=\tau_2$ et, d'après la figure B, $K_4=10^{-3}\ \mathrm{s^{-1}}$. Le pendule asservi réalise un passe-bande.
- **Bruit.** La recombinaison ajoute $(0,\varepsilon/\sin\alpha_0,0)^T$ aux composantes de l'accélération dans la base $b_0$. La limite de bruit minimal à $90^\circ$ rend $P$ singulière. Le compromis retenu est $\alpha_0=30^\circ$.
- **Stockage** : Shannon $f_e \geq 2f_{max}$ (2 Hz et 0,2 Hz) ; 24 h × 63 éch/s × 24 bits $\simeq$ 16,3 Mo ; avec 98,6 Mo/jour d'autres données, une carte de 500 Mo assure $\simeq$ 4 jours de stockage.
