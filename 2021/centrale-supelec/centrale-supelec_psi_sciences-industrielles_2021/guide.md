# Centrale-Supélec PSI — Sciences industrielles 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/77438cf438d0d2de6f5fdf4840841935d53d4f64#diff-f18f943ec11d5dba1e8c92de9a4bef5d9256bb11556fc1b374dd3af51572ba37) |

## Présentation du sujet

Une nacelle gyrostabilisée peut conserver l'orientation d'un appareil photo sans empêcher sa montée et sa descente à chaque pas. Faut-il pour autant maintenir la caméra à une hauteur absolument constante ? Non : si le photographe lève lentement la perche pour cadrer, la caméra doit monter. C'est cette distinction entre deux mouvements de même direction, mais de fréquences différentes, qui donne son sens à l'épreuve.

- **Partie I (Q1–Q2)** : passer d'une capture de mouvement à un gabarit fréquentiel.
- **Partie II (Q3–Q12)** : relier la géométrie du parallélogramme à la tension du ressort et tester les débattements autour de l'équilibre.
- **Partie III (Q13–Q17)** : construire le modèle forcé, l'intégrer en Python et le confronter aux essais.
- **Partie IV (Q18–Q26)** : relier couple et effort, régler un PID, puis étudier la robustesse à la dynamique de l'actionneur.
- **Partie V (Q27–Q28)** : revenir au besoin du photographe, et non au seul bon fonctionnement de l'asservissement.

Sur les 4 h, on peut réserver respectivement 15, 55, 45, 90 et 20 minutes aux cinq parties, et 15 minutes à la relecture. Les fermetures géométriques et les courtes questions Python sont abordables indépendamment des lectures graphiques. Les points délicats sont le choix d'une projection commune à la statique et à la dynamique, puis l'identification de l'entrée et de la sortie de chaque fonction de transfert.

Les figures A et B donnent les seuils à vérifier. Pour exploiter les courbes, on convertira ces seuils dans les unités du graphique avant de relever les valeurs utiles.

## Partie I — Analyse du mouvement de l'utilisateur et justification du cahier des charges

Un spectre d'amplitude sépare les oscillations selon leur fréquence. Ici, les ordonnées donnent déjà les amplitudes : il n'y a pas à normaliser de nouveau le spectre.

### Q1
> [!INDICATION]
> Chercher un indice de cadence. Quelle information lit-on en abscisse du pic le plus haut de chaque spectre ?

#### Solution

La fréquence du pic de plus grande amplitude est celle de l'oscillation verticale dominante. Entre les deux passages, on associe le pic **le plus à droite** à la course : il correspond à davantage d'oscillations par seconde. Dans le domaine temporel, la même décision se prendrait en comparant les durées entre deux maxima successifs, en tenant compte des échelles différentes.

Sur la figure 3, le pic dominant de (a) est vers $1{,}7\ \mathrm{Hz}$, avec une amplitude d'environ $18{,}5\ \mathrm{mm}$. Pour (b), il est vers $2{,}7\ \mathrm{Hz}$, avec une amplitude d'environ $23{,}5\ \mathrm{mm}$. La fréquence dominante plus élevée identifie la course. **La courbe (a) correspond à la marche et la courbe (b) à la course.**

### Q2
> [!INDICATION]
> Imaginer successivement que le photographe se redresse lentement puis qu'il fait vibrer rapidement la perche. Dans quel cas le déplacement de la caméra doit-il reproduire celui des mains ?

#### Solution

Le mouvement lent est utile : le rapport entre l'amplitude du déplacement de la caméra et celle du déplacement des mains doit rester voisin de 1. Les oscillations plus rapides des pas doivent au contraire être réduites. Il s'agit donc d'un **passe-bas de gain statique 1**, et non d'un dispositif bloquant toute translation verticale.

Un exemple permet de vérifier que les deux spécifications sont compatibles. Prenons comme cible un premier ordre :
$$H_f(p)=\frac{1}{1+p/(2\pi f_c)}.$$
Son atténuation, comptée positivement pour une réduction d'amplitude, vaut
$$A(f)=10\log_{10}\!\left(1+\frac{f^2}{f_c^2}\right).$$
Avec $f_c=0{,}20\ \mathrm{Hz}$, elle vaut environ $0{,}97\ \mathrm{dB}$ à $0{,}1\ \mathrm{Hz}$, puis $17{,}6\ \mathrm{dB}$ à $1{,}5\ \mathrm{Hz}$.

Comme elle croît avec $f$, elle reste sous $3\ \mathrm{dB}$ dans la première bande et dépasse $16\ \mathrm{dB}$ dans toute la seconde. Il s'agit d'une **proposition de filtrage** à confronter ensuite à la réponse du mécanisme.

## Partie II — Vérification du respect de l'exigence relative à la position d'équilibre

La cinématique sert deux fois : pour connaître la hauteur disponible et pour connaître l'allongement du ressort. On note $z(G)$ l'altitude du point G, afin de la distinguer de $z_G$, la composante constante de $\overrightarrow{BG}$.

### Q3
> [!INDICATION]
> Aller de O à G en passant par les deux extrémités du bras inférieur. Examiner dans quelle base chacun des trois vecteurs du trajet est déjà connu.

#### Solution

Le support ne tourne pas. Le bras fait l'angle $\alpha$ avec l'horizontale, d'où $\vec y_2=\cos\alpha\,\vec y_0+\sin\alpha\,\vec z_0$. Enfin la barre (3) reste parallèle au support ; elle ne tourne pas avec le bras. La décomposition est
$$\overrightarrow{OG}=\overrightarrow{OA}+L\vec y_2+y_G\vec y_0+z_G\vec z_0.$$
Dans la partie II, $\overrightarrow{OA}=y_A\vec y_0$. On obtient donc
$$\begin{aligned}
x(G)&=0,\\
y(G)&=y_A+L\cos\alpha+y_G,\\
z(G)&=L\sin\alpha+z_G.
\end{aligned}$$
Lorsque la perche sera perturbée, il suffira d'ajouter $z_{\rm pert}$ à la dernière ligne.

> [!PIEGE]
> Une translation de la nacelle n'est pas nécessairement rectiligne. Son orientation reste fixe alors que G décrit ici un arc de cercle par rapport au support.

### Q4
> [!INDICATION]
> Former le triangle dont un côté est le ressort. Faire deux projections du même vecteur, et non deux fermetures différentes.

> [!INDICATION]
> Avant d'utiliser une tangente, vérifier le signe de la composante horizontale du ressort.

#### Solution

En allant de A' à B par A, on trouve $L_r\vec y_5=-l\vec z_0+L\vec y_2$. En base fixe :
$$\begin{aligned}
L_r\cos\beta&=L\cos\alpha,\\
L_r\sin\beta&=L\sin\alpha-l.
\end{aligned}$$
Les deux projections sont celles du vecteur **de A' vers B**. B se trouve toujours à droite de A' puisque $\cos\alpha>0$ entre les butées. On peut donc utiliser la branche de l'arctangente comprise entre $-90^\circ$ et $90^\circ$ :
$$\boxed{\beta(\alpha)=\arctan\!\left(\frac{L\sin\alpha-l}{L\cos\alpha}\right).}$$
En programmation, `np.arctan2(L*np.sin(alpha) - l, L*np.cos(alpha))` traduit directement les deux projections.

### Q5
> [!INDICATION]
> Comment conserver la longueur d'un vecteur tout en éliminant son angle directeur ?

#### Solution

On additionne les carrés des deux projections, dans une base orthonormée :
$$\begin{aligned}
L_r^2&=L^2\cos^2\alpha+(L\sin\alpha-l)^2,\\
L_r&=\sqrt{L^2+l^2-2Ll\sin\alpha}.
\end{aligned}$$
Le signe du terme croisé se vérifie physiquement. Quand le bras monte depuis l'horizontale, B se rapproche de l'ancrage haut A' : **le ressort raccourcit**.

### II.A — Vérification de l'exigence relative à la plage de fonctionnement

### Q6
> [!INDICATION]
> Écrire séparément la norme de la tension et le sens de la force exercée sur B. Le vecteur unitaire choisi est-il dirigé de B vers l'autre ancrage ?

#### Solution

Le ressort de traction a déjà une tension $F_{r0}$ quand $L_r=L_{r0}$. L'accroissement de tension est $K_r(L_r-L_{r0})$. Tant que le ressort travaille en traction, la norme de l'effort est donc la somme de ces deux termes.

Mais le torseur utilise **$F_r\vec y_5$**. Or $\vec y_5$ est dirigé vers B et le ressort tire B vers A'. La réponse demandée est la composante signée :
$$\boxed{F_r(\alpha)=-\left[F_{r0}+K_r\!\left(\sqrt{L^2+l^2-2Ll\sin\alpha}-L_{r0}\right)\right].}$$
Mettre les longueurs en mètres si $K_r$ est exprimé en $\mathrm{N\,m^{-1}}$.

### Q7
> [!INDICATION]
> Isoler un bras, pas la nacelle. Quelles actions mécaniques restent appliquées à ce bras dans le modèle plan ?

#### Solution

Sur (2), il reste l'action du pivot en A et celle du pivot en B. Le poids du bras est négligé. Aucun des pivots parfaits ne transmet de couple autour de $\vec x_0$. Dans le plan, l'équilibre de la résultante impose des forces opposées ; l'équilibre du moment en A impose que la force en B passe par A. Sinon elle créerait un moment qu'aucune autre action ne compense.

La réaction de (2) sur (3) a donc pour droite d'action **$(AB)$**. En répétant l'isolement pour (2'), on obtient **$(A'B')$**. Ce sont deux droites distinctes, mais parallèles à $\vec y_2$.

### Q8
> [!INDICATION]
> Après isolement de l'ensemble portant la caméra, chercher une direction sur laquelle les deux forces de liaison inconnues ont une projection nulle.

#### Solution

Isolons la nacelle avec la caméra. L'action entre elles devient intérieure. À l'extérieur restent le poids vertical descendant en G, l'action du ressort en B et les actions des deux bras en B et B'.

Plutôt que de calculer tous les efforts de pivot, écrivons le **théorème de la résultante statique sur la direction $\vec z_2$**. Cette direction est perpendiculaire aux deux droites d'action trouvées en Q7. On obtient directement, pour une position donnée, la composante de ressort qui équilibrerait la charge. On la compare à celle que fournit réellement le ressort de Q6 pour trouver la position d'équilibre.

> [!METHODE]
> Lorsque plusieurs forces inconnues sont parallèles, une projection orthogonale les élimine toutes. Prendre un moment en B n'éliminerait pas, en général, l'effort en B'.

### Q9
> [!INDICATION]
> Pour projeter l'effort du ressort, exprimer la direction du ressort par rapport au bras, et non par rapport au sol.

#### Solution

La base $(\vec y_2,\vec z_2)$ est tournée de $\alpha$ et le ressort est orienté à $\beta$. Sa composante sur $\vec z_2$ est donc $F_r\sin(\beta-\alpha)$. Celle du poids est $-m_{34}g\cos\alpha$. L'équation est
$$\boxed{F_r\sin(\beta-\alpha)-m_{34}g\cos\alpha=0.}$$

On peut vérifier à la fois le signe et la valeur nécessaire de $F_r$ sans calculer $\beta$. Projetons directement $\overrightarrow{A'B}=L\vec y_2-l\vec z_0$ sur $\vec z_2$ :
$$L_r\sin(\beta-\alpha)=-l\cos\alpha.$$
Comme $\cos\alpha$ n'est pas nul, l'équilibre équivaut à $-lF_r/L_r=m_{34}g$. En particulier, il faut bien **$F_r<0$** pour équilibrer une masse positive.

### Q10
> [!INDICATION]
> La dichotomie attend une fonction qui change de signe de part et d'autre de la solution ; il ne faut pas lui renvoyer le résultat d'un test d'égalité.

#### Solution

Une fois $\alpha$ fixé, les deux fonctions fournies donnent l'effort et la géométrie du ressort. Reste à former la somme algébrique des forces sur $\vec z_2$. La masse à utiliser est celle de **la caméra et de la nacelle**.

```python
def fonction_equilibre(m4, alpha):
    fr = effort_ressort(alpha)
    ressort = fr * np.sin(beta(alpha) - alpha)
    poids = -(m3 + m4) * g * np.cos(alpha)
    return ressort + poids
```

Le résultat est un effort, en newtons. La fonction de recherche de zéro pourra l'évaluer aux bornes, puis aux milieux successifs. Les angles transmis à `np.sin` et `np.cos` doivent être en radians, même si le graphe final est gradué en degrés.

### Q11
> [!INDICATION]
> Vérifier d'abord la légende de l'abscisse : doit-on y placer la masse de la caméra seule ou celle de tout l'équipage mobile ?

> [!INDICATION]
> Repérer les deux masses extrêmes sur la figure 5, puis suivre la courbe entre les deux ordonnées obtenues.

#### Solution

Sur la figure 5, on lit $\alpha_0\simeq18^\circ$ pour $m_4=0{,}350\ \mathrm{kg}$ et $\alpha_0\simeq-9^\circ$ pour $m_4=1{,}550\ \mathrm{kg}$. Comme la courbe est décroissante, les angles intermédiaires sont eux aussi dans la plage $[-35^\circ,45^\circ]$. **L'exigence 1.1.1 est satisfaite.**

On peut retrouver ces angles par le calcul si on connaît les paramètres du ressort. La masse totale à introduire est alors $m_{34}=m_3+m_4$, soit $1{,}600$ ou $2{,}800\ \mathrm{kg}$ aux deux extrêmes. En combinant Q6 et Q9, on obtient
$$\begin{aligned}
m_{34}g&=l\left(K_r-\frac{K_rL_{r0}-F_{r0}}{L_r}\right),\\
L_e&=\frac{K_rL_{r0}-F_{r0}}{K_r-m_{34}g/l},\\
\alpha_0&=\arcsin\!\left(\frac{L^2+l^2-L_e^2}{2Ll}\right).
\end{aligned}$$
Sur la branche non dégénérée, $L_r$ diminue continûment avec $\alpha$. La première relation montre que la charge équilibrée est monotone.

### II.B — Vérification de l'exigence relative au mouvement de l'appareil photo autour des positions d'équilibre possibles

### Q12
> [!INDICATION]
> Une course totale suffisante pourrait-elle être presque entièrement située d'un seul côté de l'équilibre ?

> [!INDICATION]
> Utiliser la hauteur comme variable intermédiaire : retrancher la réserve nécessaire à la hauteur haute et l'ajouter à la hauteur basse.

#### Solution

Notons $h=L\sin\alpha$. Dans cette partie, la hauteur réelle est $h+z_G$ : le décalage $z_G$ s'élimine de toutes les différences. La fonction sinus est croissante sur l'intervalle considéré. Les deux réserves de course à l'équilibre sont donc
$$\begin{aligned}
d_{\rm bas}&=L\sin\alpha_0-L\sin(-35^\circ),\\
d_{\rm haut}&=L\sin45^\circ-L\sin\alpha_0.
\end{aligned}$$
Il faut que **le minimum** de ces deux nombres soit au moins $20\ \mathrm{mm}$. Avec $L=52\ \mathrm{mm}$, les hauteurs aux butées sont $-29{,}83$ et $36{,}77\ \mathrm{mm}$ en variable $h$. L'intervalle autorisé pour **la hauteur d'équilibre** se réduit à
$$-9{,}83\ \mathrm{mm}\ \lesssim\ h_0\ \lesssim\ 16{,}77\ \mathrm{mm}.$$
En prenant l'arcsinus de chaque borne divisée par $52\ \mathrm{mm}$, on obtient l'intervalle angulaire admissible **d'environ $[-10{,}9^\circ\,;\,18{,}8^\circ]$**.

Les deux positions de Q11 appartiennent à cet intervalle. En remplaçant $\alpha_0$ par les valeurs lues, on obtient les réserves suivantes.

| Masse de l'appareil photo (kg) | Angle d'équilibre (°) | Course vers le bas (mm) | Course vers le haut (mm) |
|---:|---:|---:|---:|
| 0,350 | ≈ 18 | ≈ 45,9 | ≈ 20,7 |
| 1,550 | ≈ −9 | ≈ 21,7 | ≈ 44,9 |

Les hauteurs d'équilibre intermédiaires restent entre les deux valeurs extrêmes. La plus petite réserve est d'environ $20{,}7\ \mathrm{mm}$. **Les exigences 1.1.2 et 1.1 sont satisfaites sur toute la plage de masses.**

> [!PIEGE]
> Trouver $66{,}6\ \mathrm{mm}$ entre les deux butées, soit plus de $40\ \mathrm{mm}$, ne répond pas à la question. À proximité de la butée haute, par exemple, la réserve vers le haut pourrait être insuffisante malgré cette grande course totale.

## Partie III — Détermination de la loi de mouvement du système perturbé

Le support est maintenant accéléré. On conserve le repère galiléen pour appliquer le principe fondamental de la dynamique ; c'est l'accélération **absolue** de G qu'il faut y introduire.

### III.A — Détermination de la loi de mouvement

### Q13
> [!INDICATION]
> Reprendre l'isolement et la projection de Q8. Qu'est-ce qui change au second membre du théorème de la résultante ?

> [!INDICATION]
> Dériver deux fois la position de G. Séparer le mouvement du point A, l'accélération tangentielle de B par rapport à A et l'accélération normale.

#### Solution

Le vecteur $\overrightarrow{BG}$ est constant dans la base terrestre. Pour dériver $L\vec y_2$, on utilise $\dot{\vec y}_2=\dot\alpha\,\vec z_2$ et $\dot{\vec z}_2=-\dot\alpha\,\vec y_2$. Ainsi
$$\begin{aligned}
\vec v_G&=\dot z_{\rm pert}\vec z_0+L\dot\alpha\,\vec z_2,\\
\vec a_G&=\ddot z_{\rm pert}\vec z_0+L\ddot\alpha\,\vec z_2-L\dot\alpha^2\vec y_2.
\end{aligned}$$
Les masses des bras étant négligées, les forces de liaison restent dirigées selon les bras. Projetons le théorème de la résultante dynamique sur $\vec z_2$. Outre ces forces, l'accélération normale disparaît de l'équation :
$$m_{34}\left(\ddot z_{\rm pert}\cos\alpha+L\ddot\alpha\right)=F_r\sin(\beta-\alpha)-m_{34}g\cos\alpha.$$
En isolant $\ddot\alpha$, on obtient la forme demandée
$$\ddot\alpha=-\frac{\ddot z_{\rm pert}}{L}\cos\alpha-\frac{g}{L}\cos\alpha+\frac{F_r}{m_{34}L}\sin(\beta-\alpha).$$
Les coefficients sont donc
$$\begin{aligned}
C_1&=-1/L,\\
C_2&=-g/L,\\
C_3&=1/(m_{34}L).
\end{aligned}$$

> [!METHODE]
> Contrôle de cohérence : à perturbation nulle et à angle constant, cette équation redonne exactement Q9. Un signe différent du terme de poids empêcherait de retrouver la statique.

### Q14
> [!INDICATION]
> Distinguer l'état, sa dérivée et le vecteur des dates. Que faut-il renvoyer à une seule date d'appel de `odeint` ?

#### Solution

Si l'état lu est $A=(\alpha,\dot\alpha)$, la sortie demandée est $(\dot\alpha,\ddot\alpha)$. La première composante est déjà connue. Pour la seconde, on évalue la loi de Q13 à la date courante, avec **l'accélération** de la perturbation, et non son déplacement :
$$\ddot z_{\rm pert}(t)=-Z_0\omega^2\sin(\omega t).$$

```python
def equation_dynamique(A, t):
    alpha, dalpha = A
    zpp = -Z0 * w**2 * np.sin(w*t)
    fr = effort_ressort(alpha)
    ddalpha = ((C1*zpp + C2) * np.cos(alpha)
               + C3 * fr * np.sin(beta(alpha) - alpha))
    return np.array([dalpha, ddalpha])
```

La fonction ne contient pas de boucle sur les dates. C'est `odeint` qui l'appelle lors de son intégration et qui restitue ensuite la valeur de l'état aux dates demandées.

### Q15
> [!INDICATION]
> La configuration initiale dépend de la charge ; l'origine de la mesure angulaire a-t-elle été choisie à cet équilibre ?

#### Solution

L'angle initial est celui qui équilibre la masse testée, pas nécessairement zéro. Le bras est initialement au repos dans cette position :
```python
A0 = np.array([angle_equilibre(m4), 0.0])
```
La première colonne du résultat de `odeint` donnera les angles, la seconde les vitesses angulaires. Pour tracer le mouvement de la caméra, il faudra reconvertir les angles en **déplacements absolus**.

### III.B — Validation expérimentale du modèle dynamique

### Q16
> [!INDICATION]
> Avant de superposer deux courbes, vérifier la grandeur tracée, la référence de position et les conditions de l'essai.

> [!INDICATION]
> Un système soumis à une excitation périodique peut aussi présenter une oscillation libre. Que devient celle-ci en présence de dissipation ?

#### Solution

Avec la même origine qu'au départ de l'essai, la sortie à tracer est
$$z(G,t)-z(G,0)=z_{\rm pert}(t)+L\big[\sin\alpha(t)-\sin\alpha_0\big].$$
Le premier terme est essentiel car le déplacement est mesuré dans le repère du sol. La figure 6 compare simulation et expérience pour la même masse de $1\ \mathrm{kg}$ et la même amplitude d'entrée de $25\ \mathrm{mm}$.

- À $1\ \mathrm{Hz}$, la demi-distance entre minimum et maximum donne environ $28\ \mathrm{mm}$ en simulation et $22\ \mathrm{mm}$ en mesure. Les maxima mesurés arrivent avec un léger retard, d'environ $0{,}05\ \mathrm{s}$.
- À $2\ \mathrm{Hz}$, les amplitudes varient au fil du temps. Les deux réponses atteignent des excursions proches de $40\ \mathrm{mm}$, avec des extrema décalés. Par exemple, le creux simulé proche de $-38\ \mathrm{mm}$ apparaît dès $0{,}4\ \mathrm{s}$, tandis que le creux mesuré proche de $-39\ \mathrm{mm}$ apparaît vers $2{,}3\ \mathrm{s}$.

Le modèle reproduit l'ordre de grandeur du déplacement et permet de conclure qualitativement à un filtrage insuffisant à $2\ \mathrm{Hz}$. Les écarts d'amplitude et de phase limitent sa validation quantitative pour l'exigence 1.2 sur toute la plage.

Une amélioration physiquement motivée est de tenir compte des **frottements de pivot**. Par exemple, un couple $-c\dot\alpha$, avec $c>0$, dissipe de l'énergie ; le modèle à pivots parfaits ne peut pas représenter une décroissance des oscillations libres par ce mécanisme.

### III.C — Conclusion

### Q17
> [!INDICATION]
> Transformer chaque exigence en dB en une amplitude admissible sur l'axe vertical des graphes. Ne pas confondre amplitude et valeur crête à crête.

#### Solution

Pour une amplitude d'entrée $a_e$ et une amplitude de sortie $a_s$ à la même fréquence, le gain est $20\log_{10}(a_s/a_e)$. Ici $a_e=25\ \mathrm{mm}$. Avec les seuils de la figure A, la borne basse d'amplitude vaut $25\times10^{-3/20}\simeq17{,}7\ \mathrm{mm}$ dans la bande lente et la borne haute vaut $25\times10^{-16/20}\simeq3{,}96\ \mathrm{mm}$ dans la bande des pas. On obtient les lectures suivantes sur la figure 7.

| Fréquence (Hz) | Appareil de 0,350 kg | Appareil de 1,550 kg |
|---:|---|---|
| 0,1 | Amplitude ≈ 24 mm | Amplitude ≈ 24 mm |
| 1,5 | Amplitude de l'ordre de 30 mm | Amplitude de l'ordre de 30 mm |
| 2,8 | Excursions d'environ −44 à +65 mm | Excursions d'environ −41 à +56 mm |

Sur une portion sinusoïdale centrée, l'amplitude est la moitié de l'écart entre maximum et minimum. À $2{,}8\ \mathrm{Hz}$, les crêtes du tableau incluent aussi les oscillations libres. En ajustant aux traces un sinus et un cosinus à la fréquence imposée, on estime l'amplitude forcée à environ $22\ \mathrm{mm}$ pour les deux masses.

À $0{,}1\ \mathrm{Hz}$, le gain est d'environ $-0{,}4\ \mathrm{dB}$ pour les deux masses. À $1{,}5\ \mathrm{Hz}$, le mouvement est amplifié. À $2{,}8\ \mathrm{Hz}$, l'amplitude forcée est encore largement supérieure au seuil. **La solution passive ne satisfait pas l'exigence 1.2.**

## Partie IV — Étude d'avant-projet d'une solution technique avec une commande active

Cette fois, le bras est motorisé. On dimensionne d'abord la boucle avec un couple instantané, puis on demande combien de dynamique supplémentaire de l'actionneur cette conception peut tolérer. Les boucles ouvertes à analyser ne sont pas les mêmes dans ces deux problèmes.

### Q18
> [!INDICATION]
> Isoler le bras et prendre les moments en son pivot. De quel solide sur quel solide la force de l'énoncé est-elle l'action ?

> [!INDICATION]
> Pour passer de l'arbre de sortie à l'arbre moteur, utiliser une égalité de puissances plutôt qu'une règle mémorisée sur les rapports de couple.

#### Solution

La force donnée est celle du bras sur la nacelle. Sur le bras, en B, agit donc $-F_y\vec y_0-F_z\vec z_0$. La réaction du pivot en A a un moment nul en A autour de $\vec x_0$.

L'inertie du bras étant négligée, le moment de la force en B doit être compensé par $C_s$. On développe le produit vectoriel avec $\overrightarrow{AB}=L(\cos\alpha\,\vec y_0+\sin\alpha\,\vec z_0)$.
$$\boxed{C_s=L\cos\alpha\,F_z-L\sin\alpha\,F_y.}$$
Un réducteur idéal échange de la vitesse contre du couple sans changer la puissance transmise. Comme $\omega_m=N\omega_s$, il vient $C_s=NC_m$. Si $F_y$ est négligeable,
$$\boxed{C_m\simeq L F_z\cos\alpha/N.}$$
Près de l'horizontale, $\cos\alpha\simeq1$ : on retrouve le bloc $N/L$ qui transforme le couple moteur en effort vertical sur la figure 9.

### IV.A — Choix et réglage du correcteur

### Q19
> [!INDICATION]
> Supprimer les entrées de perturbation pour étudier les pôles. Combien d'intégrations séparent le couple moteur de la position ?

#### Solution

L'effort impose l'accélération ; deux intégrations donnent la position. Le procédé du couple à la hauteur est
$$P(p)=\frac{N}{Lm_{34}p^2}.$$
Avec le retour unitaire négatif, l'équation caractéristique est $1+KP(p)=0$. Pour $K>0$ elle donne
$$p=\pm j\sqrt{\frac{KN}{Lm_{34}}}.$$
Ces pôles sont sur l'axe imaginaire. À la pulsation propre, une consigne sinusoïdale bornée excite une résonance dont l'amplitude croît au cours du temps. La stabilité entrée bornée–sortie bornée échoue donc. Pour $K<0$, il y a un pôle dans le demi-plan droit. Pour $K=0$, il reste les deux intégrateurs entre la perturbation de poids et la position. **Aucun correcteur purement proportionnel ne stabilise ce montage.**

> [!PIEGE]
> Une réponse indicielle bornée mais qui oscille indéfiniment ne constitue pas le retour à un régime permanent stable demandé ici.

### Q20
> [!INDICATION]
> À la coupure, il y a une condition sur le module de la boucle ouverte et une autre sur sa phase. Les écrire sur le produit, puis retrancher la contribution du procédé.

#### Solution

À une pulsation positive $\omega_c$, la boucle ouverte de position est $B_0=CP$. La définition de la coupure est $\lvert B_0(j\omega_c)\rvert=1$. Pour une marge de phase $\Delta\varphi$, il faut que la phase du produit y vaille $-180^\circ+\Delta\varphi$.

Or $P(j\omega_c)$ a une phase de $-180^\circ$ et un module $N/(Lm_{34}\omega_c^2)$. Le correcteur doit donc réaliser :
$$\begin{aligned}
\arg C(j\omega_c)&=\Delta\varphi,\\
\lvert C(j\omega_c)\rvert&=\frac{Lm_{34}\omega_c^2}{N}.
\end{aligned}$$
La figure B fixe la marge minimale à $45^\circ$. Pour la rapidité, la relation approchée du sujet conduit à $\omega_c\gtrsim30\ \mathrm{rad\,s^{-1}}$. On dimensionne à la limite **$\omega_c\simeq30\ \mathrm{rad\,s^{-1}}$**. Ce n'est pas une fréquence de $30\ \mathrm{Hz}$.

### Q21
> [!INDICATION]
> Dans l'argument d'un produit, additionner les arguments des facteurs du numérateur et soustraire ceux du dénominateur. Tenir compte de la multiplicité du zéro.

#### Solution

À la pulsation $\omega_c$, chaque facteur $1+jT\omega_c$ apporte l'angle $\arctan(T\omega_c)$. Le dénominateur apporte $\pi/2$ et le gain $K>0$ n'apporte aucune phase. En radians, on doit donc résoudre
$$2\arctan(T\omega_c)-\frac{\pi}{2}=\Delta\varphi.$$
Il en résulte
$$T=\frac{1}{\omega_c}\tan\!\left(\frac{\pi}{4}+\frac{\Delta\varphi}{2}\right).$$
Avec $\Delta\varphi=\pi/4$, le produit $T\omega_c$ doit valoir $\tan(3\pi/8)=1+\sqrt 2$. Finalement **$T\simeq80{,}5\ \mathrm{ms}$**.

Les constantes du PID correspondant sont $T_i=2T$ et $T_d=T/2$.

### Q22
> [!INDICATION]
> Le module de $1+jx$ n'est pas $1+x$. On peut aussi tirer parti de la forme initiale du PID : quelle est la partie réelle de sa réponse harmonique ?

#### Solution

En développant le numérateur du correcteur puis en divisant par $2jT\omega$, on obtient
$$C(j\omega)=K\left[1+\frac{j}{2}\left(T\omega-\frac{1}{T\omega}\right)\right].$$
La partie réelle vaut exactement $K$ ; à la coupure, c'est donc le module fixé en Q20 multiplié par $\cos\Delta\varphi$. Ainsi
$$K=\frac{m_{34}L\omega_c^2}{N}\cos\Delta\varphi.$$
À la masse totale maximale, le module requis est $2{,}8\times0{,}052\times30^2/100=1{,}3104$ en couple par unité de longueur. Sa projection sur l'axe réel donne **$K\simeq0{,}927\ \mathrm{N\,m}$ de consigne par mètre d'erreur**.

> [!METHODE]
> Vérifier le sens de l'influence de la charge. Pour une même rapidité, si la masse augmente, le couple nécessaire augmente : la proportionnalité de $K$ à $m_{34}$ est cohérente.

### IV.B — Spécification de l'actionneur

### Q23
> [!INDICATION]
> Ne pas chercher le transfert de la consigne de hauteur vers la hauteur. Repérer la sortie du nouveau bloc et appeler provisoirement $U$ son entrée.

> [!INDICATION]
> Dans la figure 12, écrire d'abord la relation entre couple réel, consigne de couple et $U$, puis refermer la boucle de position à consigne nulle.

#### Solution

L'entrée virtuelle sert à étudier la propagation d'un signal en coupant la branche $-\tau p$. Appelons $U$ le signal $W-(-\tau p)C_m^*$. Le sommateur au couple donne $C_m=C_m^*-U$.

Le retour de position, à consigne nulle, donne $C_m^*=-CP C_m$. On remplace $C_m$ dans cette relation.
$$C_m^*=-CP(C_m^*-U).$$
On reconnaît donc le bloc
$$\boxed{H(p)=\frac{CP}{1+CP}=\frac{NC(p)}{Lm_{34}p^2+NC(p)}.}$$
On peut vérifier le signe en refermant la nouvelle boucle : le facteur caractéristique $1-\tau pH$ multiplié par $1+CP$ redonne $1+CP(1-\tau p)$, celui du système avec l'actionneur approché.

> [!PIEGE]
> $W=0$ est la condition de fonctionnement en régulation. Elle n'autorise pas à conclure que la fonction de transfert est nulle : celle-ci décrit une relation entre signaux du schéma.

### Q24
> [!INDICATION]
> Calculer le nombre complexe correspondant au bloc de retour à une pulsation positive. Le signe « moins » fait partie de ce bloc, en plus du signe du comparateur.

#### Solution

Pour $\tau>0$ et $\omega>0$, $-\tau j\omega$ est sur l'axe imaginaire **négatif**. Sa phase est donc $-90^\circ$. Son module vaut $\tau\omega$. Quand la pulsation est multipliée par dix, le gain augmente de $20\ \mathrm{dB}$.

On peut alors tracer les deux droites pour $\tau_0=1\ \mathrm{s}$.

1. la droite de gain passant par $(1,0)$, $(10,20)$ et $(100,40)$, les abscisses étant en $\mathrm{rad\,s^{-1}}$ ;
2. la droite horizontale de phase à $-90^\circ$.

La FTBO est le **produit** $B_{\tau_0}(p)=-\tau_0pH(p)$. À chaque abscisse, on ajoute le gain du dérivateur à celui de $H$ sur la figure C et on abaisse la phase de $90^\circ$.

Par exemple, à $10\ \mathrm{rad\,s^{-1}}$, on lit environ $1{,}5\ \mathrm{dB}$ et $+3^\circ$ pour $H$. Le point de la FTBO est donc à $21{,}5\ \mathrm{dB}$ et $-87^\circ$.

Le tableau donne des points à reporter sur l'axe logarithmique. Les trois points de construction demandés sont en gras.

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

Entre ces points, l'addition se fait toujours à **la même pulsation**. Le gain de la FTBO monte jusqu'à environ $26\ \mathrm{rad\,s^{-1}}$, puis décroît. La phase reste d'abord proche de $-90^\circ$, puis la courbe descend en suivant celle de $H$ avec le décalage vertical.

### Q25
> [!INDICATION]
> Quand $\tau$ change par rapport au tracé à une seconde, lequel des deux diagrammes de la boucle ouverte change ? Dans quel sens le déplacer pour augmenter la réserve de stabilité ?

> [!INDICATION]
> Distinguer le passage au point critique et une traversée de gain unitaire avec la marge de phase exigée. Ce ne sont pas les mêmes points de lecture.

#### Solution

Appelons $G_1(\omega)$ le gain en dB de la **boucle ouverte construite en Q24**, et $\Phi(\omega)$ sa phase. Pour un autre $\tau$ :
$$\begin{aligned}
G_\tau(\omega)&=G_1(\omega)+20\log_{10}(\tau/\tau_0),\\
\Phi(\omega)&=\arg H(j\omega)-90^\circ.
\end{aligned}$$
Réduire la constante de temps abaisse donc tout le tracé de gain, sans déplacer le tracé de phase.

**Limite de stabilité.** À la pulsation $\omega_\pi$ où $\Phi=-180^\circ$, un gain de $0\ \mathrm{dB}$ fait passer la boucle par le point critique. Cette pulsation vaut environ $40\ \mathrm{rad\,s^{-1}}$ et on y lit $G_1\simeq31{,}7\ \mathrm{dB}$. La translation nécessaire donne
$$\tau_\pi=\tau_0\,10^{-G_1(\omega_\pi)/20}.$$
C'est aussi $1/(\omega_\pi\lvert H(j\omega_\pi)\rvert)$. On trouve $\tau_\pi\simeq26\ \mathrm{ms}$. En partant du modèle nominal stable, il faut **$\tau<\tau_\pi$**.

**Amortissement demandé.** Au gain unitaire, une marge de $60^\circ$ correspond à une phase de $-120^\circ$. Cette phase se lit vers $21\ \mathrm{rad\,s^{-1}}$, où le gain initial vaut environ $32{,}5\ \mathrm{dB}$. Appliquer cette seule translation donnerait $\tau\simeq24\ \mathrm{ms}$.

Le tracé translaté coupe une seconde fois $0\ \mathrm{dB}$ vers $35\ \mathrm{rad\,s^{-1}}$, avec une phase proche de $-172^\circ$, soit une marge d'environ $8^\circ$.

Toute coupure sur le flanc décroissant a une phase inférieure à celle du sommet, soit environ $-147^\circ$. Il faut donc faire passer ce sommet strictement sous $0\ \mathrm{dB}$. Vers $26\ \mathrm{rad\,s^{-1}}$, il vaut environ $33{,}7\ \mathrm{dB}$ pour $\tau_0$. On obtient la borne
$$\tau<\tau_0\,10^{-33{,}7/20}\simeq20{,}6\ \mathrm{ms}.$$
Sous cette borne, le gain reste inférieur à l'unité à toute pulsation. Le tracé ne présente alors aucune coupure à laquelle mesurer une marge de phase finie.

**On spécifie $\tau\le20\ \mathrm{ms}$** en arrondissant du côté sûr. C'est la condition la plus restrictive issue du tracé de la boucle auxiliaire.

### IV.C — Conclusion

### Q26
> [!INDICATION]
> Repérer l'origine du chronométrage et lire séparément l'instant du premier maximum et la valeur finale. Quelle exigence de la figure B n'est pas directement observable sur une réponse à la consigne ?

> [!INDICATION]
> Pour examiner le rejet du poids, introduire la perturbation au sommateur d'efforts. Elle ne parcourt pas les mêmes blocs qu'une consigne de position.

#### Solution

**Rapidité et suivi de consigne.** Sur la figure 14, l'échelon commence à $1\ \mathrm{s}$. On retranche cette date à celle du premier maximum.

| Masse de l'appareil photo (kg) | Date du premier maximum (s) | Délai après l'échelon (s) | Position finale (mm) |
|---:|---:|---:|---:|
| 0,350 | ≈ 1,076 | ≈ 0,076 | 10 |
| 1,550 | ≈ 1,10 | ≈ 0,10 | 10 |

La rapidité 2.1 est satisfaite, à la limite de lecture pour l'appareil lourd. Les oscillations s'amortissent et la valeur finale rejoint la consigne aux deux masses. Le dépassement se juge sur la hauteur du pic, tandis que 2.1 fixe un délai.

**Précision et perturbation.** En notant $E=\Delta Z^*-\Delta Z$ et $S=1/(1+CP)$, la figure 10 donne
$$E=S\left(\Delta Z^*+\frac{F_p}{m_{34}p^2}+Z_{\rm pert}\right).$$
À basse fréquence, la boucle de position possède trois intégrateurs : $S$ se comporte comme une constante fois $p^3$. Dans la boucle stable, le théorème de la valeur finale donne une erreur nulle pour une consigne constante. Pour un poids en échelon, le transfert vers l'erreur se comporte encore comme une constante fois $p$ : **le réglage intégral permet de fournir le couple permanent de compensation sans erreur de hauteur permanente**.

**Stabilité.** À la masse maximale, la marge de phase du modèle de dimensionnement vaut $45^\circ$. Diminuer la masse déplace la coupure vers les hautes pulsations, où la phase du correcteur est plus grande.

À $\omega=1/T$, la boucle nominale $CP$ a une phase de $-180^\circ$ et son module vaut $NKT^2/(Lm_{34})$. Ce module est d'environ $4{,}12$ à la masse maximale.

La frontière est atteinte en divisant le gain par ce facteur. La réserve nominale à la baisse est donc d'au moins $12{,}3\ \mathrm{dB}$ sur la plage étudiée.

Les réponses à la consigne de la figure 14 attestent la rapidité et la précision statique aux deux masses. Le calcul justifie le rejet de l'échelon de poids et les marges pour le modèle nominal. Pour vérifier les valeurs de marge avec dérivée filtrée et moteur non instantané, il faut analyser la réponse fréquentielle de la boucle équipée de ces blocs.

## Partie V — Synthèse

On change de question : une boucle peut très bien suivre un échelon en moins d'un dixième de seconde tout en suivant **trop bien** le mouvement parasite de la perche. Il faut repartir de la fonction de transfert désignée par le cahier des charges.

### Q27
> [!INDICATION]
> Reporter sur le Bode les bornes des deux bandes avec les unités de l'axe horizontal. Quelle position figure au numérateur : la position absolue ou l'écart renvoyé au comparateur ?

> [!INDICATION]
> Repérer, sur chaque courbe, le gain le plus élevé dans la bande des pas. Où se trouve-t-il si la courbe décroît sur tout cet intervalle ?

#### Solution

La conversion est $\omega=2\pi f$. On reporte sur la figure 15 les deux conditions du gabarit.

- sous $0{,}628\ \mathrm{rad\,s^{-1}}$, le gain doit rester supérieur à $-3\ \mathrm{dB}$ ;
- de $9{,}42$ à $17{,}59\ \mathrm{rad\,s^{-1}}$, **toute** la courbe doit passer sous $-16\ \mathrm{dB}$, soit un rapport d'amplitudes inférieur à $0{,}1585$.

**Solution passive.** Pour les deux masses, le gain vaut environ $0\ \mathrm{dB}$ dans la bande lente. À l'entrée de la bande des pas, il vaut déjà environ $+1$ à $+2\ \mathrm{dB}$ et augmente dans cette bande. Les résonances sont proches de $24\ \mathrm{rad\,s^{-1}}$ pour l'appareil lourd et de $31\ \mathrm{rad\,s^{-1}}$ pour l'appareil léger. **Le filtre passif transmet le mouvement lent, mais échoue à atténuer les pas pour les deux masses.**

**Solution active.** Sur les deux courbes, le gain reste au voisinage de $0\ \mathrm{dB}$ en basse fréquence. Dans la bande des pas, les gains décroissent. La valeur la plus haute se lit donc à la borne gauche de la bande.

| Masse de l'appareil photo (kg) | Gain à 9,42 rad/s (dB) | Gain à 17,59 rad/s (dB) |
|---:|---:|---:|
| 0,350 | ≈ −18 | ≈ −28 |
| 1,550 | ≈ −22 | ≈ −33 |

Les deux courbes restent sous $-16\ \mathrm{dB}$ sur tout l'intervalle. **La commande active simulée satisfait l'exigence 1.2.1 pour les deux masses.**

> [!METHODE]
> Une limite à fréquence infinie ou un gain statique ne suffit pas pour juger une bande finie. Marquer d'abord les bornes de bande ; un test à l'intérieur peut être beaucoup plus décisif que les asymptotes.

### Q28
> [!INDICATION]
> Distinguer le choix d'une solution déjà qualifiée et celui d'une architecture à développer. Quels critères sont éliminatoires et lesquels départagent ensuite les architectures ?

#### Solution

| Critère | Solution passive à ressort | Solution active motorisée |
|---|---|---|
| Performances | Soutient la charge à l'équilibre et transmet le mouvement lent. Les pas restent insuffisamment atténués pour les deux masses testées. | La simulation vérifie les deux bandes de filtrage aux deux masses testées. La réponse à la consigne vérifie la rapidité et la précision statique. |
| Encombrement | Il faut loger le parallélogramme, sa course et le ressort. | Aux éléments de guidage s'ajoutent l'actionneur, le réducteur et l'électronique. |
| Masse portée | Peu de composants supplémentaires. | La motorisation et sa source d'énergie sont à porter ou à déporter. |
| Coût | Fabrication et réglage mécaniques ; peu d'organes. | Mesure, puissance et mise au point de la régulation s'ajoutent au coût mécanique. |
| Consommation | Pas d'énergie électrique pour cette fonction ; le ressort stocke et restitue du travail. | Nécessite une alimentation, avec des besoins dépendant des mouvements et du maintien de la charge. |

**On retient la commande active** car elle seule respecte le gabarit de filtrage aux deux masses testées. La motorisation pèse sur l'encombrement, la masse, le coût et l'autonomie. Ces critères départagent les solutions une fois l'exigence de filtrage remplie.

## Bilan

Trois vérifications se transposent à d'autres sujets de S2I :

1. **En mécanique**, choisir la projection à partir des actions à éliminer. Ici, une seule direction permet d'obtenir l'équilibre puis la dynamique, même lorsque le support accélère.
2. **En validation**, ramener la spécification à l'ordonnée effectivement mesurée : une réserve de hauteur de chaque côté, une amplitude plutôt qu'un écart crête à crête, un délai mesuré depuis l'échelon. Ne pas présenter un seuil comme une mesure.
3. **En automatique**, nommer l'entrée de perturbation et la sortie avant de fermer la boucle. Le suivi d'une consigne, le rejet d'un échelon de poids et le filtrage des mouvements de la perche se vérifient avec des réponses distinctes.
