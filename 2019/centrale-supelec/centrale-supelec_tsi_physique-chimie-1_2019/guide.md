# Centrale-Supélec TSI — Physique-chimie 1 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve propose de vérifier, à l'aide de modèles simples, plusieurs propriétés du milieu martien. Elle est longue : **59 questions en 4 heures**, calculatrices autorisées. Les changements de modèle sont aussi importants que les calculs. Par exemple, une constante d'équilibre n'est pas un quotient de réaction mesuré sur Mars, une hauteur d'échelle n'est pas un plafond atmosphérique et une puissance maximale de moteur n'est pas une réserve d'énergie.

| Partie | Questions | Démarche à reconnaître |
|---|---|---|
| I — Perchlorates | Q1–Q18 | Passer de la structure électronique à la thermodynamique ; reconnaître une loi cinétique à partir de plusieurs expériences. |
| II — Caractéristiques physiques | Q19–Q35 | Relier pression et altitude ; transposer le théorème de Gauss, puis exploiter la symétrie sphérique. |
| III — Sky-Sailor | Q36–Q55 | Relier vitesse et pression, équilibrer quatre forces, puis suivre l'énergie du rayonnement solaire jusqu'au travail moteur. |
| IV — Calottes | Q56–Q59 | Suivre une isobare dans un diagramme de phases ; convertir une variation de pression en masse de glace. |

**Organisation possible :** 50 minutes pour I, 55 pour II, 85 pour III, 35 pour IV, puis 15 minutes de vérification. Les questions de définitions, de forces et de changements d'état restent accessibles même si un calcul précédent manque. Réserver du temps à Q55 et Q59 : il faut y annoncer une hypothèse, en tirer une estimation et dire ce que cette estimation permet de conclure.

Les figures A, 7 et 10 ne conservent pas leurs courbes dans l'extraction. Les solutions expliquent les lectures à effectuer sur un original graphique ; elles ne remplacent pas les points manquants par des valeurs supposées.

## Partie I — Les perchlorates : un « cocktail » toxique à la surface de Mars

La première difficulté est de choisir le bon bilan : électrons de valence pour Lewis, nombres d'oxydation pour les transferts électroniques, activités pour l'équilibre. La dernière sous-partie pose une autre question : à quelle vitesse un constituant disparaît-il ?

### I.A — Généralités

### Q1
> [!INDICATION]
> Partir du numéro atomique de l'atome neutre. Une fois les électrons placés, repérer le plus grand nombre quantique principal occupé.

#### Solution

On place 8 électrons pour O et 17 pour Cl. Dans ces atomes, les sous-couches se remplissent dans l'ordre $1s$, $2s$, $2p$, $3s$, $3p$. Une orbitale reçoit au plus deux électrons de spins opposés ; une sous-couche $p$ possède trois orbitales, donc peut contenir six électrons.

| Atome | Configuration à l'état fondamental | Couche externe |
|---|---|---|
| O | $1s^2\,2s^2\,2p^4$ | $2s^2\,2p^4$ : **6 électrons de valence** |
| Cl | $1s^2\,2s^2\,2p^6\,3s^2\,3p^5$ | $3s^2\,3p^5$ : **7 électrons de valence** |

### Q2
> [!INDICATION]
> Compter tous les électrons disponibles avant de tracer les liaisons. La charge globale de l'ion intervient dans ce compte.

> [!INDICATION]
> Partir d'un squelette avec quatre oxygènes autour du chlore. Examiner ensuite si des liaisons multiples réduisent les charges formelles.

#### Solution

Le budget électronique de $\mathrm{ClO_4^-}$ est de $7+4\times6+1=32$ électrons, soit 16 doublets. Quatre liaisons simples et trois doublets libres sur chaque O utilisent bien ce budget, mais attribuent une charge formelle $+3$ au chlore et $-1$ à chacun des quatre oxygènes.

Le chlore, élément de la troisième période, peut être décrit par une formule de Lewis à octet étendu. En transformant un doublet libre de chacun de trois oxygènes en doublet de liaison supplémentaire, on obtient :

```text
           O(2)
            ║
O(2) ═════ Cl ───── O⁻(3)
            ║
           O(2)
```

Les nombres entre parenthèses comptent les doublets libres. Chaque trait simple représente un doublet liant, chaque trait double en représente deux. **Vérification :** $3\times2+1=7$ doublets liants, $3\times2+3=9$ doublets libres, aucun sur le chlore. Seul l'oxygène simplement lié porte une charge formelle non nulle. Le choix de cet oxygène donne quatre formes mésomères, non quatre ions distincts.

> [!PIEGE]
> Le dessin est une formule de Lewis, pas une vue géométrique de l'ion. Il ne distingue pas durablement un oxygène des trois autres.

### Q3
> [!INDICATION]
> Dans une demi-équation électronique, suivre le devenir des électrons plutôt que de se fier à la présence du mot « oxygène ».

#### Solution

Pour un couple Ox/Red, la demi-équation s'écrit schématiquement $\mathrm{Ox}+n e^-\rightleftharpoons\mathrm{Red}$. L'**oxydant capte** des électrons et se réduit ; le **réducteur cède** des électrons et s'oxyde. Le nom de l'espèce décrit ce qu'elle peut faire subir à sa partenaire.

### Q4
> [!INDICATION]
> Écrire la somme algébrique des nombres d'oxydation pour l'ion entier. À quelle valeur cette somme doit-elle être égale ?

#### Solution

Les oxygènes ne forment ici ni peroxyde ni corps simple ; on leur attribue le nombre d'oxydation $-\mathrm{II}$. Pour un ion contenant $n$ oxygènes et portant une charge $-1$, le nombre $x$ du chlore satisfait

$$x+n(-2)=-1.$$

D'où $x=2n-1$, formule qui inclut le chlorure pour $n=0$ :

| Ion | Perchlorate | Chlorate | Chlorite | Hypochlorite | Chlorure |
|---|---|---|---|---|---|
| Nombre d'oxydation de Cl | $+\mathrm{VII}$ | $+\mathrm{V}$ | $+\mathrm{III}$ | $+\mathrm{I}$ | $-\mathrm{I}$ |

> [!PIEGE]
> Le $+\mathrm{VII}$ du chlore n'est pas sa charge formelle sur le schéma de Q2. Pour le nombre d'oxydation, on attribue les électrons de liaison à l'atome le plus électronégatif ; pour la charge formelle, on les partage à égalité.

### I.B — Étude thermodynamique d'une réaction de destruction des ions perchlorate

### Q5
> [!INDICATION]
> Imaginer deux chemins entre les mêmes états initial et final, dont l'un passe par les éléments dans leurs états de référence.

#### Solution

La variation d'enthalpie ne dépend que des états extrêmes. Si une équation de réaction est une combinaison linéaire d'autres équations, son enthalpie de réaction est la même combinaison de leurs enthalpies, à température identique. En passant par les réactions de formation standard, cela donne

$$\boxed{\Delta_r H^\circ=\sum_i\nu_i\Delta_f H_i^\circ}.$$

Les $\nu_i$ sont positifs pour les produits, négatifs pour les réactifs.

### Q6
> [!INDICATION]
> Prendre les données associées aux bons états physiques. Conserver le coefficient du dioxygène tel qu'il figure dans (I.1).

#### Solution

À $298\ \mathrm K$, la loi de Hess appliquée à une mole de perchlorate consommée donne

$$\begin{aligned}
\Delta_r H^\circ
&=\Delta_f H^\circ_{\mathrm{KClO_3(s)}}+\tfrac12\Delta_f H^\circ_{\mathrm{O_2(g)}}-\Delta_f H^\circ_{\mathrm{KClO_4(s)}}\\
&=-397{,}7+0+432{,}8\quad\text{en }\mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

Le résultat est **$+35{,}1\ \mathrm{kJ\,mol^{-1}}$**. La décomposition dans le sens direct est **endothermique** : à pression constante, elle demande un apport de chaleur dans les conditions standard.

### Q7
> [!INDICATION]
> Intégrer une dérivée logarithmique entre deux températures, et non entre deux pressions.

> [!INDICATION]
> Vérifier le signe du résultat en se demandant comment doit varier la constante d'une réaction endothermique quand on chauffe.

#### Solution

Dans l'approximation d'Ellingham utilisée ici, $\Delta_rH^\circ$ sort de l'intégrale de Van't Hoff. Il reste à intégrer $1/T^2$, dont une primitive est $-1/T$ :

$$\ln\frac{K^\circ(T)}{K^\circ(T_1)}
=\frac{\Delta_rH^\circ}{R}\left(\frac1{T_1}-\frac1T\right).$$

L'exponentiation fait réapparaître la valeur connue à $T_1$ :

$$\boxed{K^\circ(T)=K^\circ(T_1)\exp\left[\frac{\Delta_rH^\circ}{R}\left(\frac1{T_1}-\frac1T\right)\right]}.$$

Pour $T>T_1$ et $\Delta_rH^\circ>0$, l'exposant est positif : le chauffage favorise bien le sens endothermique.

### Q8
> [!INDICATION]
> Contrôler l'homogénéité de l'exposant avant d'entrer les valeurs dans la calculatrice.

#### Solution

$R$ est exprimée en joules par mole et par kelvin : il faut donc utiliser $35\,100\ \mathrm{J\,mol^{-1}}$. Le facteur de correction est inférieur à 1 puisque l'on refroidit :

$$\begin{aligned}
\ln\frac{K^\circ(210\ \mathrm K)}{K^\circ(298\ \mathrm K)}
&=\frac{35\,100}{8{,}314}\left(\frac1{298}-\frac1{210}\right)\\
&\simeq-5{,}94.
\end{aligned}$$

En multipliant $6{,}43\times10^{-2}$ par l'exponentielle de ce nombre, on trouve **$K^\circ(T_0)\simeq1{,}7\times10^{-4}$**.

### Q9
> [!INDICATION]
> Distinguer les grandeurs standard des grandeurs qui décrivent effectivement l'atmosphère de la planète.

#### Solution

La relation $\Delta_rG^\circ(T)=-RT\ln K^\circ(T)$ fait intervenir les potentiels chimiques **standard** : la pression servant de référence est déjà choisie. À température donnée, changer la pression réelle de l'expérience ne change donc **pas** $K^\circ$. En revanche, le système n'aura pas forcément les mêmes activités ni le même sens d'évolution.

### Q10
> [!INDICATION]
> Former un produit d'activités, avec les coefficients stœchiométriques en exposants. Identifier les espèces pour lesquelles il n'y a pas de concentration à calculer.

#### Solution

Pour la transformation de $\mathrm{KClO_4(s)}$ en $\mathrm{KClO_3(s)}$ et $\tfrac12\mathrm{O_2(g)}$, le quotient est

$$Q_r=\frac{a_{\mathrm{KClO_3}}\,a_{\mathrm{O_2}}^{1/2}}{a_{\mathrm{KClO_4}}}.$$

Chaque solide est pur dans sa phase, d'où une activité égale à 1. Pour le gaz parfait, l'activité est la pression **partielle** divisée par la pression standard. Finalement :

$$\boxed{Q_r=\sqrt{P_{\mathrm{O_2}}/P^\circ}}.$$

> [!METHODE]
> Un quotient d'activités n'a pas d'unité. Une expression comme la racine carrée d'une pression seule signalerait l'oubli de la référence standard.

### Q11
> [!INDICATION]
> Imposer la condition d'équilibre avant d'isoler la pression. Attention à l'opération inverse de la racine carrée.

#### Solution

En présence des deux phases solides, l'équilibre exige $Q_r=K^\circ(T_0)$. On obtient

$$P_{\mathrm{O_2,eq}}=P^\circ\bigl(K^\circ(T_0)\bigr)^2.$$

La substitution de $1{,}7\times10^{-4}$ et de $10^5\ \mathrm{Pa}$ donne **$2{,}9\times10^{-3}\ \mathrm{Pa}$**. C'est une pression en oxygène, pas la pression totale de l'atmosphère martienne.

### Q12
> [!INDICATION]
> La pression imposée par les autres mécanismes est-elle la pression qui maintiendrait (I.1) à l'équilibre ?

> [!INDICATION]
> Déterminer si une avancée dans le sens direct rapprocherait le quotient de la constante ou l'en éloignerait.

#### Solution

La pression réelle est plus élevée que la pression de Q11. Numériquement :

$$Q'_r=\sqrt{\frac{0{,}80}{10^5}}\simeq2{,}8\times10^{-3}>K^\circ(T_0).$$

La variation d'enthalpie libre de réaction $RT_0\ln(Q'_r/K^\circ)$ est positive. Une avancée dans le sens écrit produirait encore du dioxygène. C'est **la transformation inverse**, consommant du dioxygène et du chlorate et formant du perchlorate, qui est thermodynamiquement possible spontanément si les réactifs sont disponibles.

> [!PIEGE]
> Le critère donne un sens d'évolution, non une durée. Une transformation favorable peut être très lente.

### I.C — Étude cinétique de la décomposition des molécules de chloro-glycine

### Q13
> [!INDICATION]
> Marquer un niveau de concentration propre à chaque expérience, puis lire une abscisse. Ne pas employer une horizontale unique pour les trois courbes.

#### Solution

Par définition, l'avancement à $t_{1/2}$ est à mi-chemin entre ses valeurs initiale et finale. Ici on étudie la disparition complète de $A$ à volume constant : il reste donc la moitié de la concentration initiale. Sur le document réponse, les constructions à effectuer sont les suivantes :

| $[A]_0$ en $\mathrm{mol\,L^{-1}}$ | Ordonnée de l'horizontale en $\mathrm{mol\,L^{-1}}$ | Lecture |
|---|---|---|
| $1{,}00\times10^{-3}$ | $5{,}00\times10^{-4}$ | Abscisse de l'intersection avec la première courbe |
| $2{,}00\times10^{-3}$ | $1{,}00\times10^{-3}$ | Même construction sur la deuxième courbe |
| $5{,}00\times10^{-3}$ | $2{,}50\times10^{-3}$ | Même construction sur la troisième courbe |

On compare les **temps**, non les niveaux tracés. Le comportement attendu dans la suite est la coïncidence de ces trois temps à l'incertitude de lecture près. Les axes seuls ne permettent pas de la mesurer : les tracés manquent dans la figure A extraite. Q18 donnera un temps de comparaison, sans fournir une lecture indépendante.

### Q14
> [!INDICATION]
> Dans une loi de vitesse d'ordre inconnu, exprimer le temps pour que la concentration soit divisée par deux. Quelle dépendance en concentration initiale subsiste-t-il ?

#### Solution

Notons $p$ l'ordre. La loi $-\mathrm dc/\mathrm dt=kc^p$ donne, après séparation des variables,

$$t_{1/2}=\frac1k\int_{c_0/2}^{c_0}\frac{\mathrm dc}{c^p}.$$

En posant $u=c/c_0$, on obtient

$$t_{1/2}=\frac{c_0^{1-p}}{k}\int_{1/2}^1u^{-p}\,\mathrm du.$$

L'intégrale ne dépend plus du choix de $c_0$. Pour une constante de vitesse identique dans les trois expériences, des temps de demi-réaction identiques malgré des $c_0$ différents conduisent à $1-p=0$. **L'ordre attendu est donc un**, sous l'observation recherchée en Q13.

> [!METHODE]
> Comparer plusieurs conditions initiales aide à identifier l'ordre : le simple fait que chaque courbe décroisse ne suffit pas.

### Q15
> [!INDICATION]
> Distinguer la vitesse de disparition, positive, de la dérivée temporelle d'une concentration qui décroît.

#### Solution

À volume constant, avec un coefficient stœchiométrique égal à $-1$ pour $A$, la vitesse de réaction est $v=-\mathrm d[A]/\mathrm dt$. Pour l'ordre un retenu, $v=k[A]$. L'équation cherchée est donc

$$\boxed{\frac{\mathrm d[A]}{\mathrm dt}+k[A]=0}.$$

### Q16
> [!INDICATION]
> Séparer concentration et temps ; utiliser la condition initiale pour déterminer la constante d'intégration.

#### Solution

On intègre $\mathrm d[A]/[A]=-k\,\mathrm dt$ depuis la concentration $[A]_0$ à l'instant zéro jusqu'à $[A](t)$. Il vient

$$\ln\left(\frac{[A](t)}{[A]_0}\right)=-kt.$$

D'où **$[A](t)=[A]_0e^{-kt}$**. Le signe est cohérent : à $t=0$ on retrouve $[A]_0$ et, pour $k>0$, la concentration tend vers zéro à temps long.

### Q17
> [!INDICATION]
> Choisir dans la loi intégrée un instant pour lequel le rapport des concentrations est connu sans lire deux ordonnées.

#### Solution

À l'instant de demi-réaction, le rapport vaut $1/2$, d'où $-kt_{1/2}=\ln(1/2)$. La valeur expérimentale s'obtient par

$$\boxed{k_{\mathrm{exp}}=\frac{0{,}6931}{t_{1/2,\mathrm{lu}}}}.$$

Si plusieurs abscisses graphiques sont légèrement différentes, on peut utiliser leur moyenne après avoir vérifié leur compatibilité. Pour des temps en secondes, l'unité de $k$ est la seconde inverse. La figure A extraite ne permet pas de compléter la substitution numérique sans réutiliser la donnée de comparaison.

### Q18
> [!INDICATION]
> Il est aussi possible de convertir la donnée de Weber en une grandeur qui se lirait directement sur le graphique.

#### Solution

Pour l'ordre un, la valeur de Weber en unités SI est $1{,}65\times10^{-6}\ \mathrm{s^{-1}}$. Elle prédit

$$t_{1/2,\mathrm{ref}}=\frac{\ln 2}{1{,}65\times10^{-6}}\simeq4{,}20\times10^5\ \mathrm s,$$

soit environ $4{,}9$ jours pour **chacune** des concentrations initiales. Des intersections voisines de cette abscisse sur le document réponse indiqueraient un bon accord. Sans la courbe, on peut donner ce critère, pas l'écart observé.

> [!PIEGE]
> Calculer ce temps à partir de Weber puis le remettre dans $k=\ln 2/t_{1/2}$ ramène nécessairement à la donnée de Weber. Ce calcul circulaire ne teste rien.

## Partie II — Quelques caractéristiques physiques de Mars

L'atmosphère est d'abord étudiée **localement** : la différence de pression entre deux faces d'une petite colonne supporte son poids. Le calcul du champ gravitationnel se fait ensuite **globalement** : son flux dépend de la masse enfermée par une surface fermée.

### II.A — Atmosphère martienne

**II.A.1) Généralités**

### Q19
> [!INDICATION]
> Employer des grandeurs absolues. Vérifier que chaque membre de l'équation a la dimension d'une énergie.

#### Solution

La loi du gaz parfait est **$PV=nRT$**.

| Grandeur | Signification | Unité SI |
|---|---|---|
| $P$ | Pression absolue | $\mathrm{Pa}$ |
| $V$ | Volume | $\mathrm{m^3}$ |
| $n$ | Quantité de matière | $\mathrm{mol}$ |
| $R$ | Constante des gaz parfaits | $\mathrm{J\,mol^{-1}\,K^{-1}}$ |
| $T$ | Température absolue | $\mathrm K$ |

On a bien $\mathrm{Pa\,m^3}=\mathrm J$.

### Q20
> [!INDICATION]
> Introduire la masse d'un échantillon dans la loi précédente. Quelle grandeur peut s'exprimer en kilogrammes par mètre cube ?

#### Solution

La question écrit « masse molaire » pour $\rho$, mais demande une grandeur différente de $M$ : il s'agit de la **masse volumique**. En remplaçant $n$ par $m/M$ dans la loi des gaz parfaits et en isolant $m/V$, on trouve

$$\boxed{\rho=\frac{PM}{RT}}.$$

À température fixée, une pression deux fois plus forte correspond donc à une masse volumique deux fois plus grande. Pour employer les unités SI, la valeur martienne de $M$ est $0{,}0433\ \mathrm{kg\,mol^{-1}}$.

**II.A.2) Modèle de l'atmosphère isotherme**

### Q21
> [!INDICATION]
> Écrire d'abord l'équilibre selon une direction horizontale. Puis faire le bilan vertical sur le petit volume de la figure 2.

> [!INDICATION]
> La masse volumique varie. L'éliminer à l'aide de l'équation d'état avant d'intégrer.

#### Solution

À l'équilibre, la force volumique de pression $-\vec\nabla P$ compense la force volumique de pesanteur. Celle-ci est verticale ; les dérivées de $P$ selon les deux directions horizontales sont donc nulles. Il reste $P=P(z)$.

Sur la face inférieure, la force verticale de pression est ascendante et vaut $P(z)s$ ; sur la face supérieure, elle est descendante et vaut $P(z+\mathrm dz)s$. En tenant compte du poids, l'équilibre donne

$$P(z)s-P(z+\mathrm dz)s-\rho g_0s\,\mathrm dz=0.$$

Après division par $s\,\mathrm dz$, puis passage à la limite, il vient $\mathrm dP/\mathrm dz=-\rho g_0$. Comme le gaz est parfait et isotherme :

$$\frac{\mathrm dP}{P}=-\frac{Mg_0}{RT_0}\,\mathrm dz.$$

L'intégration depuis le niveau de référence donne

$$\boxed{P(z)=P_0\exp\left(-\frac{Mg_0z}{RT_0}\right)}.$$

> [!PIEGE]
> La loi linéaire $P(z)=P_0-\rho g_0z$ supposerait une masse volumique constante ; ce n'est pas l'hypothèse faite pour l'atmosphère entière.

### Q22
> [!INDICATION]
> Le bassin est sous le niveau de référence. Avant de calculer, classer la pression au fond et celle qu'on cherche.

#### Solution

Au point le plus bas la colonne de gaz au-dessus de l'observateur est plus lourde, donc $P_1>P_0$. Pour passer de la mesure au niveau de référence, il faut inverser la relation de Q21 :

$$P_0=P_1\exp\left(\frac{Mg_0z_1}{RT_0}\right).$$

Ici $z_1=-9500\ \mathrm m$, ce qui donne un exposant d'environ $-0{,}874$. Le résultat est **$P_0\simeq4{,}8\times10^2\ \mathrm{Pa}$**. En divisant par $10^5\ \mathrm{Pa}$, on obtient $0{,}0048$, soit **$0{,}48\,\%$ de la pression terrestre**.

### Q23
> [!INDICATION]
> Dans le modèle isotherme, le facteur qui relie la pression à la masse volumique dépend-il de l'altitude ?

#### Solution

La relation de Q20 multiplie $P(z)$ par la constante $M/(RT_0)$. On trouve

$$\rho(z)=\rho_0\exp\left(-\frac{Mg_0z}{RT_0}\right),$$

avec

$$\boxed{\rho_0=\frac{P_0M}{RT_0}}.$$

À cette question, la valeur disponible est celle que l'on **vient de calculer** pour $P_0$. Elle donne $\rho_0\simeq1{,}19\times10^{-2}\ \mathrm{kg\,m^{-3}}$, proche de la masse volumique tabulée en fin de sujet.

### Q24
> [!INDICATION]
> Chiffrer l'écart en précisant le dénominateur du pourcentage. Distinguer les hypothèses de structure et la représentativité des mesures.

#### Solution

Le modèle donne environ $480\ \mathrm{Pa}$ au lieu de $800\ \mathrm{Pa}$. En prenant cette dernière valeur pour référence, l'écart par défaut vaut $(800-480)/800\simeq40\,\%$.

L'extrapolation sur $9{,}5\ \mathrm{km}$ repose sur une température uniforme de $210\ \mathrm K$. Or le gradient relatif $\mathrm dP/P$ dépend de $1/T$ : un profil réel non isotherme change l'extrapolation. L'emploi d'une unique mesure locale suppose aussi qu'elle représente la même atmosphère que la moyenne indiquée. Les différences de saison, de lieu et de conditions d'équilibre limitent cette hypothèse. Enfin, $g$ dépend en principe de l'altitude, mais $9{,}5\ \mathrm{km}$ est très petit devant le rayon martien : ce n'est pas la première explication à invoquer pour un écart de $40\,\%$.

> [!METHODE]
> Ne pas forcer l'accord de toutes les données arrondies. Avec $800\ \mathrm{Pa}$ et $210\ \mathrm K$, la loi du gaz parfait donnerait environ $1{,}98\times10^{-2}\ \mathrm{kg\,m^{-3}}$. Pour le vol, le sujet fournit séparément une masse volumique au sol.

**II.A.3) Épaisseur de l'atmosphère martienne dans le modèle de l'atmosphère isotherme**

### Q25
> [!INDICATION]
> Écrire la condition imposée sous forme d'une égalité entre deux exponentielles.

#### Solution

La définition impose $P(H)/P_0=e^{-1}$. Il faut donc que l'exposant de Q21, pris en $z=H$, vaille $-1$, d'où

$$\boxed{H=\frac{RT_0}{Mg_0}}.$$

Le profil peut désormais se noter $P(z)=P_0e^{-z/H}$. Chaque élévation de $H$ divise la pression par le même facteur $e$.

### Q26
> [!INDICATION]
> Faire deux applications numériques de la même loi et non une simple comparaison des températures.

#### Solution

Avec les masses molaires converties en $\mathrm{kg\,mol^{-1}}$ :

$$\begin{aligned}
H_{\mathrm{Mars}}&=\frac{8{,}314\times210}{0{,}0433\times3{,}71}\simeq10{,}9\ \mathrm{km},\\
H_{\mathrm{Terre}}&=\frac{8{,}314\times285}{0{,}0289\times9{,}81}\simeq8{,}36\ \mathrm{km}.
\end{aligned}$$

La hauteur d'échelle est **environ 30 % plus grande sur Mars**. La faiblesse de la pesanteur l'emporte ici sur l'effet de la température plus basse et de la masse molaire plus élevée. La comparaison porte sur l'échelle verticale de pression, pas sur une détermination précise de la tropopause.

### II.B — Théorème de Gauss de la gravitation

### Q27
> [!INDICATION]
> Choisir une fois pour toutes le sens du vecteur unitaire. Distinguer la charge qui crée le champ de celle qui sert à le mesurer.

#### Solution

Plaçons la charge $q$ en $O$ et la charge $q'$ en $M$. On note $r=OM$ et $\vec u_r=\overrightarrow{OM}/r$ :

```text
source O (q) ────────────── M (q′) test
              u_r →
              distance r
```

Dans le vide, la force exercée **sur $q'$** est

$$\vec F_{q\to q'}=\frac{qq'}{4\pi\epsilon_0r^2}\vec u_r.$$

Comme $\vec F_{q\to q'}=q'\vec E(M)$, le champ ne dépend pas de la charge test :

$$\boxed{\vec E(M)=\frac{q}{4\pi\epsilon_0r^2}\vec u_r}.$$

Le signe de $qq'$ règle le sens de la force ; on ne remplace donc pas ces charges par leurs valeurs absolues dans la formule vectorielle.

### Q28
> [!INDICATION]
> Reprendre exactement la convention de Q27. Dans quel sens une masse test est-elle accélérée ?

#### Solution

```text
source O (m) ────────────── M (m′) test
              u_r →         ← force gravitationnelle
```

Pour deux masses positives, la force en $M$ est dirigée vers $O$, donc à l'opposé de $\vec u_r$ :

$$\vec F_{m\to m'}=-\frac{\mathcal Gmm'}{r^2}\vec u_r.$$

Le champ gravitationnel est la force par unité de masse test :

$$\boxed{\vec G(M)=-\frac{\mathcal Gm}{r^2}\vec u_r}.$$

Il s'exprime en $\mathrm{N\,kg^{-1}}$, unité équivalente au $\mathrm{m\,s^{-2}}$.

### Q29
> [!INDICATION]
> Comparer les deux expressions du champ terme à terme, y compris le signe et le facteur géométrique.

#### Solution

| Rôle | Électrostatique | Gravitation |
|---|---|---|
| Source et corps test | $q$ et $q'$ | $m$ et $m'$ |
| Champ et force | $\vec E$ et $q'\vec E$ | $\vec G$ et $m'\vec G$ |
| Coefficient du terme radial en $1/r^2$ | $1/(4\pi\epsilon_0)$ | $-\mathcal G$ |
| Constante correspondant à $\epsilon_0$ | $\epsilon_0$ | $-1/(4\pi\mathcal G)$ |

La dernière ligne est une **correspondance formelle** entre lois, et non l'existence d'une permittivité matérielle négative. Elle permettra de transposer directement le coefficient du théorème de Gauss.

### Q30
> [!INDICATION]
> Préciser la nature de la surface, son orientation et les charges à faire intervenir dans le second membre.

#### Solution

Considérons une surface **fermée** $\Sigma$ délimitant un volume, et $\mathrm d\vec S=\vec n\,\mathrm dS$ avec $\vec n$ sortante. Le flux du champ électrostatique total est

$$\boxed{\oiint_\Sigma\vec E\cdot\mathrm d\vec S=\frac{Q_{\mathrm{int}}}{\epsilon_0}}.$$

$Q_{\mathrm{int}}$ est la somme algébrique des charges enfermées. Les charges extérieures contribuent en général au champ sur la surface, mais leur flux total à travers celle-ci est nul. On choisit une surface ne passant pas par une charge ponctuelle.

> [!METHODE]
> Le théorème n'exige pas la symétrie. C'est pour **déduire le champ du flux** qu'une symétrie sera précieuse.

### Q31
> [!INDICATION]
> Transposer le théorème entier avec le tableau de Q29 ; contrôler le signe sur une sphère entourant une seule masse.

#### Solution

La masse enfermée remplace la charge enfermée et $-4\pi\mathcal G$ remplace $1/\epsilon_0$. Pour la même convention de normale :

$$\boxed{\oiint_\Sigma\vec G\cdot\mathrm d\vec S=-4\pi\mathcal G M_{\mathrm{int}}}.$$

Le contrôle sur une masse ponctuelle au centre est immédiat : le champ est entrant et sa norme, constante sur une sphère de rayon $r$, est $\mathcal Gm/r^2$. Le flux est donc négatif et indépendant de $r$.

### II.C — Champ de pesanteur martien

### Q32
> [!INDICATION]
> Diviser la masse par le volume de la planète entière. Convertir le rayon avant de le mettre au cube.

#### Solution

L'hypothèse d'homogénéité fait coïncider la masse volumique locale et la masse volumique moyenne. Pour une boule,

$$\boxed{\rho_M=\frac{M_M}{4\pi R_M^3/3}}.$$

En employant $R_M=3{,}389\times10^6\ \mathrm m$ et $M_M=6{,}39\times10^{23}\ \mathrm{kg}$, on trouve **$3{,}92\times10^3\ \mathrm{kg\,m^{-3}}$**. Cette masse volumique est celle de la planète, pas celle de son atmosphère.

### Q33
> [!INDICATION]
> Traiter séparément deux questions : dans quelle direction le champ peut-il pointer en un point fixé ? Quels points ont la même composante radiale ?

> [!INDICATION]
> Pour la première, considérer deux plans distincts qui contiennent $O$ et $M$. Pour la seconde, déplacer $M$ par une rotation qui conserve la planète.

#### Solution

La distribution homogène dans une boule est invariante par réflexion dans tout plan passant par son centre. Pour $M\ne O$, tout plan contenant $OM$ laisse également $M$ fixe. Le champ, vecteur qui doit se transformer comme la distribution, ne peut avoir de composante normale à un tel plan : celle-ci serait changée en son opposée. En prenant deux de ces plans, on réduit les directions possibles à leur intersection, la droite $OM$.

Les rotations autour de $O$ conservent aussi la distribution et échangent entre eux les points à distance $r$. La composante radiale est donc indépendante des angles. En définitive,

$$\boxed{\vec G(M)=G(r)\vec u_r}.$$

$G(r)$ est algébrique et peut être négatif. Au centre, aucun vecteur non nul n'est invariant par toutes les rotations : $\vec G(O)=\vec 0$.

### Q34
> [!INDICATION]
> Choisir une surface sur laquelle le champ peut sortir de l'intégrale de flux. Le rayon de cette surface est-il forcément celui de la planète ?

> [!INDICATION]
> Ce qui change entre le calcul intérieur et le calcul extérieur est la masse enfermée, non la forme du théorème.

#### Solution

Prenons comme surface de Gauss la sphère de centre $O$ et de rayon $r$. Sa normale est $\vec u_r$ et $G(r)$ est constant sur la sphère. Le théorème devient

$$4\pi r^2G(r)=-4\pi\mathcal G M_{\mathrm{int}}(r).$$

- **À l'intérieur**, la masse enfermée est proportionnelle au volume de rayon $r$ et vaut $M_M(r/R_M)^3$.
- **À l'extérieur**, toute la masse $M_M$ est enfermée, indépendamment de $r$.

Dans l'approximation où pesanteur et gravitation coïncident,

$$\vec g(M)=
\begin{cases}
-\dfrac{\mathcal G M_M}{R_M^3}\,r\,\vec u_r & 0<r\le R_M,\\
-\dfrac{\mathcal G M_M}{r^2}\,\vec u_r & r\ge R_M.
\end{cases}$$

Le champ intérieur tend vers zéro au centre. Les deux expressions donnent la même valeur à la surface, où l'intensité est maximale. L'expression extérieure est celle d'une masse ponctuelle centrale ; elle n'autorise pas à traiter toute la planète comme ponctuelle pour le calcul **intérieur**.

### Q35
> [!INDICATION]
> Évaluer une des deux expressions à leur raccord. Comparer des intensités, donc des nombres positifs.

#### Solution

À $r=R_M$, la norme vaut

$$g_0=\frac{6{,}673\times10^{-11}\times6{,}39\times10^{23}}{(3{,}389\times10^6)^2}\ \mathrm{m\,s^{-2}}.$$

On retrouve **$3{,}71\ \mathrm{m\,s^{-2}}$**, en accord avec la table. Comme $g_0/g_{\mathrm{Terre}}\simeq0{,}378$, un objet conserve sa masse en passant de la Terre à Mars mais son poids y est environ $2{,}6$ fois plus faible.

## Partie III — Projet d'un avion solaire autonome sur Mars : le Sky-Sailor

Trois descriptions se succèdent : le gaz défile d'abord autour d'une aile fixe dans le référentiel de l'aile ; l'avion se déplace ensuite par rapport au sol, où l'on écrit le bilan des forces ; enfin on raisonne sur une journée entière. Noter $P$ pour l'intensité du poids et $P_m$ pour la puissance évite une confusion entre newtons et watts.

### III.A — Détermination du coefficient de portance dans le modèle de l'écoulement parfait

### Q36
> [!INDICATION]
> Pour une particule qui longe l'aile à vitesse constante dans le référentiel de celle-ci, exprimer la durée du trajet.

#### Solution

Côté intrados, la durée est $L_i/V$. Côté extrados, elle est $L_e/V_e$. L'énoncé demande de les prendre égales :

$$\frac{L_i}{V}=\frac{L_e}{V_e}.$$

On en déduit **$V_e=(L_e/L_i)V$**. Il s'agit d'une hypothèse propre au modèle proposé et non d'une obligation pour deux particules réelles de se rejoindre au bord de fuite.

### Q37
> [!INDICATION]
> Comparer d'abord les vitesses. Puis comparer les termes de pression dans Bernoulli à partir d'un même état amont.

#### Solution

Le trajet supérieur est plus long et la durée est supposée identique : la vitesse est donc plus grande sur l'extrados. Les lignes de courant étant alimentées par le même écoulement uniforme en amont, on peut prendre la même constante de Bernoulli pour les deux trajets. En négligeant le dénivelé :

$$P_i+\tfrac12\rho V^2=P_e+\tfrac12\rho V_e^2.$$

La contribution cinétique plus élevée au-dessus de l'aile s'accompagne d'une pression $P_e$ **plus faible** que $P_i$. L'air du dessous pousse davantage l'aile vers le haut que l'air du dessus ne la pousse vers le bas : c'est l'origine de la portance dans ce modèle.

### Q38
> [!INDICATION]
> Calculer une force à partir de la différence de pression, puis éliminer la vitesse inconnue de l'extrados.

#### Solution

La composante verticale des efforts de pression se calcule avec la surface projetée horizontalement. Grâce à l'uniformité supposée des pressions sur chaque face, on a $F_p=(P_i-P_e)S$. La différence des pressions s'obtient sans connaître leur valeur absolue :

$$P_i-P_e=\frac{\rho}{2}(V_e^2-V^2).$$

La substitution de la relation entre les deux vitesses conduit à

$$\boxed{F_p=\frac12\rho SV^2\left[\left(\frac{L_e}{L_i}\right)^2-1\right]}.$$

> [!METHODE]
> Le produit d'une pression en pascals par une surface en mètres carrés donne bien des newtons. Il ne faut pas additionner deux forces de pression de même sens : les normales des deux faces ont des composantes verticales opposées.

### Q39
> [!INDICATION]
> Écrire à côté du résultat de Q38 la définition du coefficient de portance. Quel facteur commun s'élimine ?

#### Solution

La définition est $F_p=\rho SC_pV^2/2$. Pour le même écoulement, la même vitesse et la même surface, le facteur restant dans la formule de Q38 est donc le coefficient cherché :

$$\boxed{C_p=(L_e/L_i)^2-1}.$$

Le rapport de longueurs est sans dimension, conformément à la définition de $C_p$.

### Q40
> [!INDICATION]
> Distinguer le rapport des deux longueurs de leur écart relatif.

#### Solution

L'excès relatif $(L_e-L_i)/L_i$ vaut $0{,}020$, donc le **rapport** $L_e/L_i$ vaut $1{,}020$. D'où

$$C_p=(1{,}020)^2-1=0{,}0404.$$

À la précision des données, **$C_p\simeq0{,}040$**. Le résultat est bien positif et petit, comme on l'attend de deux longueurs presque égales dans cette formule.

### III.B — Étude mécanique

### Q41
> [!INDICATION]
> Prendre un axe le long de la vitesse de l'avion dans le référentiel du sol et un axe vertical. Distinguer les deux contributions aérodynamiques.

#### Solution

Dans le référentiel du sol, l'avion vole horizontalement. La portance est perpendiculaire à sa vitesse et ascendante ; la traînée s'oppose à la vitesse. La poussée est prise dans le sens de la marche et le poids est vertical descendant.

```text
                    portance
                       ↑
                       |
traînée   ←─────────── G ───────────→ poussée      V →
                       |
                       ↓
                      poids
```

Ces quatre forces sont appliquées en $G$ conformément à la simplification de l'énoncé. Le schéma n'est pas à l'échelle.

### Q42
> [!INDICATION]
> Projeter le principe fondamental de la dynamique sur les deux axes. Former ensuite un rapport plutôt que de calculer la vitesse.

#### Solution

La vitesse vectorielle étant constante dans un référentiel supposé galiléen, l'accélération est nulle. Sur l'horizontale, $T=F_t$ ; sur la verticale, $F_p=P$. Les normes de portance et de traînée ont en commun le facteur $\rho S V^2/2$. Ainsi,

$$\frac{P}{T}=\frac{F_p}{F_t}=\frac{C_p}{C_t}.$$

Avec la finesse $f=C_p/C_t$, on trouve **$T=P/f$**. Une grande finesse réduit la poussée nécessaire à poids donné.

### Q43
> [!INDICATION]
> La puissance d'une force est un produit scalaire. Quelle vitesse intervient dans ce produit pour la poussée ?

> [!INDICATION]
> L'équilibre vertical permet de trouver la vitesse de palier avant toute considération de puissance.

#### Solution

La portance doit compenser le poids. En résolvant $\rho C_pSV^2/2=M_{\mathrm{av}}g$, on trouve

$$V=\sqrt{\frac{2M_{\mathrm{av}}g}{\rho C_p S}}.$$

Comme la propulsion est parallèle au déplacement, la puissance mécanique est $P_m=\vec T\cdot\vec V=TV$. D'après Q42, $T=M_{\mathrm{av}}g/f$. Finalement,

$$\boxed{P_m=\frac1f\sqrt{\frac{2g^3M_{\mathrm{av}}^3}{\rho C_p S}}}.$$

La portance équilibre le poids mais ne fournit pas de travail en vol horizontal. C'est contre la traînée que travaille le moteur.

### Q44
> [!INDICATION]
> À poids fixé, que doit faire l'avion quand le gaz devient moins dense pour conserver sa portance ?

#### Solution

D'après Q23, $\rho(z)=\rho_0e^{-z/H}$. À $g$ pratiquement constant, la vitesse requise augmente comme $\rho^{-1/2}$. La poussée de palier reste $P/f$, mais il faut fournir le travail de cette poussée sur une plus grande distance par seconde :

$$P_m(z)=P_m(0)e^{z/(2H)}.$$

**La basse altitude est donc favorable** du point de vue de la puissance requise. Cet effet dépend de $z/H$, qui peut être appréciable même quand $z/R_M$ est tout à fait négligeable.

### Q45
> [!INDICATION]
> Calculer le facteur d'écart. Parmi les hypothèses précédentes, laquelle a fixé directement la différence des vitesses ?

#### Solution

Le rapport $0{,}80/0{,}0404$ vaut environ 20. La portance calculée à partir des longueurs est donc **fortement sous-estimée**. La faiblesse déterminante de ce calcul est l'égalité imposée des temps de transit. En réalité, la circulation autour du profil et l'incidence de l'aile interviennent dans le champ des vitesses ; en outre, la pression n'est pas constante sur tout l'extrados. Le rapport des seules longueurs ne permet donc pas de calculer le coefficient réel.

> [!PIEGE]
> À partir d'ici, utiliser $0{,}80$, pas le nombre de Q40. Le changement de modèle est explicite.

### Q46
> [!INDICATION]
> Rassembler les données du régime réel dans un petit jeu cohérent : masse totale, surface des ailes, densité au sol et coefficients de portance et de traînée.

#### Solution

La masse à soutenir est $2{,}6\ \mathrm{kg}$, batteries comprises, et la surface portante est $0{,}78\ \mathrm{m^2}$. On prend la masse volumique au sol fournie, $1{,}20\times10^{-2}\ \mathrm{kg\,m^{-3}}$, avec $C_p=0{,}80$. Les étapes de calcul sont :

$$\begin{aligned}
P&=M_{\mathrm{av}}g_0\simeq9{,}65\ \mathrm N,\\
f&=C_p/C_t\simeq61{,}5,\\
V_0&=\sqrt{2P/(\rho_0 C_p S)}\simeq50{,}8\ \mathrm{m\,s^{-1}},\\
T&=P/f\simeq0{,}157\ \mathrm N,\\
P_m(0)&=TV_0\simeq7{,}96\ \mathrm W.
\end{aligned}$$

Il faut donc **environ $51\ \mathrm{m\,s^{-1}}$ et $8{,}0\ \mathrm W$ mécaniques**. La vitesse élevée vient de l'air ténu ; la faible poussée explique la puissance modeste, du même ordre que celle d'une lampe LED. Même en tenant compte du rendement de propulsion, la demande est d'environ $9{,}7\ \mathrm W$ électriques : la limite de $100\ \mathrm W$ n'est pas contraignante en palier.

### III.C — Vol

**III.C.1) Vol de jour**

### Q47
> [!INDICATION]
> Calculer un travail, pas une variation d'énergie cinétique. Le travail d'une force peut être non nul même si la vitesse est constante.

#### Solution

La poussée et le déplacement étant colinéaires et de même sens, le travail moteur sur une distance $D$ est positif :

$$\boxed{\mathcal E_{\mathrm{fournie}}=\frac{P}{f}D}.$$

Pendant $12\ \mathrm h$, soit $43\,200\ \mathrm s$, le vol supposé uniforme à basse altitude donne

$$\begin{aligned}
D&=V_0\Delta t_j\simeq2{,}19\times10^6\ \mathrm m,\\
\mathcal E_{\mathrm{fournie}}&=P_m(0)\Delta t_j\simeq3{,}44\times10^5\ \mathrm J.
\end{aligned}$$

La traînée effectue un travail opposé au travail moteur : cela explique pourquoi la vitesse reste constante sur ces quelque $2200\ \mathrm{km}$.

### Q48
> [!INDICATION]
> Que représente géométriquement une intégrale de puissance surfacique par rapport au temps ?

> [!INDICATION]
> Repérer les deux bornes de la partie éclairée et se servir uniquement du tracé martien. Un quadrillage ou des trapèzes suffisent.

#### Solution

La moyenne demandée est la hauteur du rectangle dont la base est la durée **éclairée** et dont l'aire égale celle sous la courbe martienne. Sur la figure originale, on peut lire des valeurs $\varphi_i$ à plusieurs heures entre $-6$ et $+6\ \mathrm h$, puis calculer

$$\bar\varphi_s\simeq
\frac{\sum_i(t_{i+1}-t_i)(\varphi_i+\varphi_{i+1})/2}{12\ \mathrm h}.$$

Si les pas de temps sont exprimés en heures, les heures se simplifient dans ce quotient et la moyenne est en $\mathrm{W\,m^{-2}}$. Les graduations conservées dans l'extraction ne donnent aucune hauteur de la courbe : une valeur graphique numérique ne serait pas justifiée. Les **$80\ \mathrm{W\,m^{-2}}$** adoptés ensuite tiennent compte de la forme incurvée des ailes et ne remplacent pas cette mesure.

### Q49
> [!INDICATION]
> Suivre les conversions dans l'ordre : rayonnement par unité de surface, rayonnement sur les panneaux, sortie électrique des panneaux.

#### Solution

La surface utile est cette fois celle des panneaux, $S'=0{,}51\ \mathrm{m^2}$, et non la surface portante. L'énergie incidente est $S'\bar\varphi_s\Delta t_j$. La fraction $\eta$ en est convertie en électricité :

$$\boxed{\mathcal E_{\mathrm{rec}}=\eta S'\bar\varphi_s\Delta t_j}.$$

La puissance solaire incidente moyenne est $40{,}8\ \mathrm W$ sur ces panneaux, dont $11{,}4\ \mathrm W$ électriques en sortie. Sur $12\ \mathrm h$, cela représente **$4{,}94\times10^5\ \mathrm J$** disponibles pour la propulsion et, en cas de surplus utilisable, pour la charge. Il s'agit de l'offre électrique, pas nécessairement de l'énergie effectivement absorbée par le moteur seul.

### Q50
> [!INDICATION]
> Partir du travail mécanique exigé par le vol et remonter vers l'entrée électrique. À cette étape, quel rendement intervient ?

#### Solution

La définition du rendement de propulsion est $\eta'=\mathcal E_{\mathrm{mécanique}}/\mathcal E_{\mathrm{électrique}}$. Pour obtenir le travail calculé en Q47, la demande électrique minimale est donc

$$\boxed{\mathcal E_{\min}=\frac{P_m(0)\Delta t_j}{\eta'}\simeq4{,}2\times10^5\ \mathrm J}.$$

L'énergie électrique nécessaire est plus grande que l'énergie mécanique fournie. Le rendement des panneaux n'intervient pas une seconde fois : il a déjà servi à évaluer l'offre en Q49.

### Q51
> [!INDICATION]
> Comparer deux énergies prises **du même côté** du système de propulsion. Puis distinguer un bilan intégré de l'état instantané d'une batterie de capacité finie.

#### Solution

Sur la journée, les panneaux peuvent fournir environ $4{,}94\times10^5\ \mathrm J$ électriques, alors que la demande est d'environ $4{,}19\times10^5\ \mathrm J$. L'excédent est d'environ **$7{,}4\times10^4\ \mathrm J$**. **Dans le modèle de puissance moyenne, le vol de jour est réalisable et la batterie initialement pleine reste pleine.** Un excédent est perdu s'il n'y a plus de capacité de stockage disponible.

Pour interpréter la phrase « à la fin de la journée », on peut préciser la limite de ce bilan. La batterie doit fournir la différence chaque fois que la puissance photovoltaïque est inférieure à $P_m/\eta'$. Pour la puissance surfacique effectivement utilisable, le seuil est

$$\varphi_{\mathrm{seuil}}=\frac{P_m(0)}{\eta'\eta S'}\simeq68\ \mathrm{W\,m^{-2}}.$$

Si le flux rejoint continûment zéro au coucher du Soleil, il est inférieur à ce seuil sur un dernier intervalle : même une batterie rechargée à midi ne finit alors **pas exactement pleine**. La moyenne seule ne donne pas l'énergie prélevée sur cet intervalle.

> [!METHODE]
> Une condition sur l'énergie totale répond à une question de bilan. Pour dimensionner le stockage ou connaître sa charge finale réelle, il faut aussi savoir **quand** l'énergie manque et quand elle arrive.

**III.C.2) Vol de nuit**

### Q52
> [!INDICATION]
> La durée éclairée a été fixée à 12 heures. Quelle donnée permet d'estimer la durée restante du cycle martien ?

#### Solution

On approche la durée d'un cycle jour-nuit par la durée de rotation indiquée. La durée nocturne vaut alors

$$\Delta t_n\simeq8{,}86\times10^4-4{,}32\times10^4=4{,}54\times10^4\ \mathrm s.$$

C'est environ $12\ \mathrm h\ 37\ \mathrm{min}$. À puissance mécanique inchangée en palier :

$$\boxed{\mathcal E'_{\mathrm{fournie}}=P_m(0)\Delta t_n\simeq3{,}6\times10^5\ \mathrm J}.$$

Si l'on arrondissait la nuit à $12\ \mathrm h$, on retrouverait l'énergie mécanique de Q47 ; la conclusion d'autonomie en Q53 ne changerait pas.

### Q53
> [!INDICATION]
> L'énergie tabulée des batteries est une énergie électrique. Ne pas la comparer directement à l'énergie mécanique nocturne.

#### Solution

Au mieux, la batterie est pleine au début de la nuit et restitue $\mathcal E_{\mathrm{stock}}=3{,}78\times10^5\ \mathrm J$ au système de propulsion. Le travail mécanique maximal obtenu est $\eta'\mathcal E_{\mathrm{stock}}\simeq3{,}10\times10^5\ \mathrm J$, inférieur à la demande de Q52. La durée correspondante est

$$\boxed{\Delta t_{\max}=\frac{\mathcal E_{\mathrm{stock}}}{P_m(0)/\eta'}\simeq3{,}90\times10^4\ \mathrm s\simeq10{,}8\ \mathrm h}.$$

Il manque près de **1,8 heure** à basse altitude. Partir avec une batterie moins que pleine ne peut qu'aggraver le déficit.

**III.C.3) Autonomie du vol ?**

### Q54
> [!INDICATION]
> Quelle autre forme de stockage est accessible à un avion en plein jour, même lorsque la batterie a atteint sa charge maximale ?

#### Solution

Monter transforme du travail mécanique disponible le jour en énergie potentielle de pesanteur. Pour $7{,}0\ \mathrm{km}$ de dénivelé, le gain est

$$\Delta E_p=M_{\mathrm{av}}g_0(h_2-h_1)\simeq6{,}75\times10^4\ \mathrm J.$$

La nuit, le travail positif du poids en descente peut compenser la traînée. On obtient ainsi une durée de **vol plané** avec le moteur coupé, ou un vol descendant à puissance réduite. Il ne s'agit pas de recharger électriquement les batteries par la descente ; aucun tel dispositif n'est décrit.

### Q55
> [!INDICATION]
> Commencer par une estimation favorable : additionner les réserves en les exprimant toutes deux en énergie mécanique, puis évaluer la durée à laquelle elles correspondent.

> [!INDICATION]
> Tester l'hypothèse la plus fragile à l'aide des deux échelles de longueur du sujet. Pour l'autonomie sur plusieurs nuits, comparer ensuite deux états pris à la même heure de deux jours successifs.

#### Solution

**Première estimation.** Supposons que la batterie soit pleine au coucher et que l'avion soit déjà à $h_2$. S'il revient à $h_1$ à la fin de la nuit, il dispose en plus de la réserve de Q54. En négligeant la variation de la puissance dissipée et en utilisant celle du palier à basse altitude :

$$\Delta t'_{\max}\simeq\frac{\eta'\mathcal E_{\mathrm{stock}}+M_{\mathrm{av}}g_0(h_2-h_1)}{P_m(0)}
\simeq4{,}74\times10^4\ \mathrm s.$$

On trouve **$13{,}2\ \mathrm h$** : le gain serait d'environ $2{,}4\ \mathrm h$. C'est un résultat intéressant pour une nuit, mais très optimiste : la marge par rapport à $12{,}6\ \mathrm h$ est petite.

**Vérification de l'effet de l'altitude.** Les 10 km du vol sont petits devant $R_M$ mais de l'ordre de $H$. On garde donc $g_0$ constant, pas nécessairement $\rho$. Une stratégie favorable consiste à planer d'abord jusqu'à $h_1$, puis à utiliser la batterie en palier dans le gaz plus dense. Lors d'un plané quasi uniforme, si $\gamma$ est l'angle de descente, les composantes normale et tangentielle du poids équilibrent portance et traînée. Ainsi $\tan|\gamma|=F_t/F_p=1/f$. Cette pente étant petite, on peut estimer la vitesse de descente par $V(z)/f$, avec $V(z)\simeq V_0e^{z/(2H)}$. On en déduit

$$t_{\mathrm{plané}}\simeq\frac{2Hf}{V_0}\left(e^{-h_1/(2H)}-e^{-h_2/(2H)}\right)\simeq1{,}8\ \mathrm h.$$

La batterie entretient ensuite le palier pendant $\eta'\mathcal E_{\mathrm{stock}}/P_m(h_1)\simeq9{,}4\ \mathrm h$. L'estimation devient **$11{,}2\ \mathrm h$ au total** : l'effet de densité suffit pour perdre la marge.

**Peut-on recommencer le lendemain ?** Il faudrait à la fois remonter et recharger. Même dans le bilan favorable de basse altitude, le surplus diurne après propulsion ne fournit qu'environ $\eta'(\mathcal E_{\mathrm{rec}}-\mathcal E_{\min})\simeq6{,}1\times10^4\ \mathrm J$ mécaniques, déjà un peu moins que le coût minimal de la montée. Sur un cycle entier, l'apport solaire mécanique est d'environ $4{,}0\times10^5\ \mathrm J$, contre une dépense de l'ordre de $7{,}0\times10^5\ \mathrm J$ au seul régime de basse altitude. **Le stockage en altitude améliore l'endurance, mais les données ne permettent pas une autonomie durable dans ce modèle.**

> [!METHODE]
> Pour une réserve, on peut additionner l'énergie de départ et l'énergie libérée pendant un vol. Pour un fonctionnement périodique, on doit retrouver les réserves initiales à la fin du cycle : les compter chaque nuit comme des apports extérieurs surestimerait l'autonomie.

## Partie IV — Les calottes

La donnée décisive pour le changement d'état n'est pas la seule température moyenne : c'est la position de l'isobare martienne par rapport au point triple. Pour le bilan saisonnier, on fera ensuite correspondre la masse perdue par l'atmosphère et la masse gagnée par la glace.

### IV.A — Généralités

### Q56
> [!INDICATION]
> Tracer les trois frontières de coexistence. Laquelle a une extrémité au-delà de laquelle les deux phases qu'elle sépare ne se distinguent plus ?

#### Solution

Plaçons la température en abscisse et la pression en ordonnée. Les trois domaines sont séparés par les courbes de sublimation (solide-vapeur), de fusion (solide-liquide) et de vaporisation (liquide-vapeur). Voici un schéma pour un corps tel que le dioxyde de carbone :

```text
P
↑                 / fusion
│      solide    /       liquide              ● C
│               /                         _.-´
│              /                     _.-´
│             /                __..-´ vaporisation
│            ● Tr _______..--´
│         .-´
│     _.-´ sublimation                  vapeur
└────────────────────────────────────────────────→ T
```

Au **point triple**, les trois phases coexistent. Au **point critique**, la courbe liquide-vapeur s'arrête : il est possible de passer continûment d'un fluide de type liquide à un fluide de type gazeux en contournant ce point. La pente de la courbe de fusion n'a pas le même signe pour tous les corps ; la topologie des trois frontières est ici l'essentiel.

Pour le $\mathrm{CO_2}$, le point triple est à $217\ \mathrm K$ et $5{,}19\ \mathrm{bar}$ ; le point critique à $304\ \mathrm K$ et $73{,}8\ \mathrm{bar}$.

### Q57
> [!INDICATION]
> Placer d'abord la pression ambiante par rapport à celle du point triple. Puis suivre l'échauffement sur cette isobare, en utilisant la pression de vapeur saturante fournie.

#### Solution

L'atmosphère étant essentiellement du $\mathrm{CO_2}$, on utilise $P_{\mathrm{CO_2}}\simeq P_0=800\ \mathrm{Pa}$, soit $0{,}0080\ \mathrm{bar}$. L'isobare passe très en dessous du point triple. Elle ne traverse donc pas le domaine liquide.

- À $140\ \mathrm K$, la carboglace se trouve du côté solide de la frontière solide-vapeur. Le sol et le milieu pris à $210\ \mathrm K$ lui apportent de la chaleur.
- À $150\ \mathrm K$, la pression de vapeur saturante sur le solide vaut précisément $800\ \mathrm{Pa}$. En équilibre à cette pression, l'apport de chaleur sert à la **sublimation**, sans élévation de température tant qu'il reste du solide à transformer.
- Après disparition du solide, le $\mathrm{CO_2}$ gazeux peut se réchauffer vers la température ambiante.

Le bloc **ne fond pas**. C'est la pression trop basse, et pas simplement le caractère froid du sol, qui interdit ici le passage par le liquide.

### Q58
> [!INDICATION]
> Un baromètre mesure une pression. Quelle grandeur du système atmosphérique peut diminuer lorsqu'une calotte grossit ?

#### Solution

En équilibre hydrostatique avec $g$ presque constant, la pression au sol mesure le poids de la colonne de gaz par unité de surface. En saison froide, du $\mathrm{CO_2}$ atmosphérique se dépose sous forme solide sur une calotte : c'est la condensation solide, inverse de la sublimation. En saison chaude, la sublimation rend du gaz à l'atmosphère.

Les deux hémisphères sont en saisons opposées : une calotte peut perdre de la masse alors que l'autre en gagne. C'est le **bilan global** qui explique la courbe de pression. Lorsque les dépôts dépassent les pertes des calottes, la pression diminue ; lorsque la sublimation domine, elle remonte. Les différences saisonnières de température et de taille des calottes rendent possible une variation annuelle nette de pression à certaines phases du cycle, sans imposer une dérive d'une année sur l'autre.

### IV.B — Estimation de l'épaisseur de la calotte boréale

### Q59
> [!INDICATION]
> Commencer par convertir des pascals en kilogrammes par mètre carré **de planète**. Quelle relation hydrostatique le permet ?

> [!INDICATION]
> La masse perdue par le gaz au-dessus de toute la planète se retrouve sur une surface de glace beaucoup plus petite. Identifier la partie de la calotte dont on estime l'épaisseur.

#### Solution

**Lecture à faire.** Sur la figure 10, repérer la chute de pression $\Delta P_0$ associée à la formation de la calotte boréale saisonnière. Prendre sa valeur absolue, non la pression atmosphérique totale. On suppose que la mesure représente une variation moyenne planétaire et on attribue cette variation nette au dépôt boréal.

**Masse retirée à l'atmosphère.** Puisque $H=10{,}9\ \mathrm{km}$ est très petit devant $R_M$, la surface des couches de gaz peut être approchée par $4\pi R_M^2$. La masse de gaz par unité de surface s'obtient en intégrant le profil isotherme :

$$\begin{aligned}
\sigma_{\mathrm{atm}}&=\int_0^\infty\rho_0e^{-z/H}\,\mathrm dz\\
&=\rho_0 H\\
&=\frac{P_0MH}{RT_0}.
\end{aligned}$$

Avec $H=RT_0/(Mg_0)$, on retrouve $\sigma_{\mathrm{atm}}=P_0/g_0$, comme il se doit pour une colonne dont la pression à grande altitude est négligeable. En multipliant la variation de masse surfacique par l'aire de la planète, la masse déposée est estimée par

$$\Delta m\simeq4\pi R_M^2\frac{\Delta P_0}{g_0}.$$

**Passage à l'épaisseur.** Assimilons les emprises des calottes à des disques. Si l'on étale le dépôt sur la couronne qui disparaît entre l'hiver et l'été, son aire est $\pi(R_c^2-R_c'^2)$. Les dimensions données étant des **diamètres**, les rayons sont respectivement $1500\ \mathrm{km}$ et $500\ \mathrm{km}$. L'égalité de $\Delta m$ et de $\rho_s\pi(R_c^2-R_c'^2)h$ fournit

$$\boxed{h\simeq\frac{4R_M^2}{R_c^2-R_c'^2}\frac{\Delta P_0}{\rho_sg_0}}.$$

Le rapport des aires vaut environ 23. Avec $\rho_s=1{,}6\times10^3\ \mathrm{kg\,m^{-3}}$, on trouve **$3{,}9\ \mathrm{mm}$ de glace par pascal** de baisse de pression. Autrement dit, multiplier le nombre de graduations de $50\ \mathrm{Pa}$ séparant les deux extrémités de $\Delta P_0$ par **$0{,}19\ \mathrm m$**. Ces extrémités ne figurent pas dans le texte extrait.

> [!METHODE]
> Indiquer sur quelle aire on moyenne. Si l'on cherchait l'épaisseur de la couche saisonnière étalée sur **tout** le disque hivernal, y compris au-dessus du noyau résiduel, on remplacerait $R_c^2-R_c'^2$ par $R_c^2$. La pression renseigne sur une masse échangée, pas sur la carte locale des épaisseurs.

## Bilan

- **Équilibre chimique :** construire $Q_r$ avec les activités avant de le comparer à $K^\circ$. Le test de signe est indépendant de la cinétique.
- **Cinétique :** repérer la dépendance du temps de demi-réaction en concentration initiale. Une valeur de référence permet un test, pas une lecture expérimentale.
- **Hydrostatique et Gauss :** isoler ce qui relève de la symétrie, de la loi locale ou intégrale, puis de l'équation d'état ou de la distribution de masse. Ces étapes sont transposables à une autre planète.
- **Vol et rendements :** équilibrer les forces avant de calculer une puissance. Placer chaque énergie du bon côté du convertisseur et distinguer capacité de stockage, puissance instantanée et bilan sur un cycle.
- **Estimation ouverte :** garder les facteurs géométriques explicites. En Q55 c'est le rapport altitude/hauteur d'échelle qui teste l'hypothèse de densité constante ; en Q59 c'est le rapport aire de Mars/aire de dépôt qui transforme une faible masse par mètre carré de planète en une épaisseur mesurable de glace.
