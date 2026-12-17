# Centrale-Supélec PC — Physique 2 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment une transition qu’un atome excité isolé met en moyenne des millions d’années à effectuer peut-elle servir à peser le gaz d’une galaxie ? Le sujet **De l’atome d’hydrogène aux galaxies** construit la réponse en trois étapes : calculer l’énergie d’un photon, compter les photons reçus, puis utiliser leur fréquence comme mesure de vitesse.

- **Q1 à Q19 : l’atome.** Le potentiel effectif donne les orbites permises en mécanique classique. Bohr en sélectionne certaines, mais il faut une interaction magnétique pour rendre compte de la raie. L’expression quantique de l’énergie de contact est fournie : il n’y a pas à résoudre une équation d’onde relativiste.
- **Q20 à Q39 : le nuage.** Les coefficients d’Einstein décrivent trois échanges élémentaires. Un bilan de photons devient une équation de propagation, puis une relation entre le flux reçu et le nombre d’atomes. La difficulté principale est de conserver la signification des grandeurs : par unité de volume, de fréquence, d’angle solide, ou intégrées.
- **Q40 à Q45 : la galaxie.** Le centre, la largeur et l’aire d’un même spectre n’apportent pas la même information. Une carte du disque permet de compléter les mesures spectrales par une mesure d’inclinaison et de rayon.

**Gestion des 4 heures, calculatrices autorisées.** Une répartition possible est de consacrer 1 h 25 à l’atome, 1 h 35 au bilan et au transfert, 45 min à la galaxie et 15 min aux contrôles. Les questions de force centrale, la durée de vie, le vecteur de Poynting et l’effet Doppler sont abordables indépendamment des calculs les plus longs. En cas de blocage à Q32, on peut repartir de l’équation fournie pour Q33.

**Lecture des documents.** Le texte transmis ne contient pas la courbe de la figure 2 ni les contours de la figure 3. Le guide détaille les mesures à faire sur un exemplaire lisible et donne les conversions numériques utilisables sans ces tracés.

## Partie I — La raie HI à 21 cm

Un premier contrôle consiste à demander, à chaque changement de modèle : **qu’est-ce qui est quantifié ?** Le moment cinétique orbital de Bohr, la projection d’un spin et l’énergie d’un photon jouent des rôles différents.

**I.A – Étude classique de l’atome d’hydrogène**

### Q1
> [!INDICATION]
> Orienter le vecteur radial avant de tenir compte du signe des deux charges.

#### Solution
Le proton est à l’origine $O$. On note $\vec u_r$ le vecteur unitaire dirigé de $O$ vers l’électron, et $e>0$ la charge élémentaire. Dans la loi de Coulomb, le produit des charges de la source et de la particule qui subit la force est $(+e)(-e)$. Ainsi

$$\boxed{\vec F=-\frac{e^2}{4\pi\varepsilon_0r^2}\vec u_r}.$$

La force pointe bien vers le proton. On abrégera $e^2/(4\pi\varepsilon_0)$ en $C$, constante positive.

### Q2
> [!INDICATION]
> Pour une force qui ne dépend que de la distance, relier sa composante radiale à la dérivée de l’énergie potentielle.

#### Solution
Un déplacement radial $\mathrm dr$ donne un travail $F_r\,\mathrm dr=-\mathrm dE_P$. La fonction à intégrer est donc $+C/r^2$. Sa primitive est $-C/r$ à une constante près. La référence à l’infini fixe cette constante à zéro :

$$\boxed{E_P(r)=-\frac{C}{r}}.$$

Le signe a un sens physique : séparer les deux charges depuis la distance $r$ jusqu’à l’infini, sans changer leur énergie cinétique, demande un apport d’énergie $C/r$.

### Q3
> [!INDICATION]
> Quel est le moment de la force de Coulomb par rapport à son centre ? Chercher ensuite un vecteur fixe auquel la position est toujours orthogonale.

#### Solution
Le bras de levier $\vec r$ et la force sont colinéaires. Dans le référentiel supposé galiléen,

$$\frac{\mathrm d\vec L}{\mathrm dt}=\vec r\times\vec F=\vec 0.$$

Or $\vec L$ est le produit vectoriel de $\vec r$ par $m_e\vec v$. S’il est non nul, $\vec r$ est toujours dans le plan passant par $O$ et perpendiculaire au **même** vecteur $\vec L$. C’est la conservation de sa direction qui rend le plan fixe. S’il est nul, la vitesse n’a pas de composante transverse pour $r>0$ : l’électron reste sur une droite radiale. **Dans les deux cas, la trajectoire est plane.**

### Q4
> [!INDICATION]
> Séparer dans l’énergie cinétique la variation de distance au proton et la rotation autour du proton.

> [!INDICATION]
> Éliminer la vitesse angulaire en utilisant la quantité conservée de Q3.

#### Solution
Dans le plan du mouvement, la vitesse a pour composantes $\dot r$ et $r\dot\theta$. Le carré du moment cinétique est $L^2=m_e^2r^4\dot\theta^2$. La partie angulaire de l’énergie cinétique devient ainsi une fonction de $r$ à $L$ fixé :

$$\frac12m_e r^2\dot\theta^2=\frac{L^2}{2m_e r^2}.$$

On lui ajoute l’énergie potentielle de Q2, sans modifier le terme cinétique radial. L’énergie mécanique est donc

$$\boxed{E=\frac12m_e\dot r^2+E_{P,\mathrm{eff}}(r)}$$

avec

$$\boxed{E_{P,\mathrm{eff}}(r)=\frac{L^2}{2m_e r^2}-\frac{C}{r}}.$$

> [!METHODE]
> Le potentiel effectif sert à étudier un seul degré de liberté, $r$. Le terme en $L^2$ provient de l’énergie cinétique : ce n’est pas une deuxième interaction électrique.

### Q5
> [!INDICATION]
> Pour construire le graphe, examiner le terme dominant à chacune des deux limites, puis chercher un extremum à $L$ fixé.

> [!INDICATION]
> Tracer mentalement une horizontale d’ordonnée $E$. De quel côté de la courbe l’énergie cinétique radiale est-elle positive ou nulle ?

#### Solution
Supposons d’abord $L>0$, où $L$ désigne la norme. Le terme positif en $1/r^2$ domine près de zéro ; le terme négatif en $1/r$ domine à grande distance. La dérivée a le signe de $Cr-L^2/m_e$. Il y a donc un seul minimum, en $r_c=L^2/(m_eC)$. Notons $E_c=-C/(2r_c)$ sa valeur. Voici l’allure du graphe :

| Rayon | $0^+$ | $r_c/2$ | $r_c$ | $+\infty$ |
|---|---|---|---|---|
| Potentiel effectif | $+\infty$ | décroît jusqu’à $0$ | décroît jusqu’à $E_c$ | croît vers $0^-$ |

Comme $E-E_{P,\mathrm{eff}}$ est une énergie cinétique, l’électron n’occupe que les rayons où l’horizontale est **au-dessus** de la courbe, égalité comprise.

- Sous le minimum, il n’y a aucun mouvement possible. Au minimum, un seul rayon convient : l’orbite est circulaire et stable vis-à-vis d’une petite perturbation radiale.
- Entre $E_c$ et zéro, l’horizontale coupe deux fois la courbe. L’électron reste entre un rayon minimal et un rayon maximal : c’est un état lié, elliptique pour la force de Coulomb.
- À $E=0$, la trajectoire est parabolique ; l’infini est accessible avec une vitesse limite nulle. À $E>0$, elle est hyperbolique ; la vitesse à l’infini vaut $\sqrt{2E/m_e}$. Dans les deux cas, il subsiste une distance minimale d’approche.

Si $L$ augmente, $r_c$ augmente et $E_c$ remonte vers zéro. En revanche, pour **$L=0$**, il ne faut pas chercher un minimum par la même construction : la courbe est simplement $-C/r$, croissante de $-\infty$ à zéro. À énergie négative, un électron radial ne dépasse pas $C/|E|$. À énergie positive ou nulle, il n’a pas de borne supérieure de rayon. Aucune barrière intérieure ne s’oppose à la chute sur le proton.

### Q6
> [!INDICATION]
> Un rayon momentanément stationnaire n’est pas forcément un rayon circulaire. Quelle condition empêche la reprise du mouvement radial ?

#### Solution
Une orbite circulaire requiert $\dot r=0$ durablement et une vitesse angulaire non nulle. À $L\ne0$, l’équilibre radial correspond à $E'_{P,\mathrm{eff}}(r)=0$. La condition est $Cr=L^2/m_e$, d’où

$$\boxed{r_c=\frac{4\pi\varepsilon_0L^2}{m_ee^2}}.$$

À ce rayon, l’énergie cinétique angulaire vaut $C/(2r_c)$ et l’énergie potentielle vaut $-C/r_c$. Il faut donc **$E=E_c(L)$**, avec

$$\boxed{E_c=-\frac{C}{2r_c}=-\frac{m_e e^4}{2(4\pi\varepsilon_0)^2L^2}}.$$

Réciproquement, pour cette énergie et ce moment cinétique, aucun autre rayon n’est accessible. Au point de rebroussement d’une ellipse, $\dot r=0$ aussi, mais la pente du potentiel effectif n’y est pas nulle.

### Q7
> [!INDICATION]
> Examiner la direction de la vitesse lorsque son produit vectoriel avec la position est nul.

#### Solution
À distance non nulle, l’électron se déplace dans la direction du rayon, sans tourner. On peut par exemple le lancer vers le proton :

```text
proton O ●  ←──────────────  ● position initiale de l’électron
                 vitesse dirigée vers O
```

**La trajectoire est rectiligne et portée par une droite passant par $O$.** En cas de lancement vers l’extérieur à énergie négative, l’électron rebrousse chemin sur la même demi-droite. Le modèle de force ponctuelle ne décrit pas un passage régulier au travers de $O$.

**I.B – Le modèle de Bohr de l’atome d’hydrogène**

### Q8
> [!INDICATION]
> Partir du rayon circulaire classique, et non d’une hypothèse supplémentaire sur les distances autorisées.

#### Solution
Dans Q6, le seul paramètre orbital qui reste dans $r_c$ est $L$. Bohr impose $L=n\hbar$ avec $n$ entier strictement positif. Ainsi

$$r_n=\frac{4\pi\varepsilon_0\hbar^2}{m_e e^2}\,n^2.$$

Le facteur indépendant de $n$ est le rayon de la première orbite :

$$\boxed{a_0\simeq5{,}3\times10^{-11}\ \mathrm m}.$$

**Les rayons suivent $r_n=n^2a_0$** : par exemple, le deuxième rayon vaut quatre fois le premier, et non deux fois.

### Q9
> [!INDICATION]
> Utiliser la relation entre rayon et énergie sur un cercle. Où se situe le zéro des énergies ?

#### Solution
Sur le cercle, l’énergie cinétique est positive et égale à la moitié de la valeur absolue de l’énergie potentielle. Il reste $E_n=-C/(2r_n)$. La loi de Q8 fournit alors

$$E_n=-\frac{m_e e^4}{2(4\pi\varepsilon_0)^2\hbar^2}\frac{1}{n^2}.$$

L’état de plus basse énergie correspond au plus petit entier, $n=1$. Numériquement, $C/(2a_0)\simeq2{,}18\times10^{-18}\ \mathrm J$. Puisque $1\ \mathrm{eV}=1{,}60\times10^{-19}\ \mathrm J$,

$$\boxed{E_n\simeq-\frac{13{,}6}{n^2}\ \mathrm{eV}}.$$

L’énergie du fondamental est **négative** ; c’est l’énergie à fournir pour l’ioniser qui vaut $+13{,}6\ \mathrm{eV}$.

### Q10
> [!INDICATION]
> Relier la température à l’énergie cinétique moyenne de translation, puis comparer deux énergies exprimées dans la même unité.

#### Solution
L’état de l’électron libre au repos à l’infini a pour énergie zéro. Il faut donc fournir $E_{\mathrm{ion}}=0-E_1$ à l’atome fondamental. Pour un gaz monoatomique classique, l’énergie cinétique moyenne de translation par atome est $3kT/2$, les trois composantes de translation contribuant également. La comparaison donne

$$T=\frac{2|E_1|}{3k}\simeq1{,}05\times10^5\ \mathrm K.$$

Si l’on caractérise simplement l’agitation par l’échelle $kT$, la température associée est $|E_1|/k\simeq1{,}6\times10^5\ \mathrm K$. **L’ordre de grandeur significatif est $10^5\ \mathrm K$.** L’ionisation par collision est énergétiquement coûteuse pour un gaz froid. L’égalité des deux énergies n’est pas une température universelle à laquelle tous les atomes s’ioniseraient.

### Q11
> [!INDICATION]
> Comparer l’énergie d’un photon de la raie au plus petit saut d’énergie *depuis le fondamental* dans le modèle de Bohr.

#### Solution
La formule du photon donne

$$\frac{hc}{\lambda}\simeq9{,}5\times10^{-25}\ \mathrm J\simeq5{,}9\times10^{-6}\ \mathrm{eV}.$$

Depuis $n=1$, le premier saut orbital possible est vers $n=2$ ; il coûte $13{,}6(1-1/4)=10{,}2\ \mathrm{eV}$. Par ailleurs, il n’existe pas d’orbite de Bohr d’énergie inférieure à $E_1$ pour recevoir un électron qui émettrait depuis le fondamental. **Il manque donc une structure interne à ce niveau d’énergie.**

> [!PIEGE]
> Les niveaux de Bohr se resserrent à grand $n$, mais ce fait ne résout pas le problème posé : l’atome étudié est dans son fondamental électronique.

**I.C – La structure hyperfine de l’atome d’hydrogène**

### Q12
> [!INDICATION]
> Assimiler l’orbite parcourue en une période à une spire. Distinguer le sens de circulation de la charge et le sens conventionnel du courant.

#### Solution
Choisissons une normale $\vec n$ orientée par le mouvement de l’électron suivant la règle de la main droite, de sorte que $\vec L=m_e rv\vec n$. À chaque tour, c’est la charge **$-e$** qui franchit une section dans le sens choisi. La période étant $P=2\pi r/v$, le courant algébrique vaut $-e/P$.

Le moment magnétique est le produit du courant par l’aire orientée de la spire :

$$\vec M_o=-\frac{e}{P}\pi r^2\vec n=-\frac{erv}{2}\vec n.$$

On retrouve le même facteur $rv$ que dans $\vec L$. **Les deux moments sont proportionnels et de sens opposés.**

### Q13
> [!INDICATION]
> Former le rapport des coefficients des deux moments sur la normale orientée de Q12.

#### Solution
Le rapport entre $-erv/2$ et $m_e rv$ est indépendant du rayon comme de la vitesse :

$$\boxed{\gamma_o=-\frac{e}{2m_e}}.$$

C’est le **rapport gyromagnétique orbital**. Il est dimensionné, contrairement au facteur de Landé qui interviendra dans le moment magnétique de spin.

### Q14
> [!INDICATION]
> Sur l’orbite, quelle est l’orientation du vecteur proton-électron par rapport à l’axe du dipôle magnétique du proton ?

#### Solution
Le proton porte $\vec M_p$ normal au plan de l’orbite. Le vecteur unitaire qui va de la source du champ vers l’électron appartient à ce plan. Le produit scalaire du numérateur de la formule dipolaire est donc nul. Il reste le terme opposé au moment source :

$$\boxed{\vec B=-\frac{\mu_0}{4\pi a_0^3}\vec M_p}.$$

Le champ est le même tout le long du cercle. Il s’agit du champ dans le **plan équatorial** du dipôle ; le champ sur son axe n’aurait ni le même sens ni la même norme à distance égale.

### Q15
> [!INDICATION]
> Écrire l’énergie d’un dipôle dans le champ de Q14. Seule une projection du moment électronique intervient.

> [!INDICATION]
> Choisir pour axe de projection la direction du moment protonique et utiliser les valeurs permises par le sujet.

#### Solution
Posons $K_d=\mu_0/(4\pi a_0^3)$. Comme $\vec B=-K_d\vec M_p$, l’énergie $-\vec M_e\cdot\vec B$ vaut $+K_d\vec M_e\cdot\vec M_p$. Dans le modèle orbital proposé, la normale $z$ est choisie selon le moment protonique. La composante $S_{p,z}$ vaut alors $+\hbar/2$ ; la composante $S_{e,z}$ peut avoir l’un ou l’autre signe. En tenant compte des signes des deux rapports gyromagnétiques,

$$U=-K_d\frac{g_Sg_p e^2}{4m_em_p}S_{e,z}S_{p,z}.$$

L’énergie d’interaction vaut donc $-U_*$ ou $+U_*$, avec $U_*=K_d g_Sg_p e^2\hbar^2/(16m_em_p)>0$. Le fondamental orbital de départ est commun aux deux cas :

$$E_l=E_1-U_*.$$

$$E_u=E_1+U_*.$$

**On obtient deux énergies différentes sans changer le rayon orbital.** Ce modèle axial n’est pas le calcul des véritables états hyperfins ni de leurs dégénérescences.

### Q16
> [!INDICATION]
> Passer des corrections individuelles de Q15 à la distance entre les deux sous-niveaux.

#### Solution
La correction positive et la correction négative ont la même amplitude. En soustrayant l’énergie basse de l’énergie haute, le terme orbital disparaît et les amplitudes s’ajoutent :

$$\boxed{\Delta E_{\mathrm{dip}}=2U_*=\frac{\mu_0}{4\pi}\frac{g_Sg_p e^2\hbar^2}{8m_em_p a_0^3}}.$$

Le facteur $a_0^{-3}$ provient du champ dipolaire. Le facteur $1/(m_em_p)$ traduit le fait que l’un des deux moments magnétiques est électronique et l’autre protonique.

### Q17
> [!INDICATION]
> Comparer la valeur de $L$ pour le premier entier autorisé par Bohr et celle imposée par le nombre quantique orbital de l’état $1s$.

#### Solution
Le premier cercle de Bohr est obtenu pour $n=1$ : **$L=\hbar$**. Un électron classique de rayon et de vitesse circulaire non nuls a d’ailleurs nécessairement un moment cinétique orbital non nul. En théorie quantique, le fondamental $1s$ a $\ell=0$, donc **$L_o=0$**. L’accord de Bohr sur l’échelle des énergies électroniques ne fait pas de son orbite une trajectoire réelle de l’électron $1s$.

### Q18
> [!INDICATION]
> Reprendre l’allure du potentiel effectif tout près de $O$. Dans quel cas une trajectoire d’énergie finie peut-elle accéder à cette région ?

#### Solution
Si le moment cinétique est non nul, l’énergie cinétique angulaire nécessaire à une distance $r$ vaut $L^2/(2m_e r^2)$. Elle croît plus vite que la valeur absolue du potentiel attractif quand $r\to0$. Le potentiel effectif devient donc arbitrairement grand et un intervalle autour de $O$ est interdit à énergie finie.

Si $L=0$, cette obstruction disparaît : Q7 fournit précisément une trajectoire qui atteint le proton. **L’analogie classique porte sur l’accessibilité du centre.** Elle éclaire la différence entre les états s et les autres ; elle ne calcule pas la fonction d’onde.

> [!PIEGE]
> En mécanique quantique, $|\varphi(0)|^2$ est une **densité**. Dire qu’elle n’est pas nulle ne revient pas à attribuer une probabilité finie à un point de volume nul.

### Q19
> [!INDICATION]
> Identifier lequel des deux écarts d’énergie, orbital-dipolaire ou de contact, est à utiliser pour le véritable état $1s$.

> [!INDICATION]
> Calculer d’abord l’énergie en joules. Employer ensuite la relation de Planck pour une fréquence, et non pour une pulsation.

#### Solution
Dans l’état sphérique $1s$, le terme dipolaire étudié sur le cercle de Bohr ne donne pas la séparation réelle. Le sujet fournit le terme de contact, qui fait intervenir la densité électronique au proton. En reconnaissant $\mu_B=e\hbar/(2m_e)$, on obtient

$$\Delta E=\frac{\mu_0}{4\pi}\frac83 g_Sg_p\frac{m_e}{m_p}\frac{\mu_B^2}{a_0^3}.$$

Avec les constantes arrondies de l’annexe, $\Delta E\simeq9{,}4\times10^{-25}\ \mathrm J$. On en déduit successivement

$$\boxed{\nu_0=\frac{\Delta E}{h}\simeq1{,}4\ \mathrm{GHz}}$$

et

$$\boxed{\lambda_0=\frac{c}{\nu_0}\simeq21\ \mathrm{cm}}.$$

C’est une raie **radio, dans les micro-ondes décimétriques**. Contrairement à une transition entre orbites électroniques, la transition de contact restitue la bonne longueur d’onde. L’accord attendu ici porte sur la valeur approchée, pas sur toutes les décimales de la fréquence mesurée.

## Partie II — Étude de l’émission et de l’absorption entre les deux niveaux hyperfins

Le passage de l’atome au nuage exige deux comptages : combien d’atomes occupent le niveau supérieur et combien de photons produits atteignent l’observateur ? Un bilan par unité de volume répond à la première étape du calcul radiatif ; l’équation de transfert prend en compte la traversée du nuage.

**II.A – Bilan radiatif de la raie HI**

### Q20
> [!INDICATION]
> Pour chaque flèche entre niveaux, préciser le niveau de départ, la nécessité ou non d’un photon incident et le devenir de ce photon.

#### Solution
- **Émission spontanée, coefficient $A_{ul}$.** Un atome dans $u$ passe dans $l$ et émet un photon d’énergie $h\nu_0$. Aucun photon inducteur n’est nécessaire. Le taux par atome excité est $A_{ul}$ ; la phase n’est pas imposée par un champ incident et les directions d’émission sont ici distribuées isotropiquement.
- **Émission stimulée, coefficient $B_{ul}$.** Le rayonnement résonant induit la descente d’un atome excité. Le photon incident n’est pas détruit et un photon s’ajoute dans le même mode : même fréquence, même direction, même polarisation, émission cohérente avec l’onde incidente. Le taux par atome excité est $B_{ul}u_{\nu_0}$.
- **Absorption, coefficient $B_{lu}$.** Un atome initialement dans $l$ prélève un photon résonant et passe dans $u$. Le taux par atome du niveau inférieur est $B_{lu}u_{\nu_0}$.

> [!METHODE]
> L’indice de départ d’un coefficient d’Einstein indique par quelle population il faudra le multiplier pour passer d’un taux par atome à un taux par unité de volume.

### Q21
> [!INDICATION]
> Écrire le bilan de survie d’une population d’atomes excités isolés en l’absence de rayonnement incident.

#### Solution
La population initialement excitée décroît parce que chaque atome a une probabilité $A_{ul}\,\mathrm dt$ de se désexciter spontanément pendant $\mathrm dt$. La probabilité de rester excité jusqu’à $t$ est donc $P_u(t)=e^{-A_{ul}t}$. La durée de vie moyenne est la constante de temps de cette exponentielle :

$$\boxed{\tau=A_{ul}^{-1}\simeq3{,}51\times10^{14}\ \mathrm s\simeq1{,}1\times10^7\ \mathrm{ans}}.$$

Il s’agit de la **durée de vie spontanée**. Collisions et rayonnement stimulant pourraient modifier le temps de séjour effectif d’un atome dans $u$.

### Q22
> [!INDICATION]
> Une faible puissance *par atome* impose-t-elle une faible puissance pour toute la matière située dans le champ du radiotélescope ?

#### Solution
Le taux d’émission spontanée total est $A_{ul}$ multiplié par le nombre d’atomes du niveau supérieur. L’hydrogène est très abondant et les distances traversées dans les galaxies sont grandes. Même un gaz peu dense présente donc des colonnes contenant un nombre considérable d’émetteurs. La puissance ajoutée par toutes les émissions peut être forte, et la poussière interstellaire la diffuse peu à cette longueur d’onde. **C’est le grand nombre d’émetteurs, non une forte probabilité individuelle de transition, qui rend la raie intense.**

### Q23
> [!INDICATION]
> Faire deux comparaisons avec $kT$ : l’une pour sortir du niveau électronique fondamental, l’autre pour changer de sous-niveau hyperfin.

> [!INDICATION]
> Lorsque l’exponentielle de Boltzmann est voisine de un, quel facteur continue de distinguer les populations ?

#### Solution
À $100\ \mathrm K$, on a $kT=1{,}38\times10^{-21}\ \mathrm J$, soit $8{,}6\times10^{-3}\ \mathrm{eV}$. Il faut $10{,}2\ \mathrm{eV}$ pour accéder au deuxième niveau électronique et davantage pour ioniser. Les excitations électroniques thermiques sont donc négligeables dans le nuage atomique froid.

Pour les deux sous-niveaux du fondamental, la conclusion s’inverse : la température équivalente de la transition est $h\nu_0/k\simeq0{,}068\ \mathrm K$. À l’équilibre thermique local, il vient

$$\frac{n_u}{n_l}=\frac{g_u}{g_l}\exp\left(-\frac{h\nu_0}{kT}\right)=3e^{-0{,}00068}.$$

Le rapport vaut presque trois. À la précision demandée,

$$\boxed{n_H=n_l+n_u\simeq4n_l}.$$

La fraction supérieure est donc $n_u/n_H\simeq3/4$. **Les états individuels sont presque équiprobables, pas les deux niveaux**, puisque le niveau supérieur compte trois états.

### Q24
> [!INDICATION]
> Faire le bilan pour le niveau inférieur, non pour le supérieur. Attribuer le signe après avoir dessiné mentalement la flèche de transition.

#### Solution
Le niveau inférieur reçoit les atomes après chacune des deux émissions. Ces gains sont tous deux proportionnels à $n_u$. Il perd un atome à chaque absorption, dont le taux est proportionnel à $n_l$. Pour la raie de largeur négligée, la densité spectrale du rayonnement se prend à la fréquence de résonance :

$$\boxed{\left.\frac{\mathrm dn_l}{\mathrm dt}\right|_{\mathrm{rad}}=n_u(A_{ul}+B_{ul}u_{\nu_0})-n_lB_{lu}u_{\nu_0}}.$$

Chaque terme s’exprime en $\mathrm{m^{-3}\,s^{-1}}$. Les collisions peuvent fixer les populations à l’équilibre local ; on écrit ici uniquement les contributions radiatives demandées.

### Q25
> [!INDICATION]
> Pour un événement isolé de chaque type, compter la variation du nombre de photons et celle du nombre d’atomes dans $l$.

#### Solution
Une émission fait passer un atome de $u$ vers $l$ et ajoute un photon. Cela vaut aussi pour l’émission stimulée : il y a deux photons à la sortie du mode contre un à l’entrée, donc **un** photon créé. L’absorption enlève un photon et un atome du niveau inférieur. Ainsi, pour les variations dues à ces échanges dans le même volume,

$$\boxed{\frac{\mathrm dn}{\mathrm dt}=\frac{\mathrm dn_l}{\mathrm dt}=-\frac{\mathrm dn_u}{\mathrm dt}}.$$

La dernière égalité exprime la conservation du nombre total d’atomes.

### Q26
> [!INDICATION]
> Raisonner dans une bande $\mathrm d\nu$, puis passer à la grandeur spectrale. Où intervient la normalisation du profil ?

#### Solution
Le nombre de photons par unité de volume dans la bande est $n_\nu\,\mathrm d\nu$. Le taux spontané pour cette bande est $A_{ul}n_u\Phi(\nu)\,\mathrm d\nu$ ; son intégrale sur les fréquences redonne $A_{ul}n_u$. Les taux induits possèdent la même pondération et dépendent de la densité spectrale du rayonnement **à la fréquence de la bande**.

On reprend alors le comptage de Q25 et on divise par $\mathrm d\nu$ :

$$\boxed{\frac{\mathrm dn_\nu}{\mathrm dt}=A_{ul}n_u\Phi(\nu)+B_{ul}n_u\Phi(\nu)u_\nu-B_{lu}n_l\Phi(\nu)u_\nu}.$$

Le profil est en $\mathrm{Hz^{-1}}$, conformément au passage d’un nombre volumique de photons à un nombre volumique **par unité de fréquence**.

### Q27
> [!INDICATION]
> Dans une cavité à l’équilibre thermique, le spectre change-t-il au cours du temps ? Isoler le terme de Q26 indépendant de $u_\nu$.

#### Solution
À l’équilibre thermique complet de la matière et du rayonnement, le spectre est stationnaire : $\mathrm dn_\nu/\mathrm dt=0$. Cela ne signifie pas que les transitions cessent. Dans la raie, les absorptions compensent exactement la somme des émissions et le profil commun se simplifie. Il reste

$$u_\nu(B_{lu}n_l-B_{ul}n_u)=A_{ul}n_u.$$

D’où

$$\boxed{u_\nu=\frac{A_{ul}n_u}{B_{lu}n_l-B_{ul}n_u}}.$$

Le terme stimulé est soustrait dans le dénominateur car il s’oppose à l’absorption nette.

### Q28
> [!INDICATION]
> Se placer à résonance et utiliser Boltzmann pour éliminer le rapport des populations.

> [!INDICATION]
> Les coefficients atomiques sont indépendants de $T$. Comparer séparément les termes constants et les termes exponentiels avec la loi de Planck.

#### Solution
Posons $x=h\nu_0/(kT)$. Boltzmann donne $n_l/n_u=(g_l/g_u)e^x$. En renversant l’expression de Q27 au centre de la raie, on obtient

$$\frac{A_{ul}}{u_{\nu_0}}=B_{lu}\frac{g_l}{g_u}e^x-B_{ul}.$$

Or la densité spectrale d’énergie du corps noir impose

$$\frac{A_{ul}}{u_{\nu_0}}=\frac{A_{ul}c^3}{8\pi h\nu_0^3}(e^x-1).$$

Les deux expressions ont même terme constant pour tout $T$, ce qui fixe $B_{ul}$. Leurs coefficients de $e^x$ sont également égaux, ce qui fixe $B_{lu}g_l/g_u$. D’où

$$\boxed{B_{ul}=\frac{c^3}{8\pi h\nu_0^3}A_{ul}}$$

et

$$\boxed{g_l B_{lu}=g_u B_{ul}}.$$

> [!PIEGE]
> Avec les dégénérescences de la raie HI, ce ne sont pas les coefficients $B$ eux-mêmes qui sont égaux. La loi de Planck utilisée ici est celle de la **densité volumique spectrale**, pas celle de l’intensité spécifique.

**II.B – Intensité spécifique de la raie HI émise par un nuage d’hydrogène atomique**

### Q29
> [!INDICATION]
> Chercher le flux local d’énergie du champ électromagnétique dans le vide ; l’opération de moyenne viendra à la question suivante.

#### Solution
Le vecteur de Poynting est

$$\boxed{\vec\Pi(\vec r,t)=\frac{1}{\mu_0}\vec E(\vec r,t)\times\vec B(\vec r,t)}.$$

Son flux à travers une surface orientée est la puissance électromagnétique instantanée qui traverse cette surface. Il s’exprime en $\mathrm{W\,m^{-2}}$ et pointe dans le sens de propagation pour une onde plane progressive dans le vide.

### Q30
> [!INDICATION]
> Écrire la relation de structure entre les champs d’une onde progressive, puis comparer les deux contributions à sa densité d’énergie.

#### Solution
Pour une onde plane progressive de direction unitaire $\vec s$, le champ est transverse et $\vec B=\vec s\times\vec E/c$. Comme $\varepsilon_0\mu_0c^2=1$, on a $B^2/(2\mu_0)=\varepsilon_0 E^2/2$. La densité totale instantanée vaut donc

$$w=\frac{\varepsilon_0 E^2}{2}+\frac{B^2}{2\mu_0}=\varepsilon_0 E^2.$$

Le produit vectoriel de Q29 est dirigé selon $\vec s$ et sa norme vaut $E^2/(\mu_0 c)=cw$. La moyenne temporelle ne change pas la direction. Pour une surface perpendiculaire au rayon,

$$\boxed{I=\langle\vec\Pi\rangle\cdot\vec s=c\langle w\rangle=cu}.$$

Cette relation concerne une **onde de direction donnée**. Dans un rayonnement isotrope, les flux vectoriels de directions opposées se compensent ; l’intensité spécifique décrit alors chaque direction séparément.

### Q31
> [!INDICATION]
> Multiplier le nombre de photons dans une petite bande de fréquence par l’énergie de chacun.

#### Solution
Par unité de volume, la bande contient $n_\nu\,\mathrm d\nu$ photons d’énergie pratiquement égale à $h\nu$. Son énergie volumique est par définition $u_\nu\,\mathrm d\nu$, d’où

$$\boxed{u_\nu=h\nu n_\nu}.$$

Les deux grandeurs sont spectrales ; il n’y a pas à multiplier le résultat par une largeur totale de raie.

### Q32
> [!INDICATION]
> Construire d’abord le facteur qui convertit $n_\nu$ en $I_\nu$. Puis transformer la variation temporelle le long du trajet en variation spatiale.

> [!INDICATION]
> Séparer ce qui est émis même en l’absence d’onde incidente de ce qui est proportionnel à l’onde présente.

#### Solution
Avec Q31 et la définition isotrope, $I_\nu=ch\nu n_\nu/(4\pi)$. Pendant $\mathrm dt$, le rayonnement parcourt $\mathrm dz=c\,\mathrm dt$. Le facteur $c$ disparaît donc du membre dérivé :

$$\frac{\mathrm dI_\nu}{\mathrm dz}=\frac{h\nu}{4\pi}\frac{\mathrm dn_\nu}{\mathrm dt}.$$

Dans Q26, le terme spontané donne une production par unité de longueur indépendante de $I_\nu$ :

$$\boxed{j_\nu=\frac{h\nu}{4\pi}A_{ul}n_u\Phi(\nu)}.$$

Les deux termes induits sont proportionnels à $u_\nu=4\pi I_\nu/c$. En comptant positivement l’extinction, leur coefficient est

$$\kappa_\nu=\frac{h\nu}{c}\Phi(\nu)(B_{lu}n_l-B_{ul}n_u).$$

La relation entre les $B$ permet de mettre $B_{ul}n_lg_u/g_l$ en facteur dans la parenthèse. Boltzmann laisse alors le facteur $1-e^{-h\nu_0/(kT)}$. En exprimant enfin $B_{ul}$ par $A_{ul}$, on trouve

$$\boxed{\kappa_\nu=\frac{c^2\nu}{8\pi\nu_0^3}\Phi(\nu)A_{ul}n_l\frac{g_u}{g_l}\left(1-e^{-h\nu_0/(kT)}\right)}.$$

L’équation cherchée est **$\mathrm dI_\nu=(j_\nu-\kappa_\nu I_\nu)\,\mathrm dz$**.

> [!METHODE]
> Contrôler le signe en supprimant fictivement l’émission spontanée : à température positive avec les populations de Boltzmann, le faisceau doit s’atténuer. L’émission stimulée réduit l’extinction ; elle n’est pas une source indépendante du faisceau.

### Q33
> [!INDICATION]
> À fréquence fixée dans un nuage homogène, reconnaître une équation linéaire à coefficients constants. Chercher d’abord sa solution constante.

#### Solution
Pour $\kappa_\nu>0$, la valeur constante qui annule la dérivée est $j_\nu/\kappa_\nu$. L’écart à cette valeur décroît comme $e^{-\kappa_\nu z}$. Comme l’intensité incidente est nulle, cet écart vaut initialement $-j_\nu/\kappa_\nu$. On en déduit

$$\boxed{I_\nu(z)=\frac{j_\nu}{\kappa_\nu}(1-e^{-\kappa_\nu z})}.$$

À la sortie du nuage,

$$\boxed{I_\nu(L)=\frac{j_\nu}{\kappa_\nu}(1-e^{-\kappa_\nu L})}.$$

Deux contrôles : la pente à l’entrée est $j_\nu$, puisque rien n’y est encore absorbé ; pour une très grande longueur, l’intensité tend vers la valeur où production et extinction se compensent. Si $\kappa_\nu=0$, on intègre directement la pente constante et $I_\nu(z)=j_\nu z$.

### Q34
> [!INDICATION]
> Quel petit paramètre thermique a déjà été calculé ? Jusqu’à quel ordre faut-il développer pour conserver une extinction non nulle ?

#### Solution
Dans le nuage froid étudié, la température reste élevée **devant l’échelle hyperfine**. Avec $x=h\nu_0/(kT)\ll1$, $e^{-x}=1-x+O(x^2)$. Pour la différence $1-e^{-x}$, il faut donc conserver le terme $x$, même si l’on a pu utiliser $e^{-x}\simeq1$ pour les populations de Q23.

On remplace $n_l$ par $n_H/4$ et $g_u/g_l$ par trois dans Q32. Un facteur $\nu_0$ de $x$ se simplifie avec le dénominateur en $\nu_0^3$ :

$$\boxed{\kappa_\nu\simeq\frac{3c^2 h\nu}{32\pi kT\nu_0^2}\Phi(\nu)A_{ul}n_H}.$$

> [!PIEGE]
> Poser exactement $n_u=3n_l$ dans la différence $B_{lu}n_l-B_{ul}n_u$ donnerait zéro. L’absorption nette est précisément le petit écart entre deux taux presque égaux.

### Q35
> [!INDICATION]
> L’exponentielle de Q33 contient une grandeur sans dimension. Tester sa valeur là où le profil de raie est le plus grand.

> [!INDICATION]
> Vérifier séparément la conversion du volume en mètres cubes et celle du parsec en mètres.

#### Solution
L’épaisseur optique est $\tau_\nu=\kappa_\nu L$. Au centre, Q34 se simplifie en

$$\kappa_{\nu_0}\simeq\frac{3c^2 h}{32\pi kT\nu_0}\Phi(\nu_0)A_{ul}n_H.$$

Un mètre cube contient $10^6$ centimètres cubes, donc $n_H=2{,}5\times10^7\ \mathrm{m^{-3}}$. Les trois parsecs correspondent à $9{,}27\times10^{16}\ \mathrm m$. Avec le profil fourni, on obtient $\kappa_{\nu_0}\simeq3{,}9\times10^{-19}\ \mathrm{m^{-1}}$ et

$$\boxed{\tau_{\nu_0}\simeq0{,}036\ll1}.$$

Sur une raie étroite, $\nu$ varie très peu et le maximum d’opacité est pratiquement celui de $\Phi$. L’approximation est donc valable sur toute la raie. Dans Q33, le développement en épaisseur optique donne

$$I_\nu(L)=j_\nu L\left(1-\frac{\tau_\nu}{2}+O(\tau_\nu^2)\right).$$

**On peut retenir $I_\nu(L)\simeq j_\nu L$.** Au centre même, le premier terme correctif ne représente qu’environ $1{,}8\,\%$ de $j_\nu L$.

### Q36
> [!INDICATION]
> Reprendre l’équation de transfert sur la portion du rayon située *après* la sortie du nuage.

#### Solution
Dans l’espace transparent qui sépare le nuage de la Terre, il n’y a ni production locale ni extinction. L’équation se réduit à $\mathrm dI_\nu/\mathrm dz=0$. **L’intensité spécifique reçue dans la direction du rayon est celle de la sortie**, en négligeant tout changement de fréquence en chemin comme dans le modèle.

Cela ne fait pas disparaître la dilution géométrique : vu de plus loin, le nuage occupe un angle solide plus petit. Un détecteur qui additionne les contributions de l’image entière mesure alors moins de flux. C’est cette intégration angulaire qui interviendra à Q38.

### Q37
> [!INDICATION]
> Dans le résultat optiquement mince, regrouper la densité d’émetteurs et la profondeur traversée.

#### Solution
L’émissivité est proportionnelle à la densité d’atomes **du niveau supérieur**. Leur densité de colonne est $n_uL\simeq(3/4)n_H L$. En portant cela dans Q35,

$$\boxed{I_\nu(L)\simeq\frac{3h\nu}{16\pi}A_{ul}N(H)\Phi(\nu)}.$$

$N(H)$ est un nombre d’atomes par unité de surface, et non par unité de volume. Pour les données du nuage, $N(H)=n_H L\simeq2{,}3\times10^{24}\ \mathrm{m^{-2}}$. La mesure le long d’un rayon renseigne sur cette colonne ; elle ne sépare pas à elle seule la densité et la longueur traversée.

### Q38
> [!INDICATION]
> Associer à un petit élément de l’image une aire *projetée* à la distance du nuage.

> [!INDICATION]
> Que compte-t-on en additionnant la densité de colonne sur toutes les aires élémentaires ?

#### Solution
Le nuage est petit devant sa distance $D$, de sorte que l’angle solide d’un élément d’image est $\mathrm dS_\perp/D^2$. La présence de l’aire **perpendiculaire à la visée** tient déjà compte de la projection ; il n’y a pas à ajouter un facteur d’inclinaison.

En insérant l’intensité de Q37 dans $F_\nu=\int I_\nu\,\mathrm d\Omega$, il reste l’intégrale de la colonne :

$$\int_{\mathrm{image}}N(H)\,\mathrm dS_\perp=\int_{\mathrm{nuage}}n_H\,\mathrm dV=N_H.$$

Le flux spectral pour le profil considéré vaut ainsi

$$\boxed{F_\nu=\frac{3h\nu}{16\pi D^2}A_{ul}N_H\Phi(\nu)}.$$

> [!METHODE]
> Autre contrôle : environ $3N_H/4$ atomes peuvent émettre spontanément. Multiplier leur taux d’émission par l’énergie d’un photon et par le profil, puis répartir cette puissance spectrale sur une sphère d’aire $4\pi D^2$. On retrouve le même facteur géométrique.

### Q39
> [!INDICATION]
> Dans l’intégrale en fréquence, repérer le facteur qui change très peu sur la largeur utile du profil.

#### Solution
Le facteur $\Phi(\nu)$ varie rapidement, alors que $\nu$ est voisin de $\nu_0$ partout où le profil contribue sensiblement. La normalisation donne alors $\int_0^\infty\nu\Phi(\nu)\,\mathrm d\nu\simeq\nu_0$. Il reste

$$\boxed{\mathcal F=\int_0^\infty F_\nu\,\mathrm d\nu\simeq\frac{3h\nu_0}{16\pi D^2}A_{ul}N_H}.$$

Le résultat est en $\mathrm{W\,m^{-2}}$, et non en $\mathrm{W\,m^{-2}\,Hz^{-1}}$. Il explique l’intérêt de l’**aire** de la raie : dans le régime mince, des nuages dont les profils sont un peu décalés en fréquence par leurs mouvements ajoutent toujours leurs aires. Le maximum du spectre, lui, dépend de la répartition des vitesses.

**II.C – Quelles informations nous apporte la raie HI émise par une galaxie ?**

### Q40
> [!INDICATION]
> Tous les nuages émettent la même transition dans leur propre référentiel. Quelle composante du mouvement peut alors se lire sur l’axe des fréquences ?

#### Solution
Notons $\nu_{\mathrm{obs}}$ la fréquence reçue et utilisons l’axe orienté de l’observateur vers l’astre, comme dans l’annexe. Au premier ordre en $V_\parallel/c$,

$$\nu_{\mathrm{obs}}\simeq\nu_0\left(1-\frac{V_\parallel}{c}\right).$$

Puisque $\nu_0$ est connue, on peut inverser la relation :

$$\boxed{V_\parallel\simeq c\,\frac{\nu_0-\nu_{\mathrm{obs}}}{\nu_0}}.$$

**Un éloignement plus rapide se lit à plus basse fréquence.** La « vitesse tangentielle » du sujet est la composante parallèle à la visée ; ce n’est pas le mouvement dans le plan du ciel. Le changement d’échelle de la figure 2 est un changement d’abscisse : l’ordonnée reste $F_\nu$ en Jy.

### Q41
> [!INDICATION]
> Pour appliquer Hubble, il faut séparer la vitesse d’ensemble de la galaxie des vitesses opposées dues à sa rotation.

> [!INDICATION]
> Pour intégrer le flux, choisir l’une des deux abscisses. Si l’on choisit la vitesse, déterminer la largeur en hertz correspondant à une graduation.

#### Solution
**Distance.** Sur le spectre après soustraction du fond, on peut relever les deux bords $V_-$ et $V_+$ à un même niveau de flux. Pour un disque en rotation à peu près symétrique, leur milieu estime la vitesse systémique $V_0$ : le mouvement interne décale un bord vers le rouge et l’autre vers le bleu par rapport à ce milieu. La distance de Hubble est donc

$$\boxed{D\simeq\frac{V_-+V_+}{2H_0}}.$$

Avec les vitesses en $\mathrm{km\,s^{-1}}$, la division par $H_0=70\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$ donne directement des Mpc. La seule plage graduée de 600 à $1400\ \mathrm{km\,s^{-1}}$ correspond à environ $8{,}6$ à $20\ \mathrm{Mpc}$ : elle situe l’ordre de grandeur si la raie y est contenue. **Le milieu des graduations n’est pas une mesure du centre de la raie.**

**Aire.** Sur un tracé lisible, on somme par exemple des trapèzes entre points consécutifs, après retrait du niveau de base. Sur l’axe fréquentiel, une aire de $1\ \mathrm{Jy\,MHz}$ vaut $10^{-20}\ \mathrm{W\,m^{-2}}$. Sur l’axe des vitesses, la même opération donne une aire dont on note $\mathcal S$ la valeur numérique en $\mathrm{Jy\,km\,s^{-1}}$. Le changement de variable utilise la **valeur absolue** de la pente :

$$\left|\frac{\mathrm d\nu_{\mathrm{obs}}}{\mathrm dV_\parallel}\right|\simeq\frac{\nu_0}{c}\simeq4{,}73\times10^3\ \frac{\mathrm{Hz}}{\mathrm{km\,s^{-1}}}.$$

En utilisant la définition du jansky, le flux intégré s’écrit

$$\boxed{\mathcal F\simeq(4{,}73\times10^{-23}\ \mathrm{W\,m^{-2}})\,\mathcal S}.$$

Ainsi un carreau de largeur $100\ \mathrm{km\,s^{-1}}$ et de hauteur $0{,}2\ \mathrm{Jy}$ représenterait $9{,}5\times10^{-22}\ \mathrm{W\,m^{-2}}$. L’extraction donne le calibrage de ces carreaux, **pas la fraction couverte par le spectre**. Une valeur mesurée de $D$ et une aire numérique de la raie ne peuvent pas en être tirées.

### Q42
> [!INDICATION]
> Suivre un anneau de gaz en rotation et projeter la vitesse sur la visée lorsque l’azimut varie.

> [!INDICATION]
> Un spectre non résolu additionne tout l’anneau. Dans quelles régions un grand intervalle d’azimut contribue-t-il à un petit intervalle de vitesse ?

#### Solution
Soit $\alpha$ l’angle entre la normale au disque et la visée. Pour un anneau en rotation circulaire de vitesse $v$, choisissons l’origine de l’azimut $\phi$ sur la ligne des nœuds, qui se projette sur le grand axe apparent. À une orientation près, la vitesse mesurée est

$$V_\parallel=V_0+v\sin\alpha\cos\phi.$$

Une moitié de l’anneau donne des vitesses plus grandes que $V_0$, l’autre des vitesses plus petites. Cela explique l’étendue du spectre, mais il faut aussi expliquer **les maxima**. Dans un anneau régulièrement peuplé, le nombre d’atomes entre $\phi$ et $\phi+\mathrm d\phi$ est proportionnel à $\mathrm d\phi$. Or la dérivée de la vitesse par rapport à $\phi$ est proportionnelle à $\sin\phi$ : elle s’annule aux deux extrêmes de vitesse. Près de chacun, beaucoup d’atomes rayonnent donc dans une même petite bande Doppler.

Si la vitesse circulaire varie peu dans la partie externe riche en HI, plusieurs anneaux renforcent les mêmes deux bandes. **Les deux cornes encadrent la vitesse systémique** ; l’élargissement local les arrondit. Un disque vu presque de face, pour lequel la rotation se projette très peu sur la visée, n’a pas nécessairement ce profil.

### Q43
> [!INDICATION]
> Quelle grandeur de Q39 compte les atomes indépendamment de la forme du spectre ? Passer ensuite du nombre à la masse.

#### Solution
La masse d’hydrogène atomique est $M_{\mathrm{HI}}=m_H N_H$, avec $m_H\simeq m_p$ puisque la masse de l’électron est négligeable devant celle du proton. L’inversion de Q39 donne

$$\boxed{M_{\mathrm{HI}}\simeq\frac{16\pi m_pD^2}{3h\nu_0 A_{ul}}\mathcal F}.$$

Pour comparer au Soleil sans retravailler en unités SI à chaque lecture, on peut rassembler les conversions. On insère $1\ \mathrm{Mpc}=3{,}09\times10^{22}\ \mathrm m$ pour la distance, le coefficient de Q41 pour $\mathcal F$ et $M_\odot=2{,}0\times10^{30}\ \mathrm{kg}$ pour la masse. Il en résulte

$$\boxed{\frac{M_{\mathrm{HI}}}{M_\odot}\simeq2{,}36\times10^5\left(\frac{D}{\mathrm{Mpc}}\right)^2\mathcal S}.$$

Ici $\mathcal S$ est le **nombre** lu pour le flux intégré en $\mathrm{Jy\,km\,s^{-1}}$. Le carré de la distance compense la dilution du flux. Il manque l’aire et la lecture du centre de la figure 2 pour donner le nombre de masses solaires d’UGC 11707. La formule concerne HI seul ; rien ne justifie d’y ajouter une masse d’hélium ou d’hydrogène moléculaire pour cette question.

### Q44
> [!INDICATION]
> Sur la carte d’intensité, comparer deux diamètres d’un même contour. Quelle dimension d’un disque circulaire est raccourcie par la projection ?

> [!INDICATION]
> Sur la carte cinématique, mesurer l’écart **d’une extrémité à l’autre** puis revenir à la vitesse d’un seul côté par rapport au centre.

#### Solution
**Inclinaison.** Pour un disque circulaire mince, le diamètre sur la ligne des nœuds est conservé et le diamètre perpendiculaire est multiplié par $\cos\alpha$. En mesurant sur un même contour les demi-axes $a$ et $b$ dans la même unité angulaire, on déduirait

$$\boxed{\alpha=\arccos(b/a)}.$$

Un disque vu de face a bien $b=a$ et $\alpha=0$.

**Vitesse projetée.** Aux extrémités du grand axe, la vitesse de rotation présente sa projection maximale en valeur absolue. On soustrait la vitesse systémique à la vitesse observée, ou, par symétrie, on prend la moitié de l’écart total entre côté rouge et côté bleu. Si l’on compte $p$ **intervalles** d’isovitesse couvrant cet écart, l’amplitude périphérique estimée est

$$|v_{\parallel,\mathrm p}|\simeq\frac{p\,\Delta V_\parallel}{2}=10p\ \mathrm{km\,s^{-1}}.$$

Un comptage depuis le contour central jusqu’à un seul bord ne serait pas à diviser à nouveau par deux.

**Vitesse totale.** À ces positions, la vitesse circulaire est dans le plan du disque et perpendiculaire à la ligne des nœuds. La formule de projection de Q42 s’y réduit, en valeur absolue, à $|v_{\parallel,\mathrm p}|=v_{\mathrm{rot}}\sin\alpha$. D’où

$$\boxed{v_{\mathrm{rot}}\simeq\frac{|v_{\parallel,\mathrm p}|}{\sin\alpha}}.$$

La déprojection serait impossible pour un disque exactement vu de face. Ici, les demi-axes et le nombre d’intervalles ne sont pas lisibles dans l’extraction de la figure 3. Le seul pas de $20\ \mathrm{km\,s^{-1}}$ ne détermine pas l’amplitude.

### Q45
> [!INDICATION]
> Convertir un **rayon** angulaire en rayon physique. Sur quel axe de l’image n’y a-t-il pas de correction de projection à appliquer à ce rayon ?

> [!INDICATION]
> Écrire la dynamique du nuage sur une orbite circulaire. Dans l’approximation sphérique, quelle masse est accessible à une mesure faite au rayon $R$ ?

#### Solution
On mesure le demi-grand axe angulaire $a$ jusqu’au nuage périphérique, en utilisant l’échelle de déclinaison de la figure 3. À petit angle, le rayon orbital vaut $R\simeq Da$ pour $a$ exprimé en radians. En particulier,

$$\frac{R}{\mathrm{kpc}}\simeq0{,}291\left(\frac{D}{\mathrm{Mpc}}\right)\left(\frac{a}{1'}\right),$$

car une minute d’angle vaut $\pi/(180\times60)$ radian. On utilise la vitesse **déprojetée** de Q44. Le champ d’une distribution sphérique au rayon $R$ est celui de la masse intérieure ramenée au centre. L’égalité entre accélération centripète et accélération gravitationnelle donne

$$\frac{v_{\mathrm{rot}}^2}{R}=\frac{G M(<R)}{R^2}.$$

Ainsi

$$\boxed{M_{\mathrm{dyn}}(<R)=\frac{R v_{\mathrm{rot}}^2}{G}}.$$

Le coefficient pratique est $2{,}32\times10^5$ masses solaires pour $R$ en kpc multiplié par le carré de la vitesse exprimée en $\mathrm{km\,s^{-1}}$. La comparaison avec Q43 se ferait, en unités SI, par

$$\frac{M_{\mathrm{dyn}}(<R)}{M_{\mathrm{HI}}}\simeq\frac{3h\nu_0 A_{ul}R v_{\mathrm{rot}}^2}{16\pi Gm_pD^2\mathcal F}.$$

**Interprétation.** Les étoiles, les autres constituants du gaz et toute autre masse gravitant à l’intérieur de $R$ contribuent à la dynamique ; seule la composante HI contribue au comptage de Q43. À périmètre égal, cette dernière fait partie de la masse dynamique. Les lectures absentes interdisent de chiffrer leur rapport. Même avec les cartes, on ne mesurerait pas par cette méthode la masse située au-delà du dernier traceur.

## Bilan

- **Tester un modèle par une échelle d’énergie.** Un photon à 21 cm a une énergie de quelques microélectronvolts. La comparaison avec $10{,}2\ \mathrm{eV}$ élimine une excitation orbitale depuis le fondamental avant même le calcul magnétique.
- **Choisir l’ordre du développement selon la grandeur cherchée.** Pour les fractions de populations, le terme dominant de Boltzmann suffit. Pour l’extinction, ce terme se retranche : il faut le terme suivant. Pour le transfert, c’est un autre petit paramètre, $\kappa_\nu L$, qui autorise l’addition des émissions sans réabsorption appréciable.
- **Garder une trace de ce qu’on intègre.** Le long d’un rayon on obtient une colonne ; sur l’image entière on compte les atomes avec un facteur $1/D^2$ ; sur la fréquence on élimine la dépendance à la forme de raie. Ces trois opérations ne sont pas interchangeables dans l’interprétation de la mesure.
- **Extraire du spectre la bonne observable.** Le centre renseigne sur la vitesse systémique, l’aire sur la masse HI et les écarts au centre sur la rotation projetée. Une masse dynamique exige en plus un rayon physique et une correction d’inclinaison.
