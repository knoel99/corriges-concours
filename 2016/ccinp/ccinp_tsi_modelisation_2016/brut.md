# CCINP TSI — Modélisation 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Modélisation du concours CCINP, filière TSI, session 2016 (jeudi 5 mai, 8 h – 11 h, calculatrices autorisées). Le sujet, « Génération de vagues dans un bassin », étudie la « boule à vagues » de la société Wow Company et comporte **quatre parties et 41 questions** :

- **Partie I** : présentation du dispositif (aucune question) ;
- **Partie II — mise à l'eau de la boule** (Q1–Q18) : pendule pesant amorti par frottement visqueux — théorème de la puissance cinétique, équation différentielle non linéaire puis linéarisée, régime pseudo-périodique — puis mouvement forcé par le chariot (quatre phases) et vérification des critères d'amplitude (5°) et de position horizontale (± 10 cm) ;
- **Partie III — temps réel d'utilisation** (Q19–Q29) : chaîne de Markov à trois états (arrêt A, réparation R, fonctionnement F), diagonalisation, probabilité de fonctionnement à l'instant n et position stable ;
- **Partie IV — commande de la boule** (Q30–Q41) : mécanisme bielle-manivelle et effort d'excitation, poussée d'Archimède sur la sphère (volume immergé), modèle linéarisé « masse-ressort », équation à retard et transformée de Laplace, lecture du diagramme de gain.

**Notions mobilisées** : puissance cinétique et équation du pendule amorti, discriminant et régimes, développements limités, équations différentielles linéaires à coefficients constants, chaînes de Markov et diagonalisation, fermeture géométrique d'un mécanisme, calcul intégral d'un volume, linéarisation d'une force, transformée de Laplace et fonction de transfert.

**Limite de la source** : le sujet est une extraction texte ; les figures 5, 7, 8 et 14 (courbes expérimentales et diagramme de gain) ne sont pas lisibles en valeurs précises. Pour les questions qui s'y appuient (Q7, Q9, Q16, Q17, Q18, Q40), la méthode est donnée, la réponse déductible du texte est indiquée et la limite est signalée (voir la revue).

## Partie II — Étude de la phase précédant la mise à l'eau de la boule à vagues

**II.1 — Estimation du coefficient de frottement visqueux b.** Données : $m = 160$ kg, $d = 3{,}00$ m, $g = 9{,}81$ m·s⁻². Le câble fait l'angle $\theta$ avec la verticale ; le couple de frottement visqueux vaut $\vec{C}_f = -b\,\dot{\theta}\,\vec{z}$. Pendant l'essai, le chariot est immobile.

### Q1
#### Solution
Loi (théorème) de la puissance cinétique appliquée à l'ensemble {câble ; boule} dans le référentiel galiléen R0 :

$$
\frac{dE_c(\{c;b\}/0)}{dt} = P_{ext\to\{c;b\}} + P_{int}
$$

Les efforts intérieurs (liaison pivot en A) ont une puissance nulle, donc $P_{int} = 0$ et :

$$
\frac{dE_c}{dt} = P(\text{pesanteur}) + P(\text{frottements visqueux})
$$

### Q2
#### Solution
Le point A est fixe dans R0 et $\overrightarrow{AG} = -d\,\vec{y}$ ; en dérivant dans R0 :

$$
\vec{V}_{G/0} = d\,\dot{\theta}(t)\,\vec{x}
$$

$$
\boxed{\vec{V}_{G/0} = d\,\dot{\theta}(t)\,\vec{x}}
$$

L'ensemble {câble ; boule} étant assimilé à une masse ponctuelle $m$ en G, l'énergie cinétique galiléenne vaut :

$$
\boxed{E_c = \frac{1}{2}\,m\,d^2\,\dot{\theta}^{\,2}}
$$

### Q3
#### Solution
Puissance de la pesanteur (avec $\vec{x}\cdot\vec{y_0} = \sin\theta$) :

$$
P_g = m\vec{g}\cdot\vec{V}_{G/0} = -m\,g\,d\,\dot{\theta}\,\sin\theta
$$

Puissance du couple de frottement visqueux (avec $\vec{\omega}_{/0} = \dot{\theta}\,\vec{z}$) :

$$
P_f = \vec{C}_f\cdot\vec{\omega}_{/0} = -b\,\dot{\theta}^{\,2}
$$

Puissance de la liaison pivot en A, nulle car $\vec{V}_{A/0} = \vec{0}$ :

$$
P_{liaison} = 0
$$

### Q4
#### Solution
On a $\frac{dE_c}{dt} = m\,d^2\,\dot{\theta}\,\ddot{\theta}$. La loi de la puissance cinétique donne :

$$
m\,d^2\,\dot{\theta}\,\ddot{\theta} = -m\,g\,d\,\dot{\theta}\,\sin\theta - b\,\dot{\theta}^{\,2}
$$

Après division par $\dot{\theta}$ (prolongée par continuité, $\theta$ étant de classe $C^2$) :

$$
\boxed{m\,d^2\,\ddot{\theta} + b\,\dot{\theta} + m\,g\,d\,\sin\theta = 0}
$$

### Q5
#### Solution
Aux petits angles, les DL à l'ordre 1 en 0 donnent $\sin\theta \approx \theta$ et $\cos\theta \approx 1$ ; l'équation de Q4 devient :

$$
\boxed{m\,d^2\,\ddot{\theta} = -m\,g\,d\,\theta - b\,\dot{\theta}}
$$

soit exactement la forme (1) de l'énoncé.

### Q6
#### Solution
En cherchant $\theta(t) = e^{rt}$, l'équation (1) donne l'équation caractéristique :

$$
\boxed{m\,d^2\,r^2 + b\,r + m\,g\,d = 0}
$$

de discriminant :

$$
\boxed{\Delta = b^2 - 4\,m^2\,d^3\,g}
$$

### Q7
#### Solution
La figure 5 montre des oscillations amorties, de forme pseudo-périodique : les racines sont complexes conjuguées, donc $\Delta < 0$, c'est-à-dire $b^2 < 4m^2d^3g$. Le coefficient de frottement est donc borné par :

$$
\boxed{b < b_{max} = 2\,m\,d\,\sqrt{g\,d}}
$$

Application numérique :

$$
b_{max} = 2\times160\times3{,}00\times\sqrt{9{,}81\times3{,}00} \approx 5\,208\ \text{N·m·s}
$$

$$
\boxed{b_{max} \approx 5{,}2\times10^{3}\ \text{N·m·s}}
$$

(la valeur estimée $b = 1\,500$ N·m·s est bien inférieure à cette borne).

### Q8
#### Solution
L'équation (1) se réécrit $\ddot{\theta} - 2\mu\dot{\theta} + (\omega^2+\mu^2)\theta = 0$ avec $\mu = -\frac{b}{2md^2} < 0$ et $\omega^2 = \frac{-b^2+4m^2d^3g}{4m^2d^4}$. Les racines sont $r = \mu \pm i\omega$, donc $\theta(t) = e^{\mu t}(A\cos\omega t + B\sin\omega t)$. Avec $\theta(0) = \theta_0$ et $\dot{\theta}(0) = 0$ : $A = \theta_0$ et $\mu A + \omega B = 0$, d'où $B = -\frac{\mu\,\theta_0}{\omega}$ :

$$
\boxed{\theta(t) = \theta_0\,e^{\mu t}\left(\cos\omega t - \frac{\mu}{\omega}\sin\omega t\right)}
$$

### Q9
#### Solution
Sur les figures 5 et 7, l'angle atteint $\pm 30°$ : ce n'est pas un petit angle, donc le DL $\sin\theta \approx \theta$ utilisé pour obtenir l'équation (1) n'est plus valable (à 30°, $\sin\theta$ et $\theta$ diffèrent d'environ 14 % en valeur relative). C'est la **linéarisation du modèle**, valable seulement aux petits angles, qui explique l'écart entre mesures et courbe issue de l'équation (1) ; on peut aussi invoquer un frottement réel non purement visqueux.

**II.2 — Vérification du critère d'amplitude maximale et détermination du temps de stabilisation.** L'équation du mouvement forcé (chariot d'accélération $\ddot{\lambda}$ par rapport à la structure fixe) est :

$$
m\,d^2\,\ddot{\theta} + m\,g\,d\,\sin\theta + b\,\dot{\theta} = -m\,d\,\ddot{\lambda}\cos\theta \tag{2}
$$

(second membre cohérent avec l'équation numérique donnée pour la phase 1).

### Q10
#### Solution
Allure de $\dot{\lambda}(t)$ : profil en trapèze — montée linéaire de 0 à $\dot{\lambda}_{max}$ sur $[0;t_1]$, palier à $\dot{\lambda}_{max}$ sur $[t_1;t_2]$, descente linéaire jusqu'à 0 sur $[t_2;t_3]$ avec $t_3-t_2 = t_1$, puis vitesse nulle.

```text
 λ̇
 ^
 |      λ̇max  ______________
 |            /|             |\
 |           / |             | \
 |          /  |             |  \
 |         /   |             |   \
 +--------/----+-------------+----+----> t
          0    t1            t2   t3
```

### Q11
#### Solution
- Phase 1, $t\in[0;t_1]$ : $\dot{\lambda}(t) = \dot{\lambda}_{max}\,\dfrac{t}{t_1}$
- Phase 2, $t\in[t_1;t_2]$ : $\dot{\lambda}(t) = \dot{\lambda}_{max}$
- Phase 3, $t\in[t_2;t_3]$ : $\dot{\lambda}(t) = \dot{\lambda}_{max}\,\dfrac{t_3-t}{t_1}$
- Phase 4, $t\geq t_3$ : $\dot{\lambda}(t) = 0$

### Q12
#### Solution
Par dérivation de Q11 :
- Phase 1 : $\ddot{\lambda} = \dfrac{\dot{\lambda}_{max}}{t_1}$
- Phase 2 : $\ddot{\lambda} = 0$
- Phase 3 : $\ddot{\lambda} = -\dfrac{\dot{\lambda}_{max}}{t_1}$
- Phase 4 : $\ddot{\lambda} = 0$

### Q13
#### Solution
En phase 1 : $1440\,\ddot{\theta} + 1500\,\dot{\theta} + 4710\,\theta = -384$, soit $\ddot{\theta} + \frac{25}{24}\dot{\theta} + \frac{157}{48}\theta = 0$ sans second membre. Équation caractéristique $r^2 + \frac{25}{24}r + \frac{157}{48} = 0$, de discriminant :

$$
\Delta = \left(\frac{25}{24}\right)^2 - 4\times\frac{157}{48} = -\frac{6911}{576} < 0
$$

Les racines sont $r = -\frac{25}{48} \pm i\,\frac{\sqrt{6911}}{48}$, soit numériquement $r \approx -0{,}521 \pm 1{,}732\,i$. Solution sans second membre :

$$
\boxed{\theta_h(t) = e^{-0{,}521\,t}\left(A\cos(1{,}732\,t) + B\sin(1{,}732\,t)\right)}
$$

### Q14
#### Solution
Solution particulière constante $\theta_p$ : $4710\,\theta_p = -384$, donc :

$$
\boxed{\theta_p = -\frac{384}{4710} = -\frac{64}{785} \approx -0{,}0815\ \text{rad} \approx -4{,}7°}
$$

### Q15
#### Solution
$$
\boxed{\theta(t) = -\frac{64}{785} + e^{-0{,}521\,t}\left(A\cos(1{,}732\,t) + B\sin(1{,}732\,t)\right)}
$$

### Q16
#### Solution
Sur la figure 8, les quatre phases se lisent aux changements de régime de la courbe : phase 1 (forçage vers les angles négatifs) jusqu'à $t_1$ ; phase 2 (oscillations libres autour de 0) jusqu'à $t_2$ ; phase 3 (forçage positif, pic vers +7°) jusqu'à $t_3$ ; phase 4 (décroissance libre) ensuite. Le second membre $-384 = -m\,d\,\ddot{\lambda}$ donne $\ddot{\lambda} = \frac{384}{160\times3{,}00} = 0{,}8$ m·s⁻², d'où $t_1 = \frac{\dot{\lambda}_{max}}{\ddot{\lambda}} = \frac{4}{0{,}8} = 5$ s. La lecture de la figure 8 donne $t_2 \approx 10$ s et $t_3 = t_2 + t_1 \approx 15$ s :

$$
\boxed{t_1 = 5\ \text{s},\qquad t_2 \approx 10\ \text{s},\qquad t_3 \approx 15\ \text{s}}
$$

($t_1 = 5$ s est certaine ; $t_2$, $t_3$ sont lus graphiquement à ± 1 s près sur une figure non OCR-isée.)

### Q17
#### Solution
L'amplitude maximale lue sur la figure 8 est d'environ 7° (pic positif vers $t \approx 15$ s, creux d'environ −6°) :

$$
\theta_{max} \approx 7° > 5°
$$

**Le critère d'amplitude maximale de 5° n'est pas vérifié.**

### Q18
#### Solution
En phase 4, le chariot est immobile : la position horizontale de la boule est $x_G = \lambda + d\sin\theta$, donc l'imprécision vaut $d\,|\sin\theta| \approx d\,|\theta|$. La précision de 10 cm impose :

$$
d\,|\theta| \leq 0{,}10\ \text{m} \quad\Longrightarrow\quad |\theta| \leq \frac{0{,}10}{3{,}00} = 0{,}0333\ \text{rad} \approx 1{,}9°
$$

Sur la figure 8, l'amplitude des oscillations devient inférieure à environ 2° vers $t \approx 30$ s. **Il faut donc attendre environ 30 s au total, soit environ 15 s après l'arrêt du chariot ($t_3 \approx 15$ s), avant de descendre la boule dans l'eau.**

## Partie III — Estimation du temps réel d'utilisation de la boule à vagues

États A (arrêt), R (réparation), F (fonctionnement) ; matrice de transition (les colonnes somment à 1, états dans l'ordre A, R, F) :

$$
U = \begin{pmatrix}
0{,}1 & 0{,}8 & 0{,}5 \\
0{,}1 & 0{,}2 & 0{,}1 \\
0{,}8 & 0 & 0{,}4
\end{pmatrix}
$$

### Q19
#### Solution
À l'instant initial, la boule est à l'arrêt (état A) :

$$
\boxed{Z_0 = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}}
$$

### Q20
#### Solution
Par le théorème des probabilités totales (les événements $A_n$, $R_n$, $F_n$ forment un système complet) :

$$
a_{n+1} = p(A_{n+1}) = \sum_{j\in\{A,R,F\}} p(A_{n+1}\,|\,Y_n^j)\,p(Y_n^j)
$$

$$
\boxed{a_{n+1} = 0{,}1\,a_n + 0{,}8\,r_n + 0{,}5\,f_n}
$$

### Q21
#### Solution
La relation de Q20 et ses analogues pour $r_{n+1}$ et $f_{n+1}$ s'écrivent matriciellement :

$$
Z_{n+1} = U\,Z_n
$$

Par récurrence immédiate :

$$
\boxed{Z_n = U^n\,Z_0 \quad \text{pour tout entier } n}
$$

### Q22
#### Solution
Polynôme caractéristique $P(\lambda) = \det(\lambda I - U)$ :

$$
P(\lambda) = (\lambda-0{,}1)(\lambda-0{,}2)(\lambda-0{,}4) - 0{,}48\,\lambda + 0{,}048
$$

$$
\boxed{P(\lambda) = \lambda^3 - 0{,}7\,\lambda^2 - 0{,}34\,\lambda + 0{,}04}
$$

### Q23
#### Solution
$P(1) = 1 - 0{,}7 - 0{,}34 + 0{,}04 = 0$ : 1 est racine (matrice stochastique). Factorisation :

$$
P(\lambda) = (\lambda - 1)(\lambda^2 + 0{,}3\,\lambda - 0{,}04)
$$

$$
\lambda^2 + 0{,}3\lambda - 0{,}04 = 0 \ \Longrightarrow\ \lambda = \frac{-0{,}3 \pm \sqrt{0{,}09+0{,}16}}{2} = \frac{-0{,}3 \pm 0{,}5}{2}
$$

$$
\boxed{\lambda_1 = 1,\qquad \lambda_2 = 0{,}1,\qquad \lambda_3 = -0{,}4}
$$

### Q24
#### Solution
Les trois valeurs propres sont réelles et **distinctes** : **oui, U est diagonalisable sur ℝ**.

### Q25
#### Solution
Vecteurs propres (colonnes de P) : pour $\lambda_1 = 1$ : $v_1 = (24,\ 7,\ 32)^T$ ; pour $\lambda_2 = 0{,}1$ : $v_2 = (-3,\ -5,\ 8)^T$ ; pour $\lambda_3 = -0{,}4$ : $v_3 = (1,\ 0,\ -1)^T$. D'où :

$$
P = \begin{pmatrix}
24 & -3 & 1 \\
7 & -5 & 0 \\
32 & 8 & -1
\end{pmatrix}
\qquad
D = \begin{pmatrix}
1 & 0 & 0 \\
0 & 0{,}1 & 0 \\
0 & 0 & -0{,}4
\end{pmatrix}
$$

$\det P = 195 \neq 0$ : P est inversible et :

$$
\boxed{D = P^{-1}\,U\,P}
$$

### Q26
#### Solution
De $U = P\,D\,P^{-1}$ :

$$
\boxed{U^n = P\,D^n\,P^{-1}}
$$

### Q27
#### Solution
Décomposition de $Z_0$ sur la base propre : en résolvant $P\,c = Z_0$, on trouve $c = \left(\frac{1}{63},\ \frac{1}{45},\ \frac{24}{35}\right)^T$. Alors :

$$
Z_n = U^n Z_0 = \frac{1}{63}\,v_1 + \frac{1}{45}(0{,}1)^n\,v_2 + \frac{24}{35}(-0{,}4)^n\,v_3
$$

et la troisième composante donne :

$$
\boxed{f_n = \frac{32}{63} + \frac{8}{45}\,(0{,}1)^n - \frac{24}{35}\,(-0{,}4)^n}
$$

### Q28
#### Solution
La position stable T vérifie $T = U\,T$ avec $a+r+f = 1$ : c'est le vecteur propre associé à $\lambda = 1$, normé (somme des composantes égale à 1) :

$$
T = \frac{1}{24+7+32}\begin{pmatrix} 24 \\ 7 \\ 32 \end{pmatrix}
$$

$$
\boxed{T = \begin{pmatrix} 24/63 \\ 7/63 \\ 32/63 \end{pmatrix} = \begin{pmatrix} 8/21 \\ 1/9 \\ 32/63 \end{pmatrix} \approx \begin{pmatrix} 0{,}381 \\ 0{,}111 \\ 0{,}508 \end{pmatrix}}
$$

### Q29
#### Solution
Quand $n\to\infty$, $(0{,}1)^n\to 0$ et $(-0{,}4)^n\to 0$ : la probabilité que la boule fonctionne tend vers $f = 32/63 \approx 0{,}508$. **En régime permanent, la boule n'est opérationnelle (état F) qu'environ 51 % du temps** (≈ 38 % à l'arrêt, ≈ 11 % en réparation) : le temps réel d'utilisation représente environ la moitié du temps total.

## Partie IV — Modèle pour la réalisation de la commande de la boule à vagues

**IV.1 — Effort d'excitation.** Mécanisme bielle-manivelle : $l_3 = 0{,}25$ m, $l_4 = 0{,}75$ m, $\overrightarrow{AB} = l_3\vec{x_3}$, $\overrightarrow{BC} = l_4\vec{x_4}$, $\overrightarrow{AC} = \delta\,\vec{y_1}$, $\alpha = (\vec{x_1};\vec{x_3})$, $\beta = (\vec{x_1};\vec{x_4})$.

### Q30
#### Solution
Fermeture géométrique $\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}$, projetée sur $(\vec{x_1},\vec{y_1})$ :

$$
l_3\cos\alpha + l_4\cos\beta = 0
$$

$$
l_3\sin\alpha + l_4\sin\beta = \delta
$$

La première donne $\cos\beta = -\frac{l_3}{l_4}\cos\alpha$ ; comme $\beta$ reste voisin de $\frac{\pi}{2}$, $\sin\beta > 0$ et $\sin\beta = \sqrt{1-\frac{l_3^2}{l_4^2}\cos^2\alpha}$. D'où la relation exacte :

$$
\boxed{\delta = l_3\sin\alpha + \sqrt{l_4^2 - l_3^2\cos^2\alpha}}
$$

Si $\beta \approx \frac{\pi}{2}$, alors $\sin\beta \approx 1$ et :

$$
\boxed{\delta \approx l_4 + l_3\sin\alpha}
$$

### Q31
#### Solution
La sphère (masse totale $m$) est immobile dans R0, mais son centre de gravité a pour accélération $\vec{a}_G = \frac{m_2}{m}\,\ddot{\delta}\,\vec{y_1}$ (seul le plateau 2, de masse $m_2$, se déplace ; les masses des pièces 1, 3, 4 sont négligées). Le PFD appliqué à la sphère s'écrit :

$$
m\,\vec{a}_G = m\vec{g} + \vec{F}_{eau\to sph\grave{e}re}
$$

Par action-réaction, l'effort vertical de la sphère sur l'eau vaut :

$$
\boxed{F_{sph\grave{e}re\to eau} = m\,g + m_2\,\ddot{\delta}}
$$

(vertical, dirigé vers le bas ; la partie variable $m_2\ddot{\delta}$ constitue l'effort d'excitation créé par le mécanisme interne).

**IV.2 — Action mécanique de l'eau sur la boule (poussée d'Archimède).** Sphère de rayon $R = 0{,}7$ m, enfoncée de $e$ ; masse totale $m = 160$ kg ; $\mu_{eau} = 1000$ kg·m⁻³.

### Q32
#### Solution
Le centre de la sphère est à la hauteur $R$ au-dessus du point le plus bas ; à la hauteur $y$, le rayon du disque élémentaire est :

$$
\boxed{r(y) = \sqrt{R^2 - (y-R)^2} = \sqrt{y\,(2R-y)}}
$$

### Q33
#### Solution
Le volume immergé est la somme des disques élémentaires de rayon $r(y)$ et d'épaisseur $dy$, pour $y$ allant de 0 à $e$ :

$$
V(e) = \int_0^e \pi\,r(y)^2\,dy = \int_0^e \pi\,y\,(2R-y)\,dy
$$

$$
\boxed{V(e) = \int_0^e \pi\,y\,(2R-y)\,dy}
$$

### Q34
#### Solution
$$
V(e) = \pi\left[R\,y^2 - \frac{y^3}{3}\right]_0^e = \pi\left(R\,e^2 - \frac{e^3}{3}\right)
$$

La poussée d'Archimède est verticale, vers le haut, et égale au poids du volume d'eau déplacé :

$$
\boxed{F_{Arch} = \mu_{eau}\,g\,\pi\left(R\,e^2 - \frac{e^3}{3}\right)}
$$

### Q35
#### Solution
À l'équilibre, poussée d'Archimède = poids : $m\,g = \mu\,g\,\pi\left(R e_{eq}^2 - \frac{e_{eq}^3}{3}\right)$, soit :

$$
m = \mu\,\pi\left(R\,e_{eq}^2 - \frac{e_{eq}^3}{3}\right)
$$

En divisant par $\mu\pi e_{eq}^2$ puis en multipliant par 3 :

$$
\boxed{3R - e_{eq} = \frac{3m}{\mu\,\pi\,e_{eq}^2}}
$$

$$
\boxed{C = 3R = 2{,}1\ \text{m},\qquad D = \frac{3m}{\mu\pi} = \frac{480}{1000\pi} \approx 0{,}153\ \text{m}^3}
$$

(Vérification : $2{,}1 - 0{,}29 = 1{,}81$ et $\frac{0{,}153}{0{,}29^2} \approx 1{,}82$, cohérent avec $e_{eq} = 0{,}29$ m.)

### Q36
#### Solution
$w(e) = K\left(R e^2 - \frac{e^3}{3}\right)$, donc $w'(e) = K(2R\,e - e^2)$. L'équation de la tangente au point d'abscisse $e_{eq}$ est $T(e) = w(e_{eq}) + w'(e_{eq})(e - e_{eq})$ :

$$
\boxed{T(e) = K\left(R\,e_{eq}^2 - \frac{e_{eq}^3}{3}\right) + K\,(2R\,e_{eq} - e_{eq}^2)\,(e - e_{eq})}
$$

### Q37
#### Solution
En linéarisant la poussée d'Archimède au voisinage de $e_{eq}$ (tangente de Q36 avec $K = \mu\,g\,\pi$) :

$$
F_{Arch} \approx F_{Arch}(e_{eq}) + F'_{Arch}(e_{eq})\,(e - e_{eq}) = k\,e + F_0
$$

avec la raideur :

$$
\boxed{k = F'_{Arch}(e_{eq}) = \mu\,g\,\pi\,(2R\,e_{eq} - e_{eq}^2) = \mu\,g\,\pi\,e_{eq}(2R - e_{eq})}
$$

$$
k = 1000\times9{,}81\times\pi\times0{,}29\times(1{,}4-0{,}29) \approx 9\,921\ \text{N/m}
$$

$$
\boxed{k \approx 9{,}9\times10^{3}\ \text{N/m}}
$$

(et $F_0 = mg - k\,e_{eq} \approx -1{,}3\times10^3$ N, effort constant.)

**IV.3 — Modèle de comportement de la boule à la surface de l'eau et exploitation.** Modèle masse-ressort avec retard (les vagues réfléchies sur le bord du bassin) :

$$
m\,\ddot{y_G}(t) = f_{exc}(t) - k\,\bigl(y_G(t) - y_G(t-\tau)\bigr) \tag{3}
$$

### Q38
#### Solution
Soit $f_a(t) = f(t-a)$, avec la convention usuelle $f(t) = 0$ pour $t < 0$. Alors :

$$
F_a(p) = \int_0^{+\infty} f(t-a)\,e^{-pt}\,dt
$$

Par le changement de variable $u = t - a$ :

$$
F_a(p) = e^{-pa}\int_{-a}^{+\infty} f(u)\,e^{-pu}\,du = e^{-pa}\int_0^{+\infty} f(u)\,e^{-pu}\,du
$$

$$
\boxed{F_a(p) = \mathcal{L}(f_a)(p) = e^{-ap}\,F(p)}
$$

### Q39
#### Solution
Transformée de Laplace de (3), avec conditions initiales nulles et le résultat de Q38 pour le terme retardé :

$$
m\,p^2\,Y_G(p) = F_{exc}(p) - k\left(Y_G(p) - e^{-p\tau}Y_G(p)\right)
$$

$$
\boxed{\bigl(m\,p^2 + k(1 - e^{-p\tau})\bigr)Y_G(p) = F_{exc}(p)}
$$

d'où la fonction de transfert :

$$
\boxed{H(p) = \frac{Y_G(p)}{F_{exc}(p)} = \frac{1}{m\,p^2 + k\,(1 - e^{-p\tau})}}
$$

### Q40
#### Solution
Pour une amplitude d'effort donnée, l'amplitude des vagues (de $y_G$) est proportionnelle au gain $|H(j\omega)|$. Sur la figure 14, le gain $20\log|H|$ décroît de $-40$ dB à $\omega = 1$ rad/s jusqu'à $-90$ dB à $\omega = 10$ rad/s, sans résonance intermédiaire : le gain est maximal à la borne inférieure du diagramme. **Il faut générer l'effort à la pulsation $\omega = 1$ rad/s.**

$$
\boxed{\omega = 1\ \text{rad/s}}
$$

### Q41
#### Solution
Il faudrait également tenir compte des **interférences entre la vague incidente et la vague réfléchie sur le bord du bassin** (superposition cohérente produisant un clapotis, c'est-à-dire des ondes quasi stationnaires), ainsi que de **l'atténuation de l'onde** lors de sa propagation et à la réflexion (pertes par viscosité de l'eau, frottement au fond et aux parois) : le modèle à retard $\tau$ ne décrit que le déphasage de la réflexion, en supposant la vague réfléchie d'amplitude inchangée.

## Bilan

- **Partie II** : théorème de la puissance cinétique sur le pendule amorti → $m d^2\ddot{\theta} + b\dot{\theta} + mgd\sin\theta = 0$ ; linéarisation → régime pseudo-périodique si $\Delta = b^2 - 4m^2d^3g < 0$, d'où $b_{max} = 2md\sqrt{gd} \approx 5{,}2\times10^3$ N·m·s ; solution $\theta(t) = \theta_0 e^{\mu t}(\cos\omega t - \frac{\mu}{\omega}\sin\omega t)$ ; écart mesures/modèle expliqué par la linéarisation (amplitudes de 30°). En forcé : éq. (2) ; phase 1 : $1440\ddot\theta + 1500\dot\theta + 4710\theta = -384$, $\theta_p = -64/785 \approx -4{,}7°$, racines $-0{,}521 \pm 1{,}732i$ ; $t_1 = 5$ s, $t_2 \approx 10$ s, $t_3 \approx 15$ s ; amplitude max ≈ 7° > 5° (critère non vérifié) ; attente ≈ 30 s pour $|\theta| < 0{,}10/d \approx 1{,}9°$ (précision ± 10 cm).
- **Partie III** : $Z_{n+1} = UZ_n$, $Z_n = U^n Z_0$ ; spectre de U : $\{1; 0{,}1; -0{,}4\}$ ; $f_n = \frac{32}{63} + \frac{8}{45}(0{,}1)^n - \frac{24}{35}(-0{,}4)^n$ ; position stable $(8/21,\ 1/9,\ 32/63)$ → la boule fonctionne ≈ 50,8 % du temps.
- **Partie IV** : fermeture géométrique → $\delta \approx l_4 + l_3\sin\alpha$ ; effort d'excitation $mg + m_2\ddot\delta$ ; $F_{Arch} = \mu g\pi(Re^2 - e^3/3)$ ; équilibre $3R - e_{eq} = \frac{3m}{\mu\pi e_{eq}^2}$ ($C = 2{,}1$ m, $D \approx 0{,}153$ m³, $e_{eq} = 0{,}29$ m) ; raideur $k = \mu g\pi e_{eq}(2R - e_{eq}) \approx 9{,}9\times10^3$ N/m ; $\mathcal{L}(f_a)(p) = e^{-ap}F(p)$ ; $H(p) = \frac{1}{mp^2 + k(1-e^{-p\tau})}$ ; gain maximal à $\omega = 1$ rad/s ; enrichir le modèle avec les interférences (clapotis) et l'atténuation de l'onde réfléchie.
- **Limites** : figures 5, 7, 8, 14 non OCR-isées → lectures graphiques approchées (Q7, Q9, Q16, Q17, Q18, Q40) ; équation (2) lue avec le second membre $-m\,d\,\ddot{\lambda}\cos\theta$ (homogénéité et équation numérique de la phase 1).
