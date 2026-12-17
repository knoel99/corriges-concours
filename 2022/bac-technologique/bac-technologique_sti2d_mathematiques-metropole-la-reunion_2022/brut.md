# Bac technologique STI2D — Mathématiques — Métropole — La Réunion 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9a979e66e0c563dd4c2b4967095511c176fc10b8#diff-77b75fcef6c6f19dd8d08c83e769ceb855093dfd59ef037c1879e514985b9e95) |

## Présentation du sujet

Cette épreuve de spécialité de physique-chimie et mathématiques dure trois heures. L’exercice 1 porte sur le refroidissement du lait (4 points) et l’exercice 2 sur le son d’une guitare électrique (6 points). L’exercice 3 propose six questions de mathématiques indépendantes, parmi lesquelles le candidat en choisit quatre et indique leurs numéros (4 points). À l’exercice 4, il indique et traite une seule des deux variantes de physique-chimie (6 points). Toutes les options sont corrigées ci-dessous.

## Exercice 1 — Modèle de la vitesse de refroidissement d’un lait écrémé

### Q1

#### Solution

Les trois modes de transfert thermique sont **la conduction, la convection et le rayonnement**.

### Q2

#### Solution

Le lait est plus chaud que l’air de la pièce durant l’expérience. Un transfert thermique spontané s’effectue du corps le plus chaud vers le plus froid. Le transfert s’effectue donc **du lait vers l’air**.

### Q3

#### Solution

On compte positivement l’énergie reçue par le lait. Pour le transfert de la première à la deuxième minute, on a

$$
Q_{\mathrm{lait}}=m c_{\mathrm{lait}}(T_2-T_1).
$$

L’écart de température a la même valeur numérique en kelvins et en degrés Celsius. Avec la masse en kilogrammes et la capacité thermique massique en kilojoules par kilogramme et par kelvin, on obtient

$$
Q_{\mathrm{lait}}=0{,}150\times 4{,}0\times (60{,}2-61{,}7)\,\mathrm{kJ}.
$$

$$
\boxed{Q_{\mathrm{lait}}=-0{,}90\,\mathrm{kJ}}
$$

Le lait cède donc **$0{,}90\,\mathrm{kJ}$**. Entre 6 et 7 min, les deux températures relevées sont plus rapprochées qu’entre 1 et 2 min. À masse et capacité thermique massique constantes, **l’énergie cédée est plus petite**. Avec la convention algébrique choisie, le transfert reçu par le lait est plus grand, car il est moins négatif.

### Q4

#### Solution

$$
T(0)=37\mathrm e^0+26{,}4.
$$

$$
\boxed{T(0)=63{,}4\,^\circ\mathrm C}
$$

Le modèle retrouve la **température initiale mesurée** du lait.

### Q5

#### Solution

Lorsque $t$ tend vers $+\infty$, l’exposant $-20t/459$ tend vers $-\infty$. L’exponentielle tend donc vers zéro et il reste

$$
\boxed{\lim_{t\to+\infty}T(t)=26{,}4\,^\circ\mathrm C}
$$

À long terme, le lait tend vers l’équilibre thermique avec l’air de la pièce. **Le modèle donne donc $26{,}4\,^\circ\mathrm C$ pour la température de l’air.**

### Q6

#### Solution

En isolant l’exponentielle dans l’équation $T(t)=40$, on obtient

$$
\mathrm e^{-20t/459}=\frac{40-26{,}4}{37}.
$$

On prend le logarithme des deux membres.

$$
-\frac{20t}{459}=\ln\!\left(\frac{40-26{,}4}{37}\right).
$$

L’unique solution est

$$
t=\frac{459}{20}\ln\!\left(\frac{37}{40-26{,}4}\right).
$$

Cela donne environ $22{,}9695$ min. La partie décimale du résultat représente environ 58 s. **Le lait atteint $40\,^\circ\mathrm C$ au bout de 22 min 58 s.**

## Exercice 2 — Le son de la guitare électrique

### 1. Les cordes de guitare

### Q1.1

#### Solution

On multiplie la demi-équation du fer par deux. En additionnant les deux demi-équations, on élimine les quatre électrons et les quatre ions hydroxyde présents de part et d’autre.

$$
\boxed{2\,\mathrm{Fe(s)}+\mathrm{O_2(g)}+2\,\mathrm{H_2O(l)}\to 2\,\mathrm{Fe(OH)_2(s)}}
$$

### Q1.2

#### Solution

Dans la première demi-équation, un atome de fer cède deux électrons. **Cette perte d’électrons est une oxydation.**

### Q1.3

#### Solution

L’enduit doit former **une barrière imperméable à l’eau et au dioxygène de l’air** pour empêcher leur contact avec le fer de la corde.

### Q1.4

#### Solution

Sur le spectre de la corde neuve (page 5), on relève le premier pic de la série harmonique, à la plus basse fréquence. Le pic est proche de $200\,\mathrm{Hz}$. La valeur correspondante dans le tableau est **$196\,\mathrm{Hz}$**.

### Q1.5

#### Solution

Le tableau associe la fréquence $196\,\mathrm{Hz}$ à la note **Sol2**.

### Q1.6

#### Solution

Les deux spectres ont leur pic fondamental à la même abscisse, proche de $200\,\mathrm{Hz}$. Comme la hauteur dépend de la fréquence fondamentale, **les deux sons ont la même hauteur**.

### Q1.7

#### Solution

L’échelle verticale est commune aux deux spectres. Les amplitudes relatives des harmoniques diffèrent. Par exemple, le pic autour de $800\,\mathrm{Hz}$ est plus faible pour la corde oxydée alors que son fondamental est plus marqué. **La caractéristique modifiée est le timbre.**

### 2. Le câble reliant la guitare à l’amplificateur

### Q2.1

#### Solution

Pour $R>0$, on a $10^{R/20}>1$. La relation donnée conduit à

$$
\frac{U_{\mathrm e}}{U_{\mathrm s}}>1.
$$

L’amplitude de sortie est donc **inférieure à l’amplitude d’entrée**. Le signal est atténué.

### Q2.2

#### Solution

$$
U_{\mathrm s}=\frac{U_{\mathrm e}}{10^{R/20}}.
$$

$$
U_{\mathrm s}=\frac{20{,}0}{10^{0{,}09/20}}\,\mathrm{mV}.
$$

$$
\boxed{U_{\mathrm s}\approx 19{,}8\,\mathrm{mV}}
$$

L’amplitude diminue d’environ **1 %**. L’atténuation est faible.

### Q2.3

#### Solution

Sur le graphique de la page 6, les points restent proches de $0{,}09\,\mathrm{dB}$ entre $500\,\mathrm{Hz}$ et $10\,\mathrm{kHz}$. Les amplitudes des composantes de cette bande sont réduites pratiquement dans la même proportion. **Sur la bande étudiée, le câble seul ne présente donc pas d’atténuation sélective des aigus susceptible d’expliquer la modification du timbre.**

### Q2.4

#### Solution

À partir d’environ $8\,\mathrm{kHz}$, les deux affaiblissements de la page 7 sont positifs et croissent avec la fréquence. Dans cette plage, l’affaiblissement est plus fort avec le câble de 10 m. Vers $10\,\mathrm{kHz}$, on lit environ $20\,\mathrm{dB}$ pour le câble long et $7\,\mathrm{dB}$ pour le câble très court. **L’atténuation accrue des composantes aiguës est compatible avec le son plus terne décrit par les musiciens.**

## Exercice 3 — Mathématiques

### Q1

#### Solution

**1.** Comme $2025=45^2$ et que $45=3^2\times 5$, on a

$$
\ln(2025)=\ln(3^4\times 5^2).
$$

Les règles du logarithme d’un produit et d’une puissance donnent

$$
\boxed{\ln(2025)=4\ln(3)+2\ln(5)}
$$

**2.** On écrit $1/\mathrm e=\mathrm e^{-1}$. Comme $\ln(\mathrm e^x)=x$ pour tout réel $x$, il vient

$$
A=2\times 4-3\times(-1).
$$

$$
\boxed{A=11}
$$

### Q2

#### Solution

**1.** On multiplie le numérateur et le dénominateur par $-\mathrm i$. En utilisant $\mathrm i^2=-1$, on obtient

$$
z=\frac{(-1+\mathrm i)(-\mathrm i)}{3\mathrm i(-\mathrm i)}.
$$

$$
\boxed{z=\frac13+\frac13\mathrm i}
$$

**2.** Le théorème de Pythagore donne le module.

$$
|z|=\sqrt{\left(\frac13\right)^2+\left(\frac13\right)^2}.
$$

$$
|z|=\frac{\sqrt 2}{3}.
$$

Les parties réelle et imaginaire de $z/|z|$ valent toutes les deux $\sqrt 2/2$. Ce sont le cosinus et le sinus de $\pi/4$. Cet angle est donc un argument de $z$ et sa forme exponentielle est

$$
\boxed{z=\frac{\sqrt 2}{3}\mathrm e^{\mathrm i\pi/4}}
$$

### Q3

#### Solution

**1.** En isolant la dérivée, on obtient $y'=-\tfrac12y$. Les solutions de $(E)$ sur $\mathbb R$ sont les fonctions suivantes, où $C$ parcourt $\mathbb R$.

$$
\boxed{x\longmapsto C\mathrm e^{-x/2}}
$$

**2.** Le passage par $A$ impose $f(\ln 9)=1$. Pour une solution de la forme précédente, cela donne

$$
C\mathrm e^{-(\ln 9)/2}=1.
$$

On en déduit

$$
C=\mathrm e^{(\ln 9)/2}.
$$

Comme $\ln 9=2\ln 3$, on obtient $C=3$. La solution cherchée est

$$
\boxed{f(x)=3\mathrm e^{-x/2}}
$$

### Q4

#### Solution

**1.** En substituant $0$ dans $g$, on trouve **$g(0)=-1$**. Comme le point $A$ appartient aux deux courbes, $f(0)=g(0)$. Or $f(0)=a+b$, donc

$$
\boxed{a+b=-1}
$$

**2.a.** Pour tout réel $x$, on a

$$
\boxed{g'(x)=2x-4}
$$

En particulier, **$g'(0)=-4$**.

**2.b.** La tangente commune en $A$ impose $f'(0)=g'(0)$. Puisque $f'(x)=b\mathrm e^x$, on a $f'(0)=b$.

Ainsi **$b=-4$**. La relation de la première question donne $a=-1-b$, donc **$a=3$**.

### Q5

#### Solution

**1.** Pour $x>0$, on dérive puis on met au même dénominateur.

$$
g'(x)=x-\frac1x.
$$

$$
g'(x)=\frac{x^2-1}{x}.
$$

En factorisant le numérateur, on obtient

$$
\boxed{g'(x)=\frac{(x-1)(x+1)}{x}}
$$

**2.** Sur $]0,+\infty[$, les facteurs $x$ et $x+1$ sont positifs. La dérivée a donc le signe de $x-1$.

La fonction décroît sur $]0,1]$, puis croît sur $[1,+\infty[$. Elle atteint son minimum en $1$. Comme $\ln(1)=0$, ce minimum vaut

$$
\boxed{g(1)=\frac12}
$$

### Q6

#### Solution

**1.** Pour tout réel $t$, on écrit

$$
u(t)=2\left(\frac12\cos(50t)+\frac{\sqrt 3}{2}\sin(50t)\right).
$$

Les coefficients dans les parenthèses sont $\cos(\pi/3)$ et $\sin(\pi/3)$. La formule du cosinus d’une différence donne

$$
\boxed{u(t)=2\cos\!\left(50t-\frac{\pi}{3}\right)}
$$

On lit **$U_{\max}=2\,\mathrm V$**, **$\omega=50\,\mathrm{rad}\,\mathrm{s}^{-1}$** et **$\varphi=-\pi/3\,\mathrm{rad}$**.

**2.** La fréquence est donnée par

$$
f=\frac{\omega}{2\pi}.
$$

$$
f=\frac{50}{2\pi}\,\mathrm{Hz}.
$$

Cela donne environ $7{,}96\,\mathrm{Hz}$, soit **$8\,\mathrm{Hz}$ à l’unité**.

## Exercice 4 – A — Produit détachant et lessive

### 1. Composition de la lessive

### Q1.1

#### Solution

La masse de carbonate de calcium vaut

$$
m_{\mathrm{CaCO_3}}=0{,}30\times 50\,\mathrm g.
$$

On obtient $15\,\mathrm g$. La masse molaire de ce solide est

$$
M_{\mathrm{CaCO_3}}=M(\mathrm{Ca})+M(\mathrm C)+3M(\mathrm O).
$$

Elle vaut $100\,\mathrm{g}\,\mathrm{mol}^{-1}$. La dissolution libère une mole d’ions carbonate par mole de carbonate de calcium. Dans les $20\,\mathrm L$ d’eau, la concentration apportée vaut

$$
C=\frac{m_{\mathrm{CaCO_3}}}{M_{\mathrm{CaCO_3}}V}.
$$

$$
C=\frac{15}{100\times 20}\,\mathrm{mol}\,\mathrm L^{-1}.
$$

$$
\boxed{C=7{,}5\times10^{-3}\,\mathrm{mol}\,\mathrm L^{-1}}
$$

### Q1.2

#### Solution

L’ion carbonate capte un proton cédé par l’eau.

$$
\boxed{\mathrm{CO_3^{2-}(aq)}+\mathrm{H_2O(l)}\rightleftharpoons \mathrm{HCO_3^-(aq)}+\mathrm{HO^-(aq)}}
$$

La formation d’ions hydroxyde rend l’eau de lavage plus basique. **Le pH augmente.**

### 2. Agents de blanchiment

### Q2.1

#### Solution

Avec les espèces aqueuses données, le perborate conduit au métaborate de sodium et au peroxyde d’hydrogène. Une molécule d’eau fournit les deux atomes d’hydrogène nécessaires par unité de perborate.

$$
\boxed{\mathrm{NaBO_3(aq)}+\mathrm{H_2O(l)}\to \mathrm{NaBO_2(aq)}+\mathrm{H_2O_2(aq)}}
$$

### Q2.2

#### Solution

Dans la demi-équation (1), le peroxyde d’hydrogène capte deux électrons et donne de l’eau. **Il joue le rôle d’oxydant.**

### Q2.3

#### Solution

Dans la demi-équation (2), le peroxyde d’hydrogène cède des électrons et donne du dioxygène. Le couple annoncé dans l’ordre oxydant/réducteur est **$\mathrm{O_2(g)}/\mathrm{H_2O_2(aq)}$**.

### Q2.4

#### Solution

Les deux demi-équations s’additionnent directement. Les deux électrons et les deux ions hydrogène se simplifient.

$$
\boxed{2\,\mathrm{H_2O_2(aq)}\to 2\,\mathrm{H_2O(l)}+\mathrm{O_2(g)}}
$$

Les produits de la dismutation sont **l’eau et le dioxygène**.

### 3. Azurants optiques

### Q3.1

#### Solution

Le domaine visible s’étend approximativement **de 400 à 800 nm**. Les ultraviolets ont des longueurs d’onde **plus courtes que la limite violette**, soit inférieures à environ 400 nm.

### Q3.2

#### Solution

On reporte sur l’axe des longueurs d’onde le sommet de la courbe d’émission, tracée en pointillés à la page 12. La lecture donne **environ $450\,\mathrm{nm}$**, dans le bleu.

### Q3.3

#### Solution

Le texte mentionne un impact sur les espèces aquatiques. Le pictogramme correspondant est celui qui représente un poisson et un arbre morts. Son code est **GHS09** (danger pour l’environnement aquatique).

## Exercice 4 – B — Dormir en refuge, un mode d’hébergement écologique ?

### 1. Étude des panneaux photovoltaïques

### Q1.1

#### Solution

Pour un photon qui apporte une énergie $\Delta E$, la fréquence vaut

$$
f=\frac{\Delta E}{h}.
$$

On utilise $c=\lambda f$, d’où

$$
\lambda=\frac{hc}{\Delta E}.
$$

Le gap de $1{,}1\,\mathrm{eV}$ vaut $1{,}76\times10^{-19}\,\mathrm J$. En unités SI,

$$
\lambda=\frac{6{,}63\times10^{-34}\times3{,}0\times10^8}{1{,}76\times10^{-19}}\,\mathrm m.
$$

$$
\boxed{\lambda\approx1{,}1\times10^{-6}\,\mathrm m}
$$

Cette longueur d’onde, supérieure à la limite rouge du visible, appartient à **l’infrarouge**.

### 1.2. L’installation du refuge de Bostan

### Q1.2.1

#### Solution

La puissance électrique maximale d’un panneau vaut

$$
P_{\mathrm{el,max}}=UI.
$$

$$
P_{\mathrm{el,max}}=30{,}7\times8{,}15\,\mathrm W.
$$

$$
\boxed{P_{\mathrm{el,max}}\approx250\,\mathrm W}
$$

### Q1.2.2

#### Solution

Soit $S$ la surface du panneau. On convertit ses dimensions en mètres.

$$
S=1{,}677\times0{,}990\,\mathrm m^2.
$$

À l’ensoleillement surfacique $G=1000\,\mathrm{W}\,\mathrm m^{-2}$, la puissance reçue est $GS$. Le rendement électrique est donc

$$
\eta=\frac{P_{\mathrm{el,max}}}{GS}.
$$

$$
\eta\approx\frac{250}{1000\times1{,}677\times0{,}990}.
$$

$$
\boxed{\eta\approx15{,}1\,\%}
$$

### Q1.2.3

#### Solution

Les huit panneaux sud-est fonctionnent de 8 h à 15 h, soit 7 h. Les quatre panneaux ouest fonctionnent de 12 h à 18 h, soit 6 h. À raison de $0{,}250\,\mathrm{kW}$ par panneau sur ces durées, l’énergie totale est

$$
E=(8P_{\mathrm{el,max}})\Delta t_{\mathrm{SE}}+(4P_{\mathrm{el,max}})\Delta t_{\mathrm O}.
$$

$$
E=0{,}250(8\times 7+4\times 6)\,\mathrm{kWh}.
$$

$$
\boxed{E\approx20\,\mathrm{kWh}}
$$

### Q1.2.4

#### Solution

Avec 70 places, le refuge relève de la catégorie des refuges importants. La production estimée de $20\,\mathrm{kWh}$ par beau temps dépasse la plage de 5 à 15 kWh par jour donnée comme minimum pour les usages électriques courants. Le chauffage des locaux représente un besoin supplémentaire, surtout par temps froid et la nuit, lorsque l’apport solaire peut être faible ou nul. Les panneaux thermiques servent à produire de l’eau chaude. **Le poêle à bois fournit un chauffage indépendant de l’ensoleillement.**

### 2. Étude du poêle à bois

### Q2.1

#### Solution

Avec $E=1000\,\mathrm{kWh}$ et le pouvoir calorifique $P_C$, la masse de bois consommée vaut

$$
m=\frac{E}{P_C}.
$$

$$
m=\frac{1000}{4{,}0}\,\mathrm{kg}.
$$

On obtient $250\,\mathrm{kg}$. L’énoncé modélise le bois par le motif $\mathrm{C_6H_{10}O_5}$ de la cellulose. La masse molaire de ce motif vaut

$$
M=6M(\mathrm C)+10M(\mathrm H)+5M(\mathrm O).
$$

Elle vaut $162\,\mathrm{g}\,\mathrm{mol}^{-1}$. On convertit la masse de bois en grammes pour calculer la quantité de matière.

$$
n=\frac{m}{M}.
$$

$$
n=\frac{250\times 10^3}{162}\,\mathrm{mol}.
$$

$$
\boxed{n\approx1{,}5\times10^3\,\mathrm{mol}}
$$

### Q2.2

#### Solution

La combustion complète s’écrit

$$
\mathrm{C_6H_{10}O_5(s)}+6\,\mathrm{O_2(g)}\to 6\,\mathrm{CO_2(g)}+5\,\mathrm{H_2O(g)}.
$$

La combustion d’une mole de motifs $\mathrm{C_6H_{10}O_5}$ libère six moles de dioxyde de carbone. Avec $M(\mathrm{CO_2})=44{,}0\,\mathrm{g}\,\mathrm{mol}^{-1}$, et en gardant la quantité de bois avant arrondi, on obtient

$$
m_{\mathrm{CO_2}}=6nM(\mathrm{CO_2}).
$$

$$
m_{\mathrm{CO_2}}=\frac{6\times250\times10^3\times44{,}0}{162}\,\mathrm g.
$$

$$
\boxed{m_{\mathrm{CO_2}}\approx4{,}1\times10^2\,\mathrm{kg}}
$$

### Q2.3

#### Solution

La masse précédente mesure le dioxyde de carbone émis pendant la combustion. Le bilan net de l’ADEME prend aussi en compte le dioxyde de carbone capté lors de la croissance de l’arbre, ce qui explique la valeur bien plus basse. Dans le bilan donné, le bois émet **$40\,\mathrm{kg}$ de $\mathrm{CO_2}$ par MWh**, contre $222\,\mathrm{kg}$ pour le gaz et $480\,\mathrm{kg}$ pour le fioul. Le chauffage au bois réduit donc les émissions nettes par rapport à ces deux combustibles.

### 3. Aspect « thermique » des panneaux

### Q3.1

#### Solution

La formule semi-développée est

$$
\boxed{\mathrm{HO}}{-}\mathrm{CH_2}{-}\mathrm{CH}(\boxed{\mathrm{OH}}){-}\mathrm{CH_3}.
$$

Les deux groupes encadrés sont des **groupes hydroxyle**, caractéristiques des alcools.

### Q3.2

#### Solution

L’eau pure gèle vers $0\,^\circ\mathrm C$. En montagne, le gel peut bloquer la circulation du fluide et endommager le circuit. Le propylène glycol est miscible à l’eau et sa température de fusion à l’état pur vaut $-59\,^\circ\mathrm C$. Son ajout **abaisse la température de congélation du mélange** et protège ainsi le circuit contre le gel.

## Bilan

Le modèle de refroidissement donne une température ambiante de $26{,}4\,^\circ\mathrm C$ et un passage à $40\,^\circ\mathrm C$ après 22 min 58 s. L’oxydation des cordes modifie leur timbre, et le câble long favorise l’atténuation des aigus dans le montage raccordé. L’exercice 3 couvre le logarithme, les complexes, les équations différentielles, les dérivées et la trigonométrie. Dans les variantes de l’exercice 4, les carbonates élèvent le pH de l’eau de lavage, et l’installation du refuge produit environ $20\,\mathrm{kWh}$ d’électricité par la journée ensoleillée modélisée.
