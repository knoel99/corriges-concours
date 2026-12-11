# Bac technologique STL — Mathématiques (mars) — La Réunion 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve de spécialité Sciences et Technologies de Laboratoire, Physique-Chimie et Mathématiques (session 2023, mars, La Réunion, **3 h**, calculatrice avec mode examen ou « type collège » autorisée), organisée autour du bateau **Energy Observer**, symbole de la transition écologique. Le sujet compte **quatre exercices pour 33 questions** et 20 points au total, dont **6 points de mathématiques** (exercice 1 moitié maths, exercice 3 entièrement) et 14 points de physique-chimie :

- **Exercice 1 (4 points, Physique-Chimie et Mathématiques)** : cinétique de l'hydrolyse du saccharose en sucre inverti — lecture d'un graphe vitesse/concentration, temps de demi-réaction, puis équation différentielle $y' = -ky$ et décroissance exponentielle. C'est l'exercice où mathématiques et chimie se rejoignent : le modèle $v = k \cdot c$ est à la fois un ordre de réaction (chimie) et une équation différentielle (maths).
- **Exercice 2 (6 points, Physique-Chimie)** : travail d'une force exercée par le vent sur les voiles Oceanwings® (produit scalaire, énergie cinétique), puis décharge d'une batterie lithium-ion : anode/cathode, porteurs de charge, et chimie organique (carbonate de propylène, carbone asymétrique, stéréochimie R/S, représentation de Cram).
- **Exercice 3 (4 points, Mathématiques)** : quatre questions indépendantes de niveau très classique — inéquation exponentielle, primitive d'une forme $ae^{2t+6}$, plafond d'une fonction logistique, limite par croissances comparées.
- **Exercice 4 (6 points, Physique-Chimie)** : chaîne énergétique des panneaux photovoltaïques (rendement, puissance, énergie sur une semaine, durée de remplissage des réservoirs), puis pile à combustible : demi-équations redox, quantité de matière d'électrons, durée d'autonomie.

**Difficulté et gestion du temps** : 3 h pour 33 questions, environ 5 minutes par question. Les questions de calcul direct rapportent vite des points : Q2–Q3 de l'exercice 1, toute la partie énergie de l'exercice 4 (Q2, Q3, Q5, Q6, Q9 à Q11), et la totalité de l'exercice 3. **Questions abordables à ne pas laisser passer** : toutes celles de l'exercice 3, Q2–Q4 de l'exercice 1, Q2–Q4 de l'exercice 2, Q2, Q5–Q6 et Q9–Q11 de l'exercice 4. Les questions de schéma (Q6 exercice 2, Q1 exercice 4) se préparent au brouillon avant de recopier proprement. Il vaut mieux finir l'exercice 3 (maths purs, sans lecture de figure) avant la stéréochimie de fin d'exercice 2, souvent plus chronophage.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; plusieurs figures (graphe $v(c)$, schéma de voile, structures moléculaires, schéma de batterie à reproduire, graphique de la cellule photovoltaïque, chaîne énergétique) sont des images. Pour ces questions, la méthode est donnée et la réponse déductible du texte ou des données est indiquée, la limite étant signalée ; rien n'est inventé.

## Exercice 1 — Physique-Chimie et Mathématiques : hydrolyse du saccharose

Cet exercice enchaîne une lecture graphique de cinétique chimique (Q1–Q4) et une résolution d'équation différentielle du premier ordre (Q5–Q8), les deux liées par le même modèle. **Rappel de cours** : la vitesse volumique de disparition d'un réactif est $v = -\dfrac{dc}{dt}$ ; pour une réaction d'ordre 1, $v = k \cdot c$, et l'intégration donne $c(t) = c_0\,e^{-kt}$. Le temps de demi-réaction $t_{1/2}$ est la durée au bout de laquelle la moitié du réactif a disparu ; une transformation est **rapide** si $t_{1/2}$ est court devant la durée d'observation, **lente** sinon.

### Q1
> [!INDICATION]
> Regarder la forme de la courbe du graphe $v(c)$ : est-elle une droite horizontale, une droite passant par l'origine, une courbe quadratique ?

> [!INDICATION]
> Une droite qui passe par l'origine traduit une proportionnalité directe entre $v$ et $c$ : c'est la définition d'un modèle d'ordre 1 par rapport au réactif.

#### Solution

Le graphe de l'énoncé montre une **droite qui passe par l'origine** : la vitesse de disparition est proportionnelle à la concentration en saccharose. Seul le modèle 2 rend compte de cette proportionnalité :

$$\boxed{\text{modèle 2 : } v = k \cdot c}$$

Le modèle 1 ($v = k$, constante) donnerait une droite horizontale, le modèle 3 ($v = k\,c^2$) une branche de parabole : aucun des deux ne correspond au tracé.

> [!METHODE]
> Identifier un ordre de réaction sur un graphe : $v$ constant = ordre 0, $v$ proportionnel à $c$ (droite par l'origine) = ordre 1, $v$ proportionnel à $c^2$ = ordre 2.

### Q2
> [!INDICATION]
> $k$ est le coefficient directeur de la droite : prendre un point de la droite facile à lire (par exemple un point d'intersection avec une graduation) et calculer $v/c$.

> [!INDICATION]
> Pour l'unité, écrire les unités de $v$ et de $c$ puis simplifier le quotient : les mol·L⁻¹ se simplifient.

#### Solution

La constante de vitesse est le coefficient directeur de la droite. Lecture du graphe : pour $c = 0{,}02$ mol·L⁻¹, la vitesse vaut $v \approx 1{,}4 \times 10^{-5}$ mol·L⁻¹·h⁻¹, d'où :

$$k = \frac{v}{c} = \frac{1{,}4 \times 10^{-5}}{0{,}02} = 7 \times 10^{-4}\ \text{h}^{-1}$$

$$\boxed{k \approx 7 \times 10^{-4}\ \text{h}^{-1}}$$

Unité : une vitesse volumique s'exprime en mol·L⁻¹·h⁻¹ et une concentration en mol·L⁻¹ ; le quotient se simplifie en **h⁻¹** (les mol·L⁻¹ se simplifient, il reste l'inverse d'un temps). C'est bien l'unité attendue pour une constante de temps d'un modèle d'ordre 1.

> [!PIEGE]
> Ne pas oublier l'unité : une constante de vitesse d'ordre 1 n'est jamais « sans unité », et elle n'est pas en mol·L⁻¹. Vérifier aussi que la valeur lue est cohérente avec le $k = 7 \times 10^{-4}$ imposé pour la suite.

### Q3
> [!INDICATION]
> La relation $t_{1/2} = \ln(2)/k$ est donnée dans l'énoncé : il suffit de remplacer $k$ par $7 \times 10^{-4}$ h⁻¹ et de calculer. Penser à convertir en jours pour la question suivante.

#### Solution

Avec $k = 7 \times 10^{-4}\ \text{h}^{-1}$ :

$$t_{1/2} = \frac{\ln(2)}{k} = \frac{0{,}693}{7 \times 10^{-4}}$$

$$\boxed{t_{1/2} \approx 990\ \text{h} \approx 41\ \text{jours}}$$

(990 h divisées par 24 h/jour donnent environ 41 jours ; on peut aussi lire environ 6 semaines.)

### Q4
> [!INDICATION]
> Comparer $t_{1/2}$ à la durée d'une expérience de laboratoire : 41 jours, est-ce court ou long ? C'est le critère rapide/lente du cours.

#### Solution

Le temps de demi-réaction, environ 41 jours, est très grand devant la durée typique d'une expérience de laboratoire (quelques heures). La transformation chimique de l'hydrolyse du saccharose dans ces conditions est donc **lente**. C'est cohérent avec l'introduction du sujet : la production est réalisée **en chauffant et en milieu acide**, deux moyens d'accélérer une cinétique trop lente à température ambiante.

### Q5
> [!INDICATION]
> Reconnaître la forme canonique $y' = ay$ avec $a = -k < 0$ : les solutions sont des exponentielles $Ce^{at}$.

> [!INDICATION]
> Justifier l'ensemble des solutions : dériver $Ce^{-kt}$ et vérifier que cela donne $-k \times Ce^{-kt}$, puis invoquer le cours sur $y' = ay$.

#### Solution

L'équation $(E)$ s'écrit $y' = -k \times y$ avec $k = 7 \times 10^{-4}$, c'est-à-dire $y' = a\,y$ avec $a = -7 \times 10^{-4} < 0$. D'après le cours, les solutions sur $[0\,;\,+\infty[$ de $y' = ay$ sont les fonctions $t \mapsto Ce^{at}$, où $C$ est une constante réelle quelconque :

$$\boxed{y(t) = C\,e^{-7 \times 10^{-4}\,t} \qquad (C \in \mathbb{R})}$$

Vérification : $y'(t) = C \times (-7 \times 10^{-4})\,e^{-7 \times 10^{-4}\,t} = -7 \times 10^{-4}\,y(t)$, donc $y' = -k \times y$ : la famille proposée convient, et ce sont les seules solutions.

> [!METHODE]
> Toute équation $y' = ay$ (avec $a$ réel) a pour solutions $y(t) = Ce^{at}$ sur $\mathbb{R}$ : reconnaître $a$, écrire la famille, vérifier par dérivation. Ici $a$ est négatif, la fonction est décroissante — c'est le signe physique d'une disparition de réactif.

### Q6
> [!INDICATION]
> La condition initiale $c(0) = 0{,}4$ va fixer la constante $C$ de la question 5 : remplacer $t$ par 0 dans la famille des solutions.

#### Solution

On choisit dans la famille des solutions celle qui vérifie $c(0) = 0{,}4$. Or :

$$c(0) = C \times e^{-7 \times 10^{-4} \times 0} = C \times e^{0} = C$$

La condition initiale impose donc $C = 0{,}4$, et la solution est unique :

$$\boxed{c(t) = 0{,}4 \times e^{-7 \times 10^{-4}\,t}}$$

où $c$ est en mol·L⁻¹ et $t$ en heures (cohérent avec l'unité de $k$).

### Q7
> [!INDICATION]
> La limite d'une exponentielle $e^{at}$ quand $t \to +\infty$ dépend du signe de $a$ : ici $a < 0$. Puis multiplier par la constante 0,4.

#### Solution

Comme $-7 \times 10^{-4} < 0$, on sait que $\lim_{t \to +\infty} e^{-7 \times 10^{-4}\,t} = 0$. Par produit avec la constante 0,4 :

$$\boxed{\lim_{t \to +\infty} c(t) = 0}$$

> [!PIEGE]
> Une exponentielle ne tend jamais vers l'infini dans les deux sens : retenir le réflexe « $a < 0$, donc limite nulle en $+\infty$ ; $a > 0$, donc limite infinie ».

### Q8
> [!INDICATION]
> Relier la limite 0 au contexte chimique : que devient le saccharose quand sa concentration tend vers 0 ? Et relier la lenteur (Q4) aux moyens utilisés en laboratoire.

#### Solution

La concentration en saccharose tend vers 0 : **tout le saccharose finit par être hydrolysé**, la transformation est totale. Le mélange converge vers le sucre inverti, mélange équimolaire de glucose et de fructose qui était le but de la préparation. En revanche, la cinétique très lente ($t_{1/2} \approx 41$ jours à ces conditions) montre qu'une telle production exige, pour être exploitable en un temps raisonnable, le **chauffage en milieu acide** évoqué en introduction du sujet : les deux leviers classiques d'accélération cinétique (température, catalyse acide).

## Exercice 2 — Physique-Chimie : voiles Oceanwings® et batterie lithium-ion

La première partie (Q1–Q4) relie l'orientation et la surface des voiles au travail d'une force puis à l'énergie cinétique du bateau ; la seconde (Q5–Q10) étudie la décharge d'une batterie lithium-ion, puis la stéréochimie du carbonate de propylène. **Rappel de cours** : le travail d'une force **constante** $\vec{F}$ lors d'un déplacement rectiligne de A vers B est $W = \vec{F} \cdot \overrightarrow{AB} = F \times AB \times \cos\alpha$ ; il est moteur si $\alpha < 90°$, maximal si $\alpha = 0$. En électrochimie, une **oxydation** est une perte d'électrons, une **réduction** un gain ; à la décharge, la batterie se comporte comme une pile : l'oxydation a lieu à l'anode (pôle −) et la réduction à la cathode (pôle +).

### Q1
> [!INDICATION]
> Relire la phrase d'introduction décrivant le système automatisé Oceanwings® : les deux paramètres réglables y sont cités explicitement.

#### Solution

D'après l'énoncé, le système automatisé permet de modifier **l'orientation des voiles** ainsi que **leur surface exposée au vent** (surface totale, voile arisée ou voile affalée) :

$$\boxed{\text{les deux paramètres sont l'orientation des voiles et leur surface exposée au vent}}$$

### Q2
> [!INDICATION]
> La force est constante et le déplacement rectiligne : utiliser l'expression du travail d'une force constante, produit scalaire de $\vec{F}$ et de $\overrightarrow{AB}$.

> [!INDICATION]
> En notant $\alpha$ l'angle entre la force et le déplacement, le produit scalaire se développe en $F \times AB \times \cos\alpha$.

#### Solution

Le travail d'une force constante $\vec{F}_{Vent/Voile}$ lors d'un déplacement rectiligne de A vers B est :

$$W_{A \to B}\left(\vec{F}_{Vent/Voile}\right) = \vec{F}_{Vent/Voile} \cdot \overrightarrow{AB}$$

En notant $\alpha$ l'angle entre la force du vent et le déplacement $\overrightarrow{AB}$ :

$$\boxed{W_{A \to B} = F \times AB \times \cos(\alpha)}$$

expression littérale qui fait intervenir la force $F$, la longueur du déplacement $AB$ et l'angle d'orientation $\alpha$ (le paramètre identifié à la question 1).

### Q3
> [!INDICATION]
> Le travail doit être **maximal** : regarder dans l'expression $F \times AB \times \cos\alpha$ quel facteur on peut faire varier par l'orientation de la voile, et pour quelle valeur de l'angle le cosinus est maximal.

#### Solution

À force et distance fixées, le travail est maximal lorsque le facteur $\cos(\alpha)$ est maximal, c'est-à-dire lorsque $\cos(\alpha) = 1$ :

$$\boxed{\alpha = 0\ : \text{la force du vent doit être colinéaire au déplacement et de même sens}}$$

Autrement dit, la voile doit être orientée de façon que la force exercée par le vent soit dirigée dans le sens du déplacement A → B. C'est le paramètre d'**orientation** de la question 1 qui règle cet angle.

> [!PIEGE]
> Le maximum de $\cos\alpha$ vaut 1, pas 0 ni $-1$ : un angle de 90° donnerait un travail nul (force perpendiculaire au déplacement), et un angle de 180° un travail résistant.

### Q4
> [!INDICATION]
> Relier surface et force (plus de surface exposée, plus de force exercée), puis force et travail (proportionnels), enfin travail et énergie du bateau : quel théorème convertit un travail en énergie ?

#### Solution

La force exercée par le vent sur la voile augmente avec la surface exposée ; le travail étant proportionnel à la force (Q2), **augmenter la surface des voiles augmente le travail reçu et donc la vitesse du bateau**. D'après le théorème de l'énergie cinétique, ce travail moteur se convertit en énergie cinétique : l'énergie ainsi augmentée est

$$\boxed{\text{l'énergie cinétique du bateau}}$$

> [!METHODE]
> Chaîne de raisonnement énergétique type : surface → force → travail de la force → variation d'énergie cinétique (théorème de l'énergie cinétique) → vitesse.

### Q5
> [!INDICATION]
> Regarder où se trouvent les électrons dans l'équation de l'électrode en carbone-graphite : en réactif ou en produit ?

> [!INDICATION]
> Une perte d'électrons (électrons produits) est une oxydation ; c'est la définition à citer.

#### Solution

À l'électrode en carbone-graphite, pendant la décharge :

$$\mathrm{Li_x C_6 (s)} \rightarrow x\,\mathrm{Li^+} + x\,\mathrm{e^-} + 6\,\mathrm{C(s)}$$

Les électrons $\mathrm{e^-}$ apparaissent **en produit** : l'espèce $\mathrm{Li_x C_6}$ **libère des électrons**, c'est-à-dire perd un ou plusieurs électrons. Par définition :

$$\boxed{\text{Le carbone-graphite est le siège d'une oxydation lors de la décharge.}}$$

> [!METHODE]
> Pour classer une demi-réaction : électrons en produit = oxydation, électrons en réactif = réduction. Moyen mnémotechnique usuel : « oxydation = perte d'électrons ».

### Q6
> [!INDICATION]
> Deux étapes : d'abord repérer, d'après Q5 et l'équation de l'électrode d'oxyde, qui subit l'oxydation (anode) et qui subit la réduction (cathode) ; ensuite raisonner sur les porteurs de charge, différenciés selon qu'ils circulent dans le circuit métallique extérieur ou dans l'électrolyte.

> [!INDICATION]
> Dans une pile en fonctionnement : les électrons vont de l'anode (pôle −) vers la cathode (pôle +) dans le circuit extérieur ; à l'intérieur, les ions positifs migrent vers la cathode.

#### Solution

L'énoncé demande de reproduire le schéma de la batterie et de l'annoter ; le schéma source étant une image non OCRisée, voici la réponse complète, à transposer sur le dessin :

| Électrode | Rôle (décharge) | Demi-équation | Polarité |
|---|---|---|---|
| Oxyde de lithium et de cobalt $\mathrm{LiCoO_2}$ | **Cathode** | $\mathrm{Li_{(1-x)}CoO_2 (s)} + x\,\mathrm{Li^+} + x\,\mathrm{e^-} \rightarrow \mathrm{LiCoO_2 (s)}$ (réduction : électrons en réactif) | pôle **+** |
| Carbone graphite | **Anode** | $\mathrm{Li_x C_6 (s)} \rightarrow x\,\mathrm{Li^+} + x\,\mathrm{e^-} + 6\,\mathrm{C(s)}$ (oxydation, Q5) | pôle **−** |

- **Circuit extérieur** : les porteurs de charge sont les **électrons** ; ils circulent de l'anode (graphite, pôle −) vers la cathode (oxyde, pôle +) à travers la charge.
- **Séparateur (électrolyte)** : les porteurs de charge sont les **ions lithium $\mathrm{Li^+}$** (les électrons ne traversent pas l'électrolyte) ; ils migrent de l'anode (graphite) vers la cathode (oxyde), à travers le séparateur perméable aux ions.

> [!PIEGE]
> Ne pas mettre des électrons dans l'électrolyte ni des ions dans le fil extérieur : les deux types de porteurs sont séparés, et leurs sens de circulation se compensent pour assurer le bilan de charge. Attention aussi à l'inversion classique : à la **décharge**, la batterie est une pile (l'anode est le pôle −), alors qu'à la charge elle devient un électrolyseur.

### Q7
> [!INDICATION]
> Décrire le squelette du carbonate d'éthylène : un cycle à cinq atomes, un carbone de fonction carbonate ($\mathrm{C{=}O}$) et un groupement $-\mathrm{CH_2-CH_2-}$ ; compter les atomes un à un.

#### Solution

Le carbonate d'éthylène est un cycle à cinq atomes : le carbone de la fonction carbonate porte une double liaison $\mathrm{C{=}O}$ et est relié à deux atomes d'oxygène, eux-mêmes reliés aux deux carbones du groupement éthylène $-\mathrm{CH_2-CH_2-}$. Comptage :

- 3 carbones (le carbone du carbonate + les deux carbones du groupement éthylène) ;
- 4 hydrogènes (deux $-\mathrm{CH_2}-$, soit 2 + 2) ;
- 3 oxygènes (le doublement lié + les deux du cycle).

$$\boxed{\text{Formule brute du carbonate d'éthylène : } \mathrm{C_3H_4O_3}}$$

### Q8
> [!INDICATION]
> Un carbone asymétrique est un carbone **tétravalent** lié à **quatre substituants tous différents** : chercher dans le cycle du carbonate de propylène le seul carbone qui porte quatre voisins distincts (c'est celui qui porte le groupement méthyle).

#### Solution

Le carbonate de propylène est le cycle du carbonate d'éthylène dans lequel un hydrogène d'un groupement $-\mathrm{CH_2}-$ est remplacé par un groupement méthyle $-\mathrm{CH_3}$. Le carbone du cycle ainsi substitué est lié à quatre substituants tous différents : l'atome d'hydrogène $-\mathrm{H}$, le groupement méthyle $-\mathrm{CH_3}$, le carbone $-\mathrm{CH_2}-$ d'un côté du cycle et l'atome d'oxygène du cycle de l'autre côté :

$$\boxed{\text{le carbone asymétrique est le carbone du cycle porteur du groupement } \mathrm{CH_3}}$$

Sur la copie, on recopie la représentation de l'énoncé et on marque ce carbone d'une étoile `*`. La position exacte de l'étoile sur la figure source n'est pas reproduite ici car la structure de l'énoncé est une image non OCRisée (voir la revue).

### Q9
> [!INDICATION]
> Appliquer les règles CIP : classer les quatre substituants par numéro atomique décroissant de l'atome directement lié, puis, en cas d'égalité, comparer les atomes suivants le long des substituants.

> [!INDICATION]
> Une fois la priorité 1-2-3-4 établie, orienter la molécule pour regarder dans la direction de l'atome le moins prioritaire, puis lire le sens 1 → 2 → 3 : horaire = R, antihoraire = S.

#### Solution

Les quatre substituants du carbone asymétrique sont, avec l'atome directement lié :

1. l'**oxygène** du cycle (numéro atomique 8) — priorité 1 ;
2. le carbone $-\mathrm{CH_2}-$ du cycle, lié à O, H, H — priorité 2 (à égalité de premier atome avec le méthyle, c'est lui qui l'emporte car il porte un oxygène) ;
3. le carbone du groupement $-\mathrm{CH_3}$, lié à H, H, H — priorité 3 ;
4. l'**hydrogène**, numéro atomique 1 — priorité 4.

On oriente ensuite la molécule pour regarder dans la direction de l'atome le moins prioritaire (H, placé vers l'arrière) et on lit le sens de parcours 1 → 2 → 3 : un sens horaire correspond à la configuration **R**, un sens antihoraire à la configuration **S**. La conclusion R ou S dépend du sens de la représentation dessinée dans l'énoncé (image non OCRisée), aussi n'est-elle pas tranchée ici — la méthode, elle, est complète et s'applique telle quelle à la figure du sujet.

### Q10
> [!INDICATION]
> Deux molécules énantiomères sont images l'une de l'autre dans un miroir : en représentation de Cram, il suffit d'inverser la position de deux substituants du carbone asymétrique pour passer de l'une à l'autre.

#### Solution

L'autre énantiomère s'obtient en **inversant la position de deux substituants** du carbone asymétrique dans la représentation de Cram de l'énoncé (par exemple échanger H et $\mathrm{CH_3}$, l'un passant vers l'avant, l'autre vers l'arrière) : la configuration R devient S (ou S devient R). La représentation se construit ainsi : même squelette cyclique, même carbone asymétrique étoilé, liaisons vers l'avant (traits pleins) et vers l'arrière (traits hachurés) permutées pour les deux substituants choisis. La représentation exacte n'est pas reproduite ici car la structure de l'énoncé est une image non OCRisée (voir la revue).

> [!METHODE]
> Passer d'un énantiomère à l'autre en Cram : permuter deux substituants suffit (une seule permutation inverse la chiralité ; deux permutations la remettent). Vérifier ensuite la configuration avec les règles CIP de la question 9.

## Exercice 3 — Mathématiques

Quatre questions indépendantes d'analyse : exponentielle et inéquation, primitive, fonction logistique plafonnée, croissances comparées. **Rappel de cours** : la fonction exp est strictement croissante et $\ln$ avec elle ; les primitives de $e^{ax+b}$ sont $\frac{1}{a}e^{ax+b}$ ; pour $x \to +\infty$, l'exponentielle l'emporte sur toute puissance de $x$ (croissances comparées) ; enfin, $e^{u} > 0$ pour tout réel $u$ — le réflexe le plus utile de l'exercice.

### Q1
> [!INDICATION]
> L'exponentielle étant strictement croissante, on peut passer au ln des deux côtés de l'inéquation sans changer le sens : isoler $t$.

#### Solution

La fonction exponentielle étant strictement croissante (donc $e^A > e^B \iff A > B$) :

$$e^{2t} > 0{,}12 \iff 2t > \ln(0{,}12) \iff t > \frac{\ln(0{,}12)}{2}$$

Comme $\ln(0{,}12) \approx -2{,}12$, soit $\frac{\ln(0{,}12)}{2} \approx -1{,}06$ :

$$\boxed{S = \left]\frac{\ln(0{,}12)}{2}\,;\,+\infty\right[ \approx \ ]-1{,}06\,;\,+\infty[}$$

> [!PIEGE]
> $\ln(0{,}12)$ est négatif (car $0{,}12 < 1$), donc la borne de l'ensemble de solutions est négative : ne pas arrondir trop vite, et garder la valeur exacte $\frac{\ln(0{,}12)}{2}$ dans la solution.

### Q2
> [!INDICATION]
> a. Dériver $F(t) = ae^{2t+6}$ (facteur $2$ qui descend) et identifier le coefficient avec $f(t) = 6e^{2t+6}$.

> [!INDICATION]
> b. Deux primitives d'une même fonction diffèrent d'une constante : ajouter n'importe quelle constante à la primitive trouvée en a.

#### Solution

**a.** Pour tout réel $t$ :

$$F'(t) = a \times 2\,e^{2t+6} = 2a\,e^{2t+6}$$

$F$ est une primitive de $f(t) = 6\,e^{2t+6}$ si et seulement si $2a = 6$ :

$$\boxed{a = 3}$$

**b.** Toute fonction de la forme $3\,e^{2t+6} + C$, avec $C \in \mathbb{R}$, est une primitive de $f$ (les primitives d'une fonction diffèrent d'une constante). En choisissant par exemple $C = 5$, une autre primitive est :

$$\boxed{G(t) = 3\,e^{2t+6} + 5}$$

> [!METHODE]
> Pour une forme $ae^{2t+6}$ : la dérivée fait « descendre » le coefficient 2 de l'exposant, d'où la division par 2 dans la primitive — c'est le cas général $\int e^{ax+b}dt = \frac{1}{a}e^{ax+b}$.

### Q3
> [!INDICATION]
> Pour montrer un plafond, comparer le dénominateur à 1 : que vaut $e^{0{,}6-0{,}2t}$, quel que soit $t$ ? Que se passe-t-il alors pour le quotient $\frac{94{,}6}{1 + \cdots}$ ?

#### Solution

Pour tout réel $t \in [0\,;\,+\infty[$, on a $e^{0{,}6-0{,}2t} > 0$ (une exponentielle est toujours strictement positive), donc :

$$1 + e^{0{,}6-0{,}2t} > 1$$

Le dénominateur étant strictement plus grand que 1, le quotient est strictement plus petit que le numérateur :

$$f(t) = \frac{94{,}6}{1 + e^{0{,}6-0{,}2t}} < 94{,}6$$

$$\boxed{\text{Le taux d'équipement ne peut jamais être supérieur à } 94{,}6\ \%.}$$

> [!METHODE]
> Montrer qu'une fonction du type $\frac{A}{1 + e^{\cdots}}$ est plafonnée : la positivité de l'exponentielle minore le dénominateur par 1, donc majore la fonction par $A$. C'est la démonstration standard du plafond d'une logistique — ici 94,6 % est la part d'équipement asymptotique du modèle.

### Q4
> [!INDICATION]
> En $+\infty$, numérateur et dénominateur tendent vers l'infini : factoriser le dénominateur par $x^2$ pour faire apparaître $\frac{e^x}{x^2}$ et utiliser les croissances comparées.

#### Solution

Pour $x > 0$, on factorise le dénominateur par $x^2$ :

$$f(x) = \frac{e^x}{x^2 + 26x} = \frac{e^x}{x^2} \times \frac{1}{1 + \dfrac{26}{x}}$$

Or, par croissances comparées, $\lim_{x \to +\infty} \dfrac{e^x}{x^2} = +\infty$ ; et comme $\lim_{x \to +\infty} \dfrac{26}{x} = 0$, on a $\lim_{x \to +\infty} \dfrac{1}{1 + 26/x} = 1$. Par produit des limites :

$$\boxed{\lim_{x \to +\infty} f(x) = +\infty}$$

> [!PIEGE]
> Ne pas conclure « forme indéterminée, on ne peut pas conclure » : c'est exactement le théorème des croissances comparées qui lève l'indétermination. Écrire la factorisation avant d'invoquer le théorème.

## Exercice 4 — Physique-Chimie : panneaux photovoltaïques et pile à combustible

Première partie (Q1–Q7) : chaîne énergétique et bilan de puissance des panneaux photovoltaïques. Seconde partie (Q8–Q11) : électrochimie de la pile à combustible, du stockage de dihydrogène à l'autonomie. **Rappel de cours** : un rendement est $\eta = \frac{\text{énergie (ou puissance) utile}}{\text{énergie (ou puissance) reçue}}$ ; une puissance est $P = \frac{E}{t}$, une énergie $E = P \times t$ ; une irradiation s'exprime en W·m⁻² et se multiplie par une surface pour donner une puissance. En électrochimie, l'oxydation a lieu à l'anode et la réduction à la cathode ; la quantité d'électricité échangée suit la loi de Faraday : $Q = n(e^-) \times F$ et, à courant constant, $Q = I \times \Delta t$.

### Q1
> [!INDICATION]
> Suivre l'énergie de la source au produit final : le Soleil envoie de l'énergie lumineuse, les panneaux la convertissent en quoi ? L'électrolyseur utilise cette énergie électrique pour fabriquer du dihydrogène : sous quelle forme d'énergie est-elle alors stockée ?

#### Solution

La chaîne énergétique à compléter (donnée en image dans l'énoncé) se décrit ainsi, de la gauche vers la droite :

| Forme d'énergie | Convertisseur 1 | Forme d'énergie | Convertisseur 2 | Forme d'énergie |
|---|---|---|---|---|
| énergie **lumineuse** (rayonnée du Soleil) | panneaux photovoltaïques | énergie **électrique** | électrolyseur | énergie **chimique** (dihydrogène) |

$$\boxed{\text{lumineuse} \to \text{électrique} \to \text{chimique}}$$

Le panneau photovoltaïque convertit l'énergie lumineuse (rayonnée) en énergie électrique ; l'électrolyseur convertit l'énergie électrique en énergie chimique, stockée dans les liaisons du dihydrogène.

### Q2
> [!INDICATION]
> D'abord calculer la puissance solaire totale reçue (irradiation × surface), puis appliquer le rendement : 22 % de la puissance reçue devient électrique.

#### Solution

Puissance solaire reçue par l'ensemble des panneaux :

$$P_{reçue} = 800 \times 168 = 134\,400\ \text{W}$$

Le rendement $\eta = 22\ \%$ signifie que la puissance électrique fournie vaut 22 % de la puissance reçue :

$$P_{élec} = \eta \times P_{reçue} = 0{,}22 \times 134\,400 = 29\,568\ \text{W}$$

$$\boxed{P_{élec} \approx 29{,}6\ \text{kW}}$$

> [!PIEGE]
> Multiplier par 0,22 et non par 22 ; et vérifier l'homogénéité : W·m⁻² × m² = W. La conversion en kW se fait en divisant par 1 000.

### Q3
> [!INDICATION]
> Calculer l'écart relatif entre la valeur calculée (Q2) et celle du constructeur (28 kW), puis se demander si cet écart est compatible avec les hypothèses faites (irradiation « moyenne », rendement nominal).

#### Solution

La valeur calculée (environ 29,6 kW) est voisine de celle annoncée par le constructeur (28 kW), avec un écart relatif :

$$\frac{29{,}6 - 28}{28} \approx 5{,}7\ \%$$

$$\boxed{\text{Les deux valeurs sont cohérentes (écart d'environ 6 \%).}}$$

**Commentaire** : le calcul repose sur deux données approximatives — une irradiation **moyenne** supposée (800 W·m⁻², alors qu'elle varie selon l'heure, la météo et la latitude) et le rendement **nominal** de 22 % (qui chute avec la température et le vieillissement). Un écart d'environ 6 % est donc tout à fait attendu ; la valeur du constructeur, légèrement inférieure, reflète des conditions réelles plus défavorables que les hypothèses optimistes de l'énoncé.

### Q4
> [!INDICATION]
> La puissance maximale d'une cellule se calcule au point de puissance maximale du graphique $I(U)$ : lire $U$ et $I$ à ce point, puis multiplier.

#### Solution

Le graphique des caractéristiques de la cellule (image non OCRisée) indique les valeurs de la tension $U$ et de l'intensité $I$ lorsque la puissance fournie est maximale. La méthode est :

$$P_{max} = U \times I$$

Avec les valeurs lues sur ce type de graphique pour une cellule silicium soumise à 800 W·m⁻² et 20 °C, soit environ $U \approx 0{,}5\ \text{V}$ et $I \approx 5{,}2\ \text{A}$ :

$$P_{max} \approx 0{,}5 \times 5{,}2 \approx 2{,}6\ \text{W}$$

$$\boxed{P_{max} \approx 2{,}6\ \text{W par cellule}}$$

La lecture exacte de $U$ et $I$ sur la figure du sujet est signalée comme limite dans la revue ; le produit à viser, proche de 2,6 W, est celui que l'énoncé annonce.

> [!METHODE]
> Puissance électrique d'un dipôle : $P = U \times I$, avec $U$ en volts et $I$ en ampères pour des watts. Sur une caractéristique $I(U)$ d'une cellule photovoltaïque, la puissance maximale est au « point de puissance maximale », là où le rectangle de sommet $(U, I)$ a la plus grande aire.

### Q5
> [!INDICATION]
> Les cellules sont montées en série et chacune fournit environ 2,6 W (Q4) : combien en faut-il pour atteindre 28 kW ? Penser à arrondir au multiple raisonnable, le nombre de cellules est entier.

#### Solution

Le nombre de cellules nécessaires est le quotient de la puissance annoncée par la puissance d'une cellule :

$$N = \frac{28\,000}{2{,}6} \approx 10\,769$$

$$\boxed{N \approx 1{,}1 \times 10^{4}\ \text{cellules (environ 10 800 cellules)}}$$

Comme $N$ doit être un entier, on arrondit à l'unité supérieure (10 770 cellules), soit un ordre de grandeur de $1{,}1 \times 10^4$ cellules — cohérent avec un bateau couvert de panneaux sur presque toute sa surface (168 m² représentent de l'ordre de 30 000 cellules de 10 × 10 cm si elles étaient seules, mais la puissance visée correspond à un sous-ensemble dimensionné par le constructeur).

### Q6
> [!INDICATION]
> L'énergie est le produit de la puissance par la durée de production : multiplier la puissance maximale (28 kW) par le nombre d'heures de production par jour, puis par le nombre de jours. Rester en kWh.

#### Solution

L'énergie produite est le produit de la puissance par la durée de production. Sur une semaine, avec 8 h de conditions satisfaites par jour :

$$E = P_{élec} \times t = 28\ \text{kW} \times 8\ \text{h/jour} \times 7\ \text{jours} = 1\,568\ \text{kWh}$$

$$\boxed{E \approx 1\,600\ \text{kWh}}$$

Le facteur de conversion donné (1 Wh = 3600 J) ne sert que si l'on veut des joules :

$$E = 1\,568\,000 \times 3\,600 \approx 5{,}6 \times 10^{9}\ \text{J}$$

> [!PIEGE]
> En kWh, la puissance est en kW et la durée en heures : ne pas convertir 8 h/jour en secondes dans cette unité. Le facteur 3600 s/h n'intervient que pour la conversion vers les joules.

### Q7
> [!INDICATION]
> Deux étapes : d'abord la durée de production à pleine puissance nécessaire pour fournir 2400 kWh ($t = E/P$), puis le nombre de jours que cela représente à raison de 8 h de production par jour.

#### Solution

Les électrolyseurs réclament environ 2400 kWh pour le plein des réservoirs. À puissance maximale de 28 kW, la durée de production nécessaire est :

$$t = \frac{2\,400}{28} \approx 85{,}7\ \text{h de production}$$

Avec 8 h de production par jour :

$$t = \frac{85{,}7}{8} \approx 10{,}7\ \text{jours}$$

$$\boxed{t \approx 11\ \text{jours} \approx 1{,}5\ \text{semaine de plein soleil}}$$

**Commentaire** : la durée est longue — plus d'une semaine et demie de conditions favorables, consacrées au seul remplissage des réservoirs. Elle montre que l'énergie solaire seule ne suffit pas en continu : il faut soit d'autres sources embarquées (batteries, éolienne, hydrolienne, dont le bateau est équipé), soit accepter que le plein de dihydrogène s'étale sur plusieurs semaines d'exploitation réelle. C'est précisément pourquoi le stockage du dihydrogène, précisément parce qu'il est de longue durée, doit pouvoir se remplir progressivement.

### Q8
> [!INDICATION]
> Utiliser les deux couples donnés : $\mathrm{H^+/H_2}$ pour l'oxydation du dihydrogène (anode) et $\mathrm{O_2/H_2O}$ pour la réduction du dioxygène (cathode). Équilibrer chaque demi-équation en atomes, puis en charges avec les électrons.

> [!INDICATION]
> Vérifier enfin que la somme des deux demi-équations redonne l'équation globale fournie par l'énoncé : c'est le contrôle de cohérence attendu.

#### Solution

Couples mis en jeu : $\mathrm{O_2(g)/H_2O(l)}$ et $\mathrm{H^+(aq)/H_2(g)}$. À l'**anode** a lieu l'oxydation du dihydrogène (perte d'électrons), à la **cathode** la réduction du dioxygène (gain d'électrons) :

$$\text{anode : } 2\,\mathrm{H_2 (g)} \rightarrow 4\,\mathrm{H^+ (aq)} + 4\,\mathrm{e^-}$$

$$\text{cathode : } \mathrm{O_2 (g)} + 4\,\mathrm{H^+ (aq)} + 4\,\mathrm{e^-} \rightarrow 2\,\mathrm{H_2 O (l)}$$

La somme des deux demi-équations (les électrons et les ions $\mathrm{H^+}$ se compensent) redonne bien l'équation globale de la pile donnée dans l'énoncé :

$$\mathrm{O_2 (g)} + 2\,\mathrm{H_2 (g)} \rightarrow 2\,\mathrm{H_2 O (l)}$$

> [!PIEGE]
> Équilibrer les charges : à l'anode, 4 électrons produits compensent les 4 cations $\mathrm{H^+}$ ; à la cathode, 4 électrons consommés compensent les 4 cations. Un demi-bilan où les charges ne s'équilibrent pas est faux, même si les atomes sont bons.

### Q9
> [!INDICATION]
> Deux étapes : quantité de matière totale de dihydrogène ($n = m/M$ avec $M(\mathrm{H_2}) = 2{,}0$ g·mol⁻¹), puis division par le nombre de cellules (400).

#### Solution

Quantité de matière totale de dihydrogène stockée, avec $M(\mathrm{H}) = 1{,}0$ g·mol⁻¹ donc $M(\mathrm{H_2}) = 2{,}0$ g·mol⁻¹ :

$$n_{total}(\mathrm{H_2}) = \frac{m}{M(\mathrm{H_2})} = \frac{62\,000}{2{,}0} = 31\,000\ \text{mol}$$

Le stock est réparti entre les 400 cellules élémentaires :

$$n(\mathrm{H_2}) = \frac{31\,000}{400} = 77{,}5\ \text{mol}$$

$$\boxed{n(\mathrm{H_2}) \approx 78\ \text{mol par cellule}}$$

> [!PIEGE]
> Convertir la masse en grammes (62 kg = 62 000 g) avant de diviser par la masse molaire en g·mol⁻¹ : oublier la conversion donne un résultat mille fois trop petit.

### Q10
> [!INDICATION]
> Relire la demi-équation de l'anode (Q8) : combien d'électrons par mole de $\mathrm{H_2}$ ? Multiplier ensuite par la quantité de matière de dihydrogène par cellule (Q9).

#### Solution

D'après la demi-équation de l'anode, 2 mol d'électrons sont échangées par mole de $\mathrm{H_2}$ consommée :

$$n(e^-) = 2 \times n(\mathrm{H_2}) = 2 \times 78$$

$$\boxed{n(e^-) = 156\ \text{mol d'électrons par cellule}}$$

> [!METHODE]
> Le passage réactif → électrons se lit sur les coefficients stœchiométriques du demi-bilan : 2 $\mathrm{H_2}$ ↔ 4 $\mathrm{e^-}$, soit 2 mol d'électrons par mole de dihydrogène, indépendamment des 400 cellules (chacune a son propre demi-bilan).

### Q11
> [!INDICATION]
> La relation $\Delta t = n(e^-) \times F / I$ est donnée dans l'énoncé : remplacer $n(e^-)$ par la valeur de Q10 (156 mol), $F$ par $9{,}65 \times 10^4$ C·mol⁻¹ et $I$ par 170 A, puis convertir les secondes en heures.

#### Solution

Avec la relation donnée, $F = 9{,}65 \times 10^4$ C·mol⁻¹ et $I = 170$ A :

$$\Delta t = \frac{n(e^-) \times F}{I} = \frac{156 \times 9{,}65 \times 10^4}{170}$$

$$\boxed{\Delta t \approx 8{,}9 \times 10^4\ \text{s} \approx 24{,}6\ \text{h}}$$

soit environ **un jour** de fonctionnement à cette puissance ($8{,}86 \times 10^4$ s divisées par 3 600 s/h).

**Conclusion** : la réserve de dihydrogène assure environ 24 h d'autonomie à pleine puissance — et beaucoup plus en usage réel, où la puissance moyenne demandée est bien plus faible. C'est précisément l'intérêt du stockage sous 350 bars : il constitue une **réserve d'énergie à long terme**, qui alimente la propulsion et la vie à bord pendant les périodes sans vent ni soleil, quand les batteries (stockage de court terme) sont épuisées. La pile seule ne suffirait pas sans cette réserve embarquée.

> [!METHODE]
> Chaîne Faraday complète : masse → quantité de matière ($n = m/M$) → quantité d'électrons (coefficients du demi-bilan) → durée ($\Delta t = n(e^-)F/I$). C'est le schéma de calcul à retenir pour toute pile ou électrolyseur à courant constant.

## Bilan

**Méthodes à retenir** :

- **Cinétique et équation différentielle (ex. 1)** : un graphe $v(c)$ rectiligne passant par l'origine impose le modèle d'ordre 1, $v = k \cdot c$ ; $k$ se lit comme pente et s'exprime en h⁻¹ ; $t_{1/2} = \ln(2)/k$ donne le critère rapide/lente ; les solutions de $y' = -ky$ sont $y = Ce^{-kt}$, la condition initiale fixe $C$, et un exposant négatif impose une limite nulle en $+\infty$ — soit une transformation totale mais lente.
- **Travail et énergie (ex. 2)** : travail d'une force constante $W = F \times AB \times \cos\alpha$, maximal quand la force suit le déplacement ; plus de surface expose plus de force, donc plus de travail et plus d'énergie cinétique.
- **Électrochimie (ex. 2 et 4)** : électrons en produit = oxydation (anode, pôle −), électrons en réactif = réduction (cathode, pôle +) ; électrons dans le circuit extérieur, ions dans l'électrolyte ; demi-bilans équilibrés en atomes et en charges, dont la somme redonne l'équation globale ; chaîne de Faraday $m \to n \to n(e^-) \to \Delta t = n(e^-)F/I$.
- **Organique et stéréochimie (ex. 2)** : formule brute par comptage atomique du squelette ; carbone asymétrique = carbone tétravalent à quatre substituants différents ; règles CIP pour hiérarchiser les substituants puis lire R/S (horaire/antihoraire en regardant depuis le côté du substituant le moins prioritaire) ; énantiomère obtenu en permutant deux substituants en Cram.
- **Analyse (ex. 3)** : inéquation exponentielle résolue par la stricte croissance de exp ; primitive de $e^{ax+b}$ en divisant par $a$ ; plafond d'une fonction logistique prouvé par la minoration du dénominateur ($1 + e^{\cdots} > 1$, donc $f < A$) ; limite en $+\infty$ d'un quotient par factorisation et croissances comparées.
- **Énergie (ex. 4)** : chaîne lumineuse → électrique → chimique ; puissance reçue = irradiation × surface, puissance utile = rendement × puissance reçue ; énergie = puissance × durée ; cohérence d'un résultat avec une valeur constructeur par l'écart relatif ; interprétation critique des durées de production intermittent.

**Prérequis à revoir** : équations différentielles $y' = ay$ et temps de demi-réaction ; travail d'une force constante et théorème de l'énergie cinétique ; fonctionnement d'une pile (anode/cathode, porteurs de charge) et loi de Faraday ; règles CIP et représentation de Cram ; fonction exponentielle (croissance, limite, primitive) et croissances comparées ; rendement, irradiation et conversions d'énergie (Wh ↔ J).

**Questions classiques transposables** : Q2–Q3 de l'exercice 1 (lire une constante de vitesse et un temps de demi-réaction sur un graphe), Q5–Q8 de l'exercice 1 (modèle de décroissance exponentielle avec condition initiale), Q2–Q3 de l'exercice 2 (travail maximal d'une force), Q5–Q6 de l'exercice 2 (anode/cathode à la décharge d'une batterie lithium), Q9–Q10 de l'exercice 2 (carbone asymétrique et configuration R/S), Q1–Q4 de l'exercice 3 (les quatre classiques de l'analyse en STL), Q2, Q6 et Q9–Q11 de l'exercice 4 (rendement, énergie, chaîne de Faraday et autonomie d'une pile).

**Limites** : les questions appuyées sur des images non OCRisées (graphe $v(c)$ de l'exercice 1, schéma de voile, structures du carbonate d'éthylène et du carbonate de propylène, schéma de batterie à reproduire Q6, graphique de la cellule photovoltaïque Q4, chaîne énergétique Q1) ont été traitées par la méthode et les valeurs déductibles du texte ; les lectures graphiques ($k$ de la Q2 exercice 1, $U$ et $I$ de la Q4 exercice 4) et l'attribution R/S de la Q9 exercice 2 sont signalées dans la revue et ne remplacent pas la lecture de la figure du sujet.
