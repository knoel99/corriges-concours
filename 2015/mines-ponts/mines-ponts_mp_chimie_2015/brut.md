# Mines-Ponts MP — Chimie 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve dure 1 h 30, sans calculatrice. Ses 23 questions suivent le lithium de l’atome au métal produit par électrolyse. Les trois parties sont indépendantes : propriétés du lithium (Q1 à Q10), séparation chimique à partir du minerai (Q11 à Q18), puis électrolyse du chlorure fondu et bilan énergétique (Q19 à Q23).

## A) Généralités

### Q1
#### Solution

La règle de Klechkowski prescrit le remplissage des sous-couches par $n+\ell$ croissant et, à égalité, par $n$ croissant. D’après le principe de Pauli, une orbitale contient au plus deux électrons, de spins opposés. D’après la règle de Hund, les orbitales d’une même sous-couche sont occupées d’abord séparément, avec des spins parallèles, avant tout appariement.

Le lithium neutre possède trois électrons. Sa configuration fondamentale est **$1s^2\,2s^1$**. Il appartient à la **famille des métaux alcalins** (groupe 1, période 2).

### Q2
#### Solution

La première ionisation enlève l’électron $ns^1$ à l’atome gazeux. En descendant la colonne des alcalins, cet électron occupe une couche plus éloignée du noyau et davantage écrantée par les électrons internes. Il est moins fortement lié. **C’est donc pour le lithium que l’arrachement de l’électron de valence demande le plus d’énergie parmi les métaux de la colonne.**

### Q3
#### Solution

Le potentiel très négatif du couple $\mathrm{Li^+/Li}$ est mis à profit dans les **piles au lithium** : le lithium constitue l’électrode négative en décharge. À potentiel de l’électrode positive fixé, la tension $U=E_+-E_-$ est d’autant plus élevée que $E_-$ est bas.

### Q4
#### Solution

Les deux isotopes stables sont ${}^{6}_{3}\mathrm{Li}$ et ${}^{7}_{3}\mathrm{Li}$. On approche leurs masses molaires par leurs nombres de masse exprimés en $\mathrm{g\,mol^{-1}}$. Si $x$ est la fraction en nombre de l’isotope 6, la masse molaire moyenne impose :

$$6x+7(1-x)=6{,}951.$$

Les abondances en nombre sont donc **$4{,}9\,\%$ de lithium 6 et $95{,}1\,\%$ de lithium 7**, avec les données du sujet.

### Q5
#### Solution

Voici la maille d’arête $a$ décomposée en trois sections parallèles ; `o` représente un atome et `+` un coin du cadre sans atome dans la section considérée.

```text
z = 0        z = a/2       z = a
o---o        +---+         o---o
|   |        | o |         |   |
o---o        +---+         o---o
```

Chaque sommet est commun à huit mailles, tandis que le centre appartient en propre à la maille. On compte **$8\times \tfrac18+1=2$ atomes par maille**.

La coordinence est le nombre de plus proches voisins d’un atome dans le cristal. L’atome central a pour plus proches voisins les huit sommets, à la distance $a\sqrt{3}/2$. Par répétition du réseau, un atome de sommet a lui aussi **la coordinence 8**.

### Q6
#### Solution

Dans le modèle des sphères en contact, une grande diagonale du cube joint trois centres atomiques alignés. Sa longueur vaut quatre rayons métalliques :

$$a\sqrt{3}=4r_{\mathrm m}.$$

Avec $r_{\mathrm m}=155\,\mathrm{pm}$, on trouve **$a\simeq358\,\mathrm{pm}$**, soit environ $0{,}36\,\mathrm{nm}$.

La masse volumique donne une estimation indépendante :

$$a=\left(\frac{2M(\mathrm{Li})}{\rho N_A}\right)^{1/3}.$$

Avec $\rho=0{,}53\,\mathrm{g\,cm^{-3}}$, elle conduit à $a\simeq3{,}5\times10^{-8}\,\mathrm{cm}$, soit environ $350\,\mathrm{pm}$, en bon accord avec l’estimation géométrique.

### Q7
#### Solution

Le lithium cède un électron et l’ion hydrogène le capte. Avec le coefficient 1 pour le métal, le bilan en milieu acide est :

$$\boxed{\mathrm{Li(s)}+\mathrm{H^+(aq)}\longrightarrow\mathrm{Li^+(aq)}+\tfrac12\,\mathrm{H_2(g)}}$$

Avec la notation $\mathrm{H_3O^+}$ au lieu de $\mathrm{H^+}$, une molécule d’eau apparaît en outre à droite.

### Q8
#### Solution

La différence des potentiels standard entre le couple de l’oxydant $\mathrm{H^+}$ et celui du réducteur $\mathrm{Li}$ vaut $\Delta E^\circ=3{,}0\,\mathrm V$. La réaction (1) échange un électron par atome de lithium. À $298\,\mathrm K$, la relation $RT\ln K^\circ=nF\Delta E^\circ$ donne :

$$\log_{10}K^\circ=\frac{n\Delta E^\circ}{(RT/F)\ln 10}.$$

Avec $n=1$ et la constante de Nernst fournie, le logarithme vaut environ $50$. Ainsi **$K^\circ\simeq10^{50}$ : la réaction est thermodynamiquement attendue quasi totale** tant que le réactif limitant n’est pas épuisé.

### Q9
#### Solution

« Réagit peu » peut décrire une **faible vitesse de réaction**, non une faible constante d’équilibre. Une cinétique lente de dégagement du dihydrogène sur le lithium, ou une couche superficielle freinant l’attaque du métal, peut limiter le courant de réaction. Les données ne permettent pas d’identifier un mécanisme cinétique unique.

### Q10
#### Solution

En convention anodique positive, la branche d’oxydation du lithium s’élève à droite de $E_{\mathrm{Li}}$ ; la branche de réduction de $\mathrm{H^+}$ est négative à gauche de $E_{\mathrm H}$. Dans les conditions standard, ces potentiels d’équilibre sont respectivement $-3{,}0\,\mathrm V$ et $0\,\mathrm V$. Allure possible, sans échelle :

```text
i
^                            /   oxydation de Li
|                        ___/
|                  A----/
|               __/:
0--------------o---:---------------------o----> E
|                  :             _______/
|                  C------------/   réduction de H+
|              ___/
              E_Li E_m                  E_H
```

Sans courant extérieur, le potentiel mixte $E_{\mathrm m}$ vérifie $i_{\mathrm a}(E_{\mathrm m})+i_{\mathrm c}(E_{\mathrm m})=0$. Les points A et C ont donc des ordonnées opposées. Pour rendre compte d’une réaction lente, **leur valeur absolue commune, le courant de corrosion, doit être faible** malgré l’écart des potentiels d’équilibre.

## B) Élaboration du lithium à partir du minerai : passage par des composés intermédiaires

### Q11
#### Solution

D’après (2), une mole de spodumène, comptée avec la formule de l’énoncé, consomme huit moles de $\mathrm{H^+}$, donc quatre moles de $\mathrm{H_2SO_4}$ si les deux acidités sont fortes. Il faut $392\,\mathrm g$ d’acide pur. Pour une fraction massique $w=0{,}93$ et une masse volumique de solution $\rho_{\mathrm{sol}}\simeq2\,\mathrm{g\,mL^{-1}}$ :

$$V_{\min}=\frac{n(\mathrm{H_2SO_4})M(\mathrm{H_2SO_4})}{w\rho_{\mathrm{sol}}}.$$

La masse de solution est d’environ $422\,\mathrm g$, d’où **$V_{\min}\simeq0{,}21\,\mathrm L$**. Il s’agit du volume stœchiométrique, hors excès industriel.

### Q12
#### Solution

La chaux apporte des ions hydroxyde. La neutralisation permet la précipitation des **hydroxydes métalliques peu solubles** : $\mathrm{Mg(OH)_2}$, $\mathrm{Al(OH)_3}$ et $\mathrm{Fe(OH)_2}$ ou $\mathrm{Fe(OH)_3}$ selon l’état d’oxydation du fer. Pour le calcium, l’hydroxyde correspondant est $\mathrm{Ca(OH)_2}$ ; en milieu sulfaté, une élimination sous forme de $\mathrm{CaSO_4}$ est également possible, selon la saturation.

**L’hydroxyde de lithium est soluble** aux concentrations considérées : le lithium reste en solution sous forme $\mathrm{Li^+}$.

### Q13
#### Solution

La concentration initiale de l’impureté vaut environ $10^{-3}\,\mathrm{mol\,L^{-1}}$. En assimilant les activités aux concentrations rapportées à $c^\circ=1\,\mathrm{mol\,L^{-1}}$, la condition de saturation s’écrit :

$$K_s=\frac{[\mathrm{Al^{3+}}]}{c^\circ}\left(\frac{[\mathrm{OH^-}]}{c^\circ}\right)^3.$$

- **Début de précipitation.** La concentration en aluminium dissous vaut encore $10^{-3}\,\mathrm{mol\,L^{-1}}$. Avec $K_s\simeq10^{-33}$, il faut $[\mathrm{OH^-}]\simeq10^{-10}\,\mathrm{mol\,L^{-1}}$. À $25\,^\circ\mathrm C$, cela donne **$\mathrm{pH}\simeq4$**.
- **Précipitation de $99{,}9\,\%$.** Il reste un millième de l’aluminium initial, soit $[\mathrm{Al^{3+}}]\simeq10^{-6}\,\mathrm{mol\,L^{-1}}$. La saturation impose alors $[\mathrm{OH^-}]\simeq10^{-9}\,\mathrm{mol\,L^{-1}}$, soit **$\mathrm{pH}\simeq5$**.

### Q14
#### Solution

**Le carbonate de lithium est moins soluble dans l’eau que le carbonate de sodium.** Le carbonate de sodium est un sel soluble, utilisé ici comme source d’ions carbonate en solution. En présence de $\mathrm{Li^+}$, c’est le carbonate de lithium que l’on récupère à l’état de précipité.

### Q15
#### Solution

Pour une mole de carbonate de lithium, la dissolution (3) s’écrit :

$$\boxed{\mathrm{Li_2CO_3(s)}\rightleftharpoons 2\,\mathrm{Li^+(aq)}+\mathrm{CO_3^{2-}(aq)}}$$

### Q16
#### Solution

La solubilité diminue quand la température augmente : le chauffage d’une solution saturée au contact du solide favorise la précipitation. Le chauffage favorisant le sens endothermique, c’est la réaction inverse de (3) qui est endothermique. **La dissolution est exothermique.**

### Q17
#### Solution

La grandeur est **l’enthalpie standard de réaction** dans le sens de la dissolution, ou enthalpie standard de dissolution :

$$\boxed{\Delta_{\mathrm r}H^\circ_3<0}$$

### Q18
#### Solution

En eau pure, en négligeant les réactions secondaires et les écarts à l’idéalité, une solubilité molaire $s$ donne $[\mathrm{Li^+}]=2s$ et $[\mathrm{CO_3^{2-}}]=s$. Ainsi :

$$K_s(T)=4\left(\frac{s(T)}{c^\circ}\right)^3.$$

Entre $T_1=293\,\mathrm K$ et $T_2=373\,\mathrm K$, la solubilité est divisée par deux et $K_s$ est donc divisé par huit. En supposant $\Delta_{\mathrm r}H^\circ_3$ constante sur l’intervalle, l’intégration de la loi de van ’t Hoff donne :

$$\Delta_{\mathrm r}H^\circ_3=\frac{R\ln[K_s(T_2)/K_s(T_1)]}{1/T_1-1/T_2}.$$

Le logarithme vaut $-\ln 8\simeq-2{,}08$ et le dénominateur vaut environ $7{,}3\times10^{-4}\,\mathrm{K^{-1}}$. On obtient **$\Delta_{\mathrm r}H^\circ_3\simeq-24\,\mathrm{kJ\,mol^{-1}}$**.

## C) Élaboration du lithium à partir du minerai : électrolyse

### Q19
#### Solution

Le bain fondu est anhydre. À la **cathode**, les ions lithium du bain sont réduits :

$$\mathrm{Li^+}+e^-\longrightarrow\mathrm{Li(l)}.$$

À l’**anode**, les ions chlorure du bain sont oxydés :

$$2\,\mathrm{Cl^-}\longrightarrow\mathrm{Cl_2(g)}+2e^-.$$

En doublant la demi-équation cathodique, il vient :

$$\boxed{2\,\mathrm{LiCl(l)}\longrightarrow2\,\mathrm{Li(l)}+\mathrm{Cl_2(g)}}$$

### Q20
#### Solution

L’électrode **a**, pôle négatif, est la **cathode annulaire** ; l’électrode **b**, pôle positif, est l’**anode en graphite**. Les repères 2 et 4 se retrouvent du côté du collecteur. La lecture cohérente des repères est :

| Zone | Ion consommé | Produit recueilli |
|---|---|---|
| Cathode a, sur les côtés de la coupe | **1 : ion lithium $\mathrm{Li^+}$** | **2 : lithium liquide $\mathrm{Li(l)}$** |
| Anode b, au centre de la coupe | **3 : ion chlorure $\mathrm{Cl^-}$** | **4 : dichlore gazeux $\mathrm{Cl_2(g)}$** |

### Q21
#### Solution

La tension réversible à opposer à la recombinaison des produits s’estime, avec les potentiels du sujet, par :

$$U_{\min}\simeq E^\circ(\mathrm{Cl_2/Cl^-})-E^\circ(\mathrm{Li^+/Li}).$$

D’où **$U_{\min}\simeq4{,}4\,\mathrm V$**. Pour imposer un courant non nul, il faut en outre vaincre les **surtensions aux électrodes** et la **chute ohmique** dans la cellule. La tension en fonctionnement, de $6$ à $7{,}5\,\mathrm V$, est donc supérieure à la tension réversible.

### Q22
#### Solution

La production d’une mole de dichlore accompagne celle de deux moles de lithium. La masse journalière de dichlore attendue est :

$$m(\mathrm{Cl_2})=m(\mathrm{Li})\frac{M(\mathrm{Cl_2})}{2M(\mathrm{Li})}.$$

Le rapport des masses vaut environ $71/(2\times6{,}951)\simeq5{,}1$. Pour $275\,\mathrm{kg}$ de lithium, on attend **environ $1{,}4\times10^3\,\mathrm{kg}$ de dichlore**, en accord avec le document.

### Q23
#### Solution

À rendement faradique unité, une mole de lithium produite nécessite une charge $F$. La charge et l’énergie d’électrolyse par unité de masse sont donc :

$$\frac{Q}{m}=\frac{F}{M(\mathrm{Li})},$$

$$\frac{W_{\mathrm{él}}}{m}=\frac{UF}{M(\mathrm{Li})}.$$

Avec $M(\mathrm{Li})=6{,}951\times10^{-3}\,\mathrm{kg\,mol^{-1}}$, on trouve environ $1{,}39\times10^7\,\mathrm{C\,kg^{-1}}$. Pour $U$ compris entre $6$ et $7{,}5\,\mathrm V$, en utilisant $1\,\mathrm{kWh}=3{,}6\times10^6\,\mathrm J$, on obtient **$23$ à $29\,\mathrm{kWh\,kg^{-1}}$ de lithium**.

Les $30$ à $35\,\mathrm{kWh\,kg^{-1}}$ annoncés comprennent aussi **le chauffage de la cellule**. Un rendement faradique inférieur à l’unité augmenterait également la dépense par kilogramme recueilli.

## Bilan

Le potentiel très négatif du lithium explique à la fois l’intérêt des piles au lithium et la forte tension nécessaire pour régénérer le métal à partir du chlorure. La préparation du sel repose, elle, sur deux précipitations sélectives : celle des impuretés lors de la neutralisation, puis celle du lithium sous forme de carbonate. Le bilan final se ramène à une mole d’électrons par mole de lithium et à une mole de dichlore pour deux moles de métal.
