# BCE ECS — Mathématiques S (ESSEC-HEC) 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

**Identification.** Épreuve de Mathématiques de la Banque Commune d'Épreuves (BCE), filière ECS,
session 2019, épreuve « Mathématiques S » pour ESSEC-HEC. Le code sujet imprimé en couverture est
**282** (référence Imprimerie Nationale « J. 19 1197 – D'après documents fournis »). Le sujet déposé
fait **6 pages**, paginé de 1/6 à 6/6
(`data/sources/annales/bce_ecs_mathematiques-s-essec-hec_2019/sujet.pdf`, 1 319 505 octets, format
A4). L'épreuve sœur du même jour, « Mathématiques 2 S » pour ESCP-HEC, porte le code **283**
(5 pages, « J. 19 1198 – D'après documents fournis ») ; son corrigé 2019 est publié et lisible dans
ce dépôt (`bce_ecs_mathematiques-2-s-escp-hec_2019` : seize questions, de la fonction logistique à un
problème de moindres carrés, avec Scilab).

**Organisation de la famille.** Sur les sessions publiées et lisibles de la même épreuve dans ce
dépôt (2017 : polynômes de Bernstein, interpolation de Lagrange et phénomène de Runge ; 2018 :
formule sommatoire de Poisson et jeu de pile ou face, épreuve du 30 avril 2018) et sur l'épreuve
sœur ESCP-HEC de la même session 2019, l'épreuve dure **4 h, sans calculatrice**, et se présente
comme un long problème découpé en un préliminaire et plusieurs parties, avec une **numérotation
continue des questions** et, en fin de sujet, des questions d'informatique en **Scilab** (simulation
d'une expérience aléatoire, estimation d'une probabilité par une fréquence observée). Sur la
source 2019 ESSEC-HEC, ces mentions (durée, calculatrice, nombre de questions) ne sont pas lisibles
en texte : elles sont **à confirmer** sur le PDF avant toute utilisation.

**Limite de la source et règle appliquée.** Le `sujet.txt` fourni ne contient que la couverture
(266 octets : « J. 19 1197 », « Code sujet : 282 », « Tournez la page S.V.P. » répété et sauts de
page, puis la mention « IMPRIMERIE NATIONALE – D'après documents fournis »). La lecture du PDF
renvoie un refus de fichier binaire : le corps du sujet (énoncé, numérotation des questions, figures,
données numériques) est **illisible** en lecture de fichiers seule. Règle appliquée, conformément à
la consigne « n'invente rien » : aucune question n'est transcrite, aucune solution n'est rédigée,
aucune figure n'est reconstruite, aucune valeur numérique n'est donnée. La limite est signalée ici
et en détail dans la revue. Ce guidé porte donc la présentation, la méthode de lecture de la source
et des rappels de cours ; les indications graduées et les solutions (`#### Solution`) seront
rédigées question par question dès que le scan sera lu page par page.

**Gestion du temps une fois le sujet lisible.** Sur une épreuve de 4 h, mener de front les questions
courtes (calculs directs, questions de cours, Scilab) et le problème long ; garder une vingtaine de
minutes en fin d'épreuve pour relire les résultats encadrés, les unités et les hypothèses de
convergence.

## Méthode de lecture de la source

> [!INDICATION]
> En production, lire le PDF page par page (outil de lecture sur le PDF, par tranches de 20 pages au
> plus) : chaque page du scan 2019 est une image pleine page lisible à l'œil, même si toute
> extraction texte (`sujet.txt`) ne renvoie que la ligne de couverture.

> [!INDICATION]
> Ne retenir du texte extrait que ce qui est lisible et certain (code sujet 282, référence
> « J. 19 1197 », pagination 1/6–6/6, mention Imprimerie Nationale) ; ne jamais compléter l'énoncé
> « de mémoire ».

> [!INDICATION]
> Dès la première page lisible, noter la durée, la calculatrice, le nombre de questions et la
> présence éventuelle de Scilab : ces consignes structurent tout le corrigé.

Procédure une fois les pages lisibles :

1. Relever en en-tête la durée, la calculatrice, le nombre de pages et les documents autorisés.
2. Lister **toutes** les questions avec leur numérotation exacte (parties et sous-questions), sans en
   sauter aucune.
3. Noter les données numériques, les définitions et les figures utiles, puis rédiger le corrigé brut
   (`### Q<n>` puis `#### Solution` par question) et le corrigé guidé (indications graduées
   `> [!INDICATION]` avant chaque solution) conformément à `docs/CORRIGES.md`.

## Rappels de cours — thèmes du programme de mathématiques de la filière ECS

Ces rappels sont ceux du programme de la filière (programme 2021) ; ils ne présument pas du contenu
du scan 2019, illisible dans cette session.

**Analyse.** Suites réelles : convergence, comportement de $u_{n+1}=f(u_n)$, équivalents. Séries
numériques : comparaison, séries de Riemann, critère spécial des séries alternées. Intégrales
impropres et intégrales à paramètre ; théorème de convergence dominée. Équations différentielles
linéaires d'ordre 1 et 2 à coefficients constants. Développements limités et formules de Taylor.

**Algèbre linéaire.** Espaces vectoriels de dimension finie, familles libres, bases, dimension.
Applications linéaires et matrices ; déterminant. Réduction des endomorphismes : le polynôme
caractéristique est

$$
p_A(\lambda)=\det(A-\lambda I)
$$

ses racines sont les valeurs propres, et la diagonalisation (ou à défaut la trigonalisation) repose
sur les sous-espaces propres $E_\lambda=\ker(A-\lambda I)$.

**Probabilités.** Espaces probabilisés, indépendance d'événements et de variables aléatoires. Lois
usuelles discrètes (Bernoulli, binomiale, géométrique, Poisson) et à densité (uniforme, exponentielle,
normale centrée réduite). Espérance, variance, écart type ; inégalités de Markov et de
Bienaymé-Tchebychev. Convergence : loi des grands nombres, théorème central limite, dont l'énoncé
usuel fait intervenir la loi normale centrée réduite de densité

$$
\varphi(x)=\frac{1}{\sqrt{2\pi}}\,e^{-x^2/2}
$$

**Informatique (Scilab).** Structure d'un script (variables, boucle `while`, test `if`, boucle
`for`), définition d'une fonction, simulation de $M$ réalisations indépendantes et estimation d'une
probabilité par la fréquence observée (loi des grands nombres).

## Bilan

- **Méthode à retenir** : face à un sujet scan sans couche de texte, ne rien inventer — signaler la
  limite dans la revue, lire le PDF page par page en production, puis traiter **toutes** les questions
  dans la numérotation exacte du sujet.
- **Pré-requis à revoir** : les rappels ci-dessus (analyse, algèbre linéaire, probabilités, Scilab),
  programme de la filière ECS.
- **Limites de cette session** : énoncé 2019 illisible en lecture de fichiers seule (`sujet.txt` de
  266 octets réduit à la couverture, pagination 1/6–6/6, code sujet 282) ; durée, calculatrice et
  nombre de questions à confirmer sur le PDF ; aucune solution chiffrée publiée ici. Voir
  `revue_bce_ecs_mathematiques-s-essec-hec_2019.md`.
