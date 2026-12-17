# ENS-PSL Sélection internationale Lettres — Études cognitives 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/17a1f55984d3b31e4ed72c71fbd95df8c1c4d35f#diff-879ec25002b7b0061b1961255426160a40d2fd31a9b89fa05555b808943c01ce) |

## Présentation du sujet

L’écrit comporte sept questions sur l’article de Chung, Bade, Blanc-Cuenca et Mascarenhas (2022), « Question-answer dynamics in deductive fallacies without language », paru dans le volume 44 des *Proceedings of the Annual Meeting of the Cognitive Science Society*. L’épreuve demande de répondre en français et autorise un complément en anglais.

Les Q1 et Q2 portent sur le problème scientifique et les hypothèses. Les Q3 à Q5 examinent le dispositif et les contrôles. Les Q6 et Q7 demandent de juger les résultats et leur portée. Pour préparer les réponses aux Q2, Q5 et Q6, relever pour chaque scénario critique la prédiction, le témoin et le résultat.

Pour suivre l’expérience dans l’article distribué avec le sujet, comparer les montages des figures 4 et 5, puis les contrôles des figures 6 et 7. La figure 8 et les tableaux 1 et 2 donnent les résultats.

### Q1

> [!INDICATION]
> Repérer dans le titre le phénomène à expliquer, le mécanisme étudié et le domaine où l’on veut l’éprouver.

> [!INDICATION]
> Reformuler la question de recherche en une phrase et réserver la description des essais à la Q3.

#### Solution

L’étude vise à déterminer si **la manière dont une question organise les réponses envisagées peut expliquer des erreurs de déduction lorsque les prémisses sont présentées visuellement**. Une question délimite un ensemble de réponses possibles. Son rôle dans le raisonnement tient au fait qu’une information nouvelle peut attirer l’attention sur l’une de ces réponses. La proposition ainsi favorisée peut paraître certaine alors que plusieurs possibilités demeurent compatibles avec les prémisses.

Le cas étudié est l’**illusion déductive liée à la disjonction**. Les auteurs cherchent à savoir si elle persiste quand une animation suggère plusieurs possibilités sans employer le mot « ou ». Ils peuvent ainsi examiner la part de l’erreur qui tient au raisonnement sur ces possibilités et celle qui tient à l’interprétation d’une phrase.

> [!METHODE]
> **Rappel de logique.** Peut-on déduire $b$ des prémisses $(a \land b) \lor c$ et $a$ ? La première branche de la disjonction contient la seconde prémisse et peut attirer l’attention.
>
> Si les propositions $a$ et $c$ sont vraies et que $b$ est fausse, les deux prémisses sont vraies. Ce contre-exemple suffit à réfuter la déduction.

### Q2

> [!INDICATION]
> Distinguer un mécanisme supposé d’une prédiction observable dans une expérience.

> [!INDICATION]
> Chercher, pour chaque scénario, quelle conclusion le mécanisme ferait privilégier et quelle conclusion est garantie par les informations présentées.

#### Solution

La première prémisse joue le rôle d’une question implicite. Est-ce $a \land b$ ou $c$ qui explique ce que l’on observe ? La seconde prémisse, $a$, peut être prise pour un indice en faveur de la première réponse. En perdant de vue la possibilité $c$, le participant conclut à tort que $b$ est nécessaire. Selon les auteurs, **cette sélection d’une réponse peut se produire même si seules des images présentent les prémisses**.

Les auteurs en tirent deux prédictions.

- Dans chacun des deux montages, en Y et en losange, la cible doit susciter davantage de « oui » erronés que sa version sans l’indice $a$ et que le contrôle « non », une autre inférence invalide plus simple.
- Ces taux devraient rester inférieurs à ceux des études verbales. Dans celles-ci, une interprétation renforcée du « ou » peut elle aussi conduire à répondre « oui » (Q4).

L’ordre des deux montages est plus incertain. En Y, on pourrait associer deux vannes proches et les croire ouvertes sous l’effet de la même pression. Cela favoriserait les erreurs en Y. À l’inverse, le circuit en losange pourrait entraîner davantage d’erreurs du fait de sa complexité.

> [!METHODE]
> **Rappel sur les hypothèses.** Une hypothèse théorique porte sur un mécanisme. Une hypothèse opérationnelle relie une manipulation concrète à une réponse mesurable. Dans une copie, préciser ce qui devrait changer dans les réponses quand une condition expérimentale varie.

### Q3

> [!INDICATION]
> Reconstituer un essai du point de vue du participant, depuis la présentation de l’information jusqu’à la réponse.

> [!INDICATION]
> Repérer ensuite les caractéristiques qui varient d’un essai à l’autre et la mesure que les auteurs comparent.

#### Solution

Les 401 participants sont répartis au hasard en quatre groupes. Deux animations de familiarisation montrent comment les vannes bloquent l’eau, puis comment elles peuvent pivoter derrière un cache dont une fenêtre révèle leur état. Chaque participant voit ensuite **un seul des quatre essais critiques**.

1. **Cible en Y (figure 4).** Les vannes A et B sont en série sur la branche gauche et C est seule à droite. Les vannes sont fermées. On les masque, puis l’eau se met à couler. Elle peut passer à gauche si A et B sont ouvertes ou à droite si C est ouverte. Une fenêtre montre A ouverte. Peut-on en déduire que B est nécessairement ouverte ?
2. **Cible en losange (figure 5).** A et B sont sur deux branches parallèles et C se trouve en aval de leur jonction. Au départ, les vannes sont ouvertes et l’eau passe. Une fois les vannes masquées, l’eau est bloquée. L’arrêt de l’écoulement exige que les vannes A et B soient toutes deux fermées ou que C soit fermée. Une fenêtre montre A fermée. Peut-on en déduire que B est nécessairement fermée ?
3. **Les deux essais de référence.** Dans chaque montage, la scène et la question sur B sont conservées, mais la fenêtre ne révèle pas l’état de A.

Les lettres $a$, $b$ et $c$ signifient que la vanne correspondante s’est ouverte en Y ou fermée en losange. L’observation fournit donc $(a \land b) \lor c$ et seule la cible ajoute $a$. Dans les deux montages, C peut expliquer à elle seule ce qu’on observe, même si B n’a pas bougé. La réponse correcte est **non** dans les quatre groupes.

Après l’essai critique viennent les contrôles animés et trois contrôles sur images fixes. La mesure comparée est la **proportion de réponses « oui »**.

> [!METHODE]
> **Rappel de méthode expérimentale.** Un facteur expérimental est ce dont les modalités définissent les conditions. La variable dépendante est la mesure qui sert à estimer leur effet. La distinction aide à expliquer comment un scénario teste une hypothèse.

### Q4

> [!INDICATION]
> Examiner ce qui change quand un problème de déduction est présenté par des images. Demander quelles propriétés du problème peuvent être conservées.

> [!INDICATION]
> Distinguer le format de l’information présentée et la façon dont le participant peut la représenter mentalement.

#### Solution

Une même structure de possibilités peut, en principe, recevoir une présentation par des phrases ou un codage visuel. Le paradigme visuel rend donc possible un test de la **portée de l’explication au-delà d’une formulation linguistique des prémisses**.

Pourquoi le mot « ou » importe-t-il ici ? Dans le problème verbal, on peut comprendre que la réalisation de $c$ exclut aussi bien $a$ que $b$. Le lecteur ajoute ainsi une information implicite, appelée **implicature**. Avec cette lecture, apprendre $a$ élimine $c$. Seule la première branche subsiste et $b$ s’ensuit logiquement.

Cette lecture va plus loin que le « ou » exclusif. Dans le contre-exemple de la Q1, seule la branche $c$ est vraie puisque la proposition $b$ est fausse. L’exclusivité des deux branches est donc respectée.

Les animations préservent la structure logique tout en réduisant le risque de ce renforcement linguistique. Une illusion qui persiste dans ces conditions peut donc tenir à la façon de sélectionner une réponse. Le dispositif ouvre aussi la voie à des études chez les nourrissons préverbaux ou chez d’autres espèces.

Le résultat renseigne sur le matériel présenté. Les participants peuvent se redire les possibilités en mots, et certains éléments peuvent ressortir davantage à l’image. L’équivalence logique et la comparabilité perceptive entre scénarios comptent donc pour l’interprétation du contraste.

### Q5

> [!INDICATION]
> Pour chaque scénario susceptible de servir de contrôle, chercher avec quel scénario critique le comparer.

> [!INDICATION]
> Relever ce qui change dans chaque comparaison. Examiner si l’effet pourrait venir de la validité logique, de la lecture des stimuli ou d’une préférence pour un type de réponse.

#### Solution

Un témoin permet d’interpréter la réponse dans un scénario critique au moyen d’une **comparaison explicite**.

- **Y et losange sans révélation de A.** Pour chacun des deux montages, on compare la cible à sa propre référence. La conclusion sur B demeure injustifiée. Le taux de « oui » sans révélation de A permet d’estimer les erreurs liées au montage lui-même, puis de rechercher ce qu’ajoute l’indice sur A.
- **Losange par rapport au Y.** C’est une seconde cible de même structure logique. Les trois vannes sont équidistantes et A et B se trouvent sur des branches distinctes. Si l’illusion persiste, la proximité de A et B et l’idée qu’une même pression aurait ouvert les deux vannes du tuyau gauche ne suffisent pas à l’expliquer.
- **Contrôle animé « oui » (figure 6).** Avec $a \lor b$ et $\neg a$, la seule possibilité restante est $b$. Cet essai vérifie qu’on sait reconnaître une déduction valide à partir de l’animation.
- **Contrôle animé « non » (figure 6).** Avec $a \lor b \lor c$ et $\neg a$, il reste $b \lor c$. On ne peut garantir ni l’une ni l’autre possibilité prise séparément. L’essai vérifie qu’on sait refuser une déduction injustifiée et fournit une seconde référence pour les erreurs en cible.
- **Contrôles statiques (figure 7).** Sur trois images fixes, il faut juger si les vannes laissent passer l’eau. Ces essais servent à exclure les participants qui comprennent mal le fonctionnement des circuits.

> [!PIEGE]
> Une comparaison directe entre une conclusion valide et une conclusion invalide fait varier la validité logique. Pour attribuer un surcroît d’erreurs à un facteur supplémentaire, chercher un témoin qui permette d’estimer cet effet.

### Q6

> [!INDICATION]
> Formuler d’abord la prédiction pour le contraste choisi à la Q5. Chercher ensuite les réponses observées dans les mêmes conditions.

> [!INDICATION]
> Dans un tableau ou une figure, vérifier les libellés des conditions, la mesure en ordonnée et la signification des barres d’erreur avant d’interpréter un écart.

#### Solution

Sur les 401 participants, 28 échouent aux contrôles statiques, soit environ 7 %. L’analyse porte sur **373 participants**. La figure 8 présente les proportions de « oui » et leurs erreurs types. Le tableau 2 compare les conditions à l’intérieur de chaque montage.

| Montage | « Oui » en cible | Cible comparée à la référence sans révélation de A | Cible comparée au contrôle « non » |
|---|---|---|---|
| Losange | 42 % | Davantage de « oui » en cible ($p = 0{,}0032$) | Davantage de « oui » en cible ($p < 0{,}0001$) |
| Y | 19 % | Écart dans le sens prévu, non significatif ($p = 0{,}1386$) | Davantage de « oui » en cible ($p = 0{,}0011$) |

**La confirmation est partielle.** Dans les deux montages, l’inférence cible attire plus de réponses erronées que le contrôle « non ». Seul le losange permet de mettre en évidence un surcroît d’erreurs par rapport au même montage sans l’indice sur A. En Y, l’incertitude subsiste sur l’effet de cet indice.

Les deux témoins ne donnent pas exactement le même taux d’erreur. La référence sans révélation de A suscite plus de « oui » que le contrôle « non ». Cet écart est à la limite du seuil de 5 % en losange ($p = 0{,}0481$) et non significatif en Y ($p = 0{,}1410$).

Les deux taux sont inférieurs à ceux des études verbales antérieures, où plus de 80 % des réponses étaient erronées. C’est compatible avec l’idée qu’une interprétation linguistique renforce une illusion qui peut déjà se produire avec des images.

En cible, le losange dépasse le Y de 23 points de pourcentage ($p = 0{,}0017$, tableau 1). L’ordre observé est inverse de celui que suggérait la proximité des vannes en Y. La complexité du losange pourrait y contribuer. L’interaction entre montage et condition n’est toutefois pas significative. On ne peut donc pas conclure que la révélation de A augmente davantage les erreurs en losange qu’en Y.

> [!PIEGE]
> Deux tests menés séparément dans deux conditions peuvent donner des niveaux de significativité différents. Pour se prononcer sur la différence entre conditions, il faut examiner le contraste direct et son incertitude.

### Q7

> [!INDICATION]
> Vérifier d’abord ce que le passage aux images garantit sur le matériel, puis examiner ce que l’on sait du raisonnement interne.

> [!INDICATION]
> Chercher une autre cause possible du même profil d’erreurs. Demander quelle comparaison supplémentaire permettrait de la départager du mécanisme étudié.

#### Solution

**Rôle de la communication.** Les auteurs soulignent que l’animation peut être perçue comme un message intentionnel. Pourquoi montrer précisément A si son état n’aide pas à répondre ? Le participant peut supposer que l’expérimentateur a sélectionné un indice pertinent. Il reste à savoir si la même sélection d’une réponse se produirait face à un événement jugé fortuit. On pourrait comparer les réponses selon que la fenêtre révélant A est présentée comme choisie par l’expérimentateur ou tirée au sort.

**Interprétation du format.** Des prémisses présentées par des images peuvent être verbalisées mentalement. Un effet observé avec ces stimuli établit la possibilité de l’effet dans ce format. Pour déterminer le rôle du langage dans le traitement, il faudrait des indices sur la stratégie des participants ou un dispositif qui éprouve le rôle de la verbalisation.

**Attribution du mécanisme.** Une décision erronée est un indice indirect de la question que la personne a pu se poser. La saillance, la facilité de lecture d’une scène ou une préférence pour une réponse peuvent aussi influer sur cette décision. La théorie des modèles mentaux prévoit elle aussi qu’une possibilité soit négligée. Les réponses observées ne suffisent donc pas à départager cette théorie et celle de la dynamique des questions et des réponses. Un contraste qui modifie la question pertinente tout en conservant la validité logique et des exigences perceptives comparables aiderait à éprouver l’explication.

**Comparaison et généralisation.** Les quatre groupes ont tous vu des animations. Les taux verbaux proviennent d’autres études, de sorte que l’on ne peut attribuer au seul langage l’écart entre les deux formats. Enfin, les deux montages testent la même inférence chez l’adulte. Une extension à d’autres raisonnements ou à des populations sans langage reste à vérifier.

> [!METHODE]
> **Rappel sur la validité d’une étude.** La validité interne concerne l’attribution d’un effet au facteur étudié. La validité externe concerne son extension à d’autres tâches, stimuli ou populations. À chaque limite proposée, rattacher la conclusion dont elle réduit la portée.

## Bilan

Pour analyser un article expérimental, formuler l’hypothèse en termes de réponse attendue, désigner le témoin pertinent et vérifier si l’écart observé correspond à cette prédiction. La distinction entre validité logique et réponse du participant permet de définir l’erreur. La distinction entre format du stimulus et représentation mentale fixe la portée d’un effet visuel. Ces repères servent aussi à lire une étude qui transpose une tâche d’une modalité à une autre.
