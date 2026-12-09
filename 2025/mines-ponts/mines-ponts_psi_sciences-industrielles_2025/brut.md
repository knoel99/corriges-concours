# Mines-Ponts PSI — Sciences industrielles 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Le SmarGon positionne et oriente un échantillon cristallin dans un faisceau de rayons X. L'épreuve étudie deux des six coordonnées de positionnement : l'abscisse $x_E$ et l'angle $\theta$. Deux actionneurs linéaires commandent ces coordonnées par l'intermédiaire d'un mécanisme parallèle.

Les 33 questions portent sur l'architecture, le dimensionnement en course et en effort, puis la dynamique des actionneurs piézo-électriques dans les modes « scan » et « stick-slip ». On note les positions des coulisseaux $\lambda_2,\lambda_4$ et la longueur de bielle $l_3$. Les figures, le diagramme des exigences et le document-réponse ne sont pas lisibles dans l'extrait ; les résultats calculables sont distingués des lectures graphiques manquantes.

## 2. Modélisation des chaînes fonctionnelles

### Q1
#### Solution

**Alimenter** en énergie électrique → **distribuer/moduler** la tension suivant l'ordre de commande → **convertir** l'énergie électrique en énergie mécanique par effet piézo-électrique inverse → **transmettre et adapter** le déplacement linéaire par les coulisseaux et la structure parallèle → **orienter** le porte-échantillon.

Les grandeurs de puissance sont la tension et le courant côté électrique, la force et la vitesse côté actionneur, le couple et la vitesse angulaire pour la composante de rotation en sortie. L'angle dépend du déplacement **différentiel** des coulisseaux. Les désignations exactes des constituants de l'annexe 2 ne sont pas accessibles.

## 3. Validation de la structure parallèle

### Q2
#### Solution

Le graphe correspondant à la boucle décrite par les données géométriques est le suivant, avec les articulations modélisées par des pivots :

| Solides | Liaison | Caractéristique |
|---|---|---|
| 1–2 | Glissière | Direction $\vec x$ ; $A$ se déplace à l'ordonnée $e$ |
| 2–3 | Pivot | Axe $(A,\vec z)$ |
| 3–5 | Pivot | Axe $(B,\vec z)$ |
| 5–4 | Pivot | Axe $(C,\vec z)$ |
| 4–1 | Glissière | Direction $\vec x$ ; $C$ se déplace sur $(O,\vec x)$ |

**Boucle : $1-2-3-5-4-1$.** Le détail d'éventuelles liaisons supplémentaires ou dédoublées sur le modèle 3D de la figure 4 n'est pas restitué par le texte.

### Q3
#### Solution

Pour le graphe de Q2, il y a quatre solides mobiles, cinq liaisons à un degré de liberté et deux mobilités indépendantes en configuration régulière, sans mobilité interne. En comptage **spatial**, chaque liaison impose cinq contraintes scalaires. Le degré d'hyperstatisme est alors

$$\boxed{h=5\times 5-6\times 4+2=3.}$$

Ce nombre est celui du modèle à deux glissières et trois pivots simples. Le comptage plan de la même boucle donnerait $h_{\rm plan}=5\times 2-3\times 4+2=0$ ; ce n'est pas le comptage demandé pour la figure 4.

### Q4
#### Solution

Les contraintes redondantes permettent de reprendre une charge par plusieurs chemins mécaniques. Avec des pièces et des guidages correctement dimensionnés et alignés, la structure peut ainsi être **plus raide**, donc moins se déformer sous charge et mieux maintenir la position de l'échantillon. L'hyperstatisme contribue à cet objectif ; sa valeur seule ne chiffre pas l'erreur de positionnement.

## 4. Choix des actionneurs

### 4.1. Choix d'un actionneur validant l'exigence 1.2.3 « Domaine atteignable »

### Q5
#### Solution

Posons $g(\theta)=\overrightarrow{CE}\cdot\vec x$, $v(\theta)=\overrightarrow{CE}\cdot\vec y$ et notons $\delta(\theta)$ la valeur de $\Delta\lambda=\lambda_4-\lambda_2$ sur la branche de fonctionnement. On a $x_E=\lambda_4+g(\theta)$ et $g'(\theta)=-v(\theta)$.

- **Mouvement 1 : les deux actionneurs avancent de la même quantité.** À angle fixé, $g$ et $\delta$ sont constants, d'où $\dot\lambda_2=\dot\lambda_4=\dot x_E>0$.
- **Mouvement 2 :** à $x_E$ fixé et pour $\dot\theta>0$, les cases à cocher sont données par les signes suivants :

$$\begin{aligned}
\dot\lambda_4&=v(\theta)\dot\theta,\\
\dot\lambda_2&=\big[v(\theta)-\delta'(\theta)\big]\dot\theta .
\end{aligned}$$

La fermeture de Q6 donne $\delta'=Y-X\tan\alpha$, où $X,Y$ sont les composantes de $\overrightarrow{CB}$ dans la base fixe. Le signe des deux angles ne suffit pas à déterminer les deux cases : il manque notamment la position de $E$ par rapport à $C$ sur la figure 5.

### Q6
#### Solution

On écrit $\overrightarrow{OA}+\overrightarrow{AB}=\overrightarrow{OC}+\overrightarrow{CB}$. En posant

$$\begin{aligned}
X&=b\cos\theta-c\sin\theta,\\
Y&=b\sin\theta+c\cos\theta,
\end{aligned}$$

les projections sont $l_3\cos\alpha=\Delta\lambda+X$ et $l_3\sin\alpha=Y-e$. La somme des carrés donne

$$(\Delta\lambda+X)^2+(Y-e)^2=l_3^2.$$

Comme $X^2+Y^2=b^2+c^2$, les coefficients du trinôme demandé sont

$$\boxed{A_1(\theta)=2(b\cos\theta-c\sin\theta)}$$

$$\boxed{B_1(\theta)=b^2+c^2+e^2-l_3^2-2e(b\sin\theta+c\cos\theta).}$$

### Q7
#### Solution

Sur la branche de la figure 6, on relève $\delta(\theta)$ dans la plage angulaire exigée. Les positions à atteindre sont

$$\begin{aligned}
\lambda_4&=x_E-g(\theta),\\
\lambda_2&=x_E-g(\theta)-\delta(\theta).
\end{aligned}$$

Sur le domaine exigé, on calcule pour chaque axe la course $L_i=\max\lambda_i-\min\lambda_i$. Pour équiper les deux axes d'une même référence, il faut **une course catalogue au moins égale à $\max(L_2,L_4)$**. Les références par course croissante sont SLC 17 (12 mm), SLC 24 (54 mm), CLS 32 (102 mm), CLS 52 (123 mm) et CLS 92 (160 mm). On conserve la première qui atteint la course requise et toutes les suivantes. Ni les bornes du domaine de l'annexe 1 ni les abscisses de la figure 6 ne sont lisibles : la liste ne peut être filtrée numériquement.

### 4.2. Choix d'un actionneur validant l'exigence 1.1 « Maintenir en position »

### Q8
#### Solution

Isolons la bielle 3. Son poids est négligé ; elle ne reçoit que les actions en $A$ et $B$, sans couple suivant $\vec z$ dans le modèle plan. L'équilibre en moment autour de $(A,\vec z)$ impose que la force en $B$ ait pour droite d'action $(AB)$. L'équilibre des résultantes impose deux forces opposées. Ainsi

$$\boxed{\vec R_{5\to3}=X_{53}\vec x_3.}$$

### Q9
#### Solution

Isolons 5 et écrivons le **théorème du moment statique en $C$, projeté sur $\vec z$**. La liaison en $C$ n'intervient pas. En $B$, l'action de 3 sur 5 vaut $-X_{53}\vec x_3$. Posons

$$D=c\cos(\theta-\alpha)+b\sin(\theta-\alpha).$$

Le moment de la force en $B$ vaut $X_{53}D$ ; celui du poids vaut $-P(d\cos\theta-\tfrac c2\sin\theta)$. Hors singularité, leur somme nulle donne

$$\boxed{X_{53}=P\,\frac{d\cos\theta-\tfrac c2\sin\theta}{c\cos(\theta-\alpha)+b\sin(\theta-\alpha)}.}$$

### Q10
#### Solution

Sur $\{2,3\}$, les actions en $A$ sont internes. La glissière parfaite 1–2 ne transmet pas d'effort suivant $\vec x$. Le théorème de la résultante statique suivant $\vec x$ donne $F+X_{53}\cos\alpha=0$. Par suite,

$$\boxed{F=P\,\frac{-d\cos\theta+\tfrac c2\sin\theta}{c\cos(\theta-\alpha)+b\sin(\theta-\alpha)}\cos\alpha.}$$

Les constantes sont **$A_2=-d$ et $B_2=c/2$**. Il s'agit de l'effort algébrique de l'actionneur sur 2.

### Q11
#### Solution

Il faut relever sur la plage utilisée de la figure 7 **$F_*=\max |F|$**, puis conserver les références telles que $F_{\rm catalogue}\ge F_*$. Les plafonds sont respectivement :

| Référence | SLC 17 | SLC 24 | CLS 32 | CLS 52 | CLS 92 |
|---|---:|---:|---:|---:|---:|
| Force (N) | 3,5 | 5,5 | 7 | 10,5 | 16 |

Pour valider à la fois course et maintien, on prend l'intersection avec la sélection de Q7. Aucune valeur de $F_*$ n'est lisible dans l'extrait.

## 5. Validation des exigences de stabilité et de précision

### 5.1. Vérification de l'exigence de stabilité

L'actionneur est modélisé par une conversion électro-mécanique couplée à un système masse–ressort–amortisseur. La charge mécanique est ramenée à la coordonnée de translation de l'actionneur.

### 5.2. Détermination de la masse équivalente

### Q12
#### Solution

La symétrie par rapport au plan $(G_5,\vec x_5,\vec y_5)$ annule les produits d'inertie contenant une seule fois la coordonnée suivant $\vec z$. Ainsi **$D_5=E_5=0$**, sans condition de nullité sur $F_5$ :

$$I(G_5,5)=
\begin{pmatrix}
A_5&-F_5&0\\
-F_5&B_5&0\\
0&0&C_5
\end{pmatrix}_{(\vec x_5,\vec y_5,\vec z)}.$$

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

Si $\Delta\lambda=0$ à $\theta=0$ dans les coordonnées géométriques elles-mêmes, les deux projections de Q6 donnent $b\tan\alpha_0=c-e$ et **$K_c=1/e$**. Sinon la loi linéarisée porte sur les écarts au point de fonctionnement. L'échelle de la figure 6 manque pour l'application numérique.

### Q15
#### Solution

Le solide 2 est en translation, l'énergie de 3 est négligeable, et $\dot{\Delta\lambda}=-\dot\lambda_2$ puisque 4 est fixe. Localement $\dot\theta=-K_c\dot\lambda_2$. D'où

$$\boxed{E_c(\Sigma/1)=\frac12\left(m_2+J_CK_c^2\right)\dot\lambda_2^2.}$$

Par identification à l'énergie d'une masse en translation,

$$\boxed{M_{\rm eq}=m_2+\left[C_5+m_5\left(d^2+\frac{c^2}{4}\right)\right]K_c^2.}$$

### 5.3. Validation de l'exigence 1.2.4 du cahier des charges

### Q16
#### Solution

La figure 8 n'étant pas lisible, explicitons la topologie électrique utilisée : résistance série $R$ alimentant une capacité $C_p$ en parallèle avec le port électro-mécanique de tension $e$. Pour ce montage, le courant dans $R$ vaut $C_p\dot e+i_M$. Avec $e=F/k_i$ et $i_M=k_i\dot\lambda$, la loi des mailles donne

$$\boxed{u_m=\frac{1}{k_i}F+\frac{RC_p}{k_i}\dot F+Rk_i\dot\lambda.}$$

Les coefficients dans l'ordre $F,\dot F,\dot\lambda$ sont **$a_0=1/k_i$, $a_1=RC_p/k_i$, $a_2=Rk_i$**. Leur identification aux composants précis est conditionnée par le schéma électrique ; la suite peut s'écrire directement avec les $a_j$.

### Q17
#### Solution

À conditions initiales nulles, en notant $\Lambda$ l'image de $\lambda$,

$$(a_0+a_1p)F(p)=U_m(p)-a_2p\Lambda(p).$$

Les deux blocs électriques sont donc, **par leur fonction** :

- de la tension corrigée vers la force : $1/(a_0+a_1p)$ ;
- en retour négatif de la position vers le sommateur de tension : $a_2p$, ou $a_2$ si le retour part de la vitesse.

Les numéros des cases ne sont pas localisables sans le document-réponse.

### Q18
#### Solution

On isole la masse équivalente et on applique le **théorème de la résultante dynamique suivant l'axe du mouvement**, dans le référentiel galiléen. Les trois forces algébriques sont $F$, $-k\lambda$ et $-h\dot\lambda$. Ainsi

$$\boxed{M_{\rm eq}\ddot\lambda+h\dot\lambda+k\lambda=F.}$$

### Q19
#### Solution

Une réalisation à trois blocs, avec retour de position, est la suivante :

| Entrée → sortie | Transfert | Raccordement |
|---|---:|---|
| Force nette → $\Lambda$ | $1/(M_{\rm eq}p^2)$ | Voie directe |
| $\Lambda$ → effort de rappel à retrancher | $k$ | Retour négatif |
| $\Lambda$ → effort visqueux à retrancher | $hp$ | Retour négatif |

Si le schéma fait apparaître la vitesse, le premier bloc se décompose en $1/(M_{\rm eq}p)$ puis $1/p$, et le retour visqueux depuis la vitesse est $h$. Ces transferts déterminent les cases par leurs signaux d'entrée et de sortie, à défaut de leur numérotation sur le document-réponse.

### Q20
#### Solution

Posons $M=M_{\rm eq}$. En substituant $F(p)=(Mp^2+hp+k)\Lambda(p)$ dans l'équation électrique, on obtient le dénominateur $(a_0+a_1p)(Mp^2+hp+k)+a_2p$. Après division par $a_0k$,

$$\boxed{H(p)=\frac{\dfrac{1}{a_0k}}{1+\dfrac{a_0h+a_1k+a_2}{a_0k}p+\dfrac{a_0M+a_1h}{a_0k}p^2+\dfrac{a_1M}{a_0k}p^3}.}$$

Le gain statique est $H_0=k_i/k$ pour le modèle de Q16.

### Q21
#### Solution

Les coordonnées de la figure 9 ne sont pas lisibles. Elles se **reconstituent approximativement** avec les paramètres numériques donnés en 5.5 : $\tau=0{,}3$ ms, $\xi=0{,}08$ et $\omega_0=2\times10^4\ \mathrm{rad\,s^{-1}}$. Les pôles du facteur réel et du facteur quadratique sont alors

$$\begin{aligned}
p_1&=-1/\tau\simeq-3{,}3\times10^3\ \mathrm{s^{-1}},\\
p_{2,3}&=-\xi\omega_0\pm j\omega_0\sqrt{1-\xi^2}
\simeq(-1{,}6\pm j\,19{,}9)\times10^3\ \mathrm{s^{-1}}.
\end{aligned}$$

**Toutes les parties réelles sont strictement négatives : le modèle est asymptotiquement stable. L'exigence de stabilité 1.2.4 est vérifiée.**

### 5.4. Vérification de l'exigence 1.2.1 a du cahier des charges

### Q22
#### Solution

Le dénominateur normalisé vaut $\prod_{i=1}^3(1-p/p_i)$. Le pôle $p_1$ est réel, et $p_2,p_3$ sont conjugués. Leur regroupement donne

$$\boxed{H(p)=\frac{H_0}{(1+\tau p)\left(1+\dfrac{2\xi}{\omega_0}p+\dfrac{p^2}{\omega_0^2}\right)}.}$$

Par identification des coefficients :

$$\begin{aligned}
\tau&=-1/p_1,\\
\omega_0&=\sqrt{p_2p_3}=|p_2|,\\
\xi&=-\frac{p_2+p_3}{2\sqrt{p_2p_3}}.
\end{aligned}$$

### Q23
#### Solution

Il n'y a pas de zéro permettant une compensation. Les temps de décroissance du mode réel et de la paire complexe sont respectivement $0{,}30$ ms et $1/(\xi\omega_0)\simeq0{,}63$ ms. Ils ne sont pas nettement séparés. De plus, à $\omega_0$, le module du facteur du premier ordre est $1/\sqrt{1+(\tau\omega_0)^2}=1/\sqrt{37}$, loin de 1. **Pas de réduction d'ordre justifiée pour décrire à la fois le transitoire et la résonance.** Une approximation de basse fréquence ne vaudrait que sur une bande restreinte.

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

On utilise désormais $H_0=0{,}3\ \mu\mathrm m\,\mathrm V^{-1}$. Les cassures sont $\omega_1=1/\tau\simeq3{,}3\times10^3\ \mathrm{rad\,s^{-1}}$ et $\omega_0=2{,}0\times10^4\ \mathrm{rad\,s^{-1}}$. Avec $1\ \mu\mathrm m\,\mathrm V^{-1}$ comme référence, le niveau initial est $G_0=20\log_{10}(0{,}3)\simeq-10{,}5$ dB.

| Intervalle | Gain asymptotique (dB) | Pente (dB/décade) | Phase, asymptotes en paliers |
|---|---|---:|---:|
| $\omega<\omega_1$ | $G_0$ | 0 | $0^\circ$ |
| $\omega_1<\omega<\omega_0$ | $G_0-20\log_{10}(\omega/\omega_1)$ | $-20$ | $-90^\circ$ |
| $\omega>\omega_0$ | $G_0-20\log_{10}(\omega_0/\omega_1)-60\log_{10}(\omega/\omega_0)$ | $-60$ | $-270^\circ$ |

À la deuxième cassure, le **gain asymptotique** vaut environ $-26$ dB, et non le gain réel à la résonance. Pour un tracé de phase par rampes conventionnelles, additionner la transition de $-90^\circ$ de $0{,}1\omega_1$ à $10\omega_1$ et celle de $-180^\circ$ de $0{,}1\omega_0$ à $10\omega_0$.

### Q27
#### Solution

Avec $r=\omega/\omega_0$, le module est

$$|H(j\omega)|=\frac{H_0}{\sqrt{1+(\tau\omega)^2}\sqrt{(1-r^2)^2+4\xi^2r^2}}.$$

Dans la plage étudiée, son maximum se trouve tout près de $\omega_0$ (minimisation du dénominateur : $r\simeq0{,}987$). On obtient **$\omega_R\simeq2{,}0\times10^4\ \mathrm{rad\,s^{-1}}$**, avec un gain d'environ $-10$ dB, soit $0{,}31\ \mu\mathrm m\,\mathrm V^{-1}$. Pour une excitation harmonique d'amplitude $U_0$,

$$\boxed{\widehat\lambda_R=U_0|H(j\omega_R)|\simeq3{,}1\ \mu\mathrm m.}$$

C'est l'amplitude au sens du diagramme de Bode. Pour une tension non sinusoïdale, le gain à $\omega_R$ s'applique à la composante de Fourier à $\omega_R$, pas à toute la forme d'onde.

### Q28
#### Solution

À $10^4\ \mathrm{rad\,s^{-1}}$, on a $r=0{,}5$ et $\tau\omega=3$, d'où $|H|\simeq0{,}126\ \mu\mathrm m\,\mathrm V^{-1}$, soit environ $-18$ dB. À même amplitude harmonique de commande, le facteur multiplicatif est

$$\boxed{\frac{\widehat\lambda_R}{\widehat\lambda_{10^4}}\simeq10^{8/20}\simeq2{,}5.}$$

### Q29
#### Solution

**Piloter à la résonance maximise la sensibilité dans la plage étudiée**, à une fréquence $f_R=\omega_R/(2\pi)\simeq3{,}1$ kHz. La pulsation est supérieure à $10^4\ \mathrm{rad\,s^{-1}}$ et le gain en amplitude est d'un facteur voisin de 2,5 par rapport au bas de la plage. Ces résultats justifient le choix annoncé pour le mode d'approche. Le libellé chiffré de 1.2.2 d n'étant pas lisible, on ne peut pas attester une marge par rapport à un seuil contractuel absent.

## 6. Synthèse : validation des performances en précision et en rapidité

### Première phase : mode d'approche « stick-slip »

### Q30
#### Solution

**Stick :** pendant l'avance lente, le coulisseau adhère à l'actionneur et est entraîné ; c'est la partie d'avance commune du cycle. **Slip :** lors du retour rapide, l'accélération nécessaire à l'entraînement devient trop forte ; il y a glissement relatif et le coulisseau ne reproduit pas le retour complet. Ces deux plages sont à reporter sur chaque période ; leurs bornes temporelles ne sont pas lisibles.

### Q31
#### Solution

On prend deux points de la courbe de position au même endroit du cycle, séparés de $n$ périodes en régime établi. La vitesse angulaire d'approche est

$$\boxed{\overline{\dot\theta}=\frac{\theta(t+nT)-\theta(t)}{nT}.}$$

Pour le pilotage à la résonance, $T\simeq0{,}32$ ms. Il faut comparer la valeur absolue de cette pente, en degrés par seconde, à la vitesse exigée, et non utiliser le pic de vitesse d'une phase isolée. L'incrément angulaire de la figure 13 et le seuil de 1.2.2 a manquent.

### Seconde phase : mode « scan »

### Q32
#### Solution

Le plateau se déduit de $\theta_{\rm fin}-\theta(0)=K_c\,\delta(\Delta\lambda)_{\rm fin}$, où $\delta(\Delta\lambda)$ désigne ici la **variation** de la différence des positions. Pour un seul coulisseau commandé,

$$\boxed{|\theta_{\rm fin}-\theta(0)|=|K_c|H_0U_0.}$$

La variation de longueur vaut $2{,}5\ \mu\mathrm m$ avec les données de Q25 ou $3\ \mu\mathrm m$ avec le gain arrondi de 5.5. L'angle en degrés nécessite la valeur de $K_c$ et la conversion des radians en degrés.

Tracer le plateau et ses deux parallèles à $\pm5\,\%$ de l'amplitude de l'échelon de sortie. **Le temps de réponse est la date de la dernière entrée dans cette bande**, comptée depuis l'échelon. À défaut de lecture de la figure 14, le modèle de 5.5 suivi du gain constant $K_c$ donne **$t_{5\%}\simeq1{,}1$ ms** : pour $s=t/(1\ \mathrm{ms})$, son écart au plateau, normalisé par la variation finale, est approximativement

$$\varepsilon(s)=0{,}999e^{-3{,}333s}
+e^{-1{,}6s}\big[0{,}0011\cos(19{,}94s)+0{,}167\sin(19{,}94s)\big].$$

Le dernier passage par $+0{,}05$ se situe entre $1{,}06$ et $1{,}07$ ms. C'est une estimation avec les paramètres arrondis, pas une lecture du chronogramme.

### Q33
#### Solution

Les deux tests sont **$|\theta_{\rm fin}-\theta(0)|\leq\theta_{\rm pas,max}$** pour la finesse angulaire et **$t_{5\%}\leq t_{\rm max}$** pour la rapidité. Il faut utiliser les seuils des exigences 1.2.1 b et 1.2.1 c dans les mêmes unités que les résultats de Q32. La validation est annoncée en fin de sujet ; les valeurs de l'annexe 1 et le plateau gradué de la figure 14 manquent pour la vérifier indépendamment.

## Bilan

La fermeture géométrique relie l'angle au déplacement différentiel ; son gain local intervient au carré dans la masse équivalente. La statique fournit l'effort signé, dont le maximum en valeur absolue dimensionne l'actionneur. Le modèle dynamique est un troisième ordre stable : il prévoit un pas statique de **$2{,}5\ \mu\mathrm m$** en « scan » et une sensibilité harmonique multipliée par **environ 2,5** près de la résonance en approche. La sélection finale au catalogue et plusieurs comparaisons sur les simulations nécessitent les figures et seuils non restitués.
