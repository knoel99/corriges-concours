# Bac général Terminale — Physique-chimie (spécialité) — jour 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1ad93b33ebf9eecddc3946a34fe63707615b0c89#diff-805239472d2798f4c3bb884406b751e591a42554b05ef213a9492c808e793d0b) |

## Présentation du sujet

L’épreuve de 3 h 30 comporte trois exercices indépendants. Le premier étudie l’observation des anneaux de Saturne avec une lunette et la révolution de Titan. Le deuxième compare trois protocoles de synthèse de l’arôme de banane. Le troisième vérifie par spectrophotométrie la masse d’aspirine annoncée sur la notice d’un médicament. L’annexe de l’exercice 1 est à rendre avec la copie.

## Exercice 1 — À la découverte de Saturne (11 points)

### 1. Observation de Saturne par Huygens

### Q1

#### Solution

Une lunette afocale **donne d’un objet à l’infini une image à l’infini**. Un faisceau de rayons parallèles à l’entrée ressort sous la forme d’un faisceau de rayons parallèles.

### Q2

#### Solution

Pour que l’oculaire donne une image à l’infini, l’image formée par l’objectif doit se trouver dans le plan focal objet de l’oculaire. Sur l’axe, on place donc **$F_2$ sur $F'_1$**. Le foyer image **$F'_2$ est le symétrique de $F_2$ par rapport à $O_2$**, du côté de la sortie.

### Q3

#### Solution

Prolonger tout droit le rayon incident qui passe par $O_1$. Son intersection avec la perpendiculaire à l’axe menée par $F'_1$ donne $B_1$. Placer $A_1$ sur l’axe en $F'_1$, puis tracer le segment $A_1B_1$.

À partir de son point d’incidence sur $L_1$, diriger le second rayon vers $B_1$. Prolonger les deux rayons au-delà de $B_1$ jusqu’à $L_2$.

Le rayon auxiliaire issu de $B_1$ et passant par $O_2$ traverse l’oculaire sans déviation. De chacun des deux points d’incidence sur $L_2$, tracer vers la sortie un rayon **parallèle à la droite $(B_1O_2)$**.

### Q4

#### Solution

L’objectif est enfoncé de $\ell$ dans le tube. La séparation entre les lentilles vaut donc

$$
O_1O_2=L-\ell
$$

$$
O_1O_2=336\,\mathrm{cm}
$$

Pour une lunette afocale à deux lentilles convergentes, la coïncidence des foyers exige une séparation égale à la somme des distances focales.

$$
f'_1+f'_2=336\,\mathrm{cm}
$$

Les deux valeurs coïncident à la précision des données. **La lunette peut être considérée comme afocale.**

### Q5

#### Solution

Placer **$\theta'$ au point $O_2$, entre l’axe optique orienté vers la sortie et le prolongement du rayon auxiliaire $B_1O_2$**. Ce rayon donne la direction des deux rayons émergents issus de $B$.

### Q6

#### Solution

Le grossissement est le rapport de l’angle apparent à travers la lunette à l’angle apparent à l’œil nu. Les angles sont pris en valeur absolue.

$$
\boxed{G_{\mathrm{Huy}}=\frac{\theta'}{\theta}}
$$

### Q7

#### Solution

Dans les triangles rectangles $O_1A_1B_1$ et $O_2A_1B_1$, la hauteur commune est $A_1B_1$. On a $O_1A_1=f'_1$ et $O_2A_1=f'_2$.

$$
\tan\theta=\frac{A_1B_1}{f'_1}
$$

$$
\tan\theta'=\frac{A_1B_1}{f'_2}
$$

Dans l’approximation des petits angles, le rapport des angles est celui de leurs tangentes.

$$
\boxed{G_{\mathrm{Huy}}=\frac{f'_1}{f'_2}}
$$

### Q8

#### Solution

$$
G_{\mathrm{Huy}}=\frac{329\,\mathrm{cm}}{7{,}0\,\mathrm{cm}}
$$

$$
\boxed{G_{\mathrm{Huy}}=47}
$$

### Q9

#### Solution

Dans l’approximation des petits angles, la figure 5 donne

$$
\theta\simeq\frac{D_{A-B}}{D_{\mathrm{T-S}}}
$$

$$
\theta\simeq2{,}23\times10^{-5}\,\mathrm{rad}
$$

$$
\theta'=G_{\mathrm{Huy}}\theta
$$

$$
\theta'\simeq1{,}0\times10^{-3}\,\mathrm{rad}
$$

Cet angle dépasse le seuil de l’œil de $3{,}0\times10^{-4}\,\mathrm{rad}$. **Huygens peut distinguer la surface de Saturne de son premier anneau avec sa lunette selon le critère visuel.**

### 2. Prise en compte de la diffraction dans l’observation astronomique

### Q10

#### Solution

On compare l’écart angulaire $\theta$ vu depuis la Terre aux limites de diffraction des deux objectifs. Pour un diamètre $a$, la limite à $\lambda=550\,\mathrm{nm}$ s’obtient par

$$
\theta_{\mathrm{diff}}=1{,}22\frac{\lambda}{a}
$$

$$
\theta_{\mathrm{diff,Gal}}\simeq2{,}31\times10^{-5}\,\mathrm{rad}
$$

$$
\theta_{\mathrm{diff,Huy}}\simeq1{,}32\times10^{-5}\,\mathrm{rad}
$$

L’écart $\theta$ vaut environ $2{,}23\times10^{-5}\,\mathrm{rad}$. Il est inférieur à la limite de Galilée et supérieur à celle de Huygens. Le grossissement de Galilée suffirait de justesse pour le seuil de l’œil, puisque $G_{\mathrm{Gal}}\theta\simeq3{,}1\times10^{-4}\,\mathrm{rad}$. **Avec les diamètres et la longueur d’onde retenus, la diffraction empêche Galilée de séparer la planète du premier anneau. La lunette de Huygens satisfait les critères de diffraction et de résolution de l’œil.**

### 3. Découverte de Titan par Huygens

### Q11

#### Solution

Les couples d’observations du 25 mars et du 10 avril, du 3 et du 19 avril, puis du 13 et du 29 avril donnent les mêmes positions à **16 jours d’intervalle**. Huygens en déduit une période proche de 16 jours. Diviser l’orbite en **16 parts égales** permet de représenter l’avancée de Titan d’une part environ par jour.

### Q12

#### Solution

La force gravitationnelle est attractive. Elle est dirigée de Titan vers le centre $S$ de Saturne, dans le sens de $\vec u_n$.

$$
\boxed{\vec F_{\mathrm{S}\to\mathrm{T}}=\frac{G M_{\mathrm S}M_{\mathrm T}}{R^2}\,\vec u_n}
$$

### Q13

#### Solution

Dans le référentiel saturnocentrique supposé galiléen, on modélise l’action sur Titan par la seule force gravitationnelle de Saturne. La deuxième loi de Newton donne

$$
M_{\mathrm T}\vec a=\vec F_{\mathrm{S}\to\mathrm{T}}
$$

Pour une trajectoire circulaire, l’accélération dans le repère de Frenet s’écrit

$$
\vec a=\frac{\mathrm dv}{\mathrm dt}\,\vec u_t+\frac{v^2}{R}\,\vec u_n
$$

La force a une composante tangentielle nulle.

$$
\frac{\mathrm dv}{\mathrm dt}=0
$$

**Le mouvement est donc circulaire uniforme.** La projection suivant $\vec u_n$, après simplification par $M_{\mathrm T}$, donne

$$
\frac{v^2}{R}=\frac{G M_{\mathrm S}}{R^2}
$$

$$
\boxed{v=\sqrt{\frac{G M_{\mathrm S}}{R}}}
$$

### Q14

#### Solution

En une période, Titan parcourt la circonférence de rayon $R$ à la vitesse $v$.

$$
T_{\mathrm{Kep}}=\frac{2\pi R}{v}
$$

$$
\boxed{T_{\mathrm{Kep}}=2\pi\sqrt{\frac{R^3}{G M_{\mathrm S}}}}
$$

Avec $R=1{,}22\times10^9\,\mathrm m$, on obtient

$$
T_{\mathrm{Kep}}\simeq1{,}38\times10^6\,\mathrm s
$$

$$
T_{\mathrm{Kep}}\simeq15{,}9\,\mathrm j
$$

La période donnée par Huygens, 15 jours, 23 heures et 13 minutes, vaut environ $15{,}97\,\mathrm j$. Les valeurs diffèrent d’environ $0{,}3\,\%$ en conservant les chiffres intermédiaires. **Le modèle est en bon accord avec la mesure historique.**

## Exercice 2 — Synthèse de l’arôme de banane (5 points)

### 1. Identification des espèces mises en jeu dans la réaction

### Q1

#### Solution

Les points représentent les sommets et les extrémités carbonés des formules topologiques.

```text
3-méthylbutan-1-ol

●       ●
 ╲     ╱ ╲
  ●───●   OH
  │
  ●

Acide éthanoïque

    O
    ║
●───●─OH

Éthanoate de 3-méthylbutyle

    O
    ║   ●       ●
    ║  ╱ ╲     ╱
●───●─O   ●───●
              │
              ●
```

| Espèce | Groupe à entourer | Famille |
|---|---|---|
| 3-méthylbutan-1-ol | Hydroxyle $\mathrm{-OH}$ | **Alcool** |
| Acide éthanoïque | Carboxyle $\mathrm{-C(=O)-OH}$ | **Acide carboxylique** |
| Éthanoate de 3-méthylbutyle | Groupe ester $\mathrm{-C(=O)-O-}$ | **Ester** |

### Q2

#### Solution

Les réactifs contiennent au total sept atomes de carbone, seize d’hydrogène et trois d’oxygène. L’ester contient sept atomes de carbone, quatorze d’hydrogène et deux d’oxygène. Par conservation des atomes, le produit $P$ contient donc deux atomes d’hydrogène et un d’oxygène.

$$
\mathrm{C_5H_{12}O}+\mathrm{C_2H_4O_2}\rightleftharpoons\mathrm{C_7H_{14}O_2}+\mathrm{H_2O}
$$

**Le produit $P$ est l’eau.**

### Q3

#### Solution

Les deux spectres présentent une bande intense et fine dans la zone de la liaison $\mathrm{C{=}O}$, vers $1\,700\,\mathrm{cm^{-1}}$.

Dans le spectre A, la large bande autour de $3\,000\,\mathrm{cm^{-1}}$ s’étend jusqu’à environ $3\,500\,\mathrm{cm^{-1}}$. Elle recouvre donc une partie du domaine indiqué pour la liaison $\mathrm{O-H}$ de l’acide, de $3\,200$ à $3\,700\,\mathrm{cm^{-1}}$.

Dans le spectre B, on ne voit près de $3\,000\,\mathrm{cm^{-1}}$ que les bandes plus étroites des liaisons $\mathrm{C-H}$.

**Le spectre A est celui de l’acide éthanoïque. Le spectre B est celui de l’éthanoate de 3-méthylbutyle.**

### 2. Comparaison de protocoles de synthèse

### Q4

#### Solution

L’**étape 2 est la transformation chimique** par chauffage à reflux. L’**étape 3 est l’isolement de l’ester**, par lavages, séparation des phases et séchage de la phase organique.

### Q5

#### Solution

Un **catalyseur accélère une transformation chimique**. Il est régénéré au cours du mécanisme et sa consommation nette est nulle dans le bilan global.

### Q6

#### Solution

**Le chauffage accélère la réaction d’estérification.** Dans le montage à reflux, les vapeurs se condensent dans le réfrigérant puis retombent dans le ballon. Cela limite les pertes de matière par évaporation.

### Q7

#### Solution

L’ion hydrogénocarbonate capte un proton de l’acide éthanoïque résiduel. La réaction libère du dioxyde de carbone.

$$
\mathrm{CH_3COOH}+\mathrm{HCO_3^-}\longrightarrow\mathrm{CH_3COO^-}+\mathrm{CO_2}+\mathrm{H_2O}
$$

**Le dégagement gazeux est du $\mathrm{CO_2}$.** Les ions éthanoate passent dans la phase aqueuse. Le lavage permet ainsi d’éliminer l’acide restant de la phase organique.

### Q8

#### Solution

Pour chaque liquide pur, on utilise sa densité $d$, son volume $V$ et sa masse molaire $M$. La masse volumique de l’eau vaut environ $1{,}00\,\mathrm{g\,mL^{-1}}$.

$$
n_0=\frac{d\,\rho_{\mathrm{eau}}V}{M}
$$

$$
n_{0,\mathrm{alcool}}\simeq0{,}202\,\mathrm{mol}
$$

$$
n_{0,\mathrm{acide}}\simeq0{,}263\,\mathrm{mol}
$$

Les réactifs ont le même coefficient stœchiométrique. **Le 3-méthylbutan-1-ol est donc le réactif limitant.** Une mole d’alcool peut former une mole d’ester.

$$
m_{\mathrm{th}}=n_{0,\mathrm{alcool}}M_{\mathrm{ester}}
$$

$$
m_{\mathrm{th}}\simeq26{,}3\,\mathrm{g}
$$

On rapporte la masse d’ester obtenue, $m_B=19{,}7\,\mathrm g$, à cette masse maximale.

$$
\eta_A=\frac{m_B}{m_{\mathrm{th}}}
$$

$$
\boxed{\eta_A\simeq75\,\%}
$$

### Q9

#### Solution

$$
E_B=P\Delta t
$$

$$
\boxed{E_B=2{,}4\times10^4\,\mathrm{J}}
$$

Le chauffage par micro-ondes pendant $30\,\mathrm{s}$ à $800\,\mathrm W$ demande environ **17 fois moins d’énergie** que l’étape de chauffage des protocoles A et C, donnée à $4{,}1\times10^5\,\mathrm J$.

### Q10

#### Solution

**Le protocole B répond le mieux aux critères de chimie verte présentés.** Son chauffage consomme le moins d’énergie et son rendement de $87\,\%$ est le plus élevé, devant ceux de C ($85\,\%$) et de A (environ $75\,\%$). Le protocole B évite l’ajout de cyclohexane, solvant inflammable et dangereux pour le milieu aquatique utilisé dans C. Les trois protocoles profitent de la catalyse acide.

## Exercice 3 — Une formulation de l’aspirine (4 points)

### Q1

#### Solution

Le groupe carboxyle de l’acide acétylsalicylique cède son proton. La formule semi-développée de l’ion montre **le groupe carboxylate et le groupe acétoxy sur deux carbones voisins du cycle benzénique**, en positions ortho.

```text
               C(=O)–O⁻
               │
               C
             ╱   ╲
           CH  ○  C─O─C(=O)─CH₃
           │      │
           CH     CH
             ╲   ╱
               CH
```

### Q2

#### Solution

La DL-lysine porte un groupe carboxyle $\mathrm{-COOH}$ et un groupe amino $\mathrm{-NH_2}$ sur le carbone adjacent au carboxyle. Elle appartient donc à la **famille des acides aminés**. Elle porte aussi un groupe amino en bout de chaîne.

### Q3

#### Solution

À $\mathrm{pH}=5{,}0$, le pH dépasse le $\mathrm{p}K_{\mathrm a}$ de $3{,}5$ du couple. **L’ion acétylsalicylate prédomine** sur l’acide acétylsalicylique.

Pour la DL-lysine, le pH se situe entre $2{,}2$ et $9{,}2$. **La forme majoritaire est le cation $\mathrm{H_3N^+-(CH_2)_4-CH(NH_3^+)-COO^-}$**, de charge totale $+1$.

### Q4

#### Solution

Les ions $\mathrm{H_3O^+}$ apportés par l’acide fort protonent l’ion acétylsalicylate. Ils peuvent aussi protoner le carboxylate $\mathrm{-COO^-}$ de la forme majoritaire de la DL-lysine. Les deux $\mathrm{p}K_{\mathrm a}$ sont proches ($3{,}5$ et $2{,}2$), si bien que les deux protonations se chevauchent. **Le volume de titrant dépend des deux espèces basiques**, ce qui empêche une détermination directe de la quantité d’ions acétylsalicylate.

### Q5

#### Solution

Sur la figure 2, le maximum d’absorbance se situe vers **$\lambda=530\,\mathrm{nm}$**. On choisit cette longueur d’onde pour que la mesure soit sensible à la concentration.

La zone la plus absorbée est verte. D’après le cercle chromatique fourni, sa couleur complémentaire est le rouge. **La solution apparaît rouge.**

### Q6

#### Solution

Les points de la figure 3 suivent approximativement une droite passant par l’origine. À l’absorbance $A=0{,}80$, la droite d’étalonnage donne pour la solution S

$$
c_B\simeq1{,}04\times10^{-3}\,\mathrm{mol\,L^{-1}}
$$

Les transformations sont totales et de stœchiométrie un pour un. La quantité $c_BV_3$ de l’espèce B dans S est la quantité de salicylate contenue dans le prélèvement $V_2$. La quantité initiale d’aspirine dans le sachet s’obtient en remontant au volume $V_1$.

$$
n_{\mathrm{sachet}}=c_BV_3\frac{V_1}{V_2}
$$

$$
n_{\mathrm{sachet}}\simeq2{,}6\times10^{-3}\,\mathrm{mol}
$$

Avec la masse molaire de l’acide acétylsalicylique, $M_{\mathrm{AH}}=180{,}2\,\mathrm{g\,mol^{-1}}$, on en déduit

$$
m_{\mathrm{exp}}=n_{\mathrm{sachet}}M_{\mathrm{AH}}
$$

$$
m_{\mathrm{exp}}\simeq4{,}7\times10^2\,\mathrm{mg}
$$

L’écart à la masse annoncée $m_{\mathrm{ref}}=500\,\mathrm{mg}$, rapporté à l’incertitude-type $u(m)=30\,\mathrm{mg}$, vaut

$$
z=\frac{|m_{\mathrm{exp}}-m_{\mathrm{ref}}|}{u(m)}
$$

$$
z\simeq1
$$

Cet écart normalisé est inférieur au seuil usuel de 2. **La masse mesurée est compatible avec les $500\,\mathrm{mg}$ annoncés.**

## Bilan

La lunette de Huygens permet de distinguer les anneaux dans les conditions du modèle. La gravitation conduit à une période de Titan proche de celle relevée au XVIIe siècle. Le chauffage par micro-ondes offre le meilleur compromis de rendement, de dépense énergétique et d’usage de solvant parmi les trois synthèses. L’étalonnage donne une masse équivalente d’aspirine compatible avec la notice.
