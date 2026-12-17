# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/90392edac6a47f290cc03ed6ec63d5859aa46125#diff-41f4a87f876d876342ab3896177c91191e8f018339a00cec814979cbca445d4e) |

## Présentation du sujet

L’épreuve du 11 mai 2022 dure quatre heures. Les sciences de l’ingénieur occupent trois heures à titre indicatif et les sciences physiques une heure. Les deux parties se traitent sur des copies séparées.

La première partie porte sur le transporteur NINO. La sous-partie sur la stabilité est obligatoire. Le candidat choisit ensuite entre la validation des béquilles et la prédiction de l’autonomie, avec le document-réponse correspondant. La seconde partie demande de choisir deux exercices parmi la panenka, la fermentation du yaourt et l’acoustique des téléphones. Les deux choix du NINO et les trois exercices de physique sont corrigés ci-dessous.

## Partie 1 — Sciences de l’ingénieur

Le déplacement du NINO est commandé par l’inclinaison du buste. L’analyse distingue le déplacement, le transfert de l’usager à l’arrêt et la planification d’un trajet.

## Sous-partie 1 (obligatoire) — Stabilité et sécurité dans les différents cas d’utilisation

### Q1.1

#### Solution

Le NINO propose un **design fonctionnel et esthétique** étudié pour valoriser son utilisateur. C’est aussi un **transporteur connecté**. L’application Ninedroid permet de configurer les modes de déplacement et de consulter notamment la charge de la batterie et la distance parcourue.

### Q1.2

#### Solution

L’exigence Id.1.1 de la figure 3 impose que le siège reste parallèle à la route. L’angle d’inclinaison final du châssis par rapport à la route doit donc être nul.

$$
\boxed{\beta_{\mathrm{final}}=0^\circ}
$$

### Q1.3

#### Solution

Pour la perturbation de valeur absolue $30^\circ$, l’exigence Id.1.1.1 demande un temps de rejet inférieur à $0{,}1\,\mathrm{s}$, un dépassement inférieur à $10\,\%$ de l’amplitude de la perturbation et une erreur statique nulle. Le dépassement doit donc rester inférieur à $3^\circ$.

| Réglage | Lecture de la figure 6 | Décision |
|---|---|---|
| 1 | L’angle revient au voisinage de zéro avant $0{,}1\,\mathrm{s}$, avec un dépassement d’environ $5^\circ$. | Dépassement trop élevé. |
| 2 | L’angle se stabilise légèrement au-dessus de $0^\circ$. | Erreur statique non nulle. |
| 3 | Le dépassement est d’environ $2^\circ$ et l’angle revient au voisinage de zéro avant $0{,}1\,\mathrm{s}$, avec une valeur finale nulle à la précision du tracé. | Les trois critères sont satisfaits. |

**Seul le réglage 3 satisfait l’exigence Id.1.1.1.**

### Q1.4

#### Solution

À inclinaison du buste constante, après la phase transitoire, l’accélération est constante et dirigée suivant l’axe du déplacement. Le NINO est en **translation rectiligne uniformément variée**. Pour le freinage étudié, cette translation est décélérée.

$$
\alpha=\frac{\pi}{6}\,\mathrm{rad}
$$

$$
A=-2{,}1\,\alpha
$$

$$
\boxed{A\simeq-1{,}1\,\mathrm{m\,s^{-2}}}
$$

### Q1.5

#### Solution

La vitesse initiale vaut $v_0=10/3{,}6\,\mathrm{m\,s^{-1}}$. Pendant le freinage, $v(t)=v_0+At$. À l’arrêt, la vitesse est nulle.

$$
t_{\text{arrêt}}=\frac{v_0}{|A|}
$$

$$
\boxed{t_{\text{arrêt}}\simeq 2{,}5\,\mathrm{s}}
$$

La vitesse décroît linéairement de $v_0$ à zéro. La distance est le produit de la durée par la vitesse moyenne $v_0/2$.

$$
d_{\mathrm{freinage}}=\frac{v_0^2}{2|A|}
$$

$$
\boxed{d_{\mathrm{freinage}}\simeq 3{,}5\,\mathrm{m}}
$$

La distance calculée est inférieure à la limite de $4\,\mathrm{m}$. **L’exigence Id.1.4 est satisfaite dans la situation modélisée.**

### Q1.6

#### Solution

Après l’action sur la poignée, l’inclinaison passe par un maximum d’environ $3{,}1\times10^{-3}\,{}^\circ$ vers $0{,}08\,\mathrm{s}$, puis revient au voisinage de zéro. Le siège retrouve une orientation parallèle au sol dans la simulation.

Sur la même durée, $x(t)$ décroît et atteint environ $-0{,}074\,\mathrm{m}$ à $0{,}50\,\mathrm{s}$. Le NINO s’est donc déplacé d’environ $7\,\mathrm{cm}$ dans le sens négatif de l’axe choisi. **L’exigence d’immobilité Id.2.3 est enfreinte.**

### Q1.7

#### Solution

Lorsqu’il rétablit l’horizontalité du siège, l’auto-balancement commande la rotation des roues, ce qui déplace le transporteur. Au transfert, **les béquilles sont mises en appui au sol et l’auto-balancement est désactivé**. Les appuis des béquilles stabilisent alors le NINO avec les roues au sol, pendant que l’usager prend appui sur la poignée.

## Sous-partie 2 (choix A) — Validation de la solution de béquille

### Q1.8

#### Solution

L’axe vertical du schéma est orienté vers le haut, avec l’origine à l’axe de la roue. Le sol se trouve à une cote égale à l’opposé du rayon de la roue.

$$
y_{\mathrm{sol}}=-\frac{390}{2}\,\mathrm{mm}
$$

Pour que la béquille touche le sol et que la roue reste en appui, le point $A$ doit atteindre exactement la cote du sol.

$$
\boxed{y_A=-195\,\mathrm{mm}}
$$

Le tableau de la figure 11 encadre cette cote entre $-194{,}6\,\mathrm{mm}$ pour $54{,}2\,\mathrm{mm}$ de course et $-195{,}2\,\mathrm{mm}$ pour $54{,}3\,\mathrm{mm}$. Par interpolation locale, la course vaut environ $54{,}27\,\mathrm{mm}$, arrondie à **$54{,}3\,\mathrm{mm}$**.

La tige part de la position escamotée. Sa vitesse uniforme minimale est obtenue pour la durée maximale de $5\,\mathrm{s}$.

$$
v_{\min}=\frac{c}{t_{\max}}
$$

$$
\boxed{v_{\min}\simeq 10{,}9\,\mathrm{mm\,s^{-1}}}
$$

### Q1.9

#### Solution

Le capteur doit mesurer une **vitesse de translation de la tige**. Sur la figure 12, cette grandeur est accessible en sortie du système vis-écrou. Le repère 2 est électrique et les repères 3 et 4 sont sur la partie mécanique en rotation.

**Raccorder le port 1 au repère 5.**

### Q1.10

#### Solution

Sur la figure 13, l’horizontale à $11\,\mathrm{mm\,s^{-1}}$ coupe la caractéristique pour une tension d’environ **$27\,\mathrm V$**. Le rapport cyclique $r$ satisfait $U_{\mathrm{moteur}}=rU_{\mathrm{bat}}$, avec $U_{\mathrm{bat}}=55\,\mathrm V$ pour le modèle du vérin.

$$
r=\frac{U_{\mathrm{moteur}}}{U_{\mathrm{bat}}}
$$

$$
\boxed{r\simeq0{,}49}
$$

Cela correspond à **environ $49\,\%$**.

### Q1.11

#### Solution

Sur le DR1, tracer le poids $\vec P$ de l’ensemble S en G, vertical vers le bas. On modélise les appuis ponctuels par des contacts sans frottement sur le sol horizontal. Tracer donc verticalement vers le haut les réactions du sol en A et B et, en E, la résultante des actions du sol sur les roues en C et D.

```text
             G
             ↓ P
   ↑ R_A     ↑ R_E     ↑ R_B
   A         E         B  ─── sol
```

On note $R_A$ et $R_B$ les intensités des réactions des béquilles dans le modèle du DR1. Les droites d’action du poids et de la résultante des roues passent par $G$. Avec les bras de levier égaux de longueur $\ell$ pour les deux béquilles, le moment total en $G$ donne

$$
\ell(R_B-R_A)=0
$$

Comme les réactions ont la même direction et le même sens, on obtient

$$
\boxed{\vec R_A=\vec R_B}
$$

### Q1.12

#### Solution

Pour une masse totale $m_S$, le poids vaut $P=m_Sg$. À l’équilibre, la somme des forces projetée sur la verticale montante donne

$$
2R_A+2R_C=P
$$

Le DR1 fixe $R_A=R_B=180\,\mathrm N$ dans les trois cas. D’après l’énoncé, les réactions en C et D sont égales. Chacune a donc pour intensité

$$
\boxed{R_C=\frac{P-2R_A}{2}}
$$

| Grandeur | NINO seul | NINO et passager de 40 kg | NINO et passager de 90 kg |
|---|---:|---:|---:|
| Masse totale (kg) | 48 | 88 | 138 |
| Poids total $P$ (N) | 470,88 | 863,28 | 1 353,78 |
| Effort en A ou B (N) | 180 | 180 | 180 |
| **Effort en C ou D (N)** | **55,44** | **251,64** | **496,89** |

### Q1.13

#### Solution

Le pourcentage du poids sur un appui de réaction d’intensité $R$ est $100R/P$.

| Part du poids total | NINO seul | NINO et passager de 40 kg | NINO et passager de 90 kg |
|---|---:|---:|---:|
| En A ou B | 38,2 % | 20,9 % | 13,3 % |
| En C ou D | 11,8 % | 29,1 % | 36,7 % |

La plus petite part du poids vaut environ $11{,}8\,\%$, sur une roue du transporteur seul. Elle dépasse le seuil de $10\,\%$. **L’exigence Id.2.2.1 est satisfaite pour les trois chargements étudiés avec le modèle du DR1.**

## Sous-partie 2 (choix B) — Prédiction d’autonomie sur un parcours donné

### Q1.14

#### Solution

Le fichier GPX affiche **l’élévation au mètre et la latitude et la longitude au millionième de degré**. Deux points successifs d’un parcours urbain sont très proches à l’échelle de la Terre. Leur écart angulaire est donc très petit et il faut suffisamment de décimales pour distinguer ces points et estimer la longueur des tronçons. Les décimales du fichier indiquent la résolution de l’enregistrement.

### Q1.15

#### Solution

L’écart d’altitude est orienté de $i$ vers $i+1$. La pente en pourcentage est cent fois le rapport du dénivelé à la longueur horizontale. La longueur réelle est l’hypoténuse du triangle rectangle de la figure 19.

$$
\boxed{\mathrm{denivele}[i]=\mathrm{elevation}[i+1]-\mathrm{elevation}[i]}
$$

$$
\boxed{\mathrm{pente}[i]=100\,\frac{\mathrm{denivele}[i]}{\mathrm{distance\_projetee}[i]}}
$$

$$
\boxed{\mathrm{distance\_reelle}[i]=\sqrt{\mathrm{distance\_projetee}[i]^2+\mathrm{denivele}[i]^2}}
$$

Sur le tronçon $1\to2$ du DR2, l’altitude passe de $87\,\mathrm m$ à $89\,\mathrm m$ pour une distance horizontale de $17{,}47\,\mathrm m$. Le dénivelé est de $2\,\mathrm m$.

$$
\mathrm{pente}[1]=100\,\frac{2}{17{,}47}
$$

$$
\mathrm{distance\_reelle}[1]=\sqrt{17{,}47^2+2^2}\,\mathrm m
$$

**À inscrire dans le DR2** — pente $11{,}45\,\%$ et distance réelle $17{,}58\,\mathrm m$.

### Q1.16

#### Solution

Pour une pente positive, la figure 20 donne la puissance en watts par le polynôme $0{,}5p^2+27{,}7p+53$, avec $p$ exprimé en pourcentage. Pour une pente négative ou nulle, on retient la valeur à pente nulle.

Les trois blancs du DR2 sont, dans l’ordre, `pente[i]`, `0.5 * pente[i]**2 + 27.7 * pente[i] + 53` et `53`. Pour rendre la fonction exécutable en Python, on écrit les mots-clés en minuscules et on remplace `pente[i]` par un nom de paramètre simple dans sa définition.

```python
def calc_P_absorbee(pente):
    if pente > 0:
        return 0.5 * pente**2 + 27.7 * pente + 53
    return 53
```

Dans la boucle, le résultat de `calc_P_absorbee(pente[i])` est affecté à `P_absorbee[i]`. Le DR2 donne une pente de $12{,}24\,\%$ pour le dernier tronçon.

$$
P_{\text{absorbée}}[174]=(0{,}5\times12{,}24^2+27{,}7\times12{,}24+53)\,\mathrm W
$$

$$
\boxed{P_{\text{absorbée}}[174]\simeq467{,}0\,\mathrm W}
$$

### Q1.17

#### Solution

Le dernier tronçon mesure $49{,}4\,\mathrm m$. La vitesse de déplacement vaut $6/3{,}6\,\mathrm{m\,s^{-1}}$.

$$
t[174]=\frac{\mathrm{distance\_reelle}[174]}{v}
$$

$$
\boxed{t[174]\simeq29{,}6\,\mathrm s}
$$

Pour obtenir l’énergie en wattheures avec une puissance en watts, la durée doit être exprimée en heures. Le DR2 donne $150\,\mathrm{Wh}$ consommés au terme du tronçon précédent.

$$
E_{\mathrm{conso}}[174]=\frac{P_{\text{absorbée}}[174]\,t[174]}{3600}
$$

$$
\boxed{E_{\mathrm{conso}}[174]\simeq3{,}84\,\mathrm{Wh}}
$$

$$
E_{\mathrm{conso\_totale}}=150\,\mathrm{Wh}+E_{\mathrm{conso}}[174]
$$

$$
\boxed{E_{\mathrm{conso\_totale}}\simeq154\,\mathrm{Wh}}
$$

### Q1.18

#### Solution

Chaque élément est donné pour $3{,}6\,\mathrm V$ et une capacité minimale de $2{,}9\,\mathrm{Ah}$ (figure 22). Les tensions des quinze éléments en série s’ajoutent dans un pack. Les quatre packs en parallèle ont la même tension et leurs capacités s’additionnent.

$$
U_{\mathrm{bat}}=15U_{\text{élément}}
$$

$$
\boxed{U_{\mathrm{bat}}=54\,\mathrm V}
$$

$$
C_{\mathrm{bat}}=4C_{\text{élément}}
$$

$$
\boxed{C_{\mathrm{bat}}=11{,}6\,\mathrm{Ah}}
$$

$$
E_{\mathrm{bat},100\,\%}=U_{\mathrm{bat}}C_{\mathrm{bat}}
$$

$$
\boxed{E_{\mathrm{bat},100\,\%}\simeq626\,\mathrm{Wh}}
$$

### Q1.19

#### Solution

Avec les valeurs imposées à cette question, la batterie pleine contient initialement $620\,\mathrm{Wh}$. Après consommation de $155\,\mathrm{Wh}$, il reste $465\,\mathrm{Wh}$.

$$
\mathrm{SOC}=100\,\frac{E_{\mathrm{init}}-E_{\mathrm{conso\_totale}}}{E_{\mathrm{bat},100\,\%}}
$$

$$
\mathrm{SOC}=100\,\frac{620-155}{620}
$$

**L’état de charge final est de 75 %.** Il dépasse de 45 points le seuil de 30 %. Le NINO peut effectuer la promenade modélisée avec la réserve demandée.

## Partie 2 — Sciences physiques

Le corrigé suit la numérotation propre à chacun des trois exercices.

## Exercice A — La panenka

### Q1

#### Solution

Pendant le vol, l’air est négligé et le ballon a quitté le pied et le sol. **Le ballon est uniquement soumis à son poids** $\vec P=m\vec g$, appliqué au centre de gravité $G$, vertical vers le bas.

```text
  (●) G
   ↓  poids P
```

### Q2

#### Solution

Dans le référentiel terrestre supposé galiléen, la deuxième loi de Newton donne $m\vec a=\vec P$. Comme l’axe $y$ est orienté vers le haut et $x$ vers la cage, les coordonnées sont

$$
\boxed{\vec a=\begin{pmatrix}0\\-g\end{pmatrix}}
$$

### Q3

#### Solution

Par intégration des composantes de l’accélération, les vitesses sont $v_x(t)=v_{0x}$ et $v_y(t)=v_{0y}-gt$. Le centre du ballon part de l’origine du repère. Une seconde intégration donne

$$
\boxed{x(t)=v_{0x}t}
$$

$$
\boxed{y(t)=v_{0y}t-\frac{1}{2}gt^2}
$$

### Q4

#### Solution

En éliminant $t$ entre les équations horaires, on obtient

$$
y(x)=\frac{v_{0y}}{v_{0x}}x-\frac{g}{2v_{0x}^{\,2}}x^2
$$

Tracer **un arc de parabole concave vers le bas**, partant de $O$ avec la direction de $\vec v_0$. Pour ce tir, le ballon franchit la ligne de but au point $B$ de coordonnées $(D,h/2)$, dans la branche descendante comme le confirment les vitesses de la Q5.

```text
 y ↑           g ↓           ligne de but
   │                              ┆╲    ← barre (hauteur h)
   │             ········         ┆ ╲
   │     v₀  ····        ····     ┆  ╲
   │     ↗···                ·····●   ╲   B (hauteur h/2)
   │  ···                         ┆    ╲
 O └──────────────────────────────┴─────┴──→ x
                                  D
```

### Q5

#### Solution

À la date $t_b$, le ballon est à l’abscisse $D$ et approximativement à la hauteur $h/2$. L’évaluation des deux équations horaires à cette date donne

$$
v_{0x}=\frac{D}{t_b}
$$

$$
v_{0y}=\frac{h/2+\tfrac12 gt_b^2}{t_b}
$$

Avec $D=11\,\mathrm m$ et $t_b=0{,}96\,\mathrm s$, on trouve **$v_{0x}\simeq11{,}5\,\mathrm{m\,s^{-1}}$**. En prenant $h=2{,}44\,\mathrm m$ et $g=9{,}81\,\mathrm{m\,s^{-2}}$, on obtient **$v_{0y}\simeq6{,}0\,\mathrm{m\,s^{-1}}$**.

### Q6

#### Solution

La norme de la vitesse initiale se calcule à partir des deux composantes.

$$
v_0=\sqrt{v_{0x}^{\,2}+v_{0y}^{\,2}}
$$

$$
v_0\simeq12{,}9\,\mathrm{m\,s^{-1}}
$$

Après conversion, **$v_0\simeq47\,\mathrm{km\,h^{-1}}$**. Cette vitesse représente environ $39\,\%$ des $120\,\mathrm{km\,h^{-1}}$ d’un penalty classique. La comparaison confirme la faible vitesse imprimée au ballon.

## Exercice B — La fermentation lactique du yaourt

### Q1

#### Solution

Le récipient et le lait sont initialement plus chauds que l’air ambiant. Tant que $T(t)>T_{\mathrm{ext}}$, la loi de Newton donne $Q<0$ pour le transfert reçu par le système. **Le transfert thermique a lieu du système vers le milieu extérieur.**

### Q2

#### Solution

Pour la capacité thermique constante $C$, la variation d’énergie interne s’écrit

$$
\boxed{\Delta U=C\bigl[T(t+\Delta t)-T(t)\bigr]}
$$

Au cours du refroidissement, la température diminue. Avec $C>0$, on a donc **$\Delta U<0$**.

### Q3

#### Solution

Le système est au repos et ne reçoit aucun travail dans le modèle. Le premier principe se réduit à $\Delta U=Q$. En remplaçant les deux expressions, puis en divisant par $\Delta t$, on obtient

$$
C\,\frac{T(t+\Delta t)-T(t)}{\Delta t}=hS\bigl[T_{\mathrm{ext}}-T(t)\bigr]
$$

À la limite lorsque $\Delta t$ tend vers zéro,

$$
C\,\frac{\mathrm dT}{\mathrm dt}=hS\bigl[T_{\mathrm{ext}}-T(t)\bigr]
$$

En posant la durée caractéristique

$$
\boxed{\tau=\frac{C}{hS}}
$$

et en divisant par $C$, l’équation s’écrit

$$
\boxed{\frac{\mathrm dT}{\mathrm dt}+\frac{T(t)}{\tau}=\frac{T_{\mathrm{ext}}}{\tau}}
$$

### Q4

#### Solution

Dans l’expression $27+29\,\mathrm e^{-t/38}$, avec $t$ en minutes, le terme constant est la température ambiante. Le coefficient de l’exponentielle est l’écart initial à l’ambiance.

$$
\boxed{T_{\mathrm{ext}}=27\,^\circ\mathrm C}
$$

$$
\boxed{T_0=56\,^\circ\mathrm C}
$$

Le dénominateur dans l’exposant fixe **$\tau=38\,\mathrm{min}$**.

### Q5

#### Solution

La température décroît de $56\,^\circ\mathrm C$ à $27\,^\circ\mathrm C$. Le temps de passage à une température $\theta$ est

$$
t_\theta=\tau\ln\!\left(\frac{T_0-T_{\mathrm{ext}}}{\theta-T_{\mathrm{ext}}}\right)
$$

$$
t_{45}=38\ln\!\left(\frac{29}{18}\right)\,\mathrm{min}
$$

$$
t_{42}=38\ln\!\left(\frac{29}{15}\right)\,\mathrm{min}
$$

Le système entre dans la plage optimale vers $18\,\mathrm{min}$ et en sort vers $25\,\mathrm{min}$. **Il y reste environ sept minutes**, durée très inférieure aux trois à quatre heures demandées. La condition de température pour la fermentation échoue.

### Q6

#### Solution

Pour un refroidissement exponentiel, la durée caractéristique est l’abscisse du point où l’écart à la température ambiante est divisé par $\mathrm e$.

$$
T(\tau)=T_{\mathrm{ext}}+\frac{T_0-T_{\mathrm{ext}}}{\mathrm e}
$$

Avec la température initiale voisine de $56\,^\circ\mathrm C$ et la température finale proche de $27\,^\circ\mathrm C$, tracer une horizontale vers $37{,}7\,^\circ\mathrm C$ dans l’annexe. Les projections sur l’axe des temps donnent **environ $70\,\mathrm{min}$ pour le carton seul et $90\,\mathrm{min}$ pour l’aluminium associé au carton**. L’ajout de la feuille augmente la durée caractéristique.

### Q7

#### Solution

Avec la feuille d’aluminium, la température reste plus élevée lors du refroidissement. À capacité thermique comparable, la puissance thermique cédée au milieu extérieur est donc plus faible à écart de température donné. **La feuille ralentit le refroidissement.** Elle peut en particulier réduire les pertes par rayonnement en réfléchissant une partie du rayonnement thermique.

### Q8

#### Solution

Sur l’annexe, tracer les horizontales à $45\,^\circ\mathrm C$ et $42\,^\circ\mathrm C$. Pour les points en croix (aluminium et carton), les abscisses lues sont environ $42\,\mathrm{min}$ et $59\,\mathrm{min}$.

$$
\Delta t_{\mathrm{opt}}=t_{42}-t_{45}
$$

**La plage optimale est maintenue environ $17\,\mathrm{min}$**, ce qui reste très inférieur à la durée requise de trois à quatre heures.

### Q9

#### Solution

La yaourtière électrique fournit de l’énergie thermique pour compenser les pertes vers l’extérieur. **La régulation maintient le mélange entre $42$ et $45\,^\circ\mathrm C$ pendant plusieurs heures**, ce qui permet de respecter la condition de température de la fermentation.

## Exercice C — La physique du son sur un mobile multifonction (téléphone portable)

### Q1

#### Solution

Le niveau d’intensité sonore $L_1$ est défini par

$$
L_1=10\log_{10}\!\left(\frac{I_1}{I_0}\right)
$$

$$
L_1=10\log_{10}\!\left(\frac{2{,}0\times10^{-7}}{1{,}0\times10^{-12}}\right)\,\mathrm{dB}
$$

$$
\boxed{L_1\simeq 53\,\mathrm{dB}}
$$

### Q2

#### Solution

En l’absence de pertes dans le milieu, toute sphère centrée sur la source isotrope $S$ est traversée par la puissance totale $\mathcal P$ émise. En coupe, dessiner deux cercles concentriques de rayons $r_1$ et $r_2$, avec $r_2>r_1$, et des flèches radiales sortantes.

```text
              sphère de rayon r₂
             .-----------------.
           .'    .---------.    '.
          /    .' sphère r₁ '.    \
         |←── | ←──── S ────→ | ──→|
          \    '.           .'    /
           '.    '---------'    .'
             '-----------------'
```

Chaque sphère reçoit la même puissance totale. L’aire de répartition croît comme le carré de son rayon, d’où une intensité locale moindre à plus grande distance.

$$
\boxed{I(r)=\frac{\mathcal P}{4\pi r^2}}
$$

**L’atténuation est géométrique car elle provient de l’augmentation de la surface traversée par l’onde.**

### Q3

#### Solution

Le rapport des intensités dans le modèle est

$$
\frac{I(d')}{I(d)}=\left(\frac{d}{d'}\right)^2
$$

En égalant ce rapport à $1/2$ et en prenant la distance positive, on trouve **la réponse c**.

$$
\boxed{d'=\sqrt{2}\,d}
$$

### Q4

#### Solution

Le haut-parleur et le microphone sont directifs. Si le changement de position modifie l’angle sous lequel le haut-parleur émet vers le microphone ou l’angle d’incidence sur le microphone, le signal mesuré varie aussi avec ces angles. **Cette directivité explique un écart possible avec le modèle de la source isotrope.** Des réflexions sur la table ou les murs peuvent également modifier l’intensité relevée.

### Q5

#### Solution

La longueur d’onde vaut

$$
\lambda=\frac{c}{f}
$$

$$
\boxed{\lambda=0{,}17\,\mathrm m}
$$

On a utilisé $c=3{,}4\times10^2\,\mathrm{m\,s^{-1}}$ et $f=2{,}00\times10^3\,\mathrm{Hz}$.

### Q6

#### Solution

Les deux haut-parleurs $S_1$ et $S_2$ émettent à la même fréquence. Au point $M$, le microphone du mobile 3 reçoit la superposition des deux ondes. Le déphasage à l’arrivée dépend notamment de la différence de trajet $S_2M-S_1M$, qui varie quand $M$ se déplace le long de la règle.

```text
              trajet S₁M           O
 mobile 1  S₁ ● · · ·              │ règle
              ↕        · · ·       │
              b               · · ·● M (mobile 3)
              ↕        · · ·       │
 mobile 2  S₂ ● · · ·              │
              ←──────── D ────────→↓ x
              trajet S₂M
```

**Il s’agit d’interférences sonores.** Pour un déphasage d’émission stable pendant la mesure, le signal est renforcé là où les ondes arrivent en phase et atténué là où elles arrivent en opposition de phase.

### Q7

#### Solution

Sur la figure 3, les maxima successifs de l’amplitude sont espacés d’un peu moins de deux divisions, chaque division valant une seconde. L’intervalle temporel $\Delta t$ entre deux maxima est donc proche de $1{,}9\,\mathrm s$.

$$
i=v\,\Delta t
$$

$$
\boxed{i\simeq0{,}19\,\mathrm m}
$$

Cette lecture correspond à un interfrange d’environ $20\,\mathrm{cm}$.

### Q8

#### Solution

À célérité constante, $\lambda=c/f$ diminue quand la fréquence augmente. À $D$ et $b$ constants, la relation fournie montre que l’interfrange $i$ est proportionnel à $\lambda$. Il diminue donc. À vitesse de déplacement constante, la période spatiale parcourue est convertie en durée par

$$
\Delta t=\frac{i}{v}
$$

**L’interfrange et la période temporelle de la variation d’amplitude diminuent tous deux.**

### Q9

#### Solution

On applique la relation fournie, avec $b=D=1{,}0\,\mathrm m$ et $\lambda=0{,}17\,\mathrm m$.

$$
i=\frac{\lambda D}{b}\sqrt{1+\frac{b^2}{4D^2}}
$$

$$
i=0{,}17\sqrt{1+\frac14}\,\mathrm m
$$

$$
\boxed{i\simeq0{,}19\,\mathrm m}
$$

La valeur est en accord avec les quelque $20\,\mathrm{cm}$ obtenus par lecture de la figure 3, compte tenu de la précision du graphe et de la vitesse de déplacement donnée.

## Bilan

Le réglage 3 assure le retour du siège à l’horizontale et la distance de freinage calculée est inférieure à $4\,\mathrm m$. Au transfert, la stabilité exige les béquilles et la désactivation de l’auto-balancement. Le trajet simulé laisse la batterie à $75\,\%$ de charge. En physique, le ballon part à environ $47\,\mathrm{km\,h^{-1}}$, l’isolation passive maintient trop peu longtemps la plage optimale de fermentation et le modèle d’interférences donne un interfrange proche de celui observé.
