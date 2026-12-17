# Mines-Ponts MP — Chimie 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6efb8a6cb33dc435309fd167efff4ec1f0c0c5de#diff-20d4e25132526aa0ede931aa0b5ecb200978ade1b6c86871c97e7da3141df7c7) |

## Présentation du sujet

L’épreuve comporte 19 questions en 1 h 30, sans calculatrice. Les cinq parties portent sur la structure cristalline de l’uraninite, le dosage de l’uranium avant obtention du trioxyde, la réduction de ce trioxyde par l’ammoniac puis par le carbone, et enfin l’équilibre de formation du tétrafluorure. Les applications numériques ci-dessous utilisent les approximations des annexes.

## Partie I — Étude du dioxyde d’uranium

### Q1
#### Solution

La masse molaire est la moyenne des masses molaires isotopiques pondérée par les fractions atomiques. On assimile la masse molaire de chaque isotope, en $\mathrm{g\,mol^{-1}}$, à son nombre de masse. Les pourcentages arrondis ayant pour somme $99{,}995$, on obtient :

$$M(\mathrm U)\simeq\frac{99{,}27\times238+0{,}72\times235+0{,}005\times234}{99{,}995}\,\mathrm{g\,mol^{-1}}.$$

$$\boxed{M(\mathrm U)\simeq238\,\mathrm{g\,mol^{-1}}}$$

### Q2
#### Solution

**La maille est de type fluorine.** On la représente par plans successifs en coordonnées réduites.

- Dans les plans $z/a=0$ et $z/a=1$, les ions $\mathrm{U^{4+}}$ occupent les quatre coins du carré et son centre $(1/2,1/2)$.
- Dans les plans $z/a=1/4$ et $z/a=3/4$, les ions $\mathrm{O^{2-}}$ occupent les quatre positions du produit cartésien $\{1/4,3/4\}\times\{1/4,3/4\}$.
- Dans le plan $z/a=1/2$, les ions $\mathrm{U^{4+}}$ occupent les milieux des quatre côtés du carré.

Les cations occupent donc les sommets et les centres des faces du cube. Les anions sont aux centres des huit petits cubes d’arête $a/2$.

### Q3
#### Solution

La distance d’un sommet au site tétraédrique voisin est $a\sqrt{3}/4$. Dans le modèle des sphères dures, le contact entre ions de signes opposés impose :

$$\frac{\sqrt{3}}{4}a=r_++r_-.$$

Avec $r_++r_-=230\,\mathrm{pm}$, il vient :

$$\boxed{a=\frac{4(r_++r_-)}{\sqrt{3}}\simeq5{,}3\times10^2\,\mathrm{pm}}$$

### Q4
#### Solution

Les huit sommets comptent chacun pour un huitième et les six centres de faces pour une moitié, soit $8/8+6/2=4$ cations. Les huit sites tétraédriques sont intérieurs à la maille. Chaque cation est au centre d’un cube de huit anions voisins ; chaque anion est au centre d’un tétraèdre de quatre cations voisins.

- Il y a **4 cations** $\mathrm{U^{4+}}$ par maille, chacun entouré de **8 anions**.
- Il y a **8 anions** $\mathrm{O^{2-}}$ par maille, chacun entouré de **4 cations**.

La compacité est le rapport du volume des ions au volume de la maille :

$$\mathcal C=\frac{4\pi}{3a^3}\left(4r_+^3+8r_-^3\right).$$

Avec $\pi\simeq3$ et les cubes arrondis de l’annexe 1, le rapport vaut approximativement $4(4\times1{,}3+8\times1{,}7)/150$, d’où :

$$\boxed{\mathcal C\simeq0{,}50}$$

Sans les arrondis intermédiaires de l’annexe, on trouve environ $0{,}535$.

### Q5
#### Solution

La maille contient quatre motifs $\mathrm{UO_2}$, de masse molaire voisine de $270\,\mathrm{g\,mol^{-1}}$. Ainsi :

$$\rho=\frac{4\left[M(\mathrm U)+2M(\mathrm O)\right]}{N_{\mathrm A}a^3}.$$

La masse d’une maille est voisine de $1{,}8\times10^{-24}\,\mathrm{kg}$ et son volume de $1{,}5\times10^{-28}\,\mathrm{m^3}$. Donc :

$$\boxed{\rho\simeq1{,}2\times10^4\,\mathrm{kg\,m^{-3}}}$$

## Partie II — Obtention du trioxyde d’uranium

### Q6
#### Solution

À pH fixé, les degrés d’oxydation élevés sont favorisés aux potentiels élevés. En milieu acide, on rencontre donc, par potentiel décroissant, U(VI), U(IV), U(III), puis le métal. À degré d’oxydation fixé, une augmentation du pH favorise la précipitation de l’hydroxyde.

- **A** correspond à $\mathrm{UO_2^{2+}}$ aqueux et **B** à $\mathrm{UO_2(OH)_2}$ solide. L’uranium y est au degré $+\mathrm{VI}$.
- **C** correspond à $\mathrm{U^{4+}}$ aqueux et **D** à $\mathrm{U(OH)_4}$ solide. L’uranium y est au degré $+\mathrm{IV}$.
- **E** correspond à $\mathrm{U^{3+}}$ aqueux, au degré $+\mathrm{III}$.
- **F** correspond à $\mathrm U$ métallique, au degré $0$.

Sur la figure 2, au-delà de la fermeture du domaine E, D et F partagent une frontière jusqu’à $\mathrm{pH}=14$. L’espèce $\mathrm{U(OH)_3}$ citée dans l’énoncé n’a pas de domaine d’existence stable sur ce diagramme.

### Q7
#### Solution

La demi-équation de la frontière A/C est :

$$\mathrm{UO_2^{2+}}+4\,\mathrm{H^+}+2\,\mathrm{e^-}\rightleftharpoons\mathrm{U^{4+}}+2\,\mathrm{H_2O}.$$

L’activité de l’eau étant prise égale à l’unité, la formule de Nernst donne :

$$E=E^\circ+\frac{RT}{2F}\ln\left(\frac{a_{\mathrm{UO_2^{2+}}}\,a_{\mathrm{H^+}}^4}{a_{\mathrm{U^{4+}}}}\right).$$

Les activités des deux espèces de l’uranium sont égales sur la frontière. À $298\,\mathrm K$, on obtient $E/\mathrm V=0{,}30-0{,}12\,\mathrm{pH}$. La pente est donc :

$$\boxed{\frac{\mathrm dE}{\mathrm d\mathrm{pH}}\simeq-0{,}12\,\mathrm V\ \text{par unité de pH}}$$

### Q8
#### Solution

À la limite de précipitation d’un hydroxyde libérant $m$ ions $\mathrm{OH^-}$ par dissolution, le produit de solubilité vaut $K_s=a_{\mathrm{ion}}a_{\mathrm{OH^-}}^m$. L’activité de l’ion uranium dissous vaut un par convention de tracé. Par conséquent :

$$\mathrm{pH}=pK_e-\frac{pK_s}{m}.$$

À $25\,^\circ\mathrm C$, $pK_e=14$. Il vient :

- A/B, pour $\mathrm{UO_2(OH)_2}$ : $14-24/2$, soit **pH = 2** ;
- C/D, pour $\mathrm{U(OH)_4}$ : $14-49/4$, soit **pH = 1,75**.

### Q9
#### Solution

En milieu fortement acide, la frontière $\mathrm{Cr^{3+}/Cr^{2+}}$ se situe au-dessous de la frontière $\mathrm{UO_2^{2+}/U^{4+}}$, mais au-dessus de la frontière $\mathrm{U^{4+}/U^{3+}}$. Le chrome(II) réduit donc l’uranyle au degré IV, sans amener l’uranium au degré III de façon prédominante. **Les produits sont les ions $\mathrm{U^{4+}}$ et $\mathrm{Cr^{3+}}$.**

### Q10
#### Solution

**Les ions $\mathrm{Cr^{2+}}$ en excès sont oxydés en ions $\mathrm{Cr^{3+}}$ par le dioxygène de l’air.** Le retour au rouge correspond à la réapparition de la forme oxydée de l’indicateur.

### Q11
#### Solution

En milieu acide, les demi-équations dans le sens du titrage sont :

$$\mathrm{MnO_4^-}+8\,\mathrm{H^+}+5\,\mathrm{e^-}\longrightarrow\mathrm{Mn^{2+}}+4\,\mathrm{H_2O},$$

$$\mathrm{U^{4+}}+2\,\mathrm{H_2O}\longrightarrow\mathrm{UO_2^{2+}}+4\,\mathrm{H^+}+2\,\mathrm{e^-}.$$

On multiplie la première par deux et la seconde par cinq. Après simplification :

$$\boxed{2\,\mathrm{MnO_4^-}+5\,\mathrm{U^{4+}}+2\,\mathrm{H_2O}\longrightarrow2\,\mathrm{Mn^{2+}}+5\,\mathrm{UO_2^{2+}}+4\,\mathrm{H^+}}$$

### Q12
#### Solution

La réaction de Q11 échange dix électrons. La différence des potentiels standard dans le sens de cette réaction est $1{,}5-0{,}3=1{,}2\,\mathrm V$. De $\Delta_{\mathrm r}G^\circ=-10F\Delta E^\circ=-RT\ln K^\circ$, on déduit à $298\,\mathrm K$ :

$$\log_{10}K^\circ\simeq\frac{10\times1{,}2}{0{,}06}.$$

$$\boxed{K^\circ\simeq10^{200}}$$

La réaction convient à un titrage quantitatif.

### Q13
#### Solution

Deux atomes d’uranium donnent deux unités de trioxyde ; deux atomes d’azote donnent deux molécules d’ammoniac. L’oxygène et les deux hydrogènes restants forment de l’eau :

$$\boxed{\mathrm{(NH_4)_2U_2O_7(s)}\longrightarrow2\,\mathrm{UO_3(s)}+2\,\mathrm{NH_3(g)}+\mathrm{H_2O(g)}}$$

## Partie III — Réduction du trioxyde d’uranium par l’ammoniac

### Q14
#### Solution

Pour la réaction 1 telle qu’elle est écrite, la loi de Hess donne :

$$\begin{aligned}
\Delta_{\mathrm r}H_1^\circ
&=\sum_i\nu_i\Delta_{\mathrm f}H_i^\circ\\
&=\big[3(-1100)+0+3(-240)-3(-1200)-2(-47)\big]\,\mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

$$\boxed{\Delta_{\mathrm r}H_1^\circ(298\,\mathrm K)=-326\,\mathrm{kJ\,mol^{-1}}}$$

La relation de Van ’t Hoff s’écrit :

$$\frac{\mathrm d\ln K_1^\circ}{\mathrm dT}=\frac{\Delta_{\mathrm r}H_1^\circ}{RT^2}.$$

La réaction étant exothermique, $K_1^\circ$ décroît lorsque $T$ augmente. **La formation du dioxyde est thermodynamiquement favorisée à basse température.**

### Q15
#### Solution

On fait la différence entre les sommes des entropies molaires standard des produits et des réactifs, affectées de leurs coefficients :

$$\Delta_{\mathrm r}S_1^\circ=\big[3\times80+190+3\times190-3\times100-2\times190\big]\,\mathrm{J\,K^{-1}\,mol^{-1}}.$$

$$\boxed{\Delta_{\mathrm r}S_1^\circ(298\,\mathrm K)=+320\,\mathrm{J\,K^{-1}\,mol^{-1}}}$$

### Q16
#### Solution

Dans l’approximation de l’énoncé, $\Delta_{\mathrm r}G_1^\circ(T)=\Delta_{\mathrm r}H_1^\circ-T\Delta_{\mathrm r}S_1^\circ$. En exprimant les deux contributions en $\mathrm{kJ\,mol^{-1}}$ :

$$\boxed{\Delta_{\mathrm r}G_1^\circ(T)=\left(-326-0{,}320\,\frac{T}{\mathrm K}\right)\mathrm{kJ\,mol^{-1}}}$$

### Q17
#### Solution

À $900\,\mathrm K$, l’enthalpie libre standard de réaction vaut $-614\,\mathrm{kJ\,mol^{-1}}$. Ainsi :

$$\begin{aligned}
\ln K_1^\circ&=-\frac{\Delta_{\mathrm r}G_1^\circ}{RT}\\
&\simeq\frac{614\,000}{8\times900}\\
&\simeq85.
\end{aligned}$$

Avec $\ln 10\simeq2{,}3$, le logarithme décimal est voisin de $37$ :

$$\boxed{K_1^\circ(900\,\mathrm K)\simeq10^{37}}$$

**Même à $900\,\mathrm K$, la réduction est très favorisée thermodynamiquement.**

## Partie IV — Réduction du trioxyde d’uranium par le carbone solide

### Q18
#### Solution

La perte à $440\,^\circ\mathrm C$ correspond à la formation de $\mathrm{U_3O_8}$. La perte à $590\,^\circ\mathrm C$ caractérise la formation de $\mathrm{UO_2}$, avec départ de $\mathrm{CO_2}$.

Dans le mélange broyé, les deux marches attribuées à ces réactions valent respectivement $2{,}3\,\%$ et $4{,}7\,\%$. Le mélange non broyé présente aussi un pic à $550\,^\circ\mathrm C$, dont l’attribution n’est pas donnée.

Sur la figure 3, vers $590\,^\circ\mathrm C$, la valeur absolue du pic de vitesse de perte de masse atteint environ $0{,}30\,\%\,\mathrm{min^{-1}}$ après broyage, contre $0{,}09\,\%\,\mathrm{min^{-1}}$ sans broyage. **Le broyage accélère la formation du dioxyde pendant la chauffe.** Il augmente la surface de contact entre les grains d’oxyde et de carbone, ce qui peut expliquer cet effet cinétique.

## Partie V — Obtention du tétrafluorure d’uranium

### Q19
#### Solution

Les solides purs ont une activité égale à un. Pour des gaz parfaits, à l’équilibre :

$$K_2^\circ=\frac{(p_{\mathrm{H_2O}}/p^\circ)^2}{(p_{\mathrm{HF}}/p^\circ)^4}.$$

Le gaz ne contient que $\mathrm{HF}$ et $\mathrm{H_2O}$. Avec $P$ la pression totale et $x=p_{\mathrm{HF}}/p_{\mathrm{H_2O}}$, la loi de Dalton donne :

$$\begin{aligned}
p_{\mathrm{H_2O}}&=\frac{P}{1+x},\\
p_{\mathrm{HF}}&=\frac{xP}{1+x}.
\end{aligned}$$

D’où :

$$K_2^\circ=\left(\frac{p^\circ}{P}\right)^2\frac{(1+x)^2}{x^4}.$$

À $200\,^\circ\mathrm C$, avec $P=p^\circ=1\,\mathrm{bar}$ et $x=10^{-2}$ :

$$\boxed{K_2^\circ\simeq1{,}0\times10^8}$$

## Bilan

La maille contient quatre motifs $\mathrm{UO_2}$. En solution acide, le dosage repose sur la réduction de l’uranyle en uranium(IV), puis sur sa réoxydation quantitative par le permanganate. Pour les transformations des solides, il faut distinguer la position de l’équilibre, décrite par $K^\circ$, de la vitesse de réaction, sensible notamment au contact entre poudres.
