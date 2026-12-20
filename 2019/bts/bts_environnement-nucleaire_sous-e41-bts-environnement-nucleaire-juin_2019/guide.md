# BTS Environnement nucléaire — sous e41 bts environnement nucleaire juin 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d56c08aa3ba5e8597e58b4692b06043cc91264e7#diff-d1602ff28fbd432f08f89f040edcb5fd3f127a385cb8e2324480d01662c5a0c3) |

## Présentation du sujet

La sous-épreuve U4.1 « Pré-étude et modélisation » dure quatre heures et a un coefficient de 3. La calculatrice est autorisée. L’épreuve suit la préparation du remplacement d’un générateur de vapeur dans un centre nucléaire de production d’électricité. Les branches chaude et froide du circuit primaire ont chacune un poste de découpe et un sas ventilé. Le sujet compte 39 questions réparties en sept parties, dont beaucoup peuvent se traiter indépendamment.

- Les **parties 1 et 3** portent sur le bilan de puissance d’un chantier et sur la distribution triphasée. Elles mobilisent les tensions simples et composées, le facteur de puissance et le couplage étoile.
- Les **parties 2 et 4** traitent de l’activation du cobalt, de la protection contre le rayonnement gamma et des doses individuelles liées aux temps de présence.
- La **partie 5** étudie les conditions de découpe. Elle combine la propagation du bruit, la loi de Bernoulli et la lecture des données du filtre et de sa gaine.
- Les **parties 6 et 7** exploitent des mesures de contamination. La contamination de l’air se traite par un bilan de renouvellement et la contamination labile des surfaces par une comparaison à un seuil statistique.

Les calculs de dose individuelle et les trois termes de Bernoulli des Q5.2.2 à Q5.2.4 se traitent rapidement. Les parties 2 et 5 demandent de garder du temps pour les annexes. Les valeurs demandées en Q1.5 et Q5.2.5 permettent de poursuivre le raisonnement en cas de blocage. Les traits de raccordement et les abaques se lisent dans le PDF du sujet.

## Partie 1 — Contrôle de dimensionnement du transformateur d’appoint

En triphasé équilibré, on peut calculer la puissance apparente à partir de la tension entre phases et du courant de ligne. Le triangle des puissances donne ensuite les composantes active et réactive. Ces deux composantes s’additionnent séparément quand plusieurs récepteurs sont alimentés par le même transformateur.

### Q1.1

> [!INDICATION]
> Repérer la colonne de la plaque signalétique qui correspond à la tension entre phases du secondaire.

> [!INDICATION]
> Calculer la puissance apparente, puis projeter sur les deux côtés du triangle des puissances.

#### Solution

L’annexe 1 associe la tension composée de $400\ \mathrm V$ à un courant de ligne de $3{,}30\ \mathrm A$. La puissance apparente d’un déprimogène vaut

$$S_d=\sqrt 3\,UI$$

$$S_d\simeq2{,}29\ \mathrm{kVA}$$

Le facteur de puissance vaut $0{,}83$. Le moteur est inductif, donc le signe de sa puissance réactive absorbée est positif.

$$P_d=S_d\cos\varphi$$

$$\boxed{P_d\simeq1{,}90\ \mathrm{kW}}$$

$$Q_d=S_d\sqrt{1-\cos^2\varphi}$$

$$\boxed{Q_d\simeq1{,}28\ \mathrm{kVAr}}$$

> [!PIEGE]
> Le facteur $\sqrt 3$ accompagne le produit de la tension composée et du courant de ligne. La plaque propose deux couples tension-courant, chacun associé à un couplage.

### Q1.2

> [!INDICATION]
> Identifier sur la plaque ce que représente l’indice $u$ et choisir la grandeur d’entrée correspondante calculée à la question précédente.

#### Solution

La puissance utile sur l’arbre du moteur est $P_u=1{,}50\ \mathrm{kW}$. La puissance électrique qui rend possible ce travail mécanique et couvre les pertes est la puissance active $P_d$.

$$\eta_d=\frac{P_u}{P_d}$$

$$\boxed{\eta_d\simeq79{,}0\ \%}$$

Les puissances du rapport s’expriment dans la même unité. Le quotient est sans dimension.

### Q1.3

> [!INDICATION]
> Lire la puissance et le facteur de puissance de la machine dans l’annexe 3. Utiliser la relation entre la tangente du déphasage et le rapport des puissances.

#### Solution

Le tableau de l’annexe 3 donne une « puissance moteur » de 55 kW et un facteur de puissance de $0{,}92$. Le bilan attendu en Q1.5 indique que les 55 kW s’utilisent comme puissance active absorbée dans le modèle de l’épreuve.

$$\boxed{P_m=55\ \mathrm{kW}}$$

Comme $P_m=S_m\cos\varphi_m$ et $Q_m=S_m\sin\varphi_m$, on peut éliminer la puissance apparente $S_m$.

$$Q_m=P_m\tan\varphi_m$$

$$\boxed{Q_m\simeq23{,}4\ \mathrm{kVAr}}$$

Si une fiche technique spécifiait une puissance utile sur l’arbre, il faudrait aussi connaître le rendement pour en déduire la puissance active absorbée.

### Q1.4

> [!INDICATION]
> Relier le caractère purement résistif au déphasage entre la tension et le courant.

#### Solution

La tension et le courant sont en phase pour une charge résistive. La puissance apparente est alors égale à la puissance active, et le terme réactif s’annule.

$$\boxed{P_e=1{,}0\ \mathrm{kW}}$$

$$\boxed{Q_e=0\ \mathrm{kVAr}}$$

### Q1.5

> [!INDICATION]
> Établir un bilan pour un chantier en comptant les trois appareils. Étendre ce bilan aux deux chantiers en fonctionnement simultané.

> [!INDICATION]
> Appliquer le triangle des puissances aux deux totaux obtenus.

#### Solution

Chaque chantier comporte un déprimogène, une machine orbitale et un éclairage. Les deux chantiers ont les mêmes charges. Pour les puissances actives et réactives, on obtient respectivement

$$P_t=2(P_d+P_m+P_e)$$

$$Q_t=2(Q_d+Q_m+Q_e)$$

Les valeurs avant l’arrondi à l’unité sont environ $115{,}8\ \mathrm{kW}$ et $49{,}4\ \mathrm{kVAr}$.

$$\boxed{P_t\simeq116\ \mathrm{kW}}$$

$$\boxed{Q_t\simeq49\ \mathrm{kVAr}}$$

Le triangle des puissances donne la puissance apparente appelée au secondaire par la découpe.

$$S_t=\sqrt{P_t^2+Q_t^2}$$

$$\boxed{S_t\simeq126\ \mathrm{kVA}}$$

> [!METHODE]
> Avec plusieurs appareils de facteurs de puissance différents, regrouper les termes en kW et ceux en kVAr. La puissance apparente de l’installation se calcule à partir de ces deux sommes.

### Q1.6

> [!INDICATION]
> Ramener le besoin des deux chantiers au besoin de l’ensemble de l’opération, puis appliquer la marge demandée.

#### Solution

Le calcul proposé assimile la part énergétique de 60 % à la part du besoin apparent appelé en régime nominal simultané. Cette hypothèse revient, si la proportion s’applique à la puissance active, à prendre le même facteur de puissance global pour la découpe et pour l’ensemble de l’opération.

$$S_{\mathrm{RGV}}=\frac{S_t}{0{,}60}$$

$$S_{\mathrm{RGV}}\simeq210\ \mathrm{kVA}$$

La marge minimale requise donne

$$S_{\min}=1{,}5S_{\mathrm{RGV}}$$

$$S_{\min}\simeq315\ \mathrm{kVA}$$

**Le transformateur de 400 kVA convient sous cette hypothèse.** Il assure un coefficient d’environ 1,91, supérieur aux 1,5 requis. Le secondaire 230/400 V correspond à l’alimentation des récepteurs du sujet.

## Partie 2 — Préparation du lieu d’installation du transformateur d’appoint

Le point chaud est modélisé par du cobalt 60. Les premières questions portent sur la constitution et l’énergie du noyau. L’étude de protection mobilise ensuite deux lois, la dilution géométrique du rayonnement avec la distance et l’atténuation exponentielle lors de la traversée du plomb.

### 2.1 Description du point chaud

### Q2.1.1

> [!INDICATION]
> Dans la notation d’un nucléide, repérer le nombre de masse et le numéro atomique. L’annexe 4 donne le numéro atomique du cobalt.

#### Solution

Le numéro atomique $Z$ compte les protons et le nombre de masse $A$ compte tous les nucléons. Le nombre de neutrons s’obtient par différence.

$$N=A-Z$$

Pour le cobalt 59, $A=59$ et $Z=27$. Son noyau contient **27 protons et 32 neutrons**.

### Q2.1.2

> [!INDICATION]
> Lors de la capture d’un neutron, établir le bilan du nombre de nucléons et de la charge. Penser à la désexcitation du noyau formé.

#### Solution

Le neutron incident apporte un nucléon de charge nulle. Le produit a donc 60 nucléons et garde ses 27 protons. L’annexe 4 indique une réaction de type capture radiative.

$$\boxed{{}^{59}_{27}\mathrm{Co}+{}^{1}_{0}\mathrm n\longrightarrow{}^{60}_{27}\mathrm{Co}+\gamma}$$

Le photon accompagne la formation du noyau de cobalt 60. Les données bêta de l’annexe décrivent la désintégration ultérieure de ce noyau.

### Q2.1.3

> [!INDICATION]
> Comparer les masses du noyau lié et de ses nucléons pris séparément. Choisir l’ordre de soustraction en fonction de l’énergie libérée à la formation du noyau.

#### Solution

Le défaut de masse positif correspond à la masse des nucléons séparés diminuée de la masse du noyau lié. L’énoncé appelle $m_{\mathrm{Co}}$ « masse du noyau » : on suit cette donnée, dont la remarque ci-dessous précise la nature.

$$\Delta m=Zm_p+Nm_n-m_{\mathrm{Co}}$$

$$\Delta m=(27\times1{,}007277+32\times1{,}008665-58{,}93319)\ \mathrm u$$

$$\boxed{\Delta m\simeq0{,}54057\ \mathrm u}$$

> [!PIEGE]
> La donnée $58{,}93319$ u est en réalité la masse de l’atome de $^{59}\mathrm{Co}$, électrons compris. Avec la masse nucléaire, soit $58{,}93319-27\times0{,}00054858\approx58{,}91838$ u, on trouve $\Delta m\approx0{,}55538$ u, $E_\ell\approx517$ MeV et environ $8{,}77$ MeV par nucléon. Les valeurs du corrigé suivent l’énoncé.

### Q2.1.4

> [!INDICATION]
> Convertir la masse obtenue en énergie à l’aide de l’équivalence donnée dans l’énoncé. Rapporter ensuite le résultat au nombre de nucléons.

#### Solution

L’énergie de liaison est l’énergie qu’il faudrait fournir pour séparer le noyau en ses nucléons. Le facteur $931{,}5\ \mathrm{MeV}$ traduit l’équivalent énergétique d’une unité de masse atomique.

$$E_{\ell}=\Delta m\,c^2$$

$$E_{\ell}\simeq0{,}540569\times931{,}5\ \mathrm{MeV}$$

$$\boxed{E_{\ell}\simeq503{,}5\ \mathrm{MeV}}$$

L’énergie moyenne correspond au partage de cette valeur entre les 59 nucléons.

$$\overline{E}_{\ell}=\frac{E_{\ell}}{A}$$

$$\boxed{\overline{E}_{\ell}\simeq8{,}53\ \mathrm{MeV}\ \text{par nucléon}}$$

### Q2.1.5

> [!INDICATION]
> Repérer le matériau placé entre le dépôt et les intervenants. Examiner la nature et l’énergie des particules bêta données en annexe 4.

#### Solution

Le rayonnement bêta moins est constitué d’électrons. Pour la branche dominante du cobalt 60, l’énergie maximale indiquée est environ $317\ \mathrm{keV}$. Ces électrons cèdent leur énergie sur une faible distance dans le métal de la canalisation. **Dans le modèle du sujet, la contribution bêta directe est négligée à l’extérieur de la tuyauterie.** Les photons gamma, plus pénétrants, sont retenus pour modéliser l’exposition dans la zone de passage.

### Q2.1.6

> [!INDICATION]
> Utiliser la distance de référence de la mise en situation du point chaud et les deux raies gamma principales de l’annexe 4.

> [!INDICATION]
> Dans l’estimation du débit de dose d’une source ponctuelle, chaque raie contribue en proportion de son énergie et du nombre de photons émis par désintégration.

#### Solution

La question donne l’activité et la page 4 fournit une référence de débit de dose à 1 m. On fait donc le calcul à cette distance, avant l’ajout de l’écran de plomb. Pour des photons gamma de l’ordre du MeV, on utilise l’estimation usuelle en air pour une source ponctuelle.

$$\dot H_{\gamma}(d)\simeq 0{,}13\,\frac{A}{d^2}\sum_i f_i E_i$$

Cette écriture emploie la valeur de $A$ en MBq, celle de $d$ en m et celles de $E_i$ en MeV. Le débit de dose est alors exprimé en $\mathrm{\mu Sv\,h^{-1}}$. Le coefficient $0{,}13$ est une approximation de la conversion du flux énergétique de photons en débit de dose, pour cette gamme d’énergies.

Les deux raies principales ont des fractions d’émission de $0{,}9985$ et $0{,}999826$. Il s’agit de rendements par désintégration et les deux raies peuvent être émises au cours de la même désintégration. On additionne leurs contributions.

$$\sum_i f_iE_i\simeq(0{,}9985\times1{,}17323+0{,}999826\times1{,}33249)\ \mathrm{MeV}$$

$$\dot H_\gamma(1\ \mathrm m)\simeq0{,}13\times300\times2{,}504\ \mathrm{\mu Sv\,h^{-1}}$$

$$\boxed{\dot H_\gamma(1\ \mathrm m)\simeq98\ \mathrm{\mu Sv\,h^{-1}}}$$

On retrouve l’ordre de grandeur de $0{,}098\ \mathrm{mSv\,h^{-1}}$ indiqué à cette distance.

### 2.2 Traitement du point chaud

### Q2.2.1

> [!INDICATION]
> Repérer la raie gamma que l’énoncé demande de retenir, puis encadrer son énergie avec deux lignes du tableau de l’annexe 5.

> [!INDICATION]
> Évaluer la position relative de cette énergie entre les deux lignes. Reporter cette même fraction sur l’écart entre les coefficients du plomb.

#### Solution

La raie principale la plus énergétique est à $1\,332{,}49\ \mathrm{keV}$, soit $1{,}33249\ \mathrm{MeV}$. Dans la colonne « Plomb », on encadre cette énergie entre $1{,}3$ et $1{,}4\ \mathrm{MeV}$. Les coefficients correspondants valent $0{,}602$ et $0{,}575\ \mathrm{cm^{-1}}$. En supposant la variation affine entre ces deux points,

$$\mu\simeq\left[0{,}602+\frac{1{,}33249-1{,}3}{1{,}4-1{,}3}(0{,}575-0{,}602)\right]\mathrm{cm^{-1}}$$

$$\boxed{\mu\simeq0{,}593\ \mathrm{cm^{-1}}}$$

Le coefficient interpolé se situe bien entre ceux des deux lignes du tableau. La masse volumique du plomb utilisée pour établir cette colonne est déjà celle de l’écran de l’énoncé.

### Q2.2.2

> [!INDICATION]
> Écrire la transmission exponentielle du plomb. Introduire le facteur d’accumulation sur le débit de dose transmis.

> [!INDICATION]
> Comparer les coefficients du plomb aux énergies des deux raies principales pour interpréter le caractère conservatif du calcul.

#### Solution

On exprime l’épaisseur en centimètres pour que le produit $\mu x$ soit sans dimension. L’écran a donc une épaisseur $x=3{,}2\ \mathrm{cm}$. La transmission directe vaut $\mathrm e^{-\mu x}$. Le facteur d’accumulation $B=1{,}72$ augmente le débit transmis pour tenir compte des photons diffusés.

$$T=B\,\mathrm e^{-\mu x}$$

$$T\simeq0{,}258$$

La fraction transmise est d’environ 26 %. La fraction supprimée du débit de dose vaut $1-T$.

$$F=\frac{1}{T}$$

**L’écran divise le débit de dose par environ 3,88, soit une réduction d’environ 74 % dans le cas pénalisant.** Dans la plage des énergies du sujet, le tableau du plomb montre que $\mu$ augmente quand l’énergie baisse. La contribution de la raie à $1{,}173\ \mathrm{MeV}$ est donc davantage atténuée. Tenir compte de cette contribution augmente l’atténuation globale dans le modèle retenu.

> [!PIEGE]
> Pour calculer le débit derrière l’écran, multiplier le débit incident par la fraction transmise ou le diviser par le facteur d’atténuation.

### Q2.2.3

> [!INDICATION]
> Partir de la mesure à distance connue. Calculer d’abord l’effet géométrique de l’éloignement, puis celui de l’écran.

#### Solution

Hors écran et en assimilant le dépôt à une source ponctuelle, le même rayonnement se répartit sur une surface proportionnelle au carré de la distance. La mesure à 1 m correspond à $98\ \mathrm{\mu Sv\,h^{-1}}$.

$$\dot H_0(1{,}2\ \mathrm m)=\dot H_0(1\ \mathrm m)\left(\frac{1\ \mathrm m}{1{,}2\ \mathrm m}\right)^2$$

$$\dot H_0(1{,}2\ \mathrm m)\simeq68\ \mathrm{\mu Sv\,h^{-1}}$$

On utilise ensuite la transmission obtenue en retenant la raie principale la plus pénétrante.

$$\dot H_{\max}(1{,}2\ \mathrm m)=T\,\dot H_0(1{,}2\ \mathrm m)$$

$$\boxed{\dot H_{\max}(1{,}2\ \mathrm m)\simeq17{,}5\ \mathrm{\mu Sv\,h^{-1}}}$$

## Partie 3 — Préparation de la mise en service du transformateur et de ses récepteurs

La valeur efficace de tension dépend des deux conducteurs entre lesquels on la mesure. Pour choisir le couplage du moteur, il faut ensuite déterminer la tension réellement appliquée à un enroulement.

### 3.1 Installation du transformateur triphasé

### Q3.1.1

> [!INDICATION]
> Comparer les deux lectures aux deux valeurs nominales du secondaire en étoile.

#### Solution

Sur ce réseau, la tension simple est la valeur efficace de la tension entre une phase et le neutre. Elle est voisine de 230 V. La tension composée est la valeur efficace entre deux phases. Elle est voisine de 400 V.

| Position du voltmètre | Lecture | Grandeur recherchée |
|---|---:|---|
| $V_1$ | 236 V | **Tension simple**, notée $V$. |
| $V_2$ | 409 V | **Tension composée**, notée $U$. |

### Q3.1.2

> [!INDICATION]
> Représenter les tensions simples par deux vecteurs de même norme décalés de $120^\circ$. Examiner la norme de leur différence.

#### Solution

Les tensions simples ont même valeur efficace $V$ et sont déphasées de $120^\circ$ en triphasé équilibré. La tension composée est leur différence vectorielle. Au carré, sa norme donne

$$U^2=V^2+V^2-2V^2\cos(120^\circ)$$

Avec $\cos(120^\circ)=-1/2$, le membre de droite vaut $3V^2$.

$$\boxed{U=\sqrt{3}\,V}$$

Pour 236 V, ce calcul donne environ 409 V, conformément aux mesures.

### Q3.1.3

> [!INDICATION]
> Suivre les deux fils de la position de mesure qui donne la tension composée sur le schéma de la page 6. Utiliser ensuite leur point commun avec la première mesure.

#### Solution

La position $V_2$ met le voltmètre entre A et C. La tension composée indique donc qu’A et C sont des phases. La position $V_1$ mesure entre A et D. La lecture de tension simple et l’identification de A comme phase donnent **D comme neutre**. B est la troisième phase.

Seuls les points de jonction matérialisés par un point noir correspondent à un raccordement sur ce schéma. Les traits qui croisent d’autres conducteurs servent à rejoindre les bornes du voltmètre.

### 3.2 Préparation des déprimogènes

### Q3.2.1

> [!INDICATION]
> Déterminer la tension nominale d’un enroulement à partir de la plaque. Comparer la tension qu’il reçoit en étoile et en triangle sur le réseau donné.

#### Solution

La plaque 230/400 V indique deux tensions composées de raccordement. La plus petite est celle du réseau sur lequel chaque enroulement reçoit directement sa tension nominale de 230 V en triangle. Sur un réseau de tension composée 400 V, le couplage étoile applique à l’enroulement la tension simple.

$$U_{\mathrm{enr}}=\frac{U}{\sqrt{3}}$$

$$U_{\mathrm{enr}}\simeq231\ \mathrm V$$

**Le couplage étoile est adapté au réseau 230/400 V.**

### Q3.2.2

> [!INDICATION]
> Sur le bornier de l’annexe 1, identifier les débuts et les fins d’enroulement. Représenter ce que les trois enroulements partagent dans un couplage étoile.

#### Solution

Chaque enroulement relie deux bornes de même lettre, par exemple U1 avec U2. Le bornier est représenté dans l’ordre des bornes de l’annexe 1.

```text
W2      U2      V2
 o=======o=======o   Barrettes du point étoile

 o       o       o
U1      V1      W1
 |       |       |
L1      L2      L3
```

**Le montage relie les trois phases aux bornes U1, V1 et W1 et réunit W2, U2 et V2 au point étoile.** Le point étoile est interne au couplage.

## Partie 4 — Préparation de la découpe d’une branche de la boucle primaire

À débit constant, la dose due à une exposition est le produit du débit par la durée. Pour une même personne, on additionne les doses reçues pendant les différentes phases. On utilise ici les débits fournis comme des estimations des débits de dose efficace pour une exposition du corps entier.

### Q4.1

> [!INDICATION]
> Distinguer les deux durées d’exposition sur les huit heures de présence. Calculer une contribution de dose pour chaque lieu.

#### Solution

Les quatre personnes sont exposées selon le même profil. On calcule d’abord les durées d’exposition près du circuit primaire puis dans l’ambiance radiologique pour une personne.

$$t_p=0{,}60\times8\ \mathrm h$$

$$t_a=0{,}40\times8\ \mathrm h$$

Les durées obtenues sont 4,8 h et 3,2 h. On affecte chacune au débit correspondant.

$$E_1=\dot H_p t_p+\dot H_a t_a$$

$$E_1=(11\times4{,}8+2\times3{,}2)\ \mathrm{\mu Sv}$$

$$\boxed{E_1=59{,}2\ \mathrm{\mu Sv}\ \text{par personne}}$$

> [!PIEGE]
> Le nombre de personnes intervient dans une dose collective. Pour une dose individuelle, on utilise uniquement le profil d’exposition de la personne.

### Q4.2

> [!INDICATION]
> Appliquer le coefficient d’exposition à la dose qui serait reçue au débit donné sur toute la durée de montage du sas.

#### Solution

La durée de montage vaut quatre heures. Le coefficient $k=0{,}7$ pondère l’exposition attribuée à cette durée.

$$E_2=k\,\dot H\,t$$

$$E_2=0{,}7\times5\times4\ \mathrm{\mu Sv}$$

$$\boxed{E_2=14\ \mathrm{\mu Sv}\ \text{par personne}}$$

## Partie 5 — Découpe d’une branche de la boucle primaire

Le poste de commande est hors du sas. Le premier calcul porte sur le niveau sonore à cette distance. Le deuxième relie le débit d’air aux pertes de charge de la gaine, du filtre et du ventilateur.

### 5.1 Contexte bruyant

Le décibel traduit un rapport d’intensités sur une échelle logarithmique. Quand l’intensité est multipliée par un facteur, le niveau varie de dix fois le logarithme décimal de ce facteur.

### Q5.1.1

> [!INDICATION]
> Nommer l’instrument qui affiche le niveau sonore en décibels.

#### Solution

On utilise un **sonomètre**. Son microphone capte les variations de pression acoustique, dont l’instrument déduit le niveau sonore.

### Q5.1.2

> [!INDICATION]
> Isoler le logarithme dans la relation fournie. Appliquer sa fonction réciproque.

#### Solution

En divisant la relation donnée par 10, on obtient le logarithme décimal du rapport sans dimension $I/I_0$. L’élévation de 10 à cette puissance donne

$$\frac{I}{I_0}=10^{L/10}$$

$$\frac{I}{I_0}=10^{9{,}8}$$

$$\boxed{\frac{I}{I_0}\simeq6{,}31\times10^9}$$

### Q5.1.3

> [!INDICATION]
> Appliquer la loi en inverse du carré à l’intensité. Garder la même intensité acoustique de référence aux deux distances.

#### Solution

Le poste est quatre fois plus éloigné de la machine que le point de référence. L’intensité y est donc divisée par $4^2$. Le rapport à $I_0$ évolue dans la même proportion.

$$\frac{I'}{I_0}=\frac{I}{I_0}\left(\frac{D}{D'}\right)^2$$

$$\boxed{\frac{I'}{I_0}\simeq3{,}94\times10^8}$$

### Q5.1.4

> [!INDICATION]
> Revenir à la définition du niveau sonore. On peut aussi travailler directement avec la différence de niveaux en transformant le produit de la Q5.1.3 en somme de logarithmes.

#### Solution

La définition du niveau sonore à la position de l’opérateur donne

$$L'=10\log_{10}\left(\frac{I'}{I_0}\right)$$

En substituant l’expression de Q5.1.3, on obtient une relation directe en fonction des distances.

$$L'=L-20\log_{10}\left(\frac{D'}{D}\right)$$

Le passage de 1 m à 4 m diminue le niveau d’environ $12{,}0\ \mathrm{dB}$.

$$\boxed{L'\simeq86\ \mathrm{dB}}$$

> [!METHODE]
> Pour une propagation en inverse du carré, un doublement de distance enlève environ 6 dB au niveau. Ici la distance double deux fois.

### Q5.1.5

> [!INDICATION]
> Relever sur le diagramme de l’annexe 6 les bornes du domaine « satisfaisant ». Traduire ces bornes en plage d’affaiblissements possibles au poste de commande.

#### Solution

Le diagramme donne une plage satisfaisante de 75 à 80 dB à l’oreille. Avec environ 86 dB au poste de commande, il faut donc un affaiblissement compris entre environ 6 et 11 dB. Dans un modèle simplifié, on retranche l’affaiblissement $a$ du niveau extérieur.

$$L_{\mathrm{oreille}}=L'-a$$

| Protection de l’annexe 6 | Affaiblissement | Niveau estimé à l’oreille | Classement de l’annexe |
|---|---:|---:|---|
| Coquilles | 15 dB | 71 dB | Acceptable |
| Bouchons avec arceau | 22 dB | 64 dB | Protection excessive |
| Bouchons standard | 25 dB | 61 dB | Protection excessive |
| Bouchons moulés individualisés | 10 dB | **76 dB** | **Satisfaisant** |

**Les bouchons moulés individualisés de 10 dB satisfont le critère demandé.** Sans protection, les 86 dB tombent dans la zone « insuffisante », au-delà de 85 dB, juste sous la valeur limite d’exposition de 87 dB ; la protection ramène le niveau dans la zone « satisfaisante ».

### 5.2 Confinement dynamique par déprimogène

Le filtre THE retient les particules transportées par l’air extrait du sas. Pour un débit volumique donné, la relation de Bernoulli fournie compare les sections B et E en tenant compte de la puissance apportée à l’air et des pertes de charge. Chaque terme écrit en pression s’exprime en pascals.

### Q5.2.1

> [!INDICATION]
> Exprimer l’aire de la section à partir du diamètre intérieur. Convertir le débit avant d’utiliser la relation entre débit, vitesse et aire.

#### Solution

On convertit le débit en $\mathrm{m^3\,s^{-1}}$ en divisant par 3 600. La section $S$ est circulaire.

$$Q_V\simeq0{,}4167\ \mathrm{m^3\,s^{-1}}$$

$$S=\frac{\pi D^2}{4}$$

$$S\simeq0{,}01496\ \mathrm{m^2}$$

La vitesse moyenne est le débit rapporté à la section.

$$v=\frac{Q_V}{S}$$

$$\boxed{v\simeq27{,}9\ \mathrm{m\,s^{-1}}}$$

En multipliant par 3,6, on obtient environ $100\ \mathrm{km\,h^{-1}}$, en dessous du seuil de $350\ \mathrm{km\,h^{-1}}$. **Le modèle incompressible est applicable selon le critère fourni.** Il permet d’utiliser la relation de Bernoulli donnée pour le circuit.

### Q5.2.2

> [!INDICATION]
> Écrire le débit volumique à chacune des deux extrémités avec la vitesse moyenne et la section.

#### Solution

En régime permanent incompressible, la même quantité d’air passe par chacune des deux sections pendant une seconde. Les diamètres en B et E sont égaux, donc $v_E=v_B$. La différence des termes cinétiques est nulle.

$$\boxed{\frac12\rho(v_E^2-v_B^2)=0\ \mathrm{Pa}}$$

### Q5.2.3

> [!INDICATION]
> Traduire l’horizontalité de la gaine sur les cotes des points B et E.

#### Solution

La gaine est horizontale. Ses points extrêmes sont à même altitude, $z_E=z_B$. La différence de pression liée à la pesanteur s’annule.

$$\boxed{\rho g(z_E-z_B)=0\ \mathrm{Pa}}$$

### Q5.2.4

> [!INDICATION]
> Lire les conditions de pression à l’entrée et au rejet sur le schéma du modèle.

#### Solution

Sur le schéma de la page 9, l’entrée B et le rejet E sont tous deux repérés à la pression atmosphérique. Cette condition porte sur les extrémités du bilan simplifié.

$$\boxed{p_E-p_B=0\ \mathrm{Pa}}$$

Les pertes de charge intermédiaires figurent toujours dans le bilan de Bernoulli. La puissance du ventilateur assure leur compensation.

### Q5.2.5

> [!INDICATION]
> Repérer les échelles du débit, du diamètre et des pertes linéiques dans l’annexe 7. Tracer un alignement à la règle.

#### Solution

Sur le nomogramme, on repère $1\,500\ \mathrm{m^3\,h^{-1}}$ sur l’échelle des débits à gauche. Sur l’échelle des diamètres, on place 138 mm entre les graduations voisines. On relie les deux points et on prolonge la droite jusqu’à l’échelle de $J$ en $\mathrm{Pa\,m^{-1}}$.

$$J\simeq65\ \mathrm{Pa\,m^{-1}}$$

Cette lecture graphique est cohérente avec l’ordre de grandeur de 650 Pa annoncé pour l’ensemble de la gaine. Pour une longueur de 10 m de diamètre constant,

$$\Delta p_{\mathrm{gaine}}=JL$$

$$\boxed{\Delta p_{\mathrm{gaine}}\simeq650\ \mathrm{Pa}}$$

### Q5.2.6

> [!INDICATION]
> Convertir l’écart de niveau du tube en U. Dans la formule hydrostatique fournie, choisir la masse volumique du liquide du manomètre.

> [!INDICATION]
> Sur l’annexe 8, placer le point avec le débit nominal de cette partie en abscisse et la perte de charge calculée en ordonnée.

#### Solution

Le tube en U fournit une différence de pression par la différence des niveaux d’eau. L’annexe 1 indique $\Delta h=136\ \mathrm{mm}$, soit $0{,}136\ \mathrm m$.

$$\Delta p_{\mathrm{filtre}}=\rho_Lg\,\Delta h$$

$$\Delta p_{\mathrm{filtre}}=1\,000\times9{,}81\times0{,}136\ \mathrm{Pa}$$

$$\boxed{\Delta p_{\mathrm{filtre}}\simeq1\,334\ \mathrm{Pa}}$$

À $1\,500\ \mathrm{m^3\,h^{-1}}$, le graphique de l’annexe 8 donne environ 130 Pa pour un filtre neuf, 490 Pa pour un filtre partiellement colmaté et 940 Pa pour la courbe « filtre colmaté ». Le point de mesure se situe au-dessus de cette dernière courbe. **La perte de charge révèle un filtre anormalement colmaté.**

### Q5.2.7

> [!INDICATION]
> Additionner les pertes internes à l’appareil. Pour calculer la puissance, reprendre la relation de Bernoulli complète entre B et E après les simplifications des questions précédentes.

#### Solution

À l’intérieur du déprimogène, on additionne la perte du filtre et les 350 Pa attribués au ventilateur.

$$\Delta p_{\mathrm{dep}}=\Delta p_{\mathrm{filtre}}+\Delta p_{\mathrm{vent}}$$

$$\boxed{\Delta p_{\mathrm{dep}}\simeq1\,684\ \mathrm{Pa}}$$

La gaine se trouve sur le trajet de B à E. Elle participe donc au bilan utilisé pour la puissance.

$$\Delta p_{BE}=\Delta p_{\mathrm{gaine}}+\Delta p_{\mathrm{dep}}$$

$$\boxed{\Delta p_{BE}\simeq2\,334\ \mathrm{Pa}}$$

Les termes cinétique, gravitaire et de pression statique s’annulent entre B et E. La relation fournie se réduit à un produit du débit volumique en unités SI et de la perte de charge totale.

$$P_{\mathrm{vent}}=Q_V\Delta p_{BE}$$

$$\boxed{P_{\mathrm{vent}}\simeq0{,}973\ \mathrm{kW}}$$

> [!METHODE]
> Un pascal vaut un joule par mètre cube. Le produit d’une pression en pascals et d’un débit en mètres cubes par seconde donne donc une puissance en watts.

## Partie 6 — Analyse des conséquences du colmatage du filtre THE

Une activité volumique renseigne sur les becquerels présents dans un mètre cube d’air. Pour l’interpréter du point de vue de l’inhalation, on utilise un repère qui dépend de la dose par unité d’incorporation des radioéléments. La dernière question étudie la diminution de cette activité volumique à débit d’extraction constant.

### Q6.1

> [!INDICATION]
> Relier l’activité inhalée à la concentration et au volume respiré en une heure. En déduire la dose engagée avec la DPUI.

#### Solution

Le repère en concentration atmosphérique (RCA) d’un radioélément est la concentration qui entraîne une dose efficace engagée de $25\ \mathrm{\mu Sv}$ pour une heure d’inhalation sans protection au débit respiratoire de référence $1{,}2\ \mathrm{m^3\,h^{-1}}$. Le volume inhalé de référence est donc $V_{\mathrm{inh}}=1{,}2\ \mathrm{m^3}$.

Pour une concentration $C_i$, l’activité incorporée vaut $C_i V_{\mathrm{inh}}$. La dose efficace engagée résulte du produit de cette activité et de la dose par unité d’incorporation.

$$E_i=C_i V_{\mathrm{inh}}\mathrm{DPUI}_i$$

On impose à cette dose la valeur de référence de $25\times10^{-6}\ \mathrm{Sv}$.

$$\mathrm{RCA}_i=\frac{25\times10^{-6}\ \mathrm{Sv}}{V_{\mathrm{inh}}\mathrm{DPUI}_i}$$

| Radioélément | DPUI en $\mathrm{Sv\,Bq^{-1}}$ | 1 RCA en $\mathrm{Bq\,m^{-3}}$ | **1 RCA en $\mathrm{kBq\,m^{-3}}$** |
|---|---:|---:|---:|
| Cobalt 60 | $2{,}9\times10^{-8}$ | 718 | **0,718** |
| Iode 131 | $7{,}1\times10^{-9}$ | 2 934 | **2,93** |
| Césium 137 | $6{,}7\times10^{-9}$ | 3 109 | **3,11** |

À volume respiré et dose de référence identiques, la DPUI la plus forte correspond à la concentration de référence la plus basse.

### Q6.2

> [!INDICATION]
> Utiliser la relation donnée avec les trois RCA exprimés dans la même unité. Inverser la somme pondérée à la dernière étape.

#### Solution

Les poids de l’énoncé sont $0{,}180$, $0{,}168$ et $0{,}652$. On les applique aux inverses des RCA du cobalt 60, de l’iode 131 et du césium 137, dans cet ordre.

$$\frac{1}{\mathrm{RCA}_{\text{mél}}}=\sum_i\frac{p_i}{\mathrm{RCA}_i}$$

$$\frac{1}{\mathrm{RCA}_{\text{mél}}}\simeq\left(\frac{0{,}180}{0{,}718}+\frac{0{,}168}{2{,}93}+\frac{0{,}652}{3{,}11}\right)\mathrm{m^3\,kBq^{-1}}$$

La somme vaut environ $0{,}518\ \mathrm{m^3\,kBq^{-1}}$.

$$\boxed{\mathrm{RCA}_{\text{mél}}\simeq1{,}93\ \mathrm{kBq\,m^{-3}}}$$

> [!PIEGE]
> La formule de l’énoncé pondère les inverses des repères. Le résultat de cette pondération a pour dimension l’inverse d’une activité volumique.

### Q6.3

> [!INDICATION]
> Chercher par quel facteur la concentration mesurée dépasse la concentration de référence du mélange.

#### Solution

La balise indique $A_{V,\mathrm{total}}=61\ \mathrm{kBq\,m^{-3}}$ en fin de découpe. On exprime cette valeur en multiples du repère obtenu à la question précédente.

$$n_{\mathrm{RCA}}=\frac{A_{V,\mathrm{total}}}{\mathrm{RCA}_{\text{mél}}}$$

Le rapport de 61 à 1,93 donne **environ 31,6 RCA**. Les unités de concentration s’annulent.

### Q6.4

> [!INDICATION]
> Pendant un petit intervalle de temps, exprimer l’activité extraite en fonction du débit et de la concentration dans le sas.

> [!INDICATION]
> Relier la variation de l’activité totale au volume du sas. Résoudre l’équation pour une concentration qui diminue à une vitesse proportionnelle à sa valeur instantanée.

#### Solution

Après la découpe, on suppose les émissions arrêtées et la décroissance radioactive négligeable pendant la demi-heure. L’air est supposé bien mélangé dans les $60\ \mathrm{m^3}$ du sas et l’arrivée d’air non contaminé compense le débit extrait. L’air extrait a la concentration instantanée $C(t)$ du sas. Le débit à utiliser est celui de la partie 6, $850\ \mathrm{m^3\,h^{-1}}$.

L’activité totale est $V_{\mathrm{SAS}}C(t)$. Le terme de sortie, $Q_VC(t)$, représente des becquerels extraits par heure lorsque le débit est exprimé en $\mathrm{m^3\,h^{-1}}$.

$$V_{\mathrm{SAS}}\frac{\mathrm dC}{\mathrm dt}=-Q_V C$$

On peut intégrer en séparant les variables ou reconnaître une décroissance exponentielle de constante de temps $V_{\mathrm{SAS}}/Q_V$, soit environ 4,24 minutes.

$$C(t)=C(0)\exp\!\left(-\frac{Q_Vt}{V_{\mathrm{SAS}}}\right)$$

Pour une demi-heure, le volume extrait est de $425\ \mathrm{m^3}$. Le rapport de ce volume au volume du sas vaut environ 7,08 et constitue l’exposant en valeur absolue.

$$C(0{,}50\ \mathrm h)\simeq61\,000\,\mathrm e^{-7{,}083}\ \mathrm{Bq\,m^{-3}}$$

$$\boxed{C(0{,}50\ \mathrm h)\simeq51\ \mathrm{Bq\,m^{-3}}}$$

Le rapport de cette concentration au repère de $1\,930\ \mathrm{Bq\,m^{-3}}$ donne **environ 0,0265 RCA**. Sous les hypothèses du modèle, la contamination volumique est redescendue sous 1 RCA. La mesure par la balise permet de vérifier la concentration effectivement présente avant de rentrer.

> [!PIEGE]
> Un volume de sas extrait correspond à un temps caractéristique de dilution. Pendant cet échange, l’air entrant se mélange à l’air initial et la concentration décroît progressivement.

## Partie 7 — Traitement de la contamination surfacique

Le frottis recueille une part de la contamination labile, c’est-à-dire celle qui peut se transférer de la surface vers le support de prélèvement. L’interprétation du signal repose sur le bruit de fond mesuré pour chaque essai.

### Q7.1

> [!INDICATION]
> Calculer les trois comptages nets en retirant le bruit de fond du comptage brut de chaque frottis.

> [!INDICATION]
> Vérifier la formule imprimée à la page 11. Comparer chaque comptage net à son seuil de décision, puis utiliser la limite de détection pour formuler la conclusion d’un résultat négatif.

#### Solution

On calcule séparément le comptage net et les deux seuils. Le radical du seuil de décision est visible sur le PDF, page 11.

$$n_{\mathrm{net}}=n_{\mathrm{brut}}-n_{\mathrm{BdF}}$$

$$\mathrm{SD}=2\sqrt{n_{\mathrm{BdF}}}$$

$$\mathrm{LD}=2\,\mathrm{SD}$$

| Frottis | Bruit de fond en $\mathrm{c\,s^{-1}}$ | Brut en $\mathrm{c\,s^{-1}}$ | Net en $\mathrm{c\,s^{-1}}$ | SD en $\mathrm{c\,s^{-1}}$ | LD en $\mathrm{c\,s^{-1}}$ |
|---|---:|---:|---:|---:|---:|
| 1 | 15 | 653 | 638 | 7,75 | 15,49 |
| 2 | 17 | 29 | 12 | 8,25 | 16,49 |
| 3 | 12 | 18 | 6 | 6,93 | 13,86 |

- **Frottis 1.** Le comptage net de 638 dépasse largement le SD de 7,75. Une contamination labile est détectée.
- **Frottis 2.** Le comptage net de 12 dépasse le SD de 8,25. Une contamination labile est détectée. Le résultat se situe entre le SD et la LD, et la décision repose sur le franchissement du SD.
- **Frottis 3.** Le comptage net de 6 est inférieur au SD de 6,93. Aucune contamination labile n’est mise en évidence. Selon la convention du sujet, si une contamination est présente, le signal associé est considéré inférieur à la LD d’environ $13{,}9\ \mathrm{c\,s^{-1}}$.

**Les zones 1 et 2 sont à reprendre et à contrôler après traitement.** Pour la troisième zone, la conclusion est limitée à la sensibilité de la mesure de contamination labile. Les données permettent une décision sur les comptages. Une activité par unité de surface demanderait notamment la surface frottée et les rendements de prélèvement et de détection.

> [!METHODE]
> Le seuil de décision sert à décider si un signal observé est détecté. La limite de détection caractérise la sensibilité de la méthode et encadre l’interprétation d’un résultat sous le seuil de décision.

## Bilan

- En triphasé, lire la tension composée et le courant de ligne du même couplage. Additionner les puissances active et réactive séparément avant de dimensionner l’alimentation.
- En radioprotection externe, repérer ce qui modifie le débit de dose dans une situation donnée, puis distinguer cet effet du temps d’exposition qui détermine la dose reçue. Les Q2.2.3 et Q4.1 illustrent ces deux étapes.
- En acoustique, distinguer la loi sur l’intensité et sa traduction logarithmique en décibels. En ventilation, choisir les extrémités du bilan de Bernoulli et y rattacher la totalité des pertes traversées.
- Pour les mesures de contamination, identifier la grandeur qui sert de référence. Le RCA dépend du mélange inhalé. Le seuil de décision du frottis dépend du bruit de fond. Ils répondent à des questions distinctes sur l’air et sur les surfaces.
