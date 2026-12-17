# Bac technologique STI2D — Mathématiques — Métropole — La Réunion 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9a979e66e0c563dd4c2b4967095511c176fc10b8#diff-3f4558099c04bf00ff2b3621d5ae33e7bbce8c061c788abc2f3771212fe218e7) |

## Présentation du sujet

L’épreuve de spécialité de physique-chimie et mathématiques dure trois heures. L’usage de la calculatrice est autorisé selon les conditions indiquées sur la première page. Le barème total répartit 14 points en physique-chimie et 6 en mathématiques.

- L’exercice 1 (4 points) fait passer du bilan thermique du lait à un modèle exponentiel. Il faut justifier le sens d’un transfert, une limite et le franchissement d’un seuil.
- L’exercice 2 (6 points) combine oxydoréduction, spectres sonores et affaiblissement électrique. L’identification du montage est déterminante pour interpréter chaque graphique.
- L’exercice 3 (4 points) propose six questions indépendantes de mathématiques. Le jour de l’épreuve, en choisir quatre, annoncer leurs numéros et répondre à leurs sous-questions. Chacune des quatre questions vaut un point.
- L’exercice 4 (6 points) propose deux variantes de physique-chimie. Indiquer A ou B sur la copie et en traiter une seule. La variante A porte sur la chimie des lessives et la fluorescence. La variante B étudie le photovoltaïque, la combustion et le fluide caloporteur d’un refuge.

Faire les deux choix dès la lecture. Les évaluations directes de fonctions et les lectures de tableaux permettent d’avancer rapidement. Réserver du temps pour rédiger les justifications graphiques et vérifier les unités. Pour s’entraîner, essayer l’indication, reprendre le calcul, puis comparer la démarche avec la solution. Le corrigé traite les deux variantes et les six questions de mathématiques.

## Exercice 1 — Modèle de la vitesse de refroidissement d’un lait écrémé

Les trois premières questions exploitent l’expérience et son tableau de mesures. Les trois suivantes utilisent le modèle exponentiel. Le signe de la variation de température et l’unité du temps permettent de contrôler les résultats.

### Q1

> [!INDICATION]
> Penser au contact entre deux corps, au déplacement d’un fluide et au transport d’énergie par la lumière.

#### Solution

Les trois modes de transfert thermique sont **la conduction, la convection et le rayonnement**.

> [!METHODE]
> La conduction se produit dans la matière sans déplacement macroscopique de celle-ci. La convection s’accompagne d’un mouvement de fluide. Le rayonnement transporte l’énergie par des ondes électromagnétiques, y compris dans le vide.

### Q2

> [!INDICATION]
> Repérer lequel des deux milieux est le plus chaud, puis utiliser le sens naturel d’un échange thermique.

#### Solution

Le lait est plus chaud que l’air de la pièce durant l’expérience. Un transfert thermique spontané s’effectue du corps le plus chaud vers le plus froid. Le transfert s’effectue donc **du lait vers l’air**.

### Q3

> [!INDICATION]
> Choisir le lait comme système et exprimer le transfert reçu à partir de la variation de température.

> [!INDICATION]
> Convertir la masse en kilogrammes. Pour la comparaison, observer les écarts entre les deux paires de températures.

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

> [!PIEGE]
> Pour une température exprimée en degrés Celsius, on ajoute $273{,}15$ pour obtenir la valeur en kelvins. Dans la différence $T_2-T_1$, les deux ajouts se simplifient. La convention de signe permet de comparer les quantités algébriques.

### Q4

> [!INDICATION]
> Évaluer le modèle au début du refroidissement et comparer au premier relevé du tableau.

#### Solution

$$
T(0)=37\mathrm e^0+26{,}4.
$$

$$
\boxed{T(0)=63{,}4\,^\circ\mathrm C}
$$

Le modèle retrouve la **température initiale mesurée** du lait.

### Q5

> [!INDICATION]
> Étudier d’abord l’évolution de l’exposant en fonction de $t$.

> [!INDICATION]
> Relier la limite de la température du lait à l’équilibre thermique avec la pièce.

#### Solution

Lorsque $t$ tend vers $+\infty$, l’exposant $-20t/459$ tend vers $-\infty$. L’exponentielle tend donc vers zéro et il reste

$$
\boxed{\lim_{t\to+\infty}T(t)=26{,}4\,^\circ\mathrm C}
$$

À long terme, le lait tend vers l’équilibre thermique avec l’air de la pièce. **Le modèle donne donc $26{,}4\,^\circ\mathrm C$ pour la température de l’air.**

> [!METHODE]
> Dans un modèle $A\mathrm e^{-kt}+B$ avec $k>0$, le terme exponentiel décroît en valeur absolue vers zéro. Le terme constant fournit la limite.

### Q6

> [!INDICATION]
> Soustraire le terme constant à la température à atteindre, puis diviser par le coefficient de l’exponentielle.

> [!INDICATION]
> Passer au logarithme. Après avoir isolé $t$, convertir en secondes la fraction de minute.

#### Solution

En isolant l’exponentielle dans l’équation $T(t)=40$, on obtient

$$
\mathrm e^{-20t/459}=\frac{40-26{,}4}{37}.
$$

On prend le logarithme des deux membres.

$$
-\frac{20t}{459}=\ln\!\left(\frac{40-26{,}4}{37}\right).
$$

Le rapport placé dans le logarithme est strictement compris entre 0 et 1. Son logarithme est donc négatif et le temps calculé sera positif. Les transformations étant réversibles, l’unique solution est

$$
t=\frac{459}{20}\ln\!\left(\frac{37}{40-26{,}4}\right).
$$

Cela donne environ $22{,}9695$ min. La partie décimale du résultat représente environ 58 s. **Le lait atteint $40\,^\circ\mathrm C$ au bout de 22 min 58 s.**

> [!PIEGE]
> En écriture décimale, $0{,}9695$ min est une fraction de minute. Multiplier cette valeur par 60 et arrondir en secondes.

## Exercice 2 — Le son de la guitare électrique

### 1. Les cordes de guitare

En oxydoréduction, les électrons cédés par une espèce sont captés par une autre. Pour la suite de la partie, lire les fréquences en abscisse et les amplitudes en ordonnée. Repérer l’information qui permet de répondre à chaque question sur le son.

### Q1.1

> [!INDICATION]
> Rendre égales les quantités d’électrons cédées et captées, puis additionner les demi-équations.

#### Solution

On multiplie par deux la demi-équation du fer pour faire apparaître quatre électrons cédés.

$$
2\,\mathrm{Fe(s)}+4\,\mathrm{HO^-(aq)}\to 2\,\mathrm{Fe(OH)_2(s)}+4\,\mathrm e^-.
$$

La seconde demi-équation comporte quatre électrons captés.

$$
\mathrm{O_2(g)}+2\,\mathrm{H_2O(l)}+4\,\mathrm e^-\to 4\,\mathrm{HO^-(aq)}.
$$

En les additionnant, on élimine les quatre électrons et les quatre ions hydroxyde présents de part et d’autre.

$$
\boxed{2\,\mathrm{Fe(s)}+\mathrm{O_2(g)}+2\,\mathrm{H_2O(l)}\to 2\,\mathrm{Fe(OH)_2(s)}}
$$

> [!METHODE]
> Contrôler le bilan en comptant les atomes de chaque élément et les charges de chaque côté. Les électrons des demi-équations se compensent.

### Q1.2

> [!INDICATION]
> Repérer de quel côté figurent les électrons dans la demi-équation du fer.

#### Solution

Dans la première demi-équation, un atome de fer cède deux électrons. **Cette perte d’électrons est une oxydation.**

### Q1.3

> [!INDICATION]
> Repérer le réactif de l’air dans l’équation-bilan et la condition liée à l’humidité dans le texte.

#### Solution

L’enduit doit former **une barrière imperméable à l’eau et au dioxygène de l’air** pour empêcher leur contact avec le fer de la corde.

### Q1.4

> [!INDICATION]
> Chercher sur le spectre de gauche le pic de plus basse fréquence de la série harmonique. Lire son abscisse.

#### Solution

Sur le spectre de la corde neuve (page 5), on relève le premier pic de la série harmonique, à la plus basse fréquence. Le pic est proche de $200\,\mathrm{Hz}$. La valeur correspondante dans le tableau est **$196\,\mathrm{Hz}$**.

> [!PIEGE]
> Le pic le plus haut donne la composante de plus grande amplitude. La fréquence fondamentale se lit à partir des abscisses de la série harmonique.

### Q1.5

> [!INDICATION]
> Chercher dans le tableau la colonne de la fréquence trouvée, puis lire la note.

#### Solution

Le tableau associe la fréquence $196\,\mathrm{Hz}$ à la note **Sol2**.

### Q1.6

> [!INDICATION]
> Pour comparer les hauteurs, se concentrer sur les abscisses des pics fondamentaux.

#### Solution

Les deux spectres ont leur pic fondamental à la même abscisse, proche de $200\,\mathrm{Hz}$. Comme la hauteur dépend de la fréquence fondamentale, **les deux sons ont la même hauteur**.

### Q1.7

> [!INDICATION]
> Comparer les amplitudes des pics à fréquence égale. Examiner si les amplitudes sont toutes modifiées dans la même proportion.

#### Solution

L’échelle verticale est commune aux deux spectres. Les amplitudes relatives des harmoniques diffèrent. Par exemple, le pic autour de $800\,\mathrm{Hz}$ est plus faible pour la corde oxydée alors que son fondamental est plus marqué. **La caractéristique modifiée est le timbre.**

> [!METHODE]
> La hauteur dépend du fondamental. Pour caractériser le timbre, comparer la répartition des amplitudes entre le fondamental et ses harmoniques.

### 2. Le câble reliant la guitare à l’amplificateur

La première expérience porte sur le câble isolé. Dans la seconde, le câble est raccordé à des dipôles qui représentent la guitare et l’amplificateur. Pour expliquer un changement de timbre, il faut examiner les effets du montage sur les différentes fréquences.

### Q2.1

> [!INDICATION]
> Comparer la puissance de dix de l’énoncé à $10^0$, puis interpréter le rapport des amplitudes.

#### Solution

Pour $R>0$, on a $10^{R/20}>1$. La relation donnée conduit à

$$
\frac{U_{\mathrm e}}{U_{\mathrm s}}>1.
$$

L’amplitude de sortie est donc **inférieure à l’amplitude d’entrée**. Le signal est atténué.

### Q2.2

> [!INDICATION]
> Isoler l’amplitude de sortie. Le rapport étant sans unité, faire le calcul directement en millivolts.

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

La différence des amplitudes est d’environ $0{,}2\,\mathrm{mV}$. On la rapporte à la valeur d’entrée.

$$
\frac{U_{\mathrm e}-U_{\mathrm s}}{U_{\mathrm e}}\approx0{,}010.
$$

L’amplitude diminue d’environ **1 %**. L’atténuation est faible.

> [!PIEGE]
> Pour chiffrer la baisse en pourcentage, rapporter la différence des amplitudes à l’amplitude initiale. La mesure en décibels est logarithmique.

### Q2.3

> [!INDICATION]
> Observer la variation éventuelle de l’affaiblissement selon la fréquence. En déduire l’effet sur les proportions entre harmoniques.

#### Solution

Sur le graphique de la page 6, les points restent proches de $0{,}09\,\mathrm{dB}$ entre $500\,\mathrm{Hz}$ et $10\,\mathrm{kHz}$. Les amplitudes des composantes de cette bande sont réduites pratiquement dans la même proportion. **Sur la bande étudiée, le câble seul ne présente donc pas d’atténuation sélective des aigus susceptible d’expliquer la modification du timbre.**

### Q2.4

> [!INDICATION]
> Garder les portions des courbes situées au-dessus de l’axe d’affaiblissement nul.

> [!INDICATION]
> Suivre chaque courbe vers les hautes fréquences, puis comparer les deux courbes à une même fréquence élevée.

#### Solution

À partir d’environ $8\,\mathrm{kHz}$, les deux affaiblissements de la page 7 sont positifs et croissent avec la fréquence. Dans cette plage, l’affaiblissement est plus fort avec le câble de 10 m. Vers $10\,\mathrm{kHz}$, on lit environ $20\,\mathrm{dB}$ pour le câble long et $7\,\mathrm{dB}$ pour le câble très court. **L’atténuation accrue des composantes aiguës est compatible avec le son plus terne décrit par les musiciens.**

> [!METHODE]
> La comparaison à fréquence fixée met en évidence l’effet de la longueur du câble. La comparaison le long d’une courbe indique quelles composantes sont atténuées en priorité.

## Exercice 3 — Mathématiques

Les six questions sont indépendantes. Lors de l’épreuve, annoncer les quatre numéros retenus et traiter leurs sous-questions. Une valeur vérifiée à la calculatrice doit encore être justifiée par la démarche demandée.

### Q1

> [!INDICATION]
> Repérer un carré qui permet de factoriser 2025, puis décomposer sa racine en facteurs premiers.

> [!INDICATION]
> Pour calculer $A$, écrire le quotient à l’intérieur du logarithme comme une puissance de l’exponentielle.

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

> [!METHODE]
> Pour des réels strictement positifs $a$ et $b$, le logarithme transforme un produit en somme selon $\ln(ab)=\ln a+\ln b$. Il abaisse l’exposant d’une puissance selon $\ln(a^n)=n\ln a$.

### Q2

> [!INDICATION]
> Multiplier en haut et en bas par le conjugué de $\mathrm i$.

> [!INDICATION]
> Après avoir calculé le module, diviser les deux composantes par ce module. Identifier des valeurs usuelles de cosinus et sinus.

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

> [!METHODE]
> Dans la forme $\rho\mathrm e^{\mathrm i\theta}$ d’un complexe non nul, le module $\rho$ est positif. Les signes du cosinus et du sinus déterminent le quadrant de l’argument, défini modulo $2\pi$.

### Q3

> [!INDICATION]
> Commencer par isoler la dérivée et reconnaître la forme de l’équation différentielle.

> [!INDICATION]
> Traduire le passage par $A$ en une égalité sur une valeur de la fonction. Cette égalité fixe la constante.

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

> [!METHODE]
> Pour l’équation $y'=ky$, la dérivation de $\mathrm e^{kx}$ reproduit la fonction avec le facteur $k$. Le théorème de cours donne toutes les solutions en multipliant cette exponentielle par une constante réelle.

### Q4

> [!INDICATION]
> Traduire le point commun par une égalité entre valeurs de fonctions au même réel.

> [!INDICATION]
> Pour la tangente commune, écrire une seconde égalité en utilisant les dérivées.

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

> [!METHODE]
> Pour une courbe de fonction dérivable au point d’abscisse $x_0$, l’ordonnée du point est $f(x_0)$ et le coefficient directeur de la tangente est $f'(x_0)$. Ici ces deux données fixent les deux coefficients.

### Q5

> [!INDICATION]
> Dériver terme à terme, mettre au même dénominateur, puis factoriser le numérateur.

> [!INDICATION]
> Repérer le facteur de la dérivée dont le signe varie sur le domaine étudié.

#### Solution

**1.** Le terme $x^2/2$ a pour dérivée $x$. Sur $]0,+\infty[$, la dérivée de $\ln x$ vaut $1/x$.

Pour réunir ces termes, écrire $x$ sous la forme $x^2/x$.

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

> [!PIEGE]
> La dérivée s’annule au point étudié. C’est son passage du signe négatif au signe positif, de part et d’autre du point sur tout le domaine, qui établit le minimum.

### Q6

> [!INDICATION]
> Extraire un facteur positif de sorte que les deux nouveaux coefficients soient le cosinus et le sinus d’un même angle.

> [!INDICATION]
> Reconnaître une formule d’addition ou de différence. Lire la pulsation dans l’expression obtenue et la convertir en fréquence.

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

> [!METHODE]
> Plus généralement, pour combiner $A\cos(\omega t)+B\sin(\omega t)$, le facteur positif à extraire lorsque les coefficients sont non tous nuls est $\sqrt{A^2+B^2}$. Vérifier le signe de la phase en redéveloppant le cosinus.

## Exercice 4 – A — Produit détachant et lessive

### 1. Composition de la lessive

La dissolution apporte d’abord les ions. Une partie des ions carbonate réagit ensuite avec l’eau selon les couples acido-basiques donnés.

### Q1.1

> [!INDICATION]
> Calculer la masse de carbonate de calcium et sa masse molaire.

> [!INDICATION]
> Lire dans l’équation de dissolution le rapport entre la quantité de solide dissoute et la quantité d’ions carbonate libérée.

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

> [!PIEGE]
> Le pourcentage s’applique à la masse de lessive. Convertir cette masse de carbonate de calcium en moles avant de la rapporter au volume.

### Q1.2

> [!INDICATION]
> Repérer quelle espèce capte un proton et quelle espèce le cède. Relier l’ion issu de l’eau à l’évolution du pH.

#### Solution

L’ion carbonate est la base du couple $\mathrm{HCO_3^-}/\mathrm{CO_3^{2-}}$. L’eau est l’acide du couple $\mathrm{H_2O}/\mathrm{HO^-}$. Le transfert d’un proton de l’eau à l’ion carbonate conduit à l’équation suivante.

$$
\boxed{\mathrm{CO_3^{2-}(aq)}+\mathrm{H_2O(l)}\rightleftharpoons \mathrm{HCO_3^-(aq)}+\mathrm{HO^-(aq)}}
$$

La formation d’ions hydroxyde rend l’eau de lavage plus basique. **Le pH augmente.**

> [!METHODE]
> Dans un couple écrit acide/base, l’acide possède un proton de plus que la base. Repérer le couple dont l’acide réagit et celui dont la base réagit, puis échanger un proton entre les deux espèces.

### 2. Agents de blanchiment

Suivre le rôle des espèces à chaque étape. Le perborate produit le peroxyde d’hydrogène, qui intervient ensuite dans deux demi-équations.

### Q2.1

> [!INDICATION]
> Identifier les réactifs et les produits à l’aide du texte et des couples donnés. Équilibrer les atomes d’hydrogène, puis vérifier l’oxygène.

#### Solution

Avec les espèces aqueuses données, le perborate conduit au métaborate de sodium et au peroxyde d’hydrogène. Une molécule d’eau fournit les deux atomes d’hydrogène nécessaires par unité de perborate.

$$
\boxed{\mathrm{NaBO_3(aq)}+\mathrm{H_2O(l)}\to \mathrm{NaBO_2(aq)}+\mathrm{H_2O_2(aq)}}
$$

### Q2.2

> [!INDICATION]
> Observer le côté de la demi-équation (1) où figurent les électrons.

#### Solution

Dans la demi-équation (1), le peroxyde d’hydrogène capte deux électrons et donne de l’eau. **Il joue le rôle d’oxydant.**

> [!METHODE]
> L’oxydant gagne des électrons et subit une réduction. Le réducteur cède des électrons et subit une oxydation. Le rôle se lit dans la demi-équation considérée.

### Q2.3

> [!INDICATION]
> Identifier l’espèce qui cède les électrons dans la demi-équation (2), puis respecter l’ordre d’écriture du couple.

#### Solution

Dans la demi-équation (2), le peroxyde d’hydrogène cède des électrons et donne du dioxygène. Le couple annoncé dans l’ordre oxydant/réducteur est **$\mathrm{O_2(g)}/\mathrm{H_2O_2(aq)}$**.

### Q2.4

> [!INDICATION]
> Additionner les demi-équations membre à membre. Simplifier les espèces écrites des deux côtés.

#### Solution

Les deux demi-équations s’additionnent directement. Les deux électrons et les deux ions hydrogène se simplifient.

$$
\boxed{2\,\mathrm{H_2O_2(aq)}\to 2\,\mathrm{H_2O(l)}+\mathrm{O_2(g)}}
$$

Les produits de la dismutation sont **l’eau et le dioxygène**.

> [!METHODE]
> Dans une dismutation, une même espèce chimique joue à la fois le rôle d’oxydant et celui de réducteur. Ici, une molécule de peroxyde d’hydrogène se réduit en eau et l’autre s’oxyde en dioxygène.

### 3. Azurants optiques

Le spectre d’absorption indique quelles longueurs d’onde du rayonnement incident l’azurant absorbe le plus. Le spectre d’émission indique à quelles longueurs d’onde il émet le plus de lumière. Les deux tracés partagent le même axe de longueurs d’onde.

### Q3.1

> [!INDICATION]
> Placer le violet et le rouge sur un axe de longueurs d’onde croissantes. Situer l’ultraviolet par rapport au violet.

#### Solution

Le domaine visible s’étend approximativement **de 400 à 800 nm**. Les ultraviolets ont des longueurs d’onde **plus courtes que la limite violette**, soit inférieures à environ 400 nm.

### Q3.2

> [!INDICATION]
> Utiliser la légende pour sélectionner la courbe d’émission, puis projeter son sommet sur l’axe horizontal.

#### Solution

On reporte sur l’axe des longueurs d’onde le sommet de la courbe d’émission, tracée en pointillés à la page 12. La lecture donne **environ $450\,\mathrm{nm}$**, dans le bleu.

> [!PIEGE]
> L’ordonnée du sommet donne une intensité relative. C’est son abscisse qui fournit la longueur d’onde demandée.

### Q3.3

> [!INDICATION]
> Repérer dans le texte le milieu exposé à l’impact du produit. Chercher le symbole qui le représente.

#### Solution

Le texte mentionne un impact sur les espèces aquatiques. Le pictogramme correspondant est celui qui représente un poisson et un arbre morts. Son code est **GHS09** (danger pour l’environnement aquatique).

## Exercice 4 – B — Dormir en refuge, un mode d’hébergement écologique ?

### 1. Étude des panneaux photovoltaïques

On étudie d’abord le transfert d’énergie d’un photon au matériau, puis le rendement d’un panneau entier et l’énergie produite par plusieurs panneaux pendant la journée.

### Q1.1

> [!INDICATION]
> Relier l’énergie du photon à sa fréquence. Utiliser la constante de Planck après avoir converti l’énergie du gap en joules.

> [!INDICATION]
> Exprimer la longueur d’onde avec la célérité de la lumière, puis comparer au domaine visible.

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

> [!METHODE]
> Avec l’énergie en joules et la célérité en mètres par seconde, la formule donne une longueur d’onde en mètres. Pour comparer au visible, se rappeler qu’un micromètre vaut mille nanomètres.

### 1.2. L’installation du refuge de Bostan

### Q1.2.1

> [!INDICATION]
> Associer la tension et l’intensité données au point de fonctionnement de puissance maximale.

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

> [!INDICATION]
> Déterminer la puissance solaire reçue sur toute la surface du panneau. Former le rapport entre puissance utile et puissance reçue.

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

> [!PIEGE]
> L’ensoleillement représente une puissance par unité de surface. Le multiplier par la surface du panneau pour obtenir une puissance en watts au dénominateur et un rendement sans unité.

### Q1.2.3

> [!INDICATION]
> Relever la durée totale de fonctionnement de chaque orientation sur la journée.

> [!INDICATION]
> Calculer l’énergie de chaque groupe en kilowattheures et additionner les deux contributions.

#### Solution

Les huit panneaux sud-est fonctionnent de 8 h à 15 h, soit 7 h. Les quatre panneaux ouest fonctionnent de 12 h à 18 h, soit 6 h. Le créneau de midi à 15 h contribue à l’énergie des deux groupes puisqu’ils produisent simultanément. À raison de $0{,}250\,\mathrm{kW}$ par panneau sur ces durées, l’énergie totale est

$$
E=(8P_{\mathrm{el,max}})\Delta t_{\mathrm{SE}}+(4P_{\mathrm{el,max}})\Delta t_{\mathrm O}.
$$

$$
E=0{,}250(8\times 7+4\times 6)\,\mathrm{kWh}.
$$

$$
\boxed{E\approx20\,\mathrm{kWh}}
$$

> [!METHODE]
> Autre vérification à partir des trois créneaux. Les puissances totales valent successivement 2, 3 et 1 kW. Chaque puissance est à multiplier par la durée du créneau avant d’additionner les énergies.

### Q1.2.4

> [!INDICATION]
> Choisir la ligne du tableau correspondant à la capacité du refuge. Examiner les usages listés et la disponibilité du soleil.

#### Solution

Avec 70 places, le refuge relève de la catégorie des refuges importants. La production estimée de $20\,\mathrm{kWh}$ par beau temps dépasse la plage de 5 à 15 kWh par jour donnée comme minimum pour les usages électriques courants. Le chauffage des locaux représente un besoin supplémentaire, surtout par temps froid et la nuit, lorsque l’apport solaire peut être faible ou nul. Les panneaux thermiques servent à produire de l’eau chaude. **Le poêle à bois fournit un chauffage indépendant de l’ensoleillement.**

### 2. Étude du poêle à bois

Le pouvoir calorifique permet de remonter de l’énergie libérée à la masse brûlée. La masse de dioxyde de carbone s’obtient ensuite à partir de l’équation de combustion.

### Q2.1

> [!INDICATION]
> Exprimer 1 MWh en kilowattheures pour trouver la masse brûlée. Calculer ensuite la masse molaire du motif de cellulose donné dans l’énoncé.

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

> [!PIEGE]
> Une énergie en kWh divisée par un pouvoir calorifique en kWh par kilogramme donne des kilogrammes. Pour utiliser une masse molaire en grammes par mole, convertir ensuite cette masse en grammes.

### Q2.2

> [!INDICATION]
> Équilibrer la combustion complète en commençant par le carbone, puis par l’hydrogène. Terminer par l’oxygène.

> [!INDICATION]
> Utiliser le rapport des coefficients entre le motif de cellulose et le produit demandé, puis la masse molaire de ce dernier.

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

> [!METHODE]
> Le bilan du carbone fixe le coefficient du dioxyde de carbone, puis le bilan de l’hydrogène fixe celui de l’eau. Compter aussi les atomes d’oxygène de la cellulose avant d’ajuster le coefficient du dioxygène.

### Q2.3

> [!INDICATION]
> Comparer ce que comptent le calcul de combustion et le bilan du document. Utiliser les chiffres par MWh pour comparer les combustibles.

#### Solution

La masse précédente mesure le dioxyde de carbone émis pendant la combustion. Le bilan net de l’ADEME prend aussi en compte le dioxyde de carbone capté lors de la croissance de l’arbre, ce qui explique la valeur bien plus basse. Dans le bilan donné, le bois émet **$40\,\mathrm{kg}$ de $\mathrm{CO_2}$ par MWh**, contre $222\,\mathrm{kg}$ pour le gaz et $480\,\mathrm{kg}$ pour le fioul. Le chauffage au bois réduit donc les émissions nettes par rapport à ces deux combustibles.

### 3. Aspect « thermique » des panneaux

Le fluide caloporteur transporte de l’énergie des panneaux jusqu’au ballon d’eau chaude. Sa composition lui permet de conserver l’état liquide sur une plage de températures adaptée au circuit.

### Q3.1

> [!INDICATION]
> Sur la formule semi-développée, chercher les oxygènes qui sont liés à un hydrogène et à un carbone de la chaîne.

#### Solution

La formule semi-développée est

$$
\boxed{\mathrm{HO}}{-}\mathrm{CH_2}{-}\mathrm{CH}(\boxed{\mathrm{OH}}){-}\mathrm{CH_3}.
$$

Les deux groupes encadrés sont des **groupes hydroxyle**, caractéristiques des alcools.

### Q3.2

> [!INDICATION]
> Comparer les températures de fusion de l’eau et du propylène glycol. Exploiter aussi la donnée de miscibilité.

#### Solution

L’eau pure gèle vers $0\,^\circ\mathrm C$. En montagne, le gel peut bloquer la circulation du fluide et endommager le circuit. Le propylène glycol est miscible à l’eau et sa température de fusion à l’état pur vaut $-59\,^\circ\mathrm C$. Son ajout **abaisse la température de congélation du mélange** et protège ainsi le circuit contre le gel.

> [!PIEGE]
> La valeur $-59\,^\circ\mathrm C$ caractérise le propylène glycol pur. La température de congélation du mélange dépend de la proportion de glycol.

## Bilan

- Pour un bilan thermique, annoncer le système, la convention de signe et les unités. Distinguer ensuite, dans le modèle, la valeur au temps initial, la limite et le temps qu’il faut pour atteindre une température donnée.
- Pour lire un spectre ou une courbe d’affaiblissement, préciser la grandeur lue et son unité. Vérifier si la comparaison porte sur des fréquences, des amplitudes relatives ou des rapports de tensions.
- En mathématiques, s’entraîner à passer entre exponentielle et logarithme, puis entre forme algébrique et forme exponentielle d’un complexe. Étudier le signe d’une dérivée sur tout son domaine avant de conclure sur les variations. Vérifier le signe d’une phase en redéveloppant.
- En chimie, contrôler la conservation des atomes et des charges. Repérer les échanges de protons dans les couples acido-basiques et les électrons dans les demi-équations d’oxydoréduction.
- Pour un bilan énergétique, préciser la puissance reçue et la puissance utile avant de calculer leur rapport. Associer chaque puissance à sa durée de fonctionnement pour obtenir une énergie. Dans un bilan d’émissions, préciser aussi le périmètre retenu, de la combustion au cycle du combustible.
