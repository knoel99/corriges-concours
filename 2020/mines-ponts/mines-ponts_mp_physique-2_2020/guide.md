# Mines-Ponts MP — Physique 2 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pourquoi un bon conducteur de l'électricité est-il aussi, en général, un bon conducteur de la chaleur ? Dans un métal, les électrons peuvent transporter les deux. L'épreuve demande de tirer de cette idée une prédiction quantitative, puis de construire un test qui ne présuppose pas la loi à vérifier.

| Partie | Ce que l'on cherche | Outils utiles |
|---|---|---|
| I, Q1–Q4 | La conductivité électrique $\sigma$ d'un fil très peu résistant | Notices, lois de Kirchhoff, loi d'Ohm, limites d'erreur |
| II, Q5–Q14 | Le coefficient de Lorenz $\kappa=\lambda/(\sigma T)$ | Dynamique moyenne, probabilités de collision, flux, équipartition, isotropie |
| III, Q15–Q24 | La conductivité thermique $\lambda$ d'une plaque | Calorimétrie, équation de diffusion, conditions aux limites, série de cosinus |

**Gestion des 3 h, sans calculatrice.** On peut réserver 30 min à la partie I, 65 min à la partie II, 75 min à la partie III et 10 min aux vérifications. Les questions Q1, Q4, Q5, Q15 et Q16 sont des points d'entrée indépendants ou presque. Les passages qui méritent du temps sont le sens de la moyenne en Q6, le facteur géométrique en Q12 et le traitement du mode constant en Q18–Q20. Pour les applications numériques, conserver les quotients non arrondis jusqu'au résultat final.

## Partie I — Détermination expérimentale de la conductivité électrique du cuivre

Deux questions différentes se posent : l'appareil peut-il résoudre une si petite résistance et, même s'il la résout, mesure-t-il bien la tension et le courant du fil ? La première question relève de la notice, la seconde du câblage.

### Q1
> [!INDICATION]
> Comparer la valeur affichée aux calibres disponibles. Dans la colonne « précision », convertir les unités de résolution en ohms avant de les ajouter au terme en pourcentage.

#### Solution

La lecture tient dans le plus petit calibre, $500\,\Omega$. Passer à un calibre supérieur augmenterait le pas d'affichage. Sur le calibre choisi, une unité de résolution, ou UR, vaut $0{,}1\,\Omega$ : l'affichage ne comporte qu'une unité de résolution au-dessus de zéro.

La spécification « $0{,}3\,\%$ L + 3 UR » porte sur la **lecture** L, non sur la pleine échelle. Elle donne

$$\Delta R_{\max}=0{,}003\times0{,}1\,\Omega+3\times0{,}1\,\Omega\simeq0{,}3\,\Omega.$$

Le résultat instrumental est **$(0{,}1\pm0{,}3)\,\Omega$**. La limite relative est voisine de $300\,\%$ ; ce n'est pas une détermination exploitable de la résistance du cuivre.

> [!PIEGE]
> La résolution n'est pas la précision. Ici, prendre un demi-pas d'affichage comme seule incertitude ferait disparaître le terme dominant explicitement annoncé par le constructeur.

### Q2
> [!INDICATION]
> Pour chaque montage, suivre les deux fils du voltmètre : la chute de tension dans l'ampèremètre fait-elle partie de la tension lue ?

> [!INDICATION]
> Si le voltmètre est directement aux bornes de la résistance, appliquer la loi des nœuds avant de former $U_i/I_i$.

#### Solution

**V englobe A et le fil : longue dérivation.** Le courant lu est bien celui du fil, mais la tension lue est la somme de deux chutes de tension. Le rapport mesuré est $R_i=R+R_A$. L'erreur relative vaut

$$\varepsilon_{\mathrm L}=\frac{R_A}{R}.$$

**V englobe seulement le fil : courte dérivation.** La tension lue est maintenant celle du fil. En revanche, A mesure le courant total des deux branches :

$$I_i=\frac{U_i}{R}+\frac{U_i}{R_V}.$$

L'appareil de mesure reconstitue donc la résistance de l'association parallèle. Il vient

$$\begin{aligned}
R_i&=\frac{RR_V}{R+R_V},\\
\varepsilon_{\mathrm C}&=\frac{R}{R+R_V}.
\end{aligned}$$

Ces formules attribuent $\varepsilon_i$ à chacun des montages par le branchement de V. Si le montage 1 englobe A dans la mesure de tension, alors $\varepsilon_1=\varepsilon_{\mathrm L}$ et $\varepsilon_2=\varepsilon_{\mathrm C}$ ; si les numéros sont inversés, on permute les indices. Les connexions ne sont pas visibles dans la version texte de la figure 1.

La courbe L descend de l'infini vers zéro. La courbe C part de zéro, croît puis tend vers $1$ par valeurs inférieures. Voici le tracé qualitatif commun en échelles logarithmiques :

```text
ε
^  L
|   \
1....\.....................................  ε = 1
|     \                          _______ C
|      \                   _____/
|       \              ___/
|        \          __/
|         \       /
|          \    /
|           \ /
|            ×
|          /   \
|        C       L
+------------|----------------------------> R
             Rc
```

L'égalité des erreurs conduit à $R_c^2-R_AR_c-R_AR_V=0$. Sa racine positive est

$$R_c=\frac{R_A+\sqrt{R_A^2+4R_AR_V}}{2}.$$

Pour $R<R_c$, la courte dérivation est meilleure. Dans l'expérience, même avec $R$ de l'ordre de $0{,}1\,\Omega$, le rapport $R/R_V$ est de l'ordre de $10^{-8}$ sur le calibre de tension utilisé. Au contraire, la spécification de chute de tension à $10\,\mathrm A$ donne seulement une borne de $70\,\mathrm{m\Omega}$ sur $R_A$, pas l'assurance que $R_A$ soit négligeable devant le fil. **On retient la courte dérivation : les prises de tension sont sur le cuivre seul.**

> [!METHODE]
> Pour une faible résistance, il est plus facile de rendre négligeable le courant de fuite du voltmètre que la chute de tension de l'ampèremètre. Cette comparaison explique le choix sans avoir à mémoriser les mots « amont » et « aval ».

### Q3
> [!INDICATION]
> Choisir les calibres à partir des deux affichages et non de l'ordre de grandeur de la résistance. Former le quotient avec la tension en volts.

> [!INDICATION]
> Trois évaluations sont distinctes : la valeur centrale, la limite d'erreur en ohms et la limite relative. Pour comparer avec Q1, utiliser la même notion de précision dans les deux méthodes.

#### Solution

Le courant dépasse $500\,\mathrm{mA}$ : il faut le calibre $10\,\mathrm A$. La tension tient dans le calibre $500\,\mathrm{mV}$. Avec le câblage de Q2, le courant du voltmètre est négligeable et la valeur centrale est

$$R_{\mathrm m}=\frac{0{,}2875}{5{,}23}\,\Omega.$$

Elle est très proche de $0{,}055\,\Omega$, légèrement par défaut : en effet $5{,}23\times0{,}055>0{,}2875$. L'arrondi direct à **un chiffre significatif** est donc **$5\times10^{-2}\,\Omega$**. Pour les calculs suivants, on conserve le quotient, non cet arrondi.

| Appareil | Limite absolue issue de la notice | Limite relative |
|---|---|---|
| V | $0{,}003\,U+0{,}2\,\mathrm{mV}\simeq1{,}1\,\mathrm{mV}$ | $0{,}37\,\%$ |
| A | $0{,}01\,I+0{,}030\,\mathrm A\simeq0{,}082\,\mathrm A$ | $1{,}6\,\%$ |

Pour majorer l'erreur sur le quotient au premier ordre, on considère des erreurs de sens opposés sur le numérateur et le dénominateur. Leurs **valeurs absolues relatives s'ajoutent**. Avec les valeurs non arrondies,

$$\frac{\Delta R}{R}\simeq\frac{\Delta U}{U}+\frac{\Delta I}{I}\simeq1{,}9\,\%.$$

La seconde méthode situe donc $R$ autour de $55\,\mathrm{m\Omega}$ à environ $1{,}1\,\mathrm{m\Omega}$ près. Le passage de $300\,\%$ à environ $2\,\%$ représente **un gain de l'ordre de 150 sur la précision relative**.

Pour améliorer l'expérience, on relève la caractéristique à plusieurs intensités, en inversant aussi la polarité. Une pente ajustée réduit l'effet de la dispersion ; une tension parasite constante apparaît dans l'ordonnée à l'origine et non dans la pente. On place les contacts de tension à l'intérieur des contacts de courant, aux extrémités de la longueur effectivement étudiée. Il faut maintenir le bain agité et vérifier que la pente ne varie pas avec l'échauffement du fil.

> [!METHODE]
> Un courant plus fort n'est pas toujours préférable. Par exemple, juste sous $500\,\mathrm{mA}$, le fil donnerait environ $27\,\mathrm{mV}$ ; le calibre de courant plus précis ramènerait la somme des limites relatives vers $1{,}4\,\%$. C'est le couple de calibres qu'il faut optimiser. Répéter les mesures ne supprime pas, à lui seul, une erreur d'étalonnage.

### Q4
> [!INDICATION]
> Relier le champ électrique à la tension par la longueur et la densité de courant au courant par la section. Vérifier que la dimension transversale fournie est un diamètre.

#### Solution

Pour un fil homogène de longueur $\ell_f$ et de section $S$, la loi locale $j=\sigma E$ donne $I/S=\sigma U/\ell_f$. La section du cuivre est celle d'un disque de rayon $1{,}0\,\mathrm{mm}$, soit environ $3{,}1\times10^{-6}\,\mathrm{m^2}$. La résine n'intervient pas dans cette section conductrice.

$$\boxed{\sigma=\frac{\ell_f I}{S U}=\frac{4\ell_f I}{\pi d^2U}\simeq5{,}8\times10^7\,\mathrm{S\,m^{-1}}.}$$

La valeur correspond à la température du bain, voisine de $20\,^\circ\mathrm C$. L'enroulement change l'encombrement, pas la longueur du trajet du courant.

## Partie II — Relation entre conductivités thermique et électrique dans un métal

On passe de la vitesse de **dérive**, qui fixe le courant électrique, à la vitesse d'**agitation**, qui intervient dans le transport de chaleur. Elles n'ont ni la même origine, ni le même ordre de grandeur. C'est le temps de relaxation commun aux deux calculs qui permettra de former le rapport de Wiedemann-Franz.

### Q5
> [!INDICATION]
> Écrire les deux forces avec leur signe. Une fois la vitesse stationnaire trouvée, reprendre le signe de la charge dans la définition du courant.

#### Solution

Pour un électron de charge $-e$, le champ exerce la force $-e\vec E$. Le terme de frottement s'oppose à la vitesse. L'équation différentielle est

$$\frac{d\vec v}{dt}+\frac{\vec v}{\tau}=-\frac{e}{m}\vec E.$$

Pour un champ constant, la différence à la solution stationnaire décroît exponentiellement avec la constante de temps $\tau$. En annulant l'accélération, on trouve

$$\vec v_{\mathrm{lim}}=-\frac{e\tau}{m}\vec E.$$

La densité volumique de charge mobile est $-ne$. En la multipliant par la vitesse de dérive, on obtient un courant dans le **même** sens que le champ :

$$\vec j=\frac{ne^2\tau}{m}\vec E.$$

Ainsi **$\sigma=ne^2\tau/m$**. Le frottement de cette description continue aura, en Q7, le sens d'un effet moyen des chocs.

### Q6
> [!INDICATION]
> Construire les deux branches « choc » et « pas de choc ». Distinguer la valeur sur une branche de la moyenne calculée avant de savoir quelle branche sera réalisée.

> [!INDICATION]
> Se demander à quel ordre contribue l'accélération entre un choc éventuel et la fin du petit intervalle de temps.

#### Solution

Conditionnons le calcul par l'état du porteur à $t$. Sur l'intervalle de durée $dt$ :

- sans choc, de probabilité $1-dt/\theta$, la force électrique agit pendant tout l'intervalle : l'impulsion devient $\vec p_i(t)+\vec f_Cdt$ ;
- avec choc, de probabilité $dt/\theta$, l'impulsion est réinitialisée. À la fin de l'intervalle, c'est l'impulsion de sortie $\vec p_{i,0}^+$, augmentée d'une contribution d'ordre $dt$ au plus.

Dans la moyenne, la correction de la seconde branche est d'ordre $dt^2$. Pour la même raison, pondérer $\vec f_Cdt$ par $1-dt/\theta$ ou par $1$ ne change pas le résultat au premier ordre. On a donc

$$\mathbb E_t[\vec p_i(t+dt)]=\frac{dt}{\theta}\langle\vec p_{i,0}^+\rangle_{\mathrm{choc}}+\left(1-\frac{dt}{\theta}\right)\vec p_i(t)+\vec f_Cdt+o(dt).$$

L'écriture abrégée du sujet donne la valeur après choc dans la branche correspondante. **L'égalité pondérée concerne une moyenne ; une trajectoire individuelle ne se partage pas entre les deux branches.**

### Q7
> [!INDICATION]
> Moyenner avant de passer à la limite. Quelle direction privilégiée resterait juste après un choc qui randomise complètement la vitesse ?

#### Solution

Le taux de collision est le même pour tous les porteurs. En sommant la relation de Q6 puis en retranchant la moyenne initiale, on trouve

$$\frac{\vec p(t+dt)-\vec p(t)}{dt}=\vec f_C+\frac{\langle\vec p_{i,0}^+\rangle-\vec p(t)}{\theta}+o(1).$$

L'hypothèse de relaxation complète au choc signifie que, dans le référentiel du matériau, aucune direction ne subsiste en moyenne juste après collision. Ce n'est **pas** l'énergie cinétique qui s'annule, mais la moyenne du vecteur impulsion. On aboutit à

$$\boxed{\frac{d\vec p}{dt}=\vec f_C-\frac{\vec p}{\theta}.}$$

En posant $\vec p=m\langle\vec v\rangle$, on reconnaît la dynamique de Q5. Par identification, **$\theta=\tau$**. Si les chocs conservaient en partie la direction incidente, cette identification du temps de relaxation au temps caractéristique des collisions ne découlerait pas du seul taux de collision.

### Q8
> [!INDICATION]
> Écrire une probabilité de survie au moyen d'une probabilité conditionnelle. Pour obtenir ensuite la durée moyenne, identifier la densité de la date du prochain choc.

#### Solution

La probabilité de traverser le dernier intervalle $[t,t+dt]$ sans collision, sachant qu'aucune n'a encore eu lieu, est $1-dt/\tau$ au premier ordre. Il vient

$$\Pi(t+dt)=\Pi(t)(1-dt/\tau)+o(dt).$$

Le passage à la limite donne $\Pi'=-\Pi/\tau$. Au départ, l'intervalle à parcourir est de durée nulle, donc $\Pi(0)=1$. On en déduit

$$\boxed{\Pi(t)=e^{-t/\tau}.}$$

La différence $\Pi(s)-\Pi(s+ds)$ est la probabilité que le premier choc se produise entre $s$ et $s+ds$. La densité de la durée du vol est donc $e^{-s/\tau}/\tau$. Sa moyenne se calcule par parties :

$$\begin{aligned}
\langle s\rangle&=\int_0^\infty s\,\frac{e^{-s/\tau}}{\tau}\,ds\\
&=\left[-s e^{-s/\tau}\right]_0^\infty+\int_0^\infty e^{-s/\tau}\,ds\\
&=\tau.
\end{aligned}$$

**Le temps de vol moyen vaut $\tau$**, même si les durées individuelles sont distribuées et non toutes égales à $\tau$.

### Q9
> [!INDICATION]
> Pendant un petit temps, quels électrons ont le temps d'atteindre la section ? Faire le comptage séparément pour les deux sens et orienter le flux vers les $x$ croissants.

> [!INDICATION]
> L'énergie portée à la traversée dépend du lieu de la dernière thermalisation, pas seulement de la température de la section traversée.

#### Solution

Les électrons dirigés vers la droite sont de densité $n/2$. Ceux qui traversent $S$ pendant $dt$ occupent, juste avant la traversée, un volume $Sv\,dt$. Il y a le même nombre de passages de droite à gauche. Le flux de particules résultant est nul, mais le flux d'énergie peut ne pas l'être.

Dans l'approximation du sujet, on remplace la distance depuis le dernier choc thermalisant par le libre parcours moyen $\ell=v\tau$. Une particule venant de gauche transporte alors l'énergie moyenne $E_T(x-\ell)$ ; une particule venant de droite transporte $E_T(x+\ell)$. La soustraction des énergies traversant $S$, puis la division par $S\,dt$, donnent

$$\boxed{j_q=\frac{nv}{2}\left[E_T(x-v\tau)-E_T(x+v\tau)\right].}$$

> [!METHODE]
> Le remplacement du vol aléatoire par le vol moyen est une approximation pour un profil quelconque. Si l'on conservait la distribution de Q8, il faudrait moyenner la différence des énergies sur les distances de vol. Au premier ordre en gradient, cette différence est linéaire en la distance : seule sa moyenne intervient alors.

### Q10
> [!INDICATION]
> Comparer le libre parcours moyen à la distance sur laquelle varie notablement la température. Dans la différence des deux énergies, repérer les termes du développement limité qui s'annulent.

#### Solution

On suppose le régime stationnaire, le milieu localement à l'équilibre thermique lors de la réémission après choc et les deux sens de déplacement équiprobables. Le profil est régulier et varie peu sur la distance $\ell=v\tau$ ; $v$ et $\tau$ sont évalués à la température locale. Les développements de part et d'autre de $x$ donnent

$$E_T(x-\ell)-E_T(x+\ell)\simeq-2\ell\,\frac{dE_T}{dx}.$$

L'énergie moyenne dépend de $x$ par la température. Par définition de la capacité thermique **par électron**, on a

$$\frac{dE_T}{dx}=C_V\frac{dT}{dx}.$$

En reportant dans le bilan de section, on obtient

$$j_q\simeq-nv^2\tau C_V\frac{dT}{dx}.$$

C'est la loi de Fourier unidimensionnelle avec **$\lambda=nv^2\tau C_V$**. Si la droite est plus chaude que la gauche, le gradient est positif et le flux négatif, comme attendu.

> [!PIEGE]
> $C_V$ n'est pas ici une capacité volumique. C'est $nC_V$ qui s'exprime en $\mathrm{J\,m^{-3}\,K^{-1}}$. Son produit par $v^2\tau$, en $\mathrm{m^2\,s^{-1}}$, a bien l'unité d'une conductivité thermique.

### Q11
> [!INDICATION]
> Compter les termes quadratiques de l'énergie cinétique dans le modèle demandé, avant d'utiliser l'équipartition.

#### Solution

Il n'y a qu'une composante de vitesse. Sa contribution à l'énergie moyenne est $k_BT/2$ :

$$\frac12m v^2=\frac12 k_BT.$$

La vitesse $v$ est quadratique moyenne, de sorte que $v^2=k_BT/m$. En dérivant l'énergie par rapport à $T$, on trouve $C_V=k_B/2$. L'expression de Q10 devient

$$\boxed{\lambda_{\mathrm{1D}}=\frac{n k_B^2T\tau}{2m}.}$$

La vitesse utilisée ici n'est pas celle de Q5 : un flux thermique existe en présence d'un gradient de température même lorsque le champ électrique est nul.

### Q12
> [!INDICATION]
> Former d'abord le rapport dans le modèle déjà résolu. Pour changer de dimension, examiner séparément l'énergie d'une particule et son mouvement selon la normale à la section.

> [!INDICATION]
> Le nombre de particules qui traversent la section et la position de leur dernière collision font tous deux intervenir la vitesse projetée.

#### Solution

En divisant le résultat de Q11 par $\sigma T$, avec $\sigma=ne^2\tau/m$, on élimine $n$, $m$, $\tau$ et $T$ :

$$\boxed{\kappa_{\mathrm{cl,1D}}=\frac12\left(\frac{k_B}{e}\right)^2.}$$

En trois dimensions, un porteur d'abscisse de vitesse $v_x$ traverse la section à un taux proportionnel à $|v_x|$ et provient d'une distance projetée $|v_x|\tau$. Dans le coefficient de transport selon $x$, la grandeur à moyenner est donc $v_x^2$. Par isotropie, les trois moyennes quadratiques sont égales et leur somme vaut $v^2$. Il vient

$$\lambda_{\mathrm{3D}}=\frac13 n C_Vv^2\tau.$$

L'équipartition donne maintenant $v^2=3k_BT/m$ et $C_V=3k_B/2$. Autrement dit, $\langle v_x^2\rangle$ n'a pas changé à température donnée, mais chaque électron transporte l'énergie associée aux trois composantes. On trouve

$$\boxed{\kappa_{\mathrm{Drude}}=\frac32\left(\frac{k_B}{e}\right)^2.}$$

> [!PIEGE]
> Remplacer seulement $v^2$ par sa valeur tridimensionnelle oublierait la projection du mouvement. Inversement, introduire un facteur $1/3$ dans la conductivité électrique de Q5 serait injustifié : l'équation vectorielle de dérive donne déjà chaque composante du courant.

### Q13
> [!INDICATION]
> Garder la formule de transport tridimensionnelle, mais changer les deux ingrédients microscopiques fournis par le modèle de Sommerfeld. Éliminer l'énergie de Fermi à l'aide de la vitesse de Fermi.

#### Solution

Avec la vitesse $v_F$, le rapport des deux conductivités s'écrit, après simplification de $n\tau$,

$$\frac{\lambda}{\sigma T}=\frac{mv_F^2}{3e^2}\,\frac{C_V}{T}.$$

La capacité par électron donnée dans l'énoncé vérifie

$$\frac{C_V}{T}=\frac{\pi^2}{2}\frac{k_B^2}{\epsilon_F}.$$

Comme $mv_F^2=2\epsilon_F$, la dépendance en énergie de Fermi disparaît. Le résultat est

$$\boxed{\frac{\lambda}{\sigma T}=\kappa_{\mathrm S}=\frac{\pi^2}{3}\left(\frac{k_B}{e}\right)^2.}$$

Le rapport est indépendant du métal dans les hypothèses de transport de l'énoncé. L'unité peut se lire directement sur $k_B/e$, en $\mathrm{V\,K^{-1}}$ : $\mathrm{V^2\,K^{-2}}$ équivaut à $\mathrm{W\,\Omega\,K^{-2}}$.

### Q14
> [!INDICATION]
> Comparer deux modèles de même dimension. Puis comparer des énergies, et non la température en kelvins à l'énergie de Fermi en électron-volts.

#### Solution

Le rapport $k_B/e$ vaut environ $8{,}8\times10^{-5}\,\mathrm{V\,K^{-1}}$ avec les données du sujet. En trois dimensions, les résultats sont :

| Modèle | Coefficient en unités de $(k_B/e)^2$ | $\kappa$ en $\mathrm{W\,\Omega\,K^{-2}}$ |
|---|---:|---:|
| Classique | $3/2$ | $1{,}1\times10^{-8}$ |
| Quantique | $\pi^2/3$ | $2{,}5\times10^{-8}$ |

Le coefficient quantique est plus grand, d'un facteur $2\pi^2/9\simeq2{,}2$. Les ordres de grandeur sont voisins, mais la température ambiante correspond à $k_BT\simeq1/40\,\mathrm{eV}$, bien en dessous d'une énergie de Fermi de l'ordre de l'électron-volt. Le gaz est donc loin du régime du gaz parfait classique.

Dans le modèle quantique, $v_F^2$ est grand devant la valeur classique en $k_BT/m$. En contrepartie, la capacité thermique par électron est petite devant $k_B$ : seuls les états proches de l'énergie de Fermi participent sensiblement à la variation thermique des occupations. **C'est le produit $v^2 C_V$ qui reste du même ordre, non chacun de ses facteurs.**

## Partie III — Détermination expérimentale de la conductivité thermique du cuivre

Le flash apporte une énergie inconnue, mais sa redistribution obéit à une équation linéaire. L'amplitude de l'échauffement fixe le plateau final ; la rapidité avec laquelle la face arrière rejoint ce plateau donne la diffusivité.

### Q15
> [!INDICATION]
> Pour la masse volumique, choisir deux mesures indépendantes. Pour la capacité thermique, mettre le cuivre en contact avec un système dont on connaît la capacité thermique.

#### Solution

**Masse volumique.** Peser un morceau de cuivre nu et sec : soit $M$ sa masse. Lire le volume $V_1$ d'eau dans une éprouvette ; immerger complètement le cuivre sans emprisonner d'air et lire $V_2$. La différence des lectures est le volume de cuivre, quelle que soit sa forme. Ainsi

$$\boxed{\rho=\frac{M}{V_2-V_1}.}$$

**Capacité thermique massique.** Préparer un calorimètre contenant une masse connue $M_e$ d'eau. L'ensemble est à $T_c$ ; la capacité thermique du calorimètre avec ses accessoires est $C_{\mathrm{cal}}$, déterminée au préalable. Porter la pièce de cuivre à $T_h>T_c$ dans un bain, puis la transférer sèche et rapidement. Fermer, agiter et relever la température commune $T_f$.

Sur la durée du mélange, on néglige les pertes extérieures et on suppose les capacités thermiques constantes. Le gain d'énergie de l'ensemble eau-calorimètre est égal à la perte d'énergie du cuivre :

$$M c(T_h-T_f)=(M_ec_e+C_{\mathrm{cal}})(T_f-T_c).$$

On mesure donc

$$\boxed{c=\frac{(M_ec_e+C_{\mathrm{cal}})(T_f-T_c)}{M(T_h-T_f)}.}$$

> [!PIEGE]
> Un calorimètre isolé n'est pas un calorimètre de capacité thermique nulle. Négliger sa capacité alors qu'il se réchauffe avec l'eau conduit à sous-estimer celle du cuivre.

### Q16
> [!INDICATION]
> Isoler une tranche de plaque. Écrire le bilan avant d'introduire la loi de Fourier : cela fixe le signe du terme de diffusion.

#### Solution

La température ne dépend que de $x$ et de $t$. Pour $t>0$, le flash est terminé ; on ne met donc pas de terme de chauffage permanent au second membre. Une tranche $[x,x+dx]$ de section $S$ a pour capacité thermique $\rho c S\,dx$. La puissance qu'elle reçoit vaut le flux entrant à gauche diminué du flux sortant à droite :

$$\rho c S\,dx\,\partial_tT=Sj_q(x,t)-Sj_q(x+dx,t).$$

En divisant par le volume puis en prenant la limite, on obtient $\rho c\,\partial_tT=-\partial_x j_q$. Avec $j_q=-\lambda\partial_xT$ et $\lambda$ uniforme,

$$\boxed{\partial_tT=D\,\partial_x^2T},\qquad D=\frac{\lambda}{\rho c}.$$

La diffusivité $D$ s'exprime en $\mathrm{m^2\,s^{-1}}$. Au sommet d'une bosse de température, la courbure est négative : l'équation prévoit bien un refroidissement local.

### Q17
> [!INDICATION]
> Après substitution de la forme proposée, séparer ce qui dépend de $t$ de ce qui dépend de $x$. Ne pas perdre le cas où la constante de séparation est nulle.

#### Solution

Pour un mode $T(x,t)=f(x)g(t)$, l'équation devient $fg'=Df''g$. Là où l'on peut diviser par $fg$, on a

$$\frac{g'}{Dg}=\frac{f''}{f}.$$

Le premier membre ne dépend que de $t$, le second que de $x$ ; leur valeur commune est une constante réelle $\mu$. Les équations à résoudre sont

$$\begin{aligned}
f''&=\mu f,\\
g'&=D\mu g.
\end{aligned}$$

- Si $\mu=-k^2<0$, un mode est $[A\cos(kx)+B\sin(kx)]e^{-Dk^2t}$.
- Si $\mu=0$, $g$ est constante et $f$ affine : le produit est $A+Bx$.
- Si $\mu=q^2>0$, le produit est $[Ae^{qx}+Be^{-qx}]e^{Dq^2t}$ avant imposition des conditions aux limites.

Un seul produit n'a pas en général le profil initial requis. **La linéarité autorise une superposition**, dans laquelle seules sont conservées les formes spatiales compatibles avec les bords. Le cas $\mu=0$ permettra de représenter le plateau de température.

### Q18
> [!INDICATION]
> Traduire « isolée » en une condition sur le flux, puis sur la dérivée spatiale. Pour contrôler le signe de la constante de séparation, multiplier l'équation spatiale par $f$ et intégrer.

#### Solution

Pour $t>0$, les faces ne reçoivent ni ne perdent de chaleur dans le modèle. Par la loi de Fourier, les conditions sont de Neumann :

$$\partial_xT(0,t)=\partial_xT(L,t)=0.$$

Chaque mode peut satisfaire ces conditions si $f'(0)=f'(L)=0$. En intégrant $ff''=\mu f^2$ par parties,

$$\mu\int_0^L f^2\,dx=[ff']_0^L-\int_0^L(f')^2\,dx.$$

Le terme de bord est nul. Un mode non nul a donc $\mu\leq0$ ; pour $\mu=0$, $f$ est constante. On conserve ainsi le mode uniforme et les solutions sinusoïdales de facteur temporel décroissant. La condition aux deux extrémités sélectionne une suite de nombres d'onde. Le créneau initial se représente par une série de Fourier sur la plaque, par exemple en le prolongeant par parité puis par périodicité. La forme de départ est donc

$$T(x,t)=\sum_{n=0}^{\infty}e^{-\alpha_nt}\left[u_n\cos(k_nx)+w_n\sin(k_nx)\right].$$

La moyenne spatiale ne doit pas décroître : l'énergie déposée reste dans la plaque. C'est le rôle physique du terme à $\alpha_0=0$.

> [!PIEGE]
> Une face isolée n'est pas maintenue à température nulle. Imposer $T=0$ au lieu de $\partial_xT=0$ changerait les modes et empêcherait l'établissement du plateau observé par la méthode flash.

### Q19
> [!INDICATION]
> Dériver la partie spatiale avant d'évaluer les conditions en $0$ et en $L$. Traiter le mode uniforme à part.

#### Solution

Pour $k>0$, la dérivée de $u\cos(kx)+w\sin(kx)$ vaut

$$f'(x)=-ku\sin(kx)+kw\cos(kx).$$

En $0$, son annulation donne $w=0$. En $L$, il faut alors $\sin(kL)=0$ pour qu'il reste un coefficient $u$ non nul. Les nombres d'onde positifs sont les multiples entiers de $\pi/L$. On ajoute le mode spatial constant, noté $n=0$ :

$$\boxed{k_n=\frac{n\pi}{L},\qquad n=0,1,\ldots}$$

Le coefficient $w_0$ peut être pris nul lui aussi, puisqu'il multiplie un sinus identiquement nul. Enfin,

$$\boxed{\alpha_n=Dk_n^2=n^2\alpha_1},\qquad \alpha_1=\frac{\pi^2D}{L^2}.$$

Les modes de courte longueur d'onde s'effacent donc les premiers. Multiplier le nombre d'onde par deux divise le temps de décroissance par quatre.

### Q20
> [!INDICATION]
> Identifier d'abord la moyenne du créneau initial, qui ne peut pas changer après le flash.

> [!INDICATION]
> Pour un mode non constant, multiplier le développement à $t=0$ par le cosinus correspondant et utiliser le formulaire. Sur quelle partie de la plaque l'intégrande est-il non nul ?

#### Solution

Notons $\delta$ l'épaisseur chauffée et $T_s$ l'élévation initiale de température sur $[0,\delta]$. La moyenne initiale est $\Theta=T_s\delta/L$ ; de manière équivalente, la hauteur du créneau est $\Theta L/\delta$. Cette notation distingue la température dans la couche éclairée de la température finale de toute la plaque.

Le développement initial s'écrit $T(x,0)=u_0+\sum_{n\geq1}u_n\cos(n\pi x/L)$. En intégrant de $0$ à $L$, tous les cosinus non constants disparaissent, donc **$u_0=\Theta$**. Pour $n\geq1$, l'intégrale du carré du cosinus vaut $L/2$ :

$$\begin{aligned}
u_n&=\frac{2}{L}\int_0^L T(x,0)\cos(k_nx)\,dx\\
&=\frac{2T_s}{L}\,\frac{\sin(k_n\delta)}{k_n}\\
&=2\Theta\,\frac{\sin(n\pi\delta/L)}{n\pi\delta/L}.
\end{aligned}$$

Chaque coefficient est ensuite multiplié par son facteur temporel. Ainsi

$$\boxed{T(x,t)=\Theta\left[1+2\sum_{n=1}^{\infty}\frac{\sin(n\pi\delta/L)}{n\pi\delta/L}\,e^{-\alpha_nt}\cos(k_nx)\right].}$$

> [!METHODE]
> Vérifier un développement thermique en faisant tendre $t$ vers l'infini. Il doit rester la température qu'aurait la plaque après redistribution uniforme de l'énergie initiale. Ce test détecte notamment un facteur deux erroné sur $u_0$.

### Q21
> [!INDICATION]
> Évaluer les cosinus à la face opposée au flash. Pour simplifier les coefficients du créneau mince, examiner quels indices comptent encore à un temps strictement positif.

#### Solution

À l'arrière, $k_nL=n\pi$ et le cosinus vaut $(-1)^n$. Le rapport $\sin z/z$ tend vers $1$ quand $z$ tend vers zéro. Ici $z=n\pi\delta/L$ : la petitesse de $\delta/L$ ne suffit donc pas à affirmer que $z$ est petit **pour tout** $n$.

À un instant $t>0$ fixé, cependant, les termes de grand indice sont amortis par $e^{-n^2\alpha_1t}$. Cette suite est sommable et $|\sin z/z|\leq1$. On peut rendre la queue de la série négligeable, puis utiliser l'approximation sur les premiers termes lorsque $\delta/L$ est assez petit. On en déduit

$$\frac{T(L,t)}{\Theta}\simeq\zeta(t),$$

où

$$\boxed{\zeta(t)=1+2\sum_{n=1}^{\infty}(-1)^ne^{-n^2\alpha_1t}.}$$

Cette expression décrit une **montée normalisée**. La valeur du plateau est $1$ pour $\zeta$, mais $\Theta$ pour la température. L'approximation n'a pas à reproduire terme à terme le profil discontinu à l'instant même du flash.

### Q22
> [!INDICATION]
> Identifier la variable portée en abscisse de la figure 2. Si la courbe manque, utiliser la série au voisinage de la demi-montée, où les premiers termes suffisent.

#### Solution

La forme de la courbe dépend du temps par la seule variable $s=\alpha_1t$. Il existe donc une abscisse réduite $s_*$ de demi-montée, indépendante de la plaque. En écrivant $\zeta(t_{1/2})=1/2$ et en posant $y=e^{-s_*}$, on obtient

$$y-y^4+y^9-y^{16}+\cdots=\frac14.$$

Le premier terme situe $y$ près de $1/4$. Le terme $y^4$ est alors voisin de $1/256$, et le terme $y^9$ est déjà inférieur à $10^{-5}$ au voisinage de la solution. Il faut donc prendre $y$ légèrement supérieur à $1/4$, soit $s_*$ légèrement inférieur à $\ln4$. À la précision d'une lecture graphique :

$$\boxed{\alpha_1t_{1/2}=s_*\simeq1{,}4.}$$

Pour l'exploitation en diffusivité, la même constante s'écrit $s_*/\pi^2\simeq0{,}14$. Cette détermination utilise la série théorique, pas la courbe expérimentale du cuivre.

### Q23
> [!INDICATION]
> En unités arbitraires, repérer une fraction de la montée plutôt qu'une température absolue. Distinguer l'origine de l'enregistrement de l'instant où le flash a été émis.

> [!INDICATION]
> Éliminer le taux de décroissance du premier mode entre Q19 et Q22, puis revenir de la diffusivité à la conductivité.

#### Solution

Sur une trace lisible, la construction est la suivante :

1. Relever le niveau de base $B$ avant le flash et le niveau de plateau $P$ après diffusion.
2. Tracer l'horizontale de niveau $B+(P-B)/2$. Lire son intersection avec le front montant : c'est la date $t_m$.
3. Repérer la date $t_f$ du flash sur le même axe. La durée de diffusion utilisée dans la formule est **$t_{1/2}=t_m-t_f$**.

Un facteur de gain inconnu sur la température ne modifie pas cette construction. En combinant $\alpha_1t_{1/2}=s_*$ et $\alpha_1=\pi^2D/L^2$, on trouve

$$D=\frac{s_*}{\pi^2}\frac{L^2}{t_{1/2}}.$$

La capacité thermique volumique vaut $\rho c=3{,}6\times10^6\,\mathrm{J\,m^{-3}\,K^{-1}}$. Avec l'épaisseur $L=3{,}12\times10^{-3}\,\mathrm m$, on obtient

$$\lambda t_{1/2}=\rho c\,\frac{s_*L^2}{\pi^2}\simeq4{,}9\,\mathrm{J\,m^{-1}\,K^{-1}}.$$

L'expression prête à l'emploi pour un axe gradué en millisecondes est donc

$$\boxed{\lambda\simeq\frac{4{,}9\times10^3}{t_{1/2}/\mathrm{ms}}\,\mathrm{W\,m^{-1}\,K^{-1}}.}$$

**Limite de lecture :** dans l'extrait fourni, quelques graduations et la mention du flash subsistent, mais pas la trace permettant de situer le franchissement du niveau médian. Aucun délai mesuré, donc aucune valeur expérimentale finale de $\lambda$, ne s'en déduit.

> [!PIEGE]
> Le coefficient $0{,}14$ multiplie $L^2/t_{1/2}$ pour donner **$D$**, pas $\lambda$. Autre contrôle : à épaisseur et capacité thermique volumique fixées, plus la demi-montée est rapide, plus le métal doit être conducteur.

### Q24
> [!INDICATION]
> Construire une prédiction à partir de l'expérience électrique et du modèle quantique. La comparer à une grandeur qui serait lue indépendamment dans l'expérience thermique.

#### Solution

La température qui intervient dans la loi de Wiedemann-Franz est **absolue**. Avec $\sigma\simeq5{,}8\times10^7\,\mathrm{S\,m^{-1}}$ et $T\simeq300\,\mathrm K$, le modèle de Sommerfeld donne la cible

$$\boxed{\lambda_{\mathrm{WF}}=\kappa_{\mathrm S}\sigma T\simeq4{,}4\times10^2\,\mathrm{W\,m^{-1}\,K^{-1}}.}$$

Deux comparaisons équivalentes sont possibles. La première consiste à calculer le coefficient expérimental ; la formule de Q23 donne

$$\kappa_{\mathrm{exp}}=\frac{\lambda_{\mathrm{exp}}}{\sigma T}\simeq\frac{2{,}8\times10^{-7}}{t_{1/2}/\mathrm{ms}}\,\mathrm{W\,\Omega\,K^{-2}}.$$

Il faut le comparer à $2{,}5\times10^{-8}\,\mathrm{W\,\Omega\,K^{-2}}$. La seconde consiste à traduire la prédiction en temps : la valeur $\lambda_{\mathrm{WF}}$ correspond à une demi-montée d'environ **$11\,\mathrm{ms}$ après l'émission du flash**. Une lecture compatible avec ce délai, aux incertitudes près, appuierait la loi. En l'absence de la trace de la figure 3, le test reste conditionnel.

> [!PIEGE]
> Reporter la conductivité prédite par Wiedemann-Franz comme « valeur expérimentale » de Q23 rendrait la vérification circulaire. La donnée indépendante est ici le délai lu sur l'enregistrement.

## Bilan

Trois méthodes se dégagent de l'épreuve :

- **Auditer une mesure avant de l'exploiter.** Pour un quotient $U/I$, identifier la branche parcourue par le courant mesuré et les bornes entre lesquelles la tension est mesurée. Seulement ensuite propager les limites d'erreur des appareils.
- **Relier la moyenne microscopique au coefficient macroscopique.** Une collision annule la dérive *en moyenne*, pas la vitesse de chaque porteur. Pour la chaleur, c'est la moyenne du carré de la composante normale de la vitesse qui intervient, d'où le facteur $1/3$ en milieu isotrope.
- **Extraire un transport d'un transitoire.** Les conditions de flux nul conservent le mode uniforme. Normaliser par le plateau élimine l'énergie inconnue du flash, tandis que le temps de demi-montée mesure $L^2/D$. Cette distinction entre amplitude et échelle de temps permet un test indépendant de la loi de Wiedemann-Franz.
