# X-ENS PC — Physique B 2012 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures, sans calculatrice. Elle demande un chiffre significatif pour les applications numériques. Le fil conducteur est la réponse d'une charge liée à un champ électrique harmonique. Les trois parties peuvent se traiter indépendamment en reprenant les définitions communes du sujet.

- La partie I (Q1 à Q3) construit le modèle linéaire à partir du théorème de Gauss, de la force de Lorentz et de l'oscillateur forcé. Elle introduit la susceptibilité, grandeur qui relie le champ à la polarisation.
- La partie II (Q4 à Q15) fait apparaître la rectification et le deuxième harmonique par un calcul de perturbation. L'étude de l'accord de phase et du vecteur de Poynting conduit ensuite à un rendement de conversion.
- La partie III (Q16 à Q25) étudie la variation de l'indice avec l'intensité. La comparaison entre diffraction et réflexion totale donne un seuil d'autofocalisation.

Les ordres de grandeur de Q4 et Q5, le bilan énergétique de Q10 et la comparaison d'angles de Q22 à Q25 sont accessibles avec peu de calculs. Q8, Q9 et Q17 demandent de tenir les facteurs numériques et les conventions de phase jusqu'au bout. Cherchez chaque question avant d'ouvrir l'indication, puis reprenez le calcul avec la piste proposée.

## Partie I — Un modèle de susceptibilité électronique en réponse linéaire

**Rappel de cours.** Dans une distribution sphérique, le flux du champ à travers une sphère ne dépend que de la charge qu'elle enferme. Le champ est radial et son module est constant sur cette sphère. Pour un dipôle globalement neutre, le moment vaut la charge positive multipliée par le vecteur du barycentre négatif vers le barycentre positif. La polarisation est une densité volumique de moments dipolaires.

### Q1

> [!INDICATION]
> Calculez d'abord le champ du nuage au point où se trouve le noyau. Quelle charge est contenue à l'intérieur d'une sphère de rayon $|\vec r|$ centrée sur le nuage ?

> [!INDICATION]
> Passez de la force sur le noyau à celle sur le nuage par action et réaction, puis identifiez la raideur de l'oscillateur.

#### Solution

**a)** Soit $C$ le centre du nuage et $O$ le noyau. Pour $|\vec r|<a$, le théorème de Gauss appliqué à une sphère de centre $C$ et de rayon $CO$ donne le champ du nuage au noyau, en utilisant $\overrightarrow{CO}=-\vec r$.

$$
\vec E_{\mathrm{nuage}}(O)=\frac{e}{4\pi\varepsilon_0a^3}\vec r
$$

La force exercée par le noyau sur le nuage est l'opposée de la force $e\vec E_{\mathrm{nuage}}(O)$.

$$
\boxed{\vec F=-\frac{e^2}{4\pi\varepsilon_0a^3}\vec r}
$$

**b)** En identifiant le coefficient de rappel à $m_e\omega_0^2$, on obtient

$$
\boxed{\omega_0=\sqrt{\frac{e^2}{4\pi\varepsilon_0 m_e a^3}}}
$$

La force s'écrit alors $\vec F=-m_e\omega_0^2\vec r$.

Pour un rayon atomique de l'ordre de $10^{-10}\,\mathrm m$, cela donne

$$
\omega_0\simeq 2\times10^{16}\,\mathrm{rad\,s^{-1}}
$$

**c)** Avec l'origine de l'énergie potentielle en $\vec r=\vec 0$, l'intégration de $\vec F=-\vec\nabla W_2$ donne

$$
\boxed{W_2(r)=\frac12 m_e\omega_0^2r^2}
$$

Ici $r=\|\vec r\|$.

**d)** En l'absence de l'onde, chaque composante de $\vec r$ obéit à l'équation de l'oscillateur harmonique. **$\omega_0$ est la pulsation propre des oscillations du nuage autour du noyau.**

> [!METHODE]
> Pour une boule uniforme, la charge enfermée varie comme le cube du rayon de Gauss et la surface de cette sphère varie comme son carré. Leur quotient explique le champ intérieur proportionnel à la distance au centre.

### Q2

> [!INDICATION]
> Comparez l'échelle du nuage à la longueur d'onde. Comparez ensuite les deux termes de la force de Lorentz en utilisant la relation entre les amplitudes d'une onde plane.

#### Solution

**a)** On traite l'électron classiquement, avec un mouvement non relativiste. Dans l'approximation dipolaire, $ka\ll1$ et $k|\vec r|\ll1$, de sorte que l'onde est prise uniforme sur le nuage à la position $x_\ast$ du noyau. Le terme magnétique de la force de Lorentz est négligeable si $|\dot{\vec r}|B_0\ll E_0$, soit $|\dot{\vec r}|\ll\omega/k$ pour l'onde considérée. Le noyau est fixe et les effets dissipatifs sont négligés.

**b)** L'intégrale de la force électrique sur le nuage se réduit au produit de sa charge totale par le champ.

$$
\boxed{\vec F_{\mathrm{EM}}=-eE_0\cos(\omega t-kx_\ast)\vec u_y}
$$

> [!PIEGE]
> Les deux approximations vérifient des conditions différentes. L'approximation dipolaire contrôle la variation spatiale du champ. La comparaison des forces électrique et magnétique porte sur la vitesse du déplacement de la charge.

### Q3

> [!INDICATION]
> Cherchez une solution particulière à la pulsation du forçage, puis reliez le déplacement de la charge négative au moment dipolaire.

> [!INDICATION]
> Pour le tracé, étudiez séparément les deux intervalles de fréquence de part et d'autre du zéro du dénominateur.

#### Solution

**a)** Le régime forcé harmonique est la solution particulière de $\ddot{\vec r}+\omega_0^2\vec r=-(e/m_e)\vec E$. Le champ ne force que le déplacement selon $\vec u_y$. En cherchant une réponse proportionnelle au champ à $\omega\ne\omega_0$, la dérivée seconde de cette solution vaut $-\omega^2\vec r$. L'inertie et la force de rappel sont ainsi ramenées à une multiplication par $\omega_0^2-\omega^2$.

$$
\boxed{\vec r=-\frac{e}{m_e(\omega_0^2-\omega^2)}\vec E}
$$

**b)** Le moment dipolaire élémentaire vaut $-e\vec r$. La polarisation est donc

$$
\boxed{\vec P=\frac{Ne^2}{m_e(\omega_0^2-\omega^2)}\vec E}
$$

**c)** La comparaison avec $\vec P=\varepsilon_0\chi_L\vec E$ donne

$$
\chi_L(\omega)=\frac{\omega_p^2}{\omega_0^2-\omega^2}
$$

$$
\boxed{\chi_L(\omega)=\frac{\chi_0}{1-(\omega/\omega_0)^2}}
$$

Les deux branches sont séparées par l'asymptote verticale $\omega=\omega_0$.

| Domaine en $\omega$ | Allure de $\chi_L$ |
| --- | --- |
| De $0$ à $\omega_0$ | Part de $\chi_0$ avec une tangente horizontale et croît vers $+\infty$. |
| Au-delà de $\omega_0$ | Croît depuis $-\infty$ vers $0^-$, avec $\chi_L\sim-\omega_p^2/\omega^2$. |

Le signe donne une polarisation en phase avec le champ en dessous de $\omega_0$, en opposition de phase au-dessus. À $\omega_0$, l'oscillateur sans amortissement a une réponse résonante croissante en temps et le régime harmonique borné cesse d'exister.

**d)** En reportant l'expression de $\omega_0$ dans $\chi_0=\omega_p^2/\omega_0^2$, on obtient

$$
\boxed{\chi_0=4\pi Na^3}
$$

À raison d'un électron effectif par atome, un espacement de quelques ångströms dans un solide dense donne par exemple $N\sim 10^{29}\,\mathrm{m^{-3}}$. Avec $a\sim 10^{-10}\,\mathrm m$, on obtient $\chi_0\sim1$. La relation $\varepsilon_r(0)=1+\chi_0$ donne bien une permittivité relative de l'ordre de quelques unités.

> [!PIEGE]
> Sans amortissement, les oscillations libres à $\omega_0$ persistent si les conditions initiales les excitent. Le régime sinusoïdal forcé demandé est obtenu en sélectionnant la solution particulière. À la résonance, essayer une amplitude constante devant $\cos(\omega t)$ ne peut pas équilibrer le forçage.

## Partie II — Effet non linéaire d'ordre deux – Doublement de fréquence

**Rappel de cours.** Une non-linéarité change le spectre d'un signal. Au carré, une sinusoïde contient une composante continue et une composante de pulsation double. Dans un calcul perturbatif, un terme déjà multiplié par le petit paramètre se calcule avec la solution d'ordre zéro. Pour la propagation, la moyenne du vecteur de Poynting donne la puissance traversant une surface unité perpendiculaire à la propagation.

### II.A — Ordres de grandeur

### Q4

> [!INDICATION]
> Évaluez le champ coulombien d'une charge élémentaire à la distance caractéristique du modèle atomique.

#### Solution

Le champ de cohésion est de l'ordre du champ d'une charge élémentaire à la distance atomique $a$.

$$
E^\star\sim\frac{e}{4\pi\varepsilon_0a^2}
$$

$$
\boxed{E^\star\sim10^{11}\,\mathrm{V\,m^{-1}}}
$$

### Q5

> [!INDICATION]
> Transformez la puissance divisée par la surface en amplitude électrique à l'aide du flux moyen d'une onde plane. Convertissez les micromètres carrés avant de prendre la racine carrée.

#### Solution

Pour une puissance de crête $\mathcal P$ répartie sur la surface $S$, l'intensité moyenne sur la période optique vaut $\mathcal P/S$.

$$
I=10^{14}\,\mathrm{W\,m^{-2}}
$$

En assimilant le faisceau incident à une onde dans l'air, cette intensité vaut $\varepsilon_0 cE_0^2/2$. Il vient

$$
E_0=\sqrt{\frac{2\mathcal P}{\varepsilon_0 c S}}
$$

$$
E_0\simeq3\times10^{8}\,\mathrm{V\,m^{-1}}
$$

Le seuil indiqué est de l'ordre de $10^8\,\mathrm{V\,m^{-1}}$. **Le champ est assez intense pour rendre ces effets observables à l'ordre de grandeur près.**

> [!METHODE]
> La puissance de crête du laser décrit l'enveloppe de l'impulsion. L'intensité ici est moyennée sur une période optique à l'intérieur de cette impulsion. Le facteur $1/2$ vient de la moyenne de $\cos^2$ sur cette période.

### II.B — Composantes de la polarisation

### Q6

> [!INDICATION]
> Imaginez les deux configurations où le même nuage sphérique est déplacé de $r$ et de $-r$. Une transformation géométrique les relie. Que préserve-t-elle ?

#### Solution

**Le terme cubique est incompatible avec la symétrie du modèle de Q1.** Renverser le déplacement du nuage sphérique laisse inchangée l'énergie d'interaction, donc $W(-r)=W(r)$. De plus, pour la boule rigide uniforme, la force reste exactement linéaire tant que le noyau est à l'intérieur.

> [!METHODE]
> Vérifiez la symétrie avant de développer un potentiel. L'invariance par renversement du déplacement élimine tous ses termes impairs. Elle laisse possibles des corrections quartiques, qui donnent des forces cubiques comme en partie III.

### Q7

> [!INDICATION]
> Calculez la force d'interaction en dérivant tout le potentiel (4). À la position $x=0$, simplifiez la phase de la force électrique.

#### Solution

À $x=0$, la force électrique vaut $qE_0\cos(\omega t)$. La force de rappel est $-\mathrm dW_3/\mathrm dr$. En divisant le PFD par $m$, on obtient

$$
\boxed{\ddot r+\omega_0^2r+\frac{3\alpha\omega_0^2}{2L}r^2=\frac{qE_0}{m}\cos(\omega t)}
$$

### Q8

> [!INDICATION]
> Commencez par identifier la réponse linéaire. Au premier ordre, décomposez le carré de cette réponse à l'aide du formulaire et isolez les deux contributions de pulsations différentes.

> [!INDICATION]
> Pour la polarisation, réexprimez chaque occurrence de $a_1$ à partir du terme linéaire. En étudiant les dénominateurs, repérez quelle fréquence agit sur le forçage et quelle fréquence agit sur la réponse au deuxième harmonique.

> [!INDICATION]
> Pour la loi de Miller, comparez le facteur qui porte la résonance du deuxième harmonique à la susceptibilité linéaire évaluée à cette pulsation.

#### Solution

**a)** Le facteur $\alpha$ qui multiplie $r^2$ permet d'y remplacer $r$ par $a_1\cos(\omega t)$ à l'ordre retenu. Après substitution de (5) et linéarisation de $\cos^2(\omega t)$, le PFD devient, au premier ordre en $\alpha$,

$$
(\omega_0^2-\omega^2)a_1\cos(\omega t)+\alpha\left[\omega_0^2a_0+(\omega_0^2-4\omega^2)a_2\cos(2\omega t)+\frac{3\omega_0^2a_1^2}{4L}\bigl(1+\cos(2\omega t)\bigr)\right]=\frac{qE_0}{m}\cos(\omega t)
$$

**b)** L'identification du fondamental à l'ordre zéro donne

$$
\boxed{a_1=\frac{qE_0}{m(\omega_0^2-\omega^2)}}
$$

À l'ordre un, le décalage constant ne produit aucune accélération. Le terme à $2\omega$ produit une accélération proportionnelle à $-4\omega^2$. Cette différence explique pourquoi le même forçage, issu de la décomposition de $\cos^2$, est divisé par deux coefficients distincts.

$$
\boxed{a_0=-\frac{3a_1^2}{4L}}
$$

$$
\boxed{a_2=-\frac{3\omega_0^2a_1^2}{4L(\omega_0^2-4\omega^2)}}
$$

**c)** Pour $\alpha>0$ et deux déplacements opposés de même module, le potentiel est plus bas du côté $r<0$. Le terme quadratique de la force est dirigé vers les $r$ négatifs des deux côtés de l'équilibre. **Le déplacement moyen $\alpha a_0$ est donc négatif** pour un champ non nul.

**d)** On a $P=Nqr$. Le terme au fondamental est déterminé par $Nqa_1=\varepsilon_0\chi_L E_0$. En reportant cette identité dans les termes proportionnels à $a_1^2$, on obtient

$$
\boxed{P(t)=\varepsilon_0\chi_L E_0\cos(\omega t)-\frac{3\alpha(\varepsilon_0\chi_L E_0)^2}{4P^\star}\bigl[1+H\cos(2\omega t)\bigr]}
$$

$$
\boxed{\chi_L(\omega)=\frac{\omega_p^2}{\omega_0^2-\omega^2}}
$$

$$
\boxed{P^\star=NqL}
$$

$$
\boxed{H=\frac{\omega_0^2}{\omega_0^2-4\omega^2}}
$$

Le coefficient $P^\star$ garde le signe de $q$ dans la convention choisie.

**e)** Pour $u=\omega/\omega_0$ et à $E_0$ fixé, l'amplitude est proportionnelle à

$$
\frac{1}{(1-u^2)^2|1-4u^2|}
$$

Pour déterminer le sens de variation, on peut dériver le logarithme de l'amplitude. Pour $u>0$ hors résonance, sa dérivée est proportionnelle à $(1-2u^2)/[(1-u^2)(1-4u^2)]$ avec un facteur positif. Le minimum entre les deux pôles vaut quatre fois l'amplitude extrapolée à fréquence nulle.

| Domaine en $u$ | Évolution de $\lvert P_{2\omega}\rvert$ |
| --- | --- |
| De $0$ à $1/2$ | Croît depuis une limite finie vers $+\infty$. |
| De $1/2$ à $1/\sqrt 2$ | Décroît depuis $+\infty$ vers un minimum. |
| De $1/\sqrt 2$ à $1$ | Croît de ce minimum vers $+\infty$. |
| Au-delà de $1$ | Décroît depuis $+\infty$ vers zéro en $\omega^{-6}$. |

Le pôle simple à $\omega_0/2$ correspond à la résonance du deuxième harmonique. Le coefficient algébrique de $\cos(2\omega t)$ change de signe en franchissant ce pôle. Le pôle double à $\omega_0$ provient du carré de la réponse résonante au fondamental. Les pics divergents signalent la perte de validité du développement perturbatif sans amortissement près des résonances.

**f)** On peut estimer la polarisation au deuxième harmonique d'un matériau à partir de mesures de ses susceptibilités linéaires à $\omega$ et $2\omega$, en empruntant $\Delta$ à un matériau étalon. Pour identifier $\Delta$, on reconnaît dans le dénominateur de $H$ celui de $\chi_L(2\omega)$.

$$
H=\frac{\chi_L(2\omega)}{\chi_L(0)}
$$

L'identification dans (7) donne, pour le coefficient algébrique,

$$
\boxed{\Delta=-\frac{3\alpha}{4NqL\,\chi_L(0)}}
$$

**g)** En sortie, on attend **une raie verte au deuxième harmonique**, de longueur d'onde dans le vide $\lambda/2$. La raie obtenue à partir de la valeur nominale du laser est à $532\,\mathrm{nm}$, soit $5\times10^2\,\mathrm{nm}$ à un chiffre significatif. Le fondamental infrarouge subsiste si la conversion est partielle. L'observation d'une raie verte intense suppose notamment un accord de phase suffisant.

> [!PIEGE]
> Distinguez le coefficient algébrique d'un harmonique de son amplitude positive. Un coefficient négatif représente ici un déphasage de $\pi$ relativement au cosinus choisi. Les deux pôles du modèle indiquent où le calcul à faible correction devient inadapté.

### II.C — Intensité de l'onde de fréquence double

### Q9

> [!INDICATION]
> Trouvez la composante magnétique avec la loi de Faraday. Séparez dans la dérivée spatiale la partie qui vient de la phase et celle qui vient de la variation de l'enveloppe.

> [!INDICATION]
> Dans le produit de Poynting, quels termes donnent une moyenne non nulle sur une période du fondamental ?

#### Solution

Posons $\varphi=\omega t-kx$ et $n=\sqrt{\varepsilon_r}$. La loi de Faraday donne $\partial_t B_z=-\partial_x E_y$. Pour le fondamental et le deuxième harmonique, elle conduit respectivement à

$$
B_1(x,t)=\frac{k}{\omega}E_1(x)\cos\varphi-\frac{E_1'(x)}{\omega}\sin\varphi
$$

$$
B_2(x,t)=\frac{k}{\omega}E_2(x)\sin(2\varphi)+\frac{E_2'(x)}{2\omega}\cos(2\varphi)
$$

Dans $\vec E\times\vec B/\mu_0$, les termes en quadrature et les produits entre deux harmoniques distincts ont une moyenne nulle sur la période du fondamental. Comme $k/\omega=n/c$, les composantes moyennes suivant $+\vec u_x$ sont

$$
\boxed{R_1(x)=\frac{n\varepsilon_0 c}{2}E_1(x)^2}
$$

$$
\boxed{R_2(x)=\frac{n\varepsilon_0 c}{2}E_2(x)^2}
$$

> [!METHODE]
> Deux sinusoïdes de pulsations entières différentes sont orthogonales lorsqu'on les moyenne sur la période commune. Pour une pulsation donnée, une composante en sinus et l'autre en cosinus donnent aussi un produit de moyenne nulle.

### Q10

> [!INDICATION]
> Transformez les deux équations du premier ordre en équations sur les carrés des amplitudes, les grandeurs qui interviennent dans les flux. Testez leur somme.

#### Solution

En multipliant les deux équations (11) respectivement par $2E_1$ et $2E_2$, puis en les additionnant, les termes non linéaires s'annulent.

$$
\frac{\mathrm d}{\mathrm dx}\bigl(E_1^2+E_2^2\bigr)=0
$$

Les deux flux ont le même coefficient de proportionnalité dans Q9. **Le flux moyen total $R_1+R_2$ est conservé.** Si seul le fondamental entre dans le cristal, l'énergie qui apparaît au deuxième harmonique est prélevée sur le fondamental.

> [!METHODE]
> Le bilan stationnaire concerne un flux à travers une section du cristal. Grâce à l'accord de phase, les deux ondes partagent le même indice dans le modèle et les carrés de leurs amplitudes se pondèrent de la même façon.

### Q11

> [!INDICATION]
> Évaluez au bord d'entrée la quantité conservée à la question précédente. Employez-la pour éliminer $E_1^2$ de la dérivée de $E_2$.

#### Solution

Le faisceau incident fournit le fondamental seul. On prend $E_1(0)=E_0$ et $E_2(0)=0$ pour les champs progressifs dans le cristal. L'invariant de Q10 donne $E_1^2=E_0^2-E_2^2$. La seconde équation (11) devient

$$
\boxed{\frac{\mathrm d E_2}{\mathrm dx}=K(E_0^2-E_2^2)}
$$

### Q12

> [!INDICATION]
> Normalisez l'amplitude inconnue par le champ d'entrée, puis séparez les variables. Cherchez dans le formulaire une primitive adaptée.

#### Solution

On pose $u=E_2/E_0$ avec $E_0>0$. En séparant les variables et en intégrant depuis l'entrée,

$$
\operatorname{argth}\bigl(u(x)\bigr)=KE_0x
$$

D'où

$$
\boxed{E_2(b)=E_0\tanh(KbE_0)}
$$

> [!PIEGE]
> Une croissance linéaire de $E_2$ avec l'épaisseur s'obtient à faible conversion, quand $E_1$ change peu. La solution hyperbolique tient compte de l'appauvrissement du fondamental au cours de la propagation.

### Q13

> [!INDICATION]
> Exprimez le quotient des flux à l'aide de l'amplitude trouvée. Pour représenter la courbe, cherchez la limite à grand argument et le premier terme du développement à l'origine.

#### Solution

À l'aide de Q9 et Q12, on obtient

$$
\boxed{\frac{R_2(b)}{R_1(0)}=\tanh^2(KbE_0)}
$$

Pour $s=KbE_0$, la courbe du rendement est paire. La branche positive a l'allure suivante.

| $s$ | $0$ | $s\ll1$, $s>0$ | $1$ | $s\to+\infty$ |
| --- | --- | --- | --- | --- |
| $\tanh^2 s$ | $0$ | Croît comme $s^2$. | Environ $0{,}6$. | Tend vers $1$ par valeurs inférieures. |

**La conversion tend vers la totalité de la puissance incidente** lorsque $|s|\gg1$, dans ce modèle sans pertes et avec accord de phase.

### Q14

> [!INDICATION]
> Calculez d'abord le flux à l'entrée du cristal, puis l'amplitude correspondante. Exprimez le coefficient de couplage à l'aide de la longueur d'onde dans le vide.

> [!INDICATION]
> Une fois l'argument sans dimension estimé, choisissez entre la formule hyperbolique et son développement à faible conversion.

#### Solution

En prenant l'intensité transmise à l'entrée du cristal égale à la puissance de crête divisée par la section, on trouve

$$
R_1(0)=\frac{\mathcal P}{S}
$$

$$
R_1(0)\simeq5\times10^{11}\,\mathrm{W\,m^{-2}}
$$

Le champ et le coefficient de couplage se déduisent de Q9 et de la définition de $K$, avec $\lambda_{\mathrm{vide}}$ la longueur d'onde dans le vide.

$$
E_0=\sqrt{\frac{2\mathcal P}{S\varepsilon_0 c\sqrt{\varepsilon_r}}}
$$

$$
K=\frac{2\pi D}{\lambda_{\mathrm{vide}}\sqrt{\varepsilon_r}}
$$

On peut réunir les données dans l'argument à évaluer.

$$
KbE_0=\frac{2\pi bD}{\lambda_{\mathrm{vide}}}\sqrt{\frac{2\mathcal P}{S\varepsilon_0 c\,\varepsilon_r^{3/2}}}
$$

L'argument est de l'ordre de $10^{-1}$, ce qui autorise $\tanh(KbE_0)\simeq KbE_0$. Dans ce domaine, la conversion est quadratique en épaisseur et proportionnelle à l'intensité d'entrée. En gardant les chiffres de garde jusqu'au carré,

$$
\boxed{\frac{R_2(b)}{R_1(0)}\simeq2\times10^{-2}}
$$

> [!METHODE]
> Vérifiez que $K$ est en $\mathrm{V^{-1}}$ et que $bE_0$ est en volts. Gardez des chiffres de garde jusqu'au calcul du rendement. Mettre au carré un argument déjà arrondi peut changer le chiffre significatif retenu.

### Q15

> [!INDICATION]
> Lisez une longueur de variation dans l'argument de la fonction trouvée à Q12. Comparez l'inverse de son carré au carré du nombre d'onde.

> [!INDICATION]
> Pour vérifier la comparaison même près de l'entrée, différenciez l'équation sur $E_2'$ pour faire apparaître un facteur $E_2$ dans $E_2''$.

#### Solution

L'argument de $\tanh(KE_0x)$ définit la longueur de variation de $E_2$.

$$
\ell=\frac{1}{|K|E_0}
$$

$$
\ell\simeq3\times10^{-2}\,\mathrm m
$$

En dérivant l'équation de Q11,

$$
E_2''=-2K^2(E_0^2-E_2^2)E_2
$$

Ainsi $|E_2''|\le 2|E_2|/\ell^2$. En dérivant $E_1'=-K E_1E_2$, on obtient

$$
E_1''=K^2(2E_2^2-E_0^2)E_1
$$

Il s'ensuit que $|E_1''|\le |E_1|/\ell^2$. Le majorant commun du rapport des courbures aux termes $k^2|E_i|$, avec $k=2\pi\sqrt{\varepsilon_r}/\lambda_{\mathrm{vide}}$, vaut

$$
\frac{2}{(k\ell)^2}\simeq2\times10^{-11}
$$

**L'approximation des amplitudes lentement variables est vérifiée.** À l'entrée, $E_2$ et $E_2''$ s'annulent ensemble et le rapport se comprend par continuité.

> [!METHODE]
> Le paramètre de comparaison est $k\ell$. Il mesure combien de radians de phase s'accumulent sur la distance typique d'évolution de l'amplitude. Une très grande valeur sépare bien l'échelle de variation de la porteuse de celle de l'enveloppe.

## Partie III — Effet non linéaire d'ordre trois – Effet Kerr optique

**Rappel de cours.** Un potentiel pair donne une force impaire. Le cube d'une cosinusoïde contient le fondamental et son troisième harmonique. La correction au fondamental suffit à rendre l'indice dépendant de l'intensité. Dans la dernière sous-partie, on emploie deux descriptions du même faisceau. La diffraction fixe sa divergence angulaire et l'optique géométrique indique quels rayons restent confinés.

### III.A — Effet Kerr

### Q16

> [!INDICATION]
> Dérivez la correction quartique à $W_2$ en surveillant le signe de la force de rappel. Que devient la contribution de cette correction lorsque $r$ change de signe ?

#### Solution

La force d'interaction est l'opposée de la dérivée de $W_4$ et le champ en $x=0$ vaut $E_0\cos(\omega t)$. Le PFD donne

$$
\boxed{\ddot r+\omega_0^2r-\frac{2\alpha\omega_0^2}{L^2}r^3=\frac{qE_0}{m}\cos(\omega t)}
$$

### Q17

> [!INDICATION]
> Au premier ordre en $\alpha$, évaluez le terme cubique avec le déplacement d'ordre zéro. Décomposez ensuite $\cos^3(\omega t)$ et identifiez séparément les amplitudes forcées.

#### Solution

À l'ordre zéro, l'identification au fondamental donne

$$
\boxed{a_1=\frac{qE_0}{m(\omega_0^2-\omega^2)}}
$$

À l'ordre un, on remplace $r^3$ par $a_1^3\cos^3(\omega t)$ dans le terme anharmonique. En utilisant $4\cos^3(\omega t)=3\cos(\omega t)+\cos(3\omega t)$, on identifie les deux harmoniques.

$$
\boxed{b_1=\frac{3\omega_0^2a_1^3}{2L^2(\omega_0^2-\omega^2)}}
$$

$$
\boxed{b_3=\frac{\omega_0^2a_1^3}{2L^2(\omega_0^2-9\omega^2)}}
$$

Ces expressions valent hors des résonances $\omega=\omega_0$ et $3\omega=\omega_0$.

> [!PIEGE]
> La correction à la pulsation d'excitation se combine avec la réponse d'ordre zéro. Elle doit être conservée même si l'on écarte ensuite le troisième harmonique pour calculer l'indice.

### Q18

> [!INDICATION]
> Regroupez dans $Nqr$ les deux termes qui oscillent à la pulsation incidente. Factorisez le coefficient linéaire et restituez la phase au point d'abscisse $x$.

#### Solution

Au fondamental, on rétablit la phase locale $\omega t-kx$. Avec $P=Nqr$, on obtient

$$
P_\omega(x,t)=Nq(a_1+\alpha b_1)\cos(\omega t-kx)
$$

Puisque $Nqa_1=\varepsilon_0\chi_L E_0$, le résultat s'écrit

$$
\boxed{P_\omega(x,t)=\varepsilon_0\chi_L(1+\alpha\beta)E(x,t)}
$$

$$
\boxed{\chi_L(\omega)=\frac{\omega_p^2}{\omega_0^2-\omega^2}}
$$

Le rapport $b_1/a_1$ donne

$$
\boxed{\beta=\frac{3\omega_0^2}{2(\omega_0^2-\omega^2)}\left(\frac{\varepsilon_0\chi_L E_0}{NqL}\right)^2}
$$

La susceptibilité au fondamental varie donc avec $E_0^2$ à cet ordre.

> [!METHODE]
> Les deux formes du résultat sont utiles. Microscopiquement, la correction vient du rapport $b_1/a_1$. Macroscopiquement, son écriture en fonction de $E_0$ permet de lire directement la dépendance de la susceptibilité à l'intensité.

### Q19

> [!INDICATION]
> Factorisez $n_L^2$ dans l'expression de $n^2$, puis développez la racine au premier ordre. Quel est le petit paramètre qui entre dans cette racine ?

#### Solution

Avec $n_L^2=1+\chi_L$, l'indice vérifie $n^2=n_L^2+\alpha\beta\chi_L$. Le développement de la racine carrée, pour $|\alpha\beta\chi_L/n_L^2|\ll1$, donne

$$
\boxed{\delta\simeq\frac{\alpha\beta\chi_L}{2n_L^2}}
$$

> [!PIEGE]
> Le passage de $n^2$ à $n$ introduit à la fois un facteur $1/2$ et une division par l'indice linéaire. Pour l'écart relatif, on divise une seconde fois par $n_L$.

### Q20

> [!INDICATION]
> Le flux moyen d'une onde plane est quadratique en amplitude. Déterminez quel indice il faut utiliser dans ce flux lorsqu'on calcule seulement la première correction Kerr.

#### Solution

Pour une onde plane monochromatique dans le milieu non magnétique, la moyenne du flux de Poynting vaut $\varepsilon_0 c n E_0^2/2$. À l'ordre du calcul, on emploie $n_L$ dans cette relation, puisque $\delta$ est déjà du premier ordre. Comme $\beta$ est proportionnel à $E_0^2$, on a

$$
\boxed{\delta=\Gamma I}
$$

$$
\Gamma=\frac{3\alpha\omega_0^2\varepsilon_0\chi_L^3}{2 c n_L^3(\omega_0^2-\omega^2)(NqL)^2}
$$

Cette loi vaut au premier ordre en correction Kerr.

> [!METHODE]
> Quand une grandeur est déjà proportionnelle au petit paramètre, une correction du même ordre à l'intérieur de son coefficient ne contribue qu'à l'ordre suivant. Cela justifie ici d'utiliser l'indice linéaire dans la relation entre $I$ et $E_0^2$.

### Q21

> [!INDICATION]
> Commencez par convertir l'intensité en unités SI. Reprenez ensuite la définition de $n^2$ pour relier exactement $\alpha\beta$ à l'écart relatif d'indice calculé.

#### Solution

L'intensité maximale donnée correspond à $10^{15}\,\mathrm{W\,m^{-2}}$. La loi de Q20 donne

$$
\delta\simeq2\times10^{-5}
$$

La relation entre $n^2$ et $\chi$ permet de remonter au paramètre de Q19.

$$
\alpha\beta=\frac{2\delta+\delta^2}{1-1/n_L^2}
$$

Cette formule montre qu'il suffit que $1-1/n_L^2$ soit grand devant $4\times10^{-5}$. Dans l'infrarouge, l'indice linéaire du GaAs est sensiblement supérieur à l'unité et le dénominateur est d'ordre un. L'énoncé ne donne pas de valeur de $n_L$ pour ce matériau. **La correction $|\alpha\beta|$ est de l'ordre de quelques $10^{-5}$, très inférieure à l'unité.**

> [!PIEGE]
> Un millimètre carré vaut $10^{-6}\,\mathrm{m^2}$. Une intensité exprimée en $\mathrm{W\,mm^{-2}}$ se multiplie donc par $10^6$ pour passer en $\mathrm{W\,m^{-2}}$.

### III.B — Autofocalisation d'un faisceau lumineux

### Q22

> [!INDICATION]
> Identifiez la largeur totale de la fente et utilisez la direction de la première extinction. Demandez-vous quelle longueur d'onde parcourt le diélectrique.

#### Solution

La figure 1 définit $\theta_d$ comme le demi-angle du faisceau par rapport à $x$. En assimilant la section éclairée à une fente de largeur $2z_0$, on repère la première extinction de diffraction. La longueur d'onde dans le milieu vaut, à l'ordre dominant, $\lambda/n_L$.

$$
\sin\theta_d\simeq\frac{\lambda}{2n_Lz_0}
$$

Aux petits angles,

$$
\boxed{\theta_d\simeq2\times10^{-2}\,\mathrm{rad}}
$$

> [!PIEGE]
> La demi-largeur du profil est $z_0$, alors que les deux bords de la fente sont distants de $2z_0$. L'angle entre les deux premières extinctions vaut le double de celui demandé.

### Q23

> [!INDICATION]
> Dans la loi de Snell-Descartes, l'angle d'incidence part de la normale. Écrivez-le en fonction de l'angle du rayon avec l'interface représenté par la figure 2.

#### Solution

Le cœur éclairé a un indice $n=n_L[1+\gamma E_0^2/(2n_L^2)]$, supérieur à l'indice extérieur $n_L$. L'angle $\theta$ est mesuré avec l'interface, parallèle à $x$. L'angle d'incidence avec la normale est donc $\pi/2-\theta$.

La loi de Snell-Descartes donne une réflexion totale pour $n\cos\theta>n_L$, soit $\theta<\theta_\ell$ avec

$$
\boxed{\theta_\ell=\arccos\left(\frac{n_L}{n}\right)}
$$

Pour un faible saut d'indice, le développement de $\cos\theta_\ell$ donne

$$
\theta_\ell\simeq\frac{\sqrt{\gamma}\,|E_0|}{n_L}
$$

Avec le champ donné,

$$
\theta_\ell\simeq7\times10^{-3}\,\mathrm{rad}
$$

> [!METHODE]
> Un rayon presque parallèle à l'interface arrive sous incidence presque rasante par rapport à la normale. Il faut donc une petite valeur de $\theta$ pour que le sinus de l'angle d'incidence soit assez grand et que le rayon soit totalement réfléchi.

### Q24

> [!INDICATION]
> Mettez en balance les deux angles obtenus précédemment. Les deux formules peuvent être simplifiées dans l'approximation des petits angles.

#### Solution

Au seuil, le demi-angle de diffraction coïncide avec l'angle limite de guidage. En gardant le cosinus dans la condition de Q23, on trouve

$$
E_c=n_L\sqrt{\frac{2}{\gamma}\left(\frac{1}{\cos\theta_d}-1\right)}
$$

Aux petits angles, le terme entre parenthèses est équivalent à $\theta_d^2/2$. L'emploi de Q22 élimine alors $n_L$ à l'ordre dominant.

$$
\boxed{E_c\simeq\frac{\lambda}{2z_0\sqrt{\gamma}}}
$$

$$
E_c\simeq4\times10^9\,\mathrm{V\,m^{-1}}
$$

Le champ $10^9\,\mathrm{V\,m^{-1}}$ proposé dans l'énoncé est inférieur au seuil.

> [!METHODE]
> Le champ critique augmente si le faisceau incident est resserré, parce que l'angle de diffraction augmente. Vérifiez aussi l'unité de l'expression de $E_c$ en utilisant $\sqrt{\gamma}$ en $\mathrm{m\,V^{-1}}$.

### Q25

> [!INDICATION]
> Comparez les deux angles de part et d'autre du seuil. Imaginez ensuite le trajet d'un rayon proche du bord du cône de diffraction quand il atteint la limite de la zone éclairée.

#### Solution

**Pour $E_0>E_c$**, on a $\theta_\ell>\theta_d$. Les rayons du cône caractéristique de diffraction sont guidés par réflexion totale dans le cœur créé par l'effet Kerr. Le faisceau s'autoconfine dans ce modèle.

**Pour $E_0<E_c$**, on a $\theta_\ell<\theta_d$. Une partie des rayons du cône s'échappe dans la région d'indice $n_L$. Le guidage est insuffisant pour compenser la divergence par diffraction.

## Bilan

Trois démarches sont transposables à d'autres sujets.

- **Oscillateur forcé.** Calculez d'abord la fréquence qui assure le rappel, puis identifiez la phase et l'amplitude du régime forcé. Le signe de la susceptibilité donne la phase relative de la polarisation. Près d'un pôle, vérifiez la compatibilité du calcul avec la faiblesse des corrections avant d'interpréter l'amplitude.
- **Conversion entre harmoniques.** Décomposez d'abord le forçage non linéaire en harmoniques, puis traitez la propagation. Le déphasage relatif importe pour l'accumulation de l'onde générée. Sous accord de phase, un invariant issu des équations d'amplitude permet à la fois de vérifier le bilan énergétique et d'intégrer le système.
- **Indice dépendant de l'intensité.** Isolez le terme de polarisation à la fréquence incidente, puis développez l'indice au premier ordre. Dans une géométrie transverse, comparez l'angle d'étalement par diffraction à l'angle maximal de guidage. Le premier dépend de la largeur du faisceau et le second du saut d'indice.

Pour reprendre le sujet, refaites Q8 et Q17 ensemble afin de comparer les fréquences générées par les deux symétries. Reprenez ensuite Q9 à Q13 en repartant du flux plutôt que de la solution hyperbolique. Pour la dernière partie, tracez la direction des normales sur les figures avant d'appliquer la loi de Snell-Descartes.
