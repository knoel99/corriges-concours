# Mines-Ponts PSI — Sciences industrielles 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0937e5c0c4bed877aa9fb66566ec9b6ec91dfdfa#diff-d1b82636f8aff465810ded1ab3af652e2eb44bdc9d719cd612b444955d43ff68) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ddc64a9ece96e61cf13db56131811aa0f1d30318#diff-d1b82636f8aff465810ded1ab3af652e2eb44bdc9d719cd612b444955d43ff68) |

## Présentation du sujet

Le SmarGon positionne et oriente un échantillon cristallin dans un faisceau de rayons X. L'épreuve étudie deux des six coordonnées de positionnement : l'abscisse $x_E$ et l'angle $\theta$. Deux actionneurs linéaires commandent ces coordonnées par l'intermédiaire d'un mécanisme parallèle.

Les 33 questions portent sur l'architecture, le dimensionnement en course et en effort, puis la dynamique des actionneurs piézo-électriques dans les modes « scan » et « stick-slip ». On note les positions des coulisseaux $\lambda_2,\lambda_4$ et la longueur de bielle $l_3$.

## 2. Modélisation des chaînes fonctionnelles

### Q1
#### Solution

D'après l'annexe 2, la chaîne reçoit la puissance électrique du secteur (230 V, 50 Hz) et les ordres de l'organe de commande.

1. **Distribuer** la puissance électrique par la carte de conditionnement.
2. **Convertir** la puissance distribuée en puissance mécanique de translation par les deux actionneurs piézo-électriques.
3. **Transmettre** cette puissance par la structure terminale à barres pour obtenir la puissance mécanique de rotation de l'axe étudié.
4. **Agir** sur l'échantillon par son support. En sortie, l'échantillon est orienté à l'angle demandé.

Les grandeurs de puissance sont la tension et le courant côté électrique, la force et la vitesse côté actionneur, le couple et la vitesse angulaire pour la composante de rotation en sortie. L'angle dépend du déplacement **différentiel** des coulisseaux.

## 3. Validation de la structure parallèle

### Q2
#### Solution

Le graphe de la figure 4 comporte **cinq solides et sept liaisons**.

- **1–2** — Glissière de direction $\vec x$. Le point $A$ se déplace sur la droite $y=e$.
- **2–3** — Pivot d'axe $(A,\vec z)$.
- **3–5** — Deux liaisons sphériques (rotules) en parallèle de centres $B_1$ et $B_2$, avec $(B_1B_2)$ parallèle à $\vec z$.
- **5–4** — Deux liaisons sphériques en parallèle de centres $C_1$ et $C_2$, avec $(C_1C_2)$ parallèle à $\vec z$.
- **4–1** — Glissière de direction $\vec x$. Le point $C$ se déplace sur $(O,\vec x)$.

Chaque paire de sphériques impose la coïncidence de deux points distincts et ne laisse libre que la rotation autour de leur droite. C'est ce qui donne les pivots équivalents en $B$ et $C$ de la figure 5.

### Q3
#### Solution

Les quatre solides mobiles ont deux mobilités utiles en configuration régulière. Les deux translations fixent la configuration de la boucle à la branche d'assemblage près, sans mobilité interne. En comptage spatial, les deux glissières et le pivot fournissent chacun cinq inconnues statiques, les quatre sphériques chacune trois. On dispose de six équations d'équilibre par solide mobile.

$$\boxed{h=(3\times5+4\times3)-6\times4+2=5.}$$

Remplacer chaque paire de sphériques par un pivot ferait perdre une inconnue par paire et donnerait $h=3$ pour le modèle simplifié.

### Q4
#### Solution

Les contraintes redondantes permettent de reprendre une charge par plusieurs chemins mécaniques. Avec des pièces et des guidages correctement dimensionnés et alignés, la structure peut ainsi être **plus raide**, donc moins se déformer sous charge et mieux maintenir la position de l'échantillon. L'hyperstatisme contribue à cet objectif ; sa valeur seule ne chiffre pas l'erreur de positionnement.

## 4. Choix des actionneurs

### 4.1. Choix d'un actionneur validant l'exigence 1.2.3 « Domaine atteignable »

### Q5
#### Solution

Posons $g(\theta)=\overrightarrow{CE}\cdot\vec x$, $v(\theta)=\overrightarrow{CE}\cdot\vec y$ et notons $\delta(\theta)$ la valeur de $\Delta\lambda=\lambda_4-\lambda_2$ sur la branche de fonctionnement. On a $x_E=\lambda_4+g(\theta)$ et $g'(\theta)=-v(\theta)$.

- **Mouvement 1 : les deux actionneurs avancent de la même quantité.** À angle fixé, $g$ et $\delta$ sont constants, d'où $\dot\lambda_2=\dot\lambda_4=\dot x_E>0$.
- **Mouvement 2.** À $x_E$ fixé et pour $\dot\theta>0$, on obtient

$$
\begin{aligned}
\dot\lambda_4&=v(\theta)\dot\theta,\\
\dot\lambda_2&=\big[v(\theta)-\delta'(\theta)\big]\dot\theta .
\end{aligned}
$$

Sur la figure 5, $E$ est à la hauteur de $C$, donc $v=0$ à cet instant.

La fermeture de Q6 donne $\delta'=Y-X\tan\alpha>0$, car les deux composantes $X,Y$ de $\overrightarrow{CB}$ sont positives et $\tan\alpha<0$. Il faut cocher **$\dot\lambda_2<0$ et $\dot\lambda_4=0$** dans la position dessinée.

Cet arrêt de 4 est instantané. Le point $E$ étant à droite de $C$, on a $g>0$. Avec $v'=g$, il vient $g''=-g<0$ : la projection $g$ est maximale dans la position dessinée. Lors d'une rotation finie, $\lambda_4=x_E-g$ n'augmente donc qu'au second ordre, alors que 2 recule au premier ordre.

### Q6
#### Solution

On écrit $\overrightarrow{OA}+\overrightarrow{AB}=\overrightarrow{OC}+\overrightarrow{CB}$. En posant

$$
\begin{aligned}
X&=b\cos\theta-c\sin\theta,\\
Y&=b\sin\theta+c\cos\theta,
\end{aligned}
$$

les projections sont $l_3\cos\alpha=\Delta\lambda+X$ et $l_3\sin\alpha=Y-e$. La somme des carrés donne

$$(\Delta\lambda+X)^2+(Y-e)^2=l_3^2.$$

Comme $X^2+Y^2=b^2+c^2$, les coefficients du trinôme demandé sont

$$\boxed{A_1(\theta)=2(b\cos\theta-c\sin\theta)}$$

$$\boxed{B_1(\theta)=b^2+c^2+e^2-l_3^2-2e(b\sin\theta+c\cos\theta).}$$

### Q7
#### Solution

L'exigence 1.2.3 impose une translation de $9\ \mathrm{cm}=90\ \mathrm{mm}$ et une orientation de $-90^\circ$ à $0^\circ$. Sur la figure 6, $\Delta\lambda$ passe de $50$ à environ $88\ \mathrm{mm}$, soit une variation de **38 mm**. La translation seule élimine les SLC 17 et SLC 24.

En attribuant le débattement angulaire à 2, comme en Q5, et en négligeant la variation de la projection $g$ pour ce dimensionnement, les courses cumulées sont

$$
\begin{aligned}
L_4&\simeq90\ \mathrm{mm},\\
L_2&\simeq[90+(88-50)]\ \mathrm{mm}=128\ \mathrm{mm}.
\end{aligned}
$$

Les **CLS 32, CLS 52 et CLS 92** conviennent pour 4. Pour 2, **seul le CLS 92** (160 mm) couvre 128 mm, le CLS 52 étant limité à 123 mm. On retient donc **le CLS 92** pour équiper les deux axes à l'identique.

Cette estimation suppose $g$ constant. Les positions exactes sont

$$
\begin{aligned}
\lambda_4&=x_E-g(\theta),\\
\lambda_2&=x_E-g(\theta)-\delta(\theta).
\end{aligned}
$$

Pour couvrir toutes les combinaisons des deux plages, il faut ajouter à $90\ \mathrm{mm}$ l'étendue de $g$ pour 4 et celle de $g+\delta$ pour 2.

Si, comme le suggère la figure 5, $\overrightarrow{CE}$ est plus proche de $\vec x_5$ que de $\vec y_5$, alors $g(0)\geq g(-\pi/2)$. En combinant les extrêmes de translation et d'orientation, il faut donc au moins $(90+38)\ \mathrm{mm}=128\ \mathrm{mm}$ de course sur 2.

La cote de $E$ sur 5 n'est pas donnée. La validation exacte du CLS 92 sur tout le domaine suppose que ces deux étendues restent inférieures ou égales à $160-90=70\ \mathrm{mm}$.

### 4.2. Choix d'un actionneur validant l'exigence 1.1 « Maintenir en position »

### Q8
#### Solution

Isolons la bielle 3. Son poids est négligé ; elle ne reçoit que les actions en $A$ et $B$, sans couple suivant $\vec z$ dans le modèle plan. L'équilibre en moment autour de $(A,\vec z)$ impose que la force en $B$ ait pour droite d'action $(AB)$. L'équilibre des résultantes impose deux forces opposées. Ainsi

$$\boxed{\vec R_{5\to3}=X_{53}\vec x_3.}$$

### Q9
#### Solution

Isolons 5 et écrivons le **théorème du moment statique en $C$, projeté sur $\vec z$**. La liaison en $C$ n'intervient pas. En $B$, l'action de 3 sur 5 vaut $-X_{53}\vec x_3$. Posons

$$D=c\cos(\theta-\alpha)+b\sin(\theta-\alpha).$$

Le moment de l'effort en $B$ se calcule par $X_{53}(Y\cos\alpha-X\sin\alpha)=X_{53}D$. En ajoutant celui du poids, l'équation scalaire s'écrit

$$X_{53}D-P\left(d\cos\theta-\tfrac c2\sin\theta\right)=0.$$

Hors singularité, on obtient

$$\boxed{X_{53}=P\,\frac{d\cos\theta-\tfrac c2\sin\theta}{c\cos(\theta-\alpha)+b\sin(\theta-\alpha)}.}$$

### Q10
#### Solution

Sur $\{2,3\}$, les actions en $A$ sont internes. La glissière parfaite 1–2 ne transmet pas d'effort suivant $\vec x$. Le théorème de la résultante statique suivant $\vec x$ donne $F+X_{53}\cos\alpha=0$. Par suite,

$$\boxed{F=P\,\frac{-d\cos\theta+\tfrac c2\sin\theta}{c\cos(\theta-\alpha)+b\sin(\theta-\alpha)}\cos\alpha.}$$

Les constantes sont **$A_2=-d$ et $B_2=c/2$**. Il s'agit de l'effort algébrique de l'actionneur sur 2.

### Q11
#### Solution

La figure 7 donne des efforts négatifs. Vers $\Delta\lambda\simeq68\ \mathrm{mm}$, le minimum est voisin de $-6{,}4\ \mathrm N$. Il faut donc une capacité au moins égale à **$F_*=\max |F|\simeq6{,}4\ \mathrm N$**.

$$
\begin{array}{c|ccccc}
\text{Référence} &\text{SLC 17}&\text{SLC 24}&\text{CLS 32}&\text{CLS 52}&\text{CLS 92}\\ \hline
\text{Force (N)} &3{,}5&5{,}5&7&10{,}5&16
\end{array}
$$

Les **CLS 32, CLS 52 et CLS 92** vérifient le critère d'effort de l'exigence 1.1. Le **CLS 92** retenu en Q7 convient donc aussi pour le maintien.

## 5. Validation des exigences de stabilité et de précision

### 5.1. Vérification de l'exigence de stabilité

L'actionneur est modélisé par une conversion électro-mécanique couplée à un système masse–ressort–amortisseur. La charge mécanique est ramenée à la coordonnée de translation de l'actionneur.

### 5.2. Détermination de la masse équivalente

### Q12
#### Solution

La symétrie par rapport au plan $(G_5,\vec x_5,\vec y_5)$ annule les produits d'inertie contenant une seule fois la coordonnée suivant $\vec z$. Ainsi **$D_5=E_5=0$**, sans condition de nullité sur $F_5$ :

$$
I(G_5,5)=
\begin{pmatrix}
A_5&-F_5&0\\
-F_5&B_5&0\\
0&0&C_5
\end{pmatrix}_{(\vec x_5,\vec y_5,\vec z)}.
$$

### Q13
#### Solution

Le solide 4 étant fixe, 5 tourne autour de l'axe fixe $(C,\vec z)$. Le moment d'inertie sur cet axe est, par transport,

$$J_C=C_5+m_5\left(d^2+\frac{c^2}{4}\right).$$

L'énergie demandée est donc

$$\boxed{E_c(5/1)=\frac12 J_C\dot\theta^2.}$$

### Q14
#### Solution

Le gain $K_c$ est **la pente de la tangente à la courbe $\theta(\Delta\lambda)$ au point d'ordonnée nulle**, et non celle d'une corde joignant les extrémités du domaine. Sa valeur en unités SI s'exprime en $\mathrm{rad\,m^{-1}}$.

En dérivant la fermeture de Q6 sur une branche régulière, on obtient $d\Delta\lambda/d\theta=Y-X\tan\alpha$. En notant $\alpha_0$ l'angle de la bielle pour $\theta=0$, il vient

$$\boxed{K_c=\frac{1}{c-b\tan\alpha_0}.}$$

Sur la figure 6, la tangente passe approximativement par $(88\ \mathrm{mm},0)$ et $(68\ \mathrm{mm},-0{,}62\ \mathrm{rad})$. Le triangle de pente donne

$$\boxed{K_c\simeq\frac{0{,}62}{20}\ \mathrm{rad\,mm^{-1}}\simeq31\ \mathrm{rad\,m^{-1}}.}$$

La loi locale est $\theta\simeq K_c(\Delta\lambda-\Delta\lambda_0)$ avec $\Delta\lambda_0\simeq88\ \mathrm{mm}$. Dans la relation linéarisée de l'énoncé, l'entrée désigne donc l'écart à ce point de fonctionnement.

### Q15
#### Solution

Le solide 2 est en translation, l'énergie de 3 est négligeable, et $\dot{\Delta\lambda}=-\dot\lambda_2$ puisque 4 est fixe. Localement $\dot\theta=-K_c\dot\lambda_2$. D'où

$$\boxed{E_c(\Sigma/1)=\frac12\left(m_2+J_CK_c^2\right)\dot\lambda_2^2.}$$

Par identification à l'énergie d'une masse en translation,

$$\boxed{M_{\rm eq}=m_2+\left[C_5+m_5\left(d^2+\frac{c^2}{4}\right)\right]K_c^2.}$$

### 5.3. Validation de l'exigence 1.2.4 du cahier des charges

### Q16
#### Solution

Sur la figure 8, la capacité $C$ est en parallèle avec le port de tension $e$. La loi des nœuds donne $i_R=C\dot e+i_M$ et la loi des mailles $u_m=e+Ri_R$. Avec $e=F/k_i$ et $i_M=k_i\dot\lambda$, il vient

$$\boxed{u_m=\frac{1}{k_i}F+\frac{RC}{k_i}\dot F+Rk_i\dot\lambda.}$$

Les coefficients dans l'ordre $F,\dot F,\dot\lambda$ sont **$a_0=1/k_i$, $a_1=RC/k_i$, $a_2=Rk_i$**.

### Q17
#### Solution

À conditions initiales nulles, en notant $\Lambda$ l'image de $\lambda$,

$$(a_0+a_1p)F(p)=U_m(p)-a_2p\Lambda(p).$$

Le document-réponse prend le retour sur la vitesse $V(p)=p\Lambda(p)$.

- **Bloc 1** en voie directe, de la tension corrigée à la force, $1/(a_0+a_1p)=k_i/(1+RCp)$.
- **Bloc 2** en retour négatif de vitesse, $a_2=Rk_i$.

### Q18
#### Solution

On isole la masse équivalente et on applique le **théorème de la résultante dynamique suivant l'axe du mouvement**, dans le référentiel galiléen. Le poids et la réaction de la glissière parfaite ont une projection nulle sur cet axe horizontal. Restent l'effort moteur $F$, celui du ressort $-k\lambda$ et celui de l'amortisseur $-\eta\dot\lambda$.

$$\boxed{M_{\rm eq}\ddot\lambda+\eta\dot\lambda+k\lambda=F.}$$

### Q19
#### Solution

Avec $V=p\Lambda$, le bilan s'écrit $M_{\rm eq}pV=F-(\eta+k/p)V$. D'où les trois blocs du document-réponse.

- **Bloc 3** — La vitesse donne l'effort à retrancher par le transfert $\eta+k/p$.
- **Bloc 4** — La force nette donne la vitesse par le transfert $1/(M_{\rm eq}p)$.
- **Bloc 5** — La vitesse donne le déplacement par l'intégrateur $1/p$.

### Q20
#### Solution

Posons $M=M_{\rm eq}$. En substituant $F(p)=(Mp^2+\eta p+k)\Lambda(p)$ dans l'équation électrique, on obtient le dénominateur $(a_0+a_1p)(Mp^2+\eta p+k)+a_2p$. Après division par $a_0k$,

$$\boxed{H(p)=\frac{\dfrac{1}{a_0k}}{1+\dfrac{a_0\eta+a_1k+a_2}{a_0k}p+\dfrac{a_0M+a_1\eta}{a_0k}p^2+\dfrac{a_1M}{a_0k}p^3}.}$$

Le gain statique est $H_0=k_i/k$ pour le modèle de Q16.

### Q21
#### Solution

On lit sur les axes réel et imaginaire de la figure 9, à la précision du graphique,

$$
\begin{aligned}
p_1&\simeq-3{,}43\times10^3\ \mathrm{s^{-1}},\\
p_2&\simeq(-1{,}48+j\,1{,}94)\times10^3\ \mathrm{s^{-1}},\\
p_3&\simeq(-1{,}48-j\,1{,}94)\times10^3\ \mathrm{s^{-1}}.
\end{aligned}
$$

**Toutes les parties réelles sont strictement négatives : le modèle est asymptotiquement stable. L'exigence de stabilité 1.2.4 est vérifiée.**

### 5.4. Vérification de l'exigence 1.2.1 a du cahier des charges

### Q22
#### Solution

Le dénominateur normalisé vaut $\prod_{i=1}^3(1-p/p_i)$. Le pôle $p_1$ est réel, et $p_2,p_3$ sont conjugués. Leur regroupement donne

$$\boxed{H(p)=\frac{H_0}{(1+\tau p)\left(1+\dfrac{2\xi}{\omega_0}p+\dfrac{p^2}{\omega_0^2}\right)}.}$$

Par identification des coefficients :

$$
\begin{aligned}
\tau&=-1/p_1,\\
\omega_0&=\sqrt{p_2p_3}=|p_2|,\\
\xi&=-\frac{p_2+p_3}{2\sqrt{p_2p_3}}.
\end{aligned}
$$

### Q23
#### Solution

Il n'y a pas de zéro permettant une compensation. D'après la figure 9, les temps de décroissance du mode réel et de la paire complexe valent respectivement $1/|p_1|\simeq0{,}29\ \mathrm{ms}$ et $1/|\Re(p_2)|\simeq0{,}68\ \mathrm{ms}$. Leur rapport est de l'ordre de deux. **Aucun mode n'est assez rapide devant l'autre pour justifier une réduction d'ordre sur le transitoire.** Une approximation de basse fréquence ne vaudrait que sur une bande restreinte.

### Q24
#### Solution

Pour $U_m(p)=U_0/p$, le modèle étant stable, le théorème de la valeur finale donne

$$\boxed{\lambda_{\rm fin}=\lim_{p\to0}pH(p)\frac{U_0}{p}=\frac{k_iU_0}{k}.}$$

### Q25
#### Solution

Avec les données du mode « scan »,

$$|\lambda_{\rm fin}|=\frac{4\times10}{16}\ \mu\mathrm m=2{,}5\ \mu\mathrm m.$$

**Le pas stabilisé est inférieur à $3\ \mu\mathrm m$ : l'exigence 1.2.1 a est vérifiée.**

### 5.5. Vérification de l'exigence 1.2.2 d du cahier des charges

### Q26
#### Solution

On utilise désormais les valeurs imposées en 5.5. Elles diffèrent de celles déduites de la figure 9. Les cassures sont $\omega_1=1/\tau\simeq3{,}3\times10^3\ \mathrm{rad\,s^{-1}}$ et $\omega_0=2{,}0\times10^4\ \mathrm{rad\,s^{-1}}$.

Avec $H_0=0{,}3\ \mu\mathrm m\,\mathrm V^{-1}$ et $1\ \mu\mathrm m\,\mathrm V^{-1}$ comme référence, le niveau initial est $G_0=20\log_{10}(0{,}3)\simeq-10{,}5$ dB.

- Avant $\omega_1$, le gain est constant à $G_0$. La phase vaut $0^\circ$.
- De $\omega_1$ à $\omega_0$, le gain vaut $G_0-20\log_{10}(\omega/\omega_1)$. La phase vaut $-90^\circ$.
- Après $\omega_0$, le gain vaut $G_0-20\log_{10}(\omega_0/\omega_1)-60\log_{10}(\omega/\omega_0)$. La phase vaut $-270^\circ$.

À la deuxième cassure, le **gain asymptotique** vaut environ $-26$ dB, et non le gain réel à la résonance.

Les deux diagrammes partagent le même axe logarithmique de pulsation.

```text
  Gain (dB)
  −10,5 ────────●   0 dB/décade
                  · · · ·   −20 dB/décade
    −26                   · ●
                              ╲
                                ╲
                                  ╲   −60 dB/décade
                                    ╲
    −68                               ●
                                        ╲
                                          ╲
                                            ╲
                                              ╲
                                                ╲
                                                  ╲
                                                    ╲
   −128                                               ●

  Phase (°)
      0 ────────┐
    −90         └───────────┐
                            │
   −270                     └─────────────────────────
        ┬───────┬──────┬────┬─────────┬───────────────┬─→ ω (rad/s)
        10³     ω₁    10⁴   ω₀       10⁵             10⁶
```

Pour un tracé de phase par rampes conventionnelles, additionner la transition de $-90^\circ$ de $0{,}1\omega_1$ à $10\omega_1$ et celle de $-180^\circ$ de $0{,}1\omega_0$ à $10\omega_0$.

### Q27
#### Solution

Avec $r=\omega/\omega_0$, le module est

$$|H(j\omega)|=\frac{H_0}{\sqrt{1+(\tau\omega)^2}\sqrt{(1-r^2)^2+4\xi^2r^2}}.$$

Le sommet de la figure 12 est juste avant $2$ sur l'axe gradué en $10^4\ \mathrm{rad\,s^{-1}}$. On lit **$\omega_R\simeq1{,}97\times10^4\ \mathrm{rad\,s^{-1}}$** et un gain d'environ $-10{,}1$ dB, soit $0{,}31\ \mu\mathrm m\,\mathrm V^{-1}$. Pour une excitation harmonique d'amplitude $U_0=10\ \mathrm V$,

$$\boxed{\widehat\lambda_R=U_0|H(j\omega_R)|\simeq3{,}1\ \mu\mathrm m.}$$

C'est l'amplitude au sens du diagramme de Bode. Pour la dent de scie de la figure 11, la projection de $U_0t/T$ sur la fondamentale donne un coefficient en cosinus nul et un coefficient en sinus $\frac{2}{T}\int_0^T (U_0t/T)\sin(2\pi t/T)\,\mathrm dt=-U_0/\pi$. La composante du déplacement à $\omega_R$ a donc pour amplitude $U_0|H(j\omega_R)|/\pi\simeq1{,}0\ \mu\mathrm m$. La crête du signal complet dépend aussi de la moyenne et des autres harmoniques.

### Q28
#### Solution

À $10^4\ \mathrm{rad\,s^{-1}}$, on a $r=0{,}5$ et $\tau\omega=3$, d'où $|H|\simeq0{,}126\ \mu\mathrm m\,\mathrm V^{-1}$, soit environ $-18$ dB. À même amplitude harmonique de commande, le facteur multiplicatif est

$$\boxed{\frac{\widehat\lambda_R}{\widehat\lambda_{10^4}}\simeq10^{8/20}\simeq2{,}5.}$$

### Q29
#### Solution

À la résonance, la pulsation dépasse $10^4\ \mathrm{rad\,s^{-1}}$ et la sensibilité vaut environ $0{,}31\ \mu\mathrm m\,\mathrm V^{-1}$. Pour vérifier le seuil strict sans erreur d'arrondi, on peut minorer le maximum par le module à $\omega_0$.

$$|H(j\omega_R)|\geq |H(j\omega_0)|=\frac{0{,}3}{0{,}16\sqrt{37}}\ \mu\mathrm m\,\mathrm V^{-1}.$$

Comme $0{,}16\sqrt{37}<1$, la sensibilité dépasse $0{,}3\ \mu\mathrm m\,\mathrm V^{-1}$. **L'exigence 1.2.2 d est vérifiée au point de pilotage choisi**, sans l'être sur toute la plage de hautes fréquences.

## 6. Synthèse : validation des performances en précision et en rapidité

### Première phase : mode d'approche « stick-slip »

### Q30
#### Solution

Sur la figure 13, les montées de $\theta$ à vitesse positive correspondent au **stick** (avance par adhérence). Les paliers à vitesse nulle correspondent au **slip** (retrait de l'actionneur en glissant sous le coulisseau). Par exemple, on repère le **stick de 2,47 à 2,63 ms**, puis le **slip de 2,63 à 2,79 ms** environ. Le motif se répète à chaque période.

### Q31
#### Solution

On prend deux points de la courbe de position au même endroit du cycle, séparés de $n$ périodes en régime établi. La vitesse angulaire d'approche est

$$\boxed{\overline{\dot\theta}=\frac{\theta(t+nT)-\theta(t)}{nT}.}$$

Pour le pilotage à la résonance, $T\simeq0{,}32\ \mathrm{ms}$. Sur les deux derniers paliers de la figure 13, on lit environ $0{,}0421^\circ$ à $2{,}65\ \mathrm{ms}$ puis $0{,}0484^\circ$ à $2{,}97\ \mathrm{ms}$.

$$\overline{\dot\theta}\simeq\frac{0{,}0484-0{,}0421}{0{,}32\times10^{-3}}\ {}^\circ\,\mathrm{s^{-1}}\simeq20^\circ\,\mathrm{s^{-1}}.$$

**La vitesse moyenne en régime établi est compatible avec les $20^\circ\,\mathrm{s^{-1}}$ de l'exigence 1.2.2 a**, à la précision du graphique.

### Seconde phase : mode « scan »

### Q32
#### Solution

Sur la figure 14, l'ordonnée est en degrés avec un facteur $10^{-6}$. L'angle part de zéro et tend vers **$\theta_{\rm fin}\simeq6\times10^{-6}\,{}^\circ$**. On trace les deux horizontales à $5{,}7\times10^{-6}\,{}^\circ$ et $6{,}3\times10^{-6}\,{}^\circ$.

Après le creux vers $1{,}04\ \mathrm{ms}$, la courbe franchit la borne basse pour la dernière fois. La projection de cette intersection sur l'axe des temps donne **$t_{5\%}\simeq1{,}1\ \mathrm{ms}$**.

### Q33
#### Solution

- **1.2.1 b.** Le pas lu vaut environ $6$ microdegrés, strictement inférieur aux $10$ microdegrés exigés.
- **1.2.1 c.** Le temps de réponse vérifie $1{,}1\ \mathrm{ms}<1{,}2\ \mathrm{ms}$.

**Les deux critères sont satisfaits d'après la figure 14.** Il subsiste une incohérence d'échelle pour l'angle. Avec un seul coulisseau actionné, Q14 et les données de 5.5 prévoient $|K_c|H_0U_0\simeq31\times3\times10^{-6}\ \mathrm{rad}$, soit environ $5{,}3\times10^{-3}\,{}^\circ$. Ce modèle ne reproduit donc pas le pas angulaire affiché et ne valide pas à lui seul 1.2.1 b.

## Bilan

La fermeture géométrique relie l'angle au déplacement différentiel ; son gain local intervient au carré dans la masse équivalente. La statique fournit l'effort signé, dont le maximum en valeur absolue dimensionne l'actionneur. Le modèle dynamique est un troisième ordre stable : il prévoit un pas statique de **$2{,}5\ \mu\mathrm m$** en « scan » et une sensibilité harmonique multipliée par **environ 2,5** près de la résonance en approche.
