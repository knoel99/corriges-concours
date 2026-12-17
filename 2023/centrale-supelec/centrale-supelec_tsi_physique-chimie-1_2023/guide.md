# Centrale-Supélec TSI — Physique-chimie 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/32a3a9ee6a5f2de228831489b5607a705af64223#diff-f47c79dfdeeb6791603f5b461e1541a458702bab9ac697117480376e1acd6a37) |

## Présentation du sujet

Comment dimensionner et contrôler les équipements d’une serre, depuis le captage de l’eau jusqu’au stockage des récoltes ? L’épreuve associe quatre études qui peuvent être abordées séparément :

| Partie | Questions | Raisonnement principal |
|---|---|---|
| Puisage | Q1–Q7 | Passer d’un bilan d’énergie de l’eau au point de service d’une pompe. |
| Analyse de l’eau | Q8–Q22 | Utiliser un diagramme potentiel-pH, suivre les électrons dans un dosage indirect, puis évaluer une incertitude. |
| Paroi de la serre | Q23–Q32 | Écrire un bilan thermique local, puis remplacer la paroi en régime stationnaire par une résistance. |
| Chambre froide | Q33–Q47 | Distinguer limite de Carnot et COP du cycle réel ; exploiter un tableau d’enthalpies. |

En 4 heures, une répartition possible est de réserver 30 minutes au pompage, 75 à l’analyse de l’eau, 50 à la paroi, 70 à la chambre froide et 15 à la relecture. La difficulté principale est de choisir **le bon système** : l’eau et non le moteur de la pompe, le prélèvement et non la fiole entière, un échangeur et non le cycle complet. Les réactions de Q14 à Q18 et les calculs de Q43 à Q47 sont abordables même si une lecture graphique a posé problème.

## Partie I — Puisage de l’eau pour l’irrigation

La pompe doit à la fois élever l’eau et la livrer sous pression. Un bilan par kilogramme permet de séparer ces deux besoins ; le débit intervient ensuite pour dimensionner la puissance.

### Q1
> [!INDICATION]
> Partir des énergies cinétique et potentielle de pesanteur par unité de masse. Sous quelle forme le travail des forces de pression intervient-il dans le théorème de Bernoulli ?

#### Solution

Dans un écoulement stationnaire de fluide parfait incompressible, la somme des termes de pression, de pesanteur et de vitesse est conservée le long d’une ligne de courant, en dehors d’une machine. En prenant $z$ croissant vers le haut et en écrivant le théorème **par unité de volume**, on obtient :

$$\boxed{\mathcal C=P+\rho gz+\frac12\rho v^2}$$

En effet, $\rho v^2$ et $\rho gz$ ont la dimension d’une masse volumique multipliée par une énergie massique, soit des $\mathrm{J\,m^{-3}}$, équivalents à des pascals.

> [!METHODE]
> On peut exprimer le même bilan en pascals, en joules par kilogramme en divisant par $\rho$, ou en mètres de fluide en divisant par $\rho g$. La grandeur demandée fixe la forme à retenir.

### Q2
> [!INDICATION]
> Suivre une masse d’eau de $E$ à $S$. Repérer l’endroit où elle échange de l’énergie mécanique avec un dispositif extérieur.

#### Solution

**La conservation n’est pas valable à travers la pompe.** Celle-ci fournit du travail à l’eau : entre son aspiration et son refoulement, le fluide gagne de l’énergie mécanique et $\mathcal C$ augmente. C’est précisément ce qui permet d’avoir à la fois une altitude de sortie plus élevée et une pression de sortie supérieure.

Autre situation : dans une conduite réelle sans machine, les frottements visqueux dissipent de l’énergie mécanique, ce qui produit une diminution de $\mathcal C$. Dans la suite, on néglige ce second effet, mais pas l’apport de la pompe.

### Q3
> [!INDICATION]
> Faire un bilan de masse sur le contenu de la conduite. Quelles grandeurs ont la même valeur dans les deux sections ?

#### Solution

Le régime stationnaire exclut une accumulation de masse dans la conduite. Le débit massique est donc le même à l’entrée et à la sortie. La masse volumique est constante, donc le débit volumique l’est également. Or le débit dans une section est le produit de son aire par la vitesse débitante. Les aires étant identiques :

$$\boxed{v_E=v_S=\frac{Q}{\Sigma}}$$

La conversion $1{,}0\ \mathrm{L\,s^{-1}}=1{,}0\times10^{-3}\ \mathrm{m^3\,s^{-1}}$ conduit à une vitesse de **$0{,}40\ \mathrm{m\,s^{-1}}$**.

> [!PIEGE]
> La pression amont imposée vaut la pression atmosphérique. Cela ne signifie pas que la vitesse dans la section d’entrée de la conduite est nulle : il ne faut pas remplacer cette section par toute la surface d’un grand réservoir.

### Q4
> [!INDICATION]
> Écrire ce que gagne chaque kilogramme d’eau entre l’entrée et la sortie, avant de simplifier le terme de vitesse.

> [!INDICATION]
> Comparer séparément les pressions et les altitudes. Les deux contributions se compensent-elles ou s’ajoutent-elles ?

#### Solution

En l’absence de pertes, le travail massique de la pompe est la différence $(\mathcal C_S-\mathcal C_E)/\rho$. En développant :

$$w_i=\frac{P_S-P_E}{\rho}+g(z_S-z_E)+\frac12(v_S^2-v_E^2).$$

La dernière contribution est nulle d’après Q3. Pour la pression, seule compte la différence $1{,}5\times10^5-1{,}0\times10^5=5{,}0\times10^4\ \mathrm{Pa}$, soit $50\ \mathrm{J\,kg^{-1}}$. Élever un kilogramme de $30\ \mathrm m$ coûte en outre $294\ \mathrm J$. D’où :

$$\boxed{w_i=\frac{P_S-P_0}{\rho}+gh\simeq3{,}4\times10^2\ \mathrm{J\,kg^{-1}}}$$

Le résultat est positif dans la convention du travail reçu par l’eau. C’est ici le relevage qui coûte le plus d’énergie.

### Q5
> [!INDICATION]
> Le travail de Q4 se rapporte à un kilogramme. Quelle masse la pompe transporte-t-elle chaque seconde ?

#### Solution

Le débit massique est $\dot m=\rho Q$. Il vaut $1{,}0\ \mathrm{kg\,s^{-1}}$ : chaque seconde il faut donc communiquer à l’eau l’énergie de pompage d’un kilogramme. Ainsi :

$$\boxed{P_{\mathrm{meca}}=\dot m\,w_i\simeq344\ \mathrm W}$$

Le produit d’un débit en $\mathrm{kg\,s^{-1}}$ par un travail en $\mathrm{J\,kg^{-1}}$ donne bien des watts.

### Q6
> [!INDICATION]
> Dans le rapport qui définit le rendement, identifier la puissance utile et la puissance payée à l’alimentation.

#### Solution

La pompe absorbe l’énergie électrique et en transmet une fraction $\eta$ à l’eau sous forme mécanique. On a donc $P_{\mathrm{meca}}=\eta P_{\mathrm{elec}}$. Avec le rendement $0{,}8$ :

$$\boxed{P_{\mathrm{elec}}=\frac{P_{\mathrm{meca}}}{\eta}\simeq430\ \mathrm W}$$

La puissance absorbée est supérieure à la puissance utile, comme l’exige un rendement inférieur à l’unité.

### Q7
> [!INDICATION]
> Un numéro de pompe correspond à une courbe, pas à une hauteur seule. Calculer les deux coordonnées du point de service et préparer la conversion du débit.

#### Solution

Dans la forme de Bernoulli exprimée en mètres, le terme de pression supplémentaire correspond à une colonne d’eau de hauteur $(P_S-P_0)/(\rho g)$, soit environ $5{,}1\ \mathrm m$. Cette hauteur s’ajoute aux $30\ \mathrm m$ géométriques :

$$\boxed{H=h+\frac{P_S-P_0}{\rho g}\simeq35\ \mathrm m}$$

Le débit est **$3{,}6\ \mathrm{m^3\,h^{-1}}$**, ou encore $60\ \mathrm{L\,min^{-1}}$. À cette abscisse sur la figure 2, relever la hauteur fournie par chaque pompe. La courbe n° 5 donne environ $30\ \mathrm m$ et la courbe n° 6 environ $37\ \mathrm m$. La **pompe n° 6** est la première dont la hauteur atteint le besoin de $35\ \mathrm m$.

## Partie II — Analyse de l’eau captée

Le dosage de Winkler ne fait pas réagir le titrant directement avec le dioxygène. Le manganèse fixe d’abord le pouvoir oxydant du dioxygène ; l’iode permet ensuite de le mesurer. Le diagramme E-pH explique pourquoi on change de pH entre ces opérations.

### II.A — Diagramme E-pH du manganèse

### Q8
> [!INDICATION]
> Classer d’abord les cinq espèces d’après le nombre d’oxydation du manganèse, indépendamment de leur solubilité.

> [!INDICATION]
> Pour séparer deux espèces au même nombre d’oxydation, se demander laquelle est favorisée par l’addition de soude.

#### Solution

Le métal a un nombre d’oxydation nul. Un groupe hydroxyde compte pour $-1$ : dans $\mathrm{Mn(OH)_2}$ le manganèse est au degré $+\mathrm{II}$ et dans $\mathrm{Mn(OH)_3}$ au degré $+\mathrm{III}$. À pH fixé, les espèces les plus oxydées occupent les potentiels les plus élevés. À degré d’oxydation fixé, l’hydroxyde solide est favorisé du côté des pH élevés.

| Niveau d’oxydation | Côté acide | Côté basique |
|---|---|---|
| $0$ | **1 : $\mathrm{Mn(s)}$** | même domaine 1 |
| $+\mathrm{II}$ | **2 : $\mathrm{Mn^{2+}(aq)}$** | **3 : $\mathrm{Mn(OH)_2(s)}$** |
| $+\mathrm{III}$ | **4 : $\mathrm{Mn^{3+}(aq)}$** | **5 : $\mathrm{Mn(OH)_3(s)}$** |

> [!METHODE]
> Une frontière verticale traduit un équilibre qui dépend du pH mais pas du potentiel. C’est un bon repère pour reconnaître les couples ion dissous/hydroxyde solide.

### Q9
> [!INDICATION]
> Écrire le produit de solubilité du solide en prenant garde à l’exposant de l’activité de l’ion hydroxyde.

> [!INDICATION]
> Se placer juste avant que la première trace de solide apparaisse : quelle est alors la concentration de la forme dissoute dans le domaine de Mn(III) ?

#### Solution

L’équilibre de dissolution est $\mathrm{Mn(OH)_3(s)}\rightleftharpoons\mathrm{Mn^{3+}(aq)}+3\,\mathrm{HO^-(aq)}$. À la limite de saturation, le produit des activités ioniques vaut $K_s$. Tout le manganèse(III) est encore en solution, d’où, avec la convention de tracé, $a_{\mathrm{Mn^{3+}}}=c_T/c^\circ=10^{-2}$. On en déduit :

$$a_{\mathrm{HO^-}}^3=\frac{10^{-35{,}6}}{10^{-2}}=10^{-33{,}6}.$$

En prenant la racine cubique, on obtient $\mathrm{pOH}=11{,}2$. À 298 K, le produit ionique de l’eau impose $\mathrm{pH}+\mathrm{pOH}=14$, d’où :

$$\boxed{\mathrm{pH}_1=2{,}8}$$

Un hydroxyde très peu soluble peut ainsi apparaître alors que la solution est encore acide.

### Q10
> [!INDICATION]
> Écrire les deux demi-équations dans le sens de la réduction. Pour obtenir les pentes, comparer dans chacune le nombre de protons au nombre d’électrons.

#### Solution

Pour le couple du dioxygène, on équilibre l’oxygène avec l’eau, l’hydrogène avec les protons et la charge avec les électrons :

$$\mathrm{O_2(g)}+4\,\mathrm{H^+(aq)}+4\,\mathrm{e^-}\rightleftharpoons2\,\mathrm{H_2O(l)}.$$

Pour la formation de dihydrogène, la réduction de l’eau s’écrit $2\,\mathrm{H_2O(l)}+2\,\mathrm{e^-}\rightleftharpoons\mathrm{H_2(g)}+2\,\mathrm{HO^-(aq)}$, ou, dans la convention acide du potentiel standard fourni :

$$2\,\mathrm{H^+(aq)}+2\,\mathrm{e^-}\rightleftharpoons\mathrm{H_2(g)}.$$

Dans la loi de Nernst, les pressions rapportées à $1\ \mathrm{bar}$ et l’activité de l’eau liquide valent un. Il reste, dans les deux cas, le terme $s\log_{10}a_{\mathrm{H^+}}$, où $s=RT\ln(10)/F\simeq0{,}0592\ \mathrm V$. Comme $\log_{10}a_{\mathrm{H^+}}=-\mathrm{pH}$ :

$$\boxed{E_{\mathrm{O_2/H_2O}}=1{,}23\ \mathrm V-s\,\mathrm{pH}}$$

$$\boxed{E_{\mathrm{H_2O/H_2}}=0{,}00\ \mathrm V-s\,\mathrm{pH}}$$

Les deux droites sont parallèles. Entre elles, l’eau liquide est thermodynamiquement stable vis-à-vis des deux gaz dans les conditions de tracé.

### Q11
> [!INDICATION]
> Les deux solides ne diffèrent que par un groupe hydroxyde. Équilibrer leur demi-équation en milieu acide avant d’appliquer la règle de pente.

#### Solution

La réduction fait passer Mn(III) à Mn(II), donc consomme un électron :

$$\mathrm{Mn(OH)_3(s)}+\mathrm{H^+(aq)}+\mathrm{e^-}\rightleftharpoons\mathrm{Mn(OH)_2(s)}+\mathrm{H_2O(l)}.$$

Dans l’expression de Nernst, les activités des deux solides et de l’eau valent un. Le seul terme variable est donc $s\log_{10}a_{\mathrm{H^+}}$. Il en résulte :

$$\boxed{\frac{\mathrm dE}{\mathrm d\,pH}=-s\simeq-0{,}0592\ \mathrm V\ \text{par unité de pH}}$$

> [!METHODE]
> Pour une réduction consommant $m$ protons et $n$ électrons, si les autres activités sont fixées, la pente de la frontière est $-(m/n)s$. Les seuls nombres d’oxydation ne donnent pas $m$ : il faut équilibrer la réaction.

### Q12
> [!INDICATION]
> L’ordonnée de la frontière horizontale est un potentiel d’équilibre. Vérifier si l’ion dissous est à son activité standard avant de l’identifier à un potentiel standard.

#### Solution

La frontière entre le métal (1) et l’ion manganèse(II) (2) est à environ $-1{,}25\ \mathrm V$. La réduction $\mathrm{Mn^{2+}}+2\,\mathrm{e^-}\rightleftharpoons\mathrm{Mn(s)}$ donne :

$$E_{2/1}=E^\circ_{\mathrm{Mn^{2+}/Mn}}+\frac{s}{2}\log_{10}a_{\mathrm{Mn^{2+}}}.$$

Au tracé, $a_{\mathrm{Mn^{2+}}}=10^{-2}$. Le terme de concentration est donc $-s$, et le potentiel standard est **plus élevé** que le potentiel lu :

$$\boxed{E^\circ_{\mathrm{Mn^{2+}/Mn}}\simeq-1{,}25\ \mathrm V+0{,}059\ \mathrm V\simeq-1{,}19\ \mathrm V}$$

### Q13
> [!INDICATION]
> À un pH donné, parcourir verticalement la bande située entre les deux droites de l’eau. Quelles régions numérotées cette verticale rencontre-t-elle à l’intérieur de la bande ?

> [!INDICATION]
> Ne pas confondre le seuil de précipitation d’un hydroxyde et le pH à partir duquel son domaine entre dans la bande de stabilité de l’eau.

#### Solution

Une espèce peut être thermodynamiquement stable dans l’eau si son domaine et celui de l’eau ont une partie commune. Sur le diagramme, le métal est toujours trop réducteur : il se trouve sous la droite du dihydrogène et peut réduire l’eau ou les protons. L’ion libre $\mathrm{Mn^{3+}}$, lui, est trop oxydant : il se trouve au-dessus de la droite du dioxygène et peut oxyder l’eau.

Sur la figure 3, le domaine du solide $\mathrm{Mn(OH)_3}$ entre dans la bande de l’eau par la droite du dioxygène vers $\mathrm{pH}_*\simeq6{,}2$. Pour contrôler l’ordre de grandeur, on écrit la demi-équation de la frontière avec $\mathrm{Mn^{2+}}$.

$$\mathrm{Mn(OH)_3(s)}+3\,\mathrm{H^+(aq)}+\mathrm{e^-}\rightleftharpoons\mathrm{Mn^{2+}(aq)}+3\,\mathrm{H_2O(l)}.$$

La pente théorique est $-3s$. En partant du voisinage de $(2{,}8\,;\,1{,}51\ \mathrm V)$, l’intersection théorique avec la droite supérieure se calcule par l’égalité suivante.

$$1{,}51\ \mathrm V-3s(\mathrm{pH}-2{,}8)=1{,}23\ \mathrm V-s\,\mathrm{pH}.$$

Ce calcul donne $\mathrm{pH}\simeq6{,}6$. L’écart avec la lecture vient du caractère schématique du tracé. Sur le diagramme, les domaines compatibles avec l’eau se répartissent ainsi, hors frontières.

- **En dessous d’environ 6,2**, seule la forme $\mathrm{Mn^{2+}}$ est stable.
- **Entre environ 6,2 et 8,6**, la forme stable est $\mathrm{Mn^{2+}}$ dans la partie peu oxydante de la bande, $\mathrm{Mn(OH)_3}$ dans sa partie oxydante.
- **Au-dessus de 8,6**, le degré II est porté par $\mathrm{Mn(OH)_2}$ au lieu de l’ion libre. L’hydroxyde(II) est stable aux potentiels bas et l’hydroxyde(III) aux potentiels élevés.

> [!PIEGE]
> Un domaine commun établit une possibilité thermodynamique, pas une vitesse de réaction. En particulier, le diagramme ne fixe pas le temps nécessaire à l’oxydation du précipité par le dioxygène.

### II.B — Dosage du dioxygène dissous dans l’eau par la méthode de Winkler

### II.B.1) Première étape

### Q14
> [!INDICATION]
> Identifier les ions réellement engagés lorsque la soude rencontre le sel de manganèse(II). Vérifier la neutralité de l’hydroxyde formé.

#### Solution

Le sel hydraté fournit les ions manganèse(II). Le sodium de la soude et le chlorure du sel sont spectateurs. Pour précipiter un ion de charge $+2$, il faut deux ions hydroxyde :

$$\boxed{\mathrm{Mn^{2+}(aq)}+2\,\mathrm{HO^-(aq)}\longrightarrow\mathrm{Mn(OH)_2(s)}}$$

À cette étape, le manganèse reste au degré $+\mathrm{II}$ : la précipitation n’est pas une oxydation.

### Q15
> [!INDICATION]
> Écrire d’une part l’oxydation de l’hydroxyde(II), d’autre part la réduction du dioxygène en milieu basique. Éliminer les électrons.

#### Solution

Lors de l’oxydation, chaque atome de manganèse du solide cède un électron.

$$\mathrm{Mn(OH)_2(s)}+\mathrm{HO^-(aq)}\longrightarrow\mathrm{Mn(OH)_3(s)}+\mathrm{e^-}.$$

La réduction du dioxygène en milieu basique fait intervenir quatre électrons :

$$\mathrm{O_2(aq)}+2\,\mathrm{H_2O(l)}+4\,\mathrm{e^-}\longrightarrow4\,\mathrm{HO^-(aq)}.$$

En multipliant la première demi-équation par quatre et en additionnant, les ions hydroxyde et les électrons s’éliminent :

$$\boxed{4\,\mathrm{Mn(OH)_2(s)}+\mathrm{O_2(aq)}+2\,\mathrm{H_2O(l)}\longrightarrow4\,\mathrm{Mn(OH)_3(s)}}$$

Le solide brun contient donc une quantité de Mn(III) proportionnelle à celle de dioxygène initialement dissous. Cela explique la précaution de bouchage : une bulle d’air serait une source supplémentaire de dioxygène et pourrait majorer le résultat.

### II.B.2) Deuxième étape

### Q16
> [!INDICATION]
> À pH 1,5, comparer le pH au seuil de Q9. Équilibrer la dissolution sans introduire d’électron.

#### Solution

L’acidification consomme les groupes hydroxyde sous forme d’eau. Trois protons sont nécessaires par formule de solide. On passe en solution sans modifier le nombre d’oxydation du manganèse :

$$\boxed{\mathrm{Mn(OH)_3(s)}+3\,\mathrm{H^+(aq)}\longrightarrow\mathrm{Mn^{3+}(aq)}+3\,\mathrm{H_2O(l)}}$$

Le passage du solide à l’ion est cohérent avec $\mathrm{pH}=1{,}5<2{,}8$. L’équation décrit la dissolution, sans supposer que l’ion ainsi libéré est durablement stable vis-à-vis de l’eau.

### Q17
> [!INDICATION]
> Déterminer combien d’électrons libère la formation d’une molécule de diiode à partir d’ions iodure, puis combien d’ions manganèse(III) peuvent les accepter.

#### Solution

L’iodure est le réducteur : $2\,\mathrm{I^-}\longrightarrow\mathrm{I_2}+2\,\mathrm{e^-}$. Le manganèse(III) est l’oxydant : $\mathrm{Mn^{3+}}+\mathrm{e^-}\longrightarrow\mathrm{Mn^{2+}}$. En doublant la seconde demi-équation, il vient :

$$\boxed{2\,\mathrm{Mn^{3+}(aq)}+2\,\mathrm{I^-(aq)}\longrightarrow2\,\mathrm{Mn^{2+}(aq)}+\mathrm{I_2(aq)}}$$

Le potentiel élevé du couple $\mathrm{Mn^{3+}/Mn^{2+}}$ en milieu acide est cohérent avec sa capacité à oxyder l’iodure.

### II.B.3) Troisième étape

### Q18
> [!INDICATION]
> Compter les atomes de soufre nécessaires pour former un ion tétrathionate. Le bilan de charge indique ensuite le nombre d’électrons échangés.

#### Solution

Deux ions thiosulfate forment un ion tétrathionate et cèdent deux électrons. Une molécule de diiode capte ces deux électrons pour former deux ions iodure. La réaction support de titrage est donc :

$$\boxed{2\,\mathrm{S_2O_3^{2-}(aq)}+\mathrm{I_2(aq)}\longrightarrow\mathrm{S_4O_6^{2-}(aq)}+2\,\mathrm{I^-(aq)}}$$

La charge est bien $-4$ de chaque côté. Le diiode coloré est consommé au cours du titrage.

### Q19
> [!INDICATION]
> Suivre une mole de dioxygène dans les trois réactions utiles. Convertir successivement en moles de Mn(III), de diiode et de thiosulfate.

> [!INDICATION]
> Préciser si chaque quantité se rapporte à toute la fiole ou à l’aliquote titrée. L’aliquote n’emporte qu’une fraction du diiode.

#### Solution

Notons $n$ la quantité de dioxygène initialement dissous dans la fiole. Le dosage indirect fournit la chaîne stœchiométrique suivante :

| Étape | Quantité correspondante |
|---|---|
| Mn(III) produit dans toute la fiole (Q15) | $4n$ |
| Diiode produit dans toute la fiole (Q17) | $2n$ |
| Diiode dans le prélèvement homogène de volume $V_0$ | $2nV_0/V$ |
| Thiosulfate versé à l’équivalence (Q18) | $4nV_0/V$ |

On a pris, comme dans la formule demandée, la variation de volume due aux ajouts de réactifs comme négligeable. Or $n=C_{\mathrm{O_2}}V$ dans l’échantillon initial. Le volume de la fiole se simplifie donc dans le bilan d’équivalence :

$$C_1V_{\mathrm{eq}}=4C_{\mathrm{O_2}}V_0.$$

On obtient :

$$\boxed{C_{\mathrm{O_2}}=\frac{C_1V_{\mathrm{eq}}}{4V_0}}$$

> [!PIEGE]
> Le dioxygène n’est plus présent dans l’aliquote au moment du titrage. C’est la quantité de **diiode**, témoin de la quantité initiale de dioxygène, qui est partagée au prorata des volumes.

### Q20
> [!INDICATION]
> Les volumes interviennent par leur rapport. Contrôler ensuite la masse molaire employée et l’unité dans laquelle le seuil est exprimé.

#### Solution

Le rapport $V_{\mathrm{eq}}/V_0$ vaut $5{,}0/50=0{,}10$. En le multipliant par $C_1/4$, on trouve :

$$C_{\mathrm{O_2}}=3{,}75\times10^{-4}\ \mathrm{mol\,L^{-1}}.$$

Il faut utiliser la masse molaire du **dioxygène**, double de celle de l’atome d’oxygène, soit $32\ \mathrm{g\,mol^{-1}}$. Le produit vaut $0{,}012\ \mathrm{g\,L^{-1}}$, d’où :

$$\boxed{c_{\mathrm{O_2}}\simeq12\ \mathrm{mg\,L^{-1}}}$$

La concentration dépasse les $5\ \mathrm{mg\,L^{-1}}$ requis. **L’échantillon convient pour l’irrigation au regard du critère de dioxygène dissous** ; le dosage ne renseigne pas sur d’autres critères de qualité.

### II.C — Simulation de Monte-Carlo

### Q21
> [!INDICATION]
> Reprendre la construction déjà utilisée pour les volumes. Dans `rd.normal`, le paramètre de dispersion est-il une variance ou un écart-type ?

#### Solution

On entre la concentration nominale et son incertitude-type, toutes deux en $\mathrm{mol\,L^{-1}}$. Pour chaque titrage simulé, on ajoute à la concentration nominale un tirage normal centré de l’écart-type donné :

```python
C1 = 1.50e-2                         # ligne 11
u_C1 = 1.5e-3                        # ligne 12
C1_sim = C1 + rd.normal(0, u_C1, N)  # ligne 17
```

Les trois tableaux `C1_sim`, `Veq_sim` et `V0_sim` ont alors la même longueur. La ligne 18 réalise un calcul de concentration pour chaque triplet. Dans le texte extrait, il faut aussi écrire **`cO2_sim`**, avec un `c` minuscule, dans l’appel à `plt.hist` de la ligne 20 ; sinon l’histogramme appelle un nom non défini.

### Q22
> [!INDICATION]
> Identifier les deux statistiques calculées après l’histogramme. Déterminer leur unité à partir de celle de `MO2`.

> [!INDICATION]
> Pour contrôler l’ordre de grandeur de la dispersion, comparer les trois incertitudes-types relatives du tableau 1.

#### Solution

La ligne 23 estime la valeur centrale par la moyenne des concentrations simulées ; la ligne 24 estime l’incertitude-type par leur écart-type d’échantillon (`ddof=1`). Le rapport des volumes est sans dimension et `MO2` est en $\mathrm{g\,mol^{-1}}$ : la moyenne et l’écart-type sont donc tous deux en $\mathrm{g\,L^{-1}}$.

La figure 5 affiche une moyenne de $0{,}011986\ \mathrm{g\,L^{-1}}$ et un écart-type de $0{,}0012095\ \mathrm{g\,L^{-1}}$. La conversion en milligrammes par litre, puis l’arrondi à la précision de l’expérience, donnent

$$\boxed{c_{\mathrm{O_2}}\simeq(12{,}0\pm1{,}2)\ \mathrm{mg\,L^{-1}}\quad(k=1)}$$

Pour vérifier la dispersion obtenue, on peut propager au premier ordre les fluctuations indépendantes de $C_1$, $V_{\mathrm{eq}}$ et $V_0$.

$$\left(\frac{u(c)}{c}\right)^2\simeq\left(\frac{u(C_1)}{C_1}\right)^2+\left(\frac{u(V_{\mathrm{eq}})}{V_{\mathrm{eq}}}\right)^2+\left(\frac{u(V_0)}{V_0}\right)^2.$$

Les incertitudes-types relatives sont respectivement $0{,}10$, $0{,}010$ et $0{,}00040$. La dispersion relative attendue est donc d’environ $10\ \%$, dominée par la concentration du titrant. Elle correspond à $0{,}0012\ \mathrm{g\,L^{-1}}$, en accord avec la simulation.

> [!PIEGE]
> Les 10 000 tirages servent à estimer la dispersion due aux entrées incertaines. Il ne faut pas diviser l’écart-type obtenu par $\sqrt{10\,000}$ : on évaluerait alors la précision numérique de la moyenne simulée, pas l’incertitude du dosage.

## Partie III — Étude thermique de la serre

Le bilan d’énergie de la tranche vaut aussi bien pendant l’échauffement qu’à l’état stationnaire. C’est seulement dans le second cas qu’un même flux traverse toutes les sections de la paroi sans stockage d’énergie.

### III.A — Équation de diffusion à travers une paroi latérale de la serre en polycarbonate

### Q23
> [!INDICATION]
> Comparer les trois dimensions du mur. À distance des bords, deux points de même abscisse sont-ils soumis à des conditions différentes ?

#### Solution

Les grandes faces portent des conditions de température uniformes. L’épaisseur $e$ étant très petite devant $L$ et $l$, on néglige les effets de bord et les transferts par les chants. Pour un matériau homogène et des conditions initiales elles aussi uniformes dans le plan des faces, rien ne distingue deux points d’un même plan $x=\text{constante}$. La température est donc cherchée sous la forme **$T(x,t)$**. La petite épaisseur ne justifie pas de supprimer la dépendance en $x$ : les deux grandes faces peuvent être à des températures différentes.

### Q24
> [!INDICATION]
> Dresser le bilan « énergie stockée par unité de temps = puissance entrante − puissance sortante » pour la tranche, sans utiliser encore la loi de Fourier.

> [!INDICATION]
> La normale sortante n’a pas le même sens sur les deux faces de la tranche. Exprimer le bilan avec une seule composante algébrique $j$ orientée vers les $x$ croissants.

#### Solution

La tranche a pour masse $\rho S\,\mathrm dx$. Si sa température varie, son énergie interne varie au taux $\rho c S\,\mathrm dx\,\partial T/\partial t$. Il n’y a ni mouvement de matière ni apport de travail, et on ne considère pas de production de chaleur dans le matériau. Pendant le temps $\mathrm dt$, le transfert net reçu est :

$$\delta Q=S\big[j(x,t)-j(x+\mathrm dx,t)\big]\,\mathrm dt.$$

Le premier principe identifie ce transfert à la variation d’énergie interne. Au premier ordre, la différence des deux densités de flux est $-(\partial j/\partial x)\,\mathrm dx$. Après simplification par $S\,\mathrm dx\,\mathrm dt$ :

$$\boxed{\rho c\,\frac{\partial T}{\partial t}=-\frac{\partial j}{\partial x}}$$

Si $j$ décroît en allant vers la sortie de la tranche, celle-ci reçoit davantage qu’elle ne cède : le signe de l’équation prévoit bien un échauffement.

### Q25
> [!INDICATION]
> Comparer l’orientation d’un gradient au sens spontané d’un transfert thermique.

#### Solution

$\overrightarrow{\mathrm{grad}}\,T$ indique la direction dans laquelle la température augmente le plus rapidement. La conduction, au contraire, transporte de l’énergie **des régions chaudes vers les régions froides**. Avec une conductivité positive, le signe moins rend donc $\vec j$ opposé au gradient. Il n’impose pas que la composante $j$ soit toujours négative : son signe dépend du sens choisi pour l’axe.

### Q26
> [!INDICATION]
> Écrire le gradient en coordonnées cartésiennes et ne garder que les dérivées spatiales qui ne s’annulent pas dans le modèle.

#### Solution

Comme $T$ ne dépend spatialement que de $x$, le gradient est porté par $\vec e_x$. La loi de Fourier devient :

$$\boxed{\vec j(x,t)=-\lambda\,\frac{\partial T}{\partial x}(x,t)\,\vec e_x}$$

Le coefficient scalaire devant $\vec e_x$ est $j(x,t)$, exprimé en $\mathrm{W\,m^{-2}}$. Pour obtenir une puissance à travers une section, il faudra intégrer cette densité sur la section.

### Q27
> [!INDICATION]
> Remplacer le flux dans le bilan local. Quelle hypothèse sur le matériau permet de sortir $\lambda$ de la dérivée spatiale ?

#### Solution

Pour une conductivité uniforme et constante, dériver la loi de Fourier par rapport à $x$ donne $\partial j/\partial x=-\lambda\,\partial^2T/\partial x^2$. Le signe moins se compense avec celui du bilan de la tranche :

$$\frac{\partial T}{\partial t}=\frac{\lambda}{\rho c}\frac{\partial^2T}{\partial x^2}.$$

Le coefficient devant la dérivée seconde est la **diffusivité thermique** :

$$\boxed{D=\frac{\lambda}{\rho c}\quad\text{en }\mathrm{m^2\,s^{-1}}}$$

En effet, $\rho c$ est une capacité thermique volumique en $\mathrm{J\,m^{-3}\,K^{-1}}$. À conductivité donnée, plus cette capacité est grande, plus l’évolution de la température est lente.

### Q28
> [!INDICATION]
> Estimer les deux dérivées de l’équation de la chaleur en utilisant une variation de température, une distance à traverser et une durée inconnue.

#### Solution

Pour qu’une perturbation thermique se diffuse à travers la paroi, la distance pertinente est son **épaisseur**. On estime la dérivée temporelle par $\Delta T/\tau$ et la dérivée spatiale seconde par $\Delta T/e^2$. L’équation de diffusion impose alors :

$$\tau\sim\frac{e^2}{D}.$$

Les valeurs du document réponse donnent $D=0{,}2/(1{,}2\times10^3\times1674)\ \mathrm{m^2\,s^{-1}}$, soit environ $1{,}0\times10^{-7}\ \mathrm{m^2\,s^{-1}}$. En prenant $e=1{,}0\times10^{-2}\ \mathrm m$ :

$$\boxed{\tau\sim1{,}0\times10^3\ \mathrm s\ \text{soit environ }17\ \mathrm{min}}$$

> [!METHODE]
> Une durée de diffusion varie comme le carré de la distance. Doubler l’épaisseur multiplie cette durée par quatre. Il s’agit d’une échelle de temps, pas d’une date exacte à laquelle le régime serait devenu stationnaire.

### III.B — Étude du régime stationnaire

### Q29
> [!INDICATION]
> Supprimer le terme de stockage, puis déterminer les constantes d’intégration à l’aide des températures des deux faces.

#### Solution

En régime stationnaire, la dérivée temporelle de $T$ est nulle. Comme $D$ n’est pas nul, l’équation de diffusion se réduit à $\mathrm d^2T/\mathrm dx^2=0$. Sa solution est affine : $T(x)=Ax+B$. La condition en $x=0$ fixe $B=T_i$ ; celle en $x=e$ fixe $A=(T_e-T_i)/e$. Ainsi :

$$\boxed{T(x)=T_i+\frac{x}{e}(T_e-T_i)}$$

> [!PIEGE]
> Stationnaire signifie « indépendant du temps », pas « uniforme dans l’espace ». Un profil de température constant ne pourrait pas satisfaire deux températures de face différentes.

### Q30
> [!INDICATION]
> Passer de la densité de flux au flux total. Utiliser la normale indiquée par l’énoncé pour conserver le signe du résultat.

#### Solution

La dérivée spatiale du profil vaut $(T_e-T_i)/e$. La loi de Fourier fournit une densité de flux uniforme sur la section. La normale orientée vers les $x$ croissants étant $\vec e_x$, l’intégrale de flux est :

$$\phi=\int_S\vec j\cdot\vec e_x\,\mathrm dS.$$

En multipliant la composante de $\vec j$ par $S$, il vient :

$$\boxed{\phi=\lambda S\frac{T_i-T_e}{e}}$$

Pour $T_i>T_e$, le signe positif indique une puissance perdue par l’intérieur au profit de l’extérieur.

### Q31
> [!INDICATION]
> Mettre le résultat précédent sous la forme « différence de potentiel thermique = résistance × courant thermique ». Vérifier les dépendances en épaisseur et en surface.

#### Solution

La différence de température joue le rôle de la tension et le flux $\phi$ celui de l’intensité. La relation de Q30 devient $T_i-T_e=R_{\mathrm{th}}\phi$, avec :

$$\boxed{R_{\mathrm{th}}=\frac{e}{\lambda S}}$$

Cette résistance augmente avec l’épaisseur mais diminue quand la section disponible pour le transfert augmente. Numériquement, le quotient $0{,}010/(0{,}2\times30)$ donne **$R_{\mathrm{th}}\simeq1{,}7\times10^{-3}\ \mathrm{K\,W^{-1}}$**. C’est la résistance du mur de $30\ \mathrm{m^2}$, non une résistance par unité de surface.

### Q32
> [!INDICATION]
> Suivre la chaleur de l’intérieur jusqu’à l’air extérieur. Traverse-t-elle les deux résistances successivement, ou se partage-t-elle entre deux chemins ?

> [!INDICATION]
> Introduire mentalement la température de la surface extérieure du solide. En additionnant les deux chutes de température, cette température intermédiaire disparaît.

#### Solution

Soit $T_p$ la température de la face externe de la paroi. Dans le modèle complet, $T_e$ désigne la température de **l’air extérieur**. Le même flux $\Phi$ traverse le mur puis est évacué vers l’air, car aucune énergie ne s’accumule dans la paroi. Les deux chutes de température vérifient :

$$T_i-T_p=R_{\mathrm{th}}\Phi,$$

$$T_p-T_e=R_{\mathrm{cc}}\Phi.$$

Leur somme fait apparaître la résistance série. Le chauffage doit fournir une puissance égale au flux de perte, pour maintenir la température intérieure constante :

$$\boxed{P_{\mathrm{th}}=\frac{T_i-T_e}{R_{\mathrm{th}}+R_{\mathrm{cc}}}\simeq5{,}4\ \mathrm{kW}}$$

Le calcul utilise un écart de $15\ \mathrm K$ et une résistance totale d’environ $2{,}77\times10^{-3}\ \mathrm{K\,W^{-1}}$. La puissance requise est considérable pour un seul mur : environ $180\ \mathrm W$ par mètre carré. Augmenter la résistance d’isolation réduirait directement cette perte.

## Partie IV — Étude thermodynamique de la chambre froide

On commence par un bilan **sur un cycle**, pour lequel le fluide retrouve son état initial. On passera ensuite à des bilans **sur chaque organe**, pour lesquels l’enthalpie de sortie est en général différente de celle d’entrée.

### IV.A — Généralités

### Q33
> [!INDICATION]
> Identifier le changement d’état qui exige un apport thermique au fluide. De quelle enceinte provient cet apport ?

#### Solution

Pour refroidir la chambre, il faut lui extraire de la chaleur. Le fluide frigorigène l’absorbe à basse pression en se vaporisant : c’est donc **l’évaporateur qui est en contact thermique avec la chambre froide**. À l’inverse, le condenseur doit pouvoir céder de l’énergie du côté chaud.

### Q34
> [!INDICATION]
> Prendre le fluide pour système, puis raisonner sur le sens physique de chaque transfert avant de donner son signe.

#### Solution

- À l’évaporateur, l’énergie quitte la chambre et entre dans le fluide : **$Q_f>0$**.
- Au condenseur, l’énergie quitte le fluide pour la source chaude : **$Q_c<0$**.
- Il faut alimenter le compresseur pour faire fonctionner la machine ; aucune turbine ne récupère du travail à la détente : **$W>0$**.

> [!PIEGE]
> Les indices $c$ et $f$ nomment les sources, pas les signes des échanges. La chaleur reçue par la source chaude vaut $-Q_c$ avec la convention de l’énoncé.

### Q35
> [!INDICATION]
> Revenir à la définition « effet recherché sur dépense ». Pour une chambre froide, est-ce la chaleur au condenseur ou celle à l’évaporateur qui est utile ?

#### Solution

L’utilisateur cherche à retirer de l’énergie thermique à la source froide. Pour retirer $Q_f$, il doit fournir le travail $W$. Le coefficient de performance frigorifique est donc :

$$\boxed{e=\frac{Q_f}{W}}$$

C’est un rapport positif sans dimension. Pour une pompe à chaleur utilisée afin de chauffer, la grandeur utile serait au contraire la chaleur livrée à la source chaude : ce ne serait pas le même COP.

### Q36
> [!INDICATION]
> Écrire séparément les bilans d’énergie et d’entropie sur un cycle. Que deviennent les variations des fonctions d’état du fluide ?

> [!INDICATION]
> Utiliser d’abord le cas réversible pour éliminer l’échange avec la source chaude. Reprendre ensuite le signe de l’entropie créée pour comparer les performances.

#### Solution

Sur un cycle, le fluide retrouve son énergie interne et son entropie initiales. Le premier principe donne $W=-Q_c-Q_f$. Le second principe, pour des échanges avec deux sources à températures absolues constantes, s’écrit :

$$0=\frac{Q_c}{T_c}+\frac{Q_f}{T_f}+S_{\mathrm{creee}},$$

avec $S_{\mathrm{creee}}\geq0$. Dans le cas réversible, l’entropie créée est nulle, donc $-Q_c=Q_fT_c/T_f$. Il faut alors fournir le travail $W_{\mathrm{rev}}=Q_f(T_c/T_f-1)$. Le rapport de la chaleur utile à ce travail vaut :

$$\boxed{e_c=\frac{T_f}{T_c-T_f}}$$

En présence d’irréversibilités, pour le même $Q_f$, la chaleur à rejeter $-Q_c$ est plus grande. Le travail nécessaire augmente et l’efficacité diminue : **$e\leq e_c$, l’égalité étant réservée au cycle réversible**.

### Q37
> [!INDICATION]
> Le dénominateur est une différence de températures, mais le numérateur est une température absolue. Ne pas leur appliquer la même règle de conversion.

#### Solution

La température froide vaut $3+273{,}15=276{,}15\ \mathrm K$. L’écart chaud-froid vaut $45-3=42\ \mathrm K$. Le COP réversible est donc :

$$\boxed{e_c=\frac{276{,}15}{42}\simeq6{,}6}$$

Pour $1\ \mathrm J$ de travail reçu, la machine idéale pourrait extraire environ $6{,}6\ \mathrm J$ de la chambre ; elle céderait environ $7{,}6\ \mathrm J$ à la source chaude. Un COP supérieur à un ne contredit pas la conservation de l’énergie : le travail permet de **déplacer** de la chaleur.

### IV.B — Description du cycle

### Q38
> [!INDICATION]
> Avant de relier les états, placer tous les points du tableau dans les axes du diagramme des frigoristes. Regrouper ceux qui ont même pression et repérer ceux qui ont même enthalpie.

> [!INDICATION]
> Sur l’isobare haute, distinguer l’arrivée à la saturation, le changement d’état et le refroidissement du liquide. Flécher ensuite les trajets dans l’ordre du cycle.

#### Solution

L’abscisse est l’enthalpie massique $h$, l’ordonnée est la pression $P$, généralement graduée en échelle logarithmique. Les coordonnées utiles sont :

| Point | $h$ ($\mathrm{kJ\,kg^{-1}}$) | $P$ (bar) |
|---|---:|---:|
| 1 | 402 | 2,7 |
| 2 | 442 | 11,6 |
| 3 | 421 | 11,6 |
| 4 | 264 | 11,6 |
| 5 | 256 | 11,6 |
| 6 | 256 | 2,7 |
| 7 | 397 | 2,7 |

Le tracé orienté ci-dessous reprend la zone utile de la figure A. Les pointillés indiquent les bords de la cloche de saturation.

```text
P (bar, échelle logarithmique)
      ↑
 16,7 │                            ·                                  ·
 11,6 │                    5←4──────────────────←───────────────────3──←──2
  8,0 │                 ·  │                                       ·   ╱
  5,6 │             ·      ↓                                      ·  ↗
  3,9 │         ·          │                                    · ╱
  2,7 │     ·              6──────────────────→───────────────7→1
  1,9 │  ·                                                  ·
      └──────┬────────────┬───────────┬────────────┬───────────┬────────────┬→
            200          250         300          350         400          450
                                                                     h (kJ/kg)
```

- **$1\to2$ :** relier les deux points par un trajet montant vers la droite. La pression et l’enthalpie augmentent pendant cette compression isentropique de la vapeur.
- **$2\to3\to4\to5$ :** suivre l’isobare haute vers la gauche. On atteint la vapeur saturée en 3, puis le liquide saturé en 4 et le liquide sous-refroidi en 5. Le libellé « compression totale et isobare » de $3\to4$ correspond, d’après les données, à une **condensation totale**.
- **$5\to6$ :** descendre verticalement puisque la détente conserve $h$.
- **$6\to7\to1$ :** aller vers la droite sur l’isobare basse ; la vaporisation s’achève en 7 avant la surchauffe.

> [!METHODE]
> Dans un diagramme $(h,\log P)$, les isobares sont horizontales et les isenthalpes verticales. La compression adiabatique réversible suit une isentrope. La figure A ne trace pas les isentropes. La liaison montante de 1 à 2 représente donc approximativement le trajet.

### Q39
> [!INDICATION]
> Suivre le bord inférieur du cycle puis le bord supérieur dans les axes effectivement utilisés. Relier le parcours au rôle du compresseur.

#### Solution

À basse pression, le trajet va vers les enthalpies croissantes ; à haute pression, il va vers les enthalpies décroissantes. Avec $h$ croissant à droite et $P$ vers le haut, on parcourt le cycle **dans le sens trigonométrique, ou antihoraire**. La compression exige du travail et permet de transférer vers la source chaude la chaleur prélevée à la source froide : la machine fonctionne en **récepteur frigorifique**, non en moteur.

Il n’est pas nécessaire d’interpréter l’aire du tracé : ce diagramme n’est pas un diagramme pression-volume.

### Q40
> [!INDICATION]
> Les points 3 et 4 ont la même température et la même pression. Examiner ce que perd le fluide entre ces deux points et ce qu’il devient juste après 4.

#### Solution

À $45\,^\circ\mathrm C$ sur l’isobare de $11{,}6\ \mathrm{bar}$, le passage de 3 à 4 diminue fortement l’enthalpie sans modifier la température. C’est le changement d’état. **En 3**, au début de la condensation, le fluide est **vapeur saturée sèche** : $x_v=1$. **En 4**, à la fin de la condensation et avant le sous-refroidissement, il est **liquide saturé** : $x_v=0$. Ce sont les deux bords de la cloche de saturation sur l’isobare haute.

### Q41
> [!INDICATION]
> Dans la cloche, une courbe isotitre relie les états ayant la même fraction massique de vapeur. Repérer celle qui passe par 6, ou les deux qui l’encadrent.

> [!INDICATION]
> Si seules les enthalpies sont disponibles, utiliser les deux états de saturation situés sur la même isobare que le mélange.

#### Solution

Le point 6 est le mélange liquide-vapeur obtenu par détente du liquide. À $2{,}7\ \mathrm{bar}$ et $256\ \mathrm{kJ\,kg^{-1}}$, il est au voisinage de l’isotitre $x_v=0{,}30$ sur la figure A.

$$\boxed{x_{v,6}\simeq0{,}30}$$

On peut contrôler cette lecture par l’additivité de l’enthalpie. Si $h_\ell$ et $h_v$ sont les enthalpies du liquide et de la vapeur saturés **à cette même pression**, on a

$$h_6=(1-x_{v,6})h_\ell+x_{v,6}h_v.$$

Sur l’isobare basse, le bord liquide de la cloche donne $h_\ell\simeq197\ \mathrm{kJ\,kg^{-1}}$. Le bord vapeur correspond au point 7, où $h_v=397\ \mathrm{kJ\,kg^{-1}}$. La relation précédente donne

$$x_{v,6}=\frac{h_6-h_\ell}{h_v-h_\ell}\simeq\frac{256-197}{397-197}.$$

On retrouve un titre d’environ $0{,}295$, cohérent avec la lecture de l’isotitre.

> [!PIEGE]
> Le point 4 est bien un liquide saturé, mais à **haute** pression. Son enthalpie ne peut pas servir de borne liquide pour un mélange à basse pression.

### Q42
> [!INDICATION]
> Choisir pour système ouvert un seul organe de la machine. Quelle fonction d’état inclut déjà le travail des forces de pression nécessaire à l’entrée et à la sortie du fluide ?

#### Solution

En régime stationnaire à un flux entrant et un flux sortant, le premier principe rapporte les échanges à l’unité de masse de fluide qui traverse l’organe. Le travail d’écoulement est incorporé à l’enthalpie. Une fois négligées les variations d’énergies cinétique et potentielle de pesanteur, il reste :

$$\boxed{h_{\mathrm{sortie}}-h_{\mathrm{entree}}=q+w_i}$$

$q$ désigne la chaleur massique reçue et $w_i$ le travail massique indiqué reçu, par exemple par l’intermédiaire de l’arbre d’un compresseur. On peut multiplier toute l’égalité par $D_m$ pour obtenir un bilan de puissances.

### Q43
> [!INDICATION]
> Repérer l’entrée du côté froid juste après le détendeur et la sortie juste avant le compresseur. Y a-t-il du travail d’arbre dans cet échangeur ?

#### Solution

Le côté froid va de 6 à 1 : le mélange achève de se vaporiser en 7, puis la vapeur est surchauffée. Il n’y a pas de travail indiqué dans l’évaporateur. Le premier principe de Q42 se réduit à $q_f=h_1-h_6$, soit, avec les enthalpies du tableau :

$$\boxed{q_f=402-256=+146\ \mathrm{kJ\,kg^{-1}}}$$

Le fluide reçoit bien de la chaleur. S’arrêter au point 7 ne compterait que $141\ \mathrm{kJ\,kg^{-1}}$ et omettrait la surchauffe du côté froid.

### Q44
> [!INDICATION]
> Faire le bilan sur tout l’échangeur haute pression, du refoulement du compresseur à l’entrée du détendeur, pas seulement sur la partie diphasée.

#### Solution

Dans le condenseur, le fluide passe de 2 à 5 sans travail indiqué. Il se refroidit d’abord à l’état vapeur, se condense, puis se sous-refroidit à l’état liquide. Toute la variation d’enthalpie correspond à la chaleur algébriquement reçue :

$$\boxed{q_c=h_5-h_2=256-442=-186\ \mathrm{kJ\,kg^{-1}}}$$

La chaleur **livrée à l’extérieur** par kilogramme vaut donc $+186\ \mathrm{kJ\,kg^{-1}}$ ; c’est son opposé qui est demandé du point de vue du fluide.

### Q45
> [!INDICATION]
> Appliquer le premier principe entre les deux points encadrant le compresseur. Quelle contribution disparaît du fait de l’adiabaticité ?

#### Solution

L’entrée est l’état 1 et la sortie l’état 2. Comme la compression est adiabatique, $q_{1\to2}=0$. Le travail indiqué explique à lui seul l’augmentation d’enthalpie massique :

$$\boxed{w_i=h_2-h_1=442-402=+40\ \mathrm{kJ\,kg^{-1}}}$$

La réversibilité a servi à tracer une isentrope en Q38. Pour déduire ici le travail des deux enthalpies connues, c’est l’adiabaticité qui importe.

### Q46
> [!INDICATION]
> Reprendre la définition de Q35 avec des échanges massiques. Contrôler le résultat à l’aide du bilan sur le cycle et de la borne de Carnot.

#### Solution

Le seul travail reçu est celui du compresseur : le détendeur est un organe de laminage sans récupération de travail. La chaleur utile est celle prélevée du côté froid. Les deux grandeurs étant rapportées au kilogramme de fluide, on peut directement en prendre le rapport :

$$\boxed{e=\frac{q_f}{w_i}=\frac{146}{40}=3{,}65}$$

Deux vérifications indépendantes sont possibles. D’abord, $146-186+40=0$ : le bilan énergétique sur un cycle est fermé. Ensuite, le COP obtenu est positif et inférieur au COP réversible d’environ $6{,}6$.

### Q47
> [!INDICATION]
> La quantité de Q43 est en kilojoules par kilogramme. Quel facteur du tableau la convertit en kilojoules par seconde ?

#### Solution

Chaque kilogramme passant par l’évaporateur extrait $q_f$ de la chambre. Comme le débit est de $0{,}16\ \mathrm{kg\,s^{-1}}$, la puissance frigorifique, comptée positivement comme puissance extraite, vaut :

$$P_{\mathrm{th},f}=D_mq_f.$$

Le produit $0{,}16\times146$ vaut $23{,}36$ en $\mathrm{kJ\,s^{-1}}$, soit :

$$\boxed{P_{\mathrm{th},f}\simeq23\ \mathrm{kW}}$$

À titre de contrôle, la puissance mécanique reçue par le fluide est $0{,}16\times40=6{,}4\ \mathrm{kW}$. Le rapport de la puissance frigorifique à cette puissance mécanique redonne le COP.

## Bilan

- **Choisir l’échelle du bilan.** Dans la conduite comme dans les organes frigorifiques, un bilan par kilogramme devient un bilan de puissance par multiplication par le **débit massique**.
- **Lire un diagramme E-pH dans deux directions.** Une verticale renseigne sur l’oxydation ; pour discuter la stabilité dans l’eau, il faut en plus vérifier le recouvrement avec la bande de l’eau. Dans le dosage, compter les électrons permet de retrouver le facteur quatre sans le mémoriser.
- **Distinguer estimation et dispersion.** Une simulation Monte-Carlo propage les incertitudes d’entrée ; son écart-type estime l’incertitude du résultat. Ici, améliorer la connaissance de $C_1$ serait plus efficace qu’affiner encore la mesure de $V_0$.
- **Séparer stockage et transfert.** La diffusivité fixe une durée de mise en régime ; la résistance thermique fixe la puissance perdue une fois le régime stationnaire établi.
- **Vérifier le cycle par deux principes.** L’énergie impose que la chaleur rejetée égale la somme de la chaleur extraite et du travail reçu. Le second principe impose une borne supérieure au COP. Ces contrôles détectent respectivement une erreur de signe ou de choix d’états, et une performance physiquement impossible.
