# Centrale-Supélec PSI — Sciences industrielles 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/77438cf438d0d2de6f5fdf4840841935d53d4f64#diff-15e8f32419ef634a4efcbb3ba1ee43368bbece9f6eeb0f3724eac05acc9af32d) |

## Présentation du sujet

Le stabilisateur doit transmettre les variations de hauteur voulues par le photographe sans transmettre celles dues à ses pas. L'épreuve (4 h, calculatrice autorisée, 28 questions) étudie successivement les mouvements à filtrer, l'équilibre d'un mécanisme à ressort, sa dynamique, une commande par motoréducteur et le choix entre les deux solutions.

## Partie I — Analyse du mouvement de l'utilisateur et justification du cahier des charges

### Q1
#### Solution

Sur la figure 3, le pic dominant de (a) est vers $1{,}7\ \mathrm{Hz}$ et celui de (b) vers $2{,}7\ \mathrm{Hz}$. La fréquence des oscillations verticales est plus élevée en course. **La courbe (a) correspond à la marche et la courbe (b) à la course.**

### Q2
#### Solution

Il faut un **filtre passe-bas** entre le déplacement des mains et celui de la caméra, de gain statique unitaire. Par exemple, pour un premier ordre de fréquence de coupure $f_c$, l'atténuation vaut
$$A(f)=10\log_{10}\!\left(1+(f/f_c)^2\right).$$
Le choix proposé $f_c=0{,}20\ \mathrm{Hz}$ donne $0{,}97\ \mathrm{dB}$ à $0{,}1\ \mathrm{Hz}$ et $17{,}6\ \mathrm{dB}$ à $1{,}5\ \mathrm{Hz}$. L'atténuation étant croissante, les deux bandes de la figure A sont respectées par **ce filtre cible**.

## Partie II — Vérification du respect de l'exigence relative à la position d'équilibre

### Q3
#### Solution

On additionne $\overrightarrow{OA}$, $\overrightarrow{AB}$ et $\overrightarrow{BG}$. Le dernier vecteur est fixe dans la base terrestre car le parallélogramme conserve l'orientation de (3). Avec $z_{\rm pert}=0$, les coordonnées dans l'ordre $(x,y,z)$ sont
$$\boxed{G:\ \big(0,\ y_A+L\cos\alpha+y_G,\ L\sin\alpha+z_G\big).}$$

### Q4
#### Solution

La fermeture $\overrightarrow{A'B}=\overrightarrow{AB}-\overrightarrow{AA'}$ donne
$$\begin{aligned}
L_r\cos\beta &= L\cos\alpha,\\
L_r\sin\beta &= L\sin\alpha-l.
\end{aligned}$$
Comme $L\cos\alpha>0$ sur la plage de fonctionnement,
$$\boxed{\beta=\arctan\!\left(\frac{L\sin\alpha-l}{L\cos\alpha}\right).}$$

### Q5
#### Solution

En prenant le carré de la norme du vecteur de Q4, puis la racine positive :
$$\boxed{L_r(\alpha)=\sqrt{L^2+l^2-2Ll\sin\alpha}.}$$

### II.A — Vérification de l'exigence relative à la plage de fonctionnement

### Q6
#### Solution

Le ressort tendu tire B vers A', dans le sens opposé à $\vec y_5$. Avec $F_{r0}$ la tension initiale prise positive, sa composante algébrique vaut
$$\boxed{F_r=-F_{r0}-K_r\!\left(\sqrt{L^2+l^2-2Ll\sin\alpha}-L_{r0}\right).}$$

### Q7
#### Solution

Chaque bras, de poids négligé, est soumis aux seules forces de ses deux pivots parfaits dans le plan. L'équilibre impose des forces opposées sur la droite des deux centres. Les actions sur la nacelle ont donc pour supports **$(AB)$ en B et $(A'B')$ en B', tous deux de direction $\vec y_2$**.

### Q8
#### Solution

Isoler $\{3+4\}$. Les actions extérieures sont le poids en G, la traction du ressort en B et les deux actions de liaison de Q7. Appliquer le théorème de la résultante statique et **projeter sur $\vec z_2$**, perpendiculaire aux deux bras. Les actions de liaison sont éliminées simultanément ; il reste l'effort de ressort nécessaire à l'équilibre. L'identifier ensuite à l'effort fourni par le ressort.

### Q9
#### Solution

Les projections de $\vec y_5$ et $\vec z_0$ sur $\vec z_2$ valent respectivement $\sin(\beta-\alpha)$ et $\cos\alpha$. Ainsi :
$$\boxed{F_r\sin(\beta-\alpha)-m_{34}g\cos\alpha=0.}$$
D'après la fermeture, $L_r\sin(\beta-\alpha)=-l\cos\alpha$. La tension nécessaire est donc $-F_r=m_{34}gL_r/l$.

### Q10
#### Solution

Le résidu de Q9 s'annule pour l'angle recherché. Les angles des fonctions Python sont en radians.

```python
def fonction_equilibre(m4, alpha):
    return (effort_ressort(alpha) * np.sin(beta(alpha) - alpha)
            - (m3 + m4) * g * np.cos(alpha))
```

### Q11
#### Solution

La figure 5 donne $\alpha_0\simeq 18^\circ$ pour $m_4=0{,}350\ \mathrm{kg}$ et $\alpha_0\simeq -9^\circ$ pour $m_4=1{,}550\ \mathrm{kg}$. La courbe décroît entre ces masses et reste dans $[-35^\circ,45^\circ]$. **L'exigence 1.1.1 est satisfaite.**

Pour retrouver ces angles par calcul si les paramètres du ressort sont connus, Q6 et Q9 donnent, sur la branche non dégénérée,
$$\begin{aligned}
L_e(m_{34})&=\frac{K_r L_{r0}-F_{r0}}{K_r-m_{34}g/l},\\
\alpha_0(m_4)&=\arcsin\!\left(\frac{L^2+l^2-L_e(m_3+m_4)^2}{2Ll}\right).
\end{aligned}$$

### II.B — Vérification de l'exigence relative au mouvement de l'appareil photo autour des positions d'équilibre possibles

### Q12
#### Solution

Posons $h=L\sin\alpha$, partie variable de la hauteur de G. Les butées donnent $h_{\min}=-29{,}83\ \mathrm{mm}$ et $h_{\max}=36{,}77\ \mathrm{mm}$. Pour disposer de $20\ \mathrm{mm}$ **de chaque côté**, il faut et il suffit que
$$h_{\min}+20\ \mathrm{mm}\le L\sin\alpha_0\le h_{\max}-20\ \mathrm{mm}.$$
Ainsi, avec les bornes arrondies,
$$\boxed{-10{,}9^\circ\ \lesssim\ \alpha_0\ \lesssim\ 18{,}8^\circ.}$$
À $18^\circ$, la course disponible est d'environ $45{,}9\ \mathrm{mm}$ vers le bas et $20{,}7\ \mathrm{mm}$ vers le haut. À $-9^\circ$, elle vaut environ $21{,}7\ \mathrm{mm}$ vers le bas et $44{,}9\ \mathrm{mm}$ vers le haut. Les hauteurs d'équilibre intermédiaires sont comprises entre celles de ces deux cas. **Les exigences 1.1.2 et 1.1 sont satisfaites sur toute la plage de masses.**

## Partie III — Détermination de la loi de mouvement du système perturbé

### III.A — Détermination de la loi de mouvement

### Q13
#### Solution

Dans le repère galiléen, l'accélération de G est
$$\vec a_G=\ddot z_{\rm pert}\vec z_0+L\ddot\alpha\,\vec z_2-L\dot\alpha^2\vec y_2.$$
Les bras d'inertie nulle transmettent toujours leurs forces selon $\vec y_2$. Le théorème de la résultante dynamique sur $\{3+4\}$, projeté sur $\vec z_2$, donne
$$m_{34}\big(\ddot z_{\rm pert}\cos\alpha+L\ddot\alpha\big)=F_r\sin(\beta-\alpha)-m_{34}g\cos\alpha.$$
Donc
$$\boxed{\ddot\alpha=-\frac{\ddot z_{\rm pert}}{L}\cos\alpha-\frac{g}{L}\cos\alpha+\frac{F_r}{m_{34}L}\sin(\beta-\alpha).}$$
Les trois constantes sont respectivement $C_1=-1/L$, $C_2=-g/L$ et $C_3=1/(m_{34}L)$.

### Q14
#### Solution

```python
def equation_dynamique(A, t):
    alpha, dalpha = A
    zpp = -Z0 * w**2 * np.sin(w*t)
    ddalpha = ((C1*zpp + C2) * np.cos(alpha)
               + C3 * effort_ressort(alpha) * np.sin(beta(alpha) - alpha))
    return np.array([dalpha, ddalpha])
```

### Q15
#### Solution

L'état initial est l'angle d'équilibre de la masse testée, avec une vitesse angulaire nulle :

```python
A0 = np.array([angle_equilibre(m4), 0.0])
```

### III.B — Validation expérimentale du modèle dynamique

### Q16
#### Solution

Le déplacement simulé à comparer à la mesure est $z_{\rm pert}(t)+L[\sin\alpha(t)-\sin\alpha_0]$. À $1\ \mathrm{Hz}$, la figure 6 donne une amplitude d'environ $28\ \mathrm{mm}$ en simulation et $22\ \mathrm{mm}$ en mesure, avec un léger retard de la mesure. À $2\ \mathrm{Hz}$, les excursions atteignent près de $40\ \mathrm{mm}$ dans les deux cas, mais la position et la hauteur des extrema diffèrent au cours de l'essai.

Le modèle retrouve l'ordre de grandeur des déplacements et permet de constater l'insuffisance du filtrage à $2\ \mathrm{Hz}$. Les écarts de la figure 6 limitent sa validation quantitative pour l'exigence 1.2. Un frottement dans les pivots, modélisé par exemple par un couple visqueux opposé à $\dot\alpha$, permettrait de représenter l'amortissement des oscillations libres.

### III.C — Conclusion

### Q17
#### Solution

Pour une entrée de $25\ \mathrm{mm}$, l'amplitude forcée de sortie doit dépasser $25\,10^{-3/20}\simeq17{,}7\ \mathrm{mm}$ dans la bande à conserver. Elle doit rester inférieure à $25\,10^{-16/20}\simeq3{,}96\ \mathrm{mm}$ dans la bande à rejeter.

Sur la figure 7, pour les deux masses, l'amplitude vaut environ $24\ \mathrm{mm}$ à $0{,}1\ \mathrm{Hz}$ et près de $30\ \mathrm{mm}$ à $1{,}5\ \mathrm{Hz}$. Le mouvement lent est transmis et celui à $1{,}5\ \mathrm{Hz}$ est amplifié.

À $2{,}8\ \mathrm{Hz}$, les réponses superposent des oscillations. Un ajustement de la composante à la fréquence d'excitation sur les tracés donne environ $22\ \mathrm{mm}$ pour les deux masses. **La solution passive ne satisfait pas l'exigence 1.2.**

## Partie IV — Étude d'avant-projet d'une solution technique avec une commande active

### Q18
#### Solution

Sur le bras (2), la force en B est $-\vec F_{2\to3}$. Le bilan des moments en A selon $\vec x_0$, l'inertie du bras étant négligée, donne
$$\boxed{C_s=L(F_z\cos\alpha-F_y\sin\alpha).}$$
Le réducteur parfait vérifie $C_m\omega_m=C_s\omega_s$, soit $C_s=NC_m$. Avec $F_y$ négligeable :
$$\boxed{C_m\simeq \frac{L}{N}F_z\cos\alpha.}$$

### IV.A — Choix et réglage du correcteur

### Q19
#### Solution

Posons $P(p)=N/(Lm_{34}p^2)$. Pour $C(p)=K$, le dénominateur caractéristique est proportionnel à $p^2+KN/(Lm_{34})$. Pour $K>0$, ses racines sont imaginaires pures. Une consigne sinusoïdale à la pulsation propre excite une résonance et produit une sortie non bornée. Un gain négatif donne un pôle réel positif et un gain nul laisse les deux intégrateurs dans le transfert du poids à la position. **Aucun de ces gains ne stabilise le système.**

### Q20
#### Solution

Notons $\omega_c$ la pulsation à $0\ \mathrm{dB}$. Le procédé $P$ a une phase de $-180^\circ$. Les conditions sur $C P$ sont donc
$$\begin{aligned}
\arg C(j\omega_c)&=\Delta\varphi,\\
\lvert C(j\omega_c)\rvert&=\frac{m_{34}L\omega_c^2}{N}.
\end{aligned}$$
À la limite des spécifications, on retient **$\Delta\varphi=45^\circ$ et $\omega_c\simeq 3/0{,}1=30\ \mathrm{rad\,s^{-1}}$**.

### Q21
#### Solution

La phase du correcteur vaut $2\arctan(T\omega_c)-\pi/2$. D'où, en exprimant les angles en radians dans la formule,
$$\boxed{T=\frac{\tan(\pi/4+\Delta\varphi/2)}{\omega_c}\simeq 0{,}0805\ \mathrm{s}.}$$

### Q22
#### Solution

La partie réelle de $C(j\omega)$ est $K$. À la coupure, $K=\lvert C(j\omega_c)\rvert\cos\Delta\varphi$, donc
$$\boxed{K=\frac{m_{34}L\omega_c^2}{N}\cos\Delta\varphi\simeq 0{,}927\ \mathrm{N\,m\,m^{-1}}.}$$
Ce gain, calculé pour $m_{34}=2{,}8\ \mathrm{kg}$ et $L=0{,}052\ \mathrm{m}$, convertit une erreur de hauteur en consigne de couple.

### IV.B — Spécification de l'actionneur

### Q23
#### Solution

Notons $U$ la sortie du comparateur de la figure 13. Dans la figure 12, $C_m=C_m^*-U$ et, en régulation, $C_m^*=-C P C_m$. Ainsi $(1+CP)C_m^*=CP U$. Le bloc direct recherché est
$$\boxed{H(p)=\frac{C(p)P(p)}{1+C(p)P(p)}=\frac{NC(p)}{Lm_{34}p^2+NC(p)}.}$$

### Q24
#### Solution

La FTBO de la figure 13 est $B_\tau(p)=-\tau p H(p)$. Pour $\tau_0=1\ \mathrm{s}$, le gain de $-\tau_0p$ est une droite de pente $+20\ \mathrm{dB}$ par décade, et sa phase est une horizontale à $-90^\circ$. À chaque pulsation, on ajoute ces deux ordonnées à celles de $H$ lues sur la figure C. Les valeurs en gras sont les points de construction demandés.

| $\omega$ (rad/s) | Gain de $-\tau_0p$ (dB) | Phase de $-\tau_0p$ (°) | Gain de $B_{\tau_0}$ (dB) | Phase de $B_{\tau_0}$ (°) |
|---:|---:|---:|---:|---:|
| 0,1 | −20 | −90 | −20 | −90 |
| **1** | **0** | **−90** | **0** | **−90** |
| 3 | 9,5 | −90 | 9,5 | −89 |
| **10** | **20** | **−90** | **21,5** | **−87** |
| 21 | 26,4 | −90 | 32,5 | −120 |
| 26 | 28,3 | −90 | 33,7 | −147 |
| 40 | 32,0 | −90 | 31,7 | −180 |
| **100** | **40** | **−90** | **29** | **−203** |
| 300 | 49,5 | −90 | 24,7 | −233 |
| 1000 | 60 | −90 | 16 | −257 |

Sur l'axe logarithmique, la courbe de gain de la FTBO monte jusqu'à environ $26\ \mathrm{rad\,s^{-1}}$, puis décroît. La phase reste proche de $-90^\circ$ en basse fréquence, puis décroît vers les valeurs du tableau.

### Q25
#### Solution

Changer $\tau$ translate le gain de Q24 de $20\log_{10}(\tau/\tau_0)$ sans changer la phase.

**Stabilité.** À la phase $-180^\circ$, le gain pour $\tau_0=1\ \mathrm{s}$ est d'environ $31{,}7\ \mathrm{dB}$, à $\omega_\pi\simeq40\ \mathrm{rad\,s^{-1}}$.

À partir du modèle nominal stable, la limite correspond à $\tau_\pi=\tau_0\,10^{-31{,}7/20}\simeq26\ \mathrm{ms}$. Il faut $\tau<\tau_\pi$.

**Amortissement.** Une phase de $-120^\circ$ correspond à une marge de $60^\circ$ à gain unitaire. Translater le gain de $-32{,}5\ \mathrm{dB}$ placerait le premier passage à $0\ \mathrm{dB}$ à cette phase, pour $\tau\simeq24\ \mathrm{ms}$.

Le second passage, vers $35\ \mathrm{rad\,s^{-1}}$, donnerait une marge d'environ $8^\circ$.

Le maximum de gain, environ $33{,}7\ \mathrm{dB}$ pour $\tau_0$, se trouve déjà à une phase d'environ $-147^\circ$. Toute coupure sur le flanc décroissant se fait donc avec une marge inférieure à $60^\circ$. Il faut ramener ce maximum strictement sous $0\ \mathrm{dB}$, soit $\tau<\tau_0\,10^{-33{,}7/20}\simeq20{,}6\ \mathrm{ms}$. La boucle auxiliaire est alors sous le gain unitaire à toute pulsation.

**On spécifie $\tau\le20\ \mathrm{ms}$**, en arrondissant la borne d'amortissement du côté sûr.

### IV.C — Conclusion

### Q26
#### Solution

Sur la figure 14, le premier pic arrive vers $t=1{,}076\ \mathrm{s}$ pour l'appareil de $0{,}350\ \mathrm{kg}$ et vers $t=1{,}10\ \mathrm{s}$ pour celui de $1{,}550\ \mathrm{kg}$.

L'échelon part à $1\ \mathrm{s}$. Les délais sont donc d'environ $0{,}076$ et $0{,}10\ \mathrm{s}$, ce qui satisfait la rapidité 2.1, à la limite pour l'appareil lourd. Les oscillations s'amortissent et les deux réponses convergent vers les $10\ \mathrm{mm}$ de la consigne.

Pour la précision 2.2 face à un échelon de poids, le modèle de la figure 10 donne le transfert de l'effort $F_p$ vers l'erreur $S/(m_{34}p^2)$, avec $S=1/(1+CP)$. Comme $S$ est d'ordre trois en $p$ à basse fréquence, ce transfert tend vers zéro. **L'erreur finale est nulle pour un échelon de poids dans le modèle stable.**

Pour 2.3, la marge de phase nominale vaut $45^\circ$ à la masse maximale et augmente lorsque la masse diminue. Dans ce modèle, au passage à $-180^\circ$ à $\omega=1/T$, le module de boucle vaut $NKT^2/(Lm_{34})$. La frontière de stabilité est du côté des gains décroissants, avec une réserve d'au moins $12{,}3\ \mathrm{dB}$. Le modèle nominal est compatible avec les marges de la figure B. La figure 14 atteste l'amortissement de la réponse à la consigne aux deux masses. Les valeurs des marges avec l'actionneur et le filtrage effectifs restent à établir sur la boucle correspondante.

## Partie V — Synthèse

### Q27
#### Solution

Le gabarit de $Z_G/Z_{\rm pert}$ demande un gain supérieur à $-3\ \mathrm{dB}$ sous $0{,}628\ \mathrm{rad\,s^{-1}}$. Il doit rester sous $-16\ \mathrm{dB}$ sur $[9{,}42\,;\,17{,}59]\ \mathrm{rad\,s^{-1}}$.

**Passif.** Les deux courbes de la figure 15 sont proches de $0\ \mathrm{dB}$ dans la bande lente. Elles amplifient le mouvement dans la bande des pas, avec déjà un gain d'environ $+1$ à $+2\ \mathrm{dB}$ à son entrée. Les résonances dépendent de la masse et se situent vers $24$ et $31\ \mathrm{rad\,s^{-1}}$. L'exigence 1.2.1 échoue pour les deux masses.

**Actif.** Dans la bande lente, les deux gains restent proches de $0\ \mathrm{dB}$. Dans la bande des pas, ils décroissent, d'environ $-18$ à $-28\ \mathrm{dB}$ pour l'appareil léger et de $-22$ à $-33\ \mathrm{dB}$ pour l'appareil lourd. **Les deux courbes actives respectent l'exigence 1.2.1.**

### Q28
#### Solution

| Critère | Parallélogramme et ressort | Commande active |
|---|---|---|
| Performances | Équilibre sans alimentation et transmission du mouvement lent. Atténuation des pas insuffisante aux deux masses testées. | Transmission du mouvement lent et atténuation des pas conformes aux deux masses testées. Précision et rapidité vérifiées sur la réponse à la consigne. |
| Encombrement | Bras et course du ressort à loger | Motoréducteur, capteur, électronique et alimentation à intégrer |
| Masse | Peu de composants embarqués | Surmasse à prévoir pour ces composants |
| Coût | Mécanique simple | Actionneur, mesure et mise au point supplémentaires |
| Énergie | Pas d'apport électrique pour la fonction verticale | Alimentation nécessaire ; autonomie à dimensionner |

**On retient la commande active.** Elle seule assure le filtrage exigé aux deux masses testées. Le motoréducteur, le capteur et l'alimentation augmentent l'encombrement, la masse, le coût et la consommation.

## Bilan

L'équilibre et l'atténuation ne se vérifient pas avec la même grandeur : le premier dépend de la tension du ressort, la seconde du rapport de déplacements. De même, les performances de poursuite et de rejet d'un échelon de poids de la boucle active ne démontrent pas le filtrage de la marche. La qualification finale doit porter sur la bonne entrée, dans les deux bandes et sur toute la plage de charge.
