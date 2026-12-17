# Mines-Ponts PSI — Chimie 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve, d'une durée de 1 h 30 sans calculatrice, comporte 22 questions sur le gadolinium. La partie A étudie l'ion $\mathrm{Gd^{3+}}$ par complexation et spectrophotométrie. La partie B porte sur le cristal métallique, le diagramme cuivre–gadolinium et l'obtention du métal. La partie C étudie un dépôt cathodique : le produit recherché est cette fois un **hydroxyde**, et non le métal. Les lectures graphiques qui ne peuvent pas être reconstituées à partir du texte sont distinguées des résultats calculables.

## A) L'ion $\mathrm{Gd^{3+}}$

### Q1
#### Solution

Après le xénon, il reste $64-54=10$ électrons à placer. La règle de Klechkowski fait remplir $6s$, puis $4f$ avant $5d$. La configuration **prévue par la règle de remplissage** est donc :

$$\boxed{[\mathrm{Xe}]\,4f^8\,6s^2}$$

### Q2
#### Solution

Dans la configuration **réelle** $[\mathrm{Xe}]\,4f^7\,5d^1\,6s^2$, la perte des deux électrons $6s$ et de l'électron $5d$ conduit à :

$$\boxed{\mathrm{Gd^{3+}}:\ [\mathrm{Xe}]\,4f^7}$$

La sous-couche $4f$ est alors à demi remplie, avec un électron dans chacune de ses sept orbitales, configuration particulièrement stable. Une ionisation supplémentaire entamerait cette sous-couche, ce qui explique qualitativement la fréquence du degré d'oxydation $+\mathrm{III}$.

### Q3
#### Solution

La première acidité étant forte, $\mathrm{H_4Ch}$ est dissocié dans l'eau. Le diagramme de prédominance, lu de gauche à droite dans le sens des pH croissants, est :

$$\mathrm{H_3Ch^-}\ \underset{2{,}2}{\big|}\ \mathrm{H_2Ch^{2-}}\ \underset{4{,}7}{\big|}\ \mathrm{HCh^{3-}}\ \underset{11{,}8}{\big|}\ \mathrm{Ch^{4-}}$$

À chaque frontière, les deux espèces adjacentes ont même concentration. **À pH 5,9, le ligand libre prédominant est $\mathrm{HCh^{3-}}$.**

### Q4
#### Solution

La bande suivie à $545\,\mathrm{nm}$ se situe dans le vert. Pour une absorption visible dominante dans cette région, la couleur transmise est la couleur complémentaire : **le complexe est attendu pourpre, ou rouge violacé**.

La courbe 1 est celle du ligand libre. Lors des ajouts de gadolinium, le ligand libre est consommé et le complexe se forme : la bande caractéristique du ligand s'atténue, tandis que l'absorbance augmente dans la bande du complexe, notamment à $545\,\mathrm{nm}$. Une fois tout le ligand complexé, l'excès de $\mathrm{Gd^{3+}}$ n'absorbe pas dans le domaine étudié ; à dilution négligeable, le spectre ne change plus.

### Q5
#### Solution

La réaction du premier modèle est :

$$x\,\mathrm{Gd^{3+}}+y\,\mathrm{HCh^{3-}}\rightleftharpoons\big[\mathrm{Gd}_x(\mathrm{HCh})_y\big]^{3(x-y)}$$

Lorsque le ligand est en excès, le gadolinium apporté, de concentration totale $qC_L$, est intégralement complexé. La concentration en complexe est $c_c=qC_L/x$ et la concentration en ligand libre est $C_L-yc_c$. Par additivité des absorbances :

$$A=\ell\big[e_L(C_L-yc_c)+e_c c_c\big]$$

$$\boxed{A=\ell C_L\left[e_L+\frac{q}{x}(e_c-ye_L)\right]\qquad(q<x/y)}$$

### Q6
#### Solution

La première portion de $A(q)$ est affine. Dès que le ligand est épuisé, la concentration en complexe vaut $C_L/y$ et l'absorbance reste égale à $\ell e_c C_L/y$. L'intersection de la portion affine et du plateau a donc pour abscisse le rapport stœchiométrique $q_*=x/y$.

La valeur de la cassure, reprise dans la suite de l'énoncé, est $q_*=1{,}5$. Ainsi :

$$\boxed{2x=3y}$$

La mesure détermine un **rapport**, non les deux entiers séparément.

### Q7
#### Solution

Notons $u$ l'avancement volumique et $h=[\mathrm{H^+}]$, fixé par le tampon. Dans le modèle de l'énoncé, le ligand libre est représenté par $\mathrm{HCh^{3-}}$. Comme $x=1{,}5y$ et $q=1{,}5$, les deux réactifs Gd et ligand sont apportés dans les proportions stœchiométriques. On a $u_{\max}=C_L/y$ et $u_{\mathrm{éq}}=aC_L/y$.

| État | $\mathrm{Gd^{3+}}$ libre | $\mathrm{HCh^{3-}}$ libre | Complexe | $\mathrm{H^+}$ |
|---|---:|---:|---:|---:|
| Initial | $1{,}5C_L$ | $C_L$ | $0$ | $h$ |
| À l'avancement $u$ | $1{,}5C_L-xu$ | $C_L-yu$ | $u$ | $h$ |
| Équilibre | $1{,}5C_L(1-a)$ | $C_L(1-a)$ | $aC_L/y$ | $h$ |

Dans la loi d'action de masse, les concentrations sont prises en unités de $c^\circ=1\,\mathrm{mol\,L^{-1}}$, en assimilant les activités aux concentrations réduites. Il vient :

$$K_{xyz}=\frac{aC_L/y}{[1{,}5C_L(1-a)]^x[C_L(1-a)]^y h^z}$$

En utilisant $x+y=2{,}5y$, on obtient bien :

$$\boxed{K_{xyz}=(1{,}5)^{-1{,}5y}\,\frac{a}{y}\,(1-a)^{-2{,}5y}\,C_L^{1-2{,}5y}\,[\mathrm{H^+}]^{-z}}$$

### Q8
#### Solution

Pour $x=3$ et $y=2$, on prépare plusieurs mélanges de mêmes $C_L$ et $q=1{,}5$, à différents pH tamponnés. On mesure $a$ à l'équilibre. Par spectrophotométrie, si $A_0$ et $A_1$ sont les absorbances de référence pour le ligand respectivement libre et totalement complexé, aux mêmes pH et concentration totale en ligand que l'essai, alors :

$$a=\frac{A-A_0}{A_1-A_0}$$

La Q7 donne, pour chaque mesure :

$$K'_{32z}=\frac{4a}{27C_L^4(1-a)^5}$$

Or $K'_{32z}=K_{32z}[\mathrm{H^+}]^z$, d'où :

$$\boxed{\log_{10}K'_{32z}=\log_{10}K_{32z}-z\,\mathrm{pH}}$$

Si la droite expérimentale a pour pente $m$ et pour ordonnée à l'origine $b$, **$z=-m$ et $K_{32z}=10^b$**.

## B) Le gadolinium métal : cristallographie et métallurgie

### Q9
#### Solution

Dans le réseau cubique centré, les plus proches voisins de l'atome central sont les huit atomes situés aux sommets du cube. **La coordinence est 8.**

### Q10
#### Solution

La maille contient un atome central et huit huitièmes d'atome aux sommets, soit deux atomes. Sa masse vaut $2M(\mathrm{Gd})/N_A$ et son volume vaut $a^3$. Ainsi :

$$\boxed{\rho_\beta=\frac{2M(\mathrm{Gd})}{N_Aa^3}}$$

### Q11
#### Solution

Le contact entre atomes se fait le long d'une grande diagonale du cube. Sa longueur $\sqrt{3}\,a$ correspond à quatre rayons :

$$\boxed{r=\frac{\sqrt{3}}{4}a\simeq176\,\mathrm{pm}}$$

L'écart relatif à la valeur de référence de $180\,\mathrm{pm}$ est d'environ $2\,\%$ : **les valeurs sont cohérentes**.

### Q12
#### Solution

Les composés définis se comptent aux compositions solides fixes, représentées par des verticales intérieures au diagramme. Une fusion est **congruente** si le solide donne un liquide de même composition : le sommet de la verticale rejoint alors le liquidus à cette composition, typiquement en un maximum local.

Pour une abscisse $x_i$ en fraction atomique de Gd, la formule $\mathrm{Cu}_n\mathrm{Gd}_r$ vérifie :

$$\boxed{n=r\,\frac{1-x_i}{x_i}}$$

On choisit $r=1$ ou $2$ pour obtenir les plus petits indices entiers. **La figure 3 n'a pas de tracé lisible dans l'extrait : le nombre de composés et la liste de ceux à fusion congruente ne sont pas déductibles du texte.**

### Q13
#### Solution

On suit, dans le sens des températures décroissantes, la verticale de composition $x_0=0{,}60$ en Gd, depuis $1000\,^\circ\mathrm C$. En partant du domaine liquide, la courbe $T(t)$ descend jusqu'au liquidus $T_L(x_0)$, puis présente une rupture de pente à l'apparition du solide primaire. Elle continue de descendre dans le domaine liquide + solide. Un invariant traversé donne un **palier isotherme** pendant la transformation à trois phases ; pour un eutectique, le liquide résiduel se transforme alors en deux solides. La descente reprend à la fin du palier.

Si, à température ambiante, les deux phases conjuguées ont les compositions $x_1<x_0<x_2$, les fractions du nombre total d'atomes appartenant à chacune sont, par la règle des segments inverses :

$$f_1=\frac{x_2-0{,}60}{x_2-x_1}$$

$$\boxed{f_2=\frac{0{,}60-x_1}{x_2-x_1}}$$

**Les domaines effectivement traversés, les températures de rupture et les compositions $x_1,x_2$ nécessitent la figure 3.** Si du Gd pur est présent dans le solide final, il est de variété $\alpha$.

### Q14
#### Solution

La relation usuelle du liquidus riche en Gd, dont la transcription est altérée, s'écrit :

$$\ln x=\frac{\Delta_{\mathrm{fus}}H^\circ}{R}\left(\frac{1}{T_f}-\frac{1}{T}\right)$$

En dérivant par rapport à $x$ et en utilisant $T(1)=T_f$, on obtient :

$$\boxed{\left.\frac{\mathrm dT}{\mathrm dx}\right|_{x=1}=\frac{RT_f^2}{\Delta_{\mathrm{fus}}H^\circ}}$$

Si $(x_E,T_E)$ désigne l'eutectique terminal, l'approximation rectiligne donne une pente $(T_f-T_E)/(1-x_E)$, donc :

$$\boxed{\Delta_{\mathrm{fus}}H^\circ\simeq RT_f^2\,\frac{1-x_E}{T_f-T_E}}$$

L'annexe donne, en négligeant la variation des enthalpies de changement d'état avec la température, une référence de $10-0=10\,\mathrm{kJ\,mol^{-1}}$ pour la fusion de Gd. Avec $T_f=1585\,\mathrm K$, cela correspond à une pente attendue d'environ $2{,}1\times10^3\,\mathrm K$ par unité de fraction molaire. **Les coordonnées de l'eutectique manquent pour faire l'estimation graphique indépendante.**

### Q15
#### Solution

Deux atomes de Gd imposent deux unités de chlorure mixte, donc dix ions chlorure. Six des dix ions ammonium apportés cèdent chacun un proton ; les trois oxygènes de l'oxyde donnent trois molécules d'eau. À $230\,^\circ\mathrm C$ :

$$\boxed{\mathrm{Gd_2O_3(s)}+10\,\mathrm{NH_4Cl(s)}\longrightarrow2\,\mathrm{(NH_4)_2[GdCl_5](s)}+6\,\mathrm{NH_3(g)}+3\,\mathrm{H_2O(g)}}$$

### Q16
#### Solution

À $1350\,^\circ\mathrm C$, soit $1623\,\mathrm K$, les quatre constituants de l'équation sont au-dessus de leur température de fusion et au-dessous de leur température de vaporisation sous pression standard :

$$2\,\mathrm{GdCl_3(l)}+3\,\mathrm{Ca(l)}\longrightarrow2\,\mathrm{Gd(l)}+3\,\mathrm{CaCl_2(l)}$$

On néglige les variations de $\Delta_r H^\circ$ et $\Delta_r S^\circ$ avec la température pour ces états physiques. Les sommes stœchiométriques calculées sur les lignes des liquides sont :

| Grandeur | Combinaison numérique | Valeur par mole de réaction |
|---|---|---:|
| $\Delta_r H^\circ$ | $2(10)+3(-768)-2(-967)-3(9)$ | $-377\,\mathrm{kJ\,mol^{-1}}$ |
| $\Delta_r S^\circ$ | $2(74)+3(131)-2(198)-3(50)$ | $-5\,\mathrm{J\,K^{-1}\,mol^{-1}}$ |

D'où, pour l'équation telle qu'elle est écrite :

$$\boxed{\Delta_r G^\circ(1623\,\mathrm K)\simeq\Delta_r H^\circ-T\Delta_r S^\circ\simeq-369\,\mathrm{kJ\,mol^{-1}}}$$

La constante d'équilibre est très grande devant 1 : **la réduction par le calcium est thermodynamiquement très favorisée**.

### Q17
#### Solution

À $1623\,\mathrm K$, la pression de vapeur saturante du calcium est supérieure à $0{,}1\,\mathrm{Pa}$ puisque cette pression est déjà atteinte à $790\,\mathrm K$. Celle du gadolinium est inférieure à $0{,}1\,\mathrm{Pa}$ puisqu'elle n'atteint cette valeur qu'à $1680\,\mathrm K$. **Le chauffage sous vide élimine par vaporisation préférentielle le calcium résiduel** provenant de l'excès de réducteur. Sa brièveté limite les pertes de gadolinium.

## C) Électrodéposition cathodique d'hydroxyde de gadolinium

### Q18
#### Solution

À l'apparition du précipité, le produit ionique atteint $K_s$ et la concentration libre en gadolinium est encore assimilée à $10^{-2}\,\mathrm{mol\,L^{-1}}$. La concentration critique en ions hydroxyde est :

$$[\mathrm{OH^-}]_*=\left(\frac{K_s}{[\mathrm{Gd^{3+}}]}\right)^{1/3}\simeq1{,}26\times10^{-7}\,\mathrm{mol\,L^{-1}}$$

Avec $\mathrm pK_e=14$ à $298\,\mathrm K$, la précipitation débute lorsque le **pH local à la cathode** atteint :

$$\boxed{\mathrm{pH}_*\simeq7{,}1}$$

### Q19
#### Solution

La réduction de l'eau puis la précipitation s'écrivent :

$$2\,\mathrm{H_2O(l)}+2e^-\longrightarrow\mathrm{H_2(g)}+2\,\mathrm{OH^-(aq)}$$

$$\mathrm{Gd^{3+}(aq)}+3\,\mathrm{OH^-(aq)}\longrightarrow\mathrm{Gd(OH)_3(s)}$$

En éliminant les ions hydroxyde :

$$\boxed{2\,\mathrm{Gd^{3+}(aq)}+6\,\mathrm{H_2O(l)}+6e^-\longrightarrow2\,\mathrm{Gd(OH)_3(s)}+3\,\mathrm{H_2(g)}}$$

Il faut donc **trois moles d'électrons par mole d'hydroxyde** pour un dépôt idéal.

### Q20
#### Solution

On utilise un **potentiostat à trois électrodes** :

```text
                    Potentiostat
              travail   référence   auxiliaire
                 |          |           |
             support     Ag/AgCl       Pt
             cathodique   jonction     anode
                 |          :           |
                 solution de GdCl3(aq)
                     0,01 mol/L
```

La référence est placée près du support à recouvrir et ne débite pratiquement aucun courant. Le potentiostat impose la différence de potentiel **travail − référence** en faisant circuler le courant entre la cathode et la contre-électrode de platine.

### Q21
#### Solution

À $298\,\mathrm K$, avant précipitation, la relation de Nernst donne, par rapport à l'électrode normale à hydrogène :

$$E_{\mathrm{Gd^{3+}/Gd}}=E^\circ_{\mathrm{Gd^{3+}/Gd}}+\frac{0{,}060\,\mathrm V}{3}\log_{10}(10^{-2})\simeq-2{,}44\,\mathrm V$$

Pour l'hydrogène sous $1\,\mathrm{bar}$, le potentiel d'équilibre de réduction de l'eau vaut $-0{,}060\,\mathrm V\times\mathrm{pH}$, soit environ $-0{,}43\,\mathrm V$ au seuil de précipitation. L'eau est donc réduite à un potentiel beaucoup moins négatif. La précipitation abaisse ensuite l'activité de $\mathrm{Gd^{3+}}$ libre, ce qui rend la réduction de l'ion encore plus difficile. **On n'attend pas de dépôt métallique concurrent dans les conditions aqueuses du procédé.**

### Q22
#### Solution

Posons $\sigma=m/S$ et notons $j$ la valeur absolue de la densité de courant. Pour une efficacité de 100 %, la loi de Faraday et la Q19 donnent la pente théorique :

$$s_{100}=\frac{\mathrm d\sigma_{\mathrm{th}}}{\mathrm dt}=\frac{M(\mathrm{Gd(OH)_3})\,j}{3F}$$

Avec $M(\mathrm{Gd(OH)_3})=208{,}25\,\mathrm{g\,mol^{-1}}$ et $j=0{,}010\,\mathrm{A\,cm^{-2}}$, on trouve $s_{100}\simeq0{,}43\,\mathrm{mg\,cm^{-2}\,min^{-1}}$. Pour une pente mesurée $s_{\mathrm{exp}}=\Delta\sigma/\Delta t$ :

$$\boxed{\eta=\frac{s_{\mathrm{exp}}}{0{,}43\,\mathrm{mg\,cm^{-2}\,min^{-1}}}}$$

**La figure 4 ne fournit aucun couple temps–masse lisible dans l'extrait ; le rendement numérique ne peut pas être calculé.** Une pente inférieure à la pente théorique signifierait que toute la charge ne se traduit pas en hydroxyde : des ions $\mathrm{OH^-}$ peuvent notamment diffuser ou être neutralisés avant la précipitation.

## Bilan

Le dosage donne un rapport Gd/ligand de $3/2$, tandis que la variation de la constante conditionnelle avec le pH permet d'accéder au nombre de protons engagés. La réduction du chlorure fondu par le calcium conduit au gadolinium métallique. En solution aqueuse, au contraire, c'est l'eau qui est réduite : la base qu'elle produit précipite le gadolinium au degré $+\mathrm{III}$.
