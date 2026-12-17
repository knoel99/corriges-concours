# Mines-Ponts PSI — Chimie 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/96a8aa0cdb1547679fc5f301d1a374352894e222#diff-e48ee46aeaf31e73b4e4e1d53a9771374e88fb287de532af653d23612df9806b) |

## Présentation du sujet

L’épreuve dure 1 h 30, sans calculatrice. Ses cinq parties étudient la structure cristalline du dioxyde d’uranium (Q1 à Q5), le dosage de l’uranium et l’obtention du trioxyde (Q6 à Q13), la réduction du trioxyde par l’ammoniac (Q14 à Q17) ou par le carbone (Q18), puis un équilibre de formation du tétrafluorure (Q19).

## Partie I — Étude du dioxyde d’uranium

### Q1
#### Solution

La masse molaire est la moyenne des masses molaires isotopiques pondérées par les abondances en nombre. En assimilant la masse molaire de l’isotope de nombre de masse $A$ à $A\ \mathrm{g\,mol^{-1}}$ et en normalisant les pourcentages arrondis de l’annexe 2, on obtient :

$$M(\mathrm U)\simeq \frac{99{,}27\times238+0{,}72\times235+0{,}005\times234}{99{,}995}\ \mathrm{g\,mol^{-1}}.$$

$$\boxed{M(\mathrm U)\simeq238\ \mathrm{g\,mol^{-1}}}$$

### Q2
#### Solution

La maille est **de type fluorine** : les ions $\mathrm{U^{4+}}$ sont aux sommets et aux centres des faces du cube ; les ions $\mathrm{O^{2-}}$ sont aux centres des huit petits cubes d’arête $a/2$. Voici une représentation par coupes, en coordonnées réduites $(u,v,w)=(x/a,y/a,z/a)$ :

| Plan $w$ | Positions $(u,v)$ des $\mathrm{U^{4+}}$ | Positions $(u,v)$ des $\mathrm{O^{2-}}$ |
|---|---|---|
| $0$ et $1$ | Les quatre sommets du carré et $(1/2,1/2)$ | Aucune |
| $1/4$ et $3/4$ | Aucune | $(1/4,1/4)$, $(1/4,3/4)$, $(3/4,1/4)$, $(3/4,3/4)$ |
| $1/2$ | $(0,1/2)$, $(1,1/2)$, $(1/2,0)$, $(1/2,1)$ | Aucune |

### Q3
#### Solution

Le sommet $(0,0,0)$ et le site $(1/4,1/4,1/4)$ sont distants du quart de la grande diagonale. Dans le modèle des ions sphériques tangents entre plus proches voisins de charges opposées :

$$\frac{\sqrt 3}{4}a=r_++r_-.$$

$$\boxed{a=\frac{4(r_++r_-)}{\sqrt 3}\simeq 5{,}3\times10^2\ \mathrm{pm}}$$

À cette valeur de $a$, deux ions oxyde voisins sont distants de $a/2\simeq265\ \mathrm{pm}$, au-delà de $2r_-$. Deux ions uranium voisins sont distants de $a/\sqrt 2\simeq375\ \mathrm{pm}$, au-delà de $2r_+$. Le contact entre ions de charges opposées est donc compatible avec l’absence de recouvrement.

### Q4
#### Solution

Pour l’uranium, les huit sommets comptent chacun pour un huitième et les six centres de faces pour un demi. Les sites occupés par l’oxygène sont intérieurs. On compte donc **$8/8+6/2=4$ ions $\mathrm{U^{4+}}$ et $8$ ions $\mathrm{O^{2-}}$ par maille**.

Un ion $\mathrm{O^{2-}}$ est entouré des quatre ions uranium qui délimitent son tétraèdre. Un ion $\mathrm{U^{4+}}$ est au centre d’un cube de huit ions oxyde. Les coordinences sont donc **8 pour $\mathrm{U^{4+}}$ et 4 pour $\mathrm{O^{2-}}$**.

La compacité est la fraction du volume de la maille occupée par les sphères ioniques :

$$C=\frac{4\pi}{3a^3}\left(4r_+^3+8r_-^3\right).$$

Avec les approximations de l’annexe 1 pour $\pi$ et les cubes :

$$\boxed{C\simeq\frac{4(4\times1{,}3+8\times1{,}7)}{150}\simeq0{,}50}$$

### Q5
#### Solution

La maille contient quatre motifs $\mathrm{UO_2}$. Sa masse volumique vaut donc :

$$\rho=\frac{4\bigl(M(\mathrm U)+2M(\mathrm O)\bigr)}{\mathcal N_A a^3}.$$

La masse d’une maille est d’environ $1{,}8\times10^{-24}\ \mathrm{kg}$, pour un volume de $1{,}5\times10^{-28}\ \mathrm{m^3}$. Ainsi :

$$\boxed{\rho\simeq1{,}2\times10^4\ \mathrm{kg\,m^{-3}}}$$

## Partie II — Obtention du trioxyde d’uranium

### Q6
#### Solution

En milieu acide, par potentiel décroissant, on rencontre l’uranium aux nombres d’oxydation $+\mathrm{VI}$, $+\mathrm{IV}$, $+\mathrm{III}$, puis $0$. À nombre d’oxydation fixé, l’augmentation du pH peut faire précipiter un hydroxyde. D’où l’attribution :

| Domaine | Espèce | Nombre d’oxydation de U |
|---|---|---|
| A | $\mathrm{UO_2^{2+}(aq)}$ | $+\mathrm{VI}$ |
| B | $\mathrm{UO_2(OH)_2(s)}$ | $+\mathrm{VI}$ |
| C | $\mathrm{U^{4+}(aq)}$ | $+\mathrm{IV}$ |
| D | $\mathrm{U(OH)_4(s)}$ | $+\mathrm{IV}$ |
| E | $\mathrm{U^{3+}(aq)}$ | $+\mathrm{III}$ |
| F | $\mathrm{U(s)}$ | $0$ |

L’hydroxyde $\mathrm{U(OH)_3(s)}$ **n’a pas de domaine propre** sur la figure 2. Le domaine E se ferme vers $\mathrm{pH}=6{,}7$, alors que le seuil de précipitation à la concentration de tracé serait $\mathrm{pH}=14-19/3\simeq7{,}7$, par le même calcul qu’en Q8.

### Q7
#### Solution

La demi-équation de réduction associée à A/C est :

$$\mathrm{UO_2^{2+}}+4\,\mathrm{H^+}+2\,\mathrm{e^-}\rightleftharpoons\mathrm{U^{4+}}+2\,\mathrm{H_2O}.$$

À 298 K, l’équation de Nernst donne :

$$E=E^\circ+\frac{0{,}06\ \mathrm V}{2}\log_{10}\!\left(\frac{a(\mathrm{UO_2^{2+}})\,a(\mathrm{H^+})^4}{a(\mathrm{U^{4+}})}\right).$$

Les activités des deux espèces de l’uranium sont égales à la frontière. Comme $\log_{10}a(\mathrm{H^+})=-\mathrm{pH}$, il vient $E\simeq(0{,}30-0{,}12\,\mathrm{pH})\ \mathrm V$. La pente est **$-0{,}12\ \mathrm V$ par unité de pH**.

### Q8
#### Solution

Pour un hydroxyde dont la dissolution libère un cation et $n$ ions $\mathrm{OH^-}$, le produit de solubilité est $K_s=a(\text{cation})\,a(\mathrm{OH^-})^n$. À la frontière, l’activité du cation vaut 1. Avec $pK_e=14$ à 298 K, le pH de précipitation est donc $pK_e-pK_s/n$.

- A/B : $\mathrm{UO_2(OH)_2(s)}$ libère deux ions $\mathrm{OH^-}$, d’où **$\mathrm{pH}_{\mathrm{A/B}}=14-24/2=2{,}0$**.
- C/D : $\mathrm{U(OH)_4(s)}$ en libère quatre, d’où **$\mathrm{pH}_{\mathrm{C/D}}=14-49/4=1{,}75$**.

### Q9
#### Solution

En milieu très acide, la frontière $\mathrm{Cr^{3+}/Cr^{2+}}$ se situe au-dessous de celle de $\mathrm{UO_2^{2+}/U^{4+}}$, mais au-dessus de celle de $\mathrm{U^{4+}/U^{3+}}$. **L’ion uranyle est réduit en $\mathrm{U^{4+}}$ ; les ions chrome(II) qui réagissent sont oxydés en $\mathrm{Cr^{3+}}$.** Il subsiste l’excès de chrome(II) prévu par le protocole.

### Q10
#### Solution

**Les ions $\mathrm{Cr^{2+}}$ en excès sont oxydés en ions $\mathrm{Cr^{3+}}$ par le dioxygène de l’air.** Le retour de la phénosafranine à sa forme oxydée rouge marque la fin du barbotage.

### Q11
#### Solution

L’oxydation de $\mathrm{U^{4+}}$ en uranyle cède deux électrons par ion ; la réduction du permanganate en $\mathrm{Mn^{2+}}$ en consomme cinq. Pour dix électrons échangés, le bilan en milieu acide est :

$$\boxed{5\,\mathrm{U^{4+}}+2\,\mathrm{MnO_4^-}+2\,\mathrm{H_2O}\longrightarrow5\,\mathrm{UO_2^{2+}}+2\,\mathrm{Mn^{2+}}+4\,\mathrm{H^+}}$$

### Q12
#### Solution

Pour la réaction de Q11, $\Delta_\mathrm r G^\circ=-10F\Delta E^\circ=-RT\ln K^\circ$. La différence des potentiels standard est celle du couple du permanganate moins celle du couple de l’uranyle. À 298 K :

$$\log_{10}K^\circ\simeq\frac{10(1{,}5-0{,}3)}{0{,}06}=200.$$

$$\boxed{K^\circ\simeq10^{200}}$$

La réaction de titrage est quantitative.

### Q13
#### Solution

Les deux atomes d’uranium donnent deux unités de trioxyde et les deux atomes d’azote donnent deux molécules d’ammoniac. Les atomes restants forment de l’eau :

$$\boxed{\mathrm{(NH_4)_2U_2O_7(s)}\longrightarrow 2\,\mathrm{UO_3(s)}+2\,\mathrm{NH_3(g)}+\mathrm{H_2O(g)}}$$

## Partie III — Réduction du trioxyde d’uranium par l’ammoniac

### Q14
#### Solution

Par la loi de Hess, l’enthalpie standard de réaction est la somme algébrique des enthalpies standard de formation, pondérées par les coefficients stœchiométriques :

$$\frac{\Delta_\mathrm r H_1^\circ}{\mathrm{kJ\,mol^{-1}}}=[3(-1100)+0+3(-240)]-[3(-1200)+2(-47)].$$

$$\boxed{\Delta_\mathrm r H_1^\circ(298\ \mathrm K)=-326\ \mathrm{kJ\,mol^{-1}}}$$

La réaction est exothermique. D’après la relation de van ’t Hoff,

$$\frac{\mathrm d\ln K_1^\circ}{\mathrm dT}=\frac{\Delta_\mathrm r H_1^\circ}{RT^2}<0.$$

La constante diminue lorsque la température augmente : **la formation du dioxyde est thermodynamiquement favorisée à basse température**.

### Q15
#### Solution

La somme des entropies molaires standard des produits, diminuée de celle des réactifs, avec leurs coefficients respectifs, donne :

$$\frac{\Delta_\mathrm r S_1^\circ}{\mathrm{J\,mol^{-1}\,K^{-1}}}=(3\times80+190+3\times190)-(3\times100+2\times190).$$

$$\boxed{\Delta_\mathrm r S_1^\circ(298\ \mathrm K)=+320\ \mathrm{J\,mol^{-1}\,K^{-1}}}$$

### Q16
#### Solution

Sous l’hypothèse d’indépendance en température de l’enthalpie et de l’entropie standard de réaction, on utilise $\Delta_\mathrm r G_1^\circ(T)=\Delta_\mathrm r H_1^\circ-T\Delta_\mathrm r S_1^\circ$. Ainsi :

$$\boxed{\Delta_\mathrm r G_1^\circ(T)=-326\ \mathrm{kJ\,mol^{-1}}-T\left(0{,}320\ \mathrm{kJ\,mol^{-1}\,K^{-1}}\right)}$$

### Q17
#### Solution

À 900 K, $\Delta_\mathrm r G_1^\circ=(-326-0{,}320\times900)\ \mathrm{kJ\,mol^{-1}}=-614\ \mathrm{kJ\,mol^{-1}}$. Avec la valeur approchée de $R$ fournie :

$$\ln K_1^\circ=-\frac{\Delta_\mathrm r G_1^\circ}{RT}\simeq\frac{614\,000}{8\times900}\simeq85.$$

Puisque $\ln 10\simeq2{,}3$, on obtient :

$$\boxed{K_1^\circ(900\ \mathrm K)\simeq10^{37}}$$

L’équilibre reste **très favorable aux produits** à 900 K.

## Partie IV — Réduction du trioxyde d’uranium par le carbone solide

### Q18
#### Solution

**Le broyage accélère la formation du dioxyde pendant la montée en température.** Sur la figure 3, au voisinage de **590 °C**, le pic associé à la formation de $\mathrm{UO_2}$ atteint environ $-0{,}3\,\%/\mathrm{min}$ pour le mélange broyé, contre environ $-0{,}1\,\%/\mathrm{min}$ pour le mélange non broyé. La marche de masse associée atteint 4,7 % pour le mélange broyé. La perte de 2,3 % vers 440 °C correspond à la formation de l’intermédiaire $\mathrm{U_3O_8}$.

Le broyage rend le mélange plus intime et augmente la surface de contact entre l’oxyde et le carbone, ce qui explique cet **effet cinétique**.

## Partie V — Obtention du tétrafluorure d’uranium

### Q19
#### Solution

Les activités des solides purs sont égales à 1. Pour les gaz assimilés à des gaz parfaits, la loi d’action de masse donne :

$$K_2^\circ=\frac{(p_{\mathrm{H_2O}}/p^\circ)^2}{(p_{\mathrm{HF}}/p^\circ)^4}.$$

Le gaz sortant est constitué de $\mathrm{HF}$ et de $\mathrm{H_2O}$. En notant $P$ la pression totale et $x=p_{\mathrm{HF}}/p_{\mathrm{H_2O}}$, on a $p_{\mathrm{H_2O}}=P/(1+x)$ et $p_{\mathrm{HF}}=xP/(1+x)$. Ainsi :

$$K_2^\circ=\left(\frac{p^\circ}{P}\right)^2\frac{(1+x)^2}{x^4}.$$

Avec $P=p^\circ=1\ \mathrm{bar}$ et $x=10^{-2}$ :

$$\boxed{K_2^\circ(200\ ^\circ\mathrm C)\simeq1{,}0\times10^8}$$

## Bilan

La maille contient quatre motifs $\mathrm{UO_2}$. Le dosage fait passer l’uranium du degré VI au degré IV, puis le réoxyde à raison de deux ions permanganate pour cinq ions uranium(IV). Pour les transformations des solides, il faut distinguer l’effet de la température sur une constante d’équilibre de l’effet du broyage sur la vitesse de réaction.
