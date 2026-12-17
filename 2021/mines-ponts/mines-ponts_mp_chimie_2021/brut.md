# Mines-Ponts MP — Chimie 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/51d2ceba8b19699e5c46094e0c325e27d36569c1#diff-d4ed4d8fe0c02eb75a03d5c94febf2281893b2261d7a7603412b9254a6e01555) |

## Présentation du sujet

L'épreuve « Autour du strontium » comporte 23 questions en cinq parties indépendantes, à traiter en 1 h 30 sans calculatrice. Les trois premières parties portent sur l'atome de strontium, la structure du fluorure de strontium et la décroissance radioactive du strontium 90. Les deux dernières étudient l'effet du dioxyde de carbone sur la solubilité de la strontianite, puis les potentiels et la consommation de dioxygène d'une pile alcaline.

## A) Structure électronique

### Q1
#### Solution

Le strontium appartient à la cinquième période et à la deuxième colonne : ses deux électrons de valence occupent la sous-couche $5s$. L'élément situé juste au-dessus est le calcium, de la quatrième période. Les configurations fondamentales sont :

$$\boxed{\mathrm{Sr} : [\mathrm{Kr}]\,5s^2}$$

$$\boxed{\mathrm{Ca} : [\mathrm{Ar}]\,4s^2}$$

Ces deux alcalino-terreux forment des cations divalents de tailles comparables, bien que $\mathrm{Sr^{2+}}$ soit plus gros que $\mathrm{Ca^{2+}}$. **Un ion strontium peut donc occuper un site du calcium dans la phase minérale de l'os sans en changer la charge.**

### Q2
#### Solution

La perte des deux électrons $5s$ donne **$\mathrm{Sr^{2+}}$, de configuration à couches fermées $[\mathrm{Kr}]$**. Une troisième ionisation imposerait d'arracher un électron de cœur, beaucoup plus lié. L'état d'oxydation usuel dans les composés du strontium est donc $+\mathrm{II}$.

### Q3
#### Solution

L'ion carbonate possède $4+3\times6+2=24$ électrons de valence. Une forme de Lewis est :

$$
\left[
\mathord{:}\overset{\cdot\!\cdot}{\underset{\cdot\!\cdot}{\mathrm O^{-}}}
{-}\mathrm C\left(=\overset{\cdot\!\cdot}{\underset{\cdot\!\cdot}{\mathrm O}}\right){-}
\overset{\cdot\!\cdot}{\underset{\cdot\!\cdot}{\mathrm O^{-}}}\mathord{:}
\right]^{2-}
$$

Chaque oxygène simplement lié porte **trois doublets non liants et une charge formelle $-1$**. L'oxygène doublement lié porte deux doublets non liants et aucune charge ; le carbone n'a pas de doublet libre. La double liaison peut être placée sur chacun des trois oxygènes : il y a **trois formes mésomères équivalentes**.

## B) Cristallographie

### Q4
#### Solution

La maille CFC contient $8/8+6/2=4$ ions $\mathrm{Sr^{2+}}$. Ses huit sites tétraédriques sont les centres des huit petits cubes d'arête $a/2$ constituant la maille. L'électroneutralité de $\mathrm{SrF_2}$ impose huit ions $\mathrm{F^-}$ pour quatre cations : **les huit sites sont occupés**.

### Q5
#### Solution

Projection sur le plan $(x,y)$, en coordonnées réduites. A désigne un strontium à chacune des cotes $z=0$ et $z=1$ ; B un strontium à $z=1/2$ ; F un fluorure à chacune des cotes $z=1/4$ et $z=3/4$.

| $y\backslash x$ | $0$ | $1/4$ | $1/2$ | $3/4$ | $1$ |
|---|---|---|---|---|---|
| $1$ | A | · | B | · | A |
| $3/4$ | · | F | · | F | · |
| $1/2$ | B | · | A | · | B |
| $1/4$ | · | F | · | F | · |
| $0$ | A | · | B | · | A |

Chaque fluorure est au centre d'un tétraèdre de quatre strontiums. Autour d'un strontium, les huit fluorures les plus proches occupent les sommets d'un cube. **Coordinences : 8 pour $\mathrm{Sr^{2+}}$ vis-à-vis de $\mathrm{F^-}$ ; 4 pour $\mathrm{F^-}$ vis-à-vis de $\mathrm{Sr^{2+}}$.**

### Q6
#### Solution

Les plus proches voisins de charges opposées, placés par exemple en $(0,0,0)$ et $(1/4,1/4,1/4)$, sont supposés tangents. Leur distance vaut $a\sqrt{3}/4$. Ainsi :

$$r=\frac{\sqrt{3}}{4}a-R$$

$$\boxed{r=(144\sqrt{3}-132)\,\mathrm{pm}\simeq117\,\mathrm{pm}}$$

## C) Cinétique

### Q7
#### Solution

Le noyau initial a $90-52=38$ protons. En désintégration $\beta^-$, un neutron se transforme en proton avec émission d'un électron et d'un antineutrino électronique :

$$\boxed{{}^{90}_{38}\mathrm{Sr}\longrightarrow{}^{90}_{39}\mathrm{Y}+{}^{0}_{-1}\mathrm{e}+\bar{\nu}_e}$$

### Q8
#### Solution

De 1986 à 2016, il s'est écoulé **30 ans, soit une demi-vie**. L'activité du strontium 90 suit la loi $A(t)=A_0\,2^{-t/T_{1/2}}$. Pour l'ensemble du strontium 90 rejeté, en ne considérant que sa décroissance :

$$\boxed{A(2016)=4\,000\,\mathrm{TBq}=4{,}0\times10^{15}\,\mathrm{Bq}}$$

### Q9
#### Solution

L'activité initiale est $8{,}0\times10^{15}\,\mathrm{Bq}$, soit $10^{12}$ fois l'activité finale demandée. Le temps écoulé depuis 1986 vaut :

$$t=T_{1/2}\frac{\ln(A_0/A_f)}{\ln 2}$$

$$\boxed{t=30\,\frac{12\ln 10}{\ln 2}\ \mathrm{ans}\simeq1{,}2\times10^3\ \mathrm{ans}}$$

Il faut donc près de quarante demi-vies.

## D) Thermodynamique du carbonate de strontium

On note $\mathrm{CO_2^*}$ l'espèce dissoute notée « $\mathrm{CO_2,H_2O}$ » dans l'énoncé. Les activités des solutés sont assimilées à $[i]/c^\circ$, avec $c^\circ=1\,\mathrm{mol\,L^{-1}}$.

### Q10
#### Solution

Pour chaque couple, le rapport des activités de la base et de l'acide vaut $10^{\mathrm{pH}-\mathrm pK_a}$. D'où le diagramme de prédominance :

| Domaine | Espèce prédominante |
|---|---|
| $\mathrm{pH}<6{,}4$ | $\mathrm{CO_2^*}$ |
| $6{,}4<\mathrm{pH}<10{,}4$ | $\mathrm{HCO_3^-}$ |
| $\mathrm{pH}>10{,}4$ | $\mathrm{CO_3^{2-}}$ |

À chacune des deux frontières, **les deux espèces adjacentes ont la même activité**.

### Q11
#### Solution

Pour la dissolution d'une mole de solide, les données conduisent à :

$$
\begin{aligned}
\Delta_\mathrm r H^\circ &=(-546-677+1219)\,\mathrm{kJ\,mol^{-1}}\\
&=-4\,\mathrm{kJ\,mol^{-1}},\\
\Delta_\mathrm r S^\circ &=(-33-57-97)\,\mathrm{J\,K^{-1}\,mol^{-1}}\\
&=-187\,\mathrm{J\,K^{-1}\,mol^{-1}}.
\end{aligned}
$$

À $298\,\mathrm K$, $\Delta_\mathrm r G^\circ=\Delta_\mathrm r H^\circ-T\Delta_\mathrm r S^\circ$ vaut environ $51{,}7\,\mathrm{kJ\,mol^{-1}}$. Par conséquent, $\ln K_s=-\Delta_\mathrm r G^\circ/(RT)\simeq-20{,}9$. En arrondissant l'exposant à $-21$ comme dans l'énoncé :

$$\boxed{K_s=a_{\mathrm{Sr^{2+}}}a_{\mathrm{CO_3^{2-}}}\simeq7{,}6\times10^{-10}}$$

### Q12
#### Solution

**Dans le modèle du seul équilibre de dissolution**, les deux ions sont libérés en quantités égales. Alors $K_s=(s/c^\circ)^2$, d'où :

$$\boxed{s_{\text{sans hydrolyse}}=c^\circ\sqrt{K_s}\simeq2{,}8\times10^{-5}\,\mathrm{mol\,L^{-1}}}$$

**Si l'on tient compte de la basicité du carbonate dans l'eau pure**, sans apport extérieur de $\mathrm{CO_2}$, une partie du carbonate dissous est sous forme d'hydrogénocarbonate. Posons $x=[\mathrm{CO_3^{2-}}]/c^\circ$ et $y=[\mathrm{HCO_3^-}]/c^\circ$.

En négligeant $\mathrm{CO_2^*}$ et $\mathrm{H_3O^+}$, le bilan de carbone donne $s/c^\circ\simeq x+y$. L'électroneutralité donne alors $[\mathrm{OH^-}]/c^\circ\simeq y$.

$$
\begin{aligned}
K_s &\simeq x(x+y),\\
y^2 &\simeq (K_e/K_{a2})x.
\end{aligned}
$$

Avec $K_e/K_{a2}=10^{-3{,}6}$, on trouve $x\simeq1{,}16\times10^{-5}$ et $y\simeq5{,}4\times10^{-5}$. La solubilité totale corrigée est donc :

$$\boxed{s_{\text{avec hydrolyse}}\simeq6{,}6\times10^{-5}\,\mathrm{mol\,L^{-1}}}$$

Le pH obtenu, voisin de $9{,}7$, justifie les deux espèces négligées.

### Q13
#### Solution

La relation de Van't Hoff donne :

$$\frac{\mathrm d\ln K_s}{\mathrm dT}=\frac{\Delta_\mathrm r H^\circ}{RT^2}<0$$

La dissolution est exothermique. **Près de $298\,\mathrm K$, une hausse de température diminue $K_s$ et donc la solubilité $c^\circ\sqrt{K_s}$ du modèle de dissolution simple.** Pour la solubilité totale incluant l'hydrolyse, il faudrait également connaître la variation des constantes acido-basiques avec la température.

### Q14
#### Solution

Pour l'équilibre gaz–solution :

$$K=\frac{[\mathrm{CO_2^*}]/c^\circ}{P(\mathrm{CO_2})/P^\circ}$$

La pression imposée étant la pression standard :

$$\boxed{[\mathrm{CO_2^*}]=Kc^\circ=2{,}4\times10^{-2}\,\mathrm{mol\,L^{-1}}}$$

### Q15
#### Solution

La réaction $\mathrm{CO_2^*}+\mathrm{CO_3^{2-}}\rightleftharpoons2\,\mathrm{HCO_3^-}$ est la somme de la première dissociation acide et de l'inverse de la seconde. En l'ajoutant à la dissolution du solide, on obtient :

$$\boxed{K'=K_s\frac{K_{a1}}{K_{a2}}=7{,}6\times10^{-6}}$$

Posons $C=[\mathrm{CO_2^*}]/c^\circ$ et $S'=s'/c^\circ$. On a $[\mathrm{Sr^{2+}}]=s'$. Dans le modèle de dissolution proposé, les hydrogénocarbonates équilibrent pratiquement seuls les charges des cations strontium, soit $[\mathrm{HCO_3^-}]\simeq2s'$. Ainsi :

$$\boxed{K'=\frac{a_{\mathrm{Sr^{2+}}}a_{\mathrm{HCO_3^-}}^2}{a_{\mathrm{CO_2^*}}}\simeq\frac{4(S')^3}{C}}$$

### Q16
#### Solution

Le barbotage maintient $C=0{,}024$. Il vient :

$$\boxed{s'\simeq c^\circ\left(\frac{K'C}{4}\right)^{1/3}\simeq3{,}6\times10^{-3}\,\mathrm{mol\,L^{-1}}}$$

**Le dioxyde de carbone favorise la dissolution** : il transforme le carbonate libre en hydrogénocarbonate. La solubilité est environ 130 fois celle calculée sans hydrolyse en Q12, ou 55 fois celle calculée avec hydrolyse.

## E) Une batterie nucléaire à base d'eau

### Q17
#### Solution

**ET** est l'électrode de travail, **CE** la contre-électrode ou électrode auxiliaire, et **ER** l'électrode de référence. Avec un potentiostat, on balaie le potentiel de ET par rapport à ER. On relève le courant qui circule entre ET et CE et on trace **$i_{\mathrm{ET}}$ en fonction de $V_{\mathrm{ET}}-V_{\mathrm{ER}}$**. Le courant dans la branche de référence doit être négligeable.

### Q18
#### Solution

**Anode, oxydation :**

$$\mathrm{H_2(g)}+2\,\mathrm{OH^-(aq)}\longrightarrow2\,\mathrm{H_2O(l)}+2\,\mathrm e^-$$

**Cathode, réduction :**

$$\mathrm{O_2(g)}+2\,\mathrm{H_2O(l)}+4\,\mathrm e^-\longrightarrow4\,\mathrm{OH^-(aq)}$$

En doublant le bilan anodique avant l'addition, on obtient :

$$\boxed{2\,\mathrm{H_2(g)}+\mathrm{O_2(g)}\longrightarrow2\,\mathrm{H_2O(l)}}$$

### Q19
#### Solution

Dans le document 2, les électrons circulent de a vers b dans le fil. L'électrode a est donc **l'anode**, où le dihydrogène est oxydé, et b est **la cathode**, où le dioxygène est réduit.

Les flèches 1 et 2 indiquent les arrivées de gaz, respectivement du côté de b et du côté de a. La flèche 3 indique la sortie d'eau du côté de a. Dans l'électrolyte, la flèche 4 suit le transfert des ions hydroxyde de b vers a.

| Repère | 1 | 2 | 3 | 4 | a | b |
|---|---|---|---|---|---|---|
| Attribution | $\mathrm{O_2}$ | $\mathrm{H_2}$ | $\mathrm{H_2O}$ | $\mathrm{OH^-}$ | anode $(-)$ | cathode $(+)$ |

### Q20
#### Solution

À pression standard des deux gaz, les potentiels de réduction donnés par la loi de Nernst diminuent tous deux de $0{,}06\,\mathrm{pH}$, en volts. À $\mathrm{pH}=14$, par rapport à l'électrode standard à hydrogène :

$$
\begin{aligned}
E_{\mathrm{an,eq}} &\simeq 0-0{,}06\times14=-0{,}84\,\mathrm V,\\
E_{\mathrm{cat,eq}} &\simeq 1{,}23-0{,}06\times14=+0{,}39\,\mathrm V.
\end{aligned}
$$

$$\boxed{\mathcal E_{\mathrm{th}}=E_{\mathrm{cat,eq}}-E_{\mathrm{an,eq}}=1{,}23\,\mathrm V}$$

En débit, les surtensions d'activation élèvent le potentiel de l'anode et abaissent celui de la cathode. La polarisation de concentration et la chute ohmique peuvent encore **réduire la tension disponible**.

### Q21
#### Solution

Avec $i>0$ pour une oxydation, les deux branches utiles sur platine se tracent ainsi :

| Branche | Potentiel d'équilibre | Seuil pratique avec la surtension indiquée | Allure |
|---|---:|---:|---|
| Oxydation de $\mathrm{H_2}$ | $-0{,}84\,\mathrm V$ | $-0{,}84+0{,}10=-0{,}74\,\mathrm V$ | $i>0$ croît vers la droite |
| Réduction de $\mathrm{O_2}$ | $+0{,}39\,\mathrm V$ | $0{,}39-0{,}50=-0{,}11\,\mathrm V$ | $i<0$ augmente en valeur absolue vers la gauche |

```text
 i
 ^                    /  oxydation de H₂
 |                   /
 |                  /
 0------h----------A-------------------------C---------o----> E
 |                                          /
 |                                         /
 |                                        /  réduction de O₂
```

Les points h et o sont les potentiels d'équilibre ; A et C sont les seuils pratiques, tous rapportés à l'ESH. Pour un courant débité $I$, les points de fonctionnement sont lus aux ordonnées **$+I$ à l'anode et $-I$ à la cathode**.

### Q22
#### Solution

Dans le tracé qui assimile les surtensions données à des décalages de seuil, la **tension à vide graphique** est l'écart entre C et A :

$$\boxed{U_{\text{seuils}}\simeq-0{,}11-(-0{,}74)=0{,}63\,\mathrm V}$$

Le rapport $0{,}63/1{,}23\simeq0{,}51$ est cohérent avec un rendement en tension voisin de 50 %.

**Au sens strict**, à courant exactement nul et pour deux électrodes à l'équilibre de leurs couples respectifs, la tension réversible à circuit ouvert est **$1{,}23\,\mathrm V$**. Des surtensions de fonctionnement ne déterminent pas à elles seules la tension à vide réelle mesurée.

### Q23
#### Solution

La réduction d'une mole de dioxygène fournit le bilan de quatre moles d'électrons dans le circuit. Pour un courant constant $I$ durant $\Delta t$, le volume consommé utilement est :

$$V(\mathrm{O_2})=\frac{I\Delta t}{4F}V_m$$

Avec $\Delta t=8\times365\times24\times3600\,\mathrm s$, la charge délivrée vaut environ $5{,}05\times10^3\,\mathrm C$. Ainsi :

$$\boxed{V(\mathrm{O_2})\simeq0{,}33\,\mathrm L}$$

Un rendement **énergétique** de 50 % ne modifie pas ce bilan de charge. Si les 50 % désignaient plutôt la fraction du dioxygène alimenté qui sert effectivement au courant utile, le volume **à fournir** serait le double, soit **$0{,}65\,\mathrm L$** après arrondi.

## Bilan

Le rapport de coordinences $8:4$ traduit la stœchiométrie de $\mathrm{SrF_2}$. Pour la strontianite, le produit de solubilité contraint le **carbonate libre**, non le carbone dissous total : cette distinction explique l'effet du barbotage de $\mathrm{CO_2}$. Pour la pile, la loi de Nernst donne la tension réversible, les courbes intensité-potentiel décrivent les pertes de tension et la loi de Faraday relie le courant à la consommation de gaz.
