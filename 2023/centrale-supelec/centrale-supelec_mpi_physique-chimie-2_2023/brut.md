# Centrale-Supélec MPI — Physique-chimie 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/77232e1086b1b4914d9d958c810cdff21b060e16#diff-f9c403668a2002bebd8700dbacb0ddbd60b967be0452bc63db9edce2f45bac63) |

## Présentation du sujet

L'épreuve « Les téléphones portables » dure 4 heures, calculatrice autorisée. Ses 45 questions portent sur le module photographique (Q1–Q10), la mesure du pas des pixels de l'écran (Q11–Q26), la batterie lithium-ion (Q27–Q32) et un congélateur d'essai (Q33–Q45).

## Partie I — Étude du module photographique d'un smartphone

**I.A — Étude du capteur de l'appareil photographique**

### Q1
#### Solution

La diagonale vaut $d=(25{,}4/3)\,\mathrm{mm}$. Comme les pixels sont carrés, les côtés du capteur sont dans le rapport $4/3$. Par Pythagore, la longueur est $L=4d/5$, soit **$6{,}77\,\mathrm{mm}$**, et la largeur est $\ell=3d/5$, soit **$5{,}08\,\mathrm{mm}$**. Le côté d'un pixel vaut donc

$$\boxed{b=\frac{L}{4000}\simeq 1{,}69\,\mu\mathrm m.}$$

### Q2
#### Solution

On choisit $\lambda=550\,\mathrm{nm}$, dans le vert, au milieu du visible. Pour une pupille circulaire, le premier minimum de diffraction se situe à l'angle $1{,}22\lambda/D$. Dans le plan focal, le **rayon** de la tache d'Airy est donc

$$r_{\mathrm A}=1{,}22\lambda\frac{f'}{D}=1{,}22\lambda N.$$

Avec $N=2{,}2$, on trouve **$r_{\mathrm A}\simeq 1{,}5\,\mu\mathrm m$**, soit un **diamètre d'environ $3{,}0\,\mu\mathrm m$**.

### Q3
#### Solution

À champ horizontal identique, les pas ramenés sur le capteur sont $L/3840\simeq1{,}76\,\mu\mathrm m$ en 4K et $L/1920\simeq3{,}53\,\mu\mathrm m$ en full HD. Le diamètre de la tache couvre donc plus d'un pas 4K et est de l'ordre d'un pas full HD. **Le full HD constitue un compromis entre finesse d'image et volume de données** : la 4K code quatre fois plus de pixels, sans pour autant fournir quatre fois plus de détails indépendants. Cela n'exclut pas tout gain de résolution en 4K.

**I.B — Étude des aberrations géométriques dues à la lentille de l'appareil photographique**

**I.B.1 — Condition de traversée de la lentille**

### Q4
#### Solution

Sur la figure A, le rayon se prolonge horizontalement à travers la face plane jusqu'au point $I$ du dioptre sphérique. L'angle $i$ est l'angle du rayon intérieur avec la normale $CI$. L'angle $t$ est mesuré du prolongement de $CI$ dans l'air jusqu'au rayon émergent, qui s'incline vers l'axe.

```text
                                  ↗ normale CI
                              ╱
rayon incident ───→│────────● I
                   │   i  ╱  ╲  t
                   │   ╱       ↘ rayon émergent
───────────────────● C─────────● S─────→ x
```

La géométrie et la loi de Snell-Descartes donnent

$$
\begin{aligned}
\sin i&=\frac rR,\\
\sin t&=n\sin i.
\end{aligned}
$$

L'émergence exige $nr/R\leq 1$, l'égalité correspondant au rayon réfracté tangent. Le rayon limite est

$$\boxed{r_0=\frac Rn\simeq 2{,}63\,\mathrm{mm}.}$$

Le rayon réel $\Phi/2=2{,}50\,\mathrm{mm}$ est légèrement inférieur à $r_0$ : **la lentille admet une large section de faisceau sans réflexion totale**.

**I.B.2 — Étude des rayons proches de l'axe optique**

### Q5
#### Solution

Prenons $C$ pour origine et l'axe orienté vers $S$. Le point $I$ a pour abscisse $R\cos i$ et pour hauteur $R\sin i$.

Après $I$, le rayon descend vers l'axe sous l'angle $t-i$. Le déplacement horizontal nécessaire pour perdre cette hauteur est $R\sin i/\tan(t-i)$. Ainsi,

$$\boxed{\overline{CA'}=R\cos i+\frac{R\sin i}{\tan(t-i)}.}$$

### Q6
#### Solution

Pour $r\to0$, l'angle $i$ tend vers zéro et Snell-Descartes donne $t\sim ni$. Ainsi $\tan(t-i)\sim(n-1)i$. La limite cherchée est

$$\boxed{\overline{CF'}=R+\frac{R}{n-1}=\frac{nR}{n-1}.}$$

On obtient **$\overline{CF'}\simeq 11{,}7\,\mathrm{mm}$**, mesurée depuis $C$.

### Q7
#### Solution

Dans les **conditions de Gauss** (rayons proches de l'axe et faiblement inclinés), la position de l'intersection est indépendante de la hauteur d'incidence au premier ordre. Il y a **stigmatisme approché** pour le point à l'infini sur l'axe ; $F'$ est le **foyer principal image**.

**I.B.3 — Étude de l'aberration sphérique de la lentille**

### Q8
#### Solution

Soit $B$ l'impact sur le capteur, à l'abscisse $x_F=\overline{CF'}$. Schéma de principe pour le rayon supérieur :

```text
rayon ────────→ ● I                       │ capteur
                  ╲                       │
                    ╲                     │
C ─────────────────S──●───────────────────● F′ ──→ x
                      A′ ╲                ↕ TSA
                             ╲            │
                                 ╲        │
                                     ╲    │
                                         ╲● B
```

À la limite $r=r_0$, on a $t=\pi/2$ et $\tan(t-i)=\cot i=\sqrt{n^2-1}$. L'ordonnée de l'impact est

$$y_B=r_0-(x_F-R\cos i)\cot i.$$

Avec $x_F\simeq11{,}69\,\mathrm{mm}$ et $R\cos i\simeq3{,}01\,\mathrm{mm}$, on trouve

$$\boxed{\mathrm{TSA}=|y_B|\simeq7{,}3\,\mathrm{mm}.}$$

C'est plusieurs milliers de fois la dimension d'un pixel ou celle de la tache de diffraction. Le rayon limite n'est pas admis par le diamètre réel, mais le même calcul à $r=2{,}50\,\mathrm{mm}$ donne encore environ $3{,}1\,\mathrm{mm}$. **La demi-boule seule, utilisée à cette ouverture, ne convient pas.**

**I.B.4 — Détermination du profil d'une lentille asphérique**

### Q9
#### Solution

La face d'entrée est un plan d'onde. Depuis ce plan jusqu'à $F'$, le chemin optique à la hauteur $r$ est la somme de $ne(r)$ dans le verre et de la distance $IF'$ dans l'air. Sur l'axe, l'épaisseur est $R$ et la distance restante est $R/(n-1)$. L'égalité des chemins donne

$$\boxed{ne(r)+\sqrt{r^2+\left(\frac{nR}{n-1}-e(r)\right)^2}=nR+\frac{R}{n-1}.}$$

### Q10
#### Solution

Posons $s=R-e(r)$ et $d=\overline{SF'}=R/(n-1)$. L'équation précédente donne $\sqrt{r^2+(d+s)^2}=d+ns$. Après élévation au carré et simplification,

$$r^2=2Rs+(n^2-1)s^2.$$

Sur la branche $s(0)=0$, on a $s\sim r^2/(2R)$. Il vient

$$\boxed{\frac{e(r)}R=1-\frac12\left(\frac rR\right)^2+O\!\left(\frac{r^4}{R^4}\right).}$$

Pour la demi-boule, $e_{\mathrm{sph}}(r)/R=\sqrt{1-(r/R)^2}$ a le même développement à l'ordre deux : **les profils coïncident à cet ordre au voisinage de l'axe**.

## Partie II — Étude des pixels de l'écran d'un smartphone

**II.A — Estimation de la taille d'un pixel**

### Q11
#### Solution

À distance $d_{\mathrm{obs}}$, deux pixels voisins de pas $a$ sont vus sous l'angle $a/d_{\mathrm{obs}}$ aux petits angles. Ils ne sont pas distingués si cet angle est inférieur au pouvoir de résolution $\alpha$. La taille limite est

$$\boxed{a_{\max}\simeq d_{\mathrm{obs}}\alpha=90\,\mu\mathrm m.}$$

On a utilisé $d_{\mathrm{obs}}=0{,}30\,\mathrm m$.

### Q12
#### Solution

Sur la photographie à son échelle de reproduction, on mesure la longueur $L$ entre deux motifs homologues séparés de $m$ **intervalles de pixels**. Dans la partie claire de l'icône de batterie, le premier et le dernier de 28 motifs homologues sont séparés horizontalement de 147 pixels du fichier image. La figure mesure $100{,}0\,\mathrm{mm}$ de large dans le PDF pour 591 pixels d'image. On relève donc $L\simeq24{,}87\,\mathrm{mm}$ sur $m=27$ intervalles.

Avec le grossissement 10 supposé exact, $a_{12}=L/(10m)$. Pour chacun des deux pointages, on estime une demi-largeur d'erreur de 2 pixels d'image, soit $0{,}34\,\mathrm{mm}$ sur la page. Avec deux erreurs uniformes indépendantes,

$$u(a_{12})=\frac{\sqrt{2}\times0{,}34\,\mathrm{mm}}{\sqrt{3}\times10\times27}.$$

On obtient **$a_{12}=(92{,}1\pm1{,}0)\,\mu\mathrm m$**, où $1{,}0\,\mu\mathrm m$ est l'incertitude-type. Le pas mesuré dépasse légèrement la limite de $90\,\mu\mathrm m$ estimée en Q11.

**II.B — Dispositif expérimental de mesure d'un pixel**

**II.B.1 — Premier montage**

### Q13
#### Solution

L'écran doit être dans le plan focal objet de $\mathcal L_2$ pour le trajet aller, soit **$O_2O=f'_2$ en distance**. Sur la figure B, joindre $S$ aux points de la lentille de mêmes hauteurs que $P_1$ et $P_2$, puis prolonger horizontalement jusqu'aux miroirs.

```text
 P₂ ●←──────────────●           │
                    │  ↖        │
                    │     ╲     │
                    │        ╲  │
                 O₂ ●───────────● S = O
                    │        ╱  │
                    │     ╱     │
                    │  ↙        │
 P₁ ●←──────────────●           │
                    ℒ₂          écran
```

Au retour, l'écran est le plan focal image. Tracer de $P_1$ et $P_2$ les parallèles à $O_2M$ jusqu'à la lentille, puis joindre leurs points d'incidence à $M$. **Le faisceau qui converge en un point du plan focal était parallèle avant la lentille.**

### Q14
#### Solution

Notons $\mathcal L_j$ le chemin optique via $P_j$ et prenons $\delta=\mathcal L_1-\mathcal L_2$. Le miroir $P_2$ est au-dessus de $P_1$. À l'aller, les deux miroirs sont sur un même plan d'onde.

Au retour, soit $H$ l'intersection du rayon issu de $P_1$ avec le plan passant par $P_2$ perpendiculaire aux rayons de retour.

Par le théorème de Malus appliqué en sens inverse, les chemins de $H$ et de $P_2$ à $M$ sont égaux. Il reste donc $\delta=P_1H$ pour $y>0$.

Algébriquement, c'est la projection de $\overrightarrow{P_1P_2}$ sur la direction $O_2M$. Sa composante directrice selon $y$ vaut $y/f'_2$ au premier ordre, d'où

$$\boxed{\delta(M)\simeq \frac{ay}{f'_2}.}$$

### Q15
#### Solution

L'ordre est $p(M)=\delta(M)/\lambda$, soit $p(M)=ay/(\lambda f'_2)$. Les maxima vérifient $p\in\mathbb Z$. Les franges sont **rectilignes, parallèles à $Oz$, équidistantes**, avec un maximum sur l'axe. La distance entre deux maxima successifs, ou interfrange, vaut

$$\boxed{i=\frac{\lambda f'_2}{a}.}$$

### Q16
#### Solution

Les deux ondes cohérentes ont même intensité individuelle $I_0$. Leur déphasage est $2\pi y/i$, d'où

$$\boxed{I(y)=2I_0[1+\cos(2\pi y/i)]=4I_0\cos^2(\pi y/i).}$$

Profil périodique, pour $I_0$ sensiblement constant près de l'axe :

```text
I/I0
4 │ ●               ●               ●
  │  ╲             ╱ ╲             ╱
  │   ╲           ╱   ╲           ╱
2 │     ●       ●       ●       ●
  │       ╲   ╱           ╲   ╱
0 └─────────●───────────────●────────── y/i
   −1     −1/2      0      1/2      1
```

### Q17
#### Solution

Schéma des directions, dans le plan $xy$, pour $y_S,y>0$ :

```text
              S •                   • M
               ↙                    ↗
             O2                   O2
            ↙                    ↗
  aller : direction S O2    retour : direction O2 M
```

À l'aller, la composante selon $y$ du vecteur unitaire de propagation est $-y_S/f'_2$. La différence des chemins vers $P_1$ et $P_2$ est donc $+ay_S/f'_2$. Au retour, la différence reste $ay/f'_2$. Ainsi,

$$\boxed{\delta(M)\simeq\frac{a(y+y_S)}{f'_2}.}$$

Les maxima sont en $y=ki-y_S$ : **translation de $-y_S$, sans changement d'interfrange**. Un déplacement selon $z$ est sans effet puisque les deux miroirs ont la même coordonnée $z$.

### Q18
#### Solution

Les éléments de la fente sont incohérents entre eux. D'un bord à l'autre, la variation d'ordre en un point est $\Delta p=ac/(\lambda f'_2)$. Pour une fente uniforme, le premier brouillage complet a lieu lorsque les systèmes de franges décalés couvrent une période, soit $\Delta p=1$. Ainsi,

$$\boxed{c_{\max}=\frac{\lambda f'_2}{a}=i.}$$

Avec les valeurs locales $f'_2=45{,}5\,\mathrm{cm}$, $a=400\,\mu\mathrm m$ et $\lambda=589\,\mathrm{nm}$, **$c_{\max}\simeq0{,}670\,\mathrm{mm}$**. Il faut une fente sensiblement plus étroite pour un fort contraste, ce qui limite la luminosité. Au-delà du premier zéro, de faibles reprises de contraste sont possibles.

**II.B.2 — Modélisation numérique de l'expérience du premier montage**

### Q19
#### Solution

**Les intensités s'ajoutent**, à raison d'une contribution par source :

```python
import numpy as np

def Itot(y: float, c: float, K: int) -> float:
    if K < 1:
        raise ValueError("Il faut au moins une source")
    if K == 1:
        return float(intensite(y, 0.0))
    positions = np.linspace(-c / 2, c / 2, K)
    return float(sum(intensite(y, yS) for yS in positions))
```

### Q20
#### Solution

Le contraste est $(I_{\max}-I_{\min})/(I_{\max}+I_{\min})$ :

```python
def contraste(I: np.ndarray) -> float:
    haut = float(np.max(I))
    bas = float(np.min(I))
    if haut + bas == 0:
        raise ValueError("Contraste non défini pour un signal nul")
    return (haut - bas) / (haut + bas)
```

### Q21
#### Solution

Pour $K$ grand, la somme de Q19 approche $K$ fois la moyenne du profil de Q16 translaté de $-y_S$. L'intégration du cosinus sur la fente donne

$$I_{\mathrm{tot}}(y)\simeq 2KI_0\left[1+\frac{\sin(\pi c/i)}{\pi c/i}\cos(2\pi y/i)\right].$$

La moyenne de $I_{\mathrm{tot}}/(4I_0)$ est $K/2=250$. L'interfrange reste inchangé lorsque les franges sont visibles. **Le contraste est la valeur absolue du facteur devant le cosinus.**

Pour $c=0{,}1c_{\max}$, le contraste vaut environ $0{,}98$. Il descend à $0{,}64$ pour $c=0{,}5c_{\max}$, puis devient pratiquement nul pour $c=c_{\max}$.

À $5{,}5c_{\max}$, il n'est plus que d'environ $0{,}058$, avec inversion des maxima et minima par rapport à une source étroite. Le premier zéro, suivi de lobes décroissants, **confirme le critère de Q18**.

**II.B.3 — Montage avec laser**

### Q22
#### Solution

Le foyer image de $\mathcal L_1$ à l'aller coïncide avec le foyer objet de $\mathcal L_2$, au trou. Les rayons marginaux forment deux triangles semblables de hauteurs $d_{\mathrm{laser}}/2$ et $D_{\mathrm{laser}}/2$. Ainsi,

$$\boxed{\frac{D_{\mathrm{laser}}}{d_{\mathrm{laser}}}=\frac{f'_2}{f'_1}\simeq4{,}33.}$$

### Q23
#### Solution

Avec la convention $\delta_{j/1}=\mathcal L_1-\mathcal L_j$, chaque différence est la projection de $\overrightarrow{P_1P_j}$ sur la direction de retour.

Prenons $+y$ de $P_1$ vers $P_2$. L'axe $+z$ va de $P_4$ vers $P_1$, vers la gauche sur la vue en perspective. On obtient

$$\begin{aligned}
\delta_{2/1}&=ay/f'_2,\\
\delta_{3/1}&=a(y-z)/f'_2,\\
\delta_{4/1}&=-az/f'_2.
\end{aligned}$$

Si l'on oriente $+z$ de $P_1$ vers $P_4$, il faut remplacer $z$ par $-z$ dans ces expressions. Pour que les quatre ondes soient en phase, il faut et il suffit que les deux différences sur les côtés du carré soient des multiples entiers de $\lambda$ ; celle sur la diagonale est leur somme. Les maxima forment le réseau carré

$$\boxed{(y_k,z_m)=\left(k\frac{\lambda f'_2}{a},\,m\frac{\lambda f'_2}{a}\right),\qquad (k,m)\in\mathbb Z^2.}$$

### Q24
#### Solution

Chaque déplacement entre deux pixels est une combinaison entière des deux translations élémentaires du réseau. Aux points de Q23, toutes les différences de phase sont donc des multiples de $2\pi$. Les $N$ amplitudes identiques s'ajoutent en phase : l'amplitude est $N$ fois l'amplitude individuelle, valeur maximale par l'inégalité triangulaire. Par conséquent,

$$\boxed{I_{\max}=N^2 I_0.}$$

### Q25
#### Solution

Sur une maille de la figure d'interférence, chaque terme croisé entre deux pixels distincts est un cosinus de moyenne nulle selon $y$ ou $z$. Les $N$ termes individuels subsistent, d'où $\langle I\rangle=NI_0$ et

$$\boxed{\frac{I_{\max}}{\langle I\rangle}=N.}$$

Pour $N$ grand, on observe **des pics principaux intenses et étroits sur un réseau carré**, et un éclairement beaucoup plus faible en dehors de ces pics.

**II.B.4 — Détermination de la taille d'un pixel**

### Q26
#### Solution

Sur la figure 10, noter $h$ le diamètre apparent du trou et $L$ la distance, dans la même unité d'image, couvrant $m$ intervalles entre taches alignées suivant un axe du réseau. Avec $d_0=4{,}0\,\mathrm{mm}$, l'interfrange réel est $i=d_0L/(mh)$. Le pas cherché est

$$\boxed{a_{26}=\frac{\lambda_v f'_2}{i}=\frac{m\lambda_v f'_2 h}{d_0 L}.}$$

Dans la colonne de taches proche du centre de la figure 10, on mesure $L\simeq290$ pixels d'image sur $m=9$ intervalles et un diamètre vertical $h\simeq41$ pixels d'image. On obtient $i\simeq3{,}14\,\mathrm{mm}$. Pour des entrées indépendantes,

$$\left(\frac{u(a_{26})}{a_{26}}\right)^2=
\left(\frac{10}{532}\right)^2+\left(\frac{0{,}30}{45{,}50}\right)^2+\left(\frac{u(i)}{i}\right)^2.$$

On estime le pointage des centres de taches à $\pm2$ pixels d'image et celui des bords du trou à $\pm3$ pixels d'image pour chaque lecture. En supposant des erreurs uniformes indépendantes, on obtient $u(L)\simeq1{,}6$ pixel d'image et $u(h)\simeq2{,}4$ pixels d'image. Le diamètre réel est pris comme étalon sans incertitude attribuée. Ainsi,

$$\left(\frac{u(i)}{i}\right)^2=\left(\frac{u(L)}{L}\right)^2+\left(\frac{u(h)}{h}\right)^2.$$

On trouve **$a_{26}=(77{,}0\pm4{,}9)\,\mu\mathrm m$**. Pour les deux mesures supposées indépendantes,

$$E_n=\frac{|a_{26}-a_{12}|}{\sqrt{u(a_{26})^2+u(a_{12})^2}}\simeq3{,}0.$$

L'écart dépasse le seuil usuel de 2. Les deux mesures sont incompatibles avec les incertitudes retenues.

## Partie III — Étude de la batterie lithium-ion

### Q27
#### Solution

À l'électrode de graphite, l'oxydation en décharge s'écrit

$$\mathrm{LiC_6(s)}\longrightarrow 6\,\mathrm{C(s)}+\mathrm{Li^+}+\mathrm{e^-}.$$

C'est **l'anode, négative**. À l'électrode d'oxyde de cobalt, la réduction est

$$\mathrm{CoO_2(s)}+\mathrm{Li^+}+\mathrm{e^-}\longrightarrow\mathrm{LiCoO_2(s)}.$$

C'est **la cathode, positive**. Les ions lithium sont dans l'électrolyte.

### Q28
#### Solution

**Décharge :**

$$\mathrm{LiC_6(s)}+\mathrm{CoO_2(s)}\longrightarrow 6\,\mathrm{C(s)}+\mathrm{LiCoO_2(s)}.$$

**Charge :**

$$6\,\mathrm{C(s)}+\mathrm{LiCoO_2(s)}\longrightarrow\mathrm{LiC_6(s)}+\mathrm{CoO_2(s)}.$$

Sur la figure C en décharge, les électrons circulent **dans le circuit extérieur du graphite (anode, en bas) vers l'oxyde de cobalt (cathode, en haut)**. Le courant conventionnel extérieur est dirigé en sens inverse. Les ions $\mathrm{Li^+}$ passent du graphite à l'oxyde dans l'électrolyte.

```text
                      e⁻ →
             ┌───────────────● Cathode (+), oxyde de cobalt
      e⁻ ↑   │                              ↑ Li⁺
 courant ↓   │                           électrolyte
             └───────────────● Anode (−), graphite
                      ← e⁻
```

### Q29
#### Solution

La charge disponible est $Q=1{,}440\times3600\,\mathrm C=5184\,\mathrm C$. Une mole de $\mathrm{LiC_6}$ libère une mole d'électrons, soit une charge $F$. La masse minimale correspond à une utilisation intégrale :

$$\boxed{m_{\min}=\frac QF(M_{\mathrm{Li}}+6M_{\mathrm C})\simeq 4{,}24\,\mathrm g.}$$

### Q30
#### Solution

En assimilant la tension de décharge à $E_0$, l'énergie disponible est $E_0Q\simeq5{,}47\,\mathrm{W\,h}$, avec $Q$ en $\mathrm{A\,h}$. Pour la batterie de $25\,\mathrm g$,

$$\boxed{w_m=\frac{E_0Q}{m_{\mathrm{bat}}}\simeq 2{,}19\times10^2\,\mathrm{W\,h\,kg^{-1}}.}$$

On retrouve, aux arrondis près, les $218\,\mathrm{W\,h\,kg^{-1}}$ annoncés.

### Q31
#### Solution

Le lithium métallique est oxydé en $\mathrm{Li^+}$ et l'eau est réduite en **dihydrogène** :

$$\boxed{2\,\mathrm{Li(s)}+2\,\mathrm{H_2O(l)}\longrightarrow 2\,\mathrm{Li^+(aq)}+2\,\mathrm{HO^-(aq)}+\mathrm{H_2(g)}.}$$

### Q32
#### Solution

**Au froid**, la capacité disponible diminue fortement. Elle vaut $1440\,\mathrm{mA\,h}$ à $25\,^\circ\mathrm C$ et $650\,\mathrm{mA\,h}$ à $-20\,^\circ\mathrm C$.

À $-40\,^\circ\mathrm C$, elle tombe à $168\,\mathrm{mA\,h}$, environ $12\,\%$ de la valeur ambiante. L'autonomie chute. Les transports ioniques sont ralentis. L'électrolyte est partiellement solidifié à $-35\,^\circ\mathrm C$ et à $-40\,^\circ\mathrm C$. Il est solide à $-42{,}5\,^\circ\mathrm C$.

**À très haute température**, la batterie peut se dégrader et subir un emballement thermique avec incendie, voire explosion. Les fumées peuvent notamment contenir HF, HCl, CO et $\mathrm{SO_2}$, toxiques ou irritants, ainsi que $\mathrm{H_2}$, inflammable. La capacité encore voisine de sa valeur nominale à $40\,^\circ\mathrm C$ n'est pas une garantie de sécurité à plus haute température.

## Partie IV — Étude d'un congélateur

**IV.A — Congélateur à compresseur**

### Q33
#### Solution

L'efficacité frigorifique est la chaleur prélevée à la source froide divisée par le travail fourni à la machine. Sur un cycle, en comptant les échanges reçus par le fluide, $Q_f>0$, $Q_c<0$ et $W>0$. Le premier principe et la réversibilité donnent respectivement

$$W+Q_f+Q_c=0,$$

$$\frac{Q_f}{T_f}+\frac{Q_c}{T_c}=0.$$

En éliminant $Q_c$, on obtient l'efficacité de Carnot, pour des températures absolues :

$$\boxed{e_{\mathrm C}=\frac{Q_f}{W}=\frac{T_f}{T_c-T_f}.}$$

### Q34
#### Solution

On a $T_f=255{,}15\,\mathrm K$ et $T_c-T_f=37\,\mathrm K$. Ainsi **$e_{\mathrm C}\simeq6{,}9$**, sans unité.

### Q35
#### Solution

La puissance frigorifique réelle vaut $P_f=eP=800\,\mathrm W$. La chaleur à extraire du téléphone est $m c_m(\mathrm{tel})(T_c-T_f)\simeq13{,}3\,\mathrm{kJ}$. Si le téléphone bénéficie de toute la puissance frigorifique,

$$\boxed{\tau=\frac{m c_m(\mathrm{tel})(T_c-T_f)}{eP}\simeq17\,\mathrm s.}$$

C'est une **durée minimale énergétique**. La puissance est largement suffisante pour cette charge, mais les résistances d'échange et les autres apports de chaleur allongent le refroidissement réel.

### Q36
#### Solution

Par kilogramme, il faut refroidir l'eau liquide de $19$ à $0\,^\circ\mathrm C$, la solidifier, puis refroidir la glace de $0$ à $-18\,^\circ\mathrm C$. La chaleur à extraire par unité de masse vaut

$$q=19c_{\mathrm{liq}}+l+18c_{\mathrm{glace}}\simeq449{,}5\,\mathrm{kJ\,kg^{-1}}.$$

En une heure, la machine peut extraire $eP\Delta t=2{,}88\,\mathrm{MJ}$. Ainsi,

$$\boxed{m_{\max}=\frac{eP\Delta t}{q}\simeq6{,}4\,\mathrm{kg}.}$$

C'est une borne supérieure, bien plus qu'un léger dépôt de givre ; elle suppose toute la puissance consacrée à de l'eau initialement **liquide**.

### Q37
#### Solution

Dans l'isolant solide, le mécanisme dominant est **la conduction thermique**, du laboratoire chaud vers l'enceinte froide. Il s'agit d'une entrée de chaleur pour le compartiment froid.

### Q38
#### Solution

On prend $x=0$ sur la face froide et $x=D$ sur la face chaude. En régime stationnaire sans source volumique, le flux surfacique $j_x$ est constant. La loi de Fourier $j_x=-\lambda\,\mathrm dT/\mathrm dx$, avec $\lambda$ uniforme, impose $T''=0$. Avec les températures imposées aux faces,

$$\boxed{T(x)=T_f+(T_c-T_f)\frac{x}{D}.}$$

### Q39
#### Solution

Pour une surface totale d'échange $S$ dans le modèle de paroi plane, la puissance de fuite en valeur absolue est $\lambda S(T_c-T_f)/D$. En imposant qu'elle n'excède pas $pP=50\,\mathrm W$,

$$\boxed{D_{\min}=\frac{\lambda S(T_c-T_f)}{pP}.}$$

Pour le polyuréthane, cela représente **$2{,}22\,\mathrm{cm}\times (S/1\,\mathrm{m^2})$**. À titre d'ordre de grandeur, pour une enceinte cubique de côté $0{,}60\,\mathrm m$, les six faces représentent environ $2{,}16\,\mathrm{m^2}$ et il faut environ **$4{,}8\,\mathrm{cm}$** d'isolant. On obtient ainsi une épaisseur de quelques centimètres pour une enceinte de cette taille.

**IV.B — Résolution approchée de l'équation de la diffusion thermique dans le congélateur**

**IV.B.1 — Modèle à une dimension**

### Q40
#### Solution

Les $N$ points, extrémités comprises, déterminent $N-1$ intervalles. Ainsi **$\Delta x=D/(N-1)$** et **$x_i=i\Delta x$**, pour $0\le i\le N-1$.

### Q41
#### Solution

En posant $h=\Delta x$, les deux développements à l'ordre trois sont

$$\begin{aligned}
T(x+h)&=T(x)+hT'(x)+\tfrac12 h^2T''(x)+\tfrac16h^3T'''(x)+o(h^3),\\
T(x-h)&=T(x)-hT'(x)+\tfrac12 h^2T''(x)-\tfrac16h^3T'''(x)+o(h^3).
\end{aligned}$$

### Q42
#### Solution

L'addition élimine les termes impairs. Après soustraction de $2T(x)$ et division par $h^2$,

$$\boxed{T''(x)=\frac{T(x+h)-2T(x)+T(x-h)}{h^2}+o(h).}$$

### Q43
#### Solution

En annulant le laplacien discrétisé, on obtient, **aux seuls points intérieurs** (indices de 1 à $N-2$),

$$\boxed{T_i=\frac{T_{i-1}+T_{i+1}}{2}.}$$

Dans ce problème à une dimension, la solution continue est affine et ses valeurs vérifient même exactement cette relation.

**IV.B.2 — Modèle à deux dimensions $x$ et $y$**

### Q44
#### Solution

La ligne 25 fixe **$r_{\max}=10^{-3}\,^\circ\mathrm C$**. La ligne 29 calcule bien la variation maximale en valeur absolue entre deux itérés. La condition `res > 1e-3 and compteur < 20` devient fausse à la vingtième itération même si le résidu dépasse encore le seuil. Pour la grille et l'initialisation de la figure D, le résidu vaut encore environ $0{,}34\,^\circ\mathrm C$ après ces vingt tours. **Le calcul de la figure 13b s'arrête donc avant d'atteindre la tolérance annoncée.**

### Q45
#### Solution

La convergence de l'itération étant admise, on peut supprimer la borne de vingt tours :

```python
rmax = 1e-3
T = np.zeros((N, N))
cond_lim(T)
res = float("inf")
compteur = 0

while res > rmax:
    old = T.copy()
    iterate(T, old)
    cond_lim(T)
    res = float(np.max(np.abs(T - old)))
    compteur += 1
```

**La sortie garantit que le dernier incrément maximal ne dépasse pas le seuil.** Si une borne de sécurité sur le nombre de tours est conservée, il faut signaler un échec quand le résidu final dépasse encore `rmax`.

## Bilan

Le diamètre de diffraction est de l'ordre de quelques micromètres, mais l'aberration de la demi-boule est millimétrique ; une correction du profil est donc décisive. Pour les pixels de l'écran, le pas se déduit de l'espacement des maxima par $a=\lambda f'_2/i$, sous réserve d'une mesure étalonnée. La batterie fournit environ $5{,}5\,\mathrm{W\,h}$ à température ambiante. Enfin, le dimensionnement thermique distingue puissance électrique et puissance frigorifique, et le calcul numérique distingue un nombre d'itérations d'un critère effectif d'arrêt.
