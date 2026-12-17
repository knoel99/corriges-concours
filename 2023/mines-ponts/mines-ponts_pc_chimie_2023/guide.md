# Mines-Ponts PC — Chimie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2fa009a9ae4bb519ecbe9e67a7f034e8c95aaa76#diff-36093997d7a2ca662114cc96d885d7c979c281167cf29ff67dce07e2fa973642) |

## Présentation du sujet

Les 46 questions se répartissent en deux problèmes indépendants. Le premier suit la même batterie à trois échelles : équilibre thermodynamique des solutions (Q1–Q10), mesures électriques aux électrodes (Q11–Q16), puis structure électronique et dosage optique (Q17–Q24). Il faut savoir ce que mesure chaque expérience : un potentiel d'équilibre, un courant sous polarisation et une absorbance ne renseignent pas sur la même grandeur.

Le second problème part d'une cétone à six carbones pour construire la (+)-artémisinine. On identifie d'abord les structures par stéréochimie et RMN, puis on suit les atomes de carbone au fil des additions et les atomes d'oxygène au fil des cyclisations. La difficulté principale n'est pas de connaître toute la synthèse : c'est de reconnaître, dans des molécules complexes, un énolate, un aldéhyde conjugué, un chlorure d'acyle ou un alcène coordonné.

**Gestion des 4 h sans calculatrice.** On peut réserver environ deux heures à chaque problème, relecture comprise. Dans le premier, ne pas bloquer le bilan de Faraday ou le dosage de Q23–Q24 sur une difficulté de diagramme orbitalaire. Dans le second, le bloc Q34–Q38 est accessible indépendamment de la réaction de Shapiro. Les indications ci-dessous peuvent se lire une à une.

## Partie I — Utilisation du vanadium dans un système de stockage de l’énergie

Les espèces ne sont pas les mêmes à tous les pH. On commence donc par choisir le couple effectif à chaque électrode ; seulement ensuite on écrit la tension ou on interprète le spectre.

**Thermodynamique électrochimique du vanadium en solution aqueuse**

### Q1
> [!INDICATION]
> Imposer à la somme des nombres d'oxydation la charge indiquée à droite de la formule. Distinguer un indice 2 après O d'une charge $2+$.

#### Solution

Dans ces oxydes et oxoions, chaque oxygène compte pour $-\mathrm{II}$. Ainsi pour $\mathrm{VO_2^+}$ il faut résoudre $x-4=1$, alors que pour $\mathrm{VO^{2+}}$ il faut résoudre $x-2=2$. Pour le tétramère, l'équation est $4x-24=-4$.

| Degré | Ensemble des espèces |
|---|---|
| 0 | V métallique |
| $+\mathrm{II}$ | $\mathrm{V^{2+}}$ et $\mathrm{VO(s)}$ |
| $+\mathrm{III}$ | $\mathrm{V^{3+}}$ et $\mathrm{V_2O_3(s)}$ |
| $+\mathrm{IV}$ | $\mathrm{VO^{2+}}$ et $\mathrm{V_2O_4(s)}$ |
| $+\mathrm{V}$ | $\mathrm{VO_2^+}$, $\mathrm{V_2O_5(s)}$ et $\mathrm{V_4O_{12}^{4-}}$ |

> [!METHODE]
> Garder les noms « vanadyle » pour le cation monooxo de V(IV) et « dioxo » pour le cation de V(V) aide à relire toutes les demi-équations.

### Q2
> [!INDICATION]
> Explorer le diagramme suivant deux directions. Verticalement, chercher un changement de degré d'oxydation. À degré fixé, écrire ce que devient un oxyde au contact d'un acide.

> [!INDICATION]
> La donnée de précipitation de Q4 distingue deux domaines du même degré. Pour le métal, comparer un potentiel de Nernst à la borne basse du graphique.

#### Solution

Sur le bord très acide, les formes cationiques se succèdent par degré décroissant quand le potentiel baisse : $\mathrm{VO_2^+}$, $\mathrm{VO^{2+}}$, $\mathrm{V^{3+}}$, $\mathrm{V^{2+}}$. En particulier, la frontière des deux derniers ne fait pas intervenir de proton. À concentrations égales elle est horizontale à $-0{,}35$ V.

À potentiel élevé, Q4 indique une précipitation lorsqu'on quitte le domaine A vers les pH croissants. Il s'agit donc de l'oxyde de V(V) en B. La forme négativement chargée du même degré est favorisée à pH encore plus élevé : elle occupe C. Le même raisonnement de dissolution en milieu acide place les oxydes de V(IV) et de V(III) à droite des cations correspondants.

| Zone | A | B | C | D |
|---|---|---|---|---|
| Forme | $\mathrm{VO_2^+}$ | $\mathrm{V_2O_5(s)}$ | $\mathrm{V_4O_{12}^{4-}}$ | $\mathrm{VO^{2+}}$ |
| Zone | E | F | G | H |
| Forme | $\mathrm{V_2O_4(s)}$ | $\mathrm{V^{3+}}$ | $\mathrm{V_2O_3(s)}$ | $\mathrm{V^{2+}}$ |

À la limite $\mathrm{V^{2+}/V(s)}$, $E=-1{,}13+0{,}03\log a_{\mathrm{V^{2+}}}$, soit $-1{,}19$ V avec la concentration de tracé. Il faudrait donc étendre le diagramme vers le bas pour chercher le métal. H est le seul domaine visible du vanadium(II). Si H était $\mathrm{VO(s)}$, sa frontière avec $\mathrm{V^{3+}}$ ferait intervenir la demi-équation

$$\mathrm{V^{3+}}+\mathrm{H_2O}+e^-\rightleftharpoons\mathrm{VO(s)}+2\,\mathrm{H^+}.$$

Cette frontière aurait une pente de $+0{,}12\ \mathrm{V}$ par unité de pH. La frontière F/H est horizontale à $-0{,}35$ V, ce qui identifie $\mathrm{V^{2+}}$ en H et exclut un domaine de $\mathrm{VO(s)}$ dans la fenêtre tracée.

### Q3
> [!INDICATION]
> Équilibrer d'abord V et O, puis H, puis les charges. Examiner de quel côté de la demi-équation de réduction se trouvent finalement les protons.

#### Solution

D contient V(IV), G contient V(III). Pour réduire deux ions vanadyle, deux électrons sont donc nécessaires. Une eau apporte le troisième O du solide, d'où :

$$2\,\mathrm{VO^{2+}}+\mathrm{H_2O}+2e^-\rightleftharpoons\mathrm{V_2O_3(s)}+2\,\mathrm{H^+}.$$

Dans la formule de Nernst écrite pour la réduction, les facteurs des réactifs autres que l'électron sont au numérateur. L'activité du solide pur vaut 1, de même que celle de l'eau dans le modèle. Il reste

$$E=E^\circ+\frac{RT}{2F}\ln\frac{a_{\mathrm{VO^{2+}}}^2}{a_{\mathrm{H^+}}^2}.$$

Ici une seule forme dissoute fixe la frontière : sa concentration vaut $10^{-2}$ mol·L⁻¹, et non la moitié. Avec $E^\circ=0{,}05$ V, la droite est donc **$E/\mathrm V=-0{,}07+0{,}06\,\mathrm{pH}$**, sur le segment où D et G sont adjacents.

> [!PIEGE]
> Toutes les droites rédox ne descendent pas avec le pH. Ici la réduction *produit* des protons ; la raréfaction des protons la favorise.

### Q4
> [!INDICATION]
> La frontière A/B ne change pas le degré d'oxydation. Écrire une dissolution acide sans introduire d'électron.

#### Solution

On conserve les deux V de l'oxyde dans deux cations dioxo. Pour conserver aussi O et H, le bilan est

$$\mathrm{V_2O_5(s)}+2\,\mathrm{H^+}\rightleftharpoons 2\,\mathrm{VO_2^+}+\mathrm{H_2O}.$$

Même si l'expérience décrite commence par une *précipitation*, la constante demandée est celle de la *dissolution*. À la toute première apparition du solide, la solution est juste saturée et la quantité de V passée dans le solide est infinitésimale. Ainsi $a_{\mathrm{VO_2^+}}\simeq10^{-2}$ et $a_{\mathrm{H^+}}=10^{-1{,}28}$. On obtient $\log K=2(-2+1{,}28)=-1{,}44$, soit **$K\simeq3{,}6\times10^{-2}$**. Une équation écrite avec un demi-oxyde aurait pour constante $\sqrt K$.

### Q5
> [!INDICATION]
> Construire un chemin qui passe par le cation de V(V). Quelle grandeur standard peut-on additionner le long de ce chemin ?

#### Solution

On dissout d'abord un oxyde selon Q4. On réduit ensuite les deux $\mathrm{VO_2^+}$ formés en utilisant deux fois la demi-équation de potentiel $1{,}00$ V :

$$\mathrm{VO_2^+}+2\,\mathrm{H^+}+e^-\rightleftharpoons\mathrm{VO^{2+}}+\mathrm{H_2O}.$$

Le bilan consomme donc un oxyde, six protons et deux électrons ; il forme deux ions vanadyle et trois eaux. La contribution de dissolution est $-RT\ln K$ et celle des transferts électroniques vaut $-2F\times1{,}00\ \mathrm V$. On identifie la somme à $-2FE^\circ$ :

$$\boxed{E^\circ(\mathrm{V_2O_5/VO^{2+}})=1{,}00\ \mathrm V+\frac{RT}{2F}\ln K\simeq0{,}96\ \mathrm V}.$$

> [!METHODE]
> Les potentiels sont des énergies **par charge**. Pour combiner des réactions, repasser en énergie, sommer, puis diviser par la charge échangée dans le bilan final.

### Q6
> [!INDICATION]
> En mode générateur, l'oxydant du couple de plus haut potentiel reçoit les électrons. Comparer aussi le réducteur du pôle négatif aux protons du milieu.

#### Solution

La réduction positive est celle de Q5 pour les deux ions dissous, prise une fois. À l'autre électrode, $\mathrm{V^{2+}\to V^{3+}+e^-}$. L'électron s'élimine et l'on trouve le bilan de décharge :

$$\mathrm{VO_2^+}+\mathrm{V^{2+}}+2\,\mathrm{H^+}\longrightarrow\mathrm{VO^{2+}}+\mathrm{V^{3+}}+\mathrm{H_2O}.$$

La membrane assure le passage d'ions, pas le transfert des électrons d'une solution à l'autre. Ces derniers passent par le circuit extérieur. Une autre voie est thermodynamiquement possible : au pH très acide, le couple des protons et du dihydrogène est à un potentiel supérieur à celui de V(III)/V(II). D'où **$2\,\mathrm{V^{2+}}+2\,\mathrm{H^+}\to2\,\mathrm{V^{3+}}+\mathrm{H_2}$**. Elle consommerait le stock chargé sans fournir le travail électrique recherché. Le diagramme prévoit le sens possible, non la vitesse.

### Q7
> [!INDICATION]
> Écrire les deux potentiels pour des demi-équations orientées toutes deux en réduction. Soustraire ensuite le potentiel négatif du potentiel positif.

#### Solution

Notons $c_j$ la concentration de l'ion du degré $j$. Dans l'approximation idéale des solutions, les potentiels valent

$$E_+=E_+^\circ+\frac{RT}{F}\ln\left(\frac{c_5}{c_4}a_{\mathrm{H^+}}^2\right),$$

$$E_-=E_-^\circ+\frac{RT}{F}\ln\frac{c_3}{c_2}.$$

La différence standard est $1{,}00-(-0{,}35)=1{,}35$ V. En logarithmes décimaux à 298 K :

$$\boxed{\Delta E/\mathrm V=1{,}35-0{,}12\,\mathrm{pH}+0{,}06\log\frac{c_5c_2}{c_4c_3}}.$$

La f.é.m. est élevée au début d'une décharge parce que les réactifs V(V) et V(II) sont alors abondants par rapport aux produits. Renforcer l'acidité du côté positif augmente aussi cette f.é.m. Pour augmenter l'énergie utilisable, on peut accroître le volume ou la concentration totale en vanadium soluble : cela augmente le nombre de moles susceptibles d'échanger un électron. À composition fixée, la température intervient dans le terme de Nernst et dans les potentiels standard. Le coefficient positif indiqué dans l'énoncé montre qu'au voisinage de 298 K, la f.é.m. standard augmente avec la température. Enfin, une bonne conduction ionique, des électrodes efficaces et un faible passage d'ions vanadium à travers la membrane limitent les pertes.

> [!PIEGE]
> Multiplier **toutes** les concentrations de vanadium par deux à état de charge fixé ne multiplie pas la tension par deux : les facteurs disparaissent du quotient. C'est la capacité qui double.

### Q8
> [!INDICATION]
> Dériver la relation entre travail électrique réversible et enthalpie libre standard par rapport à la température. Convertir les millivolts avant de calculer.

#### Solution

Il ne faut compter qu'**un** électron : celui libéré d'un côté est celui consommé de l'autre. Pour le sens de décharge, on a

$$\Delta_rG^\circ=-F\Delta E^\circ\simeq-10^5\times1{,}35\ \mathrm{J\,mol^{-1}}.$$

La dérivée de $\Delta_rG^\circ$ par rapport à $T$ à pression fixée étant $-\Delta_rS^\circ$, la dérivée positive du potentiel donne une entropie positive :

$$\Delta_rS^\circ=F\left(\frac{\partial\Delta E^\circ}{\partial T}\right)_p\simeq10^5\times10^{-3}\ \mathrm{J\,mol^{-1}\,K^{-1}}.$$

À 298 K, $T\Delta_rS^\circ$ vaut environ $30$ kJ·mol⁻¹. Le bilan est donc **$\Delta_rG^\circ\simeq-135$ kJ·mol⁻¹, $\Delta_rH^\circ\simeq-105$ kJ·mol⁻¹ et $\Delta_rS^\circ\simeq+100$ J·mol⁻¹·K⁻¹**. Le sens de charge aurait les signes opposés.

### Q9
> [!INDICATION]
> Les constantes de l'annexe sont écrites dans le sens de la dissociation acide des complexes. Former d'abord le rapport « libre sur complexé », puis convertir ce rapport en fraction du total.

#### Solution

Pour V(IV), l'équilibre est $\mathrm{VOSO_4+H^+\rightleftharpoons VO^{2+}+HSO_4^-}$. Il donne

$$\frac{[\mathrm{VO^{2+}}]}{[\mathrm{VOSO_4}]}=K_1\frac{[\mathrm{H^+}]}{[\mathrm{HSO_4^-}]}\simeq10^{0{,}3}.$$

Le rapport vaut environ 2 : deux parts de forme libre pour une de complexe. Pour V(V), l'équation analogue donne environ $10^{1{,}1}$, soit 12 à 13 parts de $\mathrm{VO_2^+}$ pour une de $\mathrm{VO_2SO_4^-}$.

Les fractions libres sont donc **environ 67 % pour V(IV) et 93 % pour V(V)**. Ce sont des estimations en concentrations ; dans un milieu sulfurique aussi concentré on ne leur attribue pas la précision d'un calcul avec coefficients d'activité mesurés.

### Q10
> [!INDICATION]
> Identifier l'ordonnée de chaque graphe. Une solubilité mesurée à une température donnée et une concentration suivie après plusieurs centaines d'heures répondent à deux questions différentes.

#### Solution

À gauche, augmenter la température est favorable à la dissolution du sulfate de vanadyle. À température donnée, augmenter la concentration en acide sulfurique réduit au contraire la teneur admissible en V(IV). Il y a donc un risque pour cette forme en solution froide et très chargée en sulfate.

À droite, la grandeur utile est la quantité de V(V) **qui reste** en solution pendant le stockage. Pour les concentrations initiales étudiées, le domaine 20–30 °C est plus favorable que les températures de 40 à 50 °C : une perte de V(V) dissous se manifeste à chaud. Au bout d'environ 1 000 h, la solution initialement à 3 mol·L⁻¹ reste près de cette concentration à 20–30 °C. À 50 °C, elle est descendue à environ 1,8 mol·L⁻¹. Par ailleurs, l'équation de Q4 montre qu'une acidité suffisante s'oppose à la précipitation de $\mathrm{V_2O_5}$.

**Choix de fonctionnement :** plutôt 20–30 °C, une solution nettement acide mais pas la plus concentrée possible en acide sulfurique, et une teneur en V compatible avec le stockage prolongé aux deux états extrêmes de charge. On peut choisir environ 2 mol·L⁻¹ de vanadium et environ 2 mol·L⁻¹ de $\mathrm{H_2SO_4}$ initial. À cette acidité, le graphe de gauche donne une solubilité de V(IV) supérieure à 2 mol·L⁻¹ dès 20 °C. Celui de droite montre que V(V) à 2 mol·L⁻¹ reste dissous à 20–30 °C sur la durée de l'expérience. Sans cette vérification, proposer simplement « 3 mol·L⁻¹, puisque la capacité augmente » ne suffit pas.

**Fonctionnement d’une batterie à flux rédox à base de vanadium**

### Q11
> [!INDICATION]
> Séparer l'organe qui mesure le potentiel de celui qui permet de fermer le circuit de courant.

#### Solution

On emploie une cellule à trois électrodes et un potentiostat. Dans chaque électrolyte, le carbone est l'électrode de **travail**. La **référence** peut être par exemple une électrode Ag/AgCl de potentiel connu ; elle est reliée à une entrée de forte impédance. La **contre-électrode** (par exemple en platine) supporte la réaction qui permet au courant de circuler.

```text
Mesure/asservissement de E :   travail (C)  —  référence, i ≈ 0
Passage et mesure de i :       travail (C)  —  contre-électrode
                          les trois électrodes baignent dans l'électrolyte
```

Le potentiostat ajuste le courant pour imposer la différence de potentiel travail–référence demandée. En faisant varier la consigne, on obtient $i(E)$. Il faut employer la même échelle de potentiel pour comparer les deux compartiments. Un simple branchement aux deux bornes de la batterie ne séparerait pas leurs réponses.

### Q12
> [!INDICATION]
> Écrire, pour chaque compartiment, les deux sens de sa demi-équation. Annoter le côté des potentiels faibles avant celui des potentiels élevés.

> [!INDICATION]
> Un courant ne peut rester limité par l'apport d'un soluté que tant qu'une autre réaction ne prend pas le relais.

#### Solution

Tracé qualitatif de la figure 4, avec les branches (1) à (6) et deux points de fonctionnement en charge.

```text
  i
  ↑                    ╭────── (3)                                 ╱ (6)
  │                   ╱                                   (5)     │
  │                   │                                   ╭──────╯
 +I┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄╱┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄● P₊
  │                  │                                ╱ :
  0─────────────╭───╯─────────────────────╭─────────╯───┼────────────→ E
  │            ╱                         ╱              :
 −I┄┄┄┄┄┄┄┄┄┄┄● P₋                      │               :
  │    ╭─────╯:                         │               :
  │   ╱ (2)   :                        ╱                :
  │   │       :               (4) ─────╯                :
  │  ╱ (1)    :                                         :
              :                                         :
             E₋ ←──────────── U en charge ────────────→ E₊
```

La vague de V(III)/V(II) est à gauche. Celle de V(V)/V(IV) est à droite. Les branches du vanadium s'annotent comme suit.

- **(2), réduction au pôle négatif** : $\mathrm{V^{3+}}+e^-\to\mathrm{V^{2+}}$.
- **(3), oxydation au pôle négatif** : $\mathrm{V^{2+}}\to\mathrm{V^{3+}}+e^-$.
- **(4), réduction au pôle positif** : $\mathrm{VO_2^+}+2\,\mathrm{H^+}+e^-\to\mathrm{VO^{2+}}+\mathrm{H_2O}$.
- **(5), oxydation au pôle positif** : $\mathrm{VO^{2+}}+\mathrm{H_2O}\to\mathrm{VO_2^+}+2\,\mathrm{H^+}+e^-$.

Sur (1), au bord très négatif, on observe la réduction des protons en $\mathrm{H_2}$ ; sur (6), au bord très positif, l'oxydation de l'eau en $\mathrm{O_2}$. Pour une espèce diluée du vanadium, si la réaction de surface est assez rapide, sa concentration à la surface tend vers zéro. L'apport par transport depuis la solution impose alors un flux maximal et donc un **palier de courant**. Le dégagement gazeux à partir du solvant ou de protons en grand excès ne présente pas cette même limitation sur l'échelle des courbes et peut dissimuler la fin d'une vague.

En décharge on utilise la branche d'oxydation du côté négatif : c'est **l'anode**. On utilise la branche de réduction du côté positif : c'est **la cathode**.

> [!PIEGE]
> « Anode » signifie oxydation, pas « électrode de signe positif ». C'est pourquoi le nom change quand on passe de la charge à la décharge, alors que le pôle positif reste le même compartiment.

### Q13
> [!INDICATION]
> Chercher l'information cinétique près du courant nul, non dans la hauteur des courants limites.

#### Solution

Si, près du potentiel d'équilibre, une très faible polarisation suffit pour obtenir un courant appréciable de l'un ou l'autre signe, le couple est **rapide** à l'échelle de l'expérience. Si les branches ne se développent qu'à distance notable de ce potentiel, avec une plage de courant à peine décelable entre les deux, le transfert est **lent** sur l'électrode considérée. On compare donc la pente et les surpotentiels au voisinage de $i=0$, en tenant compte de l'échelle du graphe.

Sur la figure 4, les deux couples présentent une zone de courant quasi nul entre les branches anodique et cathodique. Les deux transferts sont donc lents à l'échelle du tracé sur le carbone. La zone est nettement plus étendue pour V(V)/V(IV), ce qui traduit des surpotentiels plus élevés que pour V(III)/V(II) dans les conditions de l'expérience.

### Q14
> [!INDICATION]
> Tracer mentalement deux horizontales à égale distance de l'axe des potentiels. En charge, quels sont les réactifs qu'on veut consommer ?

#### Solution

En charge on doit produire V(V) au pôle positif par oxydation, et V(II) au négatif par réduction. Par exemple, choisir $I$ égal à la moitié du plus petit des deux courants limites de charge en valeur absolue, en restant avant les branches parasites. Les deux intersections sont les points $P_+$ et $P_-$ sur le tracé de Q12. On y lit les abscisses suivantes.

- $E_+(+I)$ à l'intersection de l'horizontale $+I$ avec la branche anodique de V(IV) ;
- $E_-(-I)$ à l'intersection de l'horizontale $-I$ avec la branche cathodique de V(III).

La tension imposée entre les pôles est la différence de ces abscisses, **$U_{\rm ch}=E_+(+I)-E_-(-I)$** hors pertes ohmiques ; une résistance série ajouterait $RI$. Le courant conventionnel entre par la borne positive de la batterie.

À mesure que la charge progresse, l'évolution des paliers est la suivante :

| Pôle | Palier anodique | Valeur absolue du palier cathodique |
|---|---|---|
| Positif | diminue : V(IV) est consommé | augmente : V(V) est produit |
| Négatif | augmente : V(II) est produit | diminue : V(III) est consommé |

À pH fixé, le rapport oxydant/réducteur augmente au pôle positif et diminue au négatif. Les potentiels de courant nul s'écartent donc l'un de l'autre. Un courant possible au début peut devenir trop fort en fin de charge.

### Q15
> [!INDICATION]
> Passer des coulombs aux moles d'électrons, puis des moles aux concentrations. Choisir un sens de fonctionnement avant de décider du signe de chaque variation.

#### Solution

Pendant $t$, le générateur fournit en charge une quantité d'électricité $It$ avec $I>0$. Cela correspond à $It/F$ moles d'électrons. Dans **chaque** compartiment, une mole de vanadium change d'état pour une mole d'électrons : il n'y a pas à partager $It/F$ en deux moitiés. Pour le volume $\mathcal V$, posons

$$x(t)=\frac{It}{F\mathcal V}.$$

En charge à partir d'un système déchargé, les ions présents initialement sont $\mathrm{V^{3+}}$ et $\mathrm{VO^{2+}}$. Leurs concentrations sont donc $C_0-x$. Les ions formés, $\mathrm{V^{2+}}$ et $\mathrm{VO_2^+}$, ont chacun la concentration $x$ dans leur réservoir respectif. En décharge à partir d'un système chargé, on échange réactifs et produits.

| État au temps $t$ | V(II) | V(III) | V(IV) | V(V) |
|---|---:|---:|---:|---:|
| Charge commencée à SOC nul | $x$ | $C_0-x$ | $C_0-x$ | $x$ |
| Décharge commencée à SOC unité | $C_0-x$ | $x$ | $x$ | $C_0-x$ |

Vérification : le total de chaque réservoir reste $C_0$. Le temps maximal idéal est $F\mathcal V C_0/I$. S'il y a deux volumes différents, l'avancement en moles est toujours le même, mais la variation de concentration est $It/(F\mathcal V_+)$ ou $It/(F\mathcal V_-)$ suivant le pôle.

### Q16
> [!INDICATION]
> Reporter le tableau de Q15 dans le quotient de Q7. Identifier le terme constant quand l'acidité ne varie pas.

#### Solution

À acidité fixée, la différence des potentiels standard formels est

$$U_f^\circ=\Delta E^\circ+\frac{2RT}{F}\ln a_{\mathrm{H^+}}.$$

Dans chacun des réservoirs de volume $\mathcal V_\pm$, le rapport entre espèce chargée et espèce déchargée vaut $It/(F\mathcal V_\pm C_0-It)$ en charge et son inverse en décharge. La tension réversible de Q7 s'écrit donc

$$
\begin{aligned}
P(t)&=\frac{(It)^2}{(F\mathcal V_+ C_0-It)(F\mathcal V_- C_0-It)},\\
U_{\text{ch}}(t)&=U_f^\circ+\frac{RT}{F}\ln P(t),\\
U_{\text{déch}}(t)&=U_f^\circ-\frac{RT}{F}\ln P(t).
\end{aligned}
$$

On se place pour $0<t<F C_0\min(\mathcal V_+,\mathcal V_-)/I$. Le quotient $P(t)$ augmente au cours du temps. La tension **croît en charge et décroît en décharge**, comme sur la figure 5. Pour deux volumes égaux, $P(t)$ est le carré du rapport commun. Les deux tensions réversibles coïncident alors à un même état de charge et valent $U_f^\circ$ à mi-parcours. Les divergences aux extrémités viennent du modèle, qui suppose les deux formes présentes à chaque pôle.

> [!PIEGE]
> Ne pas remplacer $t$ par zéro dans un logarithme puis interpréter l'infini obtenu comme une tension physique. Le modèle de Nernst employé demande la présence des deux formes. Si l'acidité varie, son terme doit lui aussi être suivi en fonction du temps.

**Suivi de l’état de charge de la batterie par spectrométrie UV-visible**

### Q17
> [!INDICATION]
> Écrire la configuration de l'atome neutre. Pour former le cation, enlever d'abord les électrons de la sous-couche occupée de plus grand nombre quantique principal.

#### Solution

V a 23 électrons. Le cœur argon en contient 18, puis on a $3d^3 4s^2$. L'ion divalent n'a plus les deux électrons $4s$. **Sa configuration est $[\mathrm{Ar}]\,3d^3$** ; il reste donc trois électrons métalliques à placer dans le diagramme de Q19. Une ionisation supplémentaire donnerait $3d^2$.

### Q18
> [!INDICATION]
> Pour chaque orbitale métallique, regarder son signe aux six positions des ligands. Les contributions peuvent s'ajouter, s'annuler deux à deux, ou être nulles parce qu'un ligand est sur un nœud.

#### Solution

| Fragment | $d_{xy}$ | $d_{xz}$ | $d_{yz}$ | $d_{x^2-y^2}$ | $d_{z^2}$ | $s$ |
|---|---|---|---|---|---|---|
| $\Phi_1$ | | | | | | oui |
| $\Phi_2$ | | | | | oui | |
| $\Phi_3$ | | | | oui | | |
| $\Phi_4$ | | | | | | |
| $\Phi_5$ | | | | | | |
| $\Phi_6$ | | | | | | |

La combinaison $\Phi_1$ met les six sites en phase et recouvre $s$.

Dans $\Phi_2$, les sites axiaux sont de phase opposée aux quatre sites équatoriaux, comme dans $d_{z^2}$. Leurs poids opposés assurent l'orthogonalité avec la somme en phase.

Les phases de $\Phi_3$ sur $x$ et $y$ correspondent à $d_{x^2-y^2}$.

Les orbitales $d_{xy}$, $d_{xz}$ et $d_{yz}$ ont des nœuds sur les axes des ligands.

Les combinaisons $\Phi_4$ à $\Phi_6$ sont impaires par rapport au métal. Leurs recouvrements avec les orbitales métalliques $s$ et $d$, paires, s'annulent.

Le dessin montre deux fois une combinaison impaire suivant $z$ ($\Phi_5$ et $\Phi_6$). Une base complète utilise une combinaison impaire suivant chacun des trois axes. Cette coquille de la figure ne change aucune case du tableau.

> [!METHODE]
> En cas de doute sur un dessin d'orbitales, remplacer chaque lobe par son signe au site du ligand. C'est la somme des contributions signées au recouvrement, non le nombre de lobes coloriés, qui compte.

### Q19
> [!INDICATION]
> Compter les orbitales avant de compter les électrons. Une interaction entre deux orbitales donne un niveau liant et un antiliant ; une orbitale sans partenaire reste au niveau du fragment.

#### Solution

On part de six orbitales de ligands et de six orbitales métalliques (cinq $3d$, une $4s$). Les trois « oui » de Q18 engendrent trois paires liante/antiliante. Les trois combinaisons impaires des ligands et les trois $d$ dirigées entre les axes restent non liantes dans cette base. On a bien douze OM.

```text
 Énergie croissante                        Électrons
 ↑   ──             σ* à dominante 4s      vide
 │   ──  ──         σ* à dominante 3d      vides
 │   ──  ──  ──     t2g, −13 eV            ↑   ↑   ↑
 │   ──  ──  ──     ligands, −15 eV        ↑↓  ↑↓  ↑↓
 │   ──  ──         σ liantes              ↑↓  ↑↓
 │   ──             σ liante               ↑↓
```

Les six molécules d'eau apportent chacune deux électrons, l'ion en apporte trois : il faut placer quinze électrons. Le dernier étage occupé est donc $t_{2g}^3$, avec trois spins parallèles selon la règle de Hund. Les ligands sont **donneurs** parce que les doublets étaient occupés du côté de l'eau avant interaction, et donneurs **$\sigma$** parce que le recouvrement retenu s'effectue dans l'axe M–O. On n'a pas introduit d'orbitales $4p$ du métal, conformément à la base de la figure 7.

### Q20
> [!INDICATION]
> Distinguer ce que Lewis dénombre de ce qu'une représentation d'OM peut dire de l'orientation d'un doublet.

#### Solution

Le dessin H–O–H avec deux doublets sur O est correct pour le nombre d'électrons de valence. Il suggère cependant deux doublets localisés que rien ne différencie. Les OM ne sont pas deux copies équivalentes : l'OM vers $-16$ eV est dans le plan moléculaire, dirigée notamment suivant la bissectrice et susceptible de mélange avec les orbitales des liaisons O–H. L'autre, vers $-15$ eV, est essentiellement de type $p$ perpendiculaire au plan de l'eau. **Orientations, symétries et énergies sont distinctes.** C'est cette différence, et non une erreur de comptage de Lewis, qui devient importante pour la coordination.

### Q21
> [!INDICATION]
> Choisir le plan de l'eau avant de nommer les orbitales $d$. Pour un doublet perpendiculaire à l'axe M–O, chercher sur le métal deux lobes dont les signes changent de la même façon.

#### Solution

Plaçons l'eau dans le plan $xz$, avec sa bissectrice suivant M–O. Le doublet dans ce plan ($-16$ eV) est dirigé vers le métal. Il recouvre axialement $4s$ et $3d_{z^2}$, ce qui donne le couplage $\sigma$. Les phases des lobes qui se font face peuvent être choisies de même signe.

Le doublet perpendiculaire au plan de l'eau ($-15$ eV) est de type $p_y$ et se recouvre latéralement avec $3d_{yz}$.

```text
  Couplage σ, dans xz
          4s ou 3d_z² (V)          doublet axial de l'eau
  ───────── V ── (+)  · · · · · ·  (+) ── O ────→ +z

  Couplage π, projection dans yz
           d_yz (V)                p_y (O)
       (−)     (+)  · · · · · ·      (+)
  ───────── V ────────────────────── O ────→ +z
       (+)     (−)  · · · · · ·      (−)
```

Le bloc $\sigma$ se construit comme en Q19 avec l'orbitale axiale réelle de l'eau. Dans le bloc latéral, le diagramme d'interaction pour cette seule eau est le suivant. Les trois colonnes donnent les orbitales initiales et les deux nouvelles OM.

```text
 Énergie ↑     V                  OM résultantes             H₂O
 > −13 eV                         ──  π* (dominante V)
   −13 eV      ──  d_yz
   −15 eV                                                     ──  p_y
 < −15 eV                         ──  π  (dominante eau)
```

Le doublet de l'eau occupe l'OM $\pi$ liante. Dans le bloc métallique, $d_{yz}$ est relevée en $\pi^*$, tandis que $d_{xy}$ et $d_{xz}$ restent inchangées par ce seul couplage latéral.

Si l'on place l'eau dans $yz$, les rôles de $d_{xz}$ et $d_{yz}$ s'échangent.

### Q22
> [!INDICATION]
> Pendant la décharge, quel ion du compartiment négatif disparaît ? Suivre les bandes qui lui sont associées, puis classer les photons par énergie avant de proposer les transitions.

#### Solution

La figure 9 montre deux maxima de V(II), vers **570 nm** et **850 nm**. Avec $E_{\text{photon}}=hc/\lambda$, ils correspondent respectivement à environ $3{,}5\times10^{-19}$ J et $2{,}3\times10^{-19}$ J.

Dans le modèle de Q21, on peut proposer deux transitions $d$–$d$ vers le groupe supérieur $e_g^*$, supposé au-dessus de $\pi^*$.

La bande à **570 nm**, plus énergétique, correspond à une transition depuis $d_{xy}$ ou $d_{xz}$, restées non liantes. Celle à **850 nm** part du niveau $\pi^*$, à dominante $d_{yz}$, relevé par le couplage avec l'eau. L'écart à franchir est alors plus petit.

V(III) est $d^2$ et V(II) est $d^3$. Le diagramme permet de comparer leurs peuplements et de proposer des transitions. Les seules occupations d'un diagramme à niveaux fixés ne permettent pas de prévoir les déplacements des bandes de V(III), vers 400 et 610 nm. Les deux ions peuvent avoir des écarts énergétiques différents, et le schéma d'une seule liaison V–eau reste qualitatif.

### Q23
> [!INDICATION]
> Aux deux extrêmes de charge, la loi de Beer-Lambert ne comporte qu'un terme de soluté au pôle négatif. Identifier ce soluté dans chaque cas.

#### Solution

Le pôle négatif stocke les électrons sous forme de V(II). Initialement totalement déchargé, il contient donc V(III) seul à la concentration $C_0$. Entièrement chargé, il contient V(II) seul à cette même concentration. Pour une cuve de longueur $\ell$ et des mesures corrigées du blanc :

$$\boxed{A_0=\varepsilon_3(\lambda)\ell C_0}$$

$$\boxed{A_1=\varepsilon_2(\lambda)\ell C_0}$$

Les indices de $A$ repèrent le **SOC**, tandis que ceux de $\varepsilon$ repèrent le **degré d'oxydation**. Les deux mesures doivent être faites à la même longueur d'onde et dans les mêmes conditions de dilution.

### Q24
> [!INDICATION]
> Exprimer les deux concentrations à l'aide d'une seule fraction, puis reconnaître dans l'absorbance du mélange les deux mesures de calibration.

#### Solution

En posant $s=[\mathrm{V^{2+}}]/C_0$, on a $[\mathrm{V^{3+}}]=(1-s)C_0$. Les contributions s'ajoutent :

$$A=\ell C_0\big(\varepsilon_2s+\varepsilon_3(1-s)\big).$$

Les deux coefficients multipliés par $\ell C_0$ sont connus par Q23. Il reste la relation affine $A=A_0+(A_1-A_0)s$. Pour la charge équilibrée du problème :

$$\boxed{\mathrm{SOC}=s=\frac{A-A_0}{A_1-A_0}}.$$

Cette expression reste valable si l'absorbance **diminue** en charge. Si $\varepsilon_2=\varepsilon_3$, le mélange a toujours la même absorbance : un tel point est inutilisable pour un dosage de l'état de charge. Enfin, si des réactions parasites désynchronisent les deux réservoirs, une seule cuve au pôle négatif donne $s_-$ mais ne suffit plus à assurer que $s_-=\min(s_-,s_+)$.

## Partie II — Synthèse de la (+)-artémisinine

Deux numérotations coexistent dans cette partie : celle des structures chimiques et celle des atomes dans les calculs d'orbitales. Pour suivre un mécanisme, on précisera laquelle on emploie.

### Q25
> [!INDICATION]
> Inspecter aussi les jonctions de cycles et les carbones liés à deux oxygènes. Un carbone sans hydrogène peut être stéréogène.

#### Solution

Il faut trouver les carbones tétraédriques pour lesquels les quatre chemins de substitution sont distincts. On écarte le carbone carbonylé, trigonal, les méthyles et les méthylènes. Le carbone acétalique portant un méthyle a deux chemins oxygénés distincts ; il compte bien. Les carbones de jonction doivent eux aussi être comparés par leurs chemins dans les cycles.

Sur le squelette de la (+)-artémisinine naturelle, on retient **C3, C5a, C6, C8a, C9, C12 et C12a**, soit **sept centres stéréogènes**. La présence d'un pont ne crée pas un centre supplémentaire sur chaque oxygène du pont.

### Q26
> [!INDICATION]
> En C6, départager trois carbones. En C12, la première comparaison délicate oppose deux oxygènes ; pousser la comparaison jusqu'au carbone de la lactone.

#### Solution

**C6.** H est dernier. Le carbone C5a présente, en excluant la liaison de retour à C6, deux C et un H ; C7 présente un C et deux H ; le méthyle présente trois H. Les priorités sont donc $1=\mathrm{C5a}$, $2=\mathrm{C7}$, $3=\mathrm{Me}$, $4=\mathrm H$. Sur la figure 10, le méthyle est en liaison hachurée et l'hydrogène implicite pointe vers l'observateur. Le parcours $1\to2\to3$ est antihoraire sur la feuille. On inverse cette lecture car H est devant, d'où **$6R$**.

**C12.** Les voisins directs sont deux O, C12a et H. Chacun des deux O mène à un carbone. Par l'oxygène de lactone, on atteint un carbone portant une double liaison à O : la liste à comparer est $(\mathrm O,\mathrm O,\mathrm C)$. Par l'oxygène du pont éther, C3 présente $(\mathrm O,\mathrm C,\mathrm C)$. L'ordre final est O de lactone, O de pont, C12a, H. Sur la figure 10, H est en coin plein et le parcours $1\to2\to3$ est horaire sur la feuille. Comme H pointe vers l'observateur, on inverse la lecture et on obtient **$12S$**.

> [!PIEGE]
> Ce n'est pas le mot « lactone » qui donne la priorité. C'est la duplication conventionnelle de l'oxygène d'une double liaison dans la comparaison CIP. Le signe (+) ne sert pas dans cette question.

### Q27
> [!INDICATION]
> Chercher une mesure sur la lumière transmise par une solution, indépendante de la convention de numérotation des substituants.

#### Solution

Une substance **dextrogyre** fait tourner le plan de polarisation dans le sens horaire pour un observateur qui regarde vers la source. Cette rotation positive est notée (+). La polarimétrie utilise une source monochromatique, un polariseur, une cuve puis un analyseur tournant. Un réglage avec le solvant sert de zéro. Après introduction de la solution, on tourne l'analyseur pour retrouver le même critère optique ; la différence d'angle signée est $\alpha$.

Pour une solution de concentration massique $c_m$, la loi de Biot s'écrit $\alpha=[\alpha]^T_\lambda\ell c_m$. La longueur de cuve, les unités de concentration, le solvant, la température et la longueur d'onde doivent être précisés pour comparer des pouvoirs rotatoires spécifiques. Deux énantiomères purs ont des rotations opposées dans les mêmes conditions ; **il n'existe pas de règle « $R$ donc (+) »**.

### Q28
> [!INDICATION]
> Calculer l'indice d'insaturation. Pointer ensuite les hydrogènes que le spectre place sur la double liaison et chercher s'il reste un proton aldéhydique.

#### Solution

L'indice d'insaturation vaut $(2\times6+2-8)/2=3$. Le motif carbonylé $\alpha,\beta$-insaturé impose déjà un carbonyle et un alcène. Les signaux à 6,01 et 7,00 ppm intègrent chacun pour un proton : les deux carbones de cet alcène portent donc chacun un H. Il n'y a pas de proton aldéhydique, et les six autres H sont répartis en trois groupes de deux.

Il reste, en plus de $\mathrm{C(=O)-CH=CH}$, trois méthylènes. Leur raccordement pour former un cycle explique la troisième insaturation sans ajouter de proton vinylique. **2 est la cyclohex-2-én-1-one** : le dernier $\mathrm{CH_2}$ de la séquence $\mathrm{C(=O)-CH=CH-CH_2-CH_2-CH_2}$ est lié au carbone carbonylé.

### Q29
> [!INDICATION]
> Pour distinguer les méthylènes voisins d'un groupe insaturé, ne se fier pas seulement au déplacement. L'un d'eux n'a de voisins porteurs d'hydrogène que d'un côté.

#### Solution

Numérotons C1 le carbonyle. C2 porte le proton vinylique en $\alpha$ : il est voisin de H–C3, mais pas d'un proton sur C1. On lui attribue le **doublet 4 à 6,01 ppm**. H–C3 retrouve ce même couplage de $10{,}1$ Hz, signature d'un couple de protons qui se dédoublent réciproquement. H–C3 est aussi voisin des deux H de C4, dont les couplages sont ici semblables, $4{,}2$ Hz. Le **signal 5 à 7,00 ppm est un doublet de triplets** : deux groupes espacés par le grand couplage, chacun scindé en trois par le petit.

Pour les méthylènes :

- **C6 : signal 3**, 2,43 ppm, triplet. C1 ne porte pas d'H et les deux H de C5 fournissent le couplage de $7{,}2$ Hz.
- **C4 : signal 2**, 2,32–2,38 ppm ; c'est le méthylène allylique voisin à la fois d'un CH vinylique et de C5.
- **C5 : signal 1**, 2,00–2,04 ppm ; ce méthylène n'est directement voisin ni de C=C ni de C=O.

> [!METHODE]
> Rechercher une même valeur de $J$ dans deux signaux constitue souvent un argument plus discriminant que comparer deux déplacements chimiques voisins.

### Q30
> [!INDICATION]
> Dans une réaction avec un organométallique nucléophile, choisir l'orbitale pertinente de l'énone. Après la première addition, ne pas faire d'hydrolyse qui n'est pas indiquée.

#### Solution

Le méthyle transféré a un caractère nucléophile. C'est donc la **BV** de 2 qui reçoit de la densité électronique. Dans le tableau 1, O est l'atome 1, le carbone carbonylé l'atome 2, le carbone $\alpha$ l'atome 3 et le carbone $\beta$ l'atome 4. Le site carboné de plus grand coefficient en module est le site 4 ($0{,}66$), devant le site 2 ($0{,}56$). En accord avec la présence de cuivre, on retient l'attaque **1,4**, non l'attaque 1,2 sur le carbonyle.

1. Former la liaison entre Me et le carbone $\beta$. Déplacer les électrons de $\mathrm{C_\alpha=C_\beta}$ vers la liaison entre le carbone carbonylé et $\mathrm{C_\alpha}$, et les électrons de $\mathrm{C=O}$ vers O. L'intermédiaire est **l'énolate métallique de la 3-méthylcyclohexanone**.
2. Utiliser l'autre écriture mésomère de l'énolate, carbonyle reformé et doublet sur $\mathrm{C_\alpha}$. Ce carbone attaque le $\mathrm{CH_2Br}$ du $(E)$-1-bromobut-2-ène. La liaison C–Br se rompt vers Br. **3** est une 3-méthylcyclohexanone substituée en C2 par la chaîne $(E)$-$\mathrm{CH_2-CH=CH-CH_3}$.

L'énolate n'est pas un alcoolate qui attendrait nécessairement un proton : son piégeage crée ici la seconde liaison C–C.

### Q31
> [!INDICATION]
> Séparer le rôle du métal dans le transfert de méthyle du rôle d'un environnement chiral dans le choix d'une face d'attaque.

#### Solution

Une transmétallation depuis le zinc vers une espèce cuivrée peut former un donneur de méthyle adapté à l'addition conjuguée. Le précurseur de cuivre est catalytique : il n'est pas un substituant conservé dans 3. La nature précise de toutes les espèces cuivrées en solution n'est pas établie par le seul schéma.

Dans l'énone initialement achirale, les faces d'attaque en $\beta$ sont énantiotopiques. En présence du complexe portant $L^*$, les assemblages réactifs correspondant aux deux attaques sont diastéréoisomères : leurs barrières d'activation peuvent différer. La réaction forme donc préférentiellement un énantiomère de l'intermédiaire méthylé. Au moment de l'alkylation, le méthyle déjà installé peut masquer une face de l'énolate et favoriser l'introduction de la chaîne sur l'autre face. **Énantiosélection du premier transfert et diastéréosélection du second rendent compte de la stéréochimie de 3.**

### Q32
> [!INDICATION]
> Le document fournit déjà l'alcényllithium. Identifier le carbone électrophile du DMF et suivre son hydrogène jusqu'au produit.

#### Solution

Écrivons $R_v$ pour le groupe alcényle. Le carbone vinylique lié au lithium se comporte comme un nucléophile carboné ; il attaque le carbone de $\mathrm{H-C(=O)-NMe_2}$. La liaison $\pi$ passe sur O. À ce stade, le produit est **tétraédrique**, $\mathrm{R_v-CH(OLi)-NMe_2}$ : la liaison entre $R_v$ et le futur carbone aldéhydique est déjà formée.

Lors de l'hydrolyse acide, on protonne l'alcoolate et, par échange de proton avec le milieu, on rend l'amine partante. Le doublet de O reforme le carbonyle et la liaison C–N se rompt. Après les transferts de protons, on obtient **$\mathrm{R_v-CHO}$, l'aldéhyde 4**, et de la diméthylamine sous forme protonée en milieu acide. Le H du formyle était celui du DMF ; il n'est pas introduit par une réduction.

### Q33
> [!INDICATION]
> Comparer l'attaque d'un électrophile carboné au sort d'une base organolithiée mise en présence d'une liaison O–H.

#### Solution

L'organolithien est une base très forte. Dans un alcool, par exemple, $n$-BuLi réagirait immédiatement en donnant du butane et l'alcoolate de lithium au lieu de permettre la formation de l'alcényllithium. Si cet intermédiaire était déjà présent, sa protonation donnerait simplement **l'alcène portant H à la place de Li**, et le DMF ne pourrait plus le formyler.

L'exigence d'un milieu sec et aprotique concerne donc la formation de l'organolithien et son attaque sur le DMF. Le $\mathrm{H_3O^+}$ indiqué ensuite n'est pas une contradiction : **il est ajouté après la consommation du nucléophile**, pour convertir l'adduit en aldéhyde.

### Q34
> [!INDICATION]
> Dans le chlorure d'acyle, le OH de l'acide a été remplacé par Cl. Répartir les autres atomes du chlorure de thionyle dans les sous-produits.

#### Solution

Le groupe éthyle de l'acide propanoïque ne change pas. Le produit activé 8 est $\mathrm{CH_3CH_2COCl}$, **chlorure de propanoyle**. Le bilan fait apparaître deux sous-produits gazeux :

$$\mathrm{CH_3CH_2COOH+SOCl_2\longrightarrow CH_3CH_2COCl+SO_2+HCl}.$$

Un chlore est donc incorporé à 8 et l'autre se retrouve dans HCl. Ce numéro 8 est local à la préparation de 5 ; la figure 11 le réutilise pour une autre molécule.

### Q35
> [!INDICATION]
> Écrire l'intermédiaire qui possède à la fois le groupe entrant et le groupe partant sur le carbone de l'acyle.

#### Solution

Le doublet de O du méthanol attaque le carbonyle électrophile de $\mathrm{CH_3CH_2COCl}$ ; le doublet $\pi$ arrive sur l'oxygène carbonylé. L'intermédiaire $\mathrm{CH_3CH_2C(Cl)(O^-)(O^+HMe)}$ présente donc un centre tétraédrique. Le doublet de $\mathrm{O^-}$ redescend, reforme le carbonyle et expulse $\mathrm{Cl^-}$. La déprotonation du groupe méthoxy protoné fournit **le propanoate de méthyle 9, $\mathrm{CH_3CH_2C(=O)OMe}$**.

La triéthylamine $\mathrm{N(CH_2CH_3)_3}$ déprotone l'ester oxonium et donne le cation triéthylammonium, en présence du chlorure déjà libéré. L'ordre détaillé de la déprotonation et du départ de chlorure peut être représenté autrement sans changer cette substitution nucléophile d'acyle. Le méthanol anhydre évite l'hydrolyse concurrente du chlorure d'acyle.

### Q36
> [!INDICATION]
> Après action du LDA, écrire les deux formes mésomères du nucléophile. Repérer sur quel atome il doit se lier au silicium pour garder une double liaison C=C dans 5.

#### Solution

Le proton en $\alpha$ du carbonyle de l'ester est celui que peut enlever la base forte encombrée $\mathrm{[N(iPr)_2]^-}$ du LDA. On forme de la diisopropylamine et un énolate de lithium représentable par

$$\mathrm{CH_3CH^--C(=O)OMe\ \longleftrightarrow\ CH_3CH=C(O^-)OMe}.$$

Il s'agit d'une seule espèce délocalisée. Dans la voie donnant 5, c'est l'oxygène qui attaque le silicium électrophile de $\mathrm{ClSi(iPr)_3}$. La rupture de Si–Cl fournit le chlorure, et on obtient **$\mathrm{CH_3CH=C(OMe)(O-Si(iPr)_3)}$**. On obtient également du chlorure de lithium. Les deux substituants de chaque carbone de C=C sont différents. Les deux configurations possibles de 5 sont représentées en Q37. Le groupe OMe est conservé et participera à la structure de l'orthoester.

### Q37
> [!INDICATION]
> Traiter séparément l'encombrement et la nomenclature. Pour comparer deux substituants commençant par O, passer aux voisins de ces oxygènes.

#### Solution

On place le méthyle au-dessus de C=C. Les deux dispositions de 5 sont représentées côte à côte.

$$
\begin{array}{ccccc}
\mathrm{CH_3} &&&& \mathrm{OMe}\\
&\backslash&&/&\\
&&\mathrm{C=C}&&\\
&/&&\backslash&\\
\mathrm{H}&&&&\mathrm{O-Si(iPr)_3}\\
&&E&&
\end{array}\qquad
\begin{array}{ccccc}
\mathrm{CH_3} &&&& \mathrm{O-Si(iPr)_3}\\
&\backslash&&/&\\
&&\mathrm{C=C}&&\\
&/&&\backslash&\\
\mathrm{H}&&&&\mathrm{OMe}\\
&&Z&&
\end{array}
$$

Sur le carbone portant H, le substituant prioritaire est le méthyle. Sur l'autre carbone, il y a égalité entre les deux O directement liés. Au rang suivant, le silicium du groupe silyloxy est prioritaire sur le carbone du méthoxy. Les groupes de référence sont donc bien méthyle et OTIPS.

La disposition qui réduit la gêne entre le gros groupe silyloxy et le méthyle les met **opposés**. Les deux groupes prioritaires étant alors de part et d'autre de C=C, le descripteur est **$E$**. Dans le mélange 3/1 décrit comme enrichi en isomère le plus stable, c'est donc cet isomère qui représente environ trois quarts du produit.

### Q38
> [!INDICATION]
> Chercher un isomère de constitution plutôt qu'une troisième disposition autour de C=C. Revenir à la forme mésomère non utilisée en Q36.

#### Solution

Dans l'écriture carbanionique, le carbone en $\alpha$ porte le doublet disponible. S'il attaque Si en expulsant le chlorure, il se forme une liaison C–Si et le carbonyle de l'ester est conservé. L'autre produit envisageable est donc **$\mathrm{CH_3-CH(Si(iPr)_3)-C(=O)OMe}$**, un propanoate de méthyle substitué en position 2. C'est la concurrence entre **O-silylation et C-silylation** d'un énolate ambident, et non la concurrence $E/Z$ de la question précédente.

### Q39
> [!INDICATION]
> Isoler le système conjugué à quatre atomes de 4. Pour chaque choix de la molécule donneuse, comparer les coefficients des *extrémités* qui peuvent former les deux liaisons.

#### Solution

Dans l'énal 4, les deux liaisons conjuguées sont $\mathrm{O1=C2-C3=C4}$ : ce motif peut jouer le rôle d'hétérodiène à quatre électrons $\pi$. Le motif de 5 est l'alcène $1'=2'$, avec les deux substituants oxygénés en $2'$. Une cycloaddition thermique $[4+2]$ peut être analysée selon deux interactions frontalières.

- **Diène donneur, HO(4) avec BV(5).** Aux extrémités de 4, on lit $+0{,}46$ sur O1 et $-0{,}56$ sur C4.
  Sur 5, on lit $-0{,}61$ sur C$1'$ et $+0{,}75$ sur C$2'$.
  Les plus fortes amplitudes sont en C4 et C$2'$.
- **Alcène donneur, HO(5) avec BV(4).** La HO de 5 a des coefficients $+0{,}77$ sur C$1'$ et $+0{,}49$ sur C$2'$.
  La BV de 4 a des coefficients $-0{,}41$ sur O1 et $-0{,}63$ sur C4.
  Les plus fortes amplitudes sont en C$1'$ et C4.

Pour chacun de ces appariements, les deux produits de coefficients aux contacts terminaux ont même signe : par le choix de la phase globale, les deux recouvrements peuvent être liants simultanément. Ce sont deux analyses possibles de la même famille de cycloadditions, pas la preuve que deux réactions sont effectivement observées.

### Q40
> [!INDICATION]
> Identifier dans 6 un carbone reconnaissable au nombre de ses voisins oxygène. Cette seule observation fixe l'orientation des deux fragments.

#### Solution

Avec HO(4)/BV(5), apparier les grands coefficients conduirait à former **C4–C$2'$** ; l'autre fermeture serait **O1–C$1'$**. C$2'$ ne recevrait donc pas de troisième oxygène. Avec HO(5)/BV(4), les liaisons prévues sont **C$1'$–C4** et **C$2'$–O1**. C'est maintenant le carbone qui portait OMe et OTIPS qui se lie à l'oxygène du diène.

Or un orthoester possède un carbone lié par trois liaisons simples à des oxygènes. **La seconde régiochimie est celle de 6.** Si l'on s'en tenait à un mécanisme concerté, on proposerait ainsi une hétéro-Diels–Alder à demande électronique inverse : 5 apporte la HO, 4 la BV.

> [!PIEGE]
> Un tableau de coefficients renseigne sur les sites d'interaction. Il ne fournit pas à lui seul les écarts d'énergie HO–BV, encore moins une preuve expérimentale de concertation.

### Q41
> [!INDICATION]
> Conserver les deux liaisons identifiées grâce à l'orthoester, mais les former l'une après l'autre. Stabiliser les charges apparues après la seule formation de la liaison C–C.

#### Solution

L'aluminium de $\mathrm{Et_2AlCl}$ reçoit un doublet de l'oxygène carbonylé de 4. La coordination polarise le système conjugué et active le site $\beta$, C4, vis-à-vis de l'alcène riche en électrons.

**Première liaison.** Les électrons de C$1'$=C$2'$ forment la liaison C$1'$–C4. Déplacer en même temps la liaison C3=C4 vers C2–C3 et la liaison O1=C2 vers O1. Du côté de 4, on obtient un énolate stabilisé par l'aluminium. Du côté de 5, C$2'$ devient cationique ; les deux groupes oxygénés stabilisent ce centre de type oxocarbénium.

**Seconde liaison.** Le doublet de O1 ferme le cycle sur C$2'$. Le chemin fermé est O1–C2–C3–C4–C$1'$–C$2'$ ; C2=C3 subsiste. Après décomplexation, on retrouve l'acide de Lewis et **le carbone d'orthoester lié à O1, OMe et OTIPS**.

Entre les deux événements, des rotations et des choix de face sont possibles. La géométrie de départ de 5 n'impose donc pas une relation stéréochimique unique comme dans une cycloaddition concertée stéréospécifique. Le mécanisme rend compte à la fois de l'activation indispensable et des observations stéréochimiques, sans supposer qu'il soit le seul chemin imaginable.

### Q42
> [!INDICATION]
> La demi-équation qui régénère le catalyseur doit oxyder Pd(0) de deux unités. Chercher une réduction de l'oxydant terminal qui accepte exactement deux électrons.

#### Solution

Au cours de l'étape II, le nucléophile A apporte le groupe hydroxyle et perd B : **A est l'eau et B le proton**. Pour vérifier C, combinons formellement les demi-équations de régénération :

$$\mathrm{Pd(0)\longrightarrow Pd(II)+2e^-},$$

$$\tfrac12\,\mathrm{O_2}+2\,\mathrm{H^+}+2e^-\longrightarrow\mathrm{H_2O}.$$

Le schéma porte justement $\tfrac12 C+2B$ à l'entrée et $A$ à la sortie de VI. Il en résulte **$C=\mathrm{O_2}$**. Les ligands du palladium ne sont pas explicités dans ce bilan de degrés d'oxydation.

### Q43
> [!INDICATION]
> Repérer successivement la liaison métal–alcène, la liaison Pd–H, puis le changement de degré d'oxydation du métal. Une insertion et son opération inverse n'ont pas le même nom.

#### Solution

| Étape | Lecture du schéma | Nom ou description |
|---|---|---|
| I | L'alcène libre devient ligand de Pd(II) | Coordination $\pi$ de l'alcène |
| III | Un H du carbone en $\beta$ du métal passe sur Pd et C=C se reforme | $\beta$-élimination d'hydrure |
| IV | La liaison Pd–H est consommée sur la double liaison de l'énol | Insertion migratoire, ou hydropalladation de l'énol, dans l'autre orientation |
| V | Le fragment organique est libéré comme carbonyle, un proton est libéré, Pd(II) devient Pd(0) | Élimination réductrice |
| VI | Le catalyseur repasse de Pd(0) à Pd(II) | Réoxydation par le dioxygène en milieu acide |

L'addition d'eau de l'étape II, bien que son nom ne soit pas demandé, explique d'où vient le motif hydroxyalkyle indispensable à l'étape III. La formation du carbonyle et l'oxydation **ultérieure** de Pd(0) sont deux événements distincts.

### Q44
> [!INDICATION]
> Sommer le tour de cycle : toutes les espèces métalliques réapparaissent. Faire aussi le bilan des protons et de l'eau.

#### Solution

Pour convertir un alcène en composé carbonylé à même nombre d'hydrogènes, on peut écrire formellement l'oxydation organique comme une addition d'eau avec perte de deux protons et de deux électrons. La réduction d'une demi-molécule de dioxygène consomme précisément ces deux protons et ces deux électrons, avec reformation d'eau. D'où, pour les molécules du schéma 1 :

$$\boxed{\mathbf{6}+\tfrac12\,\mathrm{O_2}\longrightarrow\mathbf{7}}.$$

Pour l'alcène terminal du cycle modèle (schéma 2), le bilan est

$$\mathrm{R^3-CH=CH_2}+\tfrac12\,\mathrm{O_2}\longrightarrow\mathrm{R^3-C(=O)-CH_3}.$$

Dans **6**, l'alcène est interne. Si $R$ désigne le reste du squelette de 6, l'oxydation du schéma 1 transforme la chaîne $\mathrm{R-CH_2-CH=CH-CH_3}$ en $\mathrm{R-CH_2-CH_2-C(=O)-CH_3}$ dans **7**.

L'eau apporte l'oxygène de la cétone à l'étape II. Le dioxygène régénère Pd(II) à l'étape VI.

### Q45
> [!INDICATION]
> Sur les deux anciens carbones vinyliques, repérer celui qui devient carbonylé dans 7. Reprendre le cycle de Wacker avec l'orientation opposée de l'addition d'eau.

#### Solution

Dans l'autre orientation de l'addition de l'eau, le groupe OH se fixe sur le carbone vinylique le plus proche du squelette cyclique. C'est ce carbone qui devient carbonylé. Avec $R$ défini à la Q44, le produit minoritaire est donc la **cétone de position** qui porte la chaîne

$$\boxed{\mathrm{R-CH_2-C(=O)-CH_2-CH_3}}.$$

Le reste du squelette orthoester est conservé.

### Q46
> [!INDICATION]
> Reporter sur l'intermédiaire monocyclique les numéros des futurs carbones de la cétone, de l'aldéhyde et de l'acide. Repérer surtout la liaison du produit qui existe déjà dans le réactif.

> [!INDICATION]
> Une addition sur un carbonyle protoné crée un nouvel OH. Examiner si ce OH peut servir de nucléophile pour la fermeture suivante.

#### Solution

Le 8 de la figure 11 porte un hydroperoxyde, une cétone qui donnera C3, un aldéhyde qui donnera C12 et un carboxyle qui donnera le carbonyle de lactone C10. Il s'agit de proposer une cascade **à partir de cet intermédiaire** ; il n'est plus nécessaire d'oxygéner une double liaison.

1. **Fixer le peroxyde sur C3.** Protonner l'oxygène de la cétone. Le doublet de l'oxygène terminal du groupe $\mathrm{-O-OH}$ attaque le carbone C3, et la liaison $\pi$ de la cétone se déplace sur son oxygène. Après déprotonation, le cycle contient C12a–O–O–C3. L'ancien oxygène de la cétone est un OH : on vient de former un peroxyhémicétal.
2. **Créer le pont éther entre C3 et C12.** Activer le carbonyle aldéhydique par protonation. Le OH de C3 attaque C12, le doublet $\pi$ passe sur l'oxygène de l'aldéhyde, puis on déprotonne l'oxygène pontant. On a maintenant C3–O–C12 et un OH hémiacétalique en C12, qui conserve son hydrogène carboné.
3. **Fermer la lactone.** Une voie possible consiste à protonner le OH hémiacétalique et à faire partir de l'eau. L'oxygène déjà lié à C12 stabilise l'oxocarbénium. L'oxygène hydroxyle du carboxyle voisin le piège par voie intramoléculaire ; une déprotonation donne C10(=O)–O–C12. L'acide catalyseur est régénéré.

Les choix de face lors des fermetures donnent la géométrie pontée de 1. Le contrôle le plus simple est de suivre **O–O : la liaison est présente avant la première flèche et subsiste dans le produit**. Un mécanisme qui la casserait devrait expliquer une nouvelle formation de peroxyde que cette cascade ne requiert pas.

## Bilan

- **De l'équilibre au dispositif.** Écrire les deux demi-équations dans une convention commune, calculer les potentiels de Nernst, puis distinguer f.é.m., tension en charge sous courant et capacité en coulombs. L'effet d'une augmentation de concentration dépend de la grandeur qu'on cherche à améliorer.
- **Du courant au dosage.** Faraday donne l'évolution des concentrations ; Nernst en fait une loi de tension logarithmique et Beer-Lambert une loi d'absorbance affine. Vérifier les deux états extrêmes est un moyen rapide de repérer un rapport inversé.
- **Des orbitales au mécanisme.** Pour le complexe, tester les signes des recouvrements avant de remplir les OM. Pour les molécules organiques, identifier donneur et accepteur avant de comparer leurs coefficients. Une régiochimie correcte n'établit pas qu'un mécanisme soit concerté.
- **Des mécanismes au produit.** Dans la séquence organique, trois schémas méritent d'être refaits de mémoire : le piégeage d'un énolate par un électrophile carboné, la formation successive des deux liaisons de l'orthoester, puis la cascade finale en conservant la liaison O–O. Chacun se vérifie par un bilan d'atomes, de liaisons et de charges.
