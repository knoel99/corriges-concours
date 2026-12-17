# Mines-Ponts MP — Chimie 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c387543db1c182624b27f16e3400be058e747eee#diff-dd0be67f1733f528cf5670bbbe2c7e2c4f52cce13bdc0251dc92d0f6d56108a8) |

## Présentation du sujet

L’épreuve comporte vingt questions en trois parties indépendantes, à traiter en 1 h 30 sans calculatrice. La première partie étudie la production de dihydrogène, puis son stockage dans un alliage fer–titane. La deuxième relie la réaction d’une pile zinc–air à sa tension, à sa durée de fonctionnement et à l’énergie fournie. La troisième est un dosage du glucose en retour, interprété à l’aide de la chimie de l’iode.

## Partie 1. La filière hydrogène

**Production de dihydrogène par hydrolyse catalytique du tétrahydruroborate de sodium**

### Q1
#### Solution

Le bore neutre possède cinq électrons. Sa configuration électronique fondamentale est :

$$\boxed{1s^2\,2s^2\,2p^1}$$

Les trois électrons de valence sont ceux de la couche $n=2$. Dans l’ordre $(n,\ell,m_\ell,m_s)$, des quadruplets possibles pour les deux électrons $2s$, puis pour l’électron $2p$, sont :

$$\left(2,0,0,+\tfrac12\right),\qquad
\left(2,0,0,-\tfrac12\right),\qquad
\left(2,1,0,+\tfrac12\right).$$

Les deux électrons de la même orbitale $2s$ ont des spins opposés. Pour l’électron $2p$, le choix de $m_\ell$ parmi $-1,0,1$ n’est pas unique.

### Q2
#### Solution

L’ion possède $3+4+1=8$ électrons de valence. Ils forment quatre liaisons simples B–H ; il ne reste aucun doublet non liant sur B. La représentation de Lewis est :

$$\left[\begin{array}{c}
\mathrm{H}\\
\vert\\
\mathrm{H}{-}\mathrm{B}{-}\mathrm{H}\\
\vert\\
\mathrm{H}
\end{array}\right]^-$$

La charge formelle du bore est $-1$. D’après le modèle VSEPR, les quatre doublets liants autour de B donnent un ion de type $\mathrm{AX_4}$, de **géométrie tétraédrique**.

### Q3
#### Solution

L’eau est en excès et une mole de $\mathrm{BH_4^-}$ fournit quatre moles de $\mathrm{H_2}$. La quantité initiale d’hydrure est $CV$, soit $1{,}0\,\mathrm{mol}$. Pour une hydrolyse totale :

$$V(\mathrm{H_2})=4CVV_m.$$

Avec le volume molaire de l’annexe, $V_m=24\,\mathrm{L\,mol^{-1}}$, on obtient :

$$\boxed{V(\mathrm{H_2})=96\,\mathrm L}$$

### Q4
#### Solution

**Non, le volume final n’est pas plus élevé.** Le platine accélère l’hydrolyse, mais ne modifie ni la stœchiométrie ni la constante d’équilibre. À température et pression identiques, le même volume final est atteint plus rapidement.

**Stockage du dihydrogène**

### Q5
#### Solution

Projection de la maille suivant un axe du cube :

```text
Fe -------- Fe
 |          |
 |    Ti    |
 |          |
Fe -------- Fe
```

**À chaque coin de la projection se superposent deux Fe**, l’un à la cote $z=0$, l’autre à la cote $z=a$. **Le Ti est unique**, au centre du cube, à la cote $z=a/2$. Il y a ainsi un Fe à chacun des huit sommets et un Ti au point de coordonnées réduites $(1/2,1/2,1/2)$.

### Q6
#### Solution

La distance entre un sommet et le centre est la moitié de la grande diagonale du cube. Le contact Fe–Ti impose :

$$\frac{\sqrt3\,a}{2}=R_{\mathrm{Fe}}+R_{\mathrm{Ti}}.$$

On en déduit $a=2(R_{\mathrm{Fe}}+R_{\mathrm{Ti}})/\sqrt3$. Avec les rayons en picomètres et l’approximation $\sqrt3\simeq1{,}8$ de l’annexe :

$$\boxed{a\simeq3{,}0\times10^2\,\mathrm{pm}}$$

Cette distance est supérieure au diamètre du fer, $250\,\mathrm{pm}$ : il n’y a pas contact Fe–Fe le long d’une arête.

### Q7
#### Solution

Le centre d’une face est entouré de quatre Fe aux sommets de cette face, à la distance $a/\sqrt2$, et de deux Ti aux centres des cubes adjacents, à la distance $a/2$. Les six sommets ne sont pas équidistants du centre : **l’octaèdre B n’est pas régulier**.

Le rayon maximal d’un atome inséré au centre sans déplacer ces voisins est :

$$r_B=\min\left(\frac{a}{\sqrt2}-R_{\mathrm{Fe}},\frac a2-R_{\mathrm{Ti}}\right).$$

Avec la valeur de Q6, l’espace libre en rayon est voisin de $90\,\mathrm{pm}$ vers les Fe, mais de seulement $5\,\mathrm{pm}$ vers les Ti. Le rayon de H étant de $35\,\mathrm{pm}$, **l’occupation du centre du site impose une déformation**, car les Ti sont trop proches.

### Q8
#### Solution

Les huit Fe des sommets comptent chacun pour $1/8$, soit **un Fe par maille**. Le Ti central appartient entièrement à la maille, soit **un Ti**. Les six H aux centres des faces sont chacun partagés entre deux mailles, soit **trois H par maille**. La formule est donc :

$$\boxed{\mathrm{FeTiH_3}}$$

### Q9
#### Solution

Pour stocker l’équivalent d’une mole de $\mathrm{H_2}$, il faut loger $2N_A$ atomes H. À raison de trois H par maille de volume $a^3$, le volume molaire demandé est :

$$\begin{aligned}
V_m'&=\frac{2N_A}{3}\,a^3\\
&\simeq1{,}08\times10^{-5}\,\mathrm{m^3\,mol^{-1}}.
\end{aligned}$$

Ainsi, en conservant le paramètre de maille de Q6 comme demandé :

$$\boxed{V_m'\simeq1{,}1\times10^{-2}\,\mathrm{L\,mol^{-1}}}$$

Le rapport $V_m/V_m'$ vaut environ $2{,}2\times10^3$. **À quantité d’hydrogène égale, le volume de l’alliage est environ deux mille fois inférieur à celui du gaz à 1 bar et 25 °C.**

## Partie 2. Piles zinc–air

### Q10
#### Solution

À la décharge, le zinc est oxydé. En milieu basique, sa demi-équation est :

$$\mathrm{Zn}+2\,\mathrm{OH^-}\longrightarrow\mathrm{ZnO}+\mathrm{H_2O}+2\,\mathrm{e^-}.$$

**L’électrode de zinc, dans la zone H, est l’anode.** Elle fournit les électrons au circuit extérieur. Le revêtement $A_1$, au contact du zinc, constitue la **borne négative**.

À l’électrode à air, le dioxygène est réduit :

$$\mathrm{O_2}+2\,\mathrm{H_2O}+4\,\mathrm{e^-}\longrightarrow4\,\mathrm{OH^-}.$$

**L’électrode alimentée en air par l’orifice C est la cathode.** Le revêtement $A_2$, du côté de l’entrée d’air, constitue la **borne positive**.

### Q11
#### Solution

La force électromotrice standard est la différence entre les potentiels standard de réduction à la cathode et à l’anode :

$$e^\circ=E^\circ(\mathrm{O_2/H_2O})-E^\circ(\mathrm{ZnO/Zn}).$$

En retranchant $-0{,}43\,\mathrm V$ à $1{,}23\,\mathrm V$, on obtient :

$$\boxed{e^\circ=1{,}66\,\mathrm V}$$

Les potentiels sont tous deux fournis à pH nul ; les protons s’éliminent du bilan global.

### Q12
#### Solution

Pour la réaction $2\,\mathrm{Zn(s)}+\mathrm{O_2(g)}\longrightarrow2\,\mathrm{ZnO(s)}$, les grandeurs standard de réaction sont :

$$\begin{aligned}
\Delta_\mathrm r H^\circ
&=2\Delta_\mathrm f H^\circ(\mathrm{ZnO})-2\Delta_\mathrm f H^\circ(\mathrm{Zn})-\Delta_\mathrm f H^\circ(\mathrm{O_2})\\
&=-700\,\mathrm{kJ\,mol^{-1}},\\
\Delta_\mathrm r S^\circ
&=2S^\circ(\mathrm{ZnO})-2S^\circ(\mathrm{Zn})-S^\circ(\mathrm{O_2})\\
&=-200\,\mathrm{J\,K^{-1}\,mol^{-1}}.
\end{aligned}$$

À $298\,\mathrm K$, la relation $\Delta_\mathrm r G^\circ=\Delta_\mathrm r H^\circ-T\Delta_\mathrm r S^\circ$ donne :

$$\boxed{\Delta_\mathrm r G^\circ\simeq-6{,}4\times10^2\,\mathrm{kJ\,mol^{-1}}}$$

La constante, sans dimension, vérifie :

$$K^\circ=\exp\left(-\frac{\Delta_\mathrm r G^\circ}{RT}\right).$$

Avec $R\simeq8\,\mathrm{J\,K^{-1}\,mol^{-1}}$, on trouve $\ln K^\circ\simeq269$, soit **une constante de l’ordre de $10^{117}$ avec ces données arrondies**. L’oxydation du zinc par le dioxygène est thermodynamiquement très favorisée.

### Q13
#### Solution

La réaction écrite en Q12 met en jeu quatre électrons : chaque Zn en cède deux. D’après $\Delta_\mathrm r G^\circ=-4Fe^\circ$ :

$$e^\circ=-\frac{\Delta_\mathrm r G^\circ}{4F}.$$

Avec l’enthalpie libre en joules par mole et $F\simeq10^5\,\mathrm{C\,mol^{-1}}$ :

$$\boxed{e^\circ\simeq1{,}6\,\mathrm V}$$

L’accord avec Q11 est satisfaisant compte tenu des arrondis.

### Q14
#### Solution

Le dioxygène étant fourni par l’air, on suppose tout le zinc utilisable. La charge maximale débitée vaut :

$$\begin{aligned}
Q_{\max}&=2F\frac{m_{\mathrm{Zn}}}{M_{\mathrm{Zn}}}\\
&\simeq2{,}0\times10^3\,\mathrm C.
\end{aligned}$$

À courant constant, la durée de décharge est $Q_{\max}/I$. Avec $I=8{,}0\times10^{-4}\,\mathrm A$ :

$$\boxed{\Delta t\simeq2{,}5\times10^6\,\mathrm s}$$

Cela représente environ $6{,}9\times10^2\,\mathrm h$, soit **29 jours**.

### Q15
#### Solution

L’énergie électrique fournie à la tension de fonctionnement $U$ est $W=UQ_{\max}$. Avec $U=1{,}5\,\mathrm V$ :

$$\boxed{W\simeq3{,}0\times10^3\,\mathrm J}$$

Cela correspond à environ $0{,}83\,\mathrm{Wh}$.

## Partie 3 – Énergie du sportif

### Q16
#### Solution

Le nombre d’oxydation de l’iode est **$0$ dans $\mathrm{I_2}$**, corps simple, et **$-1$ dans $\mathrm{I^-}$**, ion monoatomique.

Dans $\mathrm{IO_3^-}$, les trois oxygènes sont au nombre d’oxydation $-2$. L’équation $x+3(-2)=-1$ donne **$+5$ pour l’iode**.

### Q17
#### Solution

À pH fixé, les formes les plus oxydées sont favorisées aux potentiels les plus élevés. Dans la partie acide du diagramme, les domaines se succèdent de bas en haut dans l’ordre des nombres d’oxydation $-1$, $0$, $+5$. D’où :

| Domaine | Espèce |
|---|---|
| **A** | $\mathrm{I^-}$ |
| **B** | $\mathrm{I_2}$ |
| **C** | $\mathrm{IO_3^-}$ |

La disparition du domaine intermédiaire B en milieu basique est cohérente avec la dismutation du diiode.

### Q18
#### Solution

La droite 2 sépare $\mathrm{IO_3^-}$ et $\mathrm{I_2}$. La demi-équation de réduction est :

$$2\,\mathrm{IO_3^-}+12\,\mathrm{H^+}+10\,\mathrm{e^-}
\rightleftharpoons\mathrm{I_2}+6\,\mathrm{H_2O}.$$

En prenant l’activité de l’eau égale à un, la formule de Nernst s’écrit :

$$E=E^\circ+\frac{RT}{10F}\ln\left(\frac{a(\mathrm{IO_3^-})^2\,a(\mathrm{H^+})^{12}}{a(\mathrm{I_2})}\right).$$

À la frontière, les activités des espèces iodées sont fixées par la convention de tracé. Comme $\ln a(\mathrm{H^+})=-\mathrm{pH}\ln 10$, le coefficient directeur est :

$$\boxed{\frac{\mathrm dE}{\mathrm d\mathrm{pH}}=-\frac{12}{10}\frac{RT\ln 10}{F}}$$

Il vaut environ **$-7\times10^{-2}\,\mathrm V$ par unité de pH** à $298\,\mathrm K$.

### Q19
#### Solution

Le diiode est réduit en iodure et le thiosulfate est oxydé en tétrathionate :

$$\boxed{\mathrm{I_2}+2\,\mathrm{S_2O_3^{2-}}\longrightarrow2\,\mathrm{I^-}+\mathrm{S_4O_6^{2-}}}$$

L’équivalence est repérée par la disparition de la coloration de l’iode. Avec de l’amidon ajouté près de l’équivalence, on observe **la disparition persistante de la coloration bleue**.

### Q20
#### Solution

Avec le produit $\mathrm{C_6H_{12}O_7}$ écrit dans le document 1, le bilan équilibré ne comporte pas les trois eaux indiquées à droite :

$$3\,\mathrm{C_6H_{12}O_6}+\mathrm{IO_3^-}\longrightarrow3\,\mathrm{C_6H_{12}O_7}+\mathrm{I^-}.$$

Une mole d’iodate provient de trois moles de diiode et oxyde trois moles de glucose. La dismutation a déjà fourni les cinq moles d’iodure nécessaires à la médiamutation pour chaque mole d’iodate formée. Chaque mole d’iodate restant régénère ainsi trois moles de diiode. **La quantité de glucose du prélèvement est donc la différence entre la quantité de diiode introduite et la quantité de diiode régénérée.**

En notant $C_T$ la concentration en thiosulfate, on a :

$$\begin{aligned}
n_0(\mathrm{I_2})&=C V_{\mathrm{I_2}}\\
&=1{,}00\,\mathrm{mmol},\\
n_{\text{régénéré}}(\mathrm{I_2})&=\frac{C_TV_{\text{éq}}}{2}\\
&=0{,}44\,\mathrm{mmol}.
\end{aligned}$$

La différence vaut $0{,}56\,\mathrm{mmol}$ dans $20{,}0\,\mathrm{mL}$ de la solution diluée, soit $2{,}8\times10^{-2}\,\mathrm{mol\,L^{-1}}$. Le jus initial est cinq fois plus concentré. Sa concentration massique en glucose est :

$$c_{m,\text{jus}}=5M_{\text{glucose}}\frac{n_0(\mathrm{I_2})-n_{\text{régénéré}}(\mathrm{I_2})}{V_G}.$$

$$\boxed{c_{m,\text{jus}}\simeq25\,\mathrm{g\,L^{-1}}}$$

## Bilan

Une mole de dihydrogène occupe environ $24\,\mathrm L$ à l’état gazeux dans les conditions du sujet, contre environ $11\,\mathrm{mL}$ d’alliage pour stocker la même quantité d’hydrogène. Dans la pile, les $0{,}65\,\mathrm g$ de zinc permettent théoriquement de fournir $3{,}0\,\mathrm{kJ}$. Dans le dosage, c’est le **déficit de diiode** après régénération qui mesure le glucose et conduit à environ $25\,\mathrm{g\,L^{-1}}$ dans le jus non dilué.
