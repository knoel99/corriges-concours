# Centrale-Supélec TSI — Maths 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a8054857a91399f338712b021533d9b970b0e1fc#diff-39f7e7eea61bd19de640741f95e23772aafa871feb670630d2a3f268a44c16a4) |

## Présentation du sujet

En 4 heures, calculatrice autorisée, on passe d’une fonction réelle à une matrice qui fait évoluer toute une condition initiale. Le fil conducteur est le suivant : lorsque l’argument ou le temps s’additionne, les facteurs exponentiels se multiplient.

- **I — L’exponentielle réelle (Q1–Q15).** Caractériser une fonction par une identité, puis sommer des probabilités à l’aide d’une série entière.
- **II — Forme exponentielle des fonctions trigonométriques (Q16–Q23).** Traduire des identités complexes en symétries pour tracer et mesurer une courbe.
- **III — Exponentielles de deux matrices (Q24–Q35).** Réduire les puissances d’une matrice à deux matrices fixes, puis sommer les coefficients scalaires.
- **IV — Un système différentiel (Q36–Q41).** Choisir une base propre, résoudre trois équations scalaires et revenir à la donnée initiale.

**Gestion du temps.** Une répartition possible est de réserver 50 minutes à la partie I, 60 à la partie II, 60 à la partie III, 50 à la partie IV et 20 à la relecture. Les premières identités fonctionnelles, les symétries de Q16 et les calculs de noyaux de Q36–Q37 sont abordables indépendamment du tracé. Les étapes qui demandent le plus de soin sont le changement d’indice de Q14, le tableau conjoint de Q22 et le passage des constantes d’intégration aux coordonnées initiales en Q41.

## Partie I — L’exponentielle réelle

### I.A — Une équation fonctionnelle

La première étape est algébrique : choisir les arguments de $f$ pour connaître ses valeurs ou son signe. La seconde utilise la régularité de $f$ pour passer à une équation différentielle.

### Q1
> [!INDICATION]
> Vérifier séparément la régularité, la valeur prescrite et l’identité à deux variables.

#### Solution

L’exponentielle réelle est dérivable, de dérivée elle-même continue : elle est donc de classe $\mathcal C^1$. Sa valeur en $1$ est $e$. Enfin, la formule d’addition de l’exponentielle donne
$$e^{s+t}=e^s e^t$$
pour tous réels $s,t$. **Les deux conditions de (I.1) sont satisfaites.** Ceci prouve l’existence d’une solution, pas encore son unicité.

### Q2
> [!INDICATION]
> Quel argument de $f$ obtient-on en additionnant les deux arguments du produit demandé ?

#### Solution

L’identité de (I.1) se lit aussi de droite à gauche : on peut remplacer un produit de valeurs de $f$ par une seule valeur. Ici la somme des arguments est $1$, où la valeur de $f$ est imposée. Ainsi, pour tout $x\in\mathbb R$,
$$\boxed{f(x)f(1-x)=e}$$

### Q3
> [!INDICATION]
> Que deviendrait le produit de Q2 si l’un de ses facteurs était nul ?

> [!INDICATION]
> Pour déterminer le signe, écrire l’argument $x$ comme la somme de deux arguments égaux.

#### Solution

Si $f$ s’annulait en $x_0$, le produit de Q2 en $x_0$ serait nul, en contradiction avec $e>0$. Pour déterminer le signe, appliquons maintenant (I.1) avec deux fois $x/2$ :
$$f(x)=f(x/2)^2.$$
Il s’agit du carré d’un réel non nul. Donc **$f(x)>0$ pour tout réel $x$.**

> [!PIEGE]
> Un produit positif ne prouve pas que ses deux facteurs sont positifs. Une autre preuve valable, après avoir exclu les zéros, utilise la continuité : sur l’intervalle $\mathbb R$, un changement de signe imposerait un zéro, alors que $f(1)>0$.

### Q4
> [!INDICATION]
> Ajouter $0$ à un argument dont la valeur par $f$ est connue et non nulle.

#### Solution

Avec $s=1$ et $t=0$, on obtient $f(1)=f(1)f(0)$. On peut diviser par $f(1)$ puisque cette valeur est $e$. Ainsi
$$\boxed{f(0)=1}$$
L’élément neutre de l’addition est donc envoyé sur l’élément neutre de la multiplication.

### Q5
> [!INDICATION]
> Garder l’un des paramètres fixe. Par rapport à quelle variable faut-il dériver pour que le facteur $f(t)$ reste inchangé ?

#### Solution

Fixons $t\in\mathbb R$. Les fonctions de $s$ données par les deux membres de (I.1) sont dérivables et égales. À gauche, la dérivée de l’argument $s+t$ par rapport à $s$ vaut $1$. À droite, $f(t)$ est constant. On obtient donc
$$\boxed{f'(s+t)=f'(s)f(t)}$$
Le choix de $t$ étant arbitraire, l’égalité vaut pour tout couple de réels.

### Q6
> [!INDICATION]
> Choisir $s$ pour conserver $t$ seul dans l’argument de la dérivée à gauche.

> [!INDICATION]
> Une fois le coefficient constant identifié, chercher un facteur qui transforme l’équation en la nullité de la dérivée d’un produit.

#### Solution

Prenons $s=0$ dans Q5 et notons $a=f'(0)$. On trouve l’équation différentielle $f'=af$ sur $\mathbb R$. Il s’agit d’une équation linéaire homogène du premier ordre à coefficient constant.

D’après le cours, ses solutions sont de la forme $t\mapsto ke^{at}$ avec $k\in\mathbb R$. On retrouve cette forme en calculant
$$\frac{\mathrm d}{\mathrm dt}\big(e^{-at}f(t)\big)=e^{-at}\big(f'(t)-af(t)\big).$$
Le membre de droite est nul. Une fonction de dérivée nulle sur un intervalle est constante. Il existe donc $k\in\mathbb R$ tel que $e^{-at}f(t)=k$ pour tout $t$. D’où
$$\boxed{f(t)=ke^{f'(0)t}}$$

> [!METHODE]
> Pour extraire une équation différentielle d’une identité d’addition, dériver d’abord par rapport à un argument, puis évaluer cet argument en $0$. Si l’on fixe l’argument à $0$ avant de dériver, on perd l’information recherchée.

### Q7
> [!INDICATION]
> Il y a deux constantes à identifier. Utiliser successivement les valeurs de $f$ aux deux points où elles sont connues.

#### Solution

En $t=0$, la formule de Q6 donne $f(0)=k$. Par Q4, $k=1$. En $t=1$, il reste alors
$$e^{f'(0)}=e.$$
L’exponentielle est strictement croissante sur $\mathbb R$, donc injective : **$f'(0)=1$**. L’équation $f'=f'(0)f$ devient $f'=f$, et sa condition initiale est bien $f(0)=1$. C’est exactement **le problème de Cauchy (I.2)**.

### Q8
> [!INDICATION]
> Distinguer la caractérisation de toute solution éventuelle et la vérification de l’existence.

#### Solution

Q6 et Q7 imposent $f(t)=e^t$ à toute solution de l’équation fonctionnelle. Il y a donc au plus une solution. Or Q1 a vérifié que cette fonction convient. **L’unique solution de (I.1) est l’exponentielle réelle.**

### Q9
> [!INDICATION]
> Que valent les dérivées successives de la solution en $0$ ? Pour le rayon, étudier deux termes consécutifs de la série.

#### Solution

Toutes les dérivées de l’exponentielle valent $1$ en $0$, donc son polynôme de Taylor d’ordre $n$ y a pour coefficient de degré $j$ le nombre $1/j!$. Pour $x$ fixé, la formule de Taylor avec reste donne la majoration
$$\left|e^x-\sum_{j=0}^{n}\frac{x^j}{j!}\right|
\le e^{|x|}\frac{|x|^{n+1}}{(n+1)!}.$$
Le majorant tend vers $0$, car le quotient de deux termes successifs tend vers $0$ pour $x\ne 0$ ; le cas $x=0$ est immédiat. On a donc sur tout $\mathbb R$
$$\boxed{e^x=\sum_{j=0}^{\infty}\frac{x^j}{j!}}$$
Le **rayon de convergence est infini**. C’est l’égalité entre la somme et la fonction, et non la seule convergence de la série, qui servira en Q14.

### I.B — Un problème de probabilité faisant intervenir l’exponentielle réelle

On distingue deux sources d’aléa : le nombre d’arrivées et, à effectif fixé, le maintien de chaque patient dans le service. Conditionner par le premier nombre permet d’étudier le second mécanisme avec un nombre déterminé d’essais.

### Q10
> [!INDICATION]
> Étudier le signe de la dérivée de la différence entre les deux membres de l’inégalité. Où y a-t-il égalité ?

#### Solution

On dérive $h(x)=e^{-x}-1+x$ :
$$h'(x)=1-e^{-x}.$$
Pour $x<0$, l’exponentielle du membre de droite est supérieure à $1$, donc $h'<0$. Pour $x>0$, on a au contraire $h'>0$. À gauche, $e^{-x}$ l’emporte sur $|x|$ ; à droite, $x$ tend vers $+\infty$ alors que l’exponentielle tend vers $0$. Ainsi $h$ décroît strictement de $+\infty$ à $0$ sur $]-\infty,0]$, puis croît strictement de $0$ à $+\infty$ sur $[0,+\infty[$.

Comme $h(0)=0$, le minimum strict donne
$$\boxed{e^{-x}>1-x\quad\text{pour }x\ne 0}$$

> [!METHODE]
> Géométriquement, $1-x$ est l’équation de la tangente au graphe de $x\mapsto e^{-x}$ en $0$. L’étude de la différence précise de quel côté de cette tangente se trouve la courbe et où l’inégalité est stricte.

### Q11
> [!INDICATION]
> Poser $u=\alpha\theta$. Pour la borne supérieure, comparer le numérateur de $p$ à son dénominateur à l’aide de Q10.

#### Solution

Les hypothèses assurent $u>0$, donc $e^{-u}<1$ : le numérateur $1-e^{-u}$ est positif. Par Q10, $e^{-u}>1-u$, ce qui se récrit $1-e^{-u}<u$. En divisant l’encadrement strict du numérateur par $u>0$, on obtient **$0<p<1$**. Le complément $q=1-p$ est donc lui aussi une probabilité strictement comprise entre $0$ et $1$.

### Q12
> [!INDICATION]
> Une fois l’effectif $s$ fixé, que compte $R_\theta$ ? Identifier les essais, leur issue favorable et leur probabilité.

#### Solution

La probabilité de $N_\theta=s$ est strictement positive puisque $\theta>0$. On interprète les hypothèses du modèle à effectif fixé. Conditionnellement à $N_\theta=s$, les $s$ indicatrices de présence au-delà de $\theta$ sont indépendantes et suivent chacune la loi de Bernoulli de paramètre $p$.

Pour avoir $k$ patients restants lorsque $k\le s$, on choisit leurs $k$ indices parmi les $s$. Chaque choix a pour probabilité $p^kq^{s-k}$. S’il y a plus de patients restants que d’arrivées, l’événement est impossible. Ainsi
$$\mathbb P(R_\theta=k\mid N_\theta=s)=
\begin{cases}
\displaystyle\binom{s}{k}p^kq^{s-k},&k\le s,\\
0,&k>s.
\end{cases}$$
C’est **une loi binomiale conditionnelle**. La formule couvre $s=0$ : sans arrivée, le nombre de patients restants est nul avec probabilité $1$.

### Q13
> [!INDICATION]
> Passer de la probabilité conditionnelle à la probabilité de l’intersection. Développer ensuite le coefficient binomial en factorielles.

#### Solution

La définition du conditionnement donne, pour $0\le k\le s$,
$$\begin{aligned}
\mathbb P\big((R_\theta=k)\cap(N_\theta=s)\big)
&=\mathbb P(R_\theta=k\mid N_\theta=s)\,\mathbb P(N_\theta=s)\\
&=\frac{s!}{k!(s-k)!}p^kq^{s-k}\,e^{-\theta}\frac{\theta^s}{s!}.
\end{aligned}$$
Le $s!$ se simplifie. En décomposant $\theta^s$ en $\theta^k\theta^{s-k}$, on sépare les facteurs associés aux patients restants et aux autres :
$$\boxed{\mathbb P\big((R_\theta=k)\cap(N_\theta=s)\big)
=e^{-\theta}\frac{(p\theta)^k}{k!}\frac{(q\theta)^{s-k}}{(s-k)!}}$$

> [!PIEGE]
> Ce ne sont pas $R_\theta$ et $N_\theta$ que l’on suppose indépendantes. La première variable est toujours inférieure ou égale à la seconde. Le produit à écrire comporte une probabilité **conditionnelle**.

### Q14
> [!INDICATION]
> Pour obtenir la loi de $R_\theta$ seule, faire varier tous les effectifs d’arrivée compatibles avec $k$ patients restants.

> [!INDICATION]
> Dans la somme, séparer le facteur qui ne dépend pas de $s$, puis numéroter les termes par le nombre de patients partis.

#### Solution

Les événements $(N_\theta=s)$ sont deux à deux incompatibles et recouvrent toutes les possibilités. La formule des probabilités totales donne donc la somme des probabilités d’intersection de Q13. Les indices inférieurs à $k$ n’apportent rien, d’où
$$\mathbb P(R_\theta=k)
=e^{-\theta}\frac{(p\theta)^k}{k!}
\sum_{s=k}^{\infty}\frac{(q\theta)^{s-k}}{(s-k)!}.$$
Le nombre $j=s-k$ part de $0$ et parcourt tous les entiers naturels. La somme restante est exactement la série entière de $e^{q\theta}$. Enfin, $-\theta+q\theta=-p\theta$. On en déduit
$$\boxed{\mathbb P(R_\theta=k)=e^{-p\theta}\frac{(p\theta)^k}{k!}}$$

### Q15
> [!INDICATION]
> Comparer simultanément la puissance au numérateur et le facteur exponentiel à la formule d’une loi usuelle.

#### Solution

Dans une loi de Poisson de paramètre $\lambda$, la probabilité de $k$ vaut $e^{-\lambda}\lambda^k/k!$. Les deux occurrences de $\lambda$ correspondent ici à $p\theta$. Par conséquent,
$$\boxed{R_\theta\sim\mathcal P(p\theta)}$$
L’espérance d’une loi de Poisson est son paramètre. En substituant la définition de $p$, on trouve
$$\boxed{\mathbb E(R_\theta)=\frac{1-e^{-\alpha\theta}}{\alpha}}$$

> [!METHODE]
> Un contrôle d’ordre de grandeur est immédiat : comme $p<1$, l’espérance trouvée est plus petite que $\theta$, l’effectif moyen des arrivées. Cela s’accorde avec l’inégalité $R_\theta\le N_\theta$.

## Partie II — Forme exponentielle des fonctions trigonométriques

L’écriture complexe est utile avant même de séparer abscisse et ordonnée. Une conjugaison donne une symétrie axiale et une multiplication par un complexe de module $1$ donne une rotation. Ces transformations réduisent le travail de tracé.

### Q16
> [!INDICATION]
> Suivre séparément les deux exponentielles lorsque l’on ajoute un tour au paramètre, puis lorsque l’on change son signe.

#### Solution

Sous la translation de $2\pi$, les facteurs supplémentaires sont $e^{2i\pi}$ et $e^{-4i\pi}$, tous deux égaux à $1$. Ainsi
$$\boxed{z(t+2\pi)=z(t)}$$
Pour le changement de signe, on utilise $\overline{e^{iu}}=e^{-iu}$ pour $u$ réel. La conjugaison commute aux sommes et les coefficients de la combinaison sont réels. Il vient
$$\boxed{z(-t)=\overline{z(t)}}$$

### Q17
> [!INDICATION]
> Choisir une période centrée en $0$. Comment se correspondent ses deux moitiés dans le plan complexe ?

#### Solution

Tout point de la courbe est atteint pour un paramètre de $[-\pi,\pi]$ grâce à la périodicité. Si $t$ appartient à $[0,\pi]$, les points $M(t)$ et $M(-t)$ ont même abscisse et des ordonnées opposées d’après Q16. Il suffit donc de tracer l’arc sur **$[0,\pi]$**, puis de lui adjoindre **son symétrique par rapport à l’axe réel**. On peut prendre $\gamma=\pi$ sans avoir à prouver que cet intervalle est le plus petit possible.

### Q18
> [!INDICATION]
> Dériver l’affixe. Pour résoudre l’équation complexe obtenue, se ramener à une seule exponentielle égale à $1$.

#### Solution

La dérivée de $e^{iat}$ est $ia e^{iat}$ pour $a$ réel. Il vient
$$z'(t)=\frac{2i}{3}\big(e^{it}-e^{-2it}\big).$$
Le point est stationnaire si les deux exponentielles de la parenthèse sont égales. En multipliant par $e^{2it}$, on obtient $e^{3it}=1$, soit $3t=2k\pi$ avec $k\in\mathbb Z$. Dans $[-\pi,\pi]$, les seuls entiers admissibles sont $-1,0,1$. Dans l’ordre demandé,
$$\boxed{(t_1,t_2,t_3)=(-2\pi/3,0,2\pi/3)}$$

### Q19
> [!INDICATION]
> Avant de calculer trois couples de coordonnées, simplifier la formule de $z$ en utilisant la condition de stationnarité.

#### Solution

En chacun des trois paramètres, $e^{-2it}$ vaut $e^{it}$. La moyenne pondérée qui définit $z$ se réduit donc à $e^{it}$. Les trois points se trouvent sur le cercle unité aux arguments $-2\pi/3$, $0$ et $2\pi/3$. Les trois écarts angulaires successifs autour du cercle sont les mêmes. Les cordes correspondantes sont donc égales : **le triangle est équilatéral de centre $O$**. Une corde sous-tendant l’angle $2\pi/3$ sur le cercle unité mesure $\sqrt3$.

### Q20
> [!INDICATION]
> Calculer le facteur acquis par chaque terme de $z(t)$. Comparer les arguments des deux facteurs modulo $2\pi$.

#### Solution

Notons $\omega=e^{2i\pi/3}$. Le terme en $e^{it}$ est multiplié par $\omega$. Le terme en $e^{-2it}$ est multiplié par $e^{-4i\pi/3}$ : son argument diffère de $2\pi/3$ d’un tour complet. Le facteur est donc le même pour les deux termes. En le sortant de la somme, on obtient
$$\boxed{z(t+2\pi/3)=\omega z(t)}$$

### Q21
> [!INDICATION]
> Traduire la multiplication complexe de Q20 en transformation du plan. Vérifier que l’on récupère tout le lieu, et pas seulement une partie.

#### Solution

Multiplier une affixe par $\omega$ conserve sa distance à l’origine et ajoute $2\pi/3$ à son argument si elle est non nulle. C’est la **rotation de centre $O$ et d’angle $2\pi/3$**. L’image du point de paramètre $t$ est le point de paramètre $t+2\pi/3$. Puisque cette translation des paramètres est bijective sur $\mathbb R$, l’image de $\Gamma$ est exactement $\Gamma$.

> [!PIEGE]
> $2\pi/3$ n’est pas une période de $z$. Après cette translation, on obtient généralement **un autre point** de la courbe ; c’est le lieu entier qui est invariant.

### Q22
> [!INDICATION]
> Choisir comme arc de départ celui qui relie deux points stationnaires consécutifs. Combien de copies de cet arc faut-il pour couvrir une période ?

> [!INDICATION]
> Dans la différence des exponentielles de $z'$, mettre en facteur l’exponentielle correspondant à la moyenne des arguments. Le signe des deux composantes de la vitesse devient alors lisible.

#### Solution

Étudions $0\le t\le 2\pi/3$. Les rotations de Q21 fournissent ensuite les deux intervalles de même longueur qui terminent la période $[0,2\pi]$. On a
$$\begin{aligned}
x(t)&=\tfrac13(2\cos t+\cos 2t),\\
y(t)&=\tfrac13(2\sin t-\sin 2t).
\end{aligned}$$
Pour les dérivées, on peut garder l’écriture complexe de Q18 :
$$\begin{aligned}
z'(t)&=\frac{2i}{3}e^{-it/2}\big(e^{3it/2}-e^{-3it/2}\big)\\
&=-\frac43 e^{-it/2}\sin(3t/2).
\end{aligned}$$
Sur l’intervalle ouvert, $\sin(3t/2)>0$. L’angle $t/2$ est entre $0$ et $\pi/3$ ; son sinus et son cosinus sont positifs. L’abscisse décroît donc strictement car $x'=-\frac43\cos(t/2)\sin(3t/2)$. L’ordonnée croît strictement car $y'=\frac43\sin(t/2)\sin(3t/2)$. Le point intermédiaire de paramètre $\pi/3$ permet de placer l’arc plutôt que de tracer la corde du triangle.

$$\begin{array}{c|ccccc}
t & 0 & ]0,\pi/3[ & \pi/3 & ]\pi/3,2\pi/3[ & 2\pi/3\\ \hline
x'(t) & 0 & - & -2\sqrt3/3 & - & 0\\
y'(t) & 0 & + & 2/3 & + & 0\\ \hline
x(t) & 1 & \searrow & 1/6 & \searrow & -1/2\\
y(t) & 0 & \nearrow & \sqrt3/6 & \nearrow & \sqrt3/2
\end{array}$$

Notons $S_j=M(t_j)$. **Tangentes.** En $S_2=(1,0)$, l’axe réel est la tangente admise. Une rotation envoie une tangente à l’arc sur la tangente à l’arc image. La droite initiale passant par $O$, ses deux images passent aussi par $O$. Celle de $S_3$ a l’angle $2\pi/3$ avec l’axe réel ; celle de $S_1$ a l’angle $-2\pi/3$. On obtient
$$\begin{aligned}
T_{S_1}&:\ y=\sqrt3\,x,\\
T_{S_2}&:\ y=0,\\
T_{S_3}&:\ y=-\sqrt3\,x.
\end{aligned}$$

**Tracé.** Partir de $S_2$ horizontalement vers la gauche, monter en passant par $(1/6,\sqrt3/6)$, puis rejoindre $S_3=(-1/2,\sqrt3/2)$ selon sa tangente. Tourner cet arc de $2\pi/3$ : on va de $S_3$ à $S_1$ en passant par $D=(-1/3,0)$, image du point intermédiaire. Une dernière rotation ferme la courbe. Le croquis représente les arcs, non les côtés rectilignes du triangle :

```text
S3
 :'.
  : '.
   :  '-.
    :    '--.
    :        '---.
     :            '----.
     :                  '------.
     D         O                '----------S2
     :                  .------'
     :            .----'
    :        .---'
    :    .--'
   :  .-'
  : .'
 :.'
S1
```

> [!PIEGE]
> En un point stationnaire, $z'$ est nul : ce n’est pas un vecteur directeur de la tangente. Pour comprendre la pointe en $S_2$, on peut vérifier près de $0$ que $x(t)-1\sim-t^2$ et $y(t)\sim t^3/3$. Les deux branches sont du même côté de $x=1$, avec une tangente horizontale commune.

### Q23
> [!INDICATION]
> La longueur dépend de la norme de la vitesse, pas de l’affixe de la vitesse. Choisir un intervalle où la valeur absolue se simplifie.

#### Solution

Le facteur $e^{-it/2}$ de Q22 est de module $1$, donc
$$|z'(t)|=\tfrac43|\sin(3t/2)|.$$
Sur $[0,2\pi/3]$, le sinus est positif ou nul. L’arc y est parcouru une seule fois par stricte monotonie de $x$. Sur $[\varepsilon,2\pi/3-\varepsilon]$ avec $0<\varepsilon<\pi/3$, la vitesse est strictement positive. La longueur de cette portion régulière s’obtient donc en intégrant $|z'|$ entre ces bornes.

Pour chacune des deux portions retranchées, on peut approcher sa longueur par des lignes polygonales inscrites. Chaque segment de la ligne polygonale a une longueur majorée par la somme des écarts absolus de ses coordonnées. Comme $x$ et $y$ sont monotones, ces écarts s’additionnent pour donner les écarts absolus entre les extrémités de la portion. Par continuité, la borne obtenue tend vers zéro avec $\varepsilon$. La longueur de l’arc complet est donc la limite des longueurs sur les intervalles tronqués. On obtient
$$\begin{aligned}
L_0&=\tfrac43\int_0^{2\pi/3}\sin(3t/2)\,\mathrm dt\\
&=\tfrac43\left[-\tfrac23\cos(3t/2)\right]_{0}^{2\pi/3}\\
&=\tfrac{16}{9}.
\end{aligned}$$
Les copies de cet arc sont dans trois secteurs distincts, sauf aux extrémités : pour le premier arc ouvert, l’affixe a une ordonnée positive et sa rotation d’angle $-2\pi/3$ a une ordonnée négative, par Q16 et Q22. L’arc est donc entre les rayons d’angles $0$ et $2\pi/3$. Les rotations conservant les distances, on compte trois fois $L_0$, soit
$$\boxed{L(\Gamma)=\frac{16}{3}}$$

## Partie III — Exponentielles de deux matrices de $\mathcal M_2(\mathbb R)$

### III.A — Étude de la matrice $A$

Une projection parallèlement à un supplémentaire conserve une composante d’un vecteur et efface l’autre. Ici les composantes sont prises sur des droites propres : on pourra donc calculer les puissances de $A$ sans multiplier de grandes matrices.

### Q24
> [!INDICATION]
> Écrire une équation cartésienne pour chacun des deux noyaux. Il restera à vérifier que les directions obtenues ne sont pas les mêmes.

#### Solution

La matrice de $f$ dans la base canonique est $\begin{pmatrix}4&-6\\1&-1\end{pmatrix}$. Pour la valeur propre $1$, les deux lignes de $A-I_2$ sont $(3,-6)$ et $(1,-2)$ : le noyau a pour équation $x=2y$. Pour la valeur propre $2$, les lignes de $A-2I_2$ sont $(2,-6)$ et $(1,-3)$ : le noyau a pour équation $x=3y$. On peut donc choisir
$$\begin{aligned}
u_1&=(2,1)\quad\text{pour }F_1,\\
u_2&=(3,1)\quad\text{pour }F_2.
\end{aligned}$$
Ces vecteurs ne sont pas colinéaires : le déterminant de leurs colonnes vaut $2-3=-1$. Ils constituent une base de $\mathbb R^2$. Cela prouve à la fois que tout vecteur se décompose sur les deux droites et que cette décomposition est unique : **$\mathbb R^2=F_1\oplus F_2$.**

### Q25
> [!INDICATION]
> Décomposer un vecteur quelconque sur $u_1,u_2$. Que garde le premier projecteur ? Et le second ?

#### Solution

Écrivons $(x,y)=a(2,1)+b(3,1)$. En identifiant les coordonnées, il vient
$$\begin{aligned}
2a+3b&=x,\\
a+b&=y.
\end{aligned}$$
La soustraction de deux fois la seconde équation à la première donne $b=x-2y$, puis $a=3y-x$. Par définition de la projection parallèlement à l’autre droite,
$$\begin{aligned}
q_1(x,y)&=(3y-x)(2,1),\\
q_2(x,y)&=(x-2y)(3,1).
\end{aligned}$$
Les coefficients de $x$ et $y$ dans les coordonnées des images donnent **les matrices dans la base canonique** :
$$\begin{aligned}
Q_1&=\begin{pmatrix}-2&6\\-1&3\end{pmatrix},\\
Q_2&=\begin{pmatrix}3&-6\\1&-2\end{pmatrix}.
\end{aligned}$$

> [!PIEGE]
> Les droites ne sont pas orthogonales. Projeter par un produit scalaire sur $u_1$ ne ferait pas disparaître, en général, la composante suivant $u_2$.

### Q26
> [!INDICATION]
> Tester les applications sur un vecteur déjà décomposé en deux composantes. Un calcul entrée par entrée n’est pas nécessaire.

#### Solution

Soit $v=w_1+w_2$ avec $w_i\in F_i$. Appliquer $q_i$ à $v$ donne $w_i$. Si l’on applique à nouveau $q_i$, rien ne change. Si l’on applique l’autre projecteur, on obtient le vecteur nul. Enfin, additionner les deux projections redonne $v$. Cela établit
$$\begin{aligned}
Q_1^2&=Q_1,\\
Q_2^2&=Q_2,\\
Q_1Q_2&=0_2,\\
Q_2Q_1&=0_2,\\
Q_1+Q_2&=I_2.
\end{aligned}$$
Pour la dernière identité, on utilise que $w_1$ et $w_2$ appartiennent aux espaces propres de valeurs respectives $1$ et $2$. Alors $f(v)=w_1+2w_2$, ce qui se traduit en matrices par
$$\boxed{A=Q_1+2Q_2}$$

> [!METHODE]
> Le calcul fournit une vérification rapide de Q25 : en soustrayant l’identité $I_2=Q_1+Q_2$ de la décomposition de $A$, on doit retrouver $Q_2=A-I_2$.

### Q27
> [!INDICATION]
> Isoler le rang $0$, puis multiplier la formule supposée au rang $k$ par la décomposition de $A$.

#### Solution

L’expression proposée au rang $0$ est $Q_1+Q_2$, qui vaut bien $I_2$. Supposons l’expression établie au rang $k$. Alors
$$\begin{aligned}
A^{k+1}&=(Q_1+2Q_2)(Q_1+2^kQ_2)\\
&=Q_1^2+2^kQ_1Q_2+2Q_2Q_1+2^{k+1}Q_2^2.
\end{aligned}$$
Les deux produits croisés disparaissent. Le premier carré se réduit à $Q_1$ et le second projecteur reçoit le coefficient $2\cdot 2^k$. On obtient la formule au rang $k+1$. Ainsi, pour tout entier naturel,
$$\boxed{A^k=Q_1+2^kQ_2}$$
On peut aussi lire la formule sur chaque droite : appliquer $A$ à répétition ne change pas une composante de $F_1$, mais multiplie par $2$ à chaque étape celle de $F_2$.

### Q28
> [!INDICATION]
> Distinguer puissances paires et impaires, puis retrouver les signes par le cycle des dérivées en $0$.

#### Solution

Le cosinus est pair et vaut $1$ en $0$ ; le sinus est impair et sa dérivée vaut $1$ en $0$. Le cycle des dérivées donne l’alternance des signes pour chaque série de Taylor. Les développements usuels sont
$$\begin{aligned}
\cos t&=\sum_{j=0}^{\infty}\frac{(-1)^jt^{2j}}{(2j)!},\\
\sin t&=\sum_{j=0}^{\infty}\frac{(-1)^jt^{2j+1}}{(2j+1)!}.
\end{aligned}$$
Ils ont **rayon de convergence infini**. On pourra les utiliser en III.B pour tout $t$ fixé, et non seulement pour $t$ petit.

### Q29
> [!INDICATION]
> Substituer l’expression de $A^k$ avant de passer à la limite. Quels sont les deux facteurs matriciels indépendants de $k$ ?

#### Solution

Dans la somme finie définissant $E_n(t)$, $Q_1$ et $Q_2$ ne dépendent pas de l’indice. Par Q27, la distributivité donne
$$E_n(t)=\left(\sum_{k=0}^n\frac{t^k}{k!}\right)Q_1+
\left(\sum_{k=0}^n\frac{(2t)^k}{k!}\right)Q_2.$$
Fixons une entrée, par exemple celle de ligne $i$ et de colonne $j$. C’est une combinaison linéaire des deux sommes scalaires, avec les coefficients fixes $(Q_1)_{ij}$ et $(Q_2)_{ij}$. Les deux sommes convergent vers $e^t$ et $e^{2t}$ par Q9. Par les règles de limite d’une somme, chacune des quatre entrées converge : c’est exactement la convergence demandée par l’énoncé. Sa limite matricielle est
$$\boxed{E(t)=e^tQ_1+e^{2t}Q_2}$$

### Q30
> [!INDICATION]
> Traiter séparément la valeur initiale, le produit et la dérivée. Pour le produit, réutiliser la table de multiplication des deux projecteurs.

#### Solution

À $t=0$, les deux exponentielles scalaires valent $1$. Leur combinaison redonne $Q_1+Q_2$, soit **$E(0)=I_2$**.

Dans $E(t)E(s)$, le seul terme portant $Q_1$ qui subsiste provient de $Q_1^2$, et de même pour $Q_2$. Il en résulte
$$\begin{aligned}
E(t)E(s)&=e^te^s Q_1+e^{2t}e^{2s}Q_2\\
&=e^{t+s}Q_1+e^{2(t+s)}Q_2\\
&=E(t+s).
\end{aligned}$$
Enfin, la formule explicite de Q29 se dérive directement, puisque les projecteurs sont constants. On trouve $E'(t)=e^tQ_1+2e^{2t}Q_2$. En multipliant la décomposition $A=Q_1+2Q_2$ par $E(t)$, on retrouve précisément cette expression. Donc **$E'(t)=AE(t)$**.

> [!METHODE]
> Une formule fermée pour la somme évite d’avoir à justifier une dérivation terme à terme de la série de matrices.

### Q31
> [!INDICATION]
> Comparer les termes de la série de Q9 et ceux dont $E_n(t)$ est la somme partielle. Que devient la puissance de l’argument ?

#### Solution

Dans la série scalaire de l’exponentielle, le terme d’ordre $k$ est la puissance $k$ de l’argument divisée par $k!$. Pour l’argument matriciel $tA$, cette puissance est $t^kA^k$, le terme d’ordre $0$ faisant intervenir l’identité. La série obtenue converge par Q29. Il est donc justifié de poser
$$\boxed{e^{tA}=\sum_{k=0}^{\infty}\frac{(tA)^k}{k!}}$$
Cette somme est $E(t)$. Q30 retrouve, pour ce même $A$, la loi d’addition des temps ainsi que l’équation différentielle attendue. En particulier, sur la droite propre de valeur $\lambda$, l’action de $E(t)$ est la multiplication par $e^{\lambda t}$.

> [!PIEGE]
> L’exponentielle d’une matrice ne s’obtient pas en prenant l’exponentielle de chacune de ses entrées. Les puissances qui interviennent sont des **puissances matricielles**.

### III.B — Étude de la matrice $B$

Cette fois, il n’est pas nécessaire de chercher des droites propres réelles. Une relation simple sur $B^2$ suffit pour que toutes les puissances s’expriment à l’aide de $I_2$ et de $B$.

### Q32
> [!INDICATION]
> Lire les deux colonnes de $B$ comme les images des vecteurs d’une base orthonormée directe. Prêter attention au sens de rotation.

#### Solution

La première colonne est $(0,1)$ : $e_1$ est envoyé sur $e_2$. La seconde colonne est $(-1,0)$ : $e_2$ est envoyé sur $-e_1$. Ce sont les images de la base canonique par un quart de tour dans le sens direct. Deux endomorphismes qui coïncident sur une base sont égaux. **$g$ est donc la rotation de centre $O$ et d’angle $+\pi/2$.**

### Q33
> [!INDICATION]
> Composer deux quarts de tour, puis décomposer l’exposant suivant sa parité.

#### Solution

Le carré de $B$ est la matrice du demi-tour, soit $B^2=-I_2$, ce que confirme le produit matriciel. Ainsi $(B^2)^n$ est un multiple scalaire de l’identité. Pour l’exposant impair, il reste à multiplier par un facteur $B$. D’où
$$\begin{aligned}
B^{2n}&=(-1)^n I_2,\\
B^{2n+1}&=(-1)^n B.
\end{aligned}$$
Au rang $n=0$, on retrouve bien $B^0=I_2$ et $B^1=B$.

### Q34
> [!INDICATION]
> Grouper séparément les termes en $I_2$ et en $B$. Pour une troncature à un indice pair, les deux groupes vont-ils jusqu’au même indice de sommation ?

> [!INDICATION]
> Si l’on étudie les troncatures paires et impaires séparément, il faut vérifier qu’elles tendent vers la même limite.

#### Solution

Fixons $t$ et notons
$$\begin{aligned}
C_m&=\sum_{j=0}^m(-1)^j\frac{t^{2j}}{(2j)!},\\
S_m&=\sum_{j=0}^m(-1)^j\frac{t^{2j+1}}{(2j+1)!}.
\end{aligned}$$
Posons aussi $S_{-1}=0$. Pour la troncature au rang $2m$, la plus grande puissance impaire présente est $2m-1$ lorsque $m\ge1$. La troncature suivante ajoute précisément le terme de degré $2m+1$. Ainsi Q33 donne
$$\begin{aligned}
R_{2m}(t)&=C_m I_2+S_{m-1}B,\\
R_{2m+1}(t)&=C_m I_2+S_m B.
\end{aligned}$$
Or $C_m\to\cos t$ et $S_m\to\sin t$ par Q28 ; décaler l’indice de ce dernier terme ne change pas sa limite. Pour chaque entrée, les sous-suites paire et impaire convergent vers la même valeur, donc la suite entière converge. Comme le coefficient de $B$ se retrouve avec un signe moins en haut à droite, les limites sont
$$\begin{aligned}
\alpha_n(t)&\longrightarrow\cos t,\\
\beta_n(t)&\longrightarrow-\sin t,\\
\gamma_n(t)&\longrightarrow\sin t,\\
\delta_n(t)&\longrightarrow\cos t.
\end{aligned}$$

### Q35
> [!INDICATION]
> Où est envoyé $e_1$ par la matrice limite ? Vérifier à l’aide de la seconde colonne que l’orientation est conservée.

#### Solution

En réunissant les quatre limites, on trouve
$$R(t)=\begin{pmatrix}\cos t&-\sin t\\ \sin t&\cos t\end{pmatrix}.$$
Les deux colonnes sont orthonormées et le déterminant vaut $1$. La première colonne fait avec $e_1$ l’angle orienté $t$ modulo $2\pi$. C’est donc **la rotation du plan de centre $O$ et d’angle $t$ modulo $2\pi$**. Si $t$ est un multiple de $2\pi$, la transformation est l’identité ; sinon, $O$ est son seul point fixe.

## Partie IV — Un système différentiel

La lettre $A$ désigne maintenant une matrice d’ordre trois. On va construire une base dans laquelle l’équation vectorielle se sépare en équations scalaires. Le retour à la base canonique sera essentiel pour exprimer la réponse en fonction de $a,b,c$.

### Q36
> [!INDICATION]
> Soustraire l’identité sur la diagonale seulement. Combien d’équations indépendantes les lignes de la matrice imposent-elles ?

#### Solution

La soustraction donne
$$A-I_3=\begin{pmatrix}-1&-1&0\\-1&-1&0\\1&1&0\end{pmatrix}.$$
Les lignes non nulles ont toutes la même direction : **le rang est $1$**. Le théorème du rang donne un noyau de dimension $2$. Plus précisément, l’unique contrainte est $x+y=0$ ; $y$ et $z$ sont libres. On a alors
$$\begin{pmatrix}x\\y\\z\end{pmatrix}
=y\begin{pmatrix}-1\\1\\0\end{pmatrix}
+z\begin{pmatrix}0\\0\\1\end{pmatrix}.$$
Cela donne les vecteurs $v_1$ et $v_2$ de l’énoncé. Ils sont indépendants puisque leurs deuxième et troisième coordonnées permettent de lire directement leurs coefficients. **Ils forment donc une base de $\ker(A-I_3)$.**

### Q37
> [!INDICATION]
> Repérer deux lignes proportionnelles, puis chercher une coordonnée qui empêche la dernière ligne de leur être proportionnelle.

#### Solution

Cette fois,
$$A+I_3=\begin{pmatrix}1&-1&0\\-1&1&0\\1&1&2\end{pmatrix}.$$
La deuxième ligne est l’opposée de la première. La dernière est indépendante de la première, car son coefficient de troisième colonne n’est pas nul. Le rang vaut donc exactement **$2$**. Le noyau est défini par
$$\begin{aligned}
x-y&=0,\\
x+y+2z&=0.
\end{aligned}$$
La première équation impose $y=x$, puis la seconde impose $z=-x$. Ainsi **$\ker(A+I_3)=\operatorname{Vect}(v_3)$** avec $v_3=(1,1,-1)$.

### Q38
> [!INDICATION]
> Un vecteur commun aux deux noyaux serait transformé de deux façons par $A$. En déduire la dimension de la somme.

#### Solution

Si $u$ appartient aux deux noyaux, on a à la fois $Au=u$ et $Au=-u$. Alors $2u=0$, d’où $u=0$. La somme des deux sous-espaces est directe. Sa dimension est la somme des dimensions obtenues en Q36 et Q37, soit $2+1=3$ : c’est donc tout $\mathbb R^3$. En réunissant les bases de ces deux sous-espaces, on obtient **la base $(v_1,v_2,v_3)$ de $\mathbb R^3$**.

### Q39
> [!INDICATION]
> Placer les vecteurs propres en colonnes et associer à chaque colonne la valeur propre de même rang sur la diagonale.

#### Solution

Les vecteurs $v_1,v_2$ sont fixés par $A$ et $v_3$ est changé en son opposé. La matrice exprimant les coordonnées propres dans la base canonique et la matrice diagonale correspondante sont
$$\begin{aligned}
P&=\begin{pmatrix}-1&0&1\\1&0&1\\0&1&-1\end{pmatrix},\\
D&=\begin{pmatrix}1&0&0\\0&1&0\\0&0&-1\end{pmatrix}.
\end{aligned}$$
Les colonnes de $P$ forment une base d’après Q38, donc $P$ est inversible. Les colonnes de $AP$ sont $v_1,v_2,-v_3$, exactement celles de $PD$. En multipliant par $P^{-1}$ à droite, on conclut :
$$\boxed{A=PDP^{-1}}$$

> [!METHODE]
> Pour contrôler le sens d’une formule de changement de base, écrire $AP=PD$. Les deux membres se vérifient colonne par colonne, sans calculer d’inverse.

### Q40
> [!INDICATION]
> Dériver $X=PY$ en remarquant que $P$ est constante. Dans le nouveau système, chaque coordonnée doit évoluer indépendamment des deux autres.

#### Solution

Comme $P$ est constante, $X'=PY'$. L’équation $X'=AX$ équivaut donc à $PY'=APY$. En utilisant $AP=PD$ puis l’inversibilité de $P$, on obtient $Y'=DY$. Cela donne les trois équations
$$\begin{aligned}
y_1'&=y_1,\\
y_2'&=y_2,\\
y_3'&=-y_3.
\end{aligned}$$
Les deux premières coordonnées sont des multiples indépendants de $e^t$ et la troisième un multiple de $e^{-t}$. Revenir à la base canonique consiste à utiliser ces coordonnées comme coefficients des colonnes de $P$. **Toutes les solutions** sont ainsi
$$\boxed{X(t)=\lambda e^t v_1+\mu e^t v_2+\nu e^{-t}v_3}$$
où $\lambda,\mu,\nu$ sont arbitraires dans $\mathbb R$. En coordonnées canoniques, cette formule s’écrit
$$X(t)=\begin{pmatrix}
-\lambda e^t+\nu e^{-t}\\
\lambda e^t+\nu e^{-t}\\
\mu e^t-\nu e^{-t}
\end{pmatrix}.$$
L’équivalence des systèmes assure que l’on n’a perdu aucune solution dans le changement de base.

### Q41
> [!INDICATION]
> Au temps $0$, les constantes de Q40 sont les coordonnées du vecteur initial dans quelle base ? Identifier ces constantes à partir des trois coordonnées canoniques.

> [!INDICATION]
> Une fois les constantes remplacées, regrouper dans chaque composante de $X(t)$ le coefficient de $a$, celui de $b$ et celui de $c$. Ils forment une ligne de la matrice cherchée.

#### Solution

En évaluant l’expression de Q40 en $0$, on obtient
$$\begin{aligned}
-\lambda+\nu&=a,\\
\lambda+\nu&=b,\\
\mu-\nu&=c.
\end{aligned}$$
La somme des deux premières équations isole $\nu$, leur différence isole $\lambda$. La dernière fournit ensuite $\mu$ :
$$\begin{aligned}
\nu&=(a+b)/2,\\
\lambda&=(b-a)/2,\\
\mu&=c+(a+b)/2.
\end{aligned}$$
Par exemple, la troisième coordonnée de $X(t)$ vaut désormais $ce^t+(a+b)(e^t-e^{-t})/2$. En regroupant de même les coefficients dans les deux premières, on obtient **$X(t)=M(t)X(0)$ pour tout $t\in\mathbb R$**, avec
$$M(t)=\frac12\begin{pmatrix}
e^t+e^{-t}&e^{-t}-e^t&0\\
e^{-t}-e^t&e^t+e^{-t}&0\\
e^t-e^{-t}&e^t-e^{-t}&2e^t
\end{pmatrix}.$$

> [!METHODE]
> Deux contrôles sont particulièrement utiles. En $t=0$, on doit retrouver l’identité, quelle que soit la donnée initiale. En dérivant en $0$, on doit retrouver $A$, car $X'(0)=AX(0)$. Les différences d’exponentielles en dernière ligne ont ainsi le signe opposé à celles des deux premières lignes.

La forme non développée explique aussi le calcul : $P^{-1}$ décompose le vecteur initial en coordonnées propres, la diagonale le fait évoluer, et $P$ le recompose. Cela donne directement
$$M(t)=P\operatorname{diag}(e^t,e^t,e^{-t})P^{-1}.$$

## Bilan

- **Équation fonctionnelle :** chercher des arguments dont la somme est connue, puis exploiter la dérivabilité. Ici, la valeur en $0$ fixe le facteur multiplicatif et celle en $1$ fixe le taux de croissance.
- **Probabilités :** la loi à effectif fixé et la loi finale ne sont pas les mêmes. Le passage de la binomiale conditionnelle à la loi de Poisson se fait en sommant sur les arrivées et en reconnaissant la série exponentielle.
- **Courbe paramétrée :** une identité sur $z$ réduit le domaine de tracé ; une factorisation de $z'$ donne à la fois les variations et la vitesse. La tangente et la longueur ne se déduisent pas de la même opération sur $z'$.
- **Matrices :** avant de sommer des puissances, chercher ce qui se reproduit d’une puissance à l’autre. Pour $A$ en dimension deux, ce sont les projecteurs propres ; pour $B$, ce sont l’identité et le quart de tour.
- **Système différentiel :** les constantes d’intégration sont d’abord des coordonnées dans la base propre. Pour obtenir la matrice agissant sur les données canoniques, il faut effectuer les deux changements de base, dans le bon ordre.
