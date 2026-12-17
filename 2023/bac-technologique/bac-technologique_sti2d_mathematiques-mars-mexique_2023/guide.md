# Bac technologique STI2D — Mathématiques (mars) — Mexique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fbf5d6d5bfc9b448bb83e68c8329651edbedf665#diff-199363921440a677afc43725e04ef2249e2c8fa27452536a4e3b68fc0620722a) |

## Présentation du sujet

Cette épreuve de spécialité Physique-Chimie et Mathématiques du 22 mars 2023 dure trois heures. Elle est notée sur 20, dont 14 points en physique-chimie et 6 en mathématiques. La calculatrice en mode examen ou la calculatrice sans mémoire de type collège est autorisée.

- L’exercice 1 relie le montage de décharge d’un supercondensateur à son énergie et à la tangente au début de la décharge.
- L’exercice 2 exploite un bilan de forces, une chronophotographie et le théorème de l’énergie cinétique.
- L’exercice 3 rassemble quatre questions indépendantes sur les équations différentielles, les dérivées, les nombres complexes et le logarithme népérien.
- L’exercice 4 combine un calcul de niveau sonore, le traitement d’une série de mesures et l’étude d’une pile à combustible.

Commence par les questions qui te sont les plus accessibles, notamment celles de l’exercice 3, qui sont indépendantes. Garde du temps pour vérifier les unités, les signes et les conclusions.

## Exercice 1 (4 points)

Le graphique de décharge donne la tension mesurée. La pente initiale du modèle permet ensuite d’estimer la capacité.

### Q1

> [!INDICATION]
> Choisis une ligne du tableau où le supercondensateur est plus performant, puis une ligne où la batterie l’est. Traduis chaque comparaison en une conséquence pratique.

#### Solution

**Avantage.** Le supercondensateur se charge bien plus vite. Le tableau indique environ une seconde contre plus de six minutes pour une batterie lithium-ion.

**Inconvénient.** Pour une même masse, le supercondensateur stocke moins d’énergie. Il fournit une énergie massique de 4 à 5 Wh/kg, contre 100 à 150 Wh/kg pour la batterie lithium-ion.

### Q2

> [!INDICATION]
> Repère les deux points entre lesquels la tension $u(t)$ est définie. Appuie-toi sur les signes du schéma pour choisir la borne de référence de l’appareil.

#### Solution

Un voltmètre indique la différence de potentiel entre ses bornes V et COM.

$$
U_{\mathrm{lue}}=V_{\text{borne V}}-V_{\text{borne COM}}
$$

On place le voltmètre **en dérivation**. Sa borne V va au nœud supérieur et **sa borne COM au nœud inférieur**. En position 2, le supercondensateur se décharge dans la résistance $R$.

```text
                      K en position 2
(+) ────┬──────────┬────o──o────┐
        ↑ i(t)     │            │
     ↑  │          │            │
     │ ─┴─      borne V         │
u(t) │ ─┬─ C      (V)          [R]
     │  │         COM           │
        │          │            │
(−) ────┴──────────┴────────────┘
```

### Q3

> [!INDICATION]
> Lis l’ordonnée de la courbe au début de la décharge. Utilise ensuite l’expression de l’énergie donnée dans le sujet.

#### Solution

À $t=0$, la courbe de décharge part d’environ $2{,}3\,\mathrm V$. La valeur $f(0)$ du modèle est cohérente avec cette lecture. L’expression de l’énergie stockée donne

$$
W_c(0)=\frac12 C\,u(0)^2
$$

$$
W_c(0)\simeq\frac12\times372\times(2{,}3)^2\,\mathrm J
$$

$$
\boxed{W_c(0)\simeq9{,}8\times10^2\,\mathrm J}
$$

### Q4

> [!INDICATION]
> Convertis séparément l’énergie et la masse dans les unités du tableau. Quelle opération donne une énergie par kilogramme ?

#### Solution

En divisant l’énergie en joules par $3\,600$, on obtient environ $0{,}273\,\mathrm{Wh}$. La masse de 60 g vaut $0{,}060\,\mathrm{kg}$.

En exprimant l’énergie en wattheures et la masse en kilogrammes, on calcule

$$
E_m=\frac{W_c(0)}{m}
$$

$$
E_m\simeq\frac{0{,}273}{0{,}060}\,\mathrm{Wh\,kg^{-1}}
$$

$$
\boxed{E_m\simeq4{,}6\,\mathrm{Wh\,kg^{-1}}}
$$

Cette valeur appartient à la plage de 4 à 5 Wh/kg indiquée pour les supercondensateurs.

### Q5

> [!INDICATION]
> Dans la formule de la tangente, repère les deux nombres à calculer. Pour la dérivée, applique la règle de dérivation d’une exponentielle de la forme $\mathrm e^{ax}$.

#### Solution

Pour toute constante $a$, on a

$$
\big(\mathrm e^{ax}\big)'=a\mathrm e^{ax}
$$

Le coefficient de $x$ dans l’exposant est $-0{,}0112$. Il multiplie le coefficient $2{,}3$ lors de la dérivation, d’où

$$
f'(x)=-0{,}02576\mathrm e^{-0{,}0112x}
$$

L’exponentielle vaut 1 en zéro. La pente de la tangente est donc $f'(0)=-0{,}02576$ et son ordonnée à l’origine est $f(0)=2{,}3$. L’équation de la tangente au point d’abscisse 0 se réduit à

$$
y=f'(0)x+f(0)
$$

$$
\boxed{y=-0{,}02576x+2{,}3}
$$

### Q6

> [!INDICATION]
> Quelle ordonnée a tout point de l’axe des abscisses ? Applique cette condition à l’équation de la tangente.

#### Solution

Au point d’intersection avec l’axe des abscisses, la tangente a une ordonnée nulle. En notant $\tau$ son abscisse, on résout

$$
-0{,}02576\tau+2{,}3=0
$$

$$
\tau=\frac{2{,}3}{0{,}02576}
$$

L’abscisse représente un temps. L’arrondi au dixième donne

$$
\boxed{\tau\simeq89{,}3\,\mathrm s}
$$

> [!PIEGE]
> L’intersection concerne la droite tangente. Au temps $\tau$, la tension donnée par l’exponentielle reste positive.

### Q7

> [!INDICATION]
> Isole $C$ dans la relation donnée, puis rapporte l’écart à la valeur du constructeur.

#### Solution

La constante de temps $\tau$ s’exprime en secondes. La relation $\tau=RC$ donne la capacité en farads lorsque $R$ est en ohms.

$$
C=\frac{\tau}{R}
$$

$$
C=\frac{2{,}3}{0{,}02576\times0{,}235}\,\mathrm F
$$

$$
\boxed{C\simeq380\,\mathrm F}
$$

Le constructeur annonce $372\,\mathrm F$. L’estimation est supérieure d’environ $8\,\mathrm F$. Pour calculer l’écart relatif, on garde deux décimales sur la capacité avant de l’arrondir au farad.

$$
\frac{379{,}94-372}{372}\times100\,\%\simeq2{,}1\,\%
$$

## Exercice 2 (6 points)

Le sujet étudie successivement le vol, la chute et le freinage. Pour chaque phase, identifie le système étudié.

### Q1

> [!INDICATION]
> Que vaut l’accélération si le vecteur vitesse est constant ? Relie l’accélération à la résultante des forces.

#### Solution

Dans un mouvement rectiligne uniforme, la vitesse garde sa direction, son sens et sa norme. Le vecteur accélération est donc nul. Dans le référentiel terrestre supposé galiléen, la deuxième loi de Newton s’écrit

$$
\sum\vec F_{\mathrm{ext}}=m\vec a
$$

La résultante des forces exercées sur l’avion est alors nulle.

$$
\boxed{\sum\vec F_{\mathrm{ext}}=\vec 0}
$$

### Q2

> [!INDICATION]
> Repère les trois flèches présentes sur la figure. Quelle force citée dans le sujet peut équilibrer la composante horizontale du bilan ?

#### Solution

Le schéma du sujet montre le poids $\vec P$ vers le bas, la réaction de l’air $\vec R$ vers le haut et la propulsion $\vec F$ vers la droite. Toutes les flèches du bilan sont tracées depuis $G$. Il faut ajouter **la traînée $\vec F_x$**, horizontale et dirigée vers la gauche. Dans le vol rectiligne uniforme modélisé, sa flèche a la même longueur que celle de la propulsion.

```text
                 ↑ R (réaction de l’air)
                 │
traînée F_x ←────G────→ F (propulsion)
                 │
                 ↓ P (poids)
```

### Q3

> [!INDICATION]
> Identifie, dans la formule de la traînée, la grandeur à lire sur le graphique de la page précédente. Utilise l’altitude indiquée pour l’avion.

#### Solution

Depuis l’abscisse $12\,\mathrm{km}$, on remonte verticalement jusqu’à la courbe. Son ordonnée donne $\rho\simeq0{,}31\,\mathrm{kg\,m^{-3}}$. La loi de traînée donne alors

$$
F_x=\frac12\rho v^2SC_x
$$

$$
F_x\simeq\frac12\times0{,}31\times242^2\times221\times0{,}015\,\mathrm N
$$

$$
\boxed{F_x\simeq3{,}0\times10^4\,\mathrm N}
$$

### Q4

> [!INDICATION]
> Exprime les deux normes en kilonewtons. Relie leur comparaison au bilan des forces sur l’axe horizontal et à la précision du graphique.

#### Solution

Une lecture voisine de $0{,}32\,\mathrm{kg\,m^{-3}}$ donnerait une traînée d’environ $31\,\mathrm{kN}$. L’écart entre les $30\,\mathrm{kN}$ calculés et les $31\,\mathrm{kN}$ de la propulsion est compatible avec la précision du graphique. **Dans le modèle du vol rectiligne uniforme, la propulsion et la traînée se compensent.**

### Q5

> [!INDICATION]
> Utilise le segment étalon pour convertir les longueurs des flèches de vitesse en $\mathrm{m\,s^{-1}}$. Compare ensuite les deux vecteurs en tenant compte de leur sens.

#### Solution

La chronophotographie donne deux vecteurs vitesse, $\vec v_6$ et $\vec v_8$. Pour chaque flèche, on divise sa longueur sur le document par la longueur du segment représentant $1\,\mathrm{m\,s^{-1}}$. Cette lecture donne environ $1{,}5\,\mathrm{m\,s^{-1}}$ et $1{,}9\,\mathrm{m\,s^{-1}}$, respectivement.

Les deux vecteurs sont verticaux et orientés vers le bas. La variation est dirigée vers le bas aussi, car la vitesse augmente.

$$
\Delta v_7=v_8-v_6
$$

$$
\boxed{\Delta v_7\simeq0{,}4\,\mathrm{m\,s^{-1}}}
$$

### Q6

> [!INDICATION]
> Compte les intervalles de temps entre les deux positions dont tu as utilisé les vitesses. Relie variation de vitesse et durée.

#### Solution

On estime l’accélération en $M_7$ avec les vitesses prises de part et d’autre, en divisant leur différence par le temps écoulé.

$$
a_7\simeq\frac{\Delta v_7}{t_8-t_6}
$$

De $M_6$ à $M_8$, il y a deux intervalles de $0{,}020\,\mathrm s$.

$$
t_8-t_6=0{,}040\,\mathrm s
$$

$$
\boxed{a_7\simeq10\,\mathrm{m\,s^{-2}}}
$$

### Q7

> [!INDICATION]
> Compare la direction et la norme de l’accélération mesurée à celles de la pesanteur. Tiens compte du caractère expérimental de la lecture.

#### Solution

L’accélération est dirigée vers le bas et sa norme est voisine de $g=10\,\mathrm{m\,s^{-2}}$. Or, en chute libre, le poids est la seule force prise en compte. La deuxième loi de Newton donne alors $\vec a=\vec g$.

La mesure est compatible avec ce modèle. **Sur la portion étudiée, on assimile le mouvement à une chute libre**, les frottements étant négligeables à la précision de lecture.

### Q8

> [!INDICATION]
> Identifie les forces qui travaillent lors du déplacement horizontal. Quel signe prend le travail d’une force qui s’oppose au déplacement ?

> [!INDICATION]
> Écris la variation d’énergie cinétique entre le toucher de la piste et l’arrêt. Exprime la vitesse initiale en mètres par seconde avant de la mettre au carré.

#### Solution

Le poids et la réaction normale de la piste sont perpendiculaires au déplacement. Leur travail est nul. La force de freinage de norme $F_{\mathrm f}$ est supposée constante et opposée au mouvement. Son travail sur une distance $d$ vaut

$$
W_{\mathrm f}=-F_{\mathrm f}d
$$

À l’arrêt, l’énergie cinétique est nulle. Le théorème de l’énergie cinétique donne

$$
-\frac12 m v_i^2=-F_{\mathrm f}d
$$

$$
d=\frac{m v_i^2}{2F_{\mathrm f}}
$$

La conversion de la vitesse initiale donne $\frac{223}{3{,}6}\,\mathrm{m\,s^{-1}}$, soit environ $61{,}9\,\mathrm{m\,s^{-1}}$.

$$
d\simeq\frac{5{,}0\times10^4(223/3{,}6)^2}{2\times1{,}5\times10^5}\,\mathrm m
$$

$$
\boxed{d\simeq6{,}4\times10^2\,\mathrm m}
$$

## Exercice 3 (4 points)

Les quatre questions sont indépendantes. Les écritures exponentielles y jouent quatre rôles différents, dans une solution d’équation différentielle, un produit à dériver, un nombre complexe et un modèle de croissance.

### Q1

> [!INDICATION]
> Cherche une solution constante en annulant la dérivée. Soustrais cette solution particulière à une solution quelconque de l’équation.

> [!INDICATION]
> Une fois la famille obtenue, évalue son expression en zéro pour imposer la condition initiale.

#### Solution

**1.** Si $y$ est constante, sa dérivée est nulle. On doit donc chercher une valeur $c$ telle que

$$
-2c+40=0
$$

On obtient $c=20$. Avec $z=y-20$, on a $z'=y'$ et l’équation de départ devient

$$
z'=-2z
$$

Les solutions de $z'=az$, pour $a$ constant, sont les fonctions $x\mapsto k\mathrm e^{ax}$. Ici, on revient à $y$ en ajoutant $20$.

$$
\boxed{y(x)=20+k\mathrm e^{-2x}}
$$

Le réel $k$ est quelconque.

**2.** En zéro, $\mathrm e^{-2\times0}$ vaut $1$. La condition $f(0)=200$ donne

$$
20+k=200
$$

Ainsi $k=180$, et la solution demandée est

$$
\boxed{f(x)=20+180\mathrm e^{-2x}}
$$

### Q2

> [!INDICATION]
> Applique la dérivée d’un produit. Factorise la dérivée de façon à faire apparaître un facteur de signe connu sur $\mathbb R$.

#### Solution

Pour deux fonctions dérivables $u$ et $v$, on a

$$
(uv)'=u'v+uv'
$$

La dérivée de $x-1$ vaut $1$ et l’exponentielle est sa propre dérivée.

$$
f'(x)=\mathrm e^x+(x-1)\mathrm e^x
$$

$$
f'(x)=x\mathrm e^x
$$

L’exponentielle est strictement positive sur $\mathbb R$. La dérivée a donc le signe de $x$. Elle est **négative pour $x<0$, nulle en zéro et positive pour $x>0$**.

### Q3

> [!INDICATION]
> Applique la règle du produit des formes exponentielles. Mets les deux angles au même dénominateur avant de les additionner.

> [!INDICATION]
> Utilise la relation entre une exponentielle d’argument imaginaire et les fonctions cosinus et sinus.

#### Solution

**1.** Dans l’écriture $r\mathrm e^{i\theta}$, le réel $r>0$ est le module. L’angle $\theta$ est un argument. Le module du produit est $2\sqrt{2}$ et la somme des angles donne un argument.

$$
\frac{\pi}{3}+\frac{\pi}{4}=\frac{7\pi}{12}
$$

$$
\boxed{z_1z_2=2\sqrt{2}\,\mathrm e^{i7\pi/12}}
$$

**2.** On utilise l’identité

$$
\mathrm e^{i\theta}=\cos\theta+i\sin\theta
$$

Le module est le même dans les deux formes.

$$
\boxed{z_1z_2=2\sqrt{2}\left(\cos\frac{7\pi}{12}+i\sin\frac{7\pi}{12}\right)}
$$

### Q4

> [!INDICATION]
> Pour chacune des dates, compte les années écoulées depuis le 1er janvier 2020. Remplace ensuite $t$ par la valeur trouvée.

> [!INDICATION]
> Divise par le coefficient de l’exponentielle, puis utilise $\ln$ pour isoler $t$. Encadre l’instant seuil entre deux débuts d’année.

#### Solution

**1.** Le temps est compté en années depuis le 1er janvier 2020. Les deux dates correspondent donc à $t=0$ et $t=1$. Les valeurs sont exprimées en millions d’habitants.

$$
f(0)=10
$$

$$
f(1)=10\mathrm e^{0{,}02}
$$

Le 1er janvier 2020, le modèle donne **10 millions** d’habitants. Un an plus tard, il donne **environ 10,20 millions**.

**2.** La population dépasse 20 millions lorsque

$$
10\mathrm e^{0{,}02t}>20
$$

Après division par $10$, on applique le logarithme népérien, qui est strictement croissant et vérifie $\ln(\mathrm e^x)=x$.

$$
0{,}02t>\ln 2
$$

En divisant par $0{,}02$, on conserve le sens de l’inégalité.

$$
t>\frac{\ln 2}{0{,}02}
$$

Le franchissement a lieu environ $34{,}66$ ans après le 1er janvier 2020. Le temps $34$ correspond au 1er janvier 2054 et le temps $35$ au 1er janvier 2055. **Le dépassement a donc lieu en 2054.**

> [!PIEGE]
> Le modèle est défini pour tout temps réel de l’intervalle. Le premier janvier où l’effectif dépasse déjà le seuil est en 2055. Le franchissement a lieu pendant l’année précédente.

## Exercice 4 (6 points)

Pour la partie acoustique, relève sur quel type d’exposition porte chaque seuil. Pour la pile, l’équation-bilan relie les quantités de matière, puis les masses molaires permettent de passer aux masses.

### Q1

> [!INDICATION]
> Calcule le rapport $I/I_0$, puis applique le logarithme décimal. Repère sur l’échelle le seuil de danger utilisé pour cette question.

#### Solution

Le rapport des intensités est sans unité puisque $I$ et $I_0$ sont toutes deux exprimées en $\mathrm{W\,m^{-2}}$. À 20 mètres, il vaut environ $5{,}01\times10^8$. Le niveau sonore correspondant se calcule en décibels.

$$
L=10\log_{10}\left(\frac{I}{I_0}\right)
$$

$$
L\simeq10\log_{10}(5{,}01\times10^8)\,\mathrm{dB}
$$

$$
\boxed{L\simeq87\,\mathrm{dB}}
$$

L’échelle sonore du sujet place le seuil de danger à $85\,\mathrm{dB}$. **Selon le critère de cette échelle, l’avitailleur à 20 mètres se trouve en situation de danger pour l’ouïe.**

### Q2

> [!INDICATION]
> Pense à un équipement qui agit entre la source du bruit et l’oreille de l’avitailleur.

#### Solution

La direction de l’aéroport peut fournir **un casque antibruit adapté** à l’agent. Le casque atténue le niveau sonore reçu par ses oreilles pendant le travail à proximité de l’avion.

### Q3

> [!INDICATION]
> Calcule la moyenne arithmétique des dix niveaux reportés. Garde les décimales pour les calculs d’incertitude.

#### Solution

Pour les $n=10$ mesures, la somme des valeurs $L_i$ est $795{,}4\,\mathrm{dB}$.

$$
\overline{L}_{8\mathrm h}=\frac{1}{n}\sum_{i=1}^{n}L_i
$$

$$
\boxed{\overline{L}_{8\mathrm h}=79{,}54\,\mathrm{dB}}
$$

### Q4

> [!INDICATION]
> Pour calculer la dispersion, forme les écarts à la moyenne. Si tu utilises la calculatrice, cherche le résultat correspondant à la notation $S_x$.

#### Solution

L’écart-type expérimental $\sigma_{n-1}$ s’obtient en calculant les carrés des écarts à la moyenne, puis en divisant leur somme par $n-1$ avant de prendre la racine carrée.

$$
\sigma_{n-1}=\sqrt{\frac{\sum_{i=1}^{n}(L_i-\overline{L}_{8\mathrm h})^2}{n-1}}
$$

Par exemple, la mesure de $81{,}0\,\mathrm{dB}$ s’écarte de la moyenne de $1{,}46\,\mathrm{dB}$. La somme des dix carrés des écarts vaut $5{,}504\,\mathrm{dB}^2$.

$$
\sigma_{n-1}=\sqrt{\frac{5{,}504}{9}}\,\mathrm{dB}
$$

$$
\boxed{\sigma_{n-1}\simeq0{,}782\,\mathrm{dB}}
$$

### Q5

> [!INDICATION]
> Remplace les grandeurs de la formule fournie par l’écart-type calculé et l’effectif de la série.

#### Solution

Dans une étude de type A, l’incertitude-type sur la moyenne est estimée à partir de la dispersion des mesures répétées.

$$
u(\overline{L}_{8\mathrm h})=\frac{\sigma_{n-1}}{\sqrt n}
$$

$$
u(\overline{L}_{8\mathrm h})\simeq\frac{0{,}782}{\sqrt{10}}\,\mathrm{dB}
$$

$$
\boxed{u(\overline{L}_{8\mathrm h})\simeq0{,}25\,\mathrm{dB}}
$$

L’écart-type expérimental décrit la dispersion des mesures individuelles. L’incertitude-type calculée ici porte sur leur moyenne.

### Q6

> [!INDICATION]
> Calcule l’écart au seuil de huit heures et exprime-le en prenant l’incertitude-type pour unité.

#### Solution

La moyenne de $79{,}54\,\mathrm{dB}$ est inférieure de $0{,}46\,\mathrm{dB}$ au seuil de $80\,\mathrm{dB}$. On conserve une valeur intermédiaire de $0{,}247\,\mathrm{dB}$ pour l’incertitude-type avant l’arrondi final.

$$
\frac{\lvert 80-79{,}54\rvert}{0{,}247}\simeq1{,}86
$$

Le seuil tombe dans l’intervalle à deux incertitudes-types autour de la moyenne. En conservant les décimales intermédiaires, sa borne supérieure vaut

$$
\overline{L}_{8\mathrm h}+2u(\overline{L}_{8\mathrm h})\simeq80{,}03\,\mathrm{dB}
$$

Trois des dix valeurs fournies dépassent aussi $80\,\mathrm{dB}$. **Le risque pour l’ouïe sur une journée de travail reste possible.**

### Q7

> [!INDICATION]
> Utilise l’énergie donnée pour un kilogramme et la masse du pack. Compare ensuite le produit aux $52\,\mathrm{kWh}$ dans une même unité.

#### Solution

L’énergie massique $E_m$ donne l’énergie associée à un kilogramme. Pour un pack de masse $m$, l’énergie est

$$
E=E_m m
$$

$$
E\simeq150\times326\,\mathrm{Wh}
$$

$$
\boxed{E\simeq48{,}9\,\mathrm{kWh}}
$$

L’écart avec les 52 kWh du document vaut $3{,}1\,\mathrm{kWh}$, soit environ $6\,\%$ de la valeur annoncée. Avec la masse de 326 kg, l’énergie massique qui correspondrait à 52 kWh se calcule par

$$
E_m=\frac{52\,000}{326}\,\mathrm{Wh\,kg^{-1}}
$$

Elle vaut environ $160\,\mathrm{Wh\,kg^{-1}}$. Le calcul confirme un ordre de grandeur de **50 kWh** à partir de l’énergie massique indicative.

### Q8

> [!INDICATION]
> Isole l’énergie dans la définition du pouvoir calorifique. Suis les unités pour identifier l’unité du produit.

#### Solution

Le pouvoir calorifique $\mathrm{PC}$ donne l’énergie thermique fournie par kilogramme de carburant entièrement consommé. On multiplie par la masse de dihydrogène.

$$
E=\mathrm{PC}\times m
$$

$$
E=142\times7{,}0\,\mathrm{MJ}
$$

Le produit vaut $994\,\mathrm{MJ}$. Comme un mégajoule vaut $10^6\,\mathrm J$, le résultat à deux chiffres significatifs est

$$
\boxed{E\simeq9{,}9\times10^8\,\mathrm J}
$$

### Q9

> [!INDICATION]
> Dans chaque demi-équation, repère si le gaz réagit en cédant des électrons ou en les captant.

#### Solution

Un réducteur cède des électrons. À l’anode, chaque molécule de dihydrogène réagit en libérant deux électrons. **Le dihydrogène est le réducteur.**

Un oxydant capte des électrons. À la cathode, chaque molécule de dioxygène consomme quatre électrons. **Le dioxygène est l’oxydant.**

### Q10

> [!INDICATION]
> Utilise le membre de la demi-équation où figurent les électrons pour déterminer le type de réaction.

#### Solution

À l’anode, les électrons sont des produits. Cette perte d’électrons constitue **une oxydation**.

$$
\mathrm{H_2(g)}\longrightarrow 2\,\mathrm{H^+(aq)}+2\,\mathrm{e^-}
$$

À la cathode, les électrons sont des réactifs. Ce gain d’électrons constitue **une réduction**.

$$
\mathrm{O_2(g)}+4\,\mathrm{H^+(aq)}+4\,\mathrm{e^-}\longrightarrow 2\,\mathrm{H_2O(l)}
$$

### Q11

> [!INDICATION]
> Fais coïncider le nombre d’électrons dans les deux demi-équations à l’aide d’un coefficient multiplicateur. En les additionnant, repère ce qui figure des deux côtés de la flèche.

#### Solution

La cathode consomme quatre électrons par molécule de dioxygène. On multiplie donc par deux la demi-équation de l’anode.

$$
2\,\mathrm{H_2(g)}\longrightarrow4\,\mathrm{H^+(aq)}+4\,\mathrm{e^-}
$$

En additionnant cette demi-équation à celle de la cathode, les quatre électrons et les quatre ions $\mathrm{H^+}$ apparaissent de part et d’autre de la flèche et se simplifient. L’équation-bilan est

$$
\boxed{2\,\mathrm{H_2(g)}+\mathrm{O_2(g)}\longrightarrow 2\,\mathrm{H_2O(l)}}
$$

Un contrôle des atomes donne quatre hydrogènes et deux oxygènes de chaque côté.

### Q12

> [!INDICATION]
> Utilise les coefficients de l’équation-bilan pour passer de la quantité de matière de dihydrogène à celle d’eau. Repère l’origine de chaque élément pour expliquer la masse obtenue.

#### Solution

Les coefficients de $\mathrm{H_2}$ et de $\mathrm{H_2O}$ sont égaux. Ainsi, la quantité de matière d’eau formée est égale à la quantité de matière de dihydrogène consommée.

$$
M(\mathrm{H_2})=2\times1{,}00\,\mathrm{g\,mol^{-1}}
$$

$$
M(\mathrm{H_2O})=(2\times1{,}00+16{,}0)\,\mathrm{g\,mol^{-1}}
$$

Pour obtenir la quantité de matière à partir de la masse, on divise par la masse molaire. Le réservoir contient $7{,}0\times10^3\,\mathrm g$ de dihydrogène.

$$
n(\mathrm{H_2})=\frac{7{,}0\times10^3}{2{,}00}\,\mathrm{mol}
$$

On obtient $3{,}5\times10^3\,\mathrm{mol}$ de dihydrogène et donc autant de moles d’eau. Après multiplication par $18{,}0\,\mathrm{g\,mol^{-1}}$ et conversion en kilogrammes, il vient

$$
\boxed{m(\mathrm{H_2O})=63\,\mathrm{kg}}
$$

La masse d’eau est supérieure à celle du dihydrogène embarqué parce que l’oxygène apporte le reste de la masse. La pile consomme **environ 56 kg de dioxygène de l’air** pour cette quantité de dihydrogène.

## Bilan

- Pour un modèle de décharge, la valeur initiale donne l’ordonnée à l’origine de la tangente et la dérivée donne sa pente. L’intersection avec l’axe des temps permet ensuite de remonter à la capacité.
- En mécanique, le bilan vectoriel convient au vol uniforme, une différence de vitesses sur une durée donne l’accélération, et le travail des forces relie l’énergie cinétique à la distance de freinage.
- Sur les questions indépendantes, revois le passage à une équation différentielle homogène, la factorisation d’une dérivée et le lien entre formes exponentielle et trigonométrique. Pour un seuil dans un modèle continu, situe le temps trouvé entre deux dates.
- Pour interpréter une moyenne mesurée, garde la dispersion de la série et l’incertitude sur la moyenne à portée de calcul. Dans un bilan de matière, équilibre d’abord les demi-équations, puis applique les coefficients aux quantités de matière avant de convertir en masses.
