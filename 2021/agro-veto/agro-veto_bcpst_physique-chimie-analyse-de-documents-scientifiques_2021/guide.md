# Agro-Véto BCPST — Physique-chimie, analyse de documents scientifiques 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction (tour 1) | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

*Quelques problèmes hémodynamiques de la girafe* · A BCPST-0821. Les 30 questions et sous-questions sont traitées, avec les huit documents et le lexique.

## I.1 — Statique des fluides

### 1.1a — Densité de force de pression

> [!INDICATION]
> Raisonner sur les deux faces opposées d’un parallélépipède.

#### Solution

Dans la direction $x$, la différence des forces sur les deux faces vaut $[p(x)-p(x+\mathrm dx)]\mathrm dy\,\mathrm dz=-\partial_xp\,\mathrm dV$. Les trois directions donnent $\mathrm d\vec F_p/\mathrm dV=-\vec\nabla p$, en $\mathrm{N\,m^{-3}}$.

### 1.1b — Statique des fluides

> [!INDICATION]
> Faire le bilan des forces sur le volume élémentaire immobile.

#### Solution

La seule force volumique extérieure est le poids. L’équilibre impose $-\vec\nabla p+\rho\vec g=\vec0$. L’axe $z$ étant ascendant, $\mathrm dp/\mathrm dz=-\rho g$.

### 1.1c — Pression motrice

> [!INDICATION]
> Intégrer entre l’altitude de référence et le point considéré.

#### Solution

Pour $\rho$ et $g$ uniformes, $p(z)=p_0-\rho g(z-z_0)$. Il s’ensuit que $p+\rho gz=p_0+\rho gz_0$ est constante. Soustraire une pression atmosphérique constante donne la même propriété pour $P+\rho gz$.

### 1.1d — Pressions dans les deux postures

> [!INDICATION]
> Calculer la variation de pression par mètre et vérifier le signe du dénivelé.

#### Solution

Le gradient hydrostatique vaut $\rho g=1{,}039\times10^4\ \mathrm{Pa\,m^{-1}}$, soit 77,9 mmHg par mètre. Debout, en partant du cerveau à 4 m et 100 mmHg, le cœur à 2 m serait à **256 mmHg** ($3{,}41\times10^4$ Pa) et les pieds à 0 m à **412 mmHg** ($5{,}49\times10^4$ Pa). Les mesures sont 175 et 260 mmHg. Les écarts dépassent l’incertitude de l’ordre de 20 mmHg. Le sang circule dans un circuit alimenté par une pompe, avec des résistances et des régulations locales.

En posture de boisson, le cerveau est 1,2 m sous le cœur. Le calcul à partir de 175 mmHg donne **269 mmHg** ($3{,}58\times10^4$ Pa), compatible avec les 255 mmHg mesurés dans la précision annoncée. Cette compatibilité locale ne suffit pas à valider un modèle hydrostatique de tout le circuit.

## I.2 — Loi de Poiseuille

### 1.2a — Débit en conduite horizontale

> [!INDICATION]
> Intégrer sur les anneaux de section $2\pi r\,\mathrm dr$.

#### Solution

En écoulement permanent, $D_V=\int_0^a v_z(r)\,2\pi r\,\mathrm dr=\frac{\pi\Delta P}{2\eta L}[a^2r^2/2-r^4/4]_0^a=\pi a^4\Delta P/(8\eta L)$ en $\mathrm{m^3\,s^{-1}}$.

### 1.2b — Résistance hydraulique

> [!INDICATION]
> Établir la relation entre la différence de pression et le débit volumique.

#### Solution

On définit $R=\Delta P/D_V$. La loi précédente donne $R=8\eta L/(\pi a^4)$ en $\mathrm{Pa\,s\,m^{-3}}$ et $\lambda=R/L=8\eta/(\pi a^4)$. Une faible variation de rayon modifie donc fortement la résistance.

### 1.2c — Conduites en parallèle

> [!INDICATION]
> Indiquer la différence de pression commune et la grandeur qui s’additionne.

#### Solution

Les $n$ branches relient les deux mêmes nœuds. Chaque branche reçoit la même différence de pression et porte $D_i=\Delta P/R$. La conservation du débit donne $D_V=\sum_i D_i=n\Delta P/R$. Ainsi $R_{\mathrm e}=R/n$.

### 1.2d — Conduite verticale

> [!INDICATION]
> Calculer la différence de pression motrice entre le bas et le haut.

#### Solution

L’intégrale radiale fournit $D_V=\pi a^4(\Delta P-\rho gL)/(8\eta L)$. Si $\Pi=P+\rho gz$, on a $\Pi_{\rm bas}-\Pi_{\rm haut}=\Delta P-\rho gL$. En définissant $R=\Delta\Pi/D_V$, on retrouve $8\eta L/(\pi a^4)$.

## I.3 — Échangeur thermique

### 1.3a — Conservation des débits

> [!INDICATION]
> Distinguer ce qu’imposent le régime permanent et la masse volumique constante.

#### Solution

La masse ne s’accumule pas dans un tronçon de conduite et la paroi empêche tout échange de matière entre les fluides. Pour chaque fluide, $D_{m,\mathrm{entrée}}=D_{m,\mathrm{sortie}}$. Comme sa masse volumique est uniforme, $D_V=D_m/\rho$ est lui aussi conservé.

### 1.3b — Bilans d’énergie sur un tronçon

> [!INDICATION]
> Identifier la surface latérale du cylindre et les signes des deux flux de chaleur.

#### Solution

Sur $\mathrm dx$, la puissance échangée est $2\pi ak(T_1-T_2)\mathrm dx$. Sans travail utile ni variation sensible d’énergie mécanique, le premier principe donne $D_{m1}c_1\mathrm dT_1=-2\pi ak(T_1-T_2)\mathrm dx$ et $D_{m2}c_2\mathrm dT_2=+2\pi ak(T_1-T_2)\mathrm dx$. En posant $\delta_i=D_{mi}c_i/(2\pi ak)$, de dimension une longueur, on obtient $T'_1=(T_2-T_1)/\delta_1$ et $T'_2=(T_1-T_2)/\delta_2$.

### 1.3c — Invariant thermique

> [!INDICATION]
> Additionner les deux bilans de puissance précédents.

#### Solution

$\delta_1T'_1+\delta_2T'_2=0$, donc $\theta=\delta_1T_1+\delta_2T_2$ est constante. La somme des flux d’enthalpie se conserve, car chaque échange interne perdu par un fluide est reçu par l’autre.

### 1.3d — Équation de l’écart thermique

> [!INDICATION]
> Soustraire les deux équations différentielles.

#### Solution

Pour $\Delta T=T_1-T_2$, $\Delta T'=-(1/\delta_1+1/\delta_2)\Delta T$. Ainsi $\Delta T'+\Delta T/\delta=0$, où $\delta=\delta_1\delta_2/(\delta_1+\delta_2)$.

### 1.3e — Décroissance de l’écart

> [!INDICATION]
> Utiliser les températures à l’entrée pour fixer la constante d’intégration.

#### Solution

$\Delta T(x)=(T_{1e}-T_{2e})\exp(-x/\delta)$. Le signe demeure positif et la distance caractéristique de rapprochement est $\delta$.

### 1.3f — Températures de sortie et tracé

> [!INDICATION]
> Utiliser successivement l’annulation de l’écart et la conservation de $\theta$.

#### Solution

À longueur infinie, $T_{1f}=T_{2f}=T_f=(\delta_1T_{1e}+\delta_2T_{2e})/(\delta_1+\delta_2)$. Les courbes approchent cette asymptote, la première depuis le haut et la seconde depuis le bas. Plus précisément, $T_1=T_f+\delta_2\Delta T/(\delta_1+\delta_2)$ et $T_2=T_f-\delta_1\Delta T/(\delta_1+\delta_2)$.

![Figure 1 — Températures d’un échangeur à co-courant, cas de deux débits de capacité thermique égaux](figures/co-courant.svg)

## II.1 — Perte de pression dans le rete

### 2.1a — Résistance du réseau carotidien

> [!INDICATION]
> Convertir le diamètre en rayon et tenir compte des 90 branches.

#### Solution

Avec $a=50\ \mu\mathrm m$, $L=150\ \mu\mathrm m$, $n=90$ et $\eta=3{,}9\times10^{-3}\ \mathrm{Pa\,s}$, le modèle donne $R_{\mathrm e}=8\eta L/(\pi n a^4)\simeq2{,}65\times10^9\ \mathrm{Pa\,s\,m^{-3}}$.

### 2.1b — Chute de pression dans le rete

> [!INDICATION]
> Employer le débit traversant le réseau, qui diffère du débit total de la carotide.

#### Solution

Le document 8 indique $D_V=2{,}1\ \mathrm{cm^3\,s^{-1}}=2{,}1\times10^{-6}\ \mathrm{m^3\,s^{-1}}$. La perte vaut $R_{\mathrm e}D_V\simeq5{,}56\times10^3\ \mathrm{Pa}$, soit **42 mmHg**.

### 2.1c — Remplacement par un conduit

> [!INDICATION]
> Conserver la somme des aires et la longueur.

#### Solution

$\pi A^2=n\pi a^2$, donc le rayon de la conduite unique est $A=\sqrt n\,a$. Sa résistance vaut $8\eta L/(\pi n^2a^4)=R_{\mathrm e}/n$. À débit total identique, la chute est donc d’environ **62 Pa**, soit **0,46 mmHg**. Le modèle trouve bien une perte supérieure dans le réseau divisé.

## II.2 — Refroidissement cérébral

### 2.2a — Refroidissement sélectif du cerveau

> [!INDICATION]
> Suivre séparément le sang veineux des muqueuses et le sang artériel qui ira au cerveau.

#### Solution

L’évaporation nasale prélève de la chaleur aux muqueuses et au sang qui les traverse. Ce sang veineux refroidi rejoint le lac veineux où baignent les nombreuses petites artères du rete. Leur grande surface facilite le transfert de chaleur du sang artériel vers le sang veineux. Le cerveau reçoit alors un sang plus frais que celui de la carotide en amont du réseau.

### 2.2b — Mesures sur les girafes

> [!INDICATION]
> Lire chaque série par rapport à la même référence initiale.

#### Solution

Durant le suivi, les deux températures varient souvent dans le même sens. Vers le premier pic, la carotide gagne environ 4,5 °C et le cerveau environ 2,7 °C. Près d’un pic ultérieur, les hausses avoisinent 6 et 3,5–4 °C. La hausse moindre du cerveau est compatible avec un refroidissement sélectif. Ces mesures sur deux girafes ne localisent pas à elles seules la cause de la différence.

### 2.2c — Effet de l’humidité

> [!INDICATION]
> Relier le changement d’humidité à l’efficacité de l’évaporation.

#### Solution

À 32,5 °C inchangés, la saturation de l’air en vapeur réduit l’évaporation nasale. Chez la chèvre, l’hypothalamus se réchauffe de 0,4 °C en quelques minutes, tandis que le corps commence à se réchauffer après 12 min et ne gagne que 0,2 °C à 20 min. La précocité et l’amplitude cérébrales appuient le mécanisme de refroidissement par l’évaporation chez cet autre artiodactyle. Son extrapolation à la girafe repose sur l’anatomie commune.

## II.3 — Trois modèles de circulation

### 2.3a — Sortie à l’air libre

> [!INDICATION]
> Revenir à la définition de pression relative.

#### Solution

Dans le modèle de la chute d’eau, la sortie au point 2 est à la pression atmosphérique. Sa pression relative est donc $P_2=0$.

### 2.3b — Débit du modèle de la chute d’eau

> [!INDICATION]
> Prendre le point 1 comme origine des altitudes.

#### Solution

Entre 1 et 2, $\lambda L D_V=\Pi_1-\Pi_2=P_1-\rho gh$. Ainsi $D_V=(P_1-\rho gh)/(\lambda L)$.

### 2.3c — Débit ascendant positif

> [!INDICATION]
> Déterminer le signe de chaque facteur du dénominateur.

#### Solution

$\lambda L>0$. Pour irriguer le cerveau dans ce modèle, il faut donc $P_1>\rho gh$. À l’égalité, le cœur équilibre exactement la colonne de sang et le débit est nul.

### 2.3d — Débit du modèle de siphon

> [!INDICATION]
> Séparer le bilan sur le circuit entier du bilan sur le tronçon ascendant.

#### Solution

Les points 1 et 3 sont au même niveau et $P_3=0$. Les deux tronçons rigides, de longueur $L$ et $h$, portent le même débit. Donc $\Pi_1-\Pi_3=\lambda(L+h)D_V=P_1$, d’où $D_V=P_1/[\lambda(L+h)]$.

### 2.3e — Seuil de pression dans le siphon

> [!INDICATION]
> Identifier ce qui se compense lors d’un tour du circuit.

#### Solution

Un débit positif demande seulement $P_1>0$. Le gain de pression motrice associé à la descente compense le coût gravitaire de la montée sur une boucle fermée. Il reste les pertes visqueuses.

### 2.3f — Pression au sommet du siphon

> [!INDICATION]
> Réinjecter le débit dans le bilan de 1 à 2.

#### Solution

$P_2=P_1-\rho gh-\lambda LD_V=hP_1/(L+h)-\rho gh$. Pour $L\simeq h=2$ m et $P_1=175$ mmHg, on trouve $P_2\simeq87{,}5-156=-68$ mmHg. Au point 2, veineux, le document 1 rapporte **+13 à +16 mmHg**. Cette valeur du modèle rigide est incompatible avec les mesures. Pour que $P_2>0$, il faut $P_1>\rho g(L+h)$, soit environ 312 mmHg avec ces longueurs.

### 2.3g — Retour par une veine collabable

> [!INDICATION]
> Dans la veine, les pressions relatives sont nulles aux deux extrémités, mais leurs altitudes sont différentes.

#### Solution

$\Pi_2-\Pi_3=\rho gh=\lambda_c hD_V$ donne $D_V=\rho g/\lambda_c$. Dans la partie montante, $P_1-\rho gh=\lambda L D_V$, donc $P_1=\rho gh+\rho g\lambda L/\lambda_c$. La gravité entretient le débit descendant et la résistance veineuse en limite la valeur.

### 2.3h — Travail et puissance de la pompe

> [!INDICATION]
> Effectuer le bilan entre les points 3 et 1 à altitude et vitesse identiques.

#### Solution

Le travail massique utile fourni par la pompe est l’augmentation de $P/\rho+v^2/2+gz$. Les deux derniers termes se compensent ici. Ainsi $w_u=(P_1-P_3)/\rho$ en J/kg et $\mathcal P_u=\rho D_Vw_u=(P_1-P_3)D_V$ en watts. Pour $P_3\simeq0$, une pression artérielle accrue demande, à débit donné, une puissance cardiaque accrue.

## III — Discussion des modèles et sauropodes

### 3.1 — Comparer les deux modèles à pression veineuse nulle

> [!INDICATION]
> Comparer les conditions au sommet, la continuité veineuse et la dissipation en descente.

#### Solution

Dans les deux modèles, $P_2=0$ et le cœur doit donner $P_1>\rho gh$ pour que le débit ascendant soit positif. Le débit dans l’artère obéit donc à la même loi. En revanche, la veine collabable est un conduit fermé. Elle dissipe le gain d’énergie de pesanteur en pertes visqueuses et son état de fermeture détermine $\lambda_c$. Une chute libre met le fluide au contact de l’atmosphère et transforme d’abord ce gain en énergie cinétique. L’analogie hydraulique en amont ne suppose donc pas la même anatomie en aval.

### 3.2 — Le cas d’un sauropode au cou dressé

> [!INDICATION]
> Distinguer les pressions artérielle et veineuse au niveau cérébral et rendre explicites les hypothèses numériques.

#### Solution

La figure 7 donne $h\simeq8$ m entre le cœur et le cerveau, soit une différence hydrostatique de $8{,}31\times10^4$ Pa ou **623 mmHg**. Viser par hypothèse 80 à 100 mmHg de pression artérielle cérébrale conduit à environ **700–725 mmHg au cœur**, avant même de chiffrer les pertes visqueuses. Dans le modèle de la chute d’eau, la pression veineuse au sommet est nulle. L’ampleur de la pression requise rend intelligibles le coût mécanique et le coût métabolique évoqués par le document 7.

Les partisans du siphon font valoir que le retour descendant compense la montée. Une pompe à pression modérée pourrait donc vaincre les seules pertes de charge. Mais avec $L\simeq h$ et, par hypothèse, $P_1=175$ mmHg, la pression **veineuse** au sommet serait $P_2\simeq175/2-623=-536$ mmHg. Des pressions relatives aussi négatives rendraient les conduits déformables sensibles au collapsus, pourraient favoriser la formation de bulles et exposeraient à une entrée d’air en cas de lésion. Maintenir $P_2>0$ exigerait même plus de 1 240 mmHg si les deux branches rigides ont les mêmes caractéristiques. Ces ordres de grandeur dépendent de la posture, du débit et de l’anatomie, inconnus chez l’animal vivant. Ils illustrent les objections opposées aux deux modèles.
