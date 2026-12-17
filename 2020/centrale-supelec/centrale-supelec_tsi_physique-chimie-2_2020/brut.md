# Centrale-Supélec TSI — Physique-chimie 2 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve dure 4 heures, calculatrice autorisée. Elle comporte 50 questions sur la conservation des aliments : réfrigération par absorption, par compression de vapeur et par effet magnétocalorique, puis dosage d’un antioxydant et étude de la solubilité d’un conservateur. Les échanges énergétiques sont comptés positivement lorsqu’ils sont **reçus par le fluide**. Les applications numériques qui nécessitent un tracé absent de l’extraction sont données sous la forme exploitable sur le graphique original.

## Partie I — Machine frigorifique à absorption

### Q1
#### Solution

**Évaporation.** Si l’air n’est pas saturé en vapeur d’eau, l’eau des surfaces humides peut s’évaporer. La vaporisation prélève de l’énergie à l’eau restante et à son environnement, qui se refroidissent. Le renouvellement de l’air entretient le phénomène.

**Détente.** Une masse d’air qui se détend en fournissant du travail, sans recevoir de chaleur, peut se refroidir. Pour un gaz parfait en détente adiabatique réversible, de rapport des capacités thermiques $\gamma>1$ :

$$\frac{T_{\mathrm{aval}}}{T_{\mathrm{amont}}}=\left(\frac{P_{\mathrm{aval}}}{P_{\mathrm{amont}}}\right)^{(\gamma-1)/\gamma}<1.$$

Si la crevasse agit plutôt comme un étranglement calorifugé, à variations d’énergie cinétique négligeables, la détente est **isenthalpique**. Elle ne refroidirait pas un gaz parfait ; un léger refroidissement est possible pour l’air réel aux températures ordinaires.

### Q2
#### Solution

Le fluide prélève de la chaleur à l’enceinte froide et reçoit l’énergie du chauffage. Il rejette de la chaleur dans la salle : **$Q_3>0$, $Q_1>0$ et $Q_2<0$.**

### Q3
#### Solution

Sur un cycle, l’énergie interne retrouve sa valeur initiale et le travail reçu est nul. Ainsi $Q_1+Q_2+Q_3=0$, d’où

$$\boxed{|Q_2|=Q_1+Q_3>|Q_1|}.$$

La salle reçoit à la fois l’énergie fournie par le chauffage et celle extraite de l’enceinte froide.

### Q4
#### Solution

L’effet utile est la chaleur $Q_3$ extraite de l’enceinte ; l’énergie à fournir à la machine est ici la chaleur $Q_1$, et non un travail :

$$\boxed{\mathrm{COP}=\frac{Q_3}{Q_1}}.$$

### Q5
#### Solution

L’inégalité de Clausius sur un cycle s’écrit, avec les températures en kelvins,

$$\frac{Q_1}{T_1}+\frac{Q_2}{T_2}+\frac{Q_3}{T_3}\leq 0.$$

En éliminant $Q_2$ par le premier principe :

$$Q_3\left(\frac{1}{T_3}-\frac{1}{T_2}\right)\leq Q_1\left(\frac{1}{T_2}-\frac{1}{T_1}\right).$$

Le coefficient de $Q_3$ et $Q_1$ sont positifs. Il vient $\mathrm{COP}\leq\mathrm{COP}_{\max}$ avec

$$\boxed{\mathrm{COP}_{\max}=\left(1-\frac{T_2}{T_1}\right)\frac{T_3}{T_2-T_3}}.$$

L’égalité correspond au fonctionnement réversible.

### Q6
#### Solution

$$\boxed{\lim_{T_1\to+\infty}\mathrm{COP}_{\max}=\frac{T_3}{T_2-T_3}}.$$

On retrouve le COP d’un réfrigérateur de Carnot entre $T_3$ et $T_2$. En effet, le facteur $1-T_2/T_1$ est le rendement d’un moteur de Carnot entre le chauffage et la salle : dans cette limite, il tend vers un.

### Q7
#### Solution

**La machine peut fonctionner à partir d’une source de chaleur, sans compresseur mécanique.** Elle permet notamment d’utiliser de la chaleur de récupération plutôt que d’alimenter un moteur électrique de compression.

## Partie II — Machine frigorifique à compression de vapeur

### Q8
#### Solution

```text
Source froide → chaleur, dans l’évaporateur → fluide R134a
Compresseur   → travail mécanique           → fluide R134a
Fluide R134a  → chaleur, dans le condenseur → source chaude
```

Pour le fluide, **$Q_f>0$, $W_{ic}>0$ et $Q_c<0$**. Le détendeur idéal décrit dans l’énoncé ne reçoit ni chaleur ni travail de parties mobiles.

### Q9
#### Solution

Le **condenseur**, au contact de la **source chaude**, permet au fluide à haute pression de céder de la chaleur et de passer de l’état vapeur à l’état liquide.

### Q10
#### Solution

L’**évaporateur**, au contact de la **source froide**, permet la vaporisation du fluide à basse pression. La chaleur nécessaire est prise à l’enceinte à refroidir.

### Q11
#### Solution

Le COP est le rapport entre la chaleur extraite de la source froide et le travail fourni au compresseur :

$$\boxed{\mathrm{COP}=\frac{Q_f}{W_{ic}}}.$$

Pour le cycle réversible de Carnot, $Q_c/T_c+Q_f/T_f=0$. Le premier principe donne $W_{ic}=-Q_c-Q_f$, d’où, en températures absolues,

$$\boxed{\mathrm{COP}_{\mathrm{Carnot}}=\frac{T_f}{T_c-T_f}}.$$

### Q12
#### Solution

En régime permanent, le passage d’un kilogramme laisse inchangé le contenu du volume de contrôle. Le travail des forces de pression à l’entrée et à la sortie vaut $P_e v_e-P_s v_s$, où $v$ désigne le volume massique. Le premier principe, avec les variations d’énergies cinétique et potentielle négligées, donne

$$u_s-u_e=w_i+q+P_e v_e-P_s v_s.$$

En introduisant l’enthalpie massique $h=u+Pv$, on obtient le bilan en écoulement :

$$\boxed{h_s-h_e=w_i+q}.$$

### Q13
#### Solution

Le détendeur est calorifugé, donc $q=0$, et sans parties mobiles, donc $w_i=0$. Le bilan de Q12 donne une **détente isenthalpique** :

$$\boxed{h_4=h_3}.$$

### Q14
#### Solution

À une pression inférieure à la pression critique, de gauche à droite sur une horizontale :

- **à gauche de la cloche de saturation** : liquide ;
- **sous la cloche**, entre liquide saturé et vapeur saturée : mélange liquide-vapeur, ou vapeur humide ;
- **à droite de la cloche** : vapeur sèche surchauffée.

Les branches gauche et droite correspondent respectivement au liquide saturé de titre $x=0$ et à la vapeur saturée de titre $x=1$.

### Q15
#### Solution

Le fluide monte de 1 à 2, va vers la gauche à haute pression de 2 à 3, descend de 3 à 4 et revient vers la droite à basse pression : **sens trigonométrique**. Le travail net reçu est celui du compresseur, positif. Sur le cycle,

$$\boxed{q_{\mathrm{cycle}}=-w_{ic}<0}.$$

**Oui pour ce cycle, mais pas en vertu d’une règle générale d’orientation du diagramme des frigoristes.** Son aire ne représente pas le travail de pression comme dans le diagramme de Clapeyron. C’est le bilan de travail qui fixe ici le signe de la chaleur nette.

### Q16
#### Solution

Pour un corps pur en équilibre liquide-vapeur, la température fixe la pression de saturation $P_{\mathrm{sat}}(T)$. **Sous la cloche, les isothermes sont donc des segments horizontaux** ; l’enthalpie varie avec le titre.

### Q17
#### Solution

Dans l’approximation du gaz parfait, l’enthalpie ne dépend que de la température : **une isotherme est une verticale** $h=\mathrm{constante}$. Les isothermes de la vapeur réelle peuvent s’incurver, notamment près de la saturation.

### Q18
#### Solution

**2** : en haut à droite, sortie du compresseur. **3** : en haut à gauche, sortie du condenseur. **4** : à la verticale de 3, en bas à gauche, sortie du détendeur. **1**, déjà indiqué, est en bas à droite, à la sortie de l’évaporateur.

### Q19
#### Solution

| Parcours | Organe | Transformation |
|---|---|---|
| $1\to2$ | Compresseur | Compression adiabatique réversible, donc isentropique |
| $2\to3$ | Condenseur | Refroidissement et liquéfaction isobares à haute pression |
| $3\to4$ | Détendeur | Détente isenthalpique avec chute de pression |
| $4\to1$ | Évaporateur | Apport de chaleur et vaporisation isobares à basse pression |

### Q20
#### Solution

Notons $P_b$ et $P_h$ les pressions basse et haute, $\theta_{\mathrm{sat}}(P)$ la température de saturation en degrés Celsius et $s_1$ l’entropie massique en 1. Le tableau déductible sans les graduations de la figure A est le suivant :

| Grandeur | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Pression (bar) | $P_b$ | $P_h$ | $P_h$ | $P_b$ |
| Température (°C) | $\theta_1\geq\theta_{\mathrm{sat}}(P_b)$ | $\theta_2\geq\theta_{\mathrm{sat}}(P_h)$ | $\theta_3\leq\theta_{\mathrm{sat}}(P_h)$ | $\theta_{\mathrm{sat}}(P_b)$ |
| Enthalpie massique ($\mathrm{kJ\,kg^{-1}}$) | $h_1$ | $h(P_h,s_1)$ | $h_3$ | $h_3$ |
| Fraction massique de vapeur | 1 (vapeur) | 1 (vapeur) | 0 (liquide) | $x_4$ (mélange) |

Le titre se lit sous la cloche et sur ses bords ; en domaine monophasé, on indique simplement la phase. Avec $h_\ell$ et $h_v$ les enthalpies du liquide saturé et de la vapeur saturée :

$$\boxed{x_4=\frac{h_3-h_\ell(P_b)}{h_v(P_b)-h_\ell(P_b)}}.$$

Sur l’original, on lit les pressions en ordonnée, les enthalpies en abscisse et les températures sur les isothermes. **Les valeurs numériques ne sont pas lisibles dans l’extrait.**

### Q21
#### Solution

La compression est adiabatique. Le travail massique indiqué reçu est donc

$$\boxed{w_{ic}=h_2-h_1>0}.$$

Il s’agit de l’écart des abscisses 2 et 1, en $\mathrm{kJ\,kg^{-1}}$, non chiffrable sans la figure A graduée.

### Q22
#### Solution

L’évaporateur ne fournit pas de travail. De 4 à 1, avec $h_4=h_3$ :

$$\boxed{q_f=h_1-h_3>0}.$$

C’est la longueur en enthalpie du palier basse pression, non chiffrable dans l’extrait.

### Q23
#### Solution

La puissance frigorifique est le produit du débit massique par la chaleur extraite par kilogramme :

$$\boxed{P_f=D_m(h_1-h_3)}.$$

Pour des enthalpies exprimées en $\mathrm{kJ\,kg^{-1}}$, la valeur numérique en kW est **$0{,}2$ fois l’écart d’enthalpie** de Q22.

### Q24
#### Solution

Le débit massique se simplifie dans le rapport des puissances :

$$\boxed{\mathrm{COP}=\frac{h_1-h_3}{h_2-h_1}<\frac{T_f}{T_c-T_f}}.$$

La borne de droite est le COP de Carnot entre les deux sources. La détente par laminage est irréversible ; les échanges sous écart fini de température créent également de l’entropie. L’hypothèse d’un compresseur isentropique ne suffit pas à rendre le cycle réversible. Les valeurs numériques des enthalpies et des températures nécessaires à la comparaison ne sont pas fournies en clair.

### Q25
#### Solution

À débit et état 1 inchangés, le nouveau point 4 vérifie $h'_4=h'_3$. Pour augmenter $P_f$ de 5 %, il faut $h_1-h'_3=1{,}05(h_1-h_3)$, soit

$$\boxed{h'_3=h_3-0{,}05(h_1-h_3)}.$$

Placer **$3'$ à gauche de 3 sur l’isobare $P_h$**, à cette nouvelle abscisse. L’isotherme qui y passe donne $T'_3$. L’abaissement supplémentaire vaut $T_3-T'_3$ ; pour un départ en liquide saturé, c’est le sous-refroidissement

$$\boxed{\Delta T=T_{\mathrm{sat}}(P_h)-T'_3}.$$

L’abscisse numérique et la lecture de l’isotherme nécessitent le tracé de la figure A.

## Partie III — Réfrigération magnétique

### Q26
#### Solution

L’alignement des moments réduit le nombre de configurations magnétiques accessibles. **L’entropie magnétique diminue : $\Delta S_m<0$.**

### Q27
#### Solution

L’évolution adiabatique réversible est isentropique : $\Delta S=0$. Comme $S=S_m+S_r$,

$$\boxed{\Delta S_r=-\Delta S_m>0}.$$

L’entropie du réseau augmente avec sa température : **le matériau s’échauffe**.

### Q28
#### Solution

Lors de la désaimantation adiabatique réversible, les moments se désordonnent, donc $\Delta S_m>0$. À entropie totale constante, $\Delta S_r<0$ : **le réseau, et donc le matériau, se refroidit.**

### Q29
#### Solution

Le facteur $T/C_p$ est positif. La relation $\Delta T=-(T/C_p)\Delta\widetilde S_m$ donne bien **$\Delta T<0$ en désaimantation**, puisque l’entropie magnétique augmente.

### Q30
#### Solution

À température initiale fixée, on recherche la plus grande amplitude de variation d’entropie magnétique. Parmi les trois champs indiqués, le champ le plus intense ordonne le plus les moments avant désaimantation : **on choisit $B=10\ \mathrm T$**, puis on retire le champ pour refroidir.

### Q31
#### Solution

Soit $\sigma_5$ l’augmentation d’entropie magnétique molaire lors du retrait du champ de 5 T à 294 K. L’application des données fournit

$$\boxed{\frac{\Delta T}{\mathrm K}=-8{,}14\,\frac{\sigma_5}{\mathrm{J\,mol^{-1}\,K^{-1}}}}.$$

Le facteur numérique est $294/36{,}1$. Il faut le multiplier par l’ordonnée du maximum de la courbe à 5 T. **Cette ordonnée manque dans l’extraction** ; le refroidissement en kelvins ne peut pas être chiffré davantage.

### Q32
#### Solution

**Pas en général avec un seul effet adiabatique de cette amplitude.** À titre de comparaison, même une variation d’entropie égale à la graduation supérieure visible de la figure 5, soit $2{,}5\ \mathrm{J\,mol^{-1}\,K^{-1}}$, ne donnerait qu’environ 20 K à 294 K. De nombreuses applications demandent des écarts de plusieurs dizaines de kelvins. De petits écarts sont accessibles ; pour accroître l’écart global, on peut envisager des étages ou un cycle à régénération.

## Partie IV — Utilisation d’un anti-oxydant

### Q33
#### Solution

Le jus protège la pomme du brunissement oxydatif et l’orange est elle-même protégée : **les agrumes contiennent des substances antioxydantes**, dont la vitamine C. L’observation seule ne permet pas d’identifier spécifiquement cette vitamine.

### IV.A — Diagramme E-pH de l’iode et de la vitamine C

### Q34
#### Solution

Les nombres d’oxydation de l’iode sont $+\mathrm V$ dans $\mathrm{IO_3^-}$, $0$ dans $\mathrm{I_2}$ et $-\mathrm I$ dans $\mathrm{I^-}$. À pH acide fixé, les espèces les plus oxydées occupent les domaines de potentiel le plus élevé. B, intermédiaire, est donc le diiode :

**A : $\mathrm{IO_3^-}$ ; B : $\mathrm{I_2}$ ; C : $\mathrm{I^-}$.**

### Q35
#### Solution

La demi-équation de réduction est

$$2\,\mathrm{IO_3^-}+12\,\mathrm{H^+}+10\,e^-\rightleftharpoons\mathrm{I_2}+6\,\mathrm{H_2O}.$$

À la frontière, les concentrations iodées sont fixées par la concentration totale et l’égalité des concentrations atomiques. Dans la relation de Nernst, le terme variable est donc $(0{,}06\ \mathrm V/10)\log_{10}(a_{\mathrm{H^+}}^{12})$. D’où la pente :

$$\boxed{\frac{\mathrm dE}{\mathrm d pH}=-\frac{12}{10}\times 0{,}06\ \mathrm V=-0{,}072\ \mathrm V\ \text{par unité de pH}}.$$

### Q36
#### Solution

Sur la frontière verticale entre $\mathrm{AscH_2}$ et $\mathrm{AscH^-}$, les concentrations sont égales et le pH vaut le premier $\mathrm pK_a$. L’abscisse indiquée donne **$\mathrm pK_{a1}=4{,}096\simeq4{,}10$.**

### IV.B — Analyse des différentes étapes

### Q37
#### Solution

L’acidification assure l’existence d’un domaine de prédominance du diiode avant son introduction. En milieu basique, ce domaine disparaît : le diiode subit une **dismutation** en iodure et iodate,

$$\boxed{3\,\mathrm{I_2}+6\,\mathrm{OH^-}\longrightarrow5\,\mathrm{I^-}+\mathrm{IO_3^-}+3\,\mathrm{H_2O}}.$$

Cette réaction consommerait du diiode indépendamment de la vitamine C.

### Q38
#### Solution

- $V_0=10{,}0\ \mathrm{mL}$ de jus : **pipette jaugée de 10,0 mL** ;
- $V_1\simeq10\ \mathrm{mL}$ d’acide phosphorique : **éprouvette graduée** ;
- $V_2=20{,}0\ \mathrm{mL}$ de solution de diiode : **pipette jaugée de 20,0 mL**.

On utilise les pipettes avec une propipette.

### Q39
#### Solution

En milieu acide, la frontière $\mathrm{I_2/I^-}$ est nettement au-dessus de la frontière $\mathrm{ADA/AscH_2}$. Les domaines de $\mathrm{I_2}$ et de $\mathrm{AscH_2}$ sont disjoints : le premier oxyde le second en ADA. L’écart des potentiels standard confirme le caractère quantitatif de (IV.1) :

$$\log_{10}K^\circ=\frac{2(0{,}62-0{,}13)}{0{,}06}\simeq16{,}3.$$

**L’acide ascorbique est pratiquement entièrement consommé** en présence de diiode en excès.

### Q40
#### Solution

Une réaction thermodynamiquement favorisée n’est pas nécessairement instantanée. **L’attente laisse à (IV.1) le temps de consommer la vitamine C** avant le titrage du diiode restant.

### Q41
#### Solution

Deux électrons sont échangés par molécule de diiode réduite. Avec les potentiels standard des couples $\mathrm{I_2/I^-}$ et $\mathrm{S_4O_6^{2-}/S_2O_3^{2-}}$, on trouve à 298 K :

$$\log_{10}K^\circ_{\mathrm{IV.2}}=\frac{2(0{,}62-0{,}08)}{0{,}06}=18.$$

Ainsi **$K^\circ_{\mathrm{IV.2}}\simeq10^{18}$**. La réaction est quantitative et supposée rapide : elle convient au titrage.

### IV.C — Détermination du titre massique d’acide ascorbique dans un jus d’orange

### Q42
#### Solution

Pour le volume $V_2$ exprimé en litres :

$$\boxed{n_{\mathrm{I_2},0}=C_{\mathrm{I_2}}V_2=1{,}00\times10^{-4}\ \mathrm{mol}}.$$

### Q43
#### Solution

Deux moles de thiosulfate réagissent avec une mole de diiode. La quantité de diiode résiduel qui a réagi pendant le titrage est

$$\boxed{n_{\mathrm{I_2},e}=\frac{C_sV_e}{2}=6{,}20\times10^{-5}\ \mathrm{mol}}.$$

### Q44
#### Solution

D’après (IV.1), une mole d’acide ascorbique a consommé une mole de diiode. Par différence :

$$n_{\mathrm{AscH_2}}=C_{\mathrm{I_2}}V_2-\frac{C_sV_e}{2}\simeq3{,}8\times10^{-5}\ \mathrm{mol}.$$

Cette quantité provenait du volume $V_0$ de jus non dilué :

$$\boxed{C(\mathrm{AscH_2})=\frac{n_{\mathrm{AscH_2}}}{V_0}\simeq3{,}8\times10^{-3}\ \mathrm{mol\,L^{-1}}}.$$

### Q45
#### Solution

Avec $M=176\ \mathrm{g\,mol^{-1}}$, la concentration massique vaut

$$\boxed{C_m(\mathrm{AscH_2})=M\,C(\mathrm{AscH_2})\simeq0{,}67\ \mathrm{g\,L^{-1}}}.$$

## Partie V — Étude d’un conservateur agroalimentaire, l’acide benzoïque

### Q46
#### Solution

Pour la dissolution (V.1), la constante est le quotient des activités à l’équilibre :

$$K(T)=\frac{a_{\mathrm{PhCOOH(aq)},\mathrm{eq}}}{a_{\mathrm{PhCOOH(s)}}}.$$

Le solide pur a pour activité 1. En solution diluée, l’activité de l’acide moléculaire est assimilée à $[\mathrm{PhCOOH}]/c^\circ$, avec $c^\circ=1\ \mathrm{mol\,L^{-1}}$. **En présence du solide à l’équilibre, $[\mathrm{PhCOOH}]_{\mathrm{sat}}\simeq c^\circ K(T)$.**

### Q47
#### Solution

La concentration recommandée représente $0{,}3/122\simeq2{,}5\times10^{-3}\ \mathrm{mol\,L^{-1}}$. La régression lisible sur la figure B permet de retrouver la saturation sans lire directement la figure 7 :

$$\ln K(298)=6{,}73-\frac{3{,}08\times10^3}{298}\simeq-3{,}61.$$

La concentration de saturation en acide moléculaire est donc voisine de $2{,}7\times10^{-2}\ \mathrm{mol\,L^{-1}}$, soit environ $3{,}3\ \mathrm{g\,L^{-1}}$. **La préconisation de $0{,}3\ \mathrm{g\,L^{-1}}$ est très inférieure à la limite de dissolution.**

### Q48
#### Solution

La solubilité augmente avec la température, de même que $K$, ce que confirme la loi ajustée sur la figure B. D’après la relation de Van’t Hoff, le signe de $\Delta_r H^\circ$ est celui de $\mathrm d\ln K/\mathrm dT$. **La dissolution est endothermique : $\Delta_r H^\circ>0$.**

### Q49
#### Solution

À enthalpie standard supposée constante, l’intégration de la relation de Van’t Hoff donne, avec $b$ constant,

$$\ln K=-\frac{\Delta_r H^\circ}{R}\frac{1}{T}+b.$$

La pente de la droite $\ln K=f(1/T)$ vaut $-3{,}08\times10^3\ \mathrm K$. Ainsi

$$\boxed{\Delta_r H^\circ=R(3{,}08\times10^3\ \mathrm K)\simeq+25{,}6\ \mathrm{kJ\,mol^{-1}}}.$$

### Q50
#### Solution

Les ions hydroxyde consomment $\mathrm{PhCOOH(aq)}$ pour former $\mathrm{PhCOO^-}$. **La concentration de l’acide moléculaire tend d’abord à diminuer** ; le quotient de dissolution devient inférieur à $K$. L’équilibre (V.1) se déplace **vers la droite**, par dissolution de solide supplémentaire.

S’il reste du solide, la saturation se rétablit à 36 °C : $[\mathrm{PhCOOH}]\simeq3{,}94\times10^{-2}\ \mathrm{mol\,L^{-1}}$. Cette contrainte porte sur l’acide non dissocié, pas sur la somme acide et benzoate. Si le solide s’épuise, la saturation n’est plus imposée.

## Bilan

Pour les machines frigorifiques, le numérateur du COP est toujours la chaleur extraite de l’enceinte ; c’est la nature de l’énergie fournie qui change. Le cycle à compression se calcule par différences d’enthalpie et l’effet magnétocalorique par compensation de deux contributions à l’entropie. En chimie, le bilan du dosage en retour donne **$0{,}67\ \mathrm{g\,L^{-1}}$ de vitamine C**. La dissolution de l’acide benzoïque est **endothermique, à hauteur de $25{,}6\ \mathrm{kJ\,mol^{-1}}$**, et la concentration préconisée est compatible avec sa solubilité à 25 °C.
