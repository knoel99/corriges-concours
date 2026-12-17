# X-ENS MP — Physique 2013 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Dans **Quelques aspects de l’interaction coulombienne**, on cherche à comprendre pourquoi une suspension de particules chargées peut rester stable, puis former des agrégats quand on ajoute du sel. Le point de départ est une expérience de sédimentation dans l’eau. Elle fournit une loi statistique qu’on réutilise ensuite pour les ions.

- **I, Q1 à Q10.** Partir de l’équilibre d’une tranche de solution. Le calcul de la hauteur de sédimentation permet aussi de juger si une concentration locale a un sens.
- **II, Q11 à Q32.** Passer de la diffusion et de la migration électrique à l’équation de Poisson-Boltzmann. Aux faibles potentiels, le profil est exponentiel. L’étude générale montre jusqu’où on peut faire confiance à la description continue des ions.
- **III, Q33 à Q37.** À potentiel fixé, relier la charge au travail de rapprochement de deux colloïdes. La difficulté principale est de compter correctement le travail fourni par le générateur, puis de déterminer le signe de la force.

**Pour les quatre heures sans calculatrice**, on peut consacrer 50 minutes à la première partie, 1 h 50 à la deuxième, 1 h 05 à la dernière et garder 15 minutes de relecture. Les Q1 à Q5, Q11 à Q13 et Q17 à Q20 s’appuient sur des lois de cours. Si l’intégrale première de Q23 bloque, l’équation (4) est fournie. Les Q35 à Q37 se traitent aussi en admettant le caractère répulsif de l’interaction électrique.

Le sujet demande **un chiffre significatif** pour les résultats numériques. On garde les valeurs non arrondies pendant les calculs. Pour l’eau on prend $\rho_f\simeq10^3\,\mathrm{kg\,m^{-3}}$, et pour la pesanteur $g\simeq10\,\mathrm{m\,s^{-2}}$.

## I — Suspension colloïdale et distribution de Maxwell-Boltzmann

**Rappel de cours.** Avec un axe vertical vers le haut, la pression hydrostatique vérifie $dP/dz=-\rho g$. Pour une particule immergée, la poussée d’Archimède est l’opposé du poids du fluide déplacé. Ces deux descriptions doivent conduire au même poids apparent.

### Q1

> [!INDICATION]
> Réécrire la loi des gaz parfaits en comptant les particules dans un petit volume.

#### Solution

Dans un volume $\delta V$, le nombre de colloïdes est $\delta N=n\,\delta V$. L’équation des gaz parfaits $P_c\,\delta V=\delta N k_B T$ donne

$$\boxed{P_c=n k_B T}$$

> [!PIEGE]
> $n$ compte des particules par mètre cube. Avec une concentration en moles par mètre cube, il faudrait remplacer la constante de Boltzmann par la constante molaire des gaz parfaits.

### Q2

> [!INDICATION]
> Isoler une tranche qui contient à la fois du liquide et des particules. Quelles pressions agissent sur ses faces horizontales ?

> [!INDICATION]
> Calculer séparément les volumes de liquide et d’or de cette tranche avant de sommer leurs masses.

#### Solution

Les colloïdes occupent la fraction volumique $nv$. Le liquide remplit la fraction restante. La masse volumique de la solution vaut donc

$$\rho_{\text{mél}}=(1-nv)\rho_f+nv\rho_{\mathrm{or}}$$

La face du bas pousse la tranche vers le haut, celle du haut la pousse vers le bas. La pression totale est $P_f+P_c$. Sur une tranche horizontale de section $S$ et d’épaisseur $dz$, le bilan vertical des forces s’écrit

$$-S\,d(P_f+P_c)-\rho_{\text{mél}}gS\,dz=0$$

Avec $\Delta\rho=\rho_{\mathrm{or}}-\rho_f$ et $T$ uniforme, il vient bien

$$\boxed{\frac{dP_f}{dz}+g\rho_f+k_B T\frac{dn}{dz}+nvg\Delta\rho=0}$$

> [!METHODE]
> Pour contrôler le terme de poids, imaginer le remplacement d’un volume $v$ d’eau par le même volume d’or. La masse ajoutée est $v\Delta\rho$. Compter le poids de tout le liquide puis celui de l’or sans retirer le liquide déplacé conduirait à une surestimation.

### Q3

> [!INDICATION]
> Repérer dans (1) les termes qui subsisteraient en l’absence de colloïdes.

#### Solution

L’hydrostatique du liquide seul impose $dP_f/dz=-\rho_f g$. Les deux premiers termes de (1) se compensent, d’où

$$\boxed{k_B T\frac{dn}{dz}=-nvg\Delta\rho}$$

Le poids apparent d’une particule a pour intensité $vg\Delta\rho$.

### Q4

> [!INDICATION]
> Chercher une équation à variables séparables. Quelle combinaison des coefficients a la dimension d’une longueur ?

#### Solution

La division par $n$ isole la dérivée de $\ln n$. Entre le fond et l’altitude $z$,

$$\ln\left(\frac{n(z)}{n_0}\right)=-\frac{vg\Delta\rho}{k_B T}\,z$$

L’exponentiation avec $n(0)=n_0$ donne

$$\boxed{n(z)=n_0\exp(-z/L)}$$

$$\boxed{L=\frac{k_B T}{vg\Delta\rho}}$$

Pour $v=4\pi a^3/3$ et $a=50\,\mathrm{nm}$, on obtient

$$\boxed{L\simeq4\times10^{-5}\,\mathrm m}$$

La concentration décroît avec l’altitude puisque l’or est plus dense que l’eau.

> [!METHODE]
> Le coefficient de $n$ dans l’équation de Q3 est une force. Le quotient d’une énergie par cette force est une longueur. Ce contrôle permet de repérer une erreur sur la place du volume $v$.

### Q5

> [!INDICATION]
> Identifier l’énergie dont la dérivée par rapport à l’altitude donne, au signe près, la force verticale effective.

> [!INDICATION]
> Pour déterminer la constante de probabilité, sommer les probabilités sur la hauteur réelle de la colonne avant de faire tendre sa hauteur vers l’infini.

#### Solution

L’énergie potentielle associée au poids et à la poussée d’Archimède, prise nulle au fond, vaut $U(z)=vg\Delta\rho\,z$. La loi précédente s’écrit

$$\frac{n(z)}{n_0}=\exp\left(-\frac{U(z)}{k_B T}\right)$$

Une montée de $L$ coûte l’énergie thermique $k_B T$. À section constante, la normalisation sur $[0,H]$ impose

$$K n_0\int_0^H e^{-z/L}\,dz=1$$

L’intégrale vaut $L(1-e^{-H/L})$. Il vient

$$\delta p=\frac{e^{-z/L}}{L(1-e^{-H/L})}\,\delta z$$

Pour $H\gg L$, on trouve ainsi

$$\boxed{\delta p\simeq e^{-z/L}\frac{\delta z}{L}}$$

> [!PIEGE]
> Une densité de probabilité en altitude a la dimension de l’inverse d’une longueur. C’est la probabilité de la tranche, obtenue après multiplication par $\delta z$, qui est sans dimension.

### Q6

> [!INDICATION]
> Faire apparaître toutes les puissances du rayon dans le rapport proposé par le sujet.

> [!INDICATION]
> Comparer le coût énergétique d’un déplacement vertical de taille comparable à celle de la particule avec l’énergie d’agitation thermique.

#### Solution

Le rapport $L/a$ vaut $3k_B T/(4\pi a^4g\Delta\rho)$. Il atteint l’unité pour

$$\boxed{a_c=\left(\frac{3k_B T}{4\pi g\Delta\rho}\right)^{1/4}}$$

$$\boxed{a_c\simeq3\times10^{-7}\,\mathrm m}$$

À ce seuil, le travail nécessaire pour élever le colloïde d’un rayon vaut $k_B T$. Pour $a\ll a_c$, l’agitation thermique répartit les particules sur de nombreux rayons. Pour $a\gg a_c$, la hauteur théorique devient inférieure au rayon et les particules s’accumulent au fond. **Les particules de rayon 50 nm sont du côté de la suspension**, même si celle-ci est très inhomogène.

On peut écrire le critère sous la forme

$$\frac{L(a)}{a}=\left(\frac{a_c}{a}\right)^4$$

Doubler le rayon divise ce rapport par seize. Le seuil est sensible à la taille. Fixer la frontière à un diamètre au lieu d’un rayon multiplierait la taille critique par $2^{-1/4}$.

### Q7

> [!INDICATION]
> Estimer la place disponible par particule, puis la comparer au volume d’une particule.

#### Solution

Pour négliger le volume propre, il faut $a\ll n^{-1/3}$, soit une faible fraction volumique. On suppose aussi les interactions entre particules négligeables à cette distance. Ici,

$$\boxed{\phi=\frac{4\pi}{3}na^3}$$

$$\phi\simeq5\times10^{-4}$$

**Le critère de dilution est satisfait à la concentration indiquée.**

La distance typique entre centres est de l’ordre du micromètre, soit une dizaine de diamètres. Une interaction à longue portée pourrait encore invalider le modèle parfait malgré cette dilution. C’est l’une des raisons d’étudier ensuite la portée du champ électrique.

### Q8

> [!INDICATION]
> Évaluer la variation relative de la concentration entre les deux faces de la tranche à l’aide de sa dérivée logarithmique.

#### Solution

La variation relative de $n$ sur $\delta z$ est, au premier ordre, de module $\delta z/L$. L’uniformité locale exige donc

$$\boxed{\delta z\ll L}$$

### Q9

> [!INDICATION]
> Que donnerait une mesure de concentration dans un volume qui ne contiendrait, en moyenne, qu’une particule ?

#### Solution

Les fluctuations de comptage doivent être faibles, ce qui impose **un grand nombre de particules** dans le volume de mesure, soit $n\,\delta V\gg1$. Pour un élément à peu près cubique, cette condition fournit la borne inférieure

$$\boxed{\delta z\gg n^{-1/3}}$$

À la concentration donnée, $n^{-1/3}\simeq1\,\mu\mathrm m$. On peut choisir une épaisseur intermédiaire entre cette distance et les quelque $40\,\mu\mathrm m$ de Q4. Pour une tranche de section $S$, la condition de comptage devient $nS\,\delta z\gg1$. Dans les deux cas, la taille d’un grain doit rester petite devant $\delta z$.

> [!METHODE]
> Pour un comptage de particules indépendantes, les fluctuations relatives sont de l’ordre de $1/\sqrt{n\,\delta V}$. Élargir la tranche horizontalement permet d’améliorer la statistique sans perdre de résolution verticale.

### Q10

> [!INDICATION]
> Faire le bilan des forces sur une sphère en mouvement par rapport à l’eau. Distinguer son accélération initiale du déplacement nécessaire à la redistribution des particules.

> [!INDICATION]
> Comparer la hauteur du récipient à la longueur trouvée en Q4 pour estimer la distance de migration.

#### Solution

Notons $u(t)$ la vitesse de chute comptée positivement vers le bas. Dans le fluide au repos, la deuxième loi de Newton donne

$$m\frac{du}{dt}=vg\Delta\rho-6\pi\eta a u$$

Après un bref régime transitoire, la force de Stokes compense le poids apparent. La vitesse limite $u$ vérifie $6\pi\eta a u=vg\Delta\rho$, d’où

$$u=\frac{2a^2g\Delta\rho}{9\eta}$$

Comme $H\gg L$, les particules initialement proches du sommet doivent parcourir une distance de l’ordre de $H$ pour rejoindre la zone où se concentrent les grains à l’équilibre. Le temps de sédimentation est donc de l’ordre de

$$\boxed{\tau\sim\frac{9\eta H}{2a^2g\Delta\rho}}$$

Avec $H=10\,\mathrm{cm}$, on trouve $u\simeq10^{-7}\,\mathrm{m\,s^{-1}}$, puis

$$\boxed{\tau\sim10^6\,\mathrm s}$$

Il faut compter **une dizaine de jours** au repos. Des mouvements de convection même très lents peuvent perturber l’établissement du profil.

> [!PIEGE]
> Le temps de mise en vitesse $m/(6\pi\eta a)$ est de l’ordre de $10^{-8}\,\mathrm s$ dans le modèle de Stokes du sujet. Il suffit pour équilibrer les forces sur un grain, alors que la concentration doit évoluer sur toute la colonne.

**Contrôle de l’hypothèse de dilution.** À section constante, la conservation du nombre de particules impose

$$n_iH=\int_0^H n(z)\,dz$$

Pour une haute colonne, $n_0\simeq n_i H/L$. Il faut donc $n_i v H/L\ll1$ pour garder le modèle dilué jusque dans la région la plus dense. Si l’on choisissait pour $n_i$ la concentration de Q7, la fraction volumique calculée au fond serait de l’ordre de l’unité. La loi idéale surestimerait alors l’accumulation. L’énoncé laisse $n_i$ libre.

## II — Double couche électrique à la surface d’un colloïde chargé

On prend $V(\infty)=0$ et $E(\infty)=0$. Le métal occupe $x\leqslant0$. Dans l’électrolyte, $n_\infty$ désigne la concentration **de chaque espèce** loin de la surface.

## II.A — Équations générales

**Rappel de cours.** En l’absence de réaction, une espèce de concentration $n$ et de flux particulaire $J$ vérifie

$$\frac{\partial n}{\partial t}+\frac{\partial J}{\partial x}=0$$

Le champ impose une dérive aux ions. Les ions déplacés modifient à leur tour le champ par la loi de Gauss. Il faut donc déterminer conjointement les concentrations et le potentiel.

### Q11

> [!INDICATION]
> Partir de la définition d’un courant de particules dans un milieu où chaque ion a une vitesse de dérive. Ajouter le flux dû au gradient de concentration.

#### Solution

La dérive à la vitesse $\mu E$ fournit le flux $J_C=n\mu E$. La loi de Fick donne $J_D=-D\,dn/dx$. Avec $E=-dV/dx$, on obtient pour chacune des deux espèces

$$\boxed{J=-\mu n\frac{dV}{dx}-D\frac{dn}{dx}}$$

La mobilité $\mu$ est algébrique. Le flux de particules s’exprime en $\mathrm{m^{-2}\,s^{-1}}$.

> [!PIEGE]
> Le flux particulaire est orienté comme le déplacement des ions. Pour obtenir la densité de courant électrique de cette espèce, il faudrait encore le multiplier par sa charge $q$.

### Q12

> [!INDICATION]
> Écrire l’équation de conservation pour chaque espèce. Quelle condition loin de l’interface fixe la constante d’intégration ?

> [!INDICATION]
> Une fois le flux connu, diviser par la concentration pour faire apparaître une dérivée logarithmique.

#### Solution

En régime stationnaire sans source, la conservation du nombre d’ions impose $dJ/dx=0$. Le flux est nul au loin, où le champ et le gradient de concentration s’annulent. Il est donc nul partout. On en déduit

$$\frac{dn}{n}=-\frac{\mu}{D}\,dV$$

En intégrant depuis le cœur de la solution, pour $\mu$ et $D$ constants,

$$\boxed{n(x)=n_\infty\exp\left(-\frac{\mu V(x)}{D}\right)}$$

> [!PIEGE]
> La stationnarité autorise un courant constant non nul, comme dans un conducteur alimenté. C’est la condition de repos au loin qui permet ici de conclure à l’équilibre entre migration et diffusion.

### Q13

> [!INDICATION]
> Reprendre le facteur de Boltzmann de Q5 avec le travail d’une force électrique. Comparer les coefficients de $V$ dans les exposants.

#### Solution

Pour un ion de charge $q$, l’énergie potentielle référencée à l’infini est

$$\boxed{U(x)=qV(x)}$$

L’identification de l’exposant de Q12 à $-U/(k_B T)$ donne la relation d’Einstein

$$\boxed{qD=\mu k_B T}$$

Ainsi $D$ est positif pour les deux espèces puisque $\mu$ a le signe de $q$. Leurs concentrations sont

$$n^\pm(x)=n_\infty\exp\left(\mp\frac{ZeV(x)}{k_B T}\right)$$

**Contrôle du signe.** Au voisinage d’un métal positif, le champ pousse les cations vers l’extérieur. Leur concentration est donc plus faible au contact et leur flux de diffusion les ramène vers la paroi. Le raisonnement s’inverse pour les anions.

### Q14

> [!INDICATION]
> Former la somme des densités de charge des deux espèces. Tenir compte du signe de leur charge une seconde fois, en plus du signe présent dans l’exponentielle.

> [!INDICATION]
> Relier la dérivée spatiale du champ à la charge volumique avant de passer au potentiel.

#### Solution

La densité de charge est $Ze(n^+-n^-)$. La différence des exponentielles donne

$$\boxed{\rho_{\mathrm{sol}}=-2Ze n_\infty\sinh\left(\frac{ZeV}{k_B T}\right)}$$

La loi de Gauss donne directement le signe de la dérivée du champ.

$$\frac{dE}{dx}=\frac{\rho_{\mathrm{sol}}}{\varepsilon}$$

Comme $E=-V'$, il en résulte $V''=-\rho_{\mathrm{sol}}/\varepsilon$. Les deux signes négatifs se compensent dans l’équation de Poisson-Boltzmann

$$\boxed{\frac{d^2V}{dx^2}=\frac{2Ze n_\infty}{\varepsilon}\sinh\left(\frac{ZeV}{k_B T}\right)}$$

> [!METHODE]
> Au loin, le potentiel est nul et la charge volumique doit s’annuler. Une somme de deux exponentielles de même signe échouerait à ce test.

### Q15

> [!INDICATION]
> Choisir d’abord l’échelle qui simplifie l’argument de la fonction non linéaire.

> [!INDICATION]
> Appliquer deux fois la règle de dérivation en chaîne au membre de gauche.

#### Solution

En posant $V=V_T\Psi$ et $x=\lambda_D X$, on obtient

$$\frac{V_T}{\lambda_D^2}\frac{d^2\Psi}{dX^2}=\frac{2Ze n_\infty}{\varepsilon}\sinh\left(\frac{ZeV_T}{k_B T}\Psi\right)$$

On impose $\Psi$ comme argument du sinus hyperbolique, puis on fixe à un le coefficient devant cette fonction dans l’équation réduite. Il faut donc choisir

$$\boxed{V_T=\frac{k_B T}{Ze}}$$

$$\boxed{\lambda_D^2=\frac{\varepsilon k_B T}{2n_\infty Z^2e^2}}$$

L’équation $d^2\Psi/dX^2=\sinh\Psi$ ne contient plus de paramètre matériel. Des électrolytes différents ont le même profil réduit pour les mêmes conditions aux limites réduites.

**Lecture physique.** Le potentiel thermique est celui pour lequel l’énergie d’un ion a pour module $k_B T$. La longueur de Debye diminue lorsque le nombre de porteurs augmente. Le facteur deux vient des deux espèces, qui contribuent toutes les deux à la réponse électrique.

### Q16

> [!INDICATION]
> Convertir les moles par litre en nombre d’ions par mètre cube, puis utiliser la tension thermique donnée en première page.

#### Solution

Une concentration de $0{,}01\,\mathrm{mol\,L^{-1}}$ correspond à $10\,\mathrm{mol\,m^{-3}}$. Le produit par $N_A$ donne le nombre d’ions par unité de volume pour chaque espèce.

On utilise $Z=1$, $\varepsilon=80\varepsilon_0$ et $n_\infty\simeq6\times10^{24}\,\mathrm{m^{-3}}$. Les expressions de Q15 donnent, à un chiffre significatif,

$$\boxed{V_T\simeq3\times10^{-2}\,\mathrm V}$$

$$\boxed{\lambda_D\simeq3\,\mathrm{nm}}$$

Pour $A^\star=a/\lambda_D$, il vient

$$\boxed{A^\star\simeq2\times10^1}$$

On conserve la valeur fournie $k_B T/e\simeq26\,\mathrm{mV}$ dans les calculs intermédiaires.

> [!METHODE]
> Le carré de la longueur de Debye est voisin de $10^{-17}\,\mathrm m^2$. Pour en extraire la racine mentalement, écrire cette puissance sous la forme $10\times10^{-18}$. Le rapport $a/\lambda_D$ se calcule ensuite directement en nanomètres.

## II.B — Approximation linéaire

**Rappel de cours.** L’équation $f''=\alpha^2 f$, pour $\alpha>0$, admet deux modes $e^{\alpha x}$ et $e^{-\alpha x}$. Dans un demi-espace, le comportement demandé à l’infini sélectionne les modes admissibles. La condition au bord détermine ensuite leur amplitude.

### Q17

> [!INDICATION]
> Comparer les deux premiers termes non nuls du développement de $\sinh$ en zéro.

#### Solution

Puisque $\sinh\Psi=\Psi+O(\Psi^3)$, la condition est $|\Psi|\ll1$ sur tout le profil, soit $|ZeV|\ll k_B T$. Il suffit de l’imposer à la surface pour une solution décroissante en valeur absolue. L’équation devient

$$\boxed{\frac{d^2\Psi}{dX^2}=\Psi}$$

Le premier terme négligé est $\Psi^3/6$. L’erreur relative commise sur le second membre est donc de l’ordre de $\Psi^2/6$ aux faibles potentiels. La validité de l’approximation dépend de la tension rapportée à $V_T$.

### Q18

> [!INDICATION]
> Résoudre l’équation à coefficients constants en éliminant le mode incompatible avec le potentiel de référence.

> [!INDICATION]
> Pour trouver l’amplitude, prendre un cylindre de Gauss très plat traversant la surface du métal.

#### Solution

Avec la coordonnée physique, la solution générale est

$$V(x)=B_+e^{x/\lambda_D}+B_-e^{-x/\lambda_D}$$

La condition à l’infini élimine l’exponentielle croissante. On a donc $V(x)=V(0)e^{-x/\lambda_D}$. Le champ étant nul dans le métal, le théorème de Gauss à l’interface donne $\varepsilon E(0^+)=\sigma_0$. Le champ à la sortie du métal vaut aussi $V(0)/\lambda_D$ par dérivation du potentiel. L’égalité entre les deux expressions fixe l’amplitude. Dans le liquide,

$$\boxed{V(x)=\frac{\sigma_0\lambda_D}{\varepsilon}e^{-x/\lambda_D}}$$

$$\boxed{E(x)=\frac{\sigma_0}{\varepsilon}e^{-x/\lambda_D}}$$

> [!PIEGE]
> Le cylindre de Gauss n’a qu’une face qui contribue au flux, car le métal est équipotentiel. Le facteur $1/2$ rencontré pour un plan chargé dans un milieu identique des deux côtés n’intervient donc pas ici.

### Q19

> [!INDICATION]
> Placer le champ juste de part et d’autre de la surface, puis à grande distance. Dans le vide, quelle charge volumique pourrait faire varier le champ extérieur ?

> [!INDICATION]
> Identifier les deux longueurs à comparer pour remplacer un morceau de sphère par un plan.

#### Solution

Pour $\sigma_0>0$, le champ est nul dans le métal, saute à $\sigma_0/\varepsilon$ à la sortie puis décroît suivant une exponentielle convexe d’asymptote zéro. Sa tangente initiale coupe l’axe en $x=\lambda_D$.

~~~text
 E
                  |
       E(0+)      *.
                  |  .
                  |    .
                  |       .
                  |           .  .  .  .  .
  0  -------------+----------------------------> x
        métal     0       électrolyte
~~~

Dans le vide, pour un conducteur plan de même charge surfacique, le champ extérieur resterait constant, égal à $\sigma_0/\varepsilon_0$. Ici, outre l’effet de la permittivité, l’excès de contre-ions **écrante le champ**.

À permittivité, valence et concentration fixées, $\lambda_D$ varie comme $\sqrt T$. L’agitation thermique étale le nuage ionique. Comme $A^\star\gg1$, la courbure de la surface est faible à l’échelle de la couche diffuse, ce qui justifie **l’approximation plane**.

> [!METHODE]
> Pour tracer l’exponentielle, placer le point d’abscisse $\lambda_D$ à la fraction $e^{-1}$ de la hauteur initiale, puis celui d’abscisse $2\lambda_D$ à la fraction $e^{-2}$. Dans le vide, c’est le champ constant qui sert à la comparaison. Un tel champ sur un demi-espace infini ne permettrait pas de fixer le potentiel à zéro à l’infini.

### Q20

> [!INDICATION]
> Éliminer la densité de charge entre la définition de la charge totale et la valeur du potentiel dans le métal.

#### Solution

Avec $V_c=V(0)$ et $Q_c=A\sigma_0$, la relation de Q18 s’écrit $Q_c=A\varepsilon V_c/\lambda_D$. Par dérivation à paramètres du bain fixés,

$$\boxed{C_c=\frac{\varepsilon A}{\lambda_D}}$$

On retrouve la capacité d’un condensateur plan de surface $A$ et d’épaisseur $\lambda_D$. Les contre-ions constituent une seconde armature répartie dans le liquide.

À aire donnée, augmenter la concentration rapproche la charge compensatrice du métal. La capacité augmente, puisqu’il faut accumuler plus de charge pour obtenir la même tension.

### Q21

> [!INDICATION]
> Dans la relation de Q18, remplacer le potentiel de surface par la tension thermique. Convertir ensuite une charge par mètre carré en un nombre de charges élémentaires par angström carré.

> [!INDICATION]
> Pour interpréter une faible densité surfacique, déterminer l’aire moyenne par charge.

#### Solution

Dans l’approximation linéaire, à $V(0)=V_T$,

$$\sigma_0=\frac{\varepsilon V_T}{\lambda_D}$$

$$\sigma_0\simeq6\times10^{-3}\,\mathrm{C\,m^{-2}}$$

Comme $1\,\text{Å}^2=10^{-20}\,\mathrm m^2$, l’unité $e\,\text{Å}^{-2}$ vaut $16\,\mathrm{C\,m^{-2}}$. On obtient

$$\boxed{\sigma_0\simeq4\times10^{-4}\,e\,\text{Å}^{-2}}$$

Cette unité mesure le nombre de charges élémentaires par surface de taille atomique. Il y a ici **une charge pour environ $3\times10^3\,\text{Å}^2$**, soit une faible densité à cette échelle. Pour $\Psi_0=1$, on est déjà à la limite de la linéarisation.

Une aire par charge de l’ordre de $3\times10^3\,\text{Å}^2$ correspond à une distance latérale typique de l’ordre de $5\,\mathrm{nm}$. Il s’agit d’une façon de se représenter la charge moyenne du métal. On ne postule pas un réseau de charges localisées.

## II.C — Solution générale

La détermination de la charge et de la capacité ne nécessite pas de calculer $\Psi(X)$ en tout point. Il suffit de relier la pente du potentiel à sa valeur au même point. La formule explicite de Gouy et Chapman servira ensuite à examiner le profil très près du métal.

### Q22

> [!INDICATION]
> Développer la dérivée de $V_T\Psi(x/\lambda_D)$ en conservant les unités.

#### Solution

Par changement de variable, $E=-(V_T/\lambda_D)\,d\Psi/dX$. L’identification à $E_c E^\star$ donne

$$\boxed{E_c=\frac{V_T}{\lambda_D}}$$

Les expressions de Q15 conduisent à

$$E_c=\sqrt{\frac{2n_\infty k_B T}{\varepsilon}}$$

On pouvait prévoir l’ordre de grandeur en divisant la variation caractéristique de potentiel par la distance sur laquelle elle se produit. De même, la densité d’énergie $\varepsilon E_c^2/2$ est de l’ordre de la pression thermique des ions.

Avec les données du bain, $E_c$ est de l’ordre de $10^7\,\mathrm{V\,m^{-1}}$. Une tension de quelques dizaines de millivolts peut correspondre à un champ très élevé si elle chute sur quelques nanomètres.

### Q23

> [!INDICATION]
> L’équation ne fait pas apparaître explicitement $X$. Chercher un multiplicateur qui transforme le membre de gauche en dérivée d’un carré.

> [!INDICATION]
> Fixer la constante d’intégration loin de la paroi. Avant de prendre une racine carrée, examiner le sens du champ à la surface.

#### Solution

En multipliant (3) par $\Psi'=d\Psi/dX$, on obtient une égalité entre deux dérivées.

$$\frac{d}{dX}\left(\frac{(\Psi')^2}{2}\right)=\frac{d}{dX}\cosh\Psi$$

Une intégration donne

$$\frac12(\Psi')^2-\cosh\Psi=C$$

Le potentiel et le champ s’annulent à l’infini, donc $C=-1$. Puisque $E^\star=-\Psi'$, on en tire

$$(E^\star)^2=2(\cosh\Psi-1)$$

L’identité du formulaire donne alors

$$(E^\star)^2=4\sinh^2(\Psi/2)$$

Pour $\sigma_0>0$, $\Psi'(0)<0$. Le potentiel doit rester positif et décroître vers zéro, car une valeur négative avec une pente négative donnerait $\Psi''<0$ et empêcherait ce retour. La pente ne peut s’annuler qu’à potentiel nul. En incluant la solution nulle pour $\sigma_0=0$,

$$\boxed{E^\star=2\sinh(\Psi/2)}$$

> [!METHODE]
> Sur une équation autonome $y''=f(y)$, multiplier par $y'$ ramène l’ordre de deux à un. C’est le même calcul que pour obtenir la conservation de l’énergie mécanique à partir de l’équation du mouvement.

### Q24

> [!INDICATION]
> Repartir de la différence entre les concentrations des deux espèces et utiliser la définition du potentiel réduit.

#### Solution

D’après Q14 et Q15,

$$\boxed{\rho_{\mathrm{sol}}=-2Ze n_\infty\sinh\Psi}$$

La charge du liquide est de signe opposé au potentiel. Une paroi positive attire les anions et repousse les cations. L’excès de charge négative disparaît au loin.

### Q25

> [!INDICATION]
> Relier le champ réduit à la surface au flux électrique à travers une petite surface qui traverse l’interface.

#### Solution

Le saut du champ à la surface impose $\sigma_0=\varepsilon E_c E^\star(0)$. L’équation (4) donne, pour $\Psi_0=V(0)/V_T$,

$$\boxed{\sigma_0=\frac{2\varepsilon V_T}{\lambda_D}\sinh\left(\frac{\Psi_0}{2}\right)}$$

Pour $|\Psi_0|\ll1$, la pente à l’origine redonne la proportionnalité de Q18. À grand potentiel, le sinus hyperbolique croît exponentiellement. Cette croissance va poser un problème d’encombrement à la Q29.

### Q26

> [!INDICATION]
> Revenir à la définition différentielle de Q20. Par rapport à quelle grandeur physique faut-il dériver ?

#### Solution

À température et composition du bain constantes, $d\Psi_0/dV_c=1/V_T$. En dérivant $Q_c=A\sigma_0$, on obtient

$$\boxed{C_c=\frac{\varepsilon A}{\lambda_D}\cosh\left(\frac{\Psi_0}{2}\right)}$$

La capacité différentielle est paire en $V_c$. Son minimum, à potentiel nul, est la capacité de Q20.

Revenons aussi au choix de tension de Q21. À $\Psi_0=1$, le rapport de la charge exacte du modèle à la charge linéarisée vaut $2\sinh(1/2)$. Le premier terme de correction est $1/24$, ce qui explique pourquoi le calcul linéaire donne encore une bonne estimation de la charge à cette tension.

> [!PIEGE]
> Sur la courbe $Q_c(V_c)$, la capacité différentielle est la pente de la tangente. Le quotient $Q_c/V_c$ donne la pente de la droite qui joint le point à l’origine. Ces deux pentes coïncident dans le modèle linéaire.

### Q27

> [!INDICATION]
> Calculer la charge par intégration de la loi de Gauss. A-t-on besoin de connaître le profil détaillé du potentiel ?

> [!INDICATION]
> Séparer trois systèmes dans l’interprétation physique. Considérer le nuage local, le grain entouré de ce nuage et la totalité du bain.

#### Solution

L’intégration de $dE/dx=\rho_{\mathrm{sol}}/\varepsilon$ sur le demi-espace liquide donne, par unité de surface,

$$\sigma_{\mathrm{sol}}=\int_0^\infty\rho_{\mathrm{sol}}(x)\,dx$$

$$\sigma_{\mathrm{sol}}=\varepsilon\left[E(\infty)-E(0^+)\right]$$

$$\boxed{\sigma_{\mathrm{sol}}=-\sigma_0}$$

**Le colloïde et son nuage sont globalement neutres.** Le liquide qui l’enrobe porte à lui seul une charge nette. Dans un électrolyte fermé initialement neutre, la redistribution conserve la charge ionique totale. L’excédent opposé se retrouve ailleurs, par exemple près de la contre-électrode. Le liquide loin des interfaces demeure localement neutre.

Le calcul n’a utilisé que les champs aux bords. Il reste valable si l’on répartit les contre-ions entre deux zones de structures différentes, tant que la permittivité et les conditions aux limites du calcul sont conservées.

### Q28

> [!INDICATION]
> Développer la tangente hyperbolique au voisinage de zéro, puis écrire le logarithme du quotient comme une différence.

> [!INDICATION]
> Contrôler séparément la dépendance spatiale et le lien entre l’amplitude et la charge.

#### Solution

Posons $y=\theta_0e^{-X}$. Pour $|\Psi_0|\ll1$, on a $\theta_0=\Psi_0/4+O(\Psi_0^3)$. Le développement du logarithme dans (5) donne

$$2\ln\left(\frac{1+y}{1-y}\right)=4y+O(y^3)$$

On retrouve donc au premier ordre

$$\boxed{\Psi(X)\simeq\Psi_0e^{-X}}$$

En outre, Q25 donne alors $\sigma_0\simeq\varepsilon V_T\Psi_0/\lambda_D$. Le profil et son amplitude coïncident avec ceux de Q18.

On peut aussi fixer $\Psi_0$ et faire tendre $X$ vers l’infini. Seul $y$ est alors nécessairement petit. On trouve $\Psi(X)\sim4\theta_0e^{-X}$ pour une surface chargée. La décroissance au loin reste régie par la longueur de Debye, même si le potentiel de surface est élevé.

### Q29

> [!INDICATION]
> Lire l’unité de l’ordonnée et traduire la dernière graduation de l’abscisse en angströms.

> [!INDICATION]
> Combien d’ions monovalents faudrait-il faire tenir dans un cube d’un angström de côté pour reproduire la valeur au contact ?

#### Solution

Sur la figure 2, la densité de charge est négative et croît rapidement vers zéro. Sa pente est d’abord très forte puis diminue. En effet, $\Psi$ décroît et $\rho_{\mathrm{sol}}$ varie comme $-\sinh\Psi$. L’axe horizontal va seulement jusqu’à $X=0{,}01$, soit $x\simeq0{,}3\,\text{Å}$ pour $\lambda_D\simeq30\,\text{Å}$.

À la surface, le modèle donne environ $-32\,e\,\text{Å}^{-3}$ (Q31). Le module de la densité descend à environ $1\,e\,\text{Å}^{-3}$ vers $X\simeq4\times10^{-3}$, donc à quelque $0{,}1\,\text{Å}$ du métal. Or un ion monovalent de diamètre voisin de $1\,\text{Å}$ occupe déjà un volume de l’ordre de $1\,\text{Å}^3$. **L’accumulation prédite au contact est physiquement impossible.**

**Retrouver l’abscisse sans le tracé.** La Q31 associe la densité limite au potentiel $V_s=310\,\mathrm{mV}$. En isolant l’exponentielle dans (5), on obtient pour tout $X$

$$\tanh\left(\frac{\Psi(X)}{4}\right)=\theta_0e^{-X}$$

Le potentiel passe par $V_s$ à l’abscisse

$$X_s=\ln\left(\frac{\tanh[V(0)/(4V_T)]}{\tanh[V_s/(4V_T)]}\right)$$

Avec $V(0)=400\,\mathrm{mV}$, on retrouve $X_s\simeq4\times10^{-3}$. La faible largeur ainsi obtenue caractérise le profil théorique d’ions ponctuels.

### Q30

> [!INDICATION]
> Imaginer ce qui arrive aux premiers contre-ions attirés vers le métal quand tous leurs voisins se touchent. Comment la situation évolue-t-elle en s’éloignant de la surface ?

#### Solution

Le modèle prévoit près de la surface beaucoup plus de contre-ions que le volume disponible ne peut en contenir. On s’attend à une **couche compacte** d’anions au contact, fortement retenus par le métal chargé et gênés dans leurs déplacements par leurs voisins.

Plus loin, le potentiel et l’encombrement diminuent. Les ions restent mobiles et l’agitation thermique répartit l’excès de contre-ions dans une **couche diffuse** qui achève l’écrantage. La courbe motive cette interprétation sans décrire le mécanisme microscopique d’adsorption.

> [!PIEGE]
> Une forte concentration d’équilibre suggère un encombrement. À elle seule, une courbe statique de densité ne fournit ni vitesse de migration ni durée de résidence d’un ion sur le métal.

### Q31

> [!INDICATION]
> Parmi les deux profils donnés, identifier celui dont la densité au départ est compatible avec la taille des ions.

> [!INDICATION]
> Placer l’origine de ce profil au bord extérieur de la zone compacte. Utiliser Q27 pour évaluer la charge qui resterait à loger dans cette zone.

> [!INDICATION]
> Quelle grandeur obtient-on en divisant une charge par unité d’aire par une charge par unité de volume ?

#### Solution

On estime la densité de charge maximale en module à $\rho_{\max}\sim1\,e\,\text{Å}^{-3}$. D’après les données, le profil diffus atteint cette densité de contact pour $310\,\mathrm{mV}$. Si l’on fait commencer ce profil au bord externe de la couche compacte, la Q27 donne pour la couche diffuse une charge par unité de surface de $-0{,}15\,e\,\text{Å}^{-2}$.

Pour la charge de surface indiquée à $400\,\mathrm{mV}$, la couche compacte doit donc compenser la différence entre les deux charges surfaciques. L’hypothèse d’une couche compacte uniformément saturée donne

$$\rho_{\max}\delta\simeq\sigma_0(400\,\mathrm{mV})-\sigma_0(310\,\mathrm{mV})$$

$$\boxed{\delta\sim\frac{(0{,}85-0{,}15)\,e\,\text{Å}^{-2}}{1\,e\,\text{Å}^{-3}}}$$

$$\boxed{\delta\sim0{,}7\,\text{Å}}$$

Cette épaisseur est de l’ordre d’un diamètre ionique, soit **une monocouche adsorbée**. Il s’agit d’un bilan de charge approché.

> [!METHODE]
> Faire le bilan sur un carré de paroi d’aire $1\,\text{Å}^2$. Sur les $0{,}85$ charges élémentaires à compenser en moyenne, la partie diffuse en apporte $0{,}15$. Le reste impose d’occuper une fraction importante des sites de la première couche. Employer la densité de contact de $32\,e\,\text{Å}^{-3}$ reviendrait à conserver l’incohérence mise en évidence en Q29.

### Q32

> [!INDICATION]
> Reprendre les deux conditions imposées au volume de mesure en Q8 et Q9. Les appliquer à la longueur locale de variation du profil ionique.

#### Solution

**Non, au voisinage immédiat du métal.** Une description locale continue exige un volume contenant beaucoup d’ions, assez petit pour que la densité y varie peu. La figure 2 fait apparaître une variation considérable sur une fraction de diamètre ionique. Ces deux exigences sont incompatibles dans cette zone. Le modèle continu peut redevenir pertinent plus loin, dans la couche diffuse.

**Lien avec la première partie.** À l’extérieur de la couche compacte, le profil moyen plan peut être défini par une moyenne statistique ou sur une grande aire parallèle au métal. Une telle moyenne n’efface pas la taille finie des ions dans la direction normale à la paroi.

## III — Quelques aspects de l’interaction entre colloïdes

**Rappel de cours.** Le travail élémentaire reçu pour apporter une charge $dQ$ à un conducteur au potentiel $V$ est $V\,dQ$. Le travail reçu lors du déplacement d’un point d’application est le produit scalaire de la force extérieure par le déplacement. La force électrique recherchée sera déduite du travail de l’opérateur qui la compense.

### Q33

> [!INDICATION]
> Considérer la symétrie par rapport au plan situé à mi-distance des deux surfaces. Quelles grandeurs changent de signe ?

> [!INDICATION]
> Tester la possibilité d’un minimum négatif en examinant le signe de la dérivée seconde dans l’équation de Poisson-Boltzmann.

#### Solution

Les deux surfaces étant identiques et au même potentiel, $V$ est symétrique par rapport au plan médian et $E$ antisymétrique. Les relations de symétrie sont

$$V(\ell-x)=V(x)$$

$$E(\ell-x)=-E(x)$$

Un minimum intérieur négatif contredirait l’équation de Q14, qui imposerait alors $V''<0$. Un minimum nul avec pente nulle donnerait la solution identiquement nulle, incompatible avec $V_c>0$.

Ainsi $V$ est positif et strictement convexe. Le champ $E=-V'$ est strictement décroissant. En notant $V_m$ le potentiel médian, leurs allures sont les suivantes.

| Grandeur | $0^+$ | Première moitié | $\ell/2$ | Seconde moitié | $\ell^-$ |
|---|---|---|---|---|---|
| $V$ | $V_c$ | décroît | minimum $V_m>0$ | croît | $V_c$ |
| $E$ | $\sigma_0/\varepsilon$ | décroît | $0$ | décroît | $-\sigma_0/\varepsilon$ |

La pente du graphe de $E$ vaut $-V''$. Elle est plus négative près des parois, où $V$ est plus grand, et reste strictement négative au milieu. Le potentiel a une tangente horizontale au milieu. **Le champ s’y annule alors que le potentiel reste positif.**

> [!PIEGE]
> Le milieu de l’entrefer est un plan de symétrie. L’électrode de référence, elle, est placée dans le bain loin des colloïdes. On ne peut pas transporter cette condition de référence au milieu de l’entrefer.

### Q34

> [!INDICATION]
> Pour a) à c), compter les surfaces alimentées et les surfaces en mouvement. Dans $dU$, identifier les deux produits dont la différentielle permettrait de faire apparaître $dT$ et $dV_c$.

> [!INDICATION]
> Pour d), tracer le rectangle correspondant aux deux ordres possibles des opérations de charge et de rapprochement. Sur chaque côté, barrer les différentielles nulles.

> [!INDICATION]
> Pour e), faire varier la séparation finale à potentiel fixé. Pour étudier le signe, examiner comment la pente du potentiel à gauche réagit à un déplacement de la limite droite.

#### Solution

**a) Travail reçu.** Chaque surface reçoit la charge $dQ_c$ au potentiel $V_c$. Seule la seconde se déplace. Le travail reçu par le système est donc

$$\boxed{\delta W=2V_c\,dQ_c+F_{\mathrm{op}}\,d\ell}$$

À l’équilibre mécanique, $F_{\mathrm{op}}=-F$. On considère la force d’interaction, la pression du bain extérieur étant compensée.

**b) Énergie interne.** La transformation réversible apporte la chaleur $T\,dS$. Le premier principe donne

$$\boxed{dU=T\,dS+2V_c\,dQ_c+F_{\mathrm{op}}\,d\ell}$$

**c) Variables imposées.** Pour remplacer $S$ et $Q_c$ par $T$ et $V_c$, on pose

$$\boxed{G=U-TS-2V_c Q_c}$$

La règle du produit donne séparément

$$d(TS)=T\,dS+S\,dT$$

$$d(2V_cQ_c)=2V_c\,dQ_c+2Q_c\,dV_c$$

En soustrayant ces deux expressions de $dU$, les termes en $dS$ et $dQ_c$ disparaissent. On trouve

$$\boxed{dG=-S\,dT-2Q_c\,dV_c+F_{\mathrm{op}}\,d\ell}$$

**d) Deux chemins isothermes.** On note $\sigma_0(\ell,u)$ la charge surfacique au potentiel commun $u$, à $T$ fixé. À séparation infinie, on retrouve sur chaque face la charge d’une surface isolée calculée en Q25.

$$\boxed{\sigma_0(\ell_\infty,u)=\frac{2\varepsilon V_T}{\lambda_D}\sinh\left(\frac{u}{2V_T}\right)}$$

Le tableau indique le terme qui contribue à la variation de $G$ sur chaque portion du trajet. La température est constante sur tout le rectangle.

| Chemin | Première opération | Deuxième opération |
|---|---|---|
| 1 | Charge à l’infini, $-2Q_c\,dV_c$ | Rapprochement sous $V_0$, $F_{\mathrm{op}}\,d\ell$ |
| 2 | Rapprochement sans charge, travail nul | Charge à $\ell_0$, $-2Q_c\,dV_c$ |

On charge d’abord les surfaces infiniment éloignées jusqu’à $V_0$, puis on les rapproche à potentiel fixé jusqu’à $\ell_0$. Il vient

$$\Delta G_1=-2A\int_0^{V_0}\sigma_0(\ell_\infty,u)\,du+\int_{\ell_\infty}^{\ell_0}F_{\mathrm{op}}(V_0,\ell)\,d\ell$$

On peut aussi les rapprocher à potentiel nul, puis les charger à séparation constante. À potentiel nul, le champ et la force d’interaction étudiée sont nuls. On obtient

$$\Delta G_2=-2A\int_0^{V_0}\sigma_0(\ell_0,u)\,du$$

Comme les états initial et final sont communs aux deux chemins, les variations de $G$ sont égales. On en déduit la relation (6).

$$\boxed{\int_{\ell_\infty}^{\ell_0}F_{\mathrm{op}}(V_0,\ell)\,d\ell=2A\int_0^{V_0}\left[\sigma_0(\ell_\infty,u)-\sigma_0(\ell_0,u)\right]du}$$

**e) Force et signe.** On dérive par rapport à la borne $\ell_0$ à $V_0$ fixé. Dans le membre de droite, seule la charge à distance finie dépend de cette borne. Il vient

$$F_{\mathrm{op}}(V_0,\ell_0)=-2A\int_0^{V_0}\frac{\partial\sigma_0}{\partial\ell}(\ell_0,u)\,du$$

En changeant le signe de la force de l’opérateur, on trouve

$$\boxed{F(V_0,\ell_0)=2A\int_0^{V_0}\frac{\partial\sigma_0}{\partial\ell}(\ell_0,u)\,du}$$

Pour $u>0$, montrons qu’écarter les surfaces augmente leur charge à potentiel fixé. Notons $V(x,\ell,u)$ le potentiel. On suppose le profil régulier et on pose $w(x)=\partial_\ell V(x,\ell,u)$ en gardant $x$ et $u$ fixes. En dérivant l’équation de Q14, on obtient

$$w''=\frac{\cosh(V/V_T)}{\lambda_D^2}\,w$$

Le potentiel de gauche est fixe, donc $w(0)=0$. À droite, la valeur imposée est $V(\ell,\ell,u)=u$. La position où l’on évalue le potentiel se déplace en même temps que varie le paramètre $\ell$. La dérivée totale donne donc

$$V'(\ell^-)+w(\ell)=0$$

On en déduit $w(\ell)=-V'(\ell^-)$. Cette valeur est strictement négative d’après Q33. Si $w'(0)$ était strictement positif, $w$ deviendrait positif puis le resterait, car $w''$ serait alors positif et la pente augmenterait. Une pente nulle donnerait $w$ identiquement nul. Ainsi $w'(0)<0$.

Or $\sigma_0=-\varepsilon V'(0^+)$. Par conséquent $\partial_\ell\sigma_0=-\varepsilon w'(0)$ est strictement positif. Pour $V_0>0$, **la force est répulsive**. Elle le reste pour $V_0<0$ par imparité de la charge en $u$ et inversion des bornes. Elle s’annule pour $V_0=0$.

> [!METHODE]
> Une vérification rapide consiste à égaler les dérivées croisées de $G$, supposée deux fois continûment différentiable. On retrouve directement $\partial F/\partial V_c=2A\,\partial\sigma_0/\partial\ell$ à température constante. L’intégration en potentiel à partir de la configuration déchargée redonne la formule de e).

### Q35

> [!INDICATION]
> Comparer les portées de l’attraction et de la répulsion lorsque la quantité de sel varie. Raisonner ensuite en termes de travail à fournir pour rapprocher les particules.

#### Solution

À $T$, $Z$ et $\varepsilon$ fixés, $\lambda_D$ est proportionnelle à $n_\infty^{-1/2}$. Une augmentation de la concentration ionique raccourcit donc la portée de la répulsion en $\exp(-\ell/\lambda_D)$. L’attraction de van der Waals en $1/\ell^3$ reste inchangée dans ce modèle.

La barrière d’énergie qui empêche le rapprochement peut devenir comparable à $k_B T$ ou disparaître. Les fluctuations thermiques permettent alors aux particules d’atteindre la zone attractive de courte portée. **L’ajout de sel peut provoquer l’agrégation.**

À très grande distance, l’attraction décroît moins vite que la répulsion exponentielle. Cela ne suffit pas à assurer une agrégation rapide, car les particules peuvent encore rencontrer une barrière répulsive à distance intermédiaire.

### Q36

> [!INDICATION]
> Quelles grandeurs s’additionnent lors de l’agrégation ? Calculer le rayon à partir du volume avant de déterminer l’aire exposée au liquide.

#### Solution

Pour un agrégat compact sans vide, l’addition des volumes donne $R_N=aN^{1/3}$. La charge totale est $NQ_1$. En posant $\sigma_1=Q_1/(4\pi a^2)$, la charge moyenne par unité de surface externe vaut

$$\boxed{\sigma_N=\sigma_1 N^{1/3}}$$

Le module de la charge croît plus vite que l’aire. La densité surfacique augmente en valeur absolue, ce qui renforce la répulsion envers les colloïdes de même signe. **L’effet de charge seul freine la poursuite de la croissance.**

> [!PIEGE]
> Le dispositif précédent maintenait le potentiel constant. La Q36 précise une autre hypothèse, l’addition des charges des grains. À fraction de remplissage constante, d’éventuels vides ajouteraient un facteur géométrique sans changer la puissance de $N$.

### Q37

> [!INDICATION]
> Décomposer la formation d’un agrégat en deux événements successifs. Que faut-il pour que deux colloïdes se rencontrent, puis pour qu’ils restent liés ?

> [!INDICATION]
> Pour discuter le rôle de la taille, comparer son effet sur la mobilité à son effet sur la surface offerte aux collisions.

#### Solution

Notons $R$ le rayon d’un grain ou d’un agrégat. Sa mobilité mécanique, rapport de la vitesse limite à la force motrice, vaut $1/(6\pi\eta R)$ dans le modèle de Stokes. La relation d’Einstein de Q13 fait intervenir cette mobilité sous la forme $\mu/q$ pour une particule chargée. Dans le même modèle brownien, le coefficient de diffusion du grain est donc

$$D_{\mathrm{col}}=\frac{k_B T}{6\pi\eta R}$$

La vitesse d’agrégation dépend de **la fréquence des rencontres** et de **la probabilité d’adhésion lors d’une rencontre**.

- À taille fixée, la fréquence des rencontres par unité de volume augmente comme le carré de la concentration en colloïdes pour des collisions binaires en milieu dilué. La diffusion brownienne est plus rapide à température élevée et à faible viscosité. Des particules plus grandes offrent une cible plus large mais diffusent plus lentement. Le brassage et, pour des tailles différentes, la sédimentation différentielle facilitent aussi les rencontres.
- L’adhésion dépend de la barrière d’énergie rapportée à $k_B T$, donc de la charge des particules, de l’écrantage par les ions et de l’intensité de l’attraction. La croissance modifie ces paramètres et réduit le nombre d’objets libres. Un cisaillement intense peut aussi briser les agrégats.

**Exemple de raisonnement cinétique.** Si $K$ est le coefficient de rencontre de deux grains identiques, $c$ leur concentration et $p$ la probabilité de collage par rencontre, le nombre de collisions efficaces par unité de volume et de temps est estimé par

$$r=\frac12 pKc^2$$

Chaque paire serait comptée deux fois en partant successivement de chacun de ses membres. Le facteur $1/2$ corrige ce double comptage. Un brassage peut augmenter $K$ tout en diminuant la proportion d’assemblages durables.

## Bilan

**Trois contrôles à refaire sur une copie.**

1. **Les échelles de longueur.** En Q4, retrouver $L$ en comparant une énergie à une force. En Q15, retrouver $\lambda_D$ par le coefficient de la dérivée seconde. Avant de conclure à une description continue, comparer aussi la variation locale à la taille des particules, comme en Q9 et Q32.
2. **Les signes et les limites.** Une paroi positive attire une charge diffuse négative. Son intégrale compense la charge de la paroi. À faible potentiel, les expressions générales du champ, de la charge et de la capacité doivent redonner toutes les formules linéaires. À forte tension, vérifier si les ions prévus tiennent dans le volume disponible.
3. **Les contraintes extérieures.** En Q34, la source alimente deux faces et l’opérateur en déplace une seule. En Q36, les charges des grains s’additionnent. Identifier ce qui est maintenu constant avant de prédire l’effet d’un rapprochement ou d’une croissance.

Pour retravailler ce sujet, on peut refaire la Q23 sans le formulaire, puis reconstruire les deux chemins de Q34 à partir de la seule expression du travail. Ces deux techniques, l’intégrale première et la comparaison de chemins réversibles, s’appliquent aussi aux oscillateurs conservatifs et aux condensateurs à armatures mobiles.
