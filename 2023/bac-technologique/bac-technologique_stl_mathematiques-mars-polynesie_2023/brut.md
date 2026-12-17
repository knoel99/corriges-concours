# Bac technologique STL — Mathématiques (mars) — Polynésie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/aff5a42082b564365a5cc2edc5f38a9ee212c258#diff-52b2f9aa7edd05ca1de5a5a54f4c7953a108a57d1dffe29772ab3f17ff675d49) |

## Présentation du sujet

Épreuve d'enseignement de spécialité « Physique-chimie et mathématiques » du baccalauréat technologique, série Sciences et technologies de laboratoire (STL), session 2023, Polynésie (mars), épreuve 23-TLPCMAPO1 : durée 3 h, coefficient 16, calculatrice autorisée avec mode examen actif ou sans mémoire (type collège). La physique-chimie compte pour 14/20 points et les mathématiques pour 6/20.

- **Exercice 1** (4 points, physique-chimie et mathématiques) — chute verticale d'une bille de plomb dans une huile alimentaire : lecture de la figure 1, deuxième loi de Newton, équation différentielle $y' = -27{,}7y + 9{,}81$, ensemble des solutions, condition initiale, limite et analyse du modèle ;
- **Exercice 2** (6 points, physique-chimie) — silicium : géométrie VSEPR et chiralité du trichlorosilane, groupes caractéristiques et configuration absolue de la molécule A (règles de Cahn, Ingold et Prelog), puis cellule photovoltaïque (source réelle de tension, puissance maximale, programme Python, rendement) ;
- **Exercice 3** (4 points, mathématiques) — étude de $f(x) = x\,e^{0{,}02x} - 10\,000$ : limite, dérivée, sens de variation, affirmation à juger, choix d'un algorithme Python ;
- **Exercice 4** (6 points, physique-chimie) — piles : pile Daniell (polarité, demi-équations, pont salin, réactif limitant, capacité), pile alcaline Power+ (durée de fonctionnement, capacité), alimentation et performances d'une voiture télécommandée.

Les **34 questions** sont numérotées à partir de 1 dans chaque exercice.

## Exercice 1 — Chute verticale dans un fluide visqueux

### Q1

#### Solution

En chute libre, la bille ne serait soumise qu'à son poids et sa vitesse vérifierait $v(t) = g\,t$ : elle croîtrait indéfiniment, proportionnellement au temps. Or la figure 1 montre que la vitesse augmente d'abord, puis se stabilise : à partir de $t \approx 0{,}15$ s, les points s'alignent sur un plateau horizontal (régime permanent). La vitesse cesse donc d'augmenter, ce qui exclut la chute libre : le fluide exerce une force de frottement qui compense progressivement le poids.

### Q2

#### Solution

En régime permanent, la vitesse est constante : on lit l'ordonnée du plateau de la figure 1.

$$\boxed{v_{\text{lim}} \approx 0{,}28\ \mathrm{m\cdot s^{-1}}}$$

Une petite graduation verticale vaut 0,01 m·s⁻¹. À partir de 0,15 s environ, les points oscillent autour de 0,28 m·s⁻¹, juste en dessous de 0,30 m·s⁻¹.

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

### Étude mathématique de la vitesse

### Q5

#### Solution

L'équation $(E)$ s'écrit $y' = -27{,}7\,y + 9{,}81$. L'équation homogène $y' = -27{,}7\,y$ a pour solutions $y_h(t) = C\,e^{-27{,}7t}$, avec $C$ réel quelconque.

Une solution particulière constante $y_p$ vérifie $0 = -27{,}7\,y_p + 9{,}81$, soit $y_p = \frac{9{,}81}{27{,}7}$.

L'ensemble des solutions de $(E)$ est donc :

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

### Analyse du modèle obtenu

### Q8

#### Solution

La limite du modèle vaut environ $0{,}354$ m·s⁻¹ et l'estimation graphique $0{,}28$ m·s⁻¹. Ces deux valeurs sont du même ordre de grandeur (quelques $10^{-1}$ m·s⁻¹).

Le modèle surestime la vitesse mesurée d'environ 26 %. Deux hypothèses peuvent expliquer cet écart.

- **La poussée d'Archimède est négligée** dans le bilan des forces. Cette poussée verticale ascendante diminue le poids apparent de la bille et donc sa vitesse limite.
- **La viscosité retenue** ($\eta = 80$ mPa·s) est une valeur parmi les valeurs courantes, comprises entre 60 et 100 mPa·s. Comme $v_{\text{lim}} = \frac{mg}{6\pi\eta r}$ varie comme $1/\eta$, une huile de viscosité voisine de 100 mPa·s donnerait $v_{\text{lim}} \approx 0{,}28$ m·s⁻¹, très proche de la lecture graphique.

## Exercice 2 — Le silicium dans les molécules organiques et dans les panneaux photovoltaïques

### Silicium et structure spatiale de molécules

### Q1

#### Solution

Dans la molécule de trichlorosilane $\mathrm{SiHCl_3}$, l'atome de silicium est lié à quatre atomes (un H et trois Cl) par quatre doublets liants, et ne porte aucun doublet non liant. Selon la théorie VSEPR, un atome central entouré de quatre doublets liants et de zéro doublet non liant (type $\mathrm{AX_4}$) impose une géométrie **tétraédrique**, avec des angles de liaison voisins de 109,5°.

C'est aussi la géométrie d'un atome de carbone formant quatre liaisons simples, comme dans le méthane.

### Q2

#### Solution

Une molécule est chirale si elle n'est pas superposable à son image dans un miroir. Ici, l'atome de silicium porte **trois atomes de chlore identiques** : il ne peut donc pas être un centre stéréogène. La molécule possède de plus des plans de symétrie (tout plan contenant l'axe Si–H et un atome de chlore échange les deux autres). La molécule de trichlorosilane est donc **achirale**.

### Q3

#### Solution

La molécule A comporte notamment :

- le groupe **hydroxyle** $\mathrm{-OH}$, porté par le carbone terminal de gauche ($\mathrm{HO{-}CH_2{-}}$) : fonction **alcool** (alcool primaire) ;
- le groupe **carbonyle** $\mathrm{C{=}O}$, dans la chaîne de droite ($\mathrm{-CH_2{-}C({=}O){-}CH_3}$) : fonction **cétone**.

### Q4

#### Solution

Un atome de carbone asymétrique est un atome de carbone **tétraédrique** (lié à quatre atomes) qui porte **quatre groupes d'atomes tous différents**. Il constitue alors un centre stéréogène. L'échange de deux substituants inverse la configuration de ce centre. Si la molécule possède d'autres centres asymétriques, on peut ainsi obtenir un diastéréoisomère.

### Q5

#### Solution

On compare d'abord les **numéros atomiques des atomes directement liés** au silicium. L'oxygène ($Z=8$) est prioritaire sur le carbone ($Z=6$). Pour départager les trois carbones, on compare, par numéro atomique décroissant, leurs voisins autres que Si. La première différence fixe la priorité.

Sur le dessin, le carbone à l'extrémité du coin plein porte trois groupes méthyle. Il appartient donc à un groupe **tert-butyle**. Par ordre de priorité décroissante, on obtient les quatre groupes suivants.

1. $\mathrm{{-}O{-}CH_2{-}C({=}O){-}CH_3}$, lié au silicium par O.
2. $\mathrm{{-}CH_2OH}$, dont le premier C est lié à (O, H, H).
3. $\mathrm{{-}C(CH_3)_3}$, dont le premier C est lié à (C, C, C).
4. $\mathrm{{-}CH_3}$, dont le C est lié à (H, H, H).

Entre les trois derniers groupes, le premier voisin suffit à conclure puisque $Z(\mathrm{O})>Z(\mathrm{C})>Z(\mathrm{H})$.

### Q6

#### Solution

On applique la méthode utilisée pour un atome de carbone asymétrique. Dans la représentation de Cram, le groupe de priorité 4 ($\mathrm{-CH_3}$) est en **pointillé**, donc dirigé vers l'arrière : la configuration se lit directement sur la projection des trois autres groupes.

Les groupes 1, 2 et 3 se projettent respectivement en haut à droite, en haut à gauche et en bas à gauche (tert-butyle en avant). En parcourant $1 \to 2 \to 3$, on tourne dans le sens **antihoraire** ; le groupe 4 étant vers l'arrière, la configuration absolue de l'atome de silicium est :

$$\boxed{S}$$

### Structure cristalline des cellules en silicium d’un panneau photovoltaïque

### Q7

#### Solution

La caractéristique tension-intensité du panneau montre que la tension $U$ **diminue fortement quand l'intensité $I$ augmente** : elle passe d'environ 2,17 V à très faible intensité à 0,11 V pour $I = 0{,}536$ A. Une source idéale de tension délivrerait une tension constante, indépendante de l'intensité débitée. Le panneau solaire **n'est donc pas une source idéale de tension**.

### Q8

#### Solution

La puissance délivrée est $P_e = U \times I$. En calculant ce produit pour chaque couple de mesures, le maximum est atteint pour :

$$U \approx 1{,}61\ \mathrm{V}$$

$$I \approx 0{,}496\ \mathrm{A}$$

soit :

$$\boxed{P_e \approx 0{,}80\ \mathrm{W}}$$

C'est bien le point le plus haut de la courbe $P(U)$ (environ 0,8 W vers $U \approx 1{,}6$ V). Les valeurs voisines donnent 0,77 W (1,806 V ; 0,427 A) et 0,69 W (1,905 V ; 0,364 A), nettement en dessous.

### Q9

#### Solution

La ligne du programme qui calcule les valeurs successives de la puissance électrique est la ligne 9, à l'intérieur de la boucle :

```python
Pe.append(U[k]*I[k])
```

### Q10

#### Solution

L'aire de la cellule vaut :

$$
\begin{aligned}
S &= 9{,}7\ \mathrm{cm}\times 7{,}6\ \mathrm{cm}\\
  &= 73{,}72\ \mathrm{cm^2}\\
  &= 7{,}372\times 10^{-3}\ \mathrm{m^2}.
\end{aligned}
$$

La puissance lumineuse reçue, sous un éclairement énergétique de 900 W·m⁻², vaut :

$$
\begin{aligned}
P_{\text{reçue}} &= 900 \times 7{,}372\times 10^{-3}\ \mathrm{W}\\
                 &= 6{,}6348\ \mathrm{W}.
\end{aligned}
$$

Le rendement de la cellule est le rapport de la puissance électrique maximale à la puissance reçue :

$$
\begin{aligned}
\eta &= \frac{P_e}{P_{\text{reçue}}}\\
     &= \frac{1{,}61\times 0{,}496}{6{,}6348}\\
     &\approx 0{,}12.
\end{aligned}
$$

$$\boxed{\eta \approx 12\ \%}$$

Cette valeur tombe dans la plage 11–18 % des cellules **polycristallines (mc-Si)** ; elle est trop faible pour une cellule monocristalline (13–21 %) et trop élevée pour une cellule amorphe (6–8 %). La cellule est donc probablement une cellule polycristalline.

## Exercice 3 — Étude d'une fonction (mathématiques)

### Q1

#### Solution

Lorsque $x\to+\infty$, les deux facteurs $x$ et $e^{0{,}02x}$ tendent vers $+\infty$. Leur produit tend donc vers $+\infty$. Soustraire la constante $10\,000$ ne change pas cette limite.

$$\boxed{\lim_{x\to+\infty} f(x) = +\infty}$$

### Q2

#### Solution

Le premier terme de $f$ est le produit des fonctions $u(x) = x$ et $v(x) = e^{0{,}02x}$, dérivables sur $[0\,;\,+\infty[$. La dérivée de la constante $-10\,000$ est nulle. On applique donc la règle $(uv)' = u'v + uv'$.

$$f'(x) = 1 \cdot e^{0{,}02x} + x \cdot 0{,}02\,e^{0{,}02x}$$

soit, en factorisant par $e^{0{,}02x}$ :

$$\boxed{f'(x) = (0{,}02x + 1)\,e^{0{,}02x}}$$

L'énoncé de la question 2 (page 9) comporte une coquille. Il manque le $x$ dans l'exposant de l'exponentielle de la dérivée. La définition de $f$ et le programme Python donnent bien l'exposant $0{,}02x$.

### Q3

#### Solution

Pour tout $x \geq 0$, on a $0{,}02x + 1 \geq 1 > 0$ et $e^{0{,}02x} > 0$ : le produit est strictement positif. Donc $f'(x) > 0$ sur $[0\,;\,+\infty[$ et :

$$\boxed{f \text{ est strictement croissante sur } [0\,;\,+\infty[}$$

### Q4

#### Solution

L'affirmation est **fausse**. Il suffit d'un contre-exemple : pour $x = 1000$,

$$f(1000) = 1000\,e^{20} - 10\,000$$

À la calculatrice, $f(1000) \approx 4{,}85\times 10^{11}>0$. Le nombre $1000$ appartient à l'intervalle considéré et son image est **strictement positive**.

### Q5

#### Solution

La fonction qui convient est la fonction **B**.

- **A** renvoie $n\,e^{0{,}02n} - 10\,000$ pour $n = 0$, c'est-à-dire $f(0) = -10\,000$ : ce n'est pas un entier dont l'image est positive ;
- **B** part de $n=0$ et incrémente $n$ tant que $f(n)<0$. L'instruction `return n`, placée après la boucle, renvoie le premier entier vérifiant $f(n)\geq 0$. L'arrêt est assuré puisque $f(1000)>0$.
- **C** parcourt $n$ de 0 à 999 sans arrêt anticipé et renvoie la dernière valeur calculée, $f(999)$, et non l'entier cherché ;
- **D** n'effectue qu'un seul test (une instruction `if`, pas de boucle) : elle renvoie $n = 1$ sans avoir cherché.

$$\boxed{\text{La fonction B}}$$

On vérifie que $f(196)\approx -121{,}5$ et $f(197)\approx 129{,}5$. Comme $f$ est strictement croissante, le premier entier trouvé est bien **197**, et son image est strictement positive.

## Exercice 4 — Piles électrochimiques et alimentation d'une voiture télécommandée

### Étude d’une pile Daniell

### Q1

#### Solution

Le voltmètre affiche une tension positive $U_0 = +1{,}102$ V. Or un voltmètre n'indique une valeur positive que si sa borne « V » (borne positive) est reliée au pôle positif du générateur. Sur le schéma, la borne « V » est reliée à la lame de cuivre et la borne « COM » à la lame de zinc :

$$\boxed{\text{La lame de cuivre est le pôle positif, la lame de zinc le pôle négatif}}$$

Ce résultat est cohérent avec les couples en présence : le zinc, plus réducteur que le cuivre, s'oxyde (il fournit les électrons, pôle négatif), tandis que les ions $\mathrm{Cu^{2+}}$ se réduisent sur la lame de cuivre (pôle positif).

### Q2

#### Solution

À l'anode (pôle négatif, oxydation), le zinc s'oxyde :

$$\mathrm{Zn(s)} \longrightarrow \mathrm{Zn^{2+}(aq)} + 2\,\mathrm{e^-}$$

À la cathode (pôle positif, réduction), les ions cuivre(II) se réduisent :

$$\mathrm{Cu^{2+}(aq)} + 2\,\mathrm{e^-} \longrightarrow \mathrm{Cu(s)}$$

En additionnant les deux demi-équations (les électrons s'éliminent), la réaction d'oxydoréduction modélisant la transformation au sein de la pile est :

$$\boxed{\mathrm{Zn(s)} + \mathrm{Cu^{2+}(aq)} \longrightarrow \mathrm{Zn^{2+}(aq)} + \mathrm{Cu(s)}}$$

### Q3

#### Solution

Dans le pont salin, les ions migrent pour assurer l'électroneutralité des deux demi-piles :

- du côté de l'anode (zinc), des ions $\mathrm{Zn^{2+}}$ sont formés : la solution s'enrichit en cations, les ions **nitrate** $\mathrm{NO_3^-}$ y migrent donc ;
- du côté de la cathode (cuivre), des ions $\mathrm{Cu^{2+}}$ sont consommés : la solution s'appauvrit en cations, les ions **ammonium** $\mathrm{NH_4^+}$ y migrent donc.

$$\boxed{\mathrm{NH_4^+} \text{ migre vers la demi-pile de cuivre (cathode)}}$$

$$\boxed{\mathrm{NO_3^-} \text{ migre vers la demi-pile de zinc (anode)}}$$

### Q4

#### Solution

Les quantités de matière initiales sont :

$$n_0(\mathrm{Zn}) = \frac{50{,}2}{65{,}4} \approx 0{,}768\ \mathrm{mol}$$

$$
\begin{aligned}
n_0(\mathrm{Cu^{2+}}) &= C_0\,V_0\\
 &= 1{,}0\times 10^{-2} \times 20\times 10^{-3}\ \mathrm{mol}\\
 &= 2{,}0\times 10^{-4}\ \mathrm{mol}.
\end{aligned}
$$

La réaction $\mathrm{Zn} + \mathrm{Cu^{2+}} \to \mathrm{Zn^{2+}} + \mathrm{Cu}$ consomme les deux réactifs dans les mêmes proportions. La solution de sulfate de zinc contient initialement autant d'ions $\mathrm{Zn^{2+}}$ que la solution de sulfate de cuivre contient d'ions $\mathrm{Cu^{2+}}$. La lame de cuivre contient déjà $n_0(\mathrm{Cu}) = 62{,}8/63{,}5$ mol de cuivre.

Le tableau donne les quantités de matière en mol pour un avancement $x$ exprimé en mol.

$$
\begin{array}{c|cccc}
\text{État} & \mathrm{Zn} & \mathrm{Cu^{2+}} & \mathrm{Zn^{2+}} & \mathrm{Cu}\\ \hline
\text{Initial} & n_0(\mathrm{Zn}) & 2{,}0\times 10^{-4} & 2{,}0\times 10^{-4} & n_0(\mathrm{Cu})\\
\text{À l'avancement }x & n_0(\mathrm{Zn})-x & 2{,}0\times 10^{-4}-x & 2{,}0\times 10^{-4}+x & n_0(\mathrm{Cu})+x
\end{array}
$$

Le zinc permettrait un avancement d'environ $0{,}768$ mol, alors que les ions cuivre(II) sont épuisés dès que $x$ atteint $2{,}0\times 10^{-4}$ mol.

$$\boxed{\text{Réactif limitant : } \mathrm{Cu^{2+}}}$$

La masse initiale de la lame de cuivre n'intervient pas dans la recherche du réactif limitant, car le cuivre métallique est un produit.

### Q5

#### Solution

L'avancement maximal vaut $x_{\max} = 2{,}0\times 10^{-4}$ mol ; chaque ion $\mathrm{Cu^{2+}}$ échange deux électrons, donc :

$$n(\mathrm{e^-}) = 2\,x_{\max} = 4{,}0\times 10^{-4}\ \mathrm{mol}$$

La capacité de la pile est la charge totale transférable :

$$Q_D = n(\mathrm{e^-})\,N_A\,e$$

$$Q_D = 4{,}0\times 10^{-4} \times 6{,}02\times 10^{23} \times 1{,}60\times 10^{-19}$$

$$\boxed{Q_D \approx 38{,}5\ \mathrm{C}}$$

Commentaire : cette capacité est très faible, environ 11 mAh, à comparer aux 2 000 à 3 000 mAh d'une pile alcaline. Le faible volume de solution et sa faible concentration en ions cuivre(II) limitent la charge disponible. La stabilité de la tension de la pile Daniell explique son emploi comme **pile étalon**.

### Étude d’une pile alcaline Power+

### Q6

#### Solution

L'énoncé indique que l'on utilise plus de dioxyde de manganèse qu'il n'est nécessaire pour consommer tout le zinc. Le zinc est donc épuisé avant le $\mathrm{MnO_2}$ : le réactif limitant de la pile alcaline est le **zinc** $\mathrm{Zn}$.

### Q7

#### Solution

Les couples mis en jeu sont $\mathrm{ZnO/Zn}$ et $\mathrm{MnO_2/MnO(OH)}$. Dans une pile, l'oxydant est l'espèce qui est réduite et le réducteur l'espèce qui est oxydée.

$$\boxed{\text{Oxydant : } \mathrm{MnO_2}}$$

$$\boxed{\text{Réducteur : } \mathrm{Zn}}$$

Le zinc s'oxyde en $\mathrm{ZnO}$ (il cède des électrons) et le dioxyde de manganèse se réduit en $\mathrm{MnO(OH)}$ (il capte ces électrons).

### Q8

#### Solution

Avec la résistance de $10\ \Omega$, l'intensité passe brutalement d'environ 50 mA à 27 h à environ 16 mA à 27,5 h. On retient l'instant de la dernière mesure avant cette chute.

$$\boxed{t \approx 27\ \mathrm{h}}$$

### Q9

#### Solution

La décroissance s'accélère en fin de décharge. Pour estimer l'intensité moyenne sur 27 h, on lit la courbe au milieu de trois intervalles de 9 h. À 4,5 h, 13,5 h et 22,5 h, on relève respectivement environ 116, 108 et 82 mA.

$$I_{\text{moy}} \approx \frac{116+108+82}{3}\ \mathrm{mA}$$

$$\boxed{I_{\text{moy}} \approx 102\ \mathrm{mA} = 0{,}102\ \mathrm{A}}$$

La capacité de la pile est $Q_{P+} = I_{\text{moy}} \times t$ :

$$Q_{P+} \approx 0{,}102 \times 27 \times 3\,600\ \mathrm{C}$$

$$\boxed{Q_{P+} \approx 9{,}9\times 10^{3}\ \mathrm{C}}$$

Cela représente environ 2 750 mAh, dans la plage de 2 000 à 3 000 mAh indiquée pour une pile alcaline.

### Alimentation d’une voiture radiocommandée et étude des performances

### Q10

#### Solution

Les piles du bloc sont montées en série : la capacité du bloc est celle d'une seule pile, $Q_B = 10\,000$ C, et l'intensité débitée est $I = 600$ mA $= 0{,}600$ A. La durée d'utilisation maximale est :

$$t_{\max} = \frac{Q_B}{I}$$

$$t_{\max} = \frac{10\,000}{0{,}600} \approx 1{,}67\times 10^{4}\ \mathrm{s}$$

$$\boxed{t_{\max} \approx 4{,}6\ \mathrm{h} \approx 4\ \mathrm{h}\ 38\ \mathrm{min}}$$

Commentaire : l'autonomie est de quelques heures, cohérente avec l'usage d'un jouet ; elle reste limitée car le moteur consomme un courant important (600 mA).

### Q11

#### Solution

On suppose l'intensité constante et on assimile la tension du bloc en fonctionnement à sa tension à vide $U_0$. L'énergie transférée pendant la durée $\Delta t$ est alors le produit de la puissance électrique $P = U_0\,I$ par cette durée.

$$\boxed{E = U_0\,I\,\Delta t}$$

Application numérique :

$$E = 9{,}23 \times 0{,}600 \times 12$$

$$\boxed{E \approx 66\ \mathrm{J}}$$

La voiture part du repos. Si toute cette énergie est convertie en énergie cinétique, sa vitesse finale $v$ vérifie $\frac{1}{2}m v^2 = E$. On en déduit l'expression de la vitesse finale.

$$v = \sqrt{\frac{2E}{m}}$$

$$v = \sqrt{\frac{2 \times 9{,}23 \times 0{,}600 \times 12}{0{,}741}}$$

$$\boxed{v \approx 13{,}4\ \mathrm{m\cdot s^{-1}} \approx 48\ \mathrm{km\cdot h^{-1}}}$$

La vitesse moyenne mesurée vaut $d/\Delta t = 9{,}0/12 = 0{,}75$ m·s⁻¹. Pour comparer cette mesure au modèle, il faut tenir compte de l'évolution de la vitesse.

À puissance constante et avec une conversion intégrale, la voiture aurait acquis la moitié de son énergie cinétique finale au bout de 6 s. Sa vitesse vaudrait déjà $v/\sqrt{2}\approx 9{,}5$ m·s⁻¹ et continuerait à augmenter. Elle parcourrait donc plus de 50 m pendant les six dernières secondes, alors que la distance totale mesurée est de 9,0 m.

L'hypothèse de conversion **intégrale** est irréaliste. Une partie de l'énergie est dissipée, notamment par frottement et par effet Joule.

## Bilan

- **Exercice 1** : le plateau de la vitesse (figure 1) montre qu'une force de frottement fluide s'oppose au poids ; la deuxième loi de Newton projetée donne $\frac{\mathrm{d}v}{\mathrm{d}t} = -\frac{6\pi\eta r}{m}v + g$.

  Les solutions de $(E)$ sont $y = C\,e^{-27{,}7t} + \frac{9{,}81}{27{,}7}$ et la condition $v(0) = 0$ fixe $C$.

  La limite vaut $\frac{9{,}81}{27{,}7} \approx 0{,}354$ m·s⁻¹, cohérente en ordre de grandeur avec la lecture graphique ($\approx 0{,}28$ m·s⁻¹). La poussée d'Archimède négligée et une viscosité plus élevée que prévu peuvent contribuer à l'écart.
- **Exercice 2** : VSEPR — Si entouré de quatre doublets liants, type $\mathrm{AX_4}$, géométrie tétraédrique (comme dans le méthane) ; trois Cl identiques, donc molécule achirale ; groupes caractéristiques de A : hydroxyle (alcool) et carbonyle (cétone). Selon les règles CIP, le tert-butyle occupe le troisième rang et le méthyle le quatrième. La configuration est $S$.

  Pour le panneau, $U$ décroît quand $I$ croît (source réelle), puissance maximale $P_e \approx 0{,}80$ W pour $U \approx 1{,}61$ V et $I \approx 0{,}496$ A, ligne `Pe.append(U[k]*I[k])`, rendement $\eta \approx 12\ \%$, donc cellule polycristalline.
- **Exercice 3** : $f$ est strictement croissante sur $[0\,;\,+\infty[$ car $f'(x) = (0{,}02x+1)e^{0{,}02x} > 0$ ; l'affirmation est fausse ($f(1000) > 0$) ; la fonction B, qui incrémente tant que $f(n) < 0$, renvoie le plus petit entier dont l'image est positive.
- **Exercice 4** : pile Daniell — cuivre pôle positif, zinc pôle négatif ; $\mathrm{Zn} \to \mathrm{Zn^{2+}} + 2e^-$ à l'anode, $\mathrm{Cu^{2+}} + 2e^- \to \mathrm{Cu}$ à la cathode.

  $\mathrm{NH_4^+}$ vers le cuivre, $\mathrm{NO_3^-}$ vers le zinc ; $\mathrm{Cu^{2+}}$ limitant, $Q_D \approx 38{,}5$ C (très faible).

  Pile alcaline — zinc limitant, $\mathrm{MnO_2}$ oxydant et Zn réducteur, durée $\approx 27$ h, $I_{\text{moy}} \approx 102$ mA, $Q_{P+} \approx 9{,}9\times 10^{3}$ C.

  Voiture — $t_{\max} \approx 4{,}6$ h, $E \approx 66$ J, $v \approx 13{,}4$ m·s⁻¹ (48 km/h), valeur irréaliste car l'énergie n'est pas intégralement convertie.
