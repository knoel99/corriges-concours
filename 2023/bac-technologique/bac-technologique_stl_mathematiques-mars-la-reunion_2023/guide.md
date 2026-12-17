# Bac technologique STL — Mathématiques (mars) — La Réunion 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5f1ec8868bb3a6784251bfd187ba96bc9c26b4e1#diff-3b9a7ec677b3cb66f7285711e65bda43203716c6d2e7fb542dd57cd1f876e37c) |

## Présentation du sujet

Épreuve de spécialité Sciences et Technologies de Laboratoire, Physique-Chimie et Mathématiques (session 2023, mars, La Réunion, **3 h**, calculatrice avec mode examen ou « type collège » autorisée), organisée autour du bateau **Energy Observer**, symbole de la transition écologique. Le sujet compte **quatre exercices pour 33 questions** et 20 points au total, dont **6 points de mathématiques** (exercice 1 moitié maths, exercice 3 entièrement) et 14 points de physique-chimie :

- **Exercice 1 (4 points, Physique-Chimie et Mathématiques)** : cinétique de l'hydrolyse du saccharose en sucre inverti — lecture d'un graphe vitesse/concentration, temps de demi-réaction, puis équation différentielle $y' = -ky$ et décroissance exponentielle. C'est l'exercice où mathématiques et chimie se rejoignent : la loi de vitesse d'ordre 1, $v = k \cdot c$, conduit à l'équation $c' = -kc$ puisque $v = -c'$.
- **Exercice 2 (6 points, Physique-Chimie)** : travail d'une force exercée par le vent sur les voiles (produit scalaire, énergie cinétique), puis décharge d'une batterie lithium-ion : anode/cathode, porteurs de charge, et chimie organique (carbonate de propylène, carbone asymétrique, stéréochimie R/S, représentation de Cram).
- **Exercice 3 (4 points, Mathématiques)** : quatre questions indépendantes de niveau très classique — inéquation exponentielle, primitive d'une forme $ae^{2t+6}$, plafond d'une fonction logistique, limite par croissances comparées.
- **Exercice 4 (6 points, Physique-Chimie)** : chaîne énergétique des panneaux photovoltaïques (rendement, puissance, énergie sur une semaine, durée de remplissage des réservoirs), puis pile à combustible : demi-équations redox, quantité de matière d'électrons, durée d'autonomie.

**Difficulté et gestion du temps** : 3 h pour 33 questions, environ 5 minutes par question. Les questions de calcul direct rapportent vite des points : Q2–Q3 de l'exercice 1, toute la partie énergie de l'exercice 4 (Q2, Q3, Q5, Q6, Q9 à Q11), et la totalité de l'exercice 3. **Questions abordables à ne pas laisser passer** : toutes celles de l'exercice 3, Q2–Q4 de l'exercice 1, Q2–Q4 de l'exercice 2, Q2, Q5–Q6 et Q9–Q11 de l'exercice 4. Les questions de schéma (Q6 exercice 2, Q1 exercice 4) se préparent au brouillon avant de recopier proprement. Il vaut mieux finir l'exercice 3 (mathématiques seules, sans lecture de figure) avant la stéréochimie de fin d'exercice 2, souvent plus chronophage.

## Exercice 1 — Physique-Chimie et Mathématiques : hydrolyse du saccharose

Cet exercice enchaîne une lecture graphique de cinétique chimique (Q1–Q4) et une résolution d'équation différentielle du premier ordre (Q5–Q8), les deux liées par le même modèle. **Rappel de cours** : la vitesse volumique de disparition d'un réactif est $v = -\dfrac{dc}{dt}$ ; pour une réaction d'ordre 1, $v = k \cdot c$, et l'intégration donne $c(t) = c_0\,e^{-kt}$. Dans ce modèle, le temps de demi-réaction $t_{1/2}$ est la durée au bout de laquelle la moitié du réactif a disparu ; une transformation est **rapide** si $t_{1/2}$ est court devant la durée d'observation, **lente** sinon.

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

La constante de vitesse est le coefficient directeur de la droite passant par l'origine. Sur cette droite (page 3), pour $c = 0{,}020$ mol·L⁻¹, on lit $v \approx 1{,}48 \times 10^{-5}$ mol·L⁻¹·h⁻¹.

$$k = \frac{v}{c} \approx \frac{1{,}48 \times 10^{-5}}{0{,}020}$$

$$\boxed{k \approx 7{,}4 \times 10^{-4}\ \text{h}^{-1}}$$

Unité : une vitesse volumique s'exprime en mol·L⁻¹·h⁻¹ et une concentration en mol·L⁻¹ ; le quotient se simplifie en **h⁻¹** (les mol·L⁻¹ se simplifient, il reste l'inverse d'un temps). C'est bien l'unité attendue pour la constante de vitesse d'un modèle d'ordre 1.

> [!PIEGE]
> Ne pas oublier l'unité : une constante de vitesse d'ordre 1 n'est jamais « sans unité », et elle n'est pas en mol·L⁻¹. Vérifier aussi que la valeur lue est cohérente avec le $k = 7 \times 10^{-4}$ imposé pour la suite.

### Q3
> [!INDICATION]
> La relation $t_{1/2} = \ln(2)/k$ est donnée dans l'énoncé : il suffit de remplacer $k$ par $7 \times 10^{-4}$ h⁻¹ et de calculer. Penser à convertir en jours pour la question suivante.

#### Solution

Avec $k = 7 \times 10^{-4}\ \text{h}^{-1}$ :

$$t_{1/2} = \frac{\ln(2)}{k} = \frac{\ln(2)}{7 \times 10^{-4}}\ \text{h}$$

$$\boxed{t_{1/2} \approx 990\ \text{h} \approx 41\ \text{jours}}$$

(990 h divisées par 24 h/jour donnent environ 41 jours ; on peut aussi lire environ 6 semaines.)

### Q4
> [!INDICATION]
> Comparer $t_{1/2}$ à la durée d'une expérience de laboratoire : 41 jours, est-ce court ou long ? C'est le critère rapide/lente du cours.

#### Solution

Le temps de demi-réaction, environ 41 jours, est très grand devant la durée typique d'une expérience de laboratoire (quelques heures). La transformation chimique de l'hydrolyse du saccharose dans ces conditions est donc **lente**. C'est cohérent avec l'introduction du sujet : la production est réalisée **en chauffant et en milieu acide**, deux moyens d'accélérer une cinétique trop lente à température ambiante.

### Q5
> [!INDICATION]
> Reconnaître une équation de la forme $y' = ay$. Identifier le coefficient $a$ avec son signe, puis appliquer le résultat du cours sans imposer encore de condition initiale.

#### Solution

L'équation $(E)$ s'écrit $y' = -k \times y$ avec $k = 7 \times 10^{-4}$, c'est-à-dire $y' = a\,y$ avec $a = -7 \times 10^{-4} < 0$.

D'après le cours, les solutions sur $[0\,;\,+\infty[$ de $y' = ay$ sont les fonctions $t \mapsto Ce^{at}$, où $C$ est une constante réelle quelconque :

$$\boxed{y(t) = C\,e^{-7 \times 10^{-4}\,t} \qquad (C \in \mathbb{R})}$$

Vérification : $y'(t) = C \times (-7 \times 10^{-4})\,e^{-7 \times 10^{-4}\,t} = -7 \times 10^{-4}\,y(t)$, donc $y' = -k \times y$ : la famille proposée convient, et ce sont les seules solutions.

> [!METHODE]
> Pour $y' = ay$, vérifier la famille de solutions par dérivation. Ici $a < 0$, donc la dérivée est de signe opposé à la solution. La solution décroît si $C > 0$, croît si $C < 0$ et reste nulle si $C = 0$.

### Q6
> [!INDICATION]
> La condition initiale $c(0) = 0{,}4$ va fixer la constante $C$ de la question 5 : remplacer $t$ par 0 dans la famille des solutions.

#### Solution

On choisit dans la famille des solutions celle qui vérifie $c(0) = 0{,}4$. Or :

$$c(0) = C \times e^{0} = C$$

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
> Quand $t \to +\infty$, la limite de $e^{at}$ dépend du signe du coefficient de $t$. Elle vaut 0 si $a < 0$ et $+\infty$ si $a > 0$.

### Q8
> [!INDICATION]
> Comparer la limite de la concentration au bout d'un temps très long et sa valeur à un instant fini. Quels sucres obtient-on par hydrolyse du saccharose ?

#### Solution

D'après le modèle, **l'hydrolyse du saccharose est totale à la limite**. La concentration en saccharose reste strictement positive à tout instant fini, mais devient négligeable après plusieurs temps de demi-réaction. On obtient alors pratiquement le sucre inverti, mélange équimolaire de glucose et de fructose. Avec le temps de demi-réaction de la Q3, cette transformation est très lente dans les conditions de l'expérience.

## Exercice 2 — Physique-Chimie : voiles et batterie lithium-ion

La première partie (Q1–Q4) relie l'orientation et la surface des voiles au travail d'une force puis à l'énergie cinétique du bateau ; la seconde (Q5–Q10) étudie la décharge d'une batterie lithium-ion, puis la stéréochimie du carbonate de propylène. **Rappel de cours** : le travail d'une force **constante** $\vec{F}$ lors d'un déplacement rectiligne de A vers B est $W = \vec{F} \cdot \overrightarrow{AB} = F \times AB \times \cos\alpha$ ; il est moteur si $\alpha < 90^\circ$, maximal si $\alpha = 0$. En électrochimie, une **oxydation** est une perte d'électrons, une **réduction** un gain ; à la décharge, la batterie se comporte comme une pile : l'oxydation a lieu à l'anode (pôle −) et la réduction à la cathode (pôle +).

### Q1
> [!INDICATION]
> Relire la phrase d'introduction décrivant le système automatisé des voiles : les deux paramètres réglables y sont cités explicitement.

#### Solution

D'après l'énoncé, le système automatisé permet de modifier **l'orientation des voiles** ainsi que **leur surface exposée au vent** (surface totale, voile arisée ou voile affalée) :

$$\boxed{\text{les deux paramètres sont l'orientation des voiles et leur surface exposée au vent}}$$

### Q2
> [!INDICATION]
> La force est constante et le déplacement rectiligne : utiliser l'expression du travail d'une force constante, produit scalaire de $\vec{F}$ et de $\overrightarrow{AB}$.

> [!INDICATION]
> Repérer l'angle $\alpha$ sur la vue de dessus. Quelle composante de la force contribue au travail sur le trajet AB ?

#### Solution

Le travail d'une force constante $\vec{F}_{Vent/Voile}$ lors d'un déplacement rectiligne de A vers B est :

$$W_{A \to B}\left(\vec{F}_{Vent/Voile}\right) = \vec{F}_{Vent/Voile} \cdot \overrightarrow{AB}$$

En notant $\alpha$ l'angle entre la force du vent et le déplacement $\overrightarrow{AB}$ :

$$\boxed{W_{A \to B} = F \times AB \times \cos(\alpha)}$$

Ici $F$ est la norme de la force et $AB$ la longueur du déplacement. L'orientation de la voile permet de régler l'angle $\alpha$.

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
> Pour une même orientation propulsive, relier la surface exposée à la force du vent, puis au travail de cette force. Quel théorème relie la somme des travaux à la vitesse ?

#### Solution

À vent et orientation propulsive identiques, augmenter la surface exposée augmente la force du vent et son travail moteur sur le trajet AB. La variation d'énergie cinétique est égale à la somme des travaux de toutes les forces. À vitesse initiale et travaux des autres forces identiques, **la vitesse finale du bateau augmente**, tout comme son **énergie cinétique** $E_c = \frac{1}{2}mv^2$.

> [!METHODE]
> Pour comparer deux vitesses finales, partir de la même vitesse initiale et tenir compte aussi du travail des forces de résistance.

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
> Repérer, dans les deux demi-équations, quelle électrode libère les électrons et les ions lithium et laquelle les capte. En déduire le sens des deux flèches.

#### Solution

En décharge, l'électrode en oxyde de lithium et de cobalt est à gauche et celle en graphite à droite, comme sur le schéma de la page 6.

```text
       ┌───────────── ← e⁻ ─── [charge] ─────────────────┐
       │                                                 │
 (+) Oxyde │ électrolyte │   ← Li⁺    │ électrolyte │ Graphite (−)
   [Cathode]             │ séparateur │             [Anode]
```

À la **cathode (+)**, l'oxyde capte des électrons et subit une réduction.

$$\mathrm{Li}_{1-x}\mathrm{CoO_2(s)} + x\,\mathrm{Li^+} + x\,\mathrm{e^-} \rightarrow \mathrm{LiCoO_2(s)}$$

À l'**anode (−)**, l'oxydation libère les électrons (Q5).

- **Circuit extérieur** : les porteurs de charge sont les **électrons** ; ils circulent de l'anode (graphite, pôle −) vers la cathode (oxyde, pôle +) à travers la charge.
- **Séparateur** : les porteurs de charge sont les **ions lithium $\mathrm{Li^+}$** (les électrons ne traversent pas l'électrolyte) ; ils migrent de l'anode (graphite) vers la cathode (oxyde), à travers le séparateur perméable aux ions.

> [!PIEGE]
> Ne pas mettre des électrons dans l'électrolyte ni des ions dans le fil extérieur : les deux flèches vont ici de droite à gauche, mais les charges des électrons et des ions lithium sont de signes opposés. Attention aussi à l'inversion classique : à la **décharge**, la batterie est une pile (l'anode est le pôle −), alors qu'à la charge elle devient un électrolyseur.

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
> Un carbone asymétrique porte quatre substituants différents. Pour chaque carbone du cycle, comparer les groupes auxquels il est lié, y compris les deux chemins possibles dans le cycle.

#### Solution

Le carbonate de propylène est le cycle du carbonate d'éthylène dans lequel un hydrogène d'un groupement $-\mathrm{CH_2}-$ est remplacé par un groupement méthyle $-\mathrm{CH_3}$. Le carbone du cycle ainsi substitué est lié à quatre substituants tous différents : l'atome d'hydrogène $-\mathrm{H}$, le groupement méthyle $-\mathrm{CH_3}$, le carbone $-\mathrm{CH_2}-$ d'un côté du cycle et l'atome d'oxygène du cycle de l'autre côté :

$$\boxed{\text{le carbone asymétrique est le carbone du cycle porteur du groupement } \mathrm{CH_3}}$$

```text
        H       O
         ⋱    /   \
     H₃C ► C*       C═O
            \      /
             CH₂──O
```

L'étoile repère le carbone asymétrique. Le triangle plein place $\mathrm{CH_3}$ devant le plan du cycle et la liaison en pointillés place $\mathrm{H}$ derrière ce plan.

### Q9
> [!INDICATION]
> Appliquer les règles CIP : classer les quatre substituants par numéro atomique décroissant de l'atome directement lié, puis, en cas d'égalité, comparer les atomes suivants le long des substituants.

> [!INDICATION]
> Placer le substituant de priorité 4 à l'arrière. Le sens de parcours 1 → 2 → 3 se lit alors directement, horaire pour R et antihoraire pour S.

#### Solution

Les quatre substituants du carbone asymétrique sont, avec l'atome directement lié :

1. l'**oxygène** du cycle (numéro atomique 8) — priorité 1 ;
2. le carbone $-\mathrm{CH_2}-$ du cycle, lié à O, H, H — priorité 2 (à égalité de premier atome avec le méthyle, c'est lui qui l'emporte car il porte un oxygène) ;
3. le carbone du groupement $-\mathrm{CH_3}$, lié à H, H, H — priorité 3 ;
4. l'**hydrogène**, numéro atomique 1 — priorité 4.

Sur la figure de la page 6, l'hydrogène (priorité 4) est déjà dirigé vers l'arrière. On lit donc directement le trajet 1 → 2 → 3, de l'oxygène en haut à droite au $\mathrm{CH_2}$ en bas à droite, puis au $\mathrm{CH_3}$ à gauche. Le sens est horaire, donc la configuration est **R**.

### Q10
> [!INDICATION]
> Deux molécules énantiomères sont images l'une de l'autre dans un miroir : en représentation de Cram, il suffit d'inverser la position de deux substituants du carbone asymétrique pour passer de l'une à l'autre.

#### Solution

On conserve le cycle dans le plan et on **échange H et $\mathrm{CH_3}$** sur les deux liaisons en perspective. On obtient l'énantiomère de configuration **S**.

```text
      H₃C       O
         ⋱    /   \
       H ► C*       C═O
            \      /
             CH₂──O
```

La liaison en triangle plein place H vers l'avant et la liaison en pointillés place $\mathrm{CH_3}$ vers l'arrière.

> [!METHODE]
> Passer d'un énantiomère à l'autre en Cram : permuter deux substituants suffit (une seule permutation inverse la chiralité ; deux permutations la remettent). Vérifier ensuite la configuration avec les règles CIP de la question 9.

## Exercice 3 — Mathématiques

Quatre questions indépendantes d'analyse : exponentielle et inéquation, primitive, fonction logistique plafonnée, croissances comparées. **Rappel de cours** : les fonctions $\exp$ et $\ln$ sont strictement croissantes sur leurs domaines respectifs.

Pour $a \ne 0$, les primitives de $e^{ax+b}$ sur $\mathbb{R}$ sont les fonctions $x \mapsto \frac{1}{a}e^{ax+b}+C$, où $C$ est une constante réelle.

L'exponentielle est strictement positive sur $\mathbb{R}$. En $+\infty$, elle l'emporte sur toute puissance entière positive de $x$ (croissances comparées).

### Q1
> [!INDICATION]
> L'exponentielle étant strictement croissante, on peut passer au ln des deux côtés de l'inéquation sans changer le sens : isoler $t$.

#### Solution

La fonction exponentielle étant strictement croissante (donc $e^A > e^B \iff A > B$) :

$$e^{2t} > 0{,}12 \iff 2t > \ln(0{,}12) \iff t > \frac{\ln(0{,}12)}{2}$$

La borne $\frac{\ln(0{,}12)}{2}$ vaut environ $-1{,}06$. On conserve sa valeur exacte dans l'ensemble des solutions.

$$\boxed{S = \left]\frac{\ln(0{,}12)}{2}\,;\,+\infty\right[}$$

> [!PIEGE]
> $\ln(0{,}12)$ est négatif (car $0{,}12 < 1$), donc la borne de l'ensemble de solutions est négative : ne pas arrondir trop vite, et garder la valeur exacte $\frac{\ln(0{,}12)}{2}$ dans la solution.

### Q2
> [!INDICATION]
> a. Dériver $F(t) = ae^{2t+6}$ (facteur $2$ qui descend) et identifier le coefficient avec $f(t) = 6e^{2t+6}$.

> [!INDICATION]
> b. Deux primitives d'une même fonction diffèrent d'une constante : ajouter une constante non nulle à la primitive trouvée en a.

#### Solution

**a.** Pour tout réel $t$ :

$$F'(t) = a \times 2\,e^{2t+6} = 2a\,e^{2t+6}$$

$F$ est une primitive de $f(t) = 6\,e^{2t+6}$ si et seulement si $2a = 6$ :

$$\boxed{a = 3}$$

**b.** Toute fonction de la forme $3\,e^{2t+6} + C$, avec $C \in \mathbb{R}$, est une primitive de $f$ (les primitives d'une fonction diffèrent d'une constante). En choisissant par exemple $C = 5$, une autre primitive est :

$$\boxed{G(t) = 3\,e^{2t+6} + 5}$$

> [!METHODE]
> La dérivée de $e^{2t+6}$ fait apparaître le facteur 2. On divise donc par 2 pour obtenir une primitive. Plus généralement, pour $\lambda \ne 0$, les primitives de $e^{\lambda t+b}$ s'écrivent $\frac{1}{\lambda}e^{\lambda t+b}+C$, avec $C$ réel.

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
> Montrer qu'une fonction du type $\frac{A}{1 + e^{\cdots}}$ est plafonnée pour $A > 0$ : la positivité de l'exponentielle minore le dénominateur par 1, donc majore la fonction par $A$. C'est la démonstration standard du plafond d'une logistique — ici 94,6 % est la part d'équipement asymptotique du modèle.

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

Première partie (Q1–Q7) : chaîne énergétique et bilan de puissance des panneaux photovoltaïques. Seconde partie (Q8–Q11) : électrochimie de la pile à combustible, du stockage de dihydrogène à l'autonomie. **Rappel de cours** : un rendement est $\eta = \frac{\text{énergie (ou puissance) utile}}{\text{énergie (ou puissance) reçue}}$ ; à puissance constante, $P = \frac{E}{t}$ et donc $E = P \times t$ ; l'éclairement énergétique s'exprime en W·m⁻² et se multiplie par une surface pour donner une puissance. En électrochimie, l'oxydation a lieu à l'anode et la réduction à la cathode ; la quantité d'électricité échangée suit la loi de Faraday : $Q = n(e^-) \times F$ et, à courant constant, $Q = I \times \Delta t$.

### Q1
> [!INDICATION]
> Identifier la forme d'énergie reçue et la forme utile fournie par chaque convertisseur. Que deviennent les parts d'énergie qui ne sont pas converties en énergie utile ?

#### Solution

Les deux convertisseurs sont les panneaux photovoltaïques et l'électrolyseur. Les deux flèches vers le bas indiquent les pertes sous forme d'**énergie thermique** vers l'environnement.

```text
Rayonnement → Panneaux → Énergie    → Électrolyseur → Énergie chimique
  solaire        ↓       électrique         ↓          du dihydrogène
              Énergie                    Énergie
              thermique                  thermique
```

$$\boxed{\text{lumineuse} \to \text{électrique} \to \text{chimique}}$$

Les panneaux convertissent une partie du rayonnement solaire en énergie électrique. L'électrolyseur utilise cette énergie pour produire du dihydrogène à partir d'eau. Le dihydrogène constitue une réserve d'énergie chimique.

### Q2
> [!INDICATION]
> D'abord calculer la puissance solaire totale reçue (irradiation × surface), puis appliquer le rendement : 22 % de la puissance reçue devient électrique.

#### Solution

Puissance solaire reçue par l'ensemble des panneaux :

$$P_{\text{reçue}} = 800 \times 168 = 134\,400\ \text{W}$$

Le rendement $\eta = 22\ \%$ signifie que la puissance électrique fournie vaut 22 % de la puissance reçue :

$$
\begin{aligned}
P_{\text{élec}} &= \eta \times P_{\text{reçue}} \\
&= 0{,}22 \times 134\,400\ \text{W} \\
&= 29\,568\ \text{W}
\end{aligned}
$$

$$\boxed{P_{\text{élec}} \approx 29{,}6\ \text{kW}}$$

> [!PIEGE]
> Multiplier par 0,22 et non par 22 ; et vérifier l'homogénéité : W·m⁻² × m² = W. La conversion en kW se fait en divisant par 1 000.

### Q3
> [!INDICATION]
> Calculer l'écart relatif entre la valeur calculée (Q2) et celle du constructeur (28 kW), puis se demander si cet écart est compatible avec les hypothèses faites (irradiation « moyenne », rendement nominal).

#### Solution

La valeur calculée (environ 29,6 kW) est voisine de celle annoncée par le constructeur (28 kW), avec un écart relatif :

$$\frac{29\,568 - 28\,000}{28\,000} = 5{,}6\ \%$$

$$\boxed{\text{Les deux valeurs sont cohérentes (écart d'environ 6 \%).}}$$

L'estimation suppose un éclairement uniforme de 800 W·m⁻² et un rendement de 22 %. Des différences d'éclairement, d'orientation ou de température peuvent expliquer cet écart.

### Q4
> [!INDICATION]
> Repérer le sommet de la courbe $P(U)$ et lire son abscisse. À la même tension, relever l'intensité sur la courbe $I(U)$.

#### Solution

Sur le graphique de la page 9, le sommet de la courbe rouge de puissance correspond à $U = 0{,}525\ \text{V}$. À cette même abscisse, on lit sur la courbe bleue $I = 4{,}91\ \text{A}$.

$$
\begin{aligned}
P_{\max} &= U \times I \\
&= 0{,}525 \times 4{,}91\ \text{W} \\
&= 2{,}57775\ \text{W}
\end{aligned}
$$

$$\boxed{P_{\max} \approx 2{,}6\ \text{W par cellule}}$$

L'intensité de 5,22 A se lit à tension nulle, quand la puissance est nulle.

> [!METHODE]
> Puissance électrique d'un dipôle : $P = U \times I$, avec $U$ en volts et $I$ en ampères pour des watts. Sur une caractéristique $I(U)$ d'une cellule photovoltaïque, la puissance maximale est au « point de puissance maximale », là où le rectangle de sommet $(U, I)$ a la plus grande aire.

### Q5
> [!INDICATION]
> Les cellules identiques sont montées en série. Convertir les 28 kW annoncés en watts, puis déterminer le plus petit entier permettant d'atteindre cette puissance.

#### Solution

Les puissances des cellules identiques en série s'additionnent. Avec la valeur arrondie de 2,6 W par cellule, il faut que $2{,}6N \geq 28\,000$.

$$\frac{28\,000}{2{,}6} \approx 10\,769{,}23$$

On arrondit à l'entier supérieur, soit **10 770 cellules** avec cette approximation. En gardant le produit non arrondi de la Q4, on obtient $28\,000/2{,}57775 \approx 10\,862{,}19$, soit **10 863 cellules**. Les deux estimations donnent environ **11 000 cellules**.

### Q6
> [!INDICATION]
> L'énergie est le produit de la puissance par la durée de production : multiplier la puissance maximale (28 kW) par le nombre d'heures de production par jour, puis par le nombre de jours. Rester en kWh.

#### Solution

L'énergie produite est le produit de la puissance par la durée de production. Sur une semaine, avec 8 h de conditions satisfaites par jour :

$$
\begin{aligned}
E &= P_{\text{élec}} \times t \\
&= 28\ \text{kW} \times 8\ \text{h/jour} \times 7\ \text{jours} \\
&= 1\,568\ \text{kWh}
\end{aligned}
$$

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

$$\frac{2\,400}{28 \times 8} \approx 10{,}7\ \text{jours}$$

Le plein est atteint **au cours du onzième jour**.

C'est une durée longue, d'environ une semaine et demie. Cette estimation suppose que toute la production électrique des panneaux alimente les électrolyseurs. Un ensoleillement moindre ou la consommation des appareils de bord allongerait ce délai.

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

$$
\begin{aligned}
n_{\text{total}}(\mathrm{H_2}) &= \frac{m}{M(\mathrm{H_2})} \\
&= \frac{62\,000}{2{,}0}\ \text{mol} \\
&= 31\,000\ \text{mol}
\end{aligned}
$$

Le stock est réparti entre les 400 cellules élémentaires :

$$n(\mathrm{H_2}) = \frac{31\,000}{400} = 77{,}5\ \text{mol}$$

$$\boxed{n(\mathrm{H_2}) \approx 78\ \text{mol par cellule}}$$

> [!PIEGE]
> Convertir la masse en grammes (62 kg = 62 000 g) avant de diviser par la masse molaire en g·mol⁻¹ : oublier la conversion donne un résultat mille fois trop petit.

### Q10
> [!INDICATION]
> Relire la demi-équation de l'anode (Q8) : combien d'électrons par mole de $\mathrm{H_2}$ ? Multiplier ensuite par la quantité de matière de dihydrogène par cellule (Q9).

#### Solution

D'après la demi-équation de l'anode, 2 mol d'électrons sont échangées par mole de $\mathrm{H_2}$ consommée. En reprenant les 78 mol de la Q9, on trouve

$$n(e^-) = 2 \times n(\mathrm{H_2}) \approx 2 \times 78\ \text{mol}$$

$$\boxed{n(e^-) \approx 156\ \text{mol d'électrons par cellule}}$$

Avec la valeur non arrondie de 77,5 mol, on obtient 155 mol d'électrons.

> [!METHODE]
> Le passage réactif → électrons se lit sur les coefficients stœchiométriques du demi-bilan : 2 $\mathrm{H_2}$ ↔ 4 $\mathrm{e^-}$, soit 2 mol d'électrons par mole de dihydrogène, indépendamment des 400 cellules (chacune a son propre demi-bilan).

### Q11
> [!INDICATION]
> La relation $\Delta t = n(e^-) \times F / I$ est donnée dans l'énoncé : remplacer $n(e^-)$ par la valeur de Q10 (156 mol), $F$ par $9{,}65 \times 10^4$ C·mol⁻¹ et $I$ par 170 A, puis convertir les secondes en heures.

#### Solution

Avec la relation donnée, $F = 9{,}65 \times 10^4$ C·mol⁻¹ et $I = 170$ A :

$$\Delta t = \frac{n(e^-) \times F}{I} \approx \frac{156 \times 9{,}65 \times 10^4}{170}\ \text{s}$$

$$\boxed{\Delta t \approx 8{,}86 \times 10^4\ \text{s} \approx 24{,}6\ \text{h}}$$

Pour passer des secondes aux heures, on divise la durée en secondes par 3 600.

Avec 155 mol d'électrons, le même calcul donne $8{,}80 \times 10^4$ s, soit 24,4 h.

**La réserve de dihydrogène assure donc environ un jour d'autonomie à 170 A**. Elle permet d'alimenter la propulsion et les appareils de bord lorsque le vent et l'ensoleillement sont insuffisants.

> [!METHODE]
> Chaîne Faraday complète : masse → quantité de matière ($n = m/M$) → quantité d'électrons (coefficients du demi-bilan) → durée ($\Delta t = n(e^-)F/I$). C'est le schéma de calcul à retenir pour toute pile ou électrolyseur à courant constant.

## Bilan

**Méthodes à retenir** :

- **Cinétique et équation différentielle (ex. 1)**. La pente de la droite $v(c)$ passant par l'origine donne $k$ en h⁻¹ pour le modèle d'ordre 1. Avec la valeur imposée pour la suite, $t_{1/2} = \ln(2)/k \approx 990$ h. La transformation est lente.
  Les solutions de $y' = -ky$ s'écrivent $y = Ce^{-kt}$. La condition initiale fixe $C$. Comme $-kt \to -\infty$, la concentration tend vers zéro.
- **Travail et énergie (ex. 2)** : travail d'une force constante $W = F \times AB \times \cos\alpha$, maximal quand la force suit le déplacement. À vent et orientation propulsive identiques, une surface accrue augmente le travail moteur. La variation d'énergie cinétique dépend de la somme des travaux.
- **Électrochimie (ex. 2 et 4)** : dans une pile en décharge, électrons en produit = oxydation (anode, pôle −), électrons en réactif = réduction (cathode, pôle +) ; électrons dans le circuit extérieur, ions dans l'électrolyte ; demi-bilans équilibrés en atomes et en charges, dont la somme redonne l'équation globale ; chaîne de Faraday $m \to n \to n(e^-) \to \Delta t = n(e^-)F/I$.
- **Organique et stéréochimie (ex. 2)** : formule brute par comptage atomique du squelette ; carbone asymétrique = carbone tétravalent à quatre substituants différents ; règles CIP pour hiérarchiser les substituants puis lire R/S (horaire/antihoraire avec le substituant le moins prioritaire à l'arrière) ; énantiomère obtenu en permutant deux substituants en Cram.
- **Analyse (ex. 3)** : inéquation exponentielle résolue par la stricte croissance de exp ; primitive de $e^{ax+b}$ en divisant par $a$ si $a \ne 0$ ; plafond d'une fonction logistique prouvé par la minoration du dénominateur ($1 + e^{\cdots} > 1$, donc $f < A$ si le numérateur est une constante positive $A$).
  Limite en $+\infty$ d'un quotient par factorisation et croissances comparées.
- **Énergie (ex. 4)** : chaîne lumineuse → électrique → chimique, avec pertes thermiques à chaque conversion. Puissance reçue = éclairement énergétique × surface, puissance utile = rendement × puissance reçue ; énergie = puissance × durée ; cohérence d'un résultat avec une valeur constructeur par l'écart relatif ; interprétation critique des durées de production intermittente.

**Prérequis à revoir** : équations différentielles $y' = ay$ et temps de demi-réaction ; travail d'une force constante et théorème de l'énergie cinétique ; fonctionnement d'une pile (anode/cathode, porteurs de charge) et loi de Faraday ; règles CIP et représentation de Cram ; fonction exponentielle (croissance, limite, primitive) et croissances comparées ; rendement, irradiation et conversions d'énergie (Wh ↔ J).

**Questions classiques transposables** : Q2–Q3 de l'exercice 1 (lire une constante de vitesse sur un graphe et calculer le temps de demi-réaction), Q5–Q8 de l'exercice 1 (modèle de décroissance exponentielle avec condition initiale), Q2–Q3 de l'exercice 2 (travail maximal d'une force), Q5–Q6 de l'exercice 2 (anode/cathode à la décharge d'une batterie lithium), Q9–Q10 de l'exercice 2 (carbone asymétrique et configuration R/S), Q1–Q4 de l'exercice 3 (les quatre classiques de l'analyse en STL), Q2, Q6 et Q9–Q11 de l'exercice 4 (rendement, énergie, chaîne de Faraday et autonomie d'une pile).
