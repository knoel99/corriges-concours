# Centrale-Supélec MP — Physique-chimie 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/34677353e1c47050ddcc4e775bec5363a2b40c84#diff-858e8f32252fb405c86f539f89db42e7ed6461e4401f7210e2f2d77bc1a9e716) |

## Présentation du sujet

Comment purifier un fluide qui circule en boucle, puis vérifier ce qu'il contient encore ? Cette question relie trois études que l'on peut aborder séparément.

- **Q1–Q6 : du tableau périodique à la maille cristalline.** La configuration électronique renseigne sur l'atome ; la neutralité, la géométrie et la masse volumique renseignent sur le solide. Il faut distinguer ce que prouve chacun de ces arguments.
- **Q7–Q17 : de la synthèse du polymère à la mesure d'une capacité d'échange.** Les points délicats sont l'effet d'une dilution gazeuse et le bilan d'un titrage en retour : ce qui sort de la burette ne dose pas directement ce qui était sur la résine.
- **Q18–Q41 : deux fonctions du spectromètre.** L'optique explique comment séparer les raies ; l'électromagnétisme explique comment fournir de l'énergie au plasma qui les émet. La seconde étude demande de suivre les signes, les parités et les conditions aux limites sur plusieurs questions.

**Gestion des 4 heures.** On peut consacrer environ une demi-heure à la partie I, une heure à la partie II, puis garder plus de deux heures pour la partie III et les vérifications. Les questions de titrage restent accessibles sans la thermochimie, de même que le réseau sans le calcul complet du dispositif de Young. Dans la dernière partie, écrire les deux équations scalaires de Q33 sur une ligne de brouillon permet de reprendre chaque modèle sans refaire l'étude des lames.

Quatre questions reposent sur une lecture de figure : Q3 (mailles de la figure 2), Q7 (tracé de $K^\circ$ de la figure 4), Q13 (capteurs de la figure 6) et Q41 (profils de puissance de la figure 11). Les solutions indiquent les valeurs lues.

## Partie I — Le plutonium dans le combustible nucléaire MOX

Le passage de l'atome à l'oxyde fait intervenir trois nombres différents : le nombre d'électrons de valence, le nombre d'ions en propre par maille et le nombre de voisins d'un ion. Ils ne se calculent pas de la même façon.

**I.A — Présentation du plutonium**

### Q1
> [!INDICATION]
> Repérer séparément la couche de plus grand $n$ et la sous-couche dont le remplissage caractérise la série.

#### Solution

Dans $[\mathrm{Rn}]\,5f^6\,7s^2$, le niveau $7s$ est occupé : la période est la **septième**. La série correspond au remplissage d'une sous-couche $f$ : il s'agit du **bloc $f$**, plus précisément des actinides.

Le cœur fermé est celui du radon : 86 électrons. Il reste, au-delà de ce cœur, les six électrons de la sous-couche $5f$ incomplète et les deux électrons $7s$, soit **huit électrons de valence**. On vérifie que le compte redonne bien $86+6+2=94$.

> [!PIEGE]
> Prendre uniquement les électrons du plus grand $n$ comme électrons de valence ferait oublier la sous-couche $5f$ ouverte.

### Q2
> [!INDICATION]
> Avant d'apparier des électrons, compter les orbitales disponibles pour une valeur donnée de $l$.

#### Solution

Pour une orbitale $f$, $l=3$ : les valeurs de $m_l$ vont de $-3$ à $+3$, soit sept orbitales. La règle de Hund fait placer les six électrons dans **six orbitales distinctes**, avec des projections de spin de même signe. L'unique orbitale $7s$ contient au contraire une paire. Le plutonium a donc **six électrons célibataires** dans cette description.

On peut choisir un électron caractérisé par

$$\boxed{(n,l,m_l,m_s)=(5,3,-3,+1/2)}$$

Ici $n$ est le nombre principal, $l$ le nombre orbital, $m_l$ la projection orbitale en unités de $\hbar$ et $m_s$ la projection de spin dans les mêmes unités. Le choix de l'orbitale et de l'orientation commune des spins n'est pas unique.

**I.B — Oxyde de plutonium**

### Q3
> [!INDICATION]
> Commencer par la condition chimique sur le rapport des populations : elle ne nécessite pas de dessin.

> [!INDICATION]
> Pour tester une maille dessinée, dresser deux colonnes, une par espèce. Pondérer chaque position selon le nombre de mailles qui la partagent.

#### Solution

Un cation porte $+4e$, un anion $-2e$. La condition $4x-2y=0$ impose **deux anions par cation**, donc la formule $\mathrm{PuO_2}$. Elle ne détermine pas à elle seule la géométrie du cristal.

Pour lire une maille cubique, on calcule pour chaque espèce

$$N_{\mathrm{propre}}=\frac{N_{\mathrm{sommets}}}{8}
+\frac{N_{\mathrm{arêtes}}}{4}
+\frac{N_{\mathrm{faces}}}{2}
+N_{\mathrm{intérieur}}.$$

Le décompte sur les deux dessins de la figure 2 donne :

| Structure | Positions | Nombre en propre |
|---|---|---:|
| A (type fluorine) | sommets et centres des faces | $8/8+6/2=4$ |
| A (type fluorine) | huit sites tétraédriques, tous intérieurs | $8$ |
| B (type chlorure de sodium) | sommets et centres des faces | $8/8+6/2=4$ |
| B (type chlorure de sodium) | milieux des arêtes et centre | $12/4+1=4$ |

La structure B contient autant d'ions de chaque sorte : son rapport $1:1$ donnerait « PuO », qui n'est pas neutre avec $\mathrm{Pu}^{4+}$ et $\mathrm{O}^{2-}$. La structure A a le rapport $8/4=2$ exigé par la neutralité : c'est la seule possible. Ses quatre ions du réseau cubique à faces centrées sont les cations $\mathrm{Pu}^{4+}$, ses huit ions des sites tétraédriques les anions $\mathrm{O}^{2-}$. La formule est $\mathrm{PuO_2}$ et la maille contient **$4\,\mathrm{PuO_2}$**, soit quatre motifs. Les Q4–Q6 utilisent cette maille fluorine.

### Q4
> [!INDICATION]
> Pour l'un des ions, partir du nom du site interstitiel. Pour l'autre, compter combien de paires cation–anion cela représente au total.

#### Solution

Au centre d'un site tétraédrique, l'ion oxyde a **quatre voisins $\mathrm{Pu}^{4+}$**. Réciproquement, les centres des huit petits cubes adjacents à un site du plutonium sont occupés par des oxydes : c'est un environnement **cubique à huit voisins** autour de $\mathrm{Pu}^{4+}$.

On peut contrôler le résultat sans perspective : huit oxydes ayant quatre voisins représentent 32 contacts Pu–O par maille. Répartis sur quatre cations équivalents, cela donne bien $32/4=8$ voisins par cation.

> [!METHODE]
> Le nombre de contacts entre espèces différentes est le même qu'on le compte depuis les anions ou depuis les cations. C'est une vérification rapide des coordinences.

### Q5
> [!INDICATION]
> La densité renseigne d'abord sur le volume de la maille. La tangence n'intervient qu'ensuite.

> [!INDICATION]
> Placer un plutonium à l'origine et chercher le déplacement dans chacune des trois directions pour atteindre le site tétraédrique le plus proche.

#### Solution

Notons $d$ l'arête. La masse d'un motif est $M/\mathcal N_A$, avec $M=(244+2\times16{,}0)\ \mathrm{g\,mol^{-1}}$. Comme il y a quatre motifs, la relation masse-volume est

$$\rho d^3=\frac{4M}{\mathcal N_A}.$$

Pour employer $\rho$ en $\mathrm{kg\,m^{-3}}$, on prend $M=0{,}276\ \mathrm{kg\,mol^{-1}}$. L'arête obtenue est $d\simeq5{,}42\times10^{-10}\ \mathrm m$.

L'oxygène le plus proche de l'origine a pour coordonnées $(d/4,d/4,d/4)$. La distance entre centres est donc un quart de la grande diagonale, et non la moitié d'une diagonale de face. En retranchant le rayon de l'oxyde à la distance de tangence :

$$\boxed{R_{\mathrm{Pu}}=\frac{\sqrt3\,d}{4}-R_{\mathrm O}\simeq95\ \mathrm{pm}}$$

La différence relative à la référence de $86\ \mathrm{pm}$ est voisine de $10\,\%$, par excès. L'ordre de grandeur est correct ; une distance entre sites cristallins n'impose pas une décomposition unique en deux rayons physiques à frontière nette.

### Q6
> [!INDICATION]
> Reprendre les populations de la maille, mais associer à chaque espèce son propre volume de sphère.

#### Solution

Pour les rayons de Q5, le modèle géométrique donne

$$\mathcal C=\frac{4(4\pi R_{\mathrm{Pu}}^3/3)+8(4\pi R_{\mathrm O}^3/3)}{d^3}.$$

En employant par exemple des picomètres pour **toutes** les longueurs, on obtient **$\mathcal C\simeq0{,}67$**, sans unité. La somme des volumes ioniques représente ainsi environ deux tiers du volume de la maille.

Ce résultat est une estimation. Deux sites voisins de l'oxygène sont espacés de $d/2\simeq271\ \mathrm{pm}$ alors que le diamètre attribué à l'oxygène est $280\ \mathrm{pm}$ : les sphères effectives se recouvriraient légèrement. Il ne faut donc pas interpréter $1-\mathcal C$ comme une mesure exacte du vide disponible.

## Partie II — Les résines échangeuses d'ions et la purification de l'eau

La première étude cherche à favoriser la production de styrène ; la seconde mesure combien d'ions une masse de résine peut échanger. Le réflexe commun est d'écrire un bilan adapté à la transformation effectivement réalisée.

**II.A — Synthèse des REI**

### Q7
> [!INDICATION]
> Relier la constante d'équilibre à l'enthalpie libre standard, puis développer celle-ci en fonction de la température.

> [!INDICATION]
> L'ordonnée est graduée par décennies : quelle grandeur varie d'une unité quand $K^\circ$ est multipliée par dix ?

#### Solution

Avec des enthalpie et entropie standard de réaction indépendantes de $T$, on a

$$\ln K^\circ=\frac{\Delta_r S^\circ}{R}-\frac{\Delta_r H^\circ}{RT}.$$

Sur la figure semi-logarithmique, posons $X=1/T$ et $Y=\log_{10}K^\circ$ : les points sont alignés. Pour deux points du **tracé**, la pente vaut $s=(Y_2-Y_1)/(X_2-X_1)$ et l'ordonnée à l'origine vaut $b=Y_1-sX_1$. Il vient

$$\Delta_r H^\circ=-R\ln(10)\,s$$

$$\Delta_r S^\circ=R\ln(10)\,b$$

La pente a pour unité le kelvin ; les résultats sont respectivement en $\mathrm{J\,mol^{-1}}$ et $\mathrm{J\,mol^{-1}\,K^{-1}}$.

On lit sur le premier et le dernier point du tracé : $K^\circ\simeq0{,}6$ pour $X_1=1{,}00\times10^{-3}\ \mathrm{K^{-1}}$ et $K^\circ\simeq4\times10^{-10}$ pour $X_2=2{,}50\times10^{-3}\ \mathrm{K^{-1}}$, soit $Y_1\simeq-0{,}2$ et $Y_2\simeq-9{,}4$. Alors

$$s=\frac{Y_2-Y_1}{X_2-X_1}\simeq-6{,}1\times10^{3}\ \mathrm K$$

$$b=Y_1-sX_1\simeq5{,}9$$

et, avec $R\ln 10\simeq19{,}1\ \mathrm{J\,K^{-1}\,mol^{-1}}$,

$$\boxed{\Delta_r H^\circ\simeq+1{,}2\times10^{2}\ \mathrm{kJ\,mol^{-1}}}$$

$$\boxed{\Delta_r S^\circ\simeq+1{,}1\times10^{2}\ \mathrm{J\,K^{-1}\,mol^{-1}}}$$

Ces valeurs viennent d'une lecture graphique : compter au mieux $\pm3\ \mathrm{kJ\,mol^{-1}}$ sur $\Delta_r H^\circ$ et $\pm5\ \mathrm{J\,K^{-1}\,mol^{-1}}$ sur $\Delta_r S^\circ$.

Le signe de $\Delta_r H^\circ$ se lit aussi sur le graphique : $K^\circ$ augmente avec $T$, la pente en $1/T$ est négative, donc $\Delta_r H^\circ>0$ et la réaction est **endothermique**. Le signe de $\Delta_r S^\circ$ se prévoit sans calcul : on passe d'une à deux moles de gaz, le désordre augmente, donc **$\Delta_r S^\circ>0$**, ce que confirme l'ordonnée à l'origine positive.

> [!PIEGE]
> Lire les coordonnées sur des points du tracé, non sur les bords du cadre : les axes dépassent les données. Par ailleurs, utiliser $\log_{10}$ avec la formule écrite pour $\ln$ ferait perdre le facteur $\ln 10$.

### Q8
> [!INDICATION]
> Écrire chaque activité gazeuse en fonction de la pression totale et de la fraction molaire, avant de modifier la pression.

#### Solution

Pour la transformation $E\rightleftharpoons S+\mathrm{H_2}$, le quotient de réaction est

$$Q_r=\frac{(p_S/P^\circ)(p_{\mathrm{H_2}}/P^\circ)}{p_E/P^\circ}.$$

En posant $p_i=y_iP$, il reste un facteur $P/P^\circ$ au numérateur, puisque la variation du nombre stœchiométrique total de moles gazeuses est $+1$. Si la pression augmente à fractions molaires constantes, $Q_r$ augmente. En revanche, la constante $K^\circ$ ne change pas à température fixée. Partant de $Q_r=K^\circ$, le système doit faire diminuer $Q_r$ : le déplacement est **dans le sens inverse**, vers l'éthylbenzène.

### Q9
> [!INDICATION]
> Identifier laquelle des deux grandeurs, du quotient de réaction ou de la constante d'équilibre, change juste après l'élévation de température.

#### Solution

À fractions molaires et pression totale fixées, les pressions partielles sont inchangées : le quotient de Q8 ne bouge pas. C'est cette fois $K^\circ$ qui change, selon

$$\frac{\mathrm d\ln K^\circ}{\mathrm dT}=\frac{\Delta_r H^\circ}{RT^2}.$$

La réaction directe étant endothermique, $K^\circ$ augmente. Le quotient initial devient donc inférieur à la nouvelle constante d'équilibre ; le système évolue **dans le sens de la formation de styrène et de dihydrogène**.

> [!METHODE]
> Distinguer la perturbation, évaluée avant que la composition ne varie, de la relaxation chimique qui rétablit ensuite l'équilibre.

### Q10
> [!INDICATION]
> Classer les choix opératoires selon qu'ils jouent sur l'équilibre, la vitesse de réaction ou l'apport de chaleur.

> [!INDICATION]
> Pour l'eau supposée inerte, comparer une addition à volume fixé et une dilution à pression totale fixée en revenant aux pressions partielles.

#### Solution

À $650\,^\circ\mathrm C$, soit environ $923\ \mathrm K$, le chauffage favorise thermodynamiquement la réaction endothermique et en accélère la cinétique. Une forte pression défavoriserait le styrène. Travailler près de la pression atmosphérique évite cet inconvénient et n'impose pas d'installation sous vide. Les oxydes de fer catalysent la transformation : ils permettent une approche plus rapide de l'équilibre sans en changer la position à température donnée.

La réaction absorbe de la chaleur. Mélanger une quantité importante de vapeur chaude à la charge fournit un apport thermique et limite la baisse de température. Pour son effet de dilution, il importe de préciser l'expérience considérée :

- **Ajout d'un inerte dans un volume donné**, à $T$ fixée, sans retirer de réactifs : pour tout gaz réactif, $n_i$ et $V$ restent les mêmes dans $p_i=n_iRT/V$. Le quotient ne change pas, même si la pression totale augmente.
- **Comparaison à même pression totale d'alimentation** : en diluant l'ensemble des gaz réactifs d'un même facteur $d<1$ sur leurs pressions partielles, leur quotient est multiplié par $d^{2-1}$. Pour une composition réactive initialement à l'équilibre, cette dilution favorise le **sens direct**.

> [!PIEGE]
> À volume constant, l'ajout de vapeur ne fait pas baisser par lui-même la pression partielle d'une quantité inchangée d'éthylbenzène. Une fraction molaire plus faible ne signifie pas toujours une pression partielle plus faible.

**II.B — Détermination de la capacité d'échange d'une résine**

### Q11
> [!INDICATION]
> Suivre séparément le contre-ion qui quitte la résine et celui qui le remplace ; faire apparaître leur localisation.

#### Solution

Le squelette négatif doit rester compensé. Comme $\mathrm{Na}^+$ et $\mathrm H^+$ portent la même charge, on échange un ion pour un ion. En notation de Vanselow :

$$\boxed{\mathrm H^{+}_{\text{rés}}+\mathrm{Na}^{+}_{\mathrm{aq}}\rightleftharpoons\mathrm H^{+}_{\mathrm{aq}}+\mathrm{Na}^{+}_{\text{rés}}}$$

La soude joue deux rôles : elle apporte le sodium de remplacement et, par ses hydroxydes, neutralise les ions hydrogène **une fois libérés**. Cette consommation du produit en solution favorise l'échange. Il ne faut pas écrire une attaque directe de l'ion fixé par $\mathrm{HO}^-$.

### Q12
> [!INDICATION]
> Au moment du dosage, que reste-t-il de la soude dans le prélèvement, et quelle espèce active la burette apporte-t-elle ?

#### Solution

Le prélèvement est basique du fait de l'excès de $\mathrm{HO}^-$. L'acide chlorhydrique en solution aqueuse apporte $\mathrm{H_3O}^+$. Le sodium et le chlorure sont spectateurs dans la réaction de titrage :

$$\boxed{\mathrm{HO}^-_{\mathrm{aq}}+\mathrm{H_3O}^+_{\mathrm{aq}}\longrightarrow 2\,\mathrm{H_2O}_{(\ell)}}$$

La neutralisation est rapide, pratiquement totale et de stœchiométrie $1:1$. À l'équivalence, la quantité d'acide ajoutée mesure donc la quantité d'hydroxyde présente **avant dosage dans la prise d'essai**.

### Q13
> [!INDICATION]
> Distinguer les deux opérations volumétriques : prélever un volume fixé et délivrer un volume variable mesuré.

> [!INDICATION]
> Un pH-mètre compare deux potentiels. Identifier la fonction qui doit dépendre du milieu et celle qui doit rester stable.

#### Solution

Après agitation puis séparation des billes, prélever le liquide homogène à la **pipette jaugée de $50{,}0\ \mathrm{mL}$**, avec une propipette. Verser dans un bécher muni d'un barreau aimanté. Au-dessus, placer une **burette graduée** contenant la solution d'acide chlorhydrique. Agiter sans que le barreau heurte les électrodes.

Employer un pH-mètre étalonné avec des solutions tampons. Les deux fonctions à immerger sont :

- une **électrode indicatrice de verre**, le **capteur 3** : le potentiel associé à sa membrane sphérique est sensible à l'activité des ions hydrogène ;
- une **électrode de référence**, le **capteur 2**, ici l'électrode au calomel saturé que la légende détaille (mercure, calomel, solution saturée de KCl, jonction) : son potentiel est stable et sa jonction assure le contact avec la solution.

Une **sonde de pH combinée** regrouperait ces deux fonctions. Les deux autres capteurs ne conviennent pas à un suivi pH-métrique : le **capteur 1** est une cellule de conductimétrie (deux lames de platine), qui mesure une conductivité ; le **capteur 4** est une électrode métallique fine, de type platine, utile pour les dosages redox.

Relever les couples (volume d'acide, pH) en resserrant les ajouts près du saut décroissant. L'inflexion, ou le maximum de la valeur absolue de la pente, donne $V_{\mathrm{eq}}$.

### Q14
> [!INDICATION]
> Écrire d'abord le bilan à l'équivalence dans le seul bécher de titrage, puis changer d'échelle de volume.

#### Solution

Au moment du prélèvement, la quantité d'hydroxyde dans $V_0$ vaut $C_1V_{\mathrm{eq}}$. La figure 5 indique $V_{\mathrm{eq}}=6{,}7\ \mathrm{mL}$, soit $6{,}7\times10^{-3}\ \mathrm L$. La prise d'essai contient donc $6{,}7\times10^{-4}\ \mathrm{mol}$.

Le volume initial de solution est deux fois celui de la prise d'essai, à concentration identique. La quantité **restante dans les $100{,}0\ \mathrm{mL}$ après échange et avant prélèvement** est donc

$$\boxed{n_{\mathrm{HO^-}}^r=C_1V_{\mathrm{eq}}\frac{V}{V_0}=1{,}34\times10^{-3}\ \mathrm{mol}}$$

On conserve la valeur de calcul pour la présentation avec incertitude et pour la soustraction de Q17.

### Q15
> [!INDICATION]
> Que peut-on apprendre de la notice de la pipette que l'on ne peut pas estimer par une statistique sur ce seul titrage ?

#### Solution

Avec une seule réalisation, on n'a pas de série de valeurs dont on pourrait calculer une dispersion expérimentale. On peut cependant construire une **évaluation de type B**, à partir de la tolérance du fabricant, de la lecture des ménisques, de la résolution de la burette ou encore de la localisation du point d'équivalence.

Avec une pipette à deux traits, il faut placer successivement le ménisque au trait supérieur puis au trait inférieur : une erreur de parallaxe à l'un ou l'autre réglage modifie le volume délivré. Si la tolérance de $0{,}1\ \mathrm{mL}$ porte sur ce volume et qu'on adopte une loi uniforme sur l'intervalle de demi-largeur $0{,}1\ \mathrm{mL}$, la contribution instrumentale est

$$u_{\mathrm{tol}}(V_0)=\frac{0{,}1}{\sqrt3}\ \mathrm{mL}\simeq0{,}058\ \mathrm{mL}.$$

Il ne s'agit pas nécessairement de l'incertitude totale du titrage.

### Q16
> [!INDICATION]
> Distinguer l'incertitude-type du demi-intervalle annoncé à un niveau de confiance donné, puis aligner les derniers chiffres.

#### Solution

L'incertitude-type fournie est $u=1\times10^{-5}\ \mathrm{mol}$. Pour une distribution résultante approximativement normale, le facteur de couverture usuel à environ $95\,\%$ est $k\simeq2$. L'incertitude élargie est donc $U=ku=2\times10^{-5}\ \mathrm{mol}$, soit $0{,}02\ \mathrm{mmol}$.

On exprime valeur et incertitude dans la même unité, au même rang décimal :

$$\boxed{n_{\mathrm{HO^-}}^r=(1{,}34\pm0{,}02)\ \mathrm{mmol}\quad(k=2,\ \text{environ }95\,\%)}$$

> [!PIEGE]
> L'écriture avec « $\pm$ » doit indiquer ce que représente l'intervalle. Employer directement $u$ tout en annonçant une couverture de $95\,\%$ ne conviendrait pas ici.

### Q17
> [!INDICATION]
> Dans un titrage en retour, la burette mesure un reste. Quelle différence donne alors la quantité recherchée ?

#### Solution

La quantité initiale d'hydroxyde est $CV$, soit $2{,}50\ \mathrm{mmol}$ en conservant les chiffres du calcul. Il en reste $1{,}34\ \mathrm{mmol}$. La différence, $1{,}16\ \mathrm{mmol}$, correspond aux ions hydrogène qui ont quitté la résine : chacun d'eux a consommé un hydroxyde. En supposant que l'excès de soude et le temps de contact ont permis d'épuiser la capacité échangeable, on divise cette différence par la masse humide :

$$\boxed{\mathrm{CE}=\frac{CV-C_1V_{\mathrm{eq}}V/V_0}{m}\simeq2{,}3\ \mathrm{mmol\,g^{-1}}}$$

La même valeur numérique s'écrit $2{,}3\ \mathrm{mol\,kg^{-1}}$. Diviser directement la quantité dosée à la burette par la masse commettrait deux erreurs : oublier la fraction prélevée et confondre quantité restante et quantité consommée.

## Partie III — La spectrométrie ICP-AES

Le spectromètre doit distinguer deux raies proches même si leurs intensités s'ajoutent sur le détecteur. Le plasma doit, lui, absorber de l'énergie en moyenne même si les champs sont alternatifs. Ce sont les deux critères physiques qui guident les calculs.

**III.A — Spectroscopie et résolution**

**III.A.1) Interférences à deux ondes**

### Q18
> [!INDICATION]
> Dans un plan focal image, raisonner sur la direction des rayons avant la lentille plutôt que sur deux distances en propagation libre jusqu'à l'écran.

#### Solution

L'onde incidente arrive normalement et les trous sont dans le même plan : il n'y a pas de déphasage incident à ajouter. Les deux rayons destinés au même point $M$ ont, avant la lentille, la même direction $\vec u$. À partir d'un même plan d'onde orthogonal à $\vec u$, leurs chemins optiques jusqu'à $M$ sont égaux. Le retard relatif se calcule donc par projection de la séparation des trous sur $\vec u$.

En prenant le chemin issu du trou inférieur $S_2$ moins celui issu de $S_1$, on a $\delta=\overrightarrow{S_2S_1}\cdot\vec u=a u_x$. Le rayon passant par le centre optique indique la direction associée à $M$. Pour $|x|,|y|\ll f'$, $u_x\simeq x/f'$ ; on obtient

$$\boxed{\delta(M)\simeq ax/f'}$$

L'autre convention donnerait le signe opposé, sans conséquence sur l'intensité.

### Q19
> [!INDICATION]
> Additionner les amplitudes avant de calculer l'intensité. Examiner ensuite les lignes de déphasage constant.

#### Solution

Les trous reçoivent la même onde et donnent séparément en $M$ la même intensité $I_h(M)$. La formule d'interférence de deux ondes cohérentes de même polarisation s'écrit ici

$$I(M)=2I_h(M)\left[1+\cos\left(\frac{2\pi\delta(M)}{\lambda}\right)\right].$$

En utilisant Q18 et l'identité du cosinus de l'angle double :

$$\boxed{I(M)=4I_h(M)\cos^2\!\left(\frac{\pi ax}{\lambda f'}\right)}$$

Le facteur d'interférence dépend de $x$ mais pas de $y$. À $x$ fixé, on suit donc une frange **parallèle à $Oy$**. La frange centrale est brillante. En posant $i=\lambda f'/a$, les brillantes sont en $ki$ et les sombres en $(k+1/2)i$, dans l'approximation d'une enveloppe lentement variable. Cette enveloppe $I_h(M)$ provient de la diffraction par un trou seul.

### Q20
> [!INDICATION]
> Passer d'une frange brillante à la suivante revient à augmenter la différence de marche d'une longueur d'onde.

#### Solution

Entre deux maxima consécutifs, la variation de $ax/f'$ vaut $\lambda$. On a donc

$$i=\frac{\lambda f'}{a}.$$

Avec $\lambda=499{,}3\times10^{-9}\ \mathrm m$, $f'=0{,}20\ \mathrm m$ et $a=100\times10^{-6}\ \mathrm m$, on trouve **$i\simeq1{,}0\ \mathrm{mm}$**. Il s'agit d'une longueur dans le plan de l'écran, à ne pas comparer directement à la résolution spectrale en picomètres.

### Q21
> [!INDICATION]
> Comparer le déplacement d'un maximum quand $\lambda$ change à la largeur de ce maximum, et non à la seule graduation de l'écran.

> [!INDICATION]
> Si l'on cherche à exploiter un ordre élevé, se demander quelle est la différence de marche maximale possible avec deux trous distants de $a$.

#### Solution

Les deux raies donnent deux figures dont les **intensités s'ajoutent**. À l'ordre 1, la position du maximum est $x_1=i$ ; une variation de longueur d'onde de $20\ \mathrm{pm}$ donne un déplacement relatif

$$\frac{|\Delta x_1|}{i}=\frac{|\Delta\lambda|}{\lambda}\simeq4{,}0\times10^{-5}.$$

Le maximum bouge d'environ $40\ \mathrm{nm}$, alors que sa distance au minimum voisin est d'un demi-interfrange, environ $0{,}50\ \mathrm{mm}$. Ainsi, au maximum de l'une des raies, l'autre est encore presque à son maximum.

Le décalage s'accumule avec l'ordre, mais même hors approximation paraxiale la différence de marche ne dépasse pas $a$. L'ordre maximal est donc au plus de l'ordre de $a/\lambda\simeq200$. À cet ordre, l'écart des deux phases, exprimé en nombre de périodes, n'atteint qu'environ $200\times4{,}0\times10^{-5}=0{,}008$. **Il n'y a pas deux pics spatialement séparés** pour cet écart spectral. Il faut notamment affiner les maxima, ce que réalise le réseau.

**III.A.2) Interférences à $N$ ondes**

### Q22
> [!INDICATION]
> La construction de différence de marche est la même que pour deux trous, mais il n'est plus demandé de faire une approximation de petit angle.

#### Solution

Entre deux ouvertures successives séparées de $a$ parallèlement à $Ox$, la projection sur la direction d'observation est $a\sin\theta$. L'incidence normale ne donne aucun retard supplémentaire. La phase gagnée par rapport à l'ouverture précédente, pour une numérotation vers les $x$ croissants et la convention de Q18, vaut donc

$$\boxed{\varphi=\frac{2\pi a}{\lambda}\sin\theta}$$

Inverser la numérotation change le signe de $\varphi$, pas les directions où toutes les ondes sont en phase.

### Q23
> [!INDICATION]
> Représenter mentalement les amplitudes complexes par des vecteurs. Quand leur somme a-t-elle son plus grand module possible ?

#### Solution

L'amplitude totale est la somme de $N$ contributions de même module. La borne égale à $N$ fois ce module est atteinte si toutes ont le même argument modulo $2\pi$. Il suffit pour cela que le déphasage entre voisines soit $2p\pi$, avec $p$ entier : on obtient alors un **maximum principal**. L'intensité y vaut $N^2$ fois l'intensité d'une ouverture dans la même direction.

L'entier $p$ est **l'ordre du réseau**. Sa direction vérifie $a\sin\theta_p=p\lambda$ ; seuls les ordres pour lesquels $|p|\lambda\le a$ existent. Si le premier ordre positif est accessible,

$$\boxed{\theta_1=\arcsin\!\left(\frac{\lambda}{a}\right)}$$

### Q24
> [!INDICATION]
> La grandeur annoncée en ouvertures par millimètre n'est pas le pas du réseau. Comparer ensuite l'angle obtenu au domaine de Gauss.

#### Solution

Une densité de $1800\ \mathrm{mm^{-1}}$ correspond à un pas

$$a=\frac{10^{-3}\ \mathrm m}{1800}\simeq5{,}56\times10^{-7}\ \mathrm m.$$

Le rapport $\lambda/a$ vaut environ $0{,}899$. Il faut prendre l'arc sinus, ce qui donne **$\theta_1\simeq64{,}0^\circ$**. Le faisceau d'ordre 1 sort très obliquement. Une lentille ordinaire disposée pour des rayons proches de $Oz$, comme en III.A.1, n'est pas un dispositif adapté pour le recueillir et le projeter. On peut en revanche orienter une optique de collection vers cet ordre.

> [!PIEGE]
> Ce n'est pas la focalisation par toute lentille qui est impossible. C'est l'utilisation du même axe optique avec la même approximation paraxiale qui ne convient plus.

### Q25
> [!INDICATION]
> Additionner une suite géométrique d'amplitudes complexes, puis chercher le premier zéro de part et d'autre d'un maximum principal.

> [!INDICATION]
> Pour passer de la largeur en phase à la largeur angulaire, linéariser autour de l'angle du pic et non autour de zéro.

#### Solution

En prenant l'amplitude de la première ouverture comme référence, le facteur complexe dû au réseau est

$$S_N=\sum_{k=0}^{N-1}e^{ik\varphi}=\frac{1-e^{iN\varphi}}{1-e^{i\varphi}}$$

lorsque le dénominateur n'est pas nul. Le module au carré du facteur s'écrit

$$|S_N|^2=\frac{\sin^2(N\varphi/2)}{\sin^2(\varphi/2)}.$$

Au maximum $\varphi_p=2p\pi$, la valeur limite est $N^2$. Si l'on s'écarte un peu du pic, le numérateur s'annule pour la première fois quand $N|\varphi-\varphi_p|/2=\pi$ ; le dénominateur est alors non nul. Ainsi **$\Delta\varphi=2\pi/N$**. La largeur visée est la distance du sommet au **premier zéro**, pas une demi-largeur à mi-hauteur.

Autour de $\theta_1$, la pente de la phase est $2\pi a\cos\theta_1/\lambda$. En divisant la demi-largeur en phase par cette pente, on trouve

$$\boxed{\Delta\theta\simeq\frac{\lambda}{Na\cos\theta_1}}$$

La largeur éclairée vaut $50\ \mathrm{mm}$, d'où $N\simeq50\times1800=90\,000$. Avec $\cos\theta_1\simeq0{,}438$, on obtient **$\Delta\theta\simeq2{,}3\times10^{-5}\ \mathrm{rad}$**. C'est $\Delta\theta$ qui est petit, non $\theta_1$.

### Q26
> [!INDICATION]
> Faire deux calculs distincts : de combien se déplace le centre d'un pic et quelle est la distance de son centre à son premier minimum ?

#### Solution

Le centre du pic d'ordre 1 vérifie $a\sin\theta_1=\lambda$. Pour une raie très proche, une différentiation à $a$ fixé donne

$$|\theta'_1-\theta_1|\simeq\frac{|\lambda'-\lambda|}{a\cos\theta_1}.$$

Le critère de l'énoncé, analogue au critère de Rayleigh, demande que ce déplacement soit au moins égal à $\lambda/(Na\cos\theta_1)$. Le facteur géométrique $1/(a\cos\theta_1)$ est le même pour le déplacement et la largeur ; il se simplifie. La **résolution spectrale à l'ordre 1** est donc

$$\boxed{\Delta\lambda_{\min}\simeq\frac{\lambda}{N}}$$

> [!METHODE]
> Garder distincts la résolution $\Delta\lambda_{\min}$, qui est une longueur, et le pouvoir de résolution $\lambda/\Delta\lambda_{\min}$, sans dimension. Ici le second vaut $N$.

### Q27
> [!INDICATION]
> Transformer l'écart calculé en picomètres. Chercher ensuite ce qui peut élargir l'image d'une radiation monochromatique dans l'instrument complet.

#### Solution

À $499{,}3\ \mathrm{nm}$, avec $90\,000$ ouvertures éclairées de façon idéale, le résultat de Q26 donne

$$\Delta\lambda_{\min}\simeq0{,}00555\ \mathrm{nm}\simeq5{,}5\ \mathrm{pm}.$$

L'instrument annoncé à $20\ \mathrm{pm}$ est **moins résolvant** que le réseau idéal : il lui faut deux raies plus écartées. Le calcul a supposé une onde plane unique en incidence, des ouvertures éclairées de même façon et une mesure parfaite de la direction émergente. Une fente d'entrée de largeur non nulle donne une étendue angulaire incidente ; les aberrations, la fente de sortie ou la taille d'un pixel peuvent élargir la réponse mesurée. Une illumination inégale peut aussi réduire la largeur effectivement exploitée du réseau.

Ces raisons concernent l'instrument. Un élargissement propre des raies émises dans le plasma peut en plus gêner leur séparation expérimentale, mais n'est pas en lui-même une résolution instrumentale.

**III.B — Interaction champs – plasma dans la torche**

### Q28
> [!INDICATION]
> Pour une divergence, intégrer sur un volume ; pour un rotationnel, sur une surface à bord. Identifier ce qui a été négligé dans la loi d'Ampère.

#### Solution

Prenons une surface fermée $\partial V$ orientée vers l'extérieur, puis une surface fixe $S$ dont le bord $\mathcal C$ est orienté par la règle de la main droite. Les versions intégrales demandées sont :

- **Gauss électrique** (charge $Q_{\mathrm{int}}$ dans $V$) :

$$\oiint_{\partial V}\vec E\cdot\mathrm d\vec S=\frac{Q_{\mathrm{int}}}{\varepsilon_0}.$$

- **Faraday** (variation du flux à travers la surface fixe) :

$$\oint_{\mathcal C}\vec E\cdot\mathrm d\vec l=-\frac{\mathrm d}{\mathrm dt}\iint_S\vec B\cdot\mathrm d\vec S.$$

- **Gauss magnétique** (flux sortant d'une surface fermée) :

$$\oiint_{\partial V}\vec B\cdot\mathrm d\vec S=0.$$

- **Ampère dans l'approximation magnétique** (courant traversant $S$) :

$$\oint_{\mathcal C}\vec B\cdot\mathrm d\vec l=\mu_0\iint_S\vec j\cdot\mathrm d\vec S.$$

L'approximation porte sur le courant de déplacement dans cette dernière équation. Elle ne permet pas de supprimer l'induction dans la loi de Faraday.

**III.B.1) Champ magnétique produit par les lames**

### Q29
> [!INDICATION]
> Pour une lame isolée, choisir comme origine provisoire son milieu. Séparer la recherche de la direction du champ de celle de son signe.

> [!INDICATION]
> Utiliser le plan médian pour fixer la constante d'intégration de la loi d'Ampère ; ne pas imposer d'emblée un champ nul à l'infini.

#### Solution

Par invariance suivant $y,z$, il suffit de chercher une fonction de $x,t$. En chaque point, le plan parallèle à $xOy$ est un plan de symétrie des courants. Un champ magnétique est un vecteur axial : en un point d'un tel plan il lui est perpendiculaire. Le champ de la lame est donc $B_{G,z}(x,t)\vec e_z$.

Plongeons l'origine provisoire au centre $x_G=-a-b/2$ de la lame, et posons $u=x-x_G$. La réflexion $u\mapsto-u$ laisse le courant de cette lame inchangé. Pour $\vec B$, la composante tangente au plan de réflexion change de signe : $B_{G,z}$ est impaire en $u$ et vaut zéro à $u=0$.

La composante $y$ du rotationnel magnétique est $-\partial_x B_{G,z}$. Comme le courant est **négatif** suivant $y$ dans la lame gauche, $\partial_x B_{G,z}=+\mu_0J(t)$ à l'intérieur. En dehors, la pente est nulle, et aux deux faces le champ reste continu puisqu'il n'y a pas de courant surfacique singulier. On obtient

$$B_{G,z}(x,t)=\mu_0J(t)
\begin{cases}
-b/2 & u<-b/2,\\
u & -b/2\le u\le b/2,\\
b/2 & u>b/2.
\end{cases}$$

> [!PIEGE]
> À l'extérieur d'une seule lame infinie, l'absence de courant impose une pente nulle, pas un champ nul. C'est la deuxième lame qui permettra la compensation extérieure.

### Q30
> [!INDICATION]
> Transporter le profil d'une lame au centre de l'autre et tenir compte du renversement du courant avant d'additionner les champs.

#### Solution

La lame droite est centrée en $x_D=a+b/2$ et porte le courant opposé à celui de la lame gauche. Entre les lames, le champ de la gauche vaut $+\mu_0Jb\,\vec e_z/2$ et celui de la droite a **le même signe**. À droite des deux lames, les deux contributions sont opposées ; il en va de même à gauche.

Dans l'épaisseur de chaque lame, on raccorde linéairement ces valeurs, car la densité de courant est uniforme. Le profil total, sans plasma, est ainsi $\vec B_{\mathrm{lames}}=B_z\vec e_z$ avec

$$B_z(x,t)=\mu_0J(t)
\begin{cases}
0 & |x|\ge a+b,\\
a+b-|x| & a<|x|<a+b,\\
b & |x|\le a.
\end{cases}$$

Représentation du profil à un instant donné, avec $H=\mu_0J(t)b$ :

| Abscisse | $-a-b$ | $-a$ | $a$ | $a+b$ |
|---|---:|---:|---:|---:|
| $B_z$ | $0$ | $H$ | $H$ | $0$ |

Joindre les points successifs par des segments et prolonger à zéro aux deux extrémités. Le plateau est au-dessus de l'axe pour $J>0$ et au-dessous pour $J<0$.

**III.B.2) Propriétés dans le plasma**

### Q31
> [!INDICATION]
> La neutralité annule la divergence du champ électrique, pas nécessairement son rotationnel.

> [!INDICATION]
> Examiner une réflexion dans un plan parallèle à $xOy$ puis un demi-tour autour de $Oz$. Utiliser enfin la loi de Gauss dans la géométrie à une seule variable d'espace.

#### Solution

Les courants variables produisent un flux magnétique variable. La loi de Faraday impose alors une circulation électrique : le champ électrique peut exister **sans séparation locale de charges**.

Pour le champ induit par ces sources, les translations parallèles aux lames laissent seulement la dépendance en $x,t$. La réflexion dans un plan $z=\mathrm{constante}$ est une symétrie : au point considéré, la composante normale $E_z$ d'un vecteur **polaire** devrait être égale à son opposée, donc est nulle.

Un demi-tour autour de $Oz$ envoie la lame droite sur la lame gauche et transforme $+\vec e_y$ en $-\vec e_y$ : il reproduit la distribution de courant. Il change $x$ en $-x$ et renverse les composantes $E_x,E_y$. Elles sont donc toutes deux impaires en $x$. Or la neutralité donne $\operatorname{div}\vec E=\partial_x E_x=0$ : $E_x$, constante en $x$ et impaire, est nulle. Il reste

$$\boxed{\vec E=E(x,t)\vec e_y,\qquad E(-x,t)=-E(x,t)}$$

En particulier, le centre $x=0$ est un nœud du champ électrique.

### Q32
> [!INDICATION]
> Le plasma contient des porteurs mobiles. Pour la direction du champ qu'ils contribuent à créer, reprendre les symétries en tenant compte de la nature axiale de $\vec B$.

#### Solution

Le champ induit accélère les électrons, tandis que les ions sont supposés fixes. Le mouvement électronique est un courant ; la loi d'Ampère lui associe une contribution magnétique. Le champ de Q30 est celui des seuls inducteurs : ce n'est pas le champ total dans la torche.

Les champs et courants induits respectent les symétries de l'excitation. À la différence d'un vecteur polaire, un vecteur **axial** dans un plan de symétrie des sources n'a pas de composante tangente à ce plan. Les plans parallèles à $xOy$ laissent donc seulement $B_z$. Sous le demi-tour autour de $Oz$, cette composante est conservée. L'invariance par translation suivant $y$ permet ainsi d'écrire

$$\boxed{\vec B=B(x,t)\vec e_z,\qquad B(-x,t)=B(x,t)}$$

> [!METHODE]
> Le demi-tour est particulièrement utile pour la parité : il conserve l'axe $z$ et inverse l'axe $y$. Une fois les directions trouvées, cela distingue immédiatement les parités de $B_z$ et $E_y$.

### Q33
> [!INDICATION]
> Calculer seulement les composantes non nulles des deux rotationnels, sans traiter les champs comme des scalaires avant cette opération.

#### Solution

Pour $\vec E=E(x,t)\vec e_y$, la composante non nulle du rotationnel est sa composante $z$, égale à $\partial_x E$. Pour $\vec B=B(x,t)\vec e_z$, c'est au contraire la composante $y$, égale à $-\partial_x B$. Les deux lois locales deviennent

$$\boxed{\partial_x E=-\partial_t B}$$

$$\boxed{-\partial_x B=\mu_0 j}$$

Ces relations ne donnent pas encore la manière dont les électrons répondent à $E$. Le choix de cette loi de réponse va décider si le générateur peut ou non fournir une énergie nette au plasma.

**III.B.3) Modèle non collisionnel**

### Q34
> [!INDICATION]
> La loi du milieu porte sur la dérivée temporelle de $j$. Dans les équations de Q33, faire apparaître cette dérivée en permutant deux dérivations.

#### Solution

Dérivons Faraday par rapport à $x$ puis utilisons Ampère. Pour des champs suffisamment réguliers, les dérivations en $x$ et $t$ commutent :

$$\begin{aligned}
\partial_x^2 E&=-\partial_t(\partial_x B)\\
&=\mu_0\partial_t j\\
&=\frac{\mu_0ne^2}{m}E.
\end{aligned}$$

On obtient l'équation demandée avec

$$\boxed{\lambda=\sqrt{\frac{m}{\mu_0ne^2}}}$$

Le coefficient de $E$ doit avoir la dimension de l'inverse d'une longueur au carré. On le vérifie indépendamment : $\mu_0$ a l'unité $\mathrm{N\,A^{-2}}$, soit $\mathrm{kg\,m\,C^{-2}}$. Après multiplication par une densité en $\mathrm{m^{-3}}$ et par une charge au carré, puis division par une masse, il reste $\mathrm{m^{-2}}$. La grandeur $\lambda$ est bien une **longueur de pénétration** ; elle n'est pas ici la longueur d'onde optique des questions précédentes.

### Q35
> [!INDICATION]
> Résoudre l'équation en $x$ à $t$ fixé. Les constantes de la solution spatiale peuvent dépendre du temps.

> [!INDICATION]
> Exploiter la parité avant d'intégrer la loi de Faraday. Quelle sorte de terme supplémentaire une intégration en temps peut-elle laisser ?

#### Solution

L'équation a pour exposants spatiaux $+1/\lambda$ et $-1/\lambda$. Écrivons sa solution sous une forme adaptée aux symétries :

$$E(x,t)=A(t)\sinh(x/\lambda)+C(t)\cosh(x/\lambda).$$

L'imparité impose $C(t)=0$ ; **$E=A(t)\sinh(x/\lambda)$**. La loi de Faraday donne par conséquent

$$\partial_t B=-\frac{A(t)}{\lambda}\cosh(x/\lambda).$$

En intégrant en temps, on trouve une amplitude temporelle multipliée par $\cosh(x/\lambda)$, plus une fonction de $x$ indépendante du temps. Ce dernier terme représente un champ statique, exclu ici. Pour déterminer l'amplitude sans calculer de primitive de $A$, il suffit d'imposer $B(a,t)=B_0(t)$. Ainsi

$$\boxed{B(x,t)=\frac{\cosh(x/\lambda)}{\cosh(a/\lambda)}B_0(t)}$$

La valeur en $-a$ est automatiquement la même, conformément à la parité magnétique.

### Q36
> [!INDICATION]
> À partir de $B$, la dérivée temporelle renseigne sur $E$ et la dérivée spatiale sur $j$. Ne pas échanger ces rôles.

#### Solution

En réinjectant $B$ dans Faraday, $\partial_x E$ est proportionnelle à $-\dot B_0\cosh(x/\lambda)$. L'intégration depuis $x=0$ ne laisse pas de constante, car $E(0,t)=0$. On trouve

$$\boxed{E(x,t)=-\lambda\,\dot B_0(t)\frac{\sinh(x/\lambda)}{\cosh(a/\lambda)}}$$

D'autre part, la loi d'Ampère donne directement

$$\boxed{j(x,t)=-\frac{B_0(t)}{\mu_0\lambda}\frac{\sinh(x/\lambda)}{\cosh(a/\lambda)}}$$

Les deux fonctions sont impaires. Si l'excitation est sinusoïdale, $j$ suit $B_0$ tandis que $E$ suit sa dérivée, au même signe global près : les grandeurs $j$ et $E$ sont alors en quadrature temporelle.

### Q37
> [!INDICATION]
> Calculer le travail du champ par unité de temps et de volume. Chercher dans le résultat la dérivée temporelle d'une énergie plutôt qu'une expression toujours positive.

#### Solution

La force magnétique ne travaille pas sur une charge. La puissance volumique reçue par les porteurs est donc $P_{\mathrm{vol}}=\vec j\cdot\vec E$. En multipliant les expressions de Q36 :

$$P_{\mathrm{vol}}=\frac{B_0(t)\dot B_0(t)}{\mu_0}
\left(\frac{\sinh(x/\lambda)}{\cosh(a/\lambda)}\right)^2.$$

Le facteur spatial est indépendant du temps et $B_0\dot B_0$ est la dérivée de $B_0^2/2$. Son intégrale sur une période est nulle : **$\langle P_{\mathrm{vol}}\rangle=0$**, sans qu'il soit nécessaire de supposer la forme sinusoïdale.

La loi du modèle donne la même interprétation directement :

$$jE=\frac{\partial}{\partial t}\left(\frac{m j^2}{2ne^2}\right).$$

Avec $j=-ne v_y$, la quantité dérivée est l'énergie cinétique volumique du mouvement électronique. Les électrons peuvent en recevoir pendant une partie du cycle, puis la restituer. **Il manque un dépôt irréversible d'énergie** pour compenser, notamment, les pertes thermiques et radiatives et maintenir la torche en fonctionnement.

**III.B.4) Modèle collisionnel**

### Q38
> [!INDICATION]
> Remplacer la loi d'accélération des électrons par la loi d'Ohm. Éliminer d'abord $E$ en faveur d'une dérivée de $B$.

#### Solution

La réponse ohmique instantanée est $j=\sigma E$. Avec le signe de la loi d'Ampère obtenu en Q33 :

$$E=-\frac{1}{\mu_0\sigma}\partial_x B.$$

Une dérivation en $x$ puis l'emploi de Faraday conduisent à

$$\boxed{\partial_t B=D\,\partial_x^2 B,\qquad D=\frac{1}{\mu_0\sigma}}$$

C'est une équation de **diffusion**, avec un coefficient positif. Elle est du premier ordre en temps : malgré l'excitation alternative, il ne s'agit pas de l'équation de propagation dans le vide.

### Q39
> [!INDICATION]
> Lire la dimension du coefficient de diffusion dans l'équation précédente, sans décomposer le siemens en unités de base.

#### Solution

Pour que $D\partial_x^2 B$ ait la dimension de $\partial_tB$, il faut que $D$ s'exprime en $\mathrm{m^2\,s^{-1}}$. Or

$$\delta^2=\frac{2D}{\omega}.$$

La pulsation a pour dimension l'inverse d'un temps ; $\delta^2$ s'exprime donc en mètres carrés. **$\delta$ est une longueur**. Elle compare la distance sur laquelle le champ peut diffuser à l'échelle de temps imposée par l'excitation.

### Q40
> [!INDICATION]
> Passer à l'amplitude complexe spatiale avec la convention temporelle du sujet. Vérifier le carré de l'exposant spatial choisi.

> [!INDICATION]
> Choisir la combinaison des deux exponentielles qui satisfait la parité, puis normaliser au bord, pas au centre.

#### Solution

En écrivant $\underline{\vec B}=f(x)e^{i\omega t}\vec e_z$, la dérivation temporelle de Q38 devient une multiplication par $i\omega$. L'équation en $x$ est

$$f''=i\mu_0\sigma\omega f.$$

Comme $\mu_0\sigma\omega=2/\delta^2$ et $(1+i)^2=2i$, on peut poser $\kappa=(1+i)/\delta$. La solution spatiale générale combine $\cosh(\kappa x)$ et $\sinh(\kappa x)$. Le champ magnétique est pair : seul le cosinus hyperbolique subsiste. La condition sur $f(a)$ donne

$$\boxed{\underline{\vec B}(x,t)=f_0\frac{\cosh\!\big((1+i)x/\delta\big)}{\cosh\!\big((1+i)a/\delta\big)}e^{i\omega t}\vec e_z}$$

Le champ physique est la partie réelle de cette expression. Pour une lame de plasma d'épaisseur finie, le cosinus hyperbolique tient compte de l'excitation **aux deux faces** ; une seule exponentielle décroissante ne satisferait pas leur symétrie.

### Q41
> [!INDICATION]
> Partir du gradient de l'amplitude magnétique pour trouver l'amplitude électrique. Pour la puissance moyenne, utiliser un module carré et non le carré d'un champ complexe.

> [!INDICATION]
> Comparer la demi-épaisseur du plasma à la longueur de peau. L'énoncé donne une fréquence en hertz, alors que la formule fait intervenir une pulsation.

#### Solution

Avec $\kappa=(1+i)/\delta$, l'amplitude électrique se déduit du champ précédent par la loi d'Ampère et la loi d'Ohm :

$$g(x)=-\frac{f_0\kappa}{\mu_0\sigma}\frac{\sinh(\kappa x)}{\cosh(\kappa a)}.$$

Le courant et le champ électrique sont en phase localement puisque $\sigma$ est réelle et positive. Pour des amplitudes complexes de crête, la puissance moyenne vaut

$$\boxed{\langle P_{\mathrm{vol}}\rangle=\frac{\sigma}{2}|g(x)|^2}$$

Cela permet d'interpréter les profils de la figure 11 :

- **Au centre**, le champ électrique est nul par imparité ; il n'y a pas de chauffage local dans ce modèle. Le profil de puissance est pair et croît vers les faces.
- **Lorsque $a/\delta$ est petit**, le champ magnétique pénètre presque uniformément. Au premier ordre, Faraday donne alors $g(x)\simeq-i\omega f_0 x$ : le profil de puissance est approximativement parabolique et le chauffage est faible à basse fréquence pour $f_0$ fixé.
- **Lorsque la pulsation augmente**, $\delta$ diminue. Pour $a\gg\delta$, à la distance $a-|x|$ de la face la plus proche et dans sa couche périphérique, l'amplitude décroît sensiblement comme $\exp[-(a-|x|)/\delta]$. La puissance, proportionnelle à son carré, est encore plus localisée : c'est l'**effet de peau**. Sur la figure 11, la valeur sur les bords passe d'environ $0{,}2$ pour $a/\delta=0{,}6$ à $2{,}6$, $4{,}9$ puis $7{,}4$ (unité arbitraire) pour $a/\delta=2{,}0$, $2{,}8$ et $3{,}4$, alors que la puissance reste quasi nulle pour $|x|/a\lesssim0{,}25$.

Pour $\nu\simeq10^7\ \mathrm{Hz}$, on doit employer $\omega=2\pi\nu$. Les valeurs de conductivité et de perméabilité du sujet donnent $\delta\simeq5\times10^{-3}\ \mathrm m$. Le rapport $a/\delta$ est donc voisin de **2**, ce qui correspond à la courbe $a/\delta=2{,}0$ de la figure 11 : la longueur de pénétration n'est pas négligeable, mais elle est inférieure au rayon d'environ un centimètre. Une émission plus intense en couronne est cohérente avec une excitation et un chauffage privilégiés en périphérie.

L'amélioration décisive par rapport à Q37 est énergétique : **les collisions permettent un transfert moyen positif au plasma**, qui peut ainsi compenser ses pertes. L'accord avec la vue axiale est qualitatif ; le modèle plan ne calcule ni l'écoulement du gaz ni l'émission lumineuse locale d'une torche cylindrique.

## Bilan

Trois contrôles permettent de retrouver l'essentiel du sujet :

1. **Identifier ce qui est compté et dans quel volume.** Un ion partagé n'est pas un ion entier dans la maille ; une prise d'essai n'est pas la solution totale ; une quantité dosée en retour n'est pas la quantité échangée.
2. **Comparer deux échelles pour parler de résolution.** Le réseau disperse les longueurs d'onde, mais c'est la comparaison du déplacement du pic avec sa demi-largeur qui fournit $\Delta\lambda_{\min}$. Un grand angle de diffraction n'est pas à lui seul une garantie de bonne résolution.
3. **Tester un modèle par un bilan d'énergie.** Les deux modèles de plasma prédisent des champs induits. Seul le calcul de $\langle\vec j\cdot\vec E\rangle$ permet de décider si la source peut entretenir la torche. La comparaison de $\delta$ au rayon renseigne ensuite sur le lieu du dépôt d'énergie.
