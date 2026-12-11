# Bac technologique STL — Mathématiques (mars) — Polynésie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve d'enseignement de spécialité « Physique-chimie et mathématiques » du baccalauréat technologique, série Sciences et technologies de laboratoire (STL), session 2023, Polynésie (mars), épreuve 23-TLPCMAPO1 : durée 3 h, coefficient 16, calculatrice à mode examen actif autorisée. Le libellé « Mathématiques » du registre désigne cette épreuve commune ; les quatre exercices sont corrigés en entier. La physique-chimie compte pour 14/20 points et les mathématiques pour 6/20.

- **Exercice 1** (4 points, physique-chimie et mathématiques) — chute verticale d'une bille de plomb dans une huile alimentaire : lecture de la figure 1, deuxième loi de Newton, équation différentielle $y' = -27{,}7y + 9{,}81$, ensemble des solutions, condition initiale, limite et analyse du modèle ;
- **Exercice 2** (6 points, physique-chimie) — silicium : géométrie VSEPR et chiralité du trichlorosilane, groupes caractéristiques et configuration absolue de la molécule A (règles de Cahn, Ingold et Prelog), puis cellule photovoltaïque (source réelle de tension, puissance maximale, programme Python, rendement) ;
- **Exercice 3** (4 points, mathématiques) — étude de $f(x) = x\,e^{0{,}02x} - 10\,000$ : limite, dérivée, sens de variation, affirmation à juger, choix d'un algorithme Python ;
- **Exercice 4** (6 points, physique-chimie) — piles : pile Daniell (polarité, demi-équations, pont salin, réactif limitant, capacité), pile alcaline Power+ (durée de fonctionnement, capacité), alimentation et performances d'une voiture télécommandée.

**34 questions** au total, numérotées Q1 à Q34 dans la continuité du sujet. Les données des figures (figure 1, caractéristique $U(I)$, puissance $P(U)$, courbe $I(t)$) ont été lues sur le sujet PDF ; les lectures graphiques sont données avec leur précision de lecture.

## Exercice 1 — Chute verticale dans un fluide visqueux

### Q1

#### Solution

En chute libre, la bille ne serait soumise qu'à son poids et sa vitesse vérifierait $v(t) = g\,t$ : elle croîtrait indéfiniment, proportionnellement au temps. Or la figure 1 montre que la vitesse augmente d'abord, puis se stabilise : à partir de $t \approx 0{,}15$ s, les points s'alignent sur un plateau horizontal (régime permanent). La vitesse cesse donc d'augmenter, ce qui exclut la chute libre : le fluide exerce une force de frottement qui compense progressivement le poids.

### Q2

#### Solution

En régime permanent, la vitesse est constante : on lit l'ordonnée du plateau de la figure 1.

$$\boxed{v_{\text{lim}} \approx 0{,}27\ \mathrm{m\cdot s^{-1}}}$$

Lecture graphique : les points du plateau sont compris entre 0,25 et 0,29 m·s⁻¹, soit un ordre de grandeur de $3\times 10^{-1}$ m·s⁻¹.

### Q3

#### Solution

Dans le référentiel du laboratoire supposé galiléen, le système {bille} de masse $m$ est soumis à deux forces : son poids $\vec{P} = m\vec{g}$ et la force de frottement fluide $\vec{f} = -6\pi\eta r\,\vec{v}$. La deuxième loi de Newton s'écrit :

$$m\,\vec{a} = \vec{P} + \vec{f}$$

soit, en explicitant les forces :

$$m\,\vec{a} = m\,\vec{g} - 6\pi\eta r\,\vec{v}$$

### Q4

#### Solution

L'axe $(Oy)$ est vertical descendant, donc $\vec{g} = g\,\vec{u_y}$ et $\vec{v} = v(t)\,\vec{u_y}$. L'accélération est $\vec{a} = \frac{\mathrm{d}v}{\mathrm{d}t}\,\vec{u_y}$. La projection de la relation de la question 3 sur $(Oy)$ donne :

$$m\,\frac{\mathrm{d}v}{\mathrm{d}t} = m\,g - 6\pi\eta r\,v$$

En divisant les deux membres par $m$ (non nul), on obtient :

$$\frac{\mathrm{d}v}{\mathrm{d}t} = -\frac{6\pi\eta r}{m}\,v + g$$

c'est-à-dire l'égalité demandée, le coefficient $\frac{6\pi\eta r}{m}$ étant positif.

### Q5

#### Solution

L'équation $(E)$ s'écrit $y' = -27{,}7\,y + 9{,}81$. L'équation homogène $y' = -27{,}7\,y$ a pour solutions $y_h(t) = C\,e^{-27{,}7t}$, avec $C$ réel quelconque. Une solution particulière constante $y_p$ vérifie $0 = -27{,}7\,y_p + 9{,}81$, soit $y_p = \frac{9{,}81}{27{,}7}$. L'ensemble des solutions de $(E)$ est donc :

$$\boxed{y(t) = C\,e^{-27{,}7t} + \frac{9{,}81}{27{,}7}}$$

avec $C \in \mathbb{R}$.

### Q6

#### Solution

La condition $v(0) = 0$ impose $C + \frac{9{,}81}{27{,}7} = 0$, soit $C = -\frac{9{,}81}{27{,}7}$. L'unique solution vérifiant cette condition initiale est donc :

$$\boxed{v(t) = \frac{9{,}81}{27{,}7}\left(1 - e^{-27{,}7t}\right)}$$

On vérifie : $v(0) = \frac{9{,}81}{27{,}7}(1 - 1) = 0$, et la dérivée $v'(t) = 9{,}81\,e^{-27{,}7t}$ redonne bien $v' = -27{,}7\,v + 9{,}81$.

### Q7

#### Solution

Comme $27{,}7 > 0$, on a $\lim_{t\to+\infty} e^{-27{,}7t} = 0$, donc :

$$\boxed{\lim_{t\to+\infty} v(t) = \frac{9{,}81}{27{,}7} \approx 0{,}354\ \mathrm{m\cdot s^{-1}}}$$

### Q8

#### Solution

La limite du modèle vaut $0{,}354$ m·s⁻¹ et l'estimation graphique $0{,}27$ m·s⁻¹ : les deux valeurs sont du même ordre de grandeur (quelques $10^{-1}$ m·s⁻¹), le modèle est donc cohérent avec l'expérience.

L'écart (environ 30 %) s'explique par deux causes :

- **la poussée d'Archimède est négligée** dans le bilan des forces : le fluide exerce aussi une poussée verticale ascendante, qui diminue le poids apparent de la bille et donc la vitesse limite réelle ;
- **la viscosité retenue est une valeur conventionnelle** ($\eta = 80$ mPa·s), alors que l'huile réelle a une viscosité comprise entre 60 et 100 mPa·s. Comme $v_{\text{lim}} = \frac{mg}{6\pi\eta r}$ varie comme $1/\eta$, une huile de viscosité voisine de 100 mPa·s donnerait $v_{\text{lim}} \approx 0{,}28$ m·s⁻¹, très proche de la lecture graphique.

## Exercice 2 — Le silicium dans les molécules organiques et dans les panneaux photovoltaïques

### Q9

#### Solution

Dans la molécule de trichlorosilane $\mathrm{SiHCl_3}$, l'atome de silicium est lié à quatre atomes (un H et trois Cl) par quatre doublets liants, et ne porte aucun doublet non liant. Selon la théorie VSEPR, un atome central entouré de quatre doublets liants et de zéro doublet non liant (type $\mathrm{AX_4}$) impose une géométrie **tétraédrique**, avec des angles de liaison voisins de 109,5°.

C'est exactement la géométrie courante d'un atome de carbone tétrasubstitué dans les molécules organiques (carbone $sp^3$, comme dans le méthane) : la géométrie autour du silicium est donc **identique** à celle d'un carbone tétraédrique.

### Q10

#### Solution

Une molécule est chirale si elle n'est pas superposable à son image dans un miroir. Ici, l'atome de silicium porte **trois atomes de chlore identiques** : il ne peut donc pas être un centre stéréogène. La molécule possède de plus des plans de symétrie (tout plan contenant l'axe Si–H et un atome de chlore échange les deux autres). La molécule de trichlorosilane est donc **achirale**.

### Q11

#### Solution

La molécule A comporte notamment :

- le groupe **hydroxyle** $\mathrm{-OH}$, porté par le carbone terminal de gauche ($\mathrm{HO{-}CH_2{-}}$) : fonction **alcool** (alcool primaire) ;
- le groupe **carbonyle** $\mathrm{C{=}O}$, dans la chaîne de droite ($\mathrm{-CH_2{-}C({=}O){-}CH_3}$) : fonction **cétone**.

### Q12

#### Solution

Un atome de carbone asymétrique est un atome de carbone **tétraédrique** (lié à quatre atomes) qui porte **quatre groupes d'atomes tous différents**. Il constitue alors un centre stéréogène : l'échange de deux de ses substituants donne une molécule non superposable à la première (son énantiomère).

### Q13

#### Solution

Règles de Cahn, Ingold et Prelog : on classe les quatre groupes selon le **numéro atomique décroissant de l'atome directement lié** au silicium ; en cas d'égalité, on passe à la couche d'atomes suivante (les liaisons multiples comptant double).

Les quatre groupes portés par Si dans la molécule A sont : $\mathrm{-O{-}CH_2{-}C({=}O){-}CH_3}$ (liaison par un O), $\mathrm{-CH_2OH}$ (liaison par un C qui porte O, H, H), $\mathrm{-CH_2CH_3}$ (liaison par un C qui porte C, H, H) et $\mathrm{-CH_3}$ (liaison par un C qui porte H, H, H). D'où le classement par priorité décroissante :

1. $\mathrm{-O{-}CH_2{-}C({=}O){-}CH_3}$ : atome lié O ($Z = 8$) ;
2. $\mathrm{-CH_2OH}$ : C lié à (O, H, H) ;
3. $\mathrm{-CH_2CH_3}$ : C lié à (C, H, H) ;
4. $\mathrm{-CH_3}$ : C lié à (H, H, H).

$$\boxed{1 > 2 > 3 > 4}$$

### Q14

#### Solution

On applique la méthode utilisée pour un atome de carbone asymétrique. Dans la représentation de Cram, le groupe de priorité 4 ($\mathrm{-CH_3}$) est en **pointillé**, donc dirigé vers l'arrière : la configuration se lit directement sur la projection des trois autres groupes.

Les groupes 1, 2 et 3 se projettent respectivement à droite, à gauche et en bas à gauche (en avant). En parcourant $1 \to 2 \to 3$, on tourne dans le sens **antihoraire** ; le groupe 4 étant vers l'arrière, la configuration absolue de l'atome de silicium est :

$$\boxed{S}$$

### Q15

#### Solution

La caractéristique tension-intensité du panneau montre que la tension $U$ **diminue fortement quand l'intensité $I$ augmente** : elle passe d'environ 2,17 V à très faible intensité à 0,11 V pour $I = 0{,}536$ A. Une source idéale de tension délivrerait une tension constante, indépendante de l'intensité débitée. La tension dépendant de l'intensité, le panneau solaire se comporte comme une source réelle, avec une résistance interne non nulle : ce n'est pas une source idéale de tension.

### Q16

#### Solution

La puissance délivrée est $P_e = U \times I$. En calculant ce produit pour chaque couple de mesures, le maximum est atteint pour :

$$U \approx 1{,}61\ \mathrm{V}$$

$$I \approx 0{,}496\ \mathrm{A}$$

soit :

$$\boxed{P_e \approx 0{,}80\ \mathrm{W}}$$

C'est bien le point le plus haut de la courbe $P(U)$ (environ 0,8 W vers $U \approx 1{,}6$ V). Les valeurs voisines donnent 0,77 W (1,806 V ; 0,427 A) et 0,69 W (1,905 V ; 0,364 A), nettement en dessous.

### Q17

#### Solution

La ligne du programme qui calcule les valeurs successives de la puissance électrique est la ligne 9, à l'intérieur de la boucle :

```python
Pe.append(U[k]*I[k])
```

### Q18

#### Solution

L'aire de la cellule vaut :

$$S = 9{,}7 \times 7{,}6 = 73{,}72\ \mathrm{cm^2} = 7{,}372\times 10^{-3}\ \mathrm{m^2}$$

La puissance lumineuse reçue, sous un éclairement énergétique de 900 W·m⁻², vaut :

$$P_{\text{reçue}} = 900 \times 7{,}372\times 10^{-3} \approx 6{,}63\ \mathrm{W}$$

Le rendement de la cellule est le rapport de la puissance électrique maximale à la puissance reçue :

$$\eta = \frac{P_e}{P_{\text{reçue}}} = \frac{0{,}80}{6{,}63} \approx 0{,}12$$

$$\boxed{\eta \approx 12\ \%}$$

Cette valeur tombe dans la plage 11–18 % des cellules **polycristallines (mc-Si)** ; elle est trop faible pour une cellule monocristalline (13–21 %) et trop élevée pour une cellule amorphe (6–8 %). La cellule est donc probablement une cellule polycristalline.

## Exercice 3 — Étude d'une fonction (mathématiques)

### Q19

#### Solution

Pour $x > 0$, $f(x) = x\,e^{0{,}02x} - 10\,000$. Par croissances comparées, $x\,e^{0{,}02x}$ tend vers $+\infty$ quand $x \to +\infty$ (l'exponentielle l'emporte sur toute puissance de $x$), et la constante $-10\,000$ est négligeable devant ce terme :

$$\boxed{\lim_{x\to+\infty} f(x) = +\infty}$$

### Q20

#### Solution

La fonction $f$ est dérivable sur $[0\,;\,+\infty[$ comme produit et composée de fonctions dérivables. Avec $u(x) = x$ et $v(x) = e^{0{,}02x}$, la règle $(uv)' = u'v + uv'$ donne :

$$f'(x) = 1 \cdot e^{0{,}02x} + x \cdot 0{,}02\,e^{0{,}02x}$$

soit, en factorisant par $e^{0{,}02x}$ :

$$\boxed{f'(x) = (0{,}02x + 1)\,e^{0{,}02x}}$$

### Q21

#### Solution

Pour tout $x \geq 0$, on a $0{,}02x + 1 \geq 1 > 0$ et $e^{0{,}02x} > 0$ : le produit est strictement positif. Donc $f'(x) > 0$ sur $[0\,;\,+\infty[$ et :

$$\boxed{f \text{ est strictement croissante sur } [0\,;\,+\infty[}$$

### Q22

#### Solution

L'affirmation est **fausse**. Il suffit d'un contre-exemple : pour $x = 1000$,

$$f(1000) = 1000\,e^{20} - 10\,000$$

Or $e^{20} \approx 4{,}85\times 10^{8}$, donc $1000\,e^{20}$ est de l'ordre de $10^{11}$, très supérieur à $10\,000$ : $f(1000) > 0$. Le nombre réel $1000$, compris entre 0 et 1000, a donc une image **positive** ; l'affirmation « tout nombre réel $x$ compris entre 0 et 1000 a une image négative par $f$ » est réfutée.

On peut préciser : $f$ est continue et strictement croissante, $f(0) = -10\,000 < 0$ et $f(1000) > 0$ ; le théorème des valeurs intermédiaires donne une unique racine $\alpha \in [0\,;\,1000]$, et $f(x) \geq 0$ pour tout $x \geq \alpha$.

### Q23

#### Solution

La fonction qui convient est la fonction **B**.

- **A** renvoie $n\,e^{0{,}02n} - 10\,000$ pour $n = 0$, c'est-à-dire $f(0) = -10\,000$ : ce n'est pas un entier dont l'image est positive ;
- **B** incrémente $n$ tant que $f(n) < 0$ et s'arrête au premier entier $n$ tel que $f(n) \geq 0$, qu'elle renvoie : c'est exactement le plus petit entier dont l'image par $f$ est positive ;
- **C** parcourt $n$ de 0 à 999 sans condition d'arrêt et renvoie la dernière valeur calculée, $f(999)$, et non l'entier cherché ;
- **D** n'effectue qu'un seul test (une instruction `if`, pas de boucle) : elle renvoie $n = 1$ sans avoir cherché.

$$\boxed{\text{La fonction B}}$$

## Exercice 4 — Piles électrochimiques et alimentation d'une voiture télécommandée

### Q24

#### Solution

Le voltmètre affiche une tension positive $U_0 = +1{,}102$ V. Or un voltmètre n'indique une valeur positive que si sa borne « V » (borne positive) est reliée au pôle positif du générateur. Sur le schéma, la borne « V » est reliée à la lame de cuivre et la borne « COM » à la lame de zinc :

$$\boxed{\text{La lame de cuivre est le pôle positif, la lame de zinc le pôle négatif}}$$

Ce résultat est cohérent avec les couples en présence : le zinc, plus réducteur que le cuivre, s'oxyde (il fournit les électrons, pôle négatif), tandis que les ions $\mathrm{Cu^{2+}}$ se réduisent sur la lame de cuivre (pôle positif).

### Q25

#### Solution

À l'anode (pôle négatif, oxydation), le zinc s'oxyde :

$$\mathrm{Zn(s)} \longrightarrow \mathrm{Zn^{2+}(aq)} + 2\,\mathrm{e^-}$$

À la cathode (pôle positif, réduction), les ions cuivre(II) se réduisent :

$$\mathrm{Cu^{2+}(aq)} + 2\,\mathrm{e^-} \longrightarrow \mathrm{Cu(s)}$$

En additionnant les deux demi-équations (les électrons s'éliminent), la réaction d'oxydoréduction modélisant la transformation au sein de la pile est :

$$\boxed{\mathrm{Zn(s)} + \mathrm{Cu^{2+}(aq)} \longrightarrow \mathrm{Zn^{2+}(aq)} + \mathrm{Cu(s)}}$$

### Q26

#### Solution

Dans le pont salin, les ions migrent pour assurer l'électroneutralité des deux demi-piles :

- du côté de l'anode (zinc), des ions $\mathrm{Zn^{2+}}$ sont formés : la solution s'enrichit en cations, les ions **nitrate** $\mathrm{NO_3^-}$ y migrent donc ;
- du côté de la cathode (cuivre), des ions $\mathrm{Cu^{2+}}$ sont consommés : la solution s'appauvrit en cations, les ions **ammonium** $\mathrm{NH_4^+}$ y migrent donc.

$$\boxed{\mathrm{NH_4^+} \text{ migre vers la demi-pile de cuivre (cathode)}}$$

$$\boxed{\mathrm{NO_3^-} \text{ migre vers la demi-pile de zinc (anode)}}$$

### Q27

#### Solution

Les quantités de matière initiales sont :

$$n(\mathrm{Zn}) = \frac{50{,}2}{65{,}4} \approx 0{,}768\ \mathrm{mol}$$

$$n(\mathrm{Cu^{2+}}) = C_0\,V_0 = 1{,}0\times 10^{-2} \times 20\times 10^{-3} = 2{,}0\times 10^{-4}\ \mathrm{mol}$$

La réaction $\mathrm{Zn} + \mathrm{Cu^{2+}} \to \mathrm{Zn^{2+}} + \mathrm{Cu}$ consomme les deux réactifs dans un rapport 1:1. Le tableau d'avancement (quantités en mol) s'écrit :

| État | Zn | Cu²⁺ | Zn²⁺ | Cu |
|---|---|---|---|---|
| Initial | 0,768 | 2,0×10⁻⁴ | 0 | lame |
| Final (Cu²⁺ limitant) | 0,768 − 2,0×10⁻⁴ | 0 | 2,0×10⁻⁴ | 2,0×10⁻⁴ |

Les rapports $n(\mathrm{Zn})/1 \approx 0{,}768$ et $n(\mathrm{Cu^{2+}})/1 = 2{,}0\times 10^{-4}$ montrent que les ions $\mathrm{Cu^{2+}}$ sont en net défaut : le réactif limitant est l'ion **cuivre(II)**.

$$\boxed{\text{Réactif limitant : } \mathrm{Cu^{2+}}}$$

La masse de la lame de cuivre ne sert pas : le cuivre métallique est un produit de la réaction, pas un réactif.

### Q28

#### Solution

L'avancement maximal vaut $x_{\max} = 2{,}0\times 10^{-4}$ mol ; chaque ion $\mathrm{Cu^{2+}}$ échange deux électrons, donc :

$$n(\mathrm{e^-}) = 2\,x_{\max} = 4{,}0\times 10^{-4}\ \mathrm{mol}$$

La capacité de la pile est la charge totale transférable :

$$Q_D = n(\mathrm{e^-})\,N_A\,e$$

$$Q_D = 4{,}0\times 10^{-4} \times 6{,}02\times 10^{23} \times 1{,}60\times 10^{-19}$$

$$\boxed{Q_D \approx 38{,}5\ \mathrm{C}}$$

Commentaire : cette capacité est très faible, environ 11 mAh, à comparer aux 2 000 à 3 000 mAh d'une pile alcaline. Avec des solutions diluées et de faible volume, la pile Daniell de laboratoire ne peut débiter que très peu d'énergie ; elle servait de **pile étalon** (source de tension stable), pas de source d'énergie.

### Q29

#### Solution

L'énoncé indique que l'on utilise plus de dioxyde de manganèse qu'il n'est nécessaire pour consommer tout le zinc. Le zinc est donc épuisé avant le $\mathrm{MnO_2}$ : le réactif limitant de la pile alcaline est le **zinc** $\mathrm{Zn}$.

### Q30

#### Solution

Les couples mis en jeu sont $\mathrm{ZnO/Zn}$ et $\mathrm{MnO_2/MnO(OH)}$. Dans une pile, l'oxydant est l'espèce qui est réduite et le réducteur l'espèce qui est oxydée.

$$\boxed{\text{Oxydant : } \mathrm{MnO_2}}$$

$$\boxed{\text{Réducteur : } \mathrm{Zn}}$$

Le zinc s'oxyde en $\mathrm{ZnO}$ (il cède des électrons) et le dioxyde de manganèse se réduit en $\mathrm{MnO(OH)}$ (il capte ces électrons).

### Q31

#### Solution

La courbe $I(t)$ de la pile Power+ reliée à $10\ \Omega$ présente une décroissance lente puis une **chute brutale** entre $t = 27$ h et $t = 28$ h : l'intensité passe d'environ 50 mA à environ 17 mA. La durée de fonctionnement de la pile est donc :

$$\boxed{t \approx 28\ \mathrm{h}}$$

### Q32

#### Solution

Sur l'intervalle $[0\,;\,28\ \mathrm{h}]$, l'intensité décroît à peu près linéairement de 125 mA à 50 mA ; l'intensité moyenne est voisine de :

$$\boxed{I_{\text{moy}} \approx 90\ \mathrm{mA} = 0{,}090\ \mathrm{A}}$$

La capacité de la pile est $Q_{P+} = I_{\text{moy}} \times t$ :

$$Q_{P+} = 0{,}090 \times 28 \times 3\,600$$

$$\boxed{Q_{P+} \approx 9{,}1\times 10^{3}\ \mathrm{C} \approx 2\,500\ \mathrm{mAh}}$$

Commentaire : cette valeur tombe dans la plage constructeur annoncée (2 000 à 3 000 mAh) : la lecture graphique et le modèle $Q = I\,t$ sont cohérents.

### Q33

#### Solution

Les piles du bloc sont montées en série : la capacité du bloc est celle d'une seule pile, $Q_B = 10\,000$ C, et l'intensité débitée est $I = 600$ mA $= 0{,}600$ A. La durée d'utilisation maximale est :

$$t_{\max} = \frac{Q_B}{I}$$

$$t_{\max} = \frac{10\,000}{0{,}600} \approx 1{,}67\times 10^{4}\ \mathrm{s}$$

$$\boxed{t_{\max} \approx 4{,}6\ \mathrm{h} \approx 4\ \mathrm{h}\ 38\ \mathrm{min}}$$

Commentaire : l'autonomie est de quelques heures, cohérente avec l'usage d'un jouet ; elle reste limitée car le moteur consomme un courant important (600 mA).

### Q34

#### Solution

L'énergie électrique transférée par le bloc pendant la durée $\Delta t$ est le produit de la puissance électrique $P = U_0\,I$ par la durée :

$$\boxed{E = U_0\,I\,\Delta t}$$

Application numérique :

$$E = 9{,}23 \times 0{,}600 \times 12$$

$$\boxed{E \approx 66\ \mathrm{J}}$$

Si toute cette énergie est convertie en énergie cinétique, alors $\frac{1}{2}m v^2 = E$, donc :

$$v = \sqrt{\frac{2E}{m}}$$

$$v = \sqrt{\frac{2 \times 66{,}5}{0{,}741}} \approx 13{,}4\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{v \approx 13{,}4\ \mathrm{m\cdot s^{-1}} \approx 48\ \mathrm{km\cdot h^{-1}}}$$

Commentaire : cette vitesse est très supérieure à la vitesse moyenne réelle du test, $d/\Delta t = 9{,}0/12 = 0{,}75$ m·s⁻¹. L'hypothèse d'une conversion **intégrale** de l'énergie électrique en énergie cinétique est donc irréaliste : une grande partie de l'énergie est dissipée (frottements, pertes Joule, rendement du moteur). La valeur calculée est une borne supérieure, pas une vitesse attendue.

## Bilan

- **Exercice 1** : le plateau de la vitesse (figure 1) montre qu'une force de frottement fluide s'oppose au poids ; la deuxième loi de Newton projetée donne $\frac{\mathrm{d}v}{\mathrm{d}t} = -\frac{6\pi\eta r}{m}v + g$ ; les solutions de $(E)$ sont $y = C\,e^{-27{,}7t} + \frac{9{,}81}{27{,}7}$ et la condition $v(0) = 0$ fixe $C$ ; la limite vaut $\frac{9{,}81}{27{,}7} \approx 0{,}354$ m·s⁻¹, cohérente en ordre de grandeur avec la lecture graphique ($\approx 0{,}27$ m·s⁻¹), l'écart venant de la poussée d'Archimède négligée et de la viscosité réelle.
- **Exercice 2** : VSEPR — Si entouré de quatre doublets liants, type $\mathrm{AX_4}$, géométrie tétraédrique (comme un carbone $sp^3$) ; trois Cl identiques, donc molécule achirale ; groupes caractéristiques de A : hydroxyle (alcool) et carbonyle (cétone) ; règles CIP, classement 1 > 2 > 3 > 4, configuration $S$ ; panneau : $U$ décroît quand $I$ croît (source réelle), puissance maximale $P_e \approx 0{,}80$ W pour $U \approx 1{,}61$ V et $I \approx 0{,}496$ A, ligne `Pe.append(U[k]*I[k])`, rendement $\eta \approx 12\ \%$, donc cellule polycristalline.
- **Exercice 3** : $f$ est strictement croissante sur $[0\,;\,+\infty[$ car $f'(x) = (0{,}02x+1)e^{0{,}02x} > 0$ ; l'affirmation est fausse ($f(1000) > 0$) ; la fonction B, qui incrémente tant que $f(n) < 0$, renvoie le plus petit entier dont l'image est positive.
- **Exercice 4** : pile Daniell — cuivre pôle positif, zinc pôle négatif ; $\mathrm{Zn} \to \mathrm{Zn^{2+}} + 2e^-$ à l'anode, $\mathrm{Cu^{2+}} + 2e^- \to \mathrm{Cu}$ à la cathode ; $\mathrm{NH_4^+}$ vers le cuivre, $\mathrm{NO_3^-}$ vers le zinc ; $\mathrm{Cu^{2+}}$ limitant, $Q_D \approx 38{,}5$ C (très faible) ; pile alcaline — zinc limitant, $\mathrm{MnO_2}$ oxydant et Zn réducteur, durée $\approx 28$ h, $I_{\text{moy}} \approx 90$ mA, $Q_{P+} \approx 9\times 10^{3}$ C ; voiture — $t_{\max} \approx 4{,}6$ h, $E \approx 66$ J, $v \approx 13{,}4$ m·s⁻¹ (48 km/h), valeur irréaliste car l'énergie n'est pas intégralement convertie.
