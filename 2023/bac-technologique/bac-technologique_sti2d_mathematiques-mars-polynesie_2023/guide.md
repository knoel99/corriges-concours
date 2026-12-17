# Bac technologique STI2D — Mathématiques (mars) — Polynésie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/00a1d076675ca15286198d0e5ca27e9bcefb7eca#diff-f4d1c183af72b310fb813479d568aa047cdf2cf04ebc1abcf3847ba30c758a08) |

## Présentation du sujet

Cette épreuve de spécialité Physique-Chimie et Mathématiques dure 3 h. Une calculatrice en mode examen ou une calculatrice sans mémoire de type collège est autorisée.

- **Exercice 1 — Sécurité d’un four à pyrolyse (4 points)** · Effet Joule, capacité thermique massique, limite et seuil de température.
- **Exercice 2 — Une mesure originale de température (6 points)** · Mesure d’un temps de propagation, vitesse du son, température absolue et précision des mesures.
- **Exercice 3 — Mathématiques (4 points)** · Croissance comparée, dérivation et variations, écriture exponentielle de nombres complexes.
- **Exercice 4 — Traitement de milieux biologiques naturels (6 points)** · Dose surfacique, réactions acide-base, pH, concentration et quantité de matière.

Les définitions, conversions et applications directes sont accessibles dès la première lecture. Le choix de l’argument du nombre complexe et les conclusions sur la précision de la mesure ou la pertinence du traitement demandent une justification. Une répartition possible est de consacrer environ 35 minutes à chacun des exercices à 4 points et 45 minutes à chacun des exercices à 6 points. Il reste alors 20 minutes pour relire les unités, les calculs et les conclusions.

## Exercice 1 — Sécurité d’un four à pyrolyse

Les trois premières questions évaluent la capacité thermique massique du four à partir de l’énergie consommée. Dans la phase de refroidissement, le terme exponentiel décrit l’écart entre la température du four et celle de la pièce.

### Q1

> [!INDICATION]
> Identifier la conversion d’énergie qui a lieu lorsqu’un courant traverse une résistance.

#### Solution

La résistance parcourue par un courant convertit l’énergie électrique qu’elle reçoit en énergie thermique. Cet échauffement est dû à **l’effet Joule**.

### Q2

> [!INDICATION]
> Décomposer le kilowattheure en un produit d’une puissance par une durée. Exprimer les deux facteurs en watts et en secondes.

#### Solution

Un watt correspond à un joule par seconde. L’énergie fournie par une puissance de 1 000 W pendant une heure s’obtient donc en multipliant 1 000 W par 3 600 s.

$$
1\,\mathrm{kWh}=3{,}6\times10^6\,\mathrm J
$$

On applique la conversion à la consommation donnée.

$$
E=2{,}6\times 3{,}6\times10^6\,\mathrm J
$$

Le résultat du calcul est $9{,}36\times10^6\,\mathrm J$. La consommation est donc **d’environ $9{,}4\times10^6\,\mathrm J$** à deux chiffres significatifs. On garde la valeur avant arrondi pour la suite.

### Q3

> [!INDICATION]
> Relier l’énergie thermique reçue à la masse du four et à sa variation de température.

> [!INDICATION]
> Calculer l’écart entre les températures finale et initiale, puis isoler la capacité thermique massique.

#### Solution

Lorsque le four passe de 20 °C à 500 °C, son écart de température s’exprime par

$$
\Delta T=(500-20)\,\mathrm K
$$

Un intervalle d’un degré Celsius a la même valeur qu’un intervalle d’un kelvin. La capacité thermique massique $c$ est l’énergie nécessaire pour élever d’un kelvin la température d’un kilogramme de matière. Selon l’hypothèse de l’énoncé, toute l’énergie électrique consommée contribue au chauffage du four, donc

$$
E=m\,c\,\Delta T
$$

On isole $c$ et on utilise la valeur de $E$ avant arrondi.

$$
c=\frac{E}{m\,\Delta T}
$$

$$
c=\frac{9{,}36\times10^6}{35\times480}\,\mathrm{J\cdot kg^{-1}\cdot K^{-1}}
$$

$$
\boxed{c\simeq 5{,}6\times10^2\,\mathrm{J\cdot kg^{-1}\cdot K^{-1}}}
$$

### Q4

> [!INDICATION]
> Suivre la courbe vers la droite et regarder de quelle hauteur elle se rapproche. Lire cette hauteur sur l’axe vertical.

#### Solution

Aux grandes valeurs de $t$, la courbe de la figure 1 s’aplatit près de l’horizontale d’ordonnée 20 °C. C’est cette ordonnée que représente la limite cherchée.

$$
\boxed{\lim_{t\to+\infty}\theta(t)=20}
$$

La formule du modèle confirme la lecture. Lorsque $t$ tend vers $+\infty$, l’exposant $-t/95$ tend vers $-\infty$. L’exponentielle tend vers zéro et la constante 20 donne la limite.

### Q5

> [!INDICATION]
> Identifier dans les données la température qui correspond à la hauteur lue sur le graphique.

#### Solution

La limite de 20 °C est la température de la pièce. **Plus le refroidissement dure, plus la température du four se rapproche de celle de la pièce.** À tout instant fini du modèle, le terme exponentiel reste positif et le four est encore plus chaud que l’air ambiant.

### Q6

> [!INDICATION]
> Réorganiser l’équation pour laisser l’exponentielle seule dans un membre.

> [!INDICATION]
> Une fois l’exponentielle isolée, appliquer sa fonction réciproque aux deux membres.

#### Solution

L’équation $\theta(t)=280$ s’écrit

$$
480\,\mathrm e^{-t/95}+20=280
$$

On soustrait 20 puis on divise par 480.

$$
\mathrm e^{-t/95}=\frac{13}{24}
$$

Le membre de droite est positif. Le logarithme népérien est défini et vérifie $\ln(\mathrm e^u)=u$ pour tout réel $u$. Il vient

$$
-\frac{t}{95}=\ln\left(\frac{13}{24}\right)
$$

La propriété $\ln(1/a)=-\ln(a)$ pour $a>0$ permet de donner la solution exacte sous la forme suivante, en minutes.

$$
\boxed{t_0=95\ln\left(\frac{24}{13}\right)}
$$

Cette valeur est positive car $24/13>1$. L’exponentielle est strictement croissante, donc la solution est unique.

### Q7

> [!INDICATION]
> Traduire la règle de sécurité par une inégalité. Utiliser le sens de variation de la température pour repérer le premier instant où cette inégalité est vérifiée.

#### Solution

L’ouverture devient possible dès que $\theta(t)\leq280$. Pour $t$ croissant, l’exposant $-t/95$ décroît. Comme l’exponentielle est croissante et le facteur 480 est positif, la température est strictement décroissante. Elle est supérieure à 280 °C avant $t_0$, puis inférieure ou égale à 280 °C à partir de $t_0$.

$$
t_0\simeq58{,}245\,\mathrm{min}
$$

La fraction de minute correspond à environ 15 s. **La porte se déverrouille au bout d’environ 58 min 15 s après la fin de la pyrolyse.**

## Exercice 2 — Une mesure originale de température

On mesure un temps de parcours acoustique sur une distance connue. À distance fixe, une durée de propagation plus courte correspond à une vitesse du son plus grande. La température absolue est ensuite estimée à partir de cette vitesse.

### Q1

> [!INDICATION]
> Repérer dans le récit les deux extrémités du parcours du son et la grandeur qui les sépare.

#### Solution

Le schéma peut être reproduit ainsi.

```text
P                    d                    R
|<--------------------------------------->|
```

**P désigne le robot Persévérance et R la roche visée.** La longueur $d$ sépare le microphone du robot du point de la roche touché par le laser. C’est la distance de propagation du son.

### Q2

> [!INDICATION]
> Suivre les événements dans l’ordre. Repérer ce qui se passe au moment de l’impact du laser et ce que détecte ensuite le microphone.

#### Solution

Le laser est envoyé de P vers R. Au point d’impact, la roche émet une onde sonore, qui se propage jusqu’au microphone du robot. On complète donc le schéma avec **l’émission sonore en R et la réception en P**.

```text
P (réception) <--------- onde sonore --------- R (émission)
```

### Q3

> [!INDICATION]
> Pour obtenir une vitesse, il faut mesurer une distance et un retard entre deux signaux. Prévoir aussi de mesurer et de faire varier la température du milieu.

#### Solution

- **Générateur et émetteur à ultrasons** pour déclencher une salve sonore à un instant identifiable.
- **Récepteur à ultrasons** pour détecter l’arrivée de la salve.
- **Oscilloscope à deux voies ou interface d’acquisition** pour visualiser le signal de départ et celui de réception et relever leur décalage.
- **Mètre et thermomètre** pour mesurer la distance entre l’émetteur et le récepteur et relever la température de l’air.
- **Enceinte à température réglable ou plusieurs locaux à des températures différentes** pour répéter la mesure à plusieurs températures.

On fixe l’écartement des appareils pour la série de mesures. La première voie de l’oscilloscope reçoit le signal de départ du générateur et la seconde le signal du récepteur. Le décalage entre les deux signaux fournit la durée utilisée pour calculer chaque vitesse.

### Q4

> [!INDICATION]
> Prendre les données de la ligne « Laboratoire ». Convertir la durée en secondes avant de former le quotient.

#### Solution

Pour une propagation sur une distance $d$ pendant une durée $\Delta t$, la vitesse est

$$
v_{\text{son}}=\frac{d}{\Delta t}
$$

Une milliseconde vaut $10^{-3}\,\mathrm s$. À 24,2 °C, on utilise donc

$$
\Delta t=5{,}21\times10^{-3}\,\mathrm s
$$

$$
v_{\text{son}}=\frac{1{,}80}{5{,}21\times10^{-3}}\,\mathrm{m\cdot s^{-1}}
$$

L’écriture à trois chiffres significatifs donne

$$
\boxed{v_{\text{son}}\simeq345\,\mathrm{m\cdot s^{-1}}}
$$

### Q5

> [!INDICATION]
> Repérer la position du dernier chiffre fourni pour les durées terrestres. Comparer le pas correspondant à la précision annoncée sur Mars.

#### Solution

Les durées terrestres, comme 5,21 ms, sont exprimées au centième de milliseconde. Leur pas de restitution vaut

$$
0{,}01\,\mathrm{ms}=10^{-5}\,\mathrm s
$$

Sur Mars, la précision annoncée vaut $\pm0{,}01\,\mathrm{ms}$. **Le pas des données terrestres et la précision annoncée sur Mars sont du même ordre de grandeur, $10^{-5}\,\mathrm s$.**

> [!METHODE]
> Le dernier chiffre affiché renseigne sur la résolution des valeurs fournies. Pour déterminer l’incertitude complète d’une mesure, il faut aussi disposer des caractéristiques de l’appareil.

### Q6

> [!INDICATION]
> Utiliser la vitesse donnée pour le congélateur et la relation entre température absolue et carré de la vitesse.

#### Solution

Le modèle proposé associe la température absolue à la vitesse donnée en mètres par seconde.

$$
T=a\,v_{\text{son}}^2
$$

Le tableau donne 324 m/s dans le congélateur. On élève cette vitesse au carré, puis on multiplie par le coefficient $a$ exprimé dans les unités SI.

$$
T_{\text{son}}=2{,}49\times10^{-3}\times324^2\,\mathrm K
$$

Le calcul donne environ 261,39 K. À trois chiffres significatifs, on obtient

$$
\boxed{T_{\text{son}}\simeq261\,\mathrm K}
$$

### Q7

> [!INDICATION]
> Utiliser le décalage entre les origines des deux échelles. Garder le signe de la température lue sur le thermomètre.

#### Solution

Le zéro de l’échelle Celsius correspond à 273,15 K. Si $\theta$ désigne la valeur numérique en degrés Celsius, la température absolue s’écrit

$$
T=(\theta+273{,}15)\,\mathrm K
$$

Pour la température mesurée au thermomètre, on obtient

$$
T_{\text{thermomètre}}=(273{,}15-10{,}8)\,\mathrm K
$$

La conversion donne 262,35 K, soit **environ 262,4 K au dixième**.

### Q8

> [!INDICATION]
> Comparer les deux résultats dans la même unité en conservant des chiffres avant l’arrondi final. Situer la conclusion dans les conditions de l’expérience.

#### Solution

La méthode acoustique donne environ 261,39 K et le thermomètre donne 262,35 K. L’écart est

$$
\lvert T_{\text{son}}-T_{\text{thermomètre}}\rvert\simeq0{,}96\,\mathrm K
$$

**Dans les conditions de cet essai terrestre, les températures obtenues s’accordent à environ 1 K près.** Cela appuie l’utilisation d’une mesure acoustique pour estimer la température sur Mars. Pour chiffrer sa précision sur place, il faut utiliser le coefficient adapté au gaz martien et connaître l’incertitude sur la vitesse mesurée.

## Exercice 3 — Mathématiques

Les deux questions sont indépendantes. La première combine limite, dérivée et variations. La seconde exploite le module et un argument pour effectuer un calcul de quotient.

### Q1

> [!INDICATION]
> **a)** Transformer le produit avec l’exponentielle décroissante en quotient, puis comparer les croissances du numérateur et du dénominateur.

> [!INDICATION]
> **b)** Reconnaître les deux facteurs de la fonction. Dériver chacun d’eux et appliquer la règle du produit.

> [!INDICATION]
> **c)** Isoler le facteur qui détermine le signe de la dérivée. Calculer les valeurs de la fonction aux abscisses qui bornent ses intervalles de variation.

#### Solution

**a)** La relation $\mathrm e^{-x}=1/\mathrm e^x$ permet d’écrire

$$
f(x)=\frac{x}{\mathrm e^x}
$$

Par croissance comparée en $+\infty$, l’exponentielle $\mathrm e^x$ l’emporte sur $x$. Le quotient tend donc vers zéro.

$$
\boxed{\lim_{x\to+\infty}f(x)=0}
$$

**b)** On applique la règle du produit.

$$
(uv)'=u'v+uv'
$$

Ici, $u(x)=x$ et $v(x)=\mathrm e^{-x}$. On a $u'(x)=1$. La dérivée de l’exposant $-x$ apporte un facteur $-1$ dans la dérivée de $v$. On obtient

$$
f'(x)=1\times\mathrm e^{-x}+x(-\mathrm e^{-x})
$$

En mettant $\mathrm e^{-x}$ en facteur, on trouve, pour tout $x$ de $[0\,;\,+\infty[$,

$$
\boxed{f'(x)=\mathrm e^{-x}(1-x)}
$$

**c)** Le facteur $\mathrm e^{-x}$ est strictement positif. Le signe de $1-x$ est donc aussi celui de $f'(x)$. La dérivée est positive sur $[0\,;\,1[$, s’annule en 1 puis devient négative sur $]1\,;\,+\infty[$. Pour compléter le tableau, on évalue la fonction.

$$
f(0)=0
$$

$$
f(1)=\frac{1}{\mathrm e}
$$

On reporte aussi la limite obtenue en a).

$$
\begin{array}{c|ccccc}
x & 0 & & 1 & & +\infty \\ \hline
\text{Signe de } f'(x) & & + & 0 & - & \\ \hline
\text{Variations de } f & 0 & \nearrow & \dfrac{1}{\mathrm e} & \searrow & 0
\end{array}
$$

Ainsi, $f$ croît sur $[0\,;\,1]$ puis décroît sur $[1\,;\,+\infty[$. **La valeur maximale est $1/\mathrm e$, atteinte en $1$.**

> [!PIEGE]
> Le produit d’un facteur qui tend vers l’infini et d’un facteur qui tend vers zéro est une forme indéterminée. La croissance comparée permet de trancher ici.

### Q2

> [!INDICATION]
> **a)** Calculer le module à partir des parties réelle et imaginaire. Les diviser par ce module pour retrouver le cosinus et le sinus d’un même angle.

> [!INDICATION]
> **b)** Calculer séparément le module et un argument du dénominateur élevé au cube, puis utiliser les règles du quotient sous forme exponentielle.

#### Solution

**a)** Pour un complexe non nul $a+\mathrm ib$ de module $r$, le cosinus d’un argument vaut $a/r$ et le sinus vaut $b/r$. Ici, le module vaut

$$
|z_2|=\sqrt{(-\sqrt3)^2+1^2}
$$

$$
|z_2|=2
$$

Pour un argument $\varphi$ de $z_2$, on obtient

$$
\cos\varphi=-\frac{\sqrt3}{2}
$$

$$
\sin\varphi=\frac12
$$

Le cosinus est négatif et le sinus positif. L’angle de référence $\pi/6$ conduit donc à $\varphi=5\pi/6$ dans le deuxième quadrant. On obtient

$$
\boxed{z_2=2\,\mathrm e^{\mathrm i5\pi/6}}
$$

**b)** On cube le module et on triple l’argument.

$$
z_2^3=8\,\mathrm e^{\mathrm i5\pi/2}
$$

Le quotient a pour module $6/8$. Un argument s’obtient en soustrayant l’argument du dénominateur à celui du numérateur.

$$
\arg Z\equiv\frac{\pi}{4}-\frac{5\pi}{2}\pmod{2\pi}
$$

La différence vaut $-9\pi/4$. On ajoute $2\pi$ pour obtenir l’argument $-\pi/4$.

$$
\boxed{Z=\frac34\,\mathrm e^{-\mathrm i\pi/4}}
$$

> [!PIEGE]
> La tangente seule détermine un angle à un multiple de $\pi$ près. Les signes du cosinus et du sinus permettent de choisir le bon quadrant.

## Exercice 4 — Traitement de milieux biologiques naturels

Pour le traitement du sol, on exploite une dose donnée par mètre carré et l’équation de réaction du carbonate de calcium. Pour le traitement de l’eau, on passe du pH à la concentration puis à la quantité de matière, avant de calculer la masse de carbonate à partir de la dose fournie.

### Q1

> [!INDICATION]
> Calculer la hausse de pH souhaitée. Dans le document 1, croiser cette hausse et la nature du sol pour choisir la dose par mètre carré.

#### Solution

Le pH doit augmenter de $6{,}6-6{,}1$, soit 0,5 unité. On utilise donc la ligne « Dose d’entretien » et la colonne « Terre argileuse ou humifère ». La dose $D$ vaut $450\,\mathrm{g\cdot m^{-2}}$.

Sur la surface $S$ du potager, la masse nécessaire est

$$
m_{\text{sol}}=D\,S
$$

$$
m_{\text{sol}}=450\times600\,\mathrm g
$$

La valeur de $270\,000\,\mathrm g$ se convertit en kilogrammes.

$$
\boxed{m_{\text{sol}}=270\,\mathrm{kg}}
$$

### Q2

> [!INDICATION]
> Dans le modèle de Brønsted, se demander quelle particule une espèce acide peut transférer.

#### Solution

**Un acide est une espèce chimique capable de céder un proton $\mathrm{H^+}$ à une base.** L’espèce obtenue après la cession du proton est sa base conjuguée.

### Q3

> [!INDICATION]
> Chercher dans l’équation un réactif et un produit qui diffèrent d’un seul proton. Repérer la forme protonée de ce couple.

#### Solution

L’ion oxonium perd un proton qu’il cède à la partie carbonate du solide. Il devient ainsi une molécule d’eau. Les deux espèces forment le couple **$\mathrm{H_3O^+}/\mathrm{H_2O}$**. **L’acide du couple est $\mathrm{H_3O^+}$**, et $\mathrm{H_2O}$ en est la base conjuguée.

### Q4

> [!INDICATION]
> Observer de quel côté de l’équation figurent les ions oxonium. Relier l’évolution de leur concentration à celle du pH.

#### Solution

Les ions $\mathrm{H_3O^+}$ sont des réactifs. Le carbonate de calcium participe à leur consommation, ce qui diminue la concentration en ions oxonium dans le milieu. Le logarithme décimal est une fonction croissante, donc son opposé décroît avec la concentration. **La diminution de la concentration en ions oxonium fait augmenter le pH du sol.**

### Q5

> [!INDICATION]
> Penser à un appareil qui mesure directement le pH d’un échantillon d’eau.

#### Solution

On prélève un échantillon d’eau du bassin dans un bécher. On étalonne le **pH-mètre**, puis on plonge l’électrode rincée dans l’échantillon. On relève le pH lorsque l’affichage s’est stabilisé.

### Q6

> [!INDICATION]
> Rappeler la définition du pH et préciser la base du logarithme ainsi que l’unité de la concentration utilisée.

#### Solution

On note $c$ la valeur numérique de la concentration molaire en ions oxonium, exprimée en $\mathrm{mol\cdot L^{-1}}$. Le pH est l’opposé du logarithme décimal de $c$.

$$
\boxed{\mathrm{pH}=-\log_{10}(c)}
$$

> [!METHODE]
> Le pH est sans unité. Dans cette écriture, on entre la valeur numérique de la concentration en moles par litre dans le logarithme.

### Q7

> [!INDICATION]
> Isoler le logarithme dans la relation de Q6 et appliquer la fonction exponentielle de base 10 aux deux membres.

#### Solution

On écrit $\log_{10}(c)=-\mathrm{pH}$. Comme $10^{\log_{10}(c)}=c$ pour $c>0$, on trouve

$$
c=10^{-\mathrm{pH}}
$$

Pour le bassin, le pH est de 5,6.

$$
[\mathrm{H_3O^+}]=10^{-5{,}6}\,\mathrm{mol\cdot L^{-1}}
$$

$$
\boxed{[\mathrm{H_3O^+}]\simeq 2{,}5\times10^{-6}\,\mathrm{mol\cdot L^{-1}}}
$$

### Q8

> [!INDICATION]
> Passer des moles par litre aux moles dans le bassin entier. Mettre le volume dans l’unité utilisée pour exprimer la concentration.

#### Solution

La concentration molaire donne la quantité de matière contenue dans un litre. Le bassin a un volume de $60\,\mathrm{m^3}$. Comme un mètre cube contient 1 000 L, on a

$$
V=6{,}0\times10^4\,\mathrm L
$$

On multiplie la concentration par le nombre de litres.

$$
n(\mathrm{H_3O^+})=[\mathrm{H_3O^+}]\,V
$$

$$
n(\mathrm{H_3O^+})=10^{-5{,}6}\times6{,}0\times10^4\,\mathrm{mol}
$$

$$
\boxed{n(\mathrm{H_3O^+})\simeq0{,}15\,\mathrm{mol}}
$$

### Q9

> [!INDICATION]
> Calculer la masse molaire du solide en comptant les atomes dans sa formule. Utiliser ensuite la quantité de carbonate de calcium indiquée pour le bassin.

#### Solution

Dans la formule du carbonate de calcium, on compte un atome de calcium, un de carbone et trois d’oxygène.

$$
M(\mathrm{CaCO_3})=M(\mathrm{Ca})+M(\mathrm C)+3M(\mathrm O)
$$

$$
M(\mathrm{CaCO_3})=(40+12+3\times16)\,\mathrm{g\cdot mol^{-1}}
$$

La masse molaire vaut donc $100\,\mathrm{g\cdot mol^{-1}}$. Le sujet fixe à 1,3 mol la dose de carbonate nécessaire pour porter le pH du bassin à 6,6. En isolant la masse dans la relation fournie, on obtient

$$
m_{\text{eau}}=n(\mathrm{CaCO_3})\,M(\mathrm{CaCO_3})
$$

$$
m_{\text{eau}}=1{,}3\times100\,\mathrm g
$$

$$
\boxed{m_{\text{eau}}=130\,\mathrm g}
$$

### Q10

> [!INDICATION]
> Convertir les deux masses dans la même unité et former leur rapport. Interpréter l’ordre de grandeur à l’échelle du bassin et du potager.

#### Solution

La masse nécessaire pour l’eau du bassin vaut $0{,}130\,\mathrm{kg}$. Celle pour le potager vaut $270\,\mathrm{kg}$. Le rapport des doses est

$$
\frac{m_{\text{eau}}}{m_{\text{sol}}}=\frac{0{,}130}{270}
$$

$$
\frac{m_{\text{eau}}}{m_{\text{sol}}}\simeq 4{,}8\times10^{-4}
$$

La dose pour l’ensemble du bassin représente environ $0{,}05\,\%$ de celle destinée au sol. **Dans les conditions de l’exercice, le besoin de correction de l’eau est négligeable à l’échelle du potager. Un arrosage direct est donc raisonnable au vu des masses calculées.**

## Bilan

- **Refroidissement.** Dans un modèle de décroissance exponentielle avec terme constant, la limite se lit sur l’asymptote horizontale. Pour trouver le temps où un seuil est atteint, isoler l’exponentielle avant d’appliquer le logarithme népérien, puis utiliser la monotonie pour interpréter l’instant obtenu.
- **Mesure par propagation.** Exprimer la durée en secondes avant de diviser la distance par la durée. Pour comparer deux températures, employer la même échelle et calculer l’écart à partir des valeurs avant arrondi.
- **Analyse et complexes.** Un quotient peut lever l’indétermination d’un produit avec une exponentielle. Pour le tableau de variations, réunir signe de la dérivée, valeurs et limites. Sous forme exponentielle, calculer séparément le module et l’argument.
- **Acidité.** Le logarithme décimal relie le pH à la concentration en ions oxonium. Convertir le volume en litres avant de calculer la quantité en moles, puis utiliser la dose de réactif et la masse molaire pour obtenir la masse à ajouter.
