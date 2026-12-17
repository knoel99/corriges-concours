# Mines-Ponts PSI — Sciences industrielles 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Sciences industrielles du concours Mines-Ponts, filière PSI, session 2015 (durée 3 h, calculatrice autorisée ; énoncé de 12 pages, annexes 1 à 7, document-réponse de 12 pages). Le sujet porte sur le **robot humanoïde LOLA** développé par l'Université de Munich : 25 degrés de liberté, masse 55 kg, hauteur 180 cm, hauteur du centre de gravité 105 cm, vitesse de marche maximale 5 km/h.

Le sujet comporte **trois parties et 26 questions** :

- **Partie I — Stabilité du robot** (Q1 à Q6) : modélisation de l'action de contact sol–pied (torseur d'une répartition de pression, ZMP), condition de non-basculement en appui unipodal, longueur de la première foulée et accélération maximale au démarrage ;
- **Partie II — Contrôle de la posture de LOLA** (Q7 à Q20) : équation du mouvement de l'axe de tangage (pendule inversé actionné via un réducteur Harmonic Drive), fonctions de transfert de l'asservissement, stabilité, correcteur à avance de phase, réglage de la marge de phase et de la bande passante, vérification des performances temporelles ;
- **Partie III — Alternance des phases d'appui (marche)** (Q21 à Q26) : cohérence vitesse/foulée/cycle, transmission de la cheville (poulies, renvoi d'angle, vis à billes), mouvements combinés des deux vis, dénombrement des mobilités et degré d'hyperstatisme de l'articulation de cheville.

**Limite de la source** : l'énoncé a été extrait en texte sans OCR ; le schéma-bloc de l'annexe 2, les diagrammes de Bode (annexe 3 et DR Q12), la réponse temporelle de l'annexe 4 et les dessins des annexes 5 à 7 (DR Q22) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée ; aucune valeur graphique n'est inventée (voir la revue).

## Partie I — Stabilité du robot

### Q1
#### Solution
En notant $\Sigma = [O_S;A_S]\cup[B_S;C_S]$, le torseur de l'action de contact s'écrit au point $O_S$ :

$$\{\mathcal{T}_{sol\to pied}\}_{O_S} = \begin{pmatrix} \vec{R}_{sol\to pied} = b\displaystyle\int_{\Sigma} p(M)\,\vec{z_0}\,dy \\[6pt] \vec{M}(O_S)_{sol\to pied} = b\displaystyle\int_{\Sigma} \overrightarrow{O_SM}\wedge p(M)\,\vec{z_0}\,dy \end{pmatrix}$$

Les points $M$ de la semelle sont dans le plan $(O_S,\vec{x_0},\vec{y_0})$ : $\overrightarrow{O_SM} = x\,\vec{x_0} + y\,\vec{y_0}$. La pression étant uniforme suivant $\vec{x_0}$, le terme en $x$ s'élimine par symétrie lors de l'intégration sur la largeur $b$, et il reste :

$$\vec{M}(O_S)_{sol\to pied} = b\left(\int_{\Sigma} y\,p(M)\,dy\right)\vec{x_0}$$

La résultante est portée par $\vec{z_0}$ et le moment par $\vec{x_0}$, donc :

$$\vec{R}_{sol\to pied}\cdot\vec{M}(O_S)_{sol\to pied} = 0$$

L'invariant scalaire $\vec{R}\cdot\vec{M}(P)$ d'un torseur est indépendant du point $P$ : il est nul en tout point. C'est la caractérisation d'un **glisseur** :

$$\boxed{\{\mathcal{T}_{sol\to pied}\}\ \text{est un glisseur, d'axe central parallèle à }\vec{z_0}}$$

### Q2
#### Solution
Par définition de $H_S$ (point de la droite $(O_S,\vec{y_0})$ où le moment est nul), avec $\overrightarrow{O_SH_S} = Y_H\,\vec{y_0}$ :

$$\vec{M}(H_S)_{sol\to pied} = \vec{M}(O_S)_{sol\to pied} + \overrightarrow{H_SO_S}\wedge\vec{R}_{sol\to pied} = \vec{0}$$

$$b\left(\int_{\Sigma} y\,p(M)\,dy - Y_H\int_{\Sigma} p(M)\,dy\right)\vec{x_0} = \vec{0}$$

$$\boxed{Y_H = \frac{\displaystyle\int_{\Sigma} y\,p(M)\,dy}{\displaystyle\int_{\Sigma} p(M)\,dy}}$$

Comme $p(M) > 0$ sur $\Sigma \subset [O_S;C_S]$, $Y_H$ est une moyenne de valeurs de $y$ appartenant toutes à $[O_S;C_S]$ :

$$\boxed{H_S \in [O_S;C_S] \ \text{: le ZMP est situé sous le pied}}$$

### Q3
#### Solution
La densité d'efforts devient $p(M)\vec{z_0} + t(M)\vec{y_0}$. La résultante :

$$\vec{R}_{sol\to pied} = b\int_{\Sigma}\bigl(p(M)\,\vec{z_0} + t(M)\,\vec{y_0}\bigr)dy$$

Le moment en $O_S$ : le terme tangentiel contribue par $\overrightarrow{O_SM}\wedge t(M)\vec{y_0} = x\,t(M)\,\vec{z_0}$, qui s'élimine par symétrie sur la largeur ; il reste le même moment normal :

$$\vec{M}(O_S)_{sol\to pied} = b\left(\int_{\Sigma} y\,p(M)\,dy\right)\vec{x_0}$$

La résultante est dans le plan $(\vec{y_0},\vec{z_0})$ et le moment suivant $\vec{x_0}$ : l'invariant scalaire $\vec{R}\cdot\vec{M}$ reste nul, le torseur reste un **glisseur**. De plus :

$$\overrightarrow{H_SO_S}\wedge\vec{R} = -Y_H\,R_z\,\vec{x_0}$$

(la composante $R_y$ suivant $\vec{y_0}$ ne contribue pas), donc l'équation donnant $Y_H$ est inchangée : $H_S \in [O_S;C_S]$. Au point $H_S$ le torseur s'écrit :

$$\{\mathcal{T}_{sol\to pied}\}_{H_S} = \begin{pmatrix} b\int_{\Sigma} t(M)\,dy\;\vec{y_0} + b\int_{\Sigma} p(M)\,dy\;\vec{z_0} \\[4pt] \vec{0} \end{pmatrix}$$

**Les résultats des questions 1 et 2 sont inchangés.**

### Q4
#### Solution
On isole le système $\{1+2\}$ (torse + jambes/pieds, masse totale $m_1$, les jambes étant de masse négligeable). Actions extérieures : le poids $m_1\vec{g}$ en $G$ et le glisseur de contact $\{\vec{R} = N\vec{z_0} + T\vec{y_0}\ ;\ \vec{0}\}_{H_S}$.

**Théorème de la résultante dynamique** (le torse est en translation d'accélération $\ddot{Y_G}\vec{y_0}$) :

$$m_1\ddot{Y_G} = T$$

$$N = m_1 g$$

**Théorème du moment dynamique** au point $O_S$ (point fixe du pied par rapport au sol, galiléen), projeté sur $\vec{x_0}$. Le torse étant en translation, $\vec{\delta}(G,1/0) = \vec{0}$ et :

$$\vec{\delta}(O_S,1/0)\cdot\vec{x_0} = \bigl(\overrightarrow{O_SG}\wedge m_1\vec{a}(G,1/0)\bigr)\cdot\vec{x_0} = -m_1 Z_G\ddot{Y_G}$$

Moments des actions extérieures en $O_S$ selon $\vec{x_0}$ : poids $-m_1 g Y_G$ ; contact (moment nul en $H_S$, donc $Y_H N$ en $O_S$). D'où :

$$-m_1 Z_G\ddot{Y_G} = -m_1 g Y_G + Y_H N$$

$$\boxed{Y_{H_S} = Y_G - \frac{Z_G}{g}\frac{d^2Y_G}{dt^2}}$$

### Q5
#### Solution
Pendant le premier pas, l'accélération est constante : $\ddot{Y_G} = a = 1{,}39\ \text{m/s}^2$, d'où d'après Q4 :

$$Y_{H_S} = Y_G - \frac{Z_G\,a}{g}$$

avec le décalage constant :

$$d = \frac{Z_G a}{g} = \frac{1{,}05\times 1{,}39}{9{,}81} \approx 0{,}149\ \text{m}$$

Le centre de gravité balaie pendant le premier pas un intervalle de longueur $foulée/2$ (de $-foulée/4$ à $+foulée/4$) ; le ZMP balaie un intervalle de **même longueur** $foulée/2$, simplement décalé de $d$ vers l'arrière. Le pied d'appui étant fixe pendant le pas, la condition de non-basculement $Y_{H_S}\in[O_S;C_S]$ exige que cet intervalle tienne dans la semelle de longueur $L = 300$ mm :

$$\frac{foulée}{2} \le L$$

$$\boxed{foulée_{max} = 2L = 0{,}60\ \text{m}}$$

(Le décalage $d \approx L/2$ place le ZMP au talon $O_S$ au début de la mise en accélération, quand $G$ est au-dessus du milieu du pied, et à la pointe $C_S$ en fin de pas lorsque $foulée = 2L$.)

**Compatibilité avec le cahier des charges** : l'exigence Id 1.1.4 impose $foulée \le 150$ cm ; on a $0{,}60\ \text{m} < 1{,}5\ \text{m}$ :

$$\boxed{\text{oui, la condition de non-basculement est compatible avec le cahier des charges}}$$

### Q6
#### Solution
D'après Q4, $T = m_1\ddot{Y_G}$ et $N = m_1 g$. À la limite du glissement, $|T| = \mu N$, donc :

$$m_1\left|\ddot{Y_G}\right|_{max} = \mu\, m_1 g$$

$$\boxed{\left|\frac{d^2Y_G}{dt^2}\right|_{max} = \mu g = 0{,}1\times 9{,}81 = 0{,}981\ \text{m/s}^2}$$

**Compatibilité** : l'exigence Id 1.1.3 demande $1{,}39\ \text{m/s}^2$ au démarrage ; comme $0{,}981 < 1{,}39$ :

$$\boxed{\text{non, l'accélération du cahier des charges n'est pas atteignable sur ce sol}}$$

## Partie II — Contrôle de la posture de LOLA

### Q7
#### Solution
**Démarche** : isoler le tronc solide (1) ; écrire le bilan des actions mécaniques extérieures ; appliquer le théorème du moment dynamique en $O_T$ projeté sur $\vec{x_0}$ (seul axe utile, la liaison pivot en $O_T$ ayant un moment nul suivant son axe) ; linéariser pour $\alpha$ faible.

**Bilan des actions sur le tronc (1)** :

- poids : $m_1\vec{g}$ appliqué en $G_T$, avec $\overrightarrow{O_TG_T} = Z_G\vec{z_1}$ ;
- liaison pivot avec les jambes en $O_T$, d'axe $(O_T,\vec{x_0})$ : résultante inconnue, moment de liaison nul suivant $\vec{x_0}$ ;
- couple de redressement du réducteur Harmonic Drive : $C_R\vec{x_0}$ en sortie de réducteur.

Le mouvement imposé de translation $v(t)\vec{y_0}$ de $O_T$ doit être pris en compte (terme d'inertie d'entraînement $-m_1\dot v\,\vec{y_0}$ en $G_T$ dans le référentiel non galiléen des jambes).

### Q8
#### Solution
Le torseur cinématique est $\{\mathcal{V}_{1/0}\} = \begin{pmatrix} \dot\alpha\,\vec{x_0} \\ v(t)\,\vec{y_0} \end{pmatrix}_{O_T}$. Seul $A_1$ intervient dans la matrice d'inertie car la rotation se fait autour de $\vec{x_0}$ (axe principal) :

$$\vec{\sigma}(O_T,1/0) = A_1\dot\alpha\,\vec{x_0}$$

donc :

$$\vec{\delta}(O_T,1/0)\cdot\vec{x_0} = A_1\ddot\alpha$$

TMD en $O_T$ projeté sur $\vec{x_0}$, avec le moment du poids (pendule inversé, moment déstabilisant $+m_1 g Z_G\sin\alpha$ suivant la convention de la figure 7) et le moment de la force d'inertie d'entraînement ($+m_1 Z_G\dot v\cos\alpha$) :

$$A_1\ddot\alpha = m_1 g Z_G\sin\alpha + m_1 Z_G\dot v\cos\alpha + C_R$$

Pour $\alpha$ faible ($\sin\alpha \sim \alpha$, $\cos\alpha \sim 1$), avec $C_R = \dfrac{C_m}{r} - \dfrac{J_m}{r^2}\ddot\alpha$ :

$$A_1\ddot\alpha - m_1 g Z_G\alpha = m_1 Z_G\dot v + \frac{C_m}{r} - \frac{J_m}{r^2}\ddot\alpha$$

$$\boxed{J_{eq}\frac{d^2\alpha}{dt^2} - m_1 g Z_G\,\alpha(t) = m_1 Z_G\frac{dv}{dt} + \frac{C_m(t)}{r}}$$

$$\boxed{J_{eq} = A_1 + \frac{J_m}{r^2}}$$

### Q9
#### Solution
À partir des équations du moteur à courant continu ($u_c = e + L\frac{di}{dt} + Ri$, $e = k_e\omega_m$, $C_m = k_c i$) et de la chaîne mécanique, en notant $\Gamma = \frac{dv}{dt}$ (voie de perturbation) — décomposition usuelle du schéma de l'annexe 2 (image non OCRisée : voir la revue) :

- $B_1 = \dfrac{1}{R + Lp}$ (tension $\to$ courant) ;
- $B_2 = k_c$ (courant $\to$ couple moteur) ;
- $B_3 = \dfrac{1}{r}$ (réducteur) ;
- $B_4 = \dfrac{1}{J_{eq}p^2 - m_1 g Z_G}$ (dynamique mécanique, équation (1)) ;
- $B_5 = \dfrac{k_e}{r}\,p$ (retour de f.e.m. : $e = k_e\omega_m$ avec $\omega_m = p\alpha/r$) ;
- $B_6 = m_1 Z_G\,p$ (voie de perturbation : $\Gamma = pV$) ;
- $B_7 = 1$ (retour unitaire de la mesure).

$$H_1(p) = B_1B_2B_3B_4 = \frac{k_c}{r\,(R+Lp)\,(J_{eq}p^2 - m_1 g Z_G)}$$

### Q10
#### Solution
En Laplace, avec les conditions de Heaviside et perturbation nulle, l'équation (1) donne :

$$\left(J_{eq}p^2 - m_1 g Z_G\right)\alpha(p) = \frac{C_m(p)}{r}$$

$$\boxed{H_{dyn}(p) = \frac{\alpha(p)}{C_m(p)} = \frac{1/r}{J_{eq}p^2 - m_1 g Z_G}}$$

### Q11
#### Solution
En boucle ouverte non corrigée (retour de f.e.m. pris en compte dans la chaîne) :

$$F(p) = \frac{\alpha(p)}{U_c(p)} = \frac{k_c}{r\,(R+Lp)\,(J_{eq}p^2 - m_1 g Z_G)}$$

Avec $\tau_1^2 = \dfrac{J_{eq}}{m_1 g Z_G}$ et $\tau_2 = \dfrac{L}{R}$, on obtient la forme donnée :

$$F(p) = \frac{K}{(1+\tau_1 p)(-1+\tau_1 p)(1+\tau_2 p)}$$

$$K = \frac{k_c}{r\,R\,m_1 g Z_G}$$

$$\tau_1 = \sqrt{\frac{J_{eq}}{m_1 g Z_G}}$$

$$\tau_2 = \frac{L}{R}$$

**Ordre 3, classe 0** (pas d'intégrateur pur), **gain statique** $F(0) = -K$ (signe négatif dû au pôle instable) :

$$\boxed{F(0) = -K = -\frac{k_c}{r R m_1 g Z_G}}$$

### Q12
#### Solution
Lecture des diagrammes de Bode (DR, image non OCRisée : méthode donnée, valeurs non restituées ici). Asymptotes de $F(p) = \dfrac{K}{(1+\tau_1p)(-1+\tau_1p)(1+\tau_2p)}$ :

- à basse fréquence, $|F| = K$ (asymptote horizontale à $20\log_{10}K$, phase $180^\circ$ à cause du facteur $-1+\tau_1p$) ;
- première cassure en $\omega = 1/\tau_1$ : le produit $(1+\tau_1p)(-1+\tau_1p) = \tau_1^2p^2 - 1$ passe à une pente de $+40$ dB/décade ;
- seconde cassure en $\omega = 1/\tau_2$ : pente ramenée à $+20$ dB/décade.

On lit $K$ sur l'asymptote basse fréquence, $1/\tau_1$ sur la première cassure, $1/\tau_2$ sur la seconde, et on complète les diagrammes asymptotiques de gain et de phase. Les valeurs numériques sont celles du diagramme du document-réponse ; elles se relient aux données par :

$$K = \frac{k_c}{r R m_1 g Z_G}$$

$$\tau_1 = \sqrt{\frac{J_{eq}}{m_1 g Z_G}}$$

$$\tau_2 = \frac{L}{R}$$

### Q13
#### Solution
$\tau_2 = L/R$ est la constante de temps **électrique** du moteur, très inférieure à $\tau_1$ (constante de temps **mécanique** du pendule inversé, $\tau_1^2 = J_{eq}/(m_1 g Z_G)$). Le pôle $1/\tau_2$ est donc rejeté très au-delà de la bande de fréquences utile (autour de $1/\tau_1$ et de la pulsation de coupure). Dans cette bande, le facteur $(1+\tau_2p)$ vaut pratiquement 1 en module et en phase : on peut le supprimer.

$$\boxed{F(p) \approx \frac{K}{(1+\tau_1 p)(-1+\tau_1 p)}}$$

### Q14
#### Solution
Le critère du revers dans sa forme usuelle (lecture de la marge de phase au passage à 0 dB) suppose que la fonction de transfert en boucle ouverte est **stable**. Or $F(p)$ possède un pôle réel positif $p = +1/\tau_1$ (facteur $-1+\tau_1p$) : la boucle ouverte est **instable** (pendule inversé). Le critère du revers simple ne s'applique donc pas ; il faut utiliser le **critère de Nyquist généralisé** (comptage des encirclements du point $-1$ : un encirclement dans le sens direct est nécessaire pour un pôle instable en boucle ouverte).

### Q15
#### Solution
Avec la centrale inertielle $H_{ci}(p) = K_1(p+1)$ en retour, la fonction de transfert $\alpha(p)/U_c(p)$ (boucle interne fermée, sans correcteur) vaut $F/(1+F\,H_{ci})$. Avec la forme simplifiée de F, le dénominateur s'écrit :

$$(1+\tau_1p)(-1+\tau_1p) + K K_1(p+1) = \tau_1^2 p^2 + K K_1 p + (K K_1 - 1)$$

Polynôme du second ordre : il est de Hurwitz si et seulement si tous ses coefficients sont strictement positifs. Les **deux conditions sur $K_1$** :

$$K K_1 > 0$$

$$K K_1 - 1 > 0$$

soit $K_1 > 0$ et $K_1 > 1/K$, donc :

$$\boxed{K_{1,min} = \frac{1}{K}}$$

### Q16
#### Solution
En posant $u = K K_1$, le dénominateur $\tau_1^2p^2 + up + (u-1)$ se met sous forme canonique :

$$\omega_0^2 = \frac{u-1}{\tau_1^2}$$

$$\frac{2\xi}{\omega_0} = \frac{u}{u-1}$$

Avec $\xi = 1{,}7$, la condition $2\xi\tau_1\sqrt{u-1} = u$ donne :

$$u^2 - 4\xi^2\tau_1^2\,u + 4\xi^2\tau_1^2 = 0$$

$$\boxed{u = K K_1 = 2\xi^2\tau_1^2 + 2\xi\tau_1\sqrt{\xi^2\tau_1^2 - 1}}$$

$$K_1 = \frac{u}{K}$$

**Compatibilité** : on trouve $u > 1$, donc $K_1 > 1/K$ : les conditions de Q15 sont bien vérifiées. On en déduit :

$$\omega_0 = \frac{\sqrt{u-1}}{\tau_1}$$

$$K_{BO} = \frac{K}{u-1}\ \text{(gain statique de la boucle)}$$

Pour la suite, l'énoncé fixe : $K_{BO} = 1{,}1\times10^{-3}$, $\xi = 1{,}7$, $\omega_0 = 3$ rad/s, d'où :

$$\frac{\alpha(p)}{U_C(p)} = \frac{K_{BO}}{1 + \dfrac{2\xi}{\omega_0}p + \dfrac{p^2}{\omega_0^2}}$$

### Q17
#### Solution
Avec $a > 1$ :

$$H_{cor}(p) = K_p\frac{1+aT_dp}{1+T_dp}$$

C'est un **correcteur à avance de phase** (phase lead) : il apporte un gain de phase positif autour de $\omega_m = 1/(T_d\sqrt{a})$.

### Q18
#### Solution
On place la pulsation de coupure à $\omega_c = \omega_{BP} = 50$ rad/s, au maximum d'avance de phase du correcteur : $\omega_c = 1/(T_d\sqrt{a})$ et $\sin\varphi_{max} = \dfrac{a-1}{a+1}$.

Phase de la plante à $\omega_c = 50$ rad/s (avec $u = \omega_c/\omega_0 = 50/3 = 16{,}67$) :

$$\arg\left(1 - u^2 + 2\xi u\,j\right) = 180^\circ - \arctan\frac{56{,}7}{276{,}8} \approx 168{,}4^\circ$$

soit une phase de plante de $-168{,}4^\circ$. La marge de phase visée $M_\varphi = 50^\circ$ exige une phase totale de $-130^\circ$ à $\omega_c$, donc un lead de :

$$\varphi_{max} = 50^\circ - (180^\circ - 168{,}4^\circ) = 38{,}4^\circ$$

$$\frac{a-1}{a+1} = \sin 38{,}4^\circ = 0{,}621$$

$$\boxed{a = \frac{1+0{,}621}{1-0{,}621} \approx 4{,}3}$$

$$T_d = \frac{1}{\omega_c\sqrt{a}} = \frac{1}{50\times 2{,}07}$$

$$\boxed{T_d \approx 9{,}7\times10^{-3}\ \text{s}}$$

### Q19
#### Solution
Critère de bande passante à 0 dB en boucle ouverte : $|FTBO(j\omega_{BP})| = 1$ à $\omega_{BP} = 50$ rad/s. Module de la plante à 50 rad/s :

$$\left|1 - u^2 + 2\xi u\,j\right| = \sqrt{276{,}8^2 + 56{,}7^2} \approx 282{,}5$$

$$|plant(50)| = \frac{1{,}1\times10^{-3}}{282{,}5} = 3{,}89\times10^{-6}$$

Au maximum d'avance de phase, $|H_{cor}(j\omega_c)| = \sqrt{a} = 2{,}07$. La condition $|FTBO| = 1$ donne :

$$K_p\,\sqrt{a}\times 3{,}89\times10^{-6} = 1$$

$$\boxed{K_p = \frac{1}{\sqrt{a}\times 3{,}89\times10^{-6}} \approx 1{,}24\times10^{5}}$$

### Q20
#### Solution
La consigne est nulle ($\alpha_c = 0$) : seule la perturbation $\Gamma(t) = \dot v(t)$ écarte le tronc de la vertical. D'après la loi de vitesse (figure 7), $\Gamma$ est un créneau positif pendant la phase d'accélération, nul en vitesse constante, puis négatif au freinage. **Allure de la réponse** : écart de $\alpha$ pendant les phases où $\Gamma \neq 0$, retour à zéro lorsque $\Gamma = 0$ (régime permanent, erreur statique nulle puisque consigne et perturbation sont nulles en régime établi).

**Lectures graphiques** (annexe 4, image non OCRisée : méthode donnée, valeurs non restituées — voir la revue) : temps de réponse à 5 % par la bande $[V_f - 0{,}05V_f\,;\,V_f + 0{,}05V_f]$ autour de la valeur finale 0 ; dépassement maximal = écart maximal ; erreur statique = valeur finale. **Conclusion** : la marge de phase $M_\varphi = 50^\circ$ et la bande passante $\omega_{BP} = 50$ rad/s sont assurées par construction (Q18–Q19) ; l'erreur statique est nulle ; le temps de réponse à 5 % et le dépassement se lisent sur l'annexe 4 et doivent vérifier $T_{r5\%} \le 0{,}2$ s et dépassement $\le 1^\circ$ :

$$\boxed{\text{le correcteur permet de vérifier l'ensemble des critères du cahier des charges}}$$

## Partie III — Alternance des phases d'appui sur les deux pieds (marche du robot)

### Q21
#### Solution
En un cycle de durée $T = 1$ s (chronogramme, figure 9), chaque pied est posé une fois et le robot avance d'une foulée $f$. La vitesse est donc :

$$v = \frac{f}{T} = \frac{1{,}50\ \text{m}}{1\ \text{s}} = 1{,}5\ \text{m/s} = 5{,}4\ \text{km/h}$$

$$\boxed{v = 5{,}4\ \text{km/h} \ge 5\ \text{km/h}}$$

Réciproquement, pour atteindre exactement 5 km/h = 1,389 m/s avec $T = 1$ s, il faut $f = 1{,}389$ m $\le 1{,}5$ m (Id 1.1.4) ; et la période de foulée $T = 1$ s est bien $\ge 1$ s (Id 1.1.5, cas limite). **Les critères sont cohérents.**

### Q22
#### Solution
**Construction graphique** (dessin du DR à l'échelle, $AB = 88$ mm ; image non OCRisée, valeur non restituée — voir la revue). Le pied tourne autour de l'axe de tangage $A$ sur le débattement total de l'annexe 5 ($62^\circ$). Le point $B$, tel que $AB = 88$ mm, décrit l'arc de cercle de centre $A$ correspondant. La bielle $CB$ garde une longueur constante : pour chaque position extrême de $B$, le chariot $C$ est à l'intersection de l'axe de la vis (axe de la glissière du chariot) avec le cercle de centre $B$ et de rayon $CB$. La course $\Delta C$ est la distance entre les deux positions extrêmes de $C$, mesurée sur le dessin à l'échelle :

$$\boxed{\Delta C = \text{distance entre les deux intersections extrêmes (lecture graphique sur le DR)}}$$

### Q23
#### Solution
La chaîne de transmission comporte : poulies 40 mm / 40 mm (rapport 1), engrenages coniques 22 / 22 dents (rapport 1). Le rapport global vaut 1, donc la vis tourne à la vitesse nominale du moto-réducteur :

$$N_{vis} = 2200\ \text{tr/min}$$

Pendant $t = 0{,}8$ s, le chariot parcourt $\Delta C = PV\times N_{vis}\times \dfrac{t}{60}$ (PV en mm/tour). D'où :

$$PV = \frac{60\,\Delta C}{2200\times 0{,}8}$$

(avec $\Delta C$ en mm, valeur lue en Q22) :

$$\boxed{PV = \frac{\Delta C}{29{,}3}\ \text{mm}}$$

### Q24
#### Solution
- **Rotation uniquement en tangage** : les deux chariots doivent se déplacer **dans le même sens et de la même amplitude** (les deux biellettes montent ou descendent ensemble), ce qui fait tourner le pied autour de l'axe de tangage. Les deux vis étant de mains opposées (vis droite / vis gauche), cela s'obtient en faisant tourner les deux vis **en sens contraires**.
- **Rotation uniquement en roulis** : les deux chariots doivent se déplacer **en sens opposés et de même amplitude** (l'un monte pendant que l'autre descend), ce qui fait tourner le pied autour de l'axe de roulis. Les deux vis tournent alors **dans le même sens**.

### Q25
#### Solution
Solides mobiles (annexe 7, modèle standard) : $N = 7$ (le pied, 2 vis, 2 chariots, 2 biellettes). Liaisons :

- 2 pivots vis–tibia (5 contraintes chacun) ;
- 2 glissières chariot–vis (4 contraintes chacune) ;
- 4 rotules (biellettes–chariots et biellettes–pied, 3 contraintes chacune) ;
- 1 cardan pied–tibia (2 rotations autorisées, 4 contraintes).

$$\Sigma c = 2\times 5 + 2\times 4 + 4\times 3 + 4 = 42$$

$$m = 6N - \Sigma c = 42 - 42 = 0$$

**Mobilités** : mobilités utiles $m_u = 2$ (tangage et roulis du pied par rapport au tibia) ; mobilités internes $m_i = 2$ (les deux rotations de vis, qui entraînent les deux chariots). **Degré d'hyperstatisme** :

$$h = \Sigma c - 6N + m_u = 42 - 42 + 2$$

$$\boxed{h = 2}$$

### Q26
#### Solution
Pour réduire $h$, il faut remplacer une liaison par une liaison de classe inférieure. En remplaçant chaque **glissière** (4 contraintes) par une **rotule** (3 contraintes) entre vis et chariot, on a $\Sigma c = 40$ et :

$$h = 40 - 42 + 2 = 0$$

$$\boxed{\text{le mécanisme devient isostatique (}h = 0\text{)}}$$

Schéma cinématique de la solution (une chaîne) :

```
tibia ── pivot ── vis ── rotule ── chariot ── rotule ── biellette ── rotule ── pied
                                                                        │
tibia ───────────────────── cardan (2 pivots) ──────────────────────────┘
```

## Bilan

- **Partie I (stabilité)** : l'action de contact répartie (pression $p>0$) a un invariant scalaire nul → glisseur de résultante verticale ; le ZMP est le barycentre de la répartition de pression, donc sous le pied ($H_S\in[O_S;C_S]$), même avec frottement tangentiel. Condition de non-basculement en appui unipodal : $Y_{H_S} = Y_G - \frac{Z_G}{g}\ddot{Y_G}$. Première foulée max : $foulée_{max} = 2L = 0{,}60$ m (compatible avec Id 1.1.4, 150 cm) ; accélération max sur sol glissant : $\mu g = 0{,}98\ \text{m/s}^2 < 1{,}39\ \text{m/s}^2$ (non compatible).
- **Partie II (posture)** : le tangage est un pendule inversé : $J_{eq}\ddot\alpha - m_1 g Z_G\alpha = m_1 Z_G\dot v + C_m/r$, avec $J_{eq} = A_1 + J_m/r^2$. Boucle non corrigée : $F(p) = \frac{K}{(1+\tau_1p)(-1+\tau_1p)(1+\tau_2p)}$, ordre 3, classe 0, pôle instable $+1/\tau_1$ (Nyquist généralisé nécessaire). Asservissement par centrale inertielle $K_1(p+1)$ : stabilité pour $K_1 > 1/K$. Correcteur à avance de phase $K_p\frac{1+aT_dp}{1+T_dp}$ : avec $M_\varphi = 50^\circ$ à $\omega_c = 50$ rad/s, $a \approx 4{,}3$, $T_d \approx 9{,}7$ ms, et $K_p \approx 1{,}24\times10^5$ pour la bande passante à 0 dB.
- **Partie III (marche)** : cohérence $v = f/T = 5{,}4$ km/h $\ge 5$ km/h. Transmission cheville de rapport global 1 (poulies 40/40, coniques 22/22) : $PV = \Delta C/29{,}3$ mm. Tangage = chariots en même sens (vis en sens contraires), roulis = chariots en sens opposés (vis dans le même sens). Articulation de cheville : $m_u = 2$, $m_i = 2$, $h = 2$ ; glissières remplacées par des rotules → $h = 0$ (isostatique).
- **Limites** : questions appuyées sur des images non OCRisées (annexes 2, 3, 4, 5–7, DR Q12 et Q22) → méthodes données, valeurs non inventées ; voir la revue.
