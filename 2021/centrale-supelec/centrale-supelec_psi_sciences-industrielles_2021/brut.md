# Centrale-Supélec PSI — Sciences industrielles 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Le stabilisateur doit transmettre les variations de hauteur voulues par le photographe sans transmettre celles dues à ses pas. L'épreuve (4 h, calculatrice autorisée, 28 questions) étudie successivement les mouvements à filtrer, l'équilibre d'un mécanisme à ressort, sa dynamique, une commande par motoréducteur et le choix entre les deux solutions. Les exigences des figures A et B sont lisibles ; plusieurs tracés de courbes ne sont pas conservés dans l'extraction.

## Partie I — Analyse du mouvement de l'utilisateur et justification du cahier des charges

### Q1
#### Solution

L'association attendue est **(a) : marche ; (b) : course**. Le critère est l'abscisse du pic de plus grande amplitude : la cadence des oscillations verticales est plus élevée en course. Les fenêtres temporelles, plus courte pour (b) que pour (a), sont cohérentes avec cette attribution pour deux passages sur un même parcours. Elles ne la prouvent pas à elles seules : les pics de la figure 3 ne sont pas visibles dans l'extraction.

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

Les masses totales à considérer sont $1{,}600$ et $2{,}800\ \mathrm{kg}$. Pour chacune, la combinaison de Q6 et Q9 donne, sur la branche non dégénérée,
$$\begin{aligned}
L_e(m_{34})&=\frac{K_r L_{r0}-F_{r0}}{K_r-m_{34}g/l},\\
\alpha_0(m_4)&=\arcsin\!\left(\frac{L^2+l^2-L_e(m_3+m_4)^2}{2Ll}\right).
\end{aligned}$$
On doit vérifier que les deux angles appartiennent à $[-35^\circ,45^\circ]$. Ces extrêmes suffisent : la charge équilibrée $m_{34}g=l[K_r+(F_{r0}-K_rL_{r0})/L_r]$ est monotone en $\alpha$ sur la branche étudiée. **Les deux ordonnées de la figure 5 ne sont pas lisibles**, et les caractéristiques numériques du ressort ne sont pas données pour les recalculer.

### II.B — Vérification de l'exigence relative au mouvement de l'appareil photo autour des positions d'équilibre possibles

### Q12
#### Solution

Posons $h=L\sin\alpha$, partie variable de la hauteur de G. Les butées donnent $h_{\min}=-29{,}83\ \mathrm{mm}$ et $h_{\max}=36{,}77\ \mathrm{mm}$. Pour disposer de $20\ \mathrm{mm}$ **de chaque côté**, il faut et il suffit que
$$h_{\min}+20\ \mathrm{mm}\le L\sin\alpha_0\le h_{\max}-20\ \mathrm{mm}.$$
Ainsi, avec les bornes arrondies,
$$\boxed{-10{,}9^\circ\ \lesssim\ \alpha_0\ \lesssim\ 18{,}8^\circ.}$$
Il faut appliquer ce test aux deux ordonnées de Q11. S'il est positif, il valide à la fois 1.1.2 et 1.1.1. **La suite du sujet tient 1.1 pour satisfaite avec le ressort initial** ; la vérification numérique indépendante aux deux masses nécessiterait la courbe de la figure 5.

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

Le déplacement simulé à comparer à la mesure est $z_{\rm pert}(t)+L[\sin\alpha(t)-\sin\alpha_0]$. Aux deux fréquences, il faut comparer amplitudes, évolution des oscillations libres et déphasages, pour la même excitation de $25\ \mathrm{mm}$ et $m_4=1\ \mathrm{kg}$. Retrouver la seule fréquence imposée ne valide pas le modèle.

**Les légendes de la figure 6 ne permettent pas de juger l'accord mesuré–simulé.** Le modèle à liaisons parfaites ne dissipe pas l'énergie des oscillations libres. Un frottement dans les pivots, modélisé par exemple par un couple visqueux opposé à $\dot\alpha$, permettrait de rendre compte d'un amortissement expérimental.

### III.C — Conclusion

### Q17
#### Solution

Pour une entrée de $25\ \mathrm{mm}$, l'amplitude forcée de sortie doit dépasser $25\,10^{-3/20}=17{,}7\ \mathrm{mm}$ dans la bande à conserver et rester inférieure à $25\,10^{-16/20}=3{,}96\ \mathrm{mm}$ dans la bande à rejeter. On compare la première ligne de la figure 7 au premier seuil, à la limite de $0{,}1\ \mathrm{Hz}$, et les deux autres lignes au second seuil, pour **les deux masses**.

**Le ressort seul ne garantit pas 1.2** : c'est le constat qui motive la modification étudiée en partie IV. Les amplitudes par cas ne sont pas restituables à partir des seules graduations de la figure 7.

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

Posons $P(p)=N/(Lm_{34}p^2)$. Pour $C(p)=K$, le dénominateur caractéristique est proportionnel à $p^2+KN/(Lm_{34})$. Pour $K>0$, ses racines sont imaginaires pures : **la réponse libre oscille sans décroître**, la boucle n'est pas asymptotiquement stable. Un gain négatif donne un pôle réel positif et un gain nul n'assure aucun rappel.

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

La FTBO de la figure 13 est $B_\tau(p)=-\tau p H(p)$. Pour $\tau_0=1\ \mathrm{s}$, le gain de $-\tau_0p$ est une droite de pente $+20\ \mathrm{dB/décade}$ et sa phase est $-90^\circ$. En notant $G_H$ le gain de $H$ en dB et $\varphi_H$ sa phase en degrés :

| $\omega$ en $\mathrm{rad\,s^{-1}}$ | Gain de $-\tau_0p$ (dB) | Gain de $B_{\tau_0}$ (dB) | Phase de $B_{\tau_0}$ |
|---:|---:|---|---|
| 1 | 0 | $G_H(1)$ | $\varphi_H(1)-90^\circ$ |
| 10 | 20 | $G_H(10)+20$ | $\varphi_H(10)-90^\circ$ |
| 100 | 40 | $G_H(100)+40$ | $\varphi_H(100)-90^\circ$ |

L'addition s'effectue à toute pulsation. **Les tracés de $H$ filtrée manquent sur la figure C extraite** : on ne peut pas renseigner leurs ordonnées numériques.

### Q25
#### Solution

Changer $\tau$ translate le gain de Q24 de $20\log_{10}(\tau/\tau_0)$ sans changer la phase.

- **Stabilité** : en partant de la boucle nominale stable, la première limite est atteinte pour $\arg H(j\omega_\pi)=-90^\circ$ et $\tau_\pi\omega_\pi\lvert H(j\omega_\pi)\rvert=1$. Prendre **$\tau<\tau_\pi$**, avec la plus petite valeur critique en cas de plusieurs intersections avec le demi-axe réel négatif.
- **Marge de phase de $60^\circ$** : à une traversée limite de $0\ \mathrm{dB}$, la phase de $H$ est $-30^\circ$. Pour un croisement déterminant unique à $\omega_{60}$, la borne lue est
$$\boxed{\tau_{60}=\frac{1}{\omega_{60}\lvert H(j\omega_{60})\rvert}.}$$
Il faut vérifier **toutes** les traversées de $0\ \mathrm{dB}$ après translation ; aucune ne doit donner une marge inférieure à $60^\circ$.

On spécifie la borne la plus contraignante, en excluant la limite d'instabilité. Si une réserve de gain de $12\ \mathrm{dB}$ est aussi imposée à **cette boucle de robustesse**, sa borne de gain devient $10^{-12/20}\tau_\pi$. **Une constante de temps en secondes ne peut pas être chiffrée sans la figure C ou la loi du filtrage de la dérivée.**

### IV.C — Conclusion

### Q26
#### Solution

Sur la figure 14, il faut vérifier un premier pic **au plus tard à $t=1{,}10\ \mathrm{s}$** et une convergence vers $10\ \mathrm{mm}$ pour les deux masses. Un dépassement n'est pas interdit.

Un contrôle par calcul est possible pour le **modèle nominal à moteur instantané**. Avec $q=Tp$ et $b=NKT^2/(2Lm_{34})$, la FTBF de poursuite vaut
$$H_0=\frac{b(1+q)^2}{q^3+b(1+q)^2}.$$
La première annulation de la dérivée de la réponse indicielle donne environ $0{,}070\ \mathrm{s}$ après l'échelon pour $m_4=0{,}350\ \mathrm{kg}$ et $0{,}098\ \mathrm{s}$ pour $m_4=1{,}550\ \mathrm{kg}$. Le gain statique est 1. Avec $S=1/(1+CP)$, le transfert de l'effort $F_p$ vers l'erreur vaut $S/(m_{34}p^2)$ ; il tend vers zéro à basse fréquence puisque $S$ est d'ordre trois en $p$. **L'erreur finale est donc nulle aussi pour un échelon de poids.**

La marge de phase nominale est de $45^\circ$ à la masse maximale et augmente lorsque la masse diminue. Au passage à $-180^\circ$, à $\omega=1/T$, le module de boucle vaut $2b$ : la limite est atteinte par **diminution** du gain de $20\log_{10}(2b)$, soit $12{,}3\ \mathrm{dB}$ au pire ; il n'y a pas de limite par augmentation du gain dans ce modèle idéal. Ces résultats sont cohérents avec la figure B. **Ce sont des calculs nominaux, pas des mesures sur la figure 14** : ses tracés manquent et une réponse indicielle ne mesure pas les marges de stabilité.

## Partie V — Synthèse

### Q27
#### Solution

Le gabarit porte sur **$Z_G/Z_{\rm pert}$** : gain supérieur à $-3\ \mathrm{dB}$ sous $0{,}628\ \mathrm{rad\,s^{-1}}$, inférieur à $-16\ \mathrm{dB}$ sur $[9{,}42\,;\,17{,}59]\ \mathrm{rad\,s^{-1}}$.

**Passif.** Notons $U(h)=-lF_r/L_r$ la charge verticale équilibrable à $h=L\sin\alpha$. La linéarisation de Q13 autour d'un équilibre stable donne
$$\begin{aligned}
\omega_n^2&=-U'(h_0)\cos^2\alpha_0/m_{34},\\
\frac{Z_G}{Z_{\rm pert}}&=\frac{\omega_n^2+p^2\sin^2\alpha_0}{\omega_n^2+p^2}.
\end{aligned}$$
Le gain statique est 1, mais il existe une résonance dépendant de la charge. Si 1.1 est tenue, les hauteurs d'équilibre s'étendent sur au plus $26{,}6\ \mathrm{mm}$ (Q12) pour une variation de poids de $1{,}2g$. La pente $-U'$ atteint donc au moins $442\ \mathrm{N\,m^{-1}}$ quelque part sur la branche. À cette masse, $\omega_n\gtrsim 11{,}9\ \mathrm{rad\,s^{-1}}$ d'après Q12. À $1{,}5\ \mathrm{Hz}$, on est alors **sous la résonance**, avec un module supérieur à 1 au lieu d'être inférieur à $0{,}1585$. Le filtrage passif ne convient pas sur toute la plage de masses.

**Actif.** En régulation, la figure 10 donne $Z_G=PC(Z_{\rm pert}-Z_G)$ à perturbation de poids nulle. Le transfert nominal est donc $H_0=PC/(1+PC)$, de gain statique 1. Or $1/T\simeq12{,}4\ \mathrm{rad\,s^{-1}}$ appartient à la bande à rejeter. À cette pulsation $PC=-2b$, d'où
$$\left|H_0(j/T)\right|=\frac{2b}{2b-1}.$$
Le module vaut environ $1{,}16$ pour la caméra légère et $1{,}32$ pour la lourde : **la boucle nominale rapide suit encore les mouvements des mains dans la bande à filtrer**. La réussite en poursuite ne valide donc pas 1.2.1. La figure 15 sans ses courbes ne permet pas de relever les quatre gains simulés ni d'attribuer au modèle filtré des valeurs calculées pour le modèle idéal.

### Q28
#### Solution

| Critère | Parallélogramme et ressort | Commande active |
|---|---|---|
| Performances | Équilibre sans alimentation ; filtrage tributaire de la masse et de la résonance | Précision et rapidité nominales ; réglage modifiable, mais atténuation insuffisante avec la boucle nominale étudiée |
| Encombrement | Bras et course du ressort à loger | Motoréducteur, capteur, électronique et alimentation à intégrer |
| Masse | Peu de composants embarqués | Surmasse à prévoir pour ces composants |
| Coût | Mécanique simple | Actionneur, mesure et mise au point supplémentaires |
| Énergie | Pas d'apport électrique pour la fonction verticale | Alimentation nécessaire ; autonomie à dimensionner |

**Choix : ne qualifier aucune des deux solutions en l'état si les $16\ \mathrm{dB}$ sont impératifs.** Pour poursuivre le développement, retenir l'actif si la séparation des mouvements voulus et parasites peut être introduite dans la référence de hauteur, éventuellement en conservant un ressort de compensation du poids. Si la légèreté, le coût et l'autonomie priment et que le filtrage peut être relâché, le passif est préférable.

## Bilan

L'équilibre et l'atténuation ne se vérifient pas avec la même grandeur : le premier dépend de la tension du ressort, la seconde du rapport de déplacements. De même, les performances de poursuite et de rejet d'un échelon de poids de la boucle active ne démontrent pas le filtrage de la marche. La qualification finale doit porter sur la bonne entrée, dans les deux bandes et sur toute la plage de charge.
