# Agro-Véto TB — Biotechnologies 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## Périmètre

10 éléments entièrement traités sur 20. Réponses partielles : Q11, Q17. Questions non traitées : Q1, Q12, Q13, Q14, Q15, Q18, Q19, Q20.

## Aborder le sujet

Dans tout dosage, repérez la grandeur détectée, le blanc et le domaine de mesure. Pour les données cliniques, comparez les effectifs sur des groupes de même taille.

## I — Analyses moléculaires et immunologiques

### Q2 — Quantifier un ADN par qPCR

> [!INDICATION]
> Distinguez la production d’ADN du signal qui permet de la suivre.

#### Solution

La PCR repose sur la séparation des brins, l’hybridation de deux amorces et leur allongement par une ADN polymérase qui résiste aux cycles thermiques. Elle synthétise l’ADN dans le sens 5′ vers 3′ à partir d’une extrémité 3′ libre. Tant que les réactifs ne sont pas limitants, la quantité amplifiée suit approximativement une progression géométrique. En qPCR, un colorant fluorescent ou une sonde permet de suivre le produit pendant les cycles. À seuil défini dans la phase exponentielle, un échantillon initialement plus riche franchit le seuil plus tôt. Une droite étalon relie le cycle de franchissement au logarithme de la quantité initiale. En quantification relative, on compare le décalage entre cible et référence avec celui d’un témoin, en tenant compte des efficacités d’amplification. Une mesure en fin de plateau perd cette information quantitative.

### Q3 — Interpréter le sandwich immunologique

> [!INDICATION]
> Identifiez la molécule fixée à la phase solide et celle qui porte le marqueur.

#### Solution

La fixation du premier anticorps sur la phase solide permet la capture de l’antigène. La saturation des emplacements libres limite l’adsorption non spécifique. Après capture, un second anticorps se fixe sur l’antigène et un anti-immunoglobuline conjugué à la peroxydase reconnaît cet anticorps révélateur. Les lavages éliminent les molécules non liées. L’enzyme forme un produit coloré dont l’absorbance est mesurée après arrêt commun de la réaction.

![Organisation des molécules sur le support](figures/sandwich.svg)

### Q4 — Délimiter un étalonnage

> [!INDICATION]
> Retenez la zone où une variation de concentration modifie nettement le signal.

#### Solution

Le signal est proche du bruit de fond (environ 0,7) jusqu’à près de 10⁴ bactéries par millilitre, augmente ensuite puis approche le plateau vers 2,2 au-delà de 10⁷. La zone la plus utile se situe approximativement entre 10⁴ et 10⁶–10⁷ par millilitre. La partie la plus proche d’une droite en échelle semi-logarithmique est plus étroite.

### Q5 — Relier la couleur à l’antigène

> [!INDICATION]
> Vérifiez que le substrat est en large excès devant sa constante de Michaelis.

#### Solution

Plus l’antigène est capturé, plus il fixe d’anticorps révélateur puis d’enzyme, dans le domaine non saturé de capture. Le substrat annoncé vaut 400 µmol·mL⁻¹, soit 400 000 µmol·L⁻¹ devant un $K_m$ voisin de 100 µmol·L⁻¹. La vitesse est donc proche de $k_{\rm cat}[E]$. La consommation attendue en 15 min à la vitesse maximale donnée est d’environ 150 µmol·L⁻¹, négligeable devant le substrat initial. À durée et conditions de lecture constantes, la quantité de produit puis l’absorbance suivent la quantité d’enzyme liée. On suppose que le couplage n’a pas fortement modifié ses caractéristiques.

### Q6 — Limites d’une lecture multiplex

> [!INDICATION]
> Distinguez le fonctionnement de l’enzyme et la mesure du produit.

#### Solution

Les enzymes utilisées simultanément doivent fonctionner dans un environnement commun. Leurs substrats et produits doivent être distinguables et les anticorps suffisamment spécifiques. Les conditions optimales de lecture diffèrent ici selon les produits et les spectres peuvent se chevaucher. Un réglage de pH propice à une lecture déplace aussi le spectre des autres composés. Le nombre de marqueurs indépendants est donc limité.

### Q7 — Choisir le moment de révélation

> [!INDICATION]
> Relevez le nouveau maximum et le début du plateau.

#### Solution

Après acidification le vert de malachite est libéré de son support et une bande intense apparaît près de 620 nm. L’absorbance croît pendant la libération puis se stabilise. Une lecture à 620 nm environ 250 secondes après l’ajout d’eau acide donne un signal proche du plateau.

### Q8 — Comparer les seuils

> [!INDICATION]
> Commencez par ramener les concentrations à la même unité.

#### Solution

Pour le seuil visuel voisin de 0,5 unité d’absorbance, A.L.I.S.A. franchit le seuil vers 100 pg·mL⁻¹, soit 0,1 ng·mL⁻¹. L’E.L.I.S.A. classique demande des dizaines de ng·mL⁻¹. À seuil comparable, la première méthode détecte donc des concentrations inférieures de plusieurs centaines de fois dans cet essai. Les écarts-types ne suffisent pas à eux seuls à apporter une validation clinique.

### Q9 — Séparer trois signaux

> [!INDICATION]
> Exploitez successivement les états acide et alcalin des colorants.

#### Solution

En milieu acide, lire le rouge de méthyle dans sa bande caractéristique tandis que la phénolphtaléine et la thymolphtaléine sont incolores. Après alcalinisation, lire les bandes propres aux deux phtaléines, respectivement rose et bleue. Le rouge de méthyle devient jaune. On contrôle les interférences de bandes résiduelles par des blancs et des références comportant un seul colorant.

### Q10 — Interpréter les marqueurs tumoraux

> [!INDICATION]
> Comparez des effectifs sur les mêmes groupes de 24 patients.

#### Solution

Le CEA est positif chez 14/24 des adénocarcinomes, le Cyfra chez 13/24 des carcinomes squameux et le NSE chez 19/24 des cancers à petites cellules. Le CEA et le Cyfra sont aussi positifs chez respectivement 1/24 et 2/24 des témoins. Aucun marqueur isolé ne classe parfaitement les groupes. Des profils combinés peuvent contribuer à orienter une suspicion, sous réserve d’une validation clinique. Le tableau donne des effectifs marginaux et ne permet pas de calculer exactement la sensibilité de la combinaison.

## II — Lecture des données et mesures

### Q11 — Lire les notations d’alignement

> [!INDICATION]
> Distinguez résidu identique et substitution conservatrice.

#### Solution

« Identities » compte les positions où le même acide aminé est présent dans les deux séquences. « Positives » inclut aussi les substitutions notées + dont les propriétés sont assez proches pour donner un score positif, par exemple entre deux résidus aliphatiques ou deux résidus chargés de même signe. Cette lecture définit les indicateurs de comparaison.

### Q16 — Fiabilité d’une mesure de trouble

> [!INDICATION]
> Séparez diffusion par les particules et absorption par le milieu.

#### Solution

On règle le zéro avec un blanc du même milieu. On homogénéise et on évite bulles, dépôts et cuves sales. Les échantillons sont comparés dans la gamme linéaire de l’appareil avec un même trajet optique, en tenant compte des éventuelles dilutions. Le signal est une mesure de trouble, donc un indicateur indirect de la biomasse.

### Q17 — Temps de génération

> [!INDICATION]
> Repérez la portion exponentielle avant d’ajuster une pente.

#### Solution

Pendant une croissance exponentielle, $X(t)=X_0e^{\mu t}$. Entre deux points de cette région, $\mu=\ln(X_2/X_1)/(t_2-t_1)$ et le temps de génération vaut $G=\ln2/\mu$. C’est la durée correspondant au doublement de l’indicateur de biomasse. Cette réponse porte sur la méthode mathématique.

## Sources

[Sujet officiel](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/biotechnologies-atb_2018_bat_def.pdf) · [Rapport du jury](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/rapport_btk_tb_2018-1.pdf)
