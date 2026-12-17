# Centrale-Supélec MP — Physique-chimie 2 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

**Proxima du Centaure** est une épreuve de quatre heures, avec calculatrice, en quatre parties indépendantes. Les Q1 à Q12 étudient l’ozone atmosphérique. Les Q13 à Q32 expliquent comment observer une étoile, mesurer sa distance et en déduire son rayon. Les Q33 à Q40 portent sur une voile solaire. Enfin, les Q41 à Q46 relient les oscillations de vitesse de l’étoile à la masse d’une planète.

## Partie I — Ozone et atmosphère

**I.A — De l’importance de l’ozone**

### Q1

#### Solution

Les longueurs d’onde de la figure 2 vont de 200 à 350 nm. Elles sont inférieures à celles du violet visible, dont la limite est voisine de 400 nm. **Il s’agit d’ultraviolets.**

L’énergie d’un photon vaut

$$
E_\gamma=\frac{hc}{\lambda}.
$$

Avec $hc\simeq1{,}24\times10^3\,\mathrm{eV\,nm}$, on obtient

$$
E_\gamma(200\,\mathrm{nm})\simeq6{,}2\,\mathrm{eV}.
$$

$$
E_\gamma(350\,\mathrm{nm})\simeq3{,}5\,\mathrm{eV}.
$$

Un photon peut arracher un électron si son énergie atteint le seuil d’ionisation de l’espèce. Le qualificatif « ionisant » vise donc les UV assez énergétiques pour l’espèce considérée. **On ne peut pas le généraliser à toute la bande représentée.** La dissociation de $\mathrm{O_2}$ en deux atomes neutres citée dans l’énoncé illustre une rupture de liaison sans ionisation.

### Q2

#### Solution

D’après la figure 2, la couche d’ozone absorbe en moyenne 100 % des UV-C, 90 % des UV-B et 50 % des UV-A dans les bandes représentées. **Elle arrête en priorité les photons les plus énergétiques.** Elle réduit ainsi les réactions photochimiques susceptibles d’endommager les molécules du vivant, notamment l’ADN.

**I.B — Atome et molécule de l’oxygène**

### Q3

#### Solution

L’atome neutre d’oxygène possède huit électrons. Dans son état fondamental, sa configuration est

$$
\boxed{1s^2\,2s^2\,2p^4}.
$$

### Q4

#### Solution

Les deux atomes apportent douze électrons de valence. Deux doublets liants et quatre doublets non liants permettent de satisfaire les deux octets.

```text
  ..   ..
  O  = O
  ..   ..
```

Chaque oxygène porte **deux doublets libres et une charge formelle nulle**.

### Q5

#### Solution

Il faut répartir neuf doublets sur les trois atomes en chaîne. Les trois octets comptent douze doublets en comptant deux fois chaque doublet partagé. Il y a donc trois doublets liants. On obtient **deux formes mésomères équivalentes**.

```text
  ..    ..    ..              ..    ..    ..
  O  =  O⁺ —  O⁻ :    ↔    : O⁻ —  O⁺ =  O
  ..          ..              ..          ..
```

L’oxygène central possède un doublet libre. Le terminal lié par une liaison simple en possède trois et celui lié par une liaison double en possède deux. La délocalisation rend les deux liaisons équivalentes, en accord avec la longueur de 128 pm de la figure 3.

### Q6

#### Solution

Les atomes terminaux équivalents portent chacun une charge partielle négative et le centre une charge partielle positive. Avec un angle de $117^\circ$, le milieu $N$ des deux extrémités est distinct de l’oxygène central $O_c$.

```text
             O_c (+2q)
           /    ↑    \
         /      │ p    \
   O (−q) · · · N · · · O (−q)
```

Pour $q>0$, le moment dipolaire dans la convention physique est

$$
\boxed{\vec p=2q\,\overrightarrow{NO_c}}.
$$

Il est **non nul, dirigé suivant la bissectrice vers l’oxygène central**.

**I.C — Thermodynamique de la formation de l’ozone**

### Q7

#### Solution

Pour la réaction $3\,\mathrm{O_2(g)}\rightleftharpoons2\,\mathrm{O_3(g)}$, le dioxygène est le corps simple de référence. À $T=298{,}15\,\mathrm K$,

$$
\Delta_{\mathrm r} G^\circ=2\Delta_{\mathrm f} G^\circ(\mathrm{O_3,g}).
$$

Si les données sont fournies en enthalpies de formation et entropies molaires, la même grandeur s’écrit

$$
\Delta_{\mathrm r} G^\circ=2\Delta_{\mathrm f} H^\circ(\mathrm{O_3,g})-T\big[2S_{\mathrm m}^\circ(\mathrm{O_3,g})-3S_{\mathrm m}^\circ(\mathrm{O_2,g})\big].
$$

La page de données manque dans l’exemplaire disponible. Avec la valeur usuelle $\Delta_{\mathrm f} G^\circ(\mathrm{O_3,g})\simeq163{,}2\,\mathrm{kJ\,mol^{-1}}$, on obtient environ $326{,}4\,\mathrm{kJ\,mol^{-1}}$ pour la réaction écrite.

$$
K^\circ=\exp\!\left(-\frac{\Delta_{\mathrm r} G^\circ}{RT}\right).
$$

Avec $R\simeq8{,}314\,\mathrm{J\,mol^{-1}\,K^{-1}}$, il vient

$$
\boxed{K^\circ(25\,^\circ\mathrm C)\simeq6{,}5\times10^{-58}}.
$$

### Q8

#### Solution

Pour des gaz parfaits, avec $p^\circ=1\,\mathrm{bar}$, la loi d’action de masse donne à l’équilibre

$$
K^\circ=\frac{(p_{\mathrm{O_3}}/p^\circ)^2}{(p_{\mathrm{O_2}}/p^\circ)^3}.
$$

La pression partielle recherchée est donc

$$
p_{\mathrm{O_3},\mathrm{eq}}=p^\circ\sqrt{K^\circ\left(\frac{p_{\mathrm{O_2}}}{p^\circ}\right)^3}.
$$

Dans l’air au sol à 1 bar, on prend une fraction molaire de dioxygène de 0,21. À la température de Q7, on trouve

$$
\boxed{p_{\mathrm{O_3},\mathrm{eq}}\simeq2{,}5\times10^{-30}\,\mathrm{bar}}.
$$

Le profil de la figure 1 correspond plutôt à 15 °C au sol. Pour estimer l’effet de cet écart, on suppose l’enthalpie standard de réaction constante sur dix kelvins, de valeur usuelle $+285\,\mathrm{kJ\,mol^{-1}}$. Entre $T_0=298{,}15\,\mathrm K$ et $T=288{,}15\,\mathrm K$, la loi de van ’t Hoff intégrée donne

$$
\ln\frac{K^\circ(T)}{K^\circ(T_0)}=\frac{\Delta_{\mathrm r}H^\circ}{R}\left(\frac1{T_0}-\frac1T\right).
$$

On obtient $K^\circ(T)\simeq1{,}2\times10^{-59}$ et, à même pression de dioxygène,

$$
p_{\mathrm{O_3},\mathrm{eq}}(15\,^\circ\mathrm C)\simeq3{,}3\times10^{-31}\,\mathrm{bar}.
$$

La figure 1 suggère au sol une teneur réelle de l’ordre de $0{,}1$ partie par million, soit une pression de l’ordre de $10^{-7}\,\mathrm{bar}$. **La quantité observée excède de très loin la prévision d’équilibre.**

### Q9

#### Solution

La synthèse de l’ozone est endothermique, avec une enthalpie standard de réaction voisine de $+285\,\mathrm{kJ\,mol^{-1}}$. La loi de van ’t Hoff montre que $K^\circ$ croît avec la température. De plus, le sens direct fait passer de trois à deux moles de gaz. Une détente à température fixée favorise donc le sens inverse.

- Dans la **troposphère**, pression et température diminuent avec l’altitude. Les deux effets favorisent la formation de **dioxygène**.
- À la base de la **stratosphère**, presque isotherme sur la figure 1, la diminution de pression favorise encore le dioxygène. Plus haut, le réchauffement favorise l’ozone tandis que la diminution de pression favorise le dioxygène. **Les seuls sens de variation ne suffisent plus pour conclure.**

**I.D — Cinétique de la formation de l’ozone**

### Q10

#### Solution

À basse altitude, le dioxygène abonde mais l’atmosphère sus-jacente a déjà absorbé l’essentiel des UV de longueur d’onde inférieure à 240 nm. La production de radicaux par (I.1) est faible. À très haute altitude, ces photons sont disponibles mais l’air est raréfié, ce qui limite les rencontres entre $\mathrm O^\bullet$ et $\mathrm{O_2}$ nécessaires à (I.2).

**Une zone intermédiaire réunit les deux conditions de formation.** La figure 1 situe le maximum vers 30 à 35 km, à environ 8 parties par million. Les deux étapes de production seules ne fixent pas quantitativement ce profil.

### Q11

#### Solution

En notant $p_\bullet$ la pression partielle du radical, le prééquilibre (I.1) impose

$$
K_R^\circ=\frac{(p_\bullet/p^\circ)^2}{p_{\mathrm{O_2}}/p^\circ}.
$$

La pression est positive, d’où

$$
\boxed{p_\bullet=\sqrt{K_R^\circ p^\circ p_{\mathrm{O_2}}}}.
$$

### Q12

#### Solution

La réaction simple (I.2) est d’ordre un en chacun des deux réactifs. Dans le modèle des gaz parfaits, sa vitesse volumique vaut

$$
v=k[\mathrm{O_2}][\mathrm O^\bullet].
$$

En utilisant la relation entre concentration et pression partielle puis Q11, on obtient

$$
v=\frac{k\sqrt{K_R^\circ p^\circ}}{(RT)^2}\,p_{\mathrm{O_2}}^{3/2}.
$$

À température et conditions d’irradiation fixées, **l’ordre apparent en pression partielle de dioxygène est $3/2$**.

## Partie II — Découverte de Proxima du Centaure

**II.A — Première observation de l’étoile**

### Q13

#### Solution

Notons $d$ la distance Terre–Proxima et $d_\odot$ la distance Terre–Soleil, voisine de $1{,}50\times10^8\,\mathrm{km}$. L’inégalité triangulaire donne

$$
|d-D_E|\leq d_\odot.
$$

Or, pour $D_E=3{,}99\times10^{13}\,\mathrm{km}$,

$$
\frac{d_\odot}{D_E}\simeq3{,}8\times10^{-6}.
$$

L’écart relatif est de quelques millionièmes au plus. **La distance Terre–Proxima vaut donc elle aussi 4,22 années-lumière à la précision indiquée.**

### Q14

#### Solution

Chaque point de l’étoile envoie sur l’objectif un faisceau pratiquement parallèle. L’image se forme **dans le plan focal image de $L_1$, à 8 m de $O_1$, centrée sur $F'_1$**. Les rayons passant par le centre optique et issus des deux bords opposés du disque se croisent sans déviation.

```text
                              L₁        plan focal
                              ↑              │
  bord supérieur  ↘           │              B₁
                      ╲       │         ╱    │
                          ╲   │    ╱         │
  axe ─────────────────────── O₁ ─────────── F′₁
                          ╱   │    ╲         │
                      ╱       │         ╲    │
  bord inférieur  ↗           │              A₁
                              ↓              │
                              |<--- 8 m ---->|
```

### Q15

#### Solution

Le demi-angle apparent $\beta$ du disque vérifie $\sin\beta=R_E/D_E$. Dans le plan focal, le rayon de l’image vaut $f'_1\tan\beta$. Aux petits angles, le **diamètre** est donc

$$
\boxed{A_1B_1\simeq\frac{2f'_1R_E}{D_E}}.
$$

Avec $R_E=9{,}81\times10^4\,\mathrm{km}$, on obtient

$$
\boxed{A_1B_1\simeq3{,}93\times10^{-8}\,\mathrm m}.
$$

### Q16

#### Solution

L’axe est orienté dans le sens de la lumière. On note $s$ et $s'$ les distances algébriques depuis $O_2$ aux plans intermédiaire et définitif. L’image doit être droite par rapport à l’image intermédiaire, donc $s'=4s$. La relation de Descartes devient

$$
\frac{1}{4s}-\frac{1}{s}=\frac{1}{f'_2}.
$$

On en déduit

$$
s=-\frac{3}{4}f'_2.
$$

Avec $f'_2=-2{,}0\,\mathrm{cm}$, on trouve $s=+1{,}5\,\mathrm{cm}$ puis $s'=+6{,}0\,\mathrm{cm}$. L’objet pour la lentille divergente est virtuel et l’image définitive réelle. Il faut intercepter le faisceau avant sa convergence en $F'_1$.

$$
O_1O_2=f'_1-s.
$$

$$
\boxed{O_1O_2=7{,}985\,\mathrm m}.
$$

### Q17

#### Solution

Voici la disposition autour de la seule lentille de projection. Les cotes sont en centimètres, comptées depuis $O_2$.

```text
                 L₂                                      B′
                 ↓                                       │
                 │                                       │
                 │         B₁                            │
  ─── F′₂ ────── O₂ ────── F′₁ ── F₂ ────────────────────┼──→
                 │         A₁                            │
                 │                                       │
                 ↑                                       │
                                                         A′
       −2        0        1,5    2                       6
```

$B_1$ et $B'$ sont alignés avec $O_2$. Un rayon incident parallèle à l’axe, à la hauteur de $B_1$, ressort suivant la droite joignant $F'_2$ au point d’incidence. Il coupe la droite $O_2B_1$ en $B'$. La construction de $A'$ est symétrique. **L’objet virtuel $A_1B_1$ se situe entre la lentille et $F_2$.**

### Q18

#### Solution

Le diamètre géométrique définitif vaut

$$
A'B'=4A_1B_1.
$$

$$
A'B'\simeq0{,}157\,\mathrm{\mu m}.
$$

Un cristal de chlorure d’argent de $10\,\mathrm{\mu m}$ est plus de soixante fois plus grand. **L’étoile est vue comme ponctuelle sur la plaque** dans le modèle géométrique.

### Q19

#### Solution

Pour $N_{\mathrm{pix}}$ pixels carrés jointifs répartis sur une surface de côtés $L$ et $l$, le pas est

$$
d_{\mathrm{pix}}=\sqrt{\frac{Ll}{N_{\mathrm{pix}}}}.
$$

La surface de $24\times36\,\mathrm{mm^2}$ est partagée entre $10^8$ pixels. Il vient

$$
d_{\mathrm{pix}}\simeq2{,}94\,\mathrm{\mu m}.
$$

Le diamètre géométrique vaut environ un dix-neuvième de ce pas. **Le disque stellaire reste non résolu sur le CCD.**

### Q20

#### Solution

Notons $\ell$ le rapport des puissances totales **dans le visible** émises par Proxima et par le Soleil. Pour deux émissions isotropes, les éclairements énergétiques décroissent comme l’inverse du carré de la distance. Avec l’éclairement solaire $I_\odot=600\,\mathrm{W\,m^{-2}}$,

$$
I_E=I_\odot\,\ell\left(\frac{d_\odot}{D_E}\right)^2.
$$

L’objectif intercepte une aire $S_1=\pi D_1^2/4$. En négligeant les pertes optiques et en représentant le visible par $\lambda_{\mathrm{obs}}$, le nombre moyen d’électrons collectés vaut

$$
N_e=\mathrm{QE}\,\frac{I_E S_1\Delta t\,\lambda_{\mathrm{obs}}}{hc}.
$$

Pour $D_1=0{,}50\,\mathrm m$ et $\Delta t=720\,\mathrm s$, l’aire vaut environ $0{,}196\,\mathrm{m^2}$. À 600 nm, l’énergie d’un photon vaut $3{,}31\times10^{-19}\,\mathrm J$. Avec un rendement quantique de 30 %,

$$
\boxed{N_e\simeq1{,}08\times10^{12}\,\ell}.
$$

La charge des électrons est $q=-eN_e$, d’où

$$
\boxed{q\simeq-1{,}73\times10^{-7}\,\ell\,\mathrm C}.
$$

La valeur de $\ell$ ne figure pas dans les pages disponibles. À titre d’estimation, **si les deux astres émettaient la même puissance visible par unité de surface**, on aurait $\ell=(R_E/R_\odot)^2$. Pour un rayon solaire usuel de $6{,}96\times10^5\,\mathrm{km}$, cela donnerait environ $2{,}1\times10^{10}$ électrons et une charge de module $3{,}4\,\mathrm{nC}$. Cette hypothèse surestime vraisemblablement le signal d’une naine rouge plus froide que le Soleil.

### Q21

#### Solution

Pour une ouverture circulaire, on estime le rayon angulaire de la tache centrale de diffraction par

$$
\theta_{\mathrm d}\simeq1{,}22\frac{\lambda_{\mathrm{obs}}}{D_1}.
$$

$$
\theta_{\mathrm d}\simeq1{,}46\times10^{-6}\,\mathrm{rad}.
$$

Le diamètre apparent de l’étoile, voisin de $4{,}9\times10^{-9}\,\mathrm{rad}$, est bien inférieur à cet angle. Le rayon de la tache intermédiaire $f'_1\theta_{\mathrm d}$ vaut environ $12\,\mathrm{\mu m}$. Au grandissement 4, le diamètre de la tache définitive vaut

$$
d_{\mathrm{tache}}\simeq 8f'_1\theta_{\mathrm d}.
$$

$$
d_{\mathrm{tache}}\simeq94\,\mathrm{\mu m}.
$$

**La diffraction empêche de résoudre le disque et étale le signal** sur environ 32 pas de pixels en diamètre. Elle n’interdit pas de détecter l’étoile ou de repérer le centre de la tache.

**II.B — Mesure de la distance entre la Terre et l’étoile**

### Q22

#### Solution

La valeur donnée correspond au déplacement angulaire **total** entre les deux positions opposées de la figure 4. La base de mesure est donc le diamètre de l’orbite terrestre, assimilée à un cercle. Avec $1\,\mathrm{mas}=\pi/(180\times3600\times10^3)\,\mathrm{rad}$,

$$
P_E\simeq7{,}49\times10^{-6}\,\mathrm{rad}.
$$

Chaque demi-triangle rectangle donne

$$
D_E=\frac{d_\odot}{\tan(P_E/2)}.
$$

En prenant $d_\odot\simeq1{,}496\times10^{11}\,\mathrm m$ et en linéarisant la tangente,

$$
\boxed{D_E\simeq3{,}99\times10^{16}\,\mathrm m}.
$$

Une année-lumière valant environ $9{,}46\times10^{15}\,\mathrm m$, on retrouve **4,22 années-lumière**, en accord avec l’énoncé.

### Q23

#### Solution

D’après la première loi de Kepler, **la Terre parcourt une ellipse de faible excentricité dont le Soleil occupe un foyer**. Notons $a_\oplus$ le demi-grand axe et $e_\oplus$ l’excentricité, non nulle. La distance varie de $a_\oplus(1-e_\oplus)$ au périhélie à $a_\oplus(1+e_\oplus)$ à l’aphélie.

**II.C — Mesure du rayon de l’étoile**

**II.C.1) Source ponctuelle sur l’axe**

### Q24

#### Solution

On oriente l’axe des $x$ vers le haut, du côté de $T_1$ sur la figure 5. On retranche du chemin par $T_2$ celui par $T_1$. Les deux trous sont sur un même front d’onde incident. Après diffraction, les deux rayons qui aboutissent en $M$ sont parallèles à $O_1M$ avant la lentille.

```text
                            L₁
                            U₁
                      ↗     │  ╲
  S →───── T₁   ↗           │     ╲
            ·               │        ╲
             ·              │           ● M
  axe ────────·──────────── O₁ ──────╱──┼ F′₁
               ·            │     ╱
                ·           U₂ ╱
                 H    ↗
  S →───── T₂  ↗
```

Les points $U_1$ et $U_2$ sont sur la lentille. On projette $T_1$ orthogonalement en $H$ sur le rayon $T_2U_2$. Par retour inverse de la lumière, les chemins optiques de $M$ à $T_1$ et à $H$ sont égaux, car ces deux points sont dans le même plan d’onde. Pour $x>0$, **le supplément de marche est le segment $T_2H$** dans l’air d’indice assimilé à 1.

### Q25

#### Solution

Soit $\theta$ l’angle orienté de $O_1M$ avec l’axe. La projection de Q24 donne $\delta_S=a\sin\theta$. Dans le plan focal, $\tan\theta=x/f'_1$. Dans les conditions de Gauss, en divisant la différence de marche par la longueur d’onde, on obtient

$$
\boxed{p_S(M)\simeq\frac{a x}{\lambda_{\mathrm{obs}}f'_1}}.
$$

### Q26

#### Solution

Les franges brillantes correspondent aux ordres entiers, les sombres aux ordres demi-entiers non entiers. Les lieux d’ordre fixé sont des droites d’abscisse constante. Les franges sont **rectilignes, perpendiculaires à $T_1T_2$ et équidistantes**. L’interfrange, qui correspond à une variation d’ordre de un, vaut

$$
\boxed{i_{\mathrm f}=\frac{\lambda_{\mathrm{obs}}f'_1}{a}}.
$$

La frange passant par $F'_1$ est brillante. L’enveloppe de diffraction de chaque trou limite l’étendue visible de la figure.

### Q27

#### Solution

Pour deux trous également éclairés, en notant $I_0$ l’intensité moyenne sur un interfrange,

$$
\boxed{I(M)=I_0\left[1+\cos\!\left(\frac{2\pi a x}{\lambda_{\mathrm{obs}}f'_1}\right)\right]}.
$$

**II.C.2) Source étendue**

### Q28

#### Solution

Le point $S'$ est au-dessus de l’axe. Les deux rayons incidents parallèles descendent sous l’angle $\alpha/2$. Les directions sélectionnées après les trous sont les mêmes qu’en Q24 pour le même point $M$.

```text
    depuis S′                L₁
      ↘                      U₁
          ↘            ↗     │  ╲
              T₁  ↗          │     ╲
             ·  ·            │        ╲
            ·    ·           │           ● M
  ─────────·──────·───────── O₁ ──────╱──┼ F′₁
    ↘     ·        ·         │     ╱
        J           ·        U₂ ╱
           ↘         H  ↗
              T₂  ↗
```

$J$ est le projeté orthogonal de $T_1$ sur le rayon incident arrivant en $T_2$. Le front d’onde incident passe par $T_1$ et $J$. Le front associé à $M$ passe par $T_1$ et $H$. Pour $x>0$, **le chemin par le trou inférieur comporte les deux suppléments $JT_2$ et $T_2H$**.

### Q29

#### Solution

Le premier supplément vaut $a\sin(\alpha/2)$. Le second est celui de Q25. Avec la même convention de signe,

$$
\delta_{S'}=a\left[\sin(\alpha/2)+\sin\theta\right].
$$

Au premier ordre en angles,

$$
\boxed{p_{S'}(M)\simeq\frac{a}{\lambda_{\mathrm{obs}}}\left(\frac{x}{f'_1}+\frac{\alpha}{2}\right)}.
$$

La frange centrale de $S'$ est décalée vers les $x$ négatifs, conformément au renversement de l’image par l’objectif.

### Q30

#### Solution

Les deux sources étant incohérentes entre elles, leurs intensités s’ajoutent. Le décalage en nombre de franges est indépendant de $M$.

$$
\Delta p=p_{S'}-p_S.
$$

$$
\Delta p\simeq\frac{a\alpha}{2\lambda_{\mathrm{obs}}}.
$$

Pour deux contributions de même intensité moyenne, l’addition des deux cosinus donne une modulation proportionnelle à $\cos(\pi\Delta p)$. Le premier zéro est atteint pour $\Delta p=1/2$, donc

$$
\boxed{a_{\min}=\frac{\lambda_{\mathrm{obs}}}{\alpha}}.
$$

Si les intensités moyennes diffèrent, le contraste est minimal mais ne s’annule pas complètement.

### Q31

#### Solution

Le diamètre angulaire de $1{,}02\pm0{,}08\,\mathrm{mas}$ donne

$$
\alpha\simeq(4{,}95\pm0{,}39)\times10^{-9}\,\mathrm{rad}.
$$

À 600 nm, la base du modèle à deux points vaut

$$
\boxed{a_{\min}\simeq121\,\mathrm m}.
$$

Les bornes angulaires donnent des bases comprises entre 113 et 132 m. Cet écartement est très supérieur aux 50 cm du diamètre de l’objectif. **Il faut combiner des faisceaux collectés par des instruments distants.**

On peut ainsi retrouver le rayon stellaire en utilisant Q22.

$$
R_E\simeq\frac{D_E\alpha}{2}.
$$

$$
\boxed{R_E\simeq(9{,}9\pm0{,}8)\times10^4\,\mathrm{km}}.
$$

L’intervalle, calculé à distance fixée, contient la valeur annoncée.

### Q32

#### Solution

Chaque élément du disque stellaire donne un système de même interfrange, décalé selon sa direction apparente. Les éléments sont incohérents entre eux. Pour une petite base, les maxima se superposent presque. Lorsque $a\alpha$ devient de l’ordre de $\lambda_{\mathrm{obs}}$, les décalages couvrent environ une frange du bord inférieur au bord supérieur. De nombreux maxima compensent alors des minima.

**Le modèle à deux points donne l’échelle de la perte de contraste.** La répartition de luminosité sur le disque détermine la position exacte d’un éventuel zéro de visibilité.

## Partie III — Voyager vers Proxima du Centaure

### Q33

#### Solution

Dans le vide sans charge ni courant, le champ électrique vérifie l’équation de d’Alembert

$$
\Delta\vec E-\frac{1}{c^2}\frac{\partial^2\vec E}{\partial t^2}=\vec 0.
$$

Pour la dépendance $\exp[j(\omega t-kx)]$, on obtient $k^2=\omega^2/c^2$. Pour une propagation vers les $x$ croissants,

$$
\boxed{k=\frac{\omega}{c}}.
$$

La propagation de cette onde plane dans le vide est **non dispersive et sans atténuation**. La vitesse de phase est indépendante de la fréquence et le nombre d’onde est réel.

### Q34

#### Solution

On souligne les champs complexes. L’équation de Maxwell-Faraday s’écrit pour l’onde incidente

$$
-jk\,\vec u_x\times\underline{\vec E}_i=-j\omega\,\underline{\vec B}_i.
$$

Puisque $\vec u_x\times\vec u_y=\vec u_z$, Q33 donne

$$
\boxed{\underline{\vec B}_i=\frac{E_0}{c}\exp[j(\omega t-kx)]\,\vec u_z}.
$$

Les deux champs sont en phase et transversaux.

### Q35

#### Solution

Pour les champs réels, le vecteur de Poynting incident s’écrit

$$
\vec\Pi_i=\frac{E_0^2}{\mu_0c}\cos^2(\omega t-kx)\,\vec u_x.
$$

La moyenne temporelle du carré du cosinus vaut $1/2$. Avec $\mu_0\varepsilon_0 c^2=1$,

$$
\boxed{\langle\vec\Pi_i\rangle=\frac{\varepsilon_0 c E_0^2}{2}\,\vec u_x}.
$$

### Q36

#### Solution

Le rapport des amplitudes du terme de déplacement et du terme de conduction de (III.1) vaut

$$
\eta=\frac{\varepsilon_0\omega}{\gamma}.
$$

À 600 nm, la pulsation $\omega=2\pi c/\lambda_{\mathrm{obs}}$ vaut environ $3{,}14\times10^{15}\,\mathrm{rad\,s^{-1}}$. Avec la conductivité imposée $\gamma=4{,}5\times10^7\,\mathrm{S\,m^{-1}}$ et $\varepsilon_0\simeq8{,}85\times10^{-12}\,\mathrm{F\,m^{-1}}$,

$$
\eta\simeq6{,}2\times10^{-4}.
$$

Ce rapport reste de l’ordre de $10^{-3}$ ou moins dans le visible et diminue dans l’infrarouge. On néglige le terme de déplacement, d’où l’**équation de diffusion**

$$
\boxed{\Delta\vec E_t\simeq\mu_0\gamma\frac{\partial\vec E_t}{\partial t}}.
$$

### Q37

#### Solution

En reportant la dépendance $\exp[j(\omega t-k_mx)]$ dans l’équation simplifiée,

$$
k_m^2=-j\mu_0\gamma\omega.
$$

Comme $(1-j)^2=-2j$, on introduit la longueur

$$
\boxed{\delta=\sqrt{\frac{2}{\mu_0\gamma\omega}}}.
$$

La solution admissible dans le demi-espace doit décroître lorsque $x$ augmente. On retient

$$
\boxed{\vec k_m=\frac{1-j}{\delta}\,\vec u_x}.
$$

En effet,

$$
\exp[j(\omega t-k_mx)]=\exp(-x/\delta)\exp[j(\omega t-x/\delta)].
$$

L’**épaisseur de peau** $\delta$ est la distance sur laquelle l’amplitude est divisée par $\mathrm e$.

### Q38

#### Solution

Pour l’or du modèle, avec $\mu_0\simeq4\pi\times10^{-7}\,\mathrm{H\,m^{-1}}$ et la pulsation de Q36,

$$
\delta\simeq3{,}36\,\mathrm{nm}.
$$

On peut choisir **une épaisseur $a=20\,\mathrm{nm}$**, soit près de six épaisseurs de peau. Le facteur d’atténuation en amplitude à la face arrière est alors $\exp(-a/\delta)\simeq2{,}6\times10^{-3}$. L’effet en retour de cette face est négligeable.

Pour une couche uniforme de surface $S=100\,\mathrm{m^2}$ et de masse volumique $\rho=1{,}93\times10^4\,\mathrm{kg\,m^{-3}}$,

$$
m=\rho Sa.
$$

$$
\boxed{m\simeq3{,}9\times10^{-2}\,\mathrm{kg}}.
$$

Cette estimation concerne la couche d’or seule à la longueur d’onde retenue.

### Q39

#### Solution

La figure 6 présente des oscillations dans le vide en amont, une décroissance dans le métal et un plateau non nul au-delà de la face arrière. Une partie de l’onde traverse la couche mince malgré la forte atténuation dans le métal. On retrouve l’analogie avec **l’effet tunnel à travers une barrière de largeur finie**.

Il faut préciser la grandeur tracée. Dans le vide en amont, les ondes incidente et réfléchie interfèrent. Pour une amplitude de réflexion complexe $r$ de module $\sqrt R$, le carré du champ électrique complexe normalisé vaut

$$
\frac{\lVert\underline{\vec E}_i+\underline{\vec E}_r\rVert^2}{E_0^2}=1+R+2\sqrt R\cos(2kx+\arg r).
$$

Cette grandeur oscille autour de $1+R$. En revanche, les termes croisés s’annulent dans le flux d’énergie moyen. Si $I$ est la puissance surfacique incidente,

$$
\boxed{\langle\vec\Pi\rangle_{\mathrm{amont}}=I(1-R)\,\vec u_x}.
$$

**Les oscillations ne peuvent donc pas représenter la norme du vecteur de Poynting moyen** annoncée par le texte de la figure 6. Dans le métal, le flux diminue par effet Joule. En aval, il vaut $\mathcal T I$ avec $\mathcal T=1-R-\mathcal A$, où $\mathcal A$ est la fraction absorbée. Le plateau normalisé $1-R$ correspond à une absorption négligée.

### Q40

#### Solution

À incidence normale, le nombre de photons reçus par seconde est $IS/(h\nu)$. Chaque photon a une quantité de mouvement de norme $h\nu/c$. Un photon réfléchi en cède le double à la voile, un photon absorbé en cède la totalité et un photon transmis sans déviation n’en cède aucune. Ainsi,

$$
\vec F=\frac{IS}{c}(2R+\mathcal A)\,\vec u_x.
$$

Pour une voile mince sans absorption, le facteur est $2R$. Pour la voile opaque de Q38, toute l’énergie non réfléchie est absorbée, donc

$$
\boxed{\vec F=\frac{IS}{c}(1+R)\,\vec u_x}.
$$

Avec $I\simeq1000\,\mathrm{W\,m^{-2}}$, une surface de $100\,\mathrm{m^2}$ et une réflexion presque totale,

$$
\boxed{F\simeq6{,}7\times10^{-4}\,\mathrm N}.
$$

La poussée s’éloigne du Soleil et reste inférieure au millinewton.

## Partie IV — Une exoplanète : Proxima Centauri b

**IV.A — Étude du mouvement du système {étoile + planète}**

### Q41

#### Solution

Posons $M=M_E+M_P$. Dans la définition du centre de masse, on choisit $A=E$. Il vient

$$
M\overrightarrow{EG}=M_P\overrightarrow{EP}.
$$

Par différence avec $\overrightarrow{EP}$, on obtient

$$
\boxed{\overrightarrow{GP}=\frac{M_E}{M_E+M_P}\overrightarrow{EP}}.
$$

Pour une planète de masse négligeable, $G$ tend vers $E$. Inversement, si la planète est beaucoup plus massive, $G$ tend vers $P$. À masses égales, $G$ est au milieu du segment, comme attendu.

### Q42

#### Solution

On note $\mathcal G$ la constante gravitationnelle et $\vec r=\overrightarrow{EP}$. Dans le référentiel galiléen d’origine $G$, la seule force appliquée à la planète est l’attraction de l’étoile.

$$
M_P\frac{\mathrm d^2\overrightarrow{GP}}{\mathrm dt^2}=-\frac{\mathcal G M_E M_P}{r^3}\vec r.
$$

Les masses étant constantes, la dérivée seconde de la relation de Q41 donne

$$
\frac{\mathrm d^2\overrightarrow{GP}}{\mathrm dt^2}=\frac{M_E}{M}\ddot{\vec r}.
$$

Après simplification,

$$
\boxed{\ddot{\vec r}=-\frac{\mathcal G(M_E+M_P)}{r^3}\vec r}.
$$

### Q43

#### Solution

Le point $F$ défini par $\overrightarrow{GF}=\vec r$ décrit un cercle. Son accélération est radiale d’après Q42, donc sa composante tangentielle est nulle. Le mouvement est uniforme, de vitesse angulaire $2\pi/T$. En identifiant les normes des accélérations,

$$
\frac{4\pi^2r}{T^2}=\frac{\mathcal G(M_E+M_P)}{r^2}.
$$

On retrouve la **troisième loi de Kepler pour deux corps**.

$$
\boxed{\frac{r^3}{T^2}=\frac{\mathcal G(M_E+M_P)}{4\pi^2}}.
$$

### Q44

#### Solution

D’après Q41,

$$
\overrightarrow{GE}=-\frac{M_P}{M_E+M_P}\overrightarrow{GF}.
$$

L’étoile décrit donc un **cercle à vitesse angulaire constante**, en opposition avec $F$, de même période $T$. En divisant la circonférence de son orbite par la période,

$$
\boxed{v_E=\frac{2\pi r}{T}\frac{M_P}{M_E+M_P}}.
$$

**IV.B — Résultats ayant conduit à la découverte de la planète Proxima Centauri b**

### Q45

#### Solution

La projection de la direction de visée dans le plan orbital a pour norme $\sin i$. Après retrait de la vitesse du centre de masse, la composante vers l’observateur est sinusoïdale. On choisit l’origine des temps à l’éloignement le plus rapide.

$$
V(t)=-v_E\sin i\cos\!\left(\frac{2\pi t}{T}\right).
$$

En éliminant $r$ entre Q43 et Q44, on obtient la demi-amplitude de vitesse radiale

$$
K=\left(\frac{2\pi\mathcal G}{T}\right)^{1/3}\frac{M_P\sin i}{(M_E+M_P)^{2/3}}.
$$

Avec la convention Doppler de l’énoncé,

$$
\boxed{\frac{f_{\mathrm{obs}}-f_{\mathrm{em}}}{f_{\mathrm{em}}}=-\frac{K}{c}\cos\!\left(\frac{2\pi t}{T}\right)}.
$$

Dans le cas le plus favorable, la ligne de visée est dans le plan orbital et $\sin i=1$. **À l’extrémum négatif, on retrouve la formule de Bouchy pour $e=0$.** Son facteur $1/\sqrt{1-e^2}$ tient compte de l’excentricité. La formule citée donne une amplitude avec un choix de signe, tandis que le décalage instantané change de signe au cours de la révolution.

### Q46

#### Solution

Sur la courbe ajustée des vitesses, on détermine $T$ en divisant l’intervalle entre deux maxima éloignés par le nombre de périodes qui les séparent. La demi-amplitude est

$$
K=\frac{V_{\max}-V_{\min}}{2}.
$$

En élevant la relation de Q45 au cube,

$$
\frac{(M_P\sin i)^3}{(M_E+M_P)^2}=\frac{K^3T}{2\pi\mathcal G}.
$$

Pour $M_P\ll M_E$, on en déduit

$$
\boxed{M_P\sin i\simeq K\left(\frac{TM_E^2}{2\pi\mathcal G}\right)^{1/3}}.
$$

Avec $M_E=2{,}44\times10^{29}\,\mathrm{kg}$ et $\mathcal G\simeq6{,}67\times10^{-11}\,\mathrm{m^3\,kg^{-1}\,s^{-2}}$, le résultat directement exploitable est

$$
M_P\sin i\simeq2{,}31\times10^{24}\,\mathrm{kg}\,\frac{K}{1\,\mathrm{m\,s^{-1}}}\left(\frac{T}{1\,\mathrm{jour}}\right)^{1/3}.
$$

**La figure 8 est tronquée dans l’exemplaire disponible.** Pour un contrôle indépendant, la courbe ajustée du même système reproduite en figure 4 du sujet ENS PC, Physique C 2019, donne une période proche de 11,2 jours et une excursion crête à crête d’environ $2{,}8\,\mathrm{m\,s^{-1}}$. Ces valeurs conduisent, pour $K\simeq1{,}4\,\mathrm{m\,s^{-1}}$, à

$$
\boxed{M_P\sin i\simeq7{,}2\times10^{24}\,\mathrm{kg}}.
$$

C’est environ **1,2 masse terrestre**, compatible à la précision graphique avec les 1,3 annoncées. Le rapport de cette masse à celle de l’étoile est voisin de $3\times10^{-5}$. Pour une orbite vue par la tranche, la masse ainsi calculée est celle de la planète. Pour une inclinaison inconnue, la mesure fournit une **masse minimale**.

## Bilan

L’équilibre thermique prédit une teneur infime en ozone. La photodissociation du dioxygène explique pourquoi l’irradiation et la densité de l’air interviennent ensemble.

Pour Proxima, la parallaxe fixe la distance à 4,22 années-lumière. Une base interférométrique de l’ordre de 120 m donne accès au diamètre angulaire et, avec la distance, à un rayon voisin de $10^5\,\mathrm{km}$. Le disque reste inaccessible à l’objectif de 50 cm seul.

La voile de 100 mètres carrés reçoit une poussée inférieure au millinewton près de la Terre. Enfin, les oscillations de vitesse de l’étoile révèlent une planète de masse minimale voisine de celle de la Terre.
