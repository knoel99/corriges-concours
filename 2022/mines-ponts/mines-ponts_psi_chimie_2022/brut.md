# Mines-Ponts PSI — Chimie 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/398ee752daf82c355dd7df032ad22eda437d8645#diff-87bbd5dc1756e03432a24e952ecf7f7f0c6c926fe9deacf0985bd530fa996dd5) |

## Présentation du sujet

L’épreuve « Chimie et énergie » dure 1 h 30, sans calculatrice. Elle comporte trois parties indépendantes : production et stockage de l’hydrogène (Q1 à Q9), fonctionnement d’une pile zinc–air (Q10 à Q15) et dosage du glucose dans un jus d’orange (Q16 à Q20). Les applications numériques utilisent les constantes arrondies des annexes.

## Partie 1 — La filière hydrogène

**Production de dihydrogène par hydrolyse catalytique du tétrahydruroborate de sodium**

### Q1
#### Solution

Le bore neutre possède cinq électrons. Sa configuration électronique fondamentale est :

$$\boxed{1s^2\,2s^2\,2p^1}$$

Les **trois électrons de valence** sont ceux de la couche $n=2$. Dans l’ordre $(n,\ell,m_\ell,m_s)$, un choix possible est :

- pour $2s^2$ : $(2,0,0,+1/2)$ et $(2,0,0,-1/2)$ ;
- pour $2p^1$ : $(2,1,0,+1/2)$.

Pour l’électron $2p$, les valeurs $-1$, $0$ et $+1$ de $m_\ell$ sont possibles.

### Q2
#### Solution

L’ion possède $3+4\times 1+1=8$ électrons de valence. Son schéma de Lewis est :

$$
\left[\begin{array}{c}
\mathrm H\\
\vert\\
\mathrm H{-}\mathrm B{-}\mathrm H\\
\vert\\
\mathrm H
\end{array}\right]^-
$$

Le bore porte la charge formelle $-1$. Il est entouré de quatre doublets liants et d’aucun doublet non liant : le type VSEPR est $\mathrm{AX_4}$. **La géométrie est tétraédrique régulière**, avec des angles de liaison voisins de $109{,}5^\circ$.

### Q3
#### Solution

L’ion sodium est spectateur et l’eau est en excès. L’hydrolyse complète d’une mole de $\mathrm{BH_4^-}$ produit quatre moles de $\mathrm{H_2}$, d’où :

$$
\begin{aligned}
n_0(\mathrm{BH_4^-})&=CV\\
&=1{,}0\ \mathrm{mol},\\
n(\mathrm{H_2})&=4CV\\
&=4{,}0\ \mathrm{mol}.
\end{aligned}
$$

Avec le volume molaire de $24\ \mathrm{L\,mol^{-1}}$ donné à $25\,^\circ\mathrm C$ et $1\ \mathrm{bar}$ :

$$\boxed{V(\mathrm{H_2})=4CVV_m=96\ \mathrm L}$$

### Q4
#### Solution

**Non, le volume final n’est pas plus élevé.** Le platine accélère l’hydrolyse, mais ne modifie ni sa stœchiométrie ni sa constante d’équilibre. Le volume peut être supérieur à un instant fixé avant la fin de la réaction, pas après hydrolyse complète à température et pression identiques.

**Stockage du dihydrogène**

### Q5
#### Solution

Projection de la maille suivant une arête verticale :

```text
Fe-----------Fe
|             |
|      Ti     |
|             |
Fe-----------Fe
```

À chacun des quatre coins de cette projection se superposent deux Fe, aux cotes $0$ et $a$. Le seul Ti est à la cote $a/2$. La maille comporte ainsi **Fe aux huit sommets du cube et Ti en son centre**, de coordonnées réduites $(1/2,1/2,1/2)$.

### Q6
#### Solution

Le contact Fe–Ti a lieu sur une demi-diagonale du cube :

$$
\frac{\sqrt 3}{2}a=R_{\mathrm{Fe}}+R_{\mathrm{Ti}}.
$$

Avec $\sqrt 3\simeq 1{,}8$ comme proposé dans le sujet :

$$\boxed{a=\frac{2(R_{\mathrm{Fe}}+R_{\mathrm{Ti}})}{\sqrt 3}\simeq 300\ \mathrm{pm}}$$

La distance entre deux Fe voisins est bien supérieure à leur diamètre de $250\ \mathrm{pm}$. En conservant la racine non arrondie, on trouverait $312\ \mathrm{pm}$.

### Q7
#### Solution

Un centre de face B a pour voisins quatre Fe dans le plan de la face, à la distance $a/\sqrt 2$, et deux Ti de part et d’autre de la face, à la distance $a/2$. Ces distances sont différentes : **l’octaèdre n’est pas régulier**.

Pour $a\simeq 300\ \mathrm{pm}$, le rayon disponible vers un Ti vaut $a/2-R_{\mathrm{Ti}}\simeq 5\ \mathrm{pm}$, inférieur à $R_{\mathrm H}=35\ \mathrm{pm}$. Vers un Fe, en revanche, $a/\sqrt 2-R_{\mathrm{Fe}}>35\ \mathrm{pm}$. **L’insertion de H nécessite donc une déformation du site**, les Ti étant trop proches du centre de face.

### Q8
#### Solution

| Atome | Position | Nombre par maille |
|---|---|---:|
| Fe | Huit sommets, partagés chacun entre huit mailles | $8\times 1/8=1$ |
| Ti | Centre, propre à la maille | $1$ |
| H | Six centres de face, partagés chacun entre deux mailles | $6\times 1/2=3$ |

La formule de l’alliage hydrogéné est donc **$\mathrm{FeTiH_3}$**.

### Q9
#### Solution

Une maille de volume $a^3$ stocke trois atomes H, soit $3/2$ molécules de $\mathrm{H_2}$ en équivalent. En attribuant tout le volume de l’alliage à cet hydrogène et en conservant le paramètre de Q6 :

$$
\begin{aligned}
V'_m&=\frac{2}{3}N_{\mathrm A}a^3\\
&\simeq \frac{2}{3}\times 6\times 10^{23}\times(3{,}0\times10^{-10})^3\ \mathrm{m^3\,mol^{-1}}\\
&\simeq 1{,}08\times10^{-5}\ \mathrm{m^3\,mol^{-1}}.
\end{aligned}
$$

$$\boxed{V'_m\simeq 1{,}1\times10^{-2}\ \mathrm{L\,mol^{-1}}}$$

Le rapport $V_m/V'_m$ vaut environ $2{,}2\times10^3$. À quantité d’hydrogène égale, **l’alliage occupe environ deux mille fois moins de volume que le gaz** à $25\,^\circ\mathrm C$ et $1\ \mathrm{bar}$.

## Partie 2 — Piles zinc–air

### Q10
#### Solution

En décharge, le zinc s’oxyde en milieu basique :

$$
\mathrm{Zn(s)}+2\,\mathrm{HO^-}\longrightarrow
\mathrm{ZnO(s)}+\mathrm{H_2O}+2\,\mathrm{e^-}.
$$

**L’électrode de zinc, côté H, est l’anode et le pôle négatif.** Elle fournit les électrons au circuit extérieur. À l’électrode à air, le dioxygène est réduit :

$$
\mathrm{O_2(g)}+2\,\mathrm{H_2O}+4\,\mathrm{e^-}\longrightarrow 4\,\mathrm{HO^-}.
$$

**L’électrode à air est la cathode et le pôle positif.** Sur la figure 1, le revêtement $\mathrm{A_1}$, en contact avec la poudre de zinc H, est la borne négative. Le revêtement $\mathrm{A_2}$, relié à l’électrode à air, est la borne positive.

### Q11
#### Solution

Les deux potentiels de l’annexe sont des potentiels standard de réduction, donnés à la même référence de pH :

$$
\begin{aligned}
e^\circ&=E^\circ(\mathrm{O_2/H_2O})-E^\circ(\mathrm{ZnO/Zn})\\
&=\bigl(1{,}23-(-0{,}43)\bigr)\ \mathrm V.
\end{aligned}
$$

$$\boxed{e^\circ=1{,}66\ \mathrm V}$$

### Q12
#### Solution

Pour la réaction $2\,\mathrm{Zn(s)}+\mathrm{O_2(g)}\longrightarrow 2\,\mathrm{ZnO(s)}$, les bilans standard donnent :

$$
\begin{aligned}
\Delta_{\mathrm r}H^\circ&=\bigl[2(-350)-2(0)-0\bigr]\ \mathrm{kJ\,mol^{-1}}\\
&=-700\ \mathrm{kJ\,mol^{-1}},\\
\Delta_{\mathrm r}S^\circ&=\bigl[2(40)-2(40)-200\bigr]\ \mathrm{J\,K^{-1}\,mol^{-1}}\\
&=-200\ \mathrm{J\,K^{-1}\,mol^{-1}}.
\end{aligned}
$$

On en déduit à $298\ \mathrm K$ :

$$
\begin{aligned}
\Delta_{\mathrm r}G^\circ&=\Delta_{\mathrm r}H^\circ-T\Delta_{\mathrm r}S^\circ\\
&=\bigl[-700-298(-0{,}200)\bigr]\ \mathrm{kJ\,mol^{-1}}.
\end{aligned}
$$

$$\boxed{\Delta_{\mathrm r}G^\circ\simeq -6{,}4\times10^2\ \mathrm{kJ\,mol^{-1}}}$$

La constante vérifie $\ln K^\circ=-\Delta_{\mathrm r}G^\circ/(RT)$. Avec $R\simeq8\ \mathrm{J\,K^{-1}\,mol^{-1}}$, on trouve $\ln K^\circ\simeq 268{,}6$, soit **$K^\circ$ de l’ordre de $10^{117}$**. L’équilibre est très fortement déplacé vers la formation de ZnO.

### Q13
#### Solution

La réaction écrite pour deux Zn échange quatre électrons. Par la relation $\Delta_{\mathrm r}G^\circ=-4Fe^\circ$ :

$$\boxed{e^\circ=-\frac{\Delta_{\mathrm r}G^\circ}{4F}\simeq 1{,}6\ \mathrm V}$$

L’écart avec Q11 est compatible avec les arrondis de l’annexe, notamment $F\simeq10^5\ \mathrm{C\,mol^{-1}}$.

### Q14
#### Solution

En supposant tout le zinc utilisé et le dioxygène disponible en continu, la charge débitable est :

$$
\begin{aligned}
Q_{\max}&=2F\frac{m_{\mathrm{Zn}}}{M_{\mathrm{Zn}}}\\
&\simeq 2\times10^5\times\frac{0{,}65}{65}\ \mathrm C\\
&=2{,}0\times10^3\ \mathrm C.
\end{aligned}
$$

Pour le courant constant $I=0{,}80\times10^{-3}\ \mathrm A$ :

$$\boxed{\Delta t=\frac{Q_{\max}}{I}\simeq2{,}5\times10^6\ \mathrm s}$$

La durée théorique est d’environ **$6{,}9\times10^2\ \mathrm h$, soit 29 jours**.

### Q15
#### Solution

Sous la tension de fonctionnement $U=1{,}5\ \mathrm V$, l’énergie électrique délivrée est :

$$
\begin{aligned}
W&=UI\Delta t\\
&=UQ_{\max}.
\end{aligned}
$$

$$\boxed{W\simeq 3{,}0\times10^3\ \mathrm J\simeq 0{,}83\ \mathrm{Wh}}$$

## Partie 3 — Énergie du sportif

### Q16
#### Solution

Dans le corps simple $\mathrm{I_2}$, le nombre d’oxydation de l’iode est **$0$**. Dans l’ion monoatomique $\mathrm{I^-}$, il est **$-\mathrm I$**.

Dans $\mathrm{IO_3^-}$, les trois oxygènes sont au degré $-\mathrm{II}$. L’équation $x+3(-2)=-1$ donne **$+\mathrm V$** pour l’iode.

### Q17
#### Solution

À pH fixé, les potentiels bas favorisent la forme réduite, les potentiels élevés la forme oxydée. En milieu acide, le diiode, de degré intermédiaire, possède un domaine entre ceux de l’iodure et de l’iodate. Ce domaine disparaît en milieu basique, où le diiode se dismute.

| Domaine | Espèce |
|---|---|
| **A**, bas potentiels | $\mathrm{I^-}$ |
| **B**, domaine intermédiaire du côté acide | $\mathrm{I_2}$ |
| **C**, hauts potentiels | $\mathrm{IO_3^-}$ |

### Q18
#### Solution

La droite 2 sépare B et C. La demi-équation de réduction correspondante est :

$$
2\,\mathrm{IO_3^-}+12\,\mathrm{H^+}+10\,\mathrm{e^-}
\rightleftharpoons \mathrm{I_2}+6\,\mathrm{H_2O}.
$$

Avec une activité de l’eau prise égale à un, la formule de Nernst donne :

$$
E=E^\circ+\frac{RT}{10F}\ln\!\left(\frac{a_{\mathrm{IO_3^-}}^2a_{\mathrm{H^+}}^{12}}{a_{\mathrm{I_2}}}\right).
$$

Sur la frontière, les activités des espèces iodées sont fixées par la convention de tracé. Comme $\ln a_{\mathrm{H^+}}=-(\ln 10)\,\mathrm{pH}$ :

$$\boxed{m_2=-\frac{12}{10}\frac{RT\ln 10}{F}\simeq-0{,}07\ \mathrm V\ \text{par unité de pH}}$$

### Q19
#### Solution

Le diiode est réduit en iodure, tandis que le thiosulfate est oxydé en tétrathionate :

$$\boxed{\mathrm{I_2}+2\,\mathrm{S_2O_3^{2-}}\longrightarrow 2\,\mathrm{I^-}+\mathrm{S_4O_6^{2-}}}$$

L’équivalence se repère à la **disparition persistante de la coloration du diiode**, ou, plus nettement, à la disparition de la couleur bleue si de l’empois d’amidon a été ajouté vers la fin du titrage.

### Q20
#### Solution

Avec l’acide gluconique écrit sous la forme $\mathrm{C_6H_{12}O_7}$, la réaction du glucose transcrite dans le document doit être équilibrée **sans** les trois eaux à droite :

$$
3\,\mathrm{C_6H_{12}O_6}+\mathrm{IO_3^-}
\longrightarrow 3\,\mathrm{C_6H_{12}O_7}+\mathrm{I^-}.
$$

Un iodate provient de trois diiodes et oxyde trois glucoses. La dismutation a fourni cinq iodures par iodate, ce qui suffit à la médiamutation de tout l’iodate restant. À l’acidification, chaque iodate non consommé redonne donc trois diiodes. La quantité de glucose oxydé est la différence entre les quantités de diiode introduit et régénéré. Notons $V_I$ le volume de solution de diiode et $C_T$ la concentration du thiosulfate.

$$
\begin{aligned}
n_0(\mathrm{I_2})&=CV_I\\
&=1{,}00\ \mathrm{mmol},\\
n_{\text{rég}}(\mathrm{I_2})&=\frac{C_TV_{\text{éq}}}{2}\\
&=0{,}44\ \mathrm{mmol},\\
n_G&=n_0(\mathrm{I_2})-n_{\text{rég}}(\mathrm{I_2})\\
&=0{,}56\ \mathrm{mmol}.
\end{aligned}
$$

Ces $0{,}56\ \mathrm{mmol}$ sont contenus dans $V_G=20{,}0\ \mathrm{mL}$ de solution diluée, de concentration $0{,}028\ \mathrm{mol\,L^{-1}}$. Le jus initial est cinq fois plus concentré. Sa concentration massique en glucose est donc :

$$
\begin{aligned}
c_{m,\mathrm{jus}}&=5M_G\frac{n_G}{V_G}\\
&=5\times 180\times0{,}028\ \mathrm{g\,L^{-1}}.
\end{aligned}
$$

$$\boxed{c_{m,\mathrm{jus}}\simeq25\ \mathrm{g\,L^{-1}}}$$

## Bilan

L’hydrolyse fournit $96\ \mathrm L$ de dihydrogène dans les conditions indiquées ; le stockage atomique dans $\mathrm{FeTiH_3}$ procure un gain volumique d’environ $2\times10^3$ par rapport au gaz à $1\ \mathrm{bar}$. La pile zinc–air peut fournir environ $3{,}0\ \mathrm{kJ}$ sous sa tension de fonctionnement. Le dosage en retour conduit à une teneur en glucose de $25\ \mathrm{g\,L^{-1}}$ dans le jus non dilué.
