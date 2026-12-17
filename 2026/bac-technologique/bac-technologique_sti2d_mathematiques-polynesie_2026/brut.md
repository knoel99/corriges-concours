# Bac technologique STI2D — Physique-chimie et mathématiques — Polynésie 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a62ebfa045309f44e5aac1182690ebd116a0fc78#diff-697d8c1170f435fee36c889970d20997db98ea98dcb5aa7bb306b772436b2a8b) |

## Présentation du sujet

L’épreuve de spécialité de physique-chimie et mathématiques dure trois heures et vaut 20 points. La calculatrice est autorisée dans les conditions précisées sur le sujet. Les quatre exercices portent sur le décollage d’un hélicoptère, une mesure de débit par ultrasons, trois questions indépendantes de mathématiques et l’altération de cours d’eau en Alaska.

## Exercice 1 (4 points) — Hélicoptère et vitesse du son

### Étude des conditions de décollage

### Q1

#### Solution

Au début du décollage, l’hélicoptère accélère vers le haut. Sur un axe vertical orienté vers le haut, le principe fondamental de la dynamique donne, en notant $P$ la valeur du poids et $F_P$ celle de la portance,

$$
F_P-P=ma_z.
$$

La portance est dirigée vers le haut et sa valeur est supérieure à celle du poids, dirigé vers le bas. Le document 1 montre ces deux caractéristiques dans la **représentation A**.

### Q2

#### Solution

D’après le bilan des forces, il y a décollage si $F_P>P$. On calcule le poids par $P=mg$.

$$
P=(3{,}60\times10^3\,\mathrm{kg})\times(9{,}81\,\mathrm{m}\cdot\mathrm{s}^{-2}).
$$

$$
P=35\,316\,\mathrm{N}.
$$

**La portance doit dépasser le poids, dont la valeur arrondie est $35{,}3\times10^3\,\mathrm{N}$.**

### Étude de la vitesse de rotation du rotor

### Q3

#### Solution

Les solutions de l’équation différentielle sont de la forme suivante, où $C$ est une constante réelle.

$$
y(t)=Ce^{-0{,}028t}+\frac{18{,}48}{0{,}028}.
$$

Le quotient vaut $660$. La condition initiale impose $C+660=0$. On obtient donc l’unique solution cherchée.

$$
\boxed{\omega(t)=-660e^{-0{,}028t}+660}
$$

### Q4

#### Solution

Lorsque $t$ tend vers $+\infty$, l’exposant $-0{,}028t$ tend vers $-\infty$ et l’exponentielle tend vers $0$. La vitesse limite du moteur est donc

$$
\boxed{\lim_{t\to+\infty}\omega(t)=660\,\mathrm{rad}\cdot\mathrm{s}^{-1}}.
$$

### Q5

#### Solution

La vitesse de rotation du rotor vaut un vingtième de celle du moteur. Sa valeur limite s’obtient par le même rapport.

$$
\omega_{\mathrm{rotor,max}}=\frac{\omega_{\mathrm{moteur,max}}}{20}.
$$

$$
\boxed{\omega_{\mathrm{rotor,max}}=33\,\mathrm{rad}\cdot\mathrm{s}^{-1}}
$$

Le plateau du document 2 correspond à cette valeur.

### Q6

#### Solution

L’extrémité d’une pale décrit un cercle de rayon $R$. Sa vitesse maximale est donnée par

$$
v_{\mathrm{max}}=R\,\omega_{\mathrm{rotor,max}}.
$$

$$
v_{\mathrm{max}}=(5\,\mathrm{m})\times(33\,\mathrm{rad}\cdot\mathrm{s}^{-1}).
$$

$$
\boxed{v_{\mathrm{max}}=165\,\mathrm{m}\cdot\mathrm{s}^{-1}}
$$

### Q7

#### Solution

La valeur maximale de $165\,\mathrm{m}\cdot\mathrm{s}^{-1}$ est inférieure à la vitesse du son de $344\,\mathrm{m}\cdot\mathrm{s}^{-1}$ à $20\,^{\circ}\mathrm{C}$. **La règle de sécurité est respectée à tout instant dans les conditions du sujet.**

## Exercice 2 (5 points) — Un débitmètre défectueux ?

### Étude de la propagation des ondes ultrasonores dans l’air

### Q1

#### Solution

Deux maxima successifs du signal du document 3 sont espacés de cinq divisions horizontales. En multipliant ce nombre par la sensibilité horizontale, on obtient

$$
T\simeq 5\times 5\,\mu\mathrm{s}.
$$

$$
\boxed{T\simeq 25\,\mu\mathrm{s}}
$$

### Q2

#### Solution

La fréquence est l’inverse de la période exprimée en secondes.

$$
f=\frac{1}{T}.
$$

$$
f\simeq\frac{1}{25\times10^{-6}\,\mathrm{s}}.
$$

$$
\boxed{f\simeq40\,\mathrm{kHz}}
$$

### Q3

#### Solution

Le document 4 situe les ultrasons au-delà de $20\,\mathrm{kHz}$. La fréquence trouvée, environ $40\,\mathrm{kHz}$, dépasse cette valeur. **L’onde est ultrasonore.**

### Q4

#### Solution

Le récepteur $R_2$ est plus éloigné de l’émetteur que $R_1$ de $d=0{,}40\,\mathrm{m}$. Sur le document 6, les zones d’amplitude maximale des deux salves sont séparées d’environ cinq divisions. Le retard vaut donc

$$
t_0\simeq 5\times250\,\mu\mathrm{s}.
$$

$$
t_0\simeq1{,}25\times10^{-3}\,\mathrm{s}.
$$

La vitesse de propagation s’obtient en divisant la distance supplémentaire parcourue par le retard.

$$
v_1=\frac{d}{t_0}.
$$

$$
v_1\simeq\frac{0{,}40\,\mathrm{m}}{1{,}25\times10^{-3}\,\mathrm{s}}.
$$

$$
\boxed{v_1\simeq3{,}2\times10^2\,\mathrm{m}\cdot\mathrm{s}^{-1}}
$$

### Q5

#### Solution

La vitesse est d’environ $320\,\mathrm{m}\cdot\mathrm{s}^{-1}$ dans l’air et vaut $1480\,\mathrm{m}\cdot\mathrm{s}^{-1}$ dans l’eau à $20\,^{\circ}\mathrm{C}$. **Elle dépend du milieu de propagation et elle est ici plus élevée dans l’eau.**

### Étude de la fiabilité du débitmètre

### Q6

#### Solution

La relation fournie donne

$$
v_{\mathrm{eau}}=\frac{\Delta t\,v^2}{2L}.
$$

Avec $L=1{,}30\,\mathrm{m}$ et $\Delta t=1{,}60\times10^{-6}\,\mathrm{s}$, on obtient

$$
v_{\mathrm{eau}}=\frac{(1{,}60\times10^{-6}\,\mathrm{s})(1480\,\mathrm{m}\cdot\mathrm{s}^{-1})^2}{2\times1{,}30\,\mathrm{m}}.
$$

$$
\boxed{v_{\mathrm{eau}}\simeq1{,}35\,\mathrm{m}\cdot\mathrm{s}^{-1}}
$$

### Q7

#### Solution

En notant $v_{\mathrm{existant}}$ la valeur indiquée par le débitmètre à vérifier, l’écart absolu est

$$
\Delta v=\lvert v_{\mathrm{eau}}-v_{\mathrm{existant}}\rvert.
$$

$$
\Delta v\simeq\lvert1{,}35-1{,}15\rvert\,\mathrm{m}\cdot\mathrm{s}^{-1}.
$$

$$
\Delta v\simeq0{,}20\,\mathrm{m}\cdot\mathrm{s}^{-1}.
$$

Cet écart dépasse la tolérance de $0{,}01\,\mathrm{m}\cdot\mathrm{s}^{-1}$. Le débitmètre existant sous-estime la vitesse d’écoulement. **Il est jugé défectueux selon le critère de tolérance.**

## Exercice 3 (4 points) — Mathématiques

### Q1

#### Solution

**a.** Pour tout $t\in\mathbb{R}$, on dérive l’expression de $F$.

$$
\begin{aligned}
F'(t)&=-2{,}5\times(-2)e^{-2t}+3 \\
F'(t)&=5e^{-2t}+3
\end{aligned}
$$

On a $F'(t)=f(t)$ pour tout réel $t$. **La fonction $F$ est une primitive de $f$ sur $\mathbb{R}$.**

**b.** On évalue la primitive aux deux bornes.

$$
\begin{aligned}
F(0)&=-2{,}5 \\
F(-2)&=-2{,}5e^4-6
\end{aligned}
$$

$$
\begin{aligned}
I&=F(0)-F(-2) \\
I&=-2{,}5-(-2{,}5e^4-6)
\end{aligned}
$$

$$
\boxed{I=3{,}5+2{,}5e^4}
$$

### Q2

#### Solution

**a.** Pour tout $x\in\mathbb{R}$,

$$
g'(x)=6e^{3x}.
$$

L’exponentielle est strictement positive. Ainsi, **$g'(x)>0$ pour tout réel $x$**.

**b.** Le signe de la dérivée montre que **$g$ est strictement croissante sur $\mathbb{R}$**.

**c.** On isole l’exponentielle dans l’équation $g(x)=0$, puis on applique le logarithme népérien aux deux membres positifs. On obtient successivement les équations équivalentes

$$
\begin{aligned}
2e^{3x}&=16 \\
e^{3x}&=8 \\
3x&=\ln 8 \\
x&=\frac{\ln 8}{3}.
\end{aligned}
$$

Comme $8=2^3$, la solution est

$$
\boxed{x=\ln 2}.
$$

### Q3

#### Solution

**a.** En utilisant l’écriture exponentielle de $-2$, on obtient

$$
\begin{aligned}
(-2)z_B&=(2e^{i\pi})(2e^{i\frac{2\pi}{3}}) \\
(-2)z_B&=4e^{i(\pi+\frac{2\pi}{3})} \\
(-2)z_B&=4e^{i\frac{5\pi}{3}}.
\end{aligned}
$$

C’est l’affixe de $A$, d’où

$$
\boxed{z_A=-2z_B}.
$$

**b. Proposition 2.**

## Exercice 4 (7 points) — Seulement un changement de couleur ?

### Étude du changement de couleur des cours d’eau

### Q1

#### Solution

D’après le document 8, les ions $\mathrm{Fe}^{2+}$ proviennent de **la pyrite, de formule $\mathrm{FeS_2}$**.

### Q2

#### Solution

**Un réducteur est une espèce chimique susceptible de céder un ou plusieurs électrons.**

### Q3

#### Solution

L’ion fer(II) cède un électron et devient un ion fer(III).

$$
\boxed{\mathrm{Fe}^{2+}(\mathrm{aq})\longrightarrow\mathrm{Fe}^{3+}(\mathrm{aq})+\mathrm{e}^{-}}
$$

### Q4

#### Solution

On multiplie par quatre la demi-équation d’oxydation du fer(II) pour obtenir les quatre électrons consommés par le dioxygène.

$$
4\,\mathrm{Fe}^{2+}(\mathrm{aq})\longrightarrow4\,\mathrm{Fe}^{3+}(\mathrm{aq})+4\,\mathrm{e}^{-}
$$

En additionnant cette demi-équation et celle de réduction du dioxygène, puis en simplifiant les électrons, on retrouve l’équation demandée.

$$
\boxed{4\,\mathrm{Fe}^{2+}(\mathrm{aq})+\mathrm{O_2}(\mathrm{g})+4\,\mathrm{H}^{+}(\mathrm{aq})\longrightarrow4\,\mathrm{Fe}^{3+}(\mathrm{aq})+2\,\mathrm{H_2O}(\mathrm{l})}
$$

### Q5

#### Solution

Les trois atomes d’oxygène du précipité imposent trois molécules d’eau à gauche. Il reste trois atomes d’hydrogène à placer à droite sous forme d’ions $\mathrm{H}^{+}$. La charge totale est de $+3$ dans chaque membre.

$$
\boxed{\mathrm{Fe}^{3+}(\mathrm{aq})+3\,\mathrm{H_2O}(\mathrm{l})\longrightarrow\mathrm{Fe(OH)_3}(\mathrm{s})+3\,\mathrm{H}^{+}(\mathrm{aq})}
$$

### Q6

#### Solution

D’après le document 9, le précipité $\mathrm{Fe(OH)_3}$ est orange. **Il donne une couleur orange aux cours d’eau altérés.**

### Effet d’une eau altérée sur les saumons

### Q7

#### Solution

L’acide sulfurique concentré est corrosif. Le **pictogramme B** représente des liquides attaquant une main et un métal.

### Q8

#### Solution

Le pH se calcule avec la valeur numérique de $[\mathrm{H_3O^+}]$ exprimée en $\mathrm{mol}\cdot\mathrm{L}^{-1}$.

$$
\mathrm{pH}=-\log_{10}[\mathrm{H_3O^+}].
$$

$$
\mathrm{pH}=-\log_{10}(2{,}5\times10^{-3}).
$$

$$
\boxed{\mathrm{pH}\simeq2{,}60}
$$

### Q9

#### Solution

Le document 11 indique un pH de $7{,}4$ pour la rivière altérée. Cette valeur appartient à la zone « Bonne santé » du document 12. **Le pH de cette eau est compatible avec la bonne santé des saumons.**

### Q10

#### Solution

La concentration en masse des ions sulfate est le produit de leur concentration en quantité de matière par leur masse molaire.

$$
C_m=CM.
$$

Pour la rivière altérée, le document 11 donne $C=2{,}9\times10^{-3}\,\mathrm{mol}\cdot\mathrm{L}^{-1}$.

$$
C_m=(2{,}9\times10^{-3}\,\mathrm{mol}\cdot\mathrm{L}^{-1})(96{,}1\,\mathrm{g}\cdot\mathrm{mol}^{-1}).
$$

$$
C_m=0{,}27869\,\mathrm{g}\cdot\mathrm{L}^{-1}.
$$

$$
\boxed{C_m\simeq2{,}8\times10^2\,\mathrm{mg}\cdot\mathrm{L}^{-1}}
$$

Cette valeur dépasse $128\,\mathrm{mg}\cdot\mathrm{L}^{-1}$. **La concentration en ions sulfate de la rivière altérée est défavorable au développement des saumons.**

## Bilan

Le rotor tend vers $33\,\mathrm{rad}\cdot\mathrm{s}^{-1}$ et l’extrémité d’une pale reste sous la vitesse du son. Le débitmètre existant donne une mesure hors tolérance.

L’exercice de mathématiques donne $I=3{,}5+2{,}5e^4$, une fonction $g$ strictement croissante qui s’annule en $\ln 2$ et une homothétie de rapport $-2$. Dans la rivière altérée, le pH se situe dans la zone favorable aux saumons et la concentration en ions sulfate dépasse le seuil préconisé.
