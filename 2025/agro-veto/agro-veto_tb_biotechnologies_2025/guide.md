# Agro-Véto TB — Biotechnologies 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

Cette édition partielle traite 10 des 29 questions du cahier. Elle couvre les questions 3, 4, 18, 21 et 24 à 29.

## Q3 — Teneur en bases G et C

> [!INDICATION]
> Quelle fraction compte-t-on ? Quel signal distingue un duplex de ses deux brins séparés ?

La teneur en G + C est la proportion molaire de guanine et de cytosine parmi les quatre bases de l’ADN, soit $100(n_G+n_C)/(n_A+n_T+n_G+n_C)$. Pour un ADN double brin, elle peut être estimée à partir d’une courbe de fusion. Lors du chauffage, les deux brins se séparent et l’absorbance à 260 nm augmente (effet hyperchrome). La température au milieu de cette transition est la température de fusion. Pour des ADN longs comparés dans les mêmes conditions de force ionique, une teneur en GC plus élevée correspond généralement à une température de fusion plus élevée. On convertit la mesure en estimation à l’aide d’un étalonnage réalisé dans ces conditions.

> [!METHODE]
> À mi-hauteur, on lit une température. Seul un étalonnage donne ensuite un pourcentage.

## Q4 — Organisation en opéron

> [!INDICATION]
> Combien de promoteurs et combien de séquences codantes faut-il distinguer ?

Un opéron regroupe des gènes dont la transcription dépend d’un même promoteur. Chez les bactéries, un ARN messager polycistronique peut ainsi porter les séquences codant plusieurs protéines. Une régulation commune permet de produire ensemble des protéines participant à la même fonction lorsque cette fonction est utile à la cellule.

> [!METHODE]
> Un seul transcrit peut être traduit en plusieurs protéines distinctes.

## Q18 — Pont disulfure

> [!INDICATION]
> Identifiez l’atome de soufre dans la chaîne latérale de chacun des deux résidus.

Deux chaînes latérales de cystéine portent chacune une fonction thiol. Leur oxydation forme une liaison covalente entre les deux atomes de soufre. En notant $R$ et $R'$ les restes des chaînes, on obtient le schéma moléculaire suivant.

$$R{-}\mathrm{CH_2}{-}\mathrm{SH}+\mathrm{HS}{-}\mathrm{CH_2}{-}R'\ \longrightarrow\ R{-}\mathrm{CH_2}{-}\mathrm{S}{-}\mathrm{S}{-}\mathrm{CH_2}{-}R' +2\mathrm{H^+}+2e^-.$$

La paire de cystéines ainsi reliée est appelée cystine. Le pont peut unir deux régions d’une même chaîne ou deux chaînes distinctes.

> [!METHODE]
> La méthionine contient aussi du soufre, mais sa chaîne latérale ne porte pas de thiol libre.

## Q21 — Conditions réductrices

> [!INDICATION]
> Lisez la transformation de la question 18 dans le sens inverse.

Un agent réducteur tel que le DTT peut convertir un pont disulfure en deux thiols. Les deux parties de la protéine perdent alors cette contrainte covalente. Sans réducteur, un pont déjà présent peut subsister et contribuer au maintien de la structure. L’absence de réducteur ne prouve pas, à elle seule, qu’un pont s’est formé.

> [!METHODE]
> La coupure du pont S–S conserve le squelette formé par les liaisons peptidiques.

## Q24 — Dénaturation par le SDS

> [!INDICATION]
> Distinguez le repliement de la protéine et l’enchaînement de ses acides aminés.

Le dodécylsulfate de sodium (SDS) est un tensioactif anionique. Sa chaîne hydrophobe interagit avec des régions apolaires du polypeptide, ce qui déstabilise le repliement natif. Ses têtes sulfate portent des charges négatives. La protéine dépliée, associée au SDS, peut perdre son activité. La chaîne polypeptidique reste entière.

![Figure 1 — Protéine repliée puis chaîne dépliée associée au SDS.](figures/denaturation-sds.svg)

> [!METHODE]
> Le SDS est un dénaturant. L’hydrolyse des liaisons peptidiques et la réduction des ponts disulfure sont d’autres transformations.

## Q25 — Arrêt de la révélation

> [!INDICATION]
> À cet instant, quelle macromolécule est encore nécessaire à la production de couleur ?

L’enzyme portée par l’anticorps secondaire, la peroxydase HRP, catalyse la formation du produit coloré à partir de l’ABTS. L’ajout de SDS dénature cette enzyme et arrête la réaction colorée. On peut alors comparer les absorbances à 405 nm après un même temps de développement.

> [!METHODE]
> La couleur mesurée provient du produit déjà formé.

## Q26 — Volume de solution d’arrêt

> [!INDICATION]
> Écrivez le volume final comme somme des deux volumes encore présents.

La cupule contient $100\,\mu\mathrm L$ de solution d’ABTS, sans SDS. Si on ajoute $V$ de solution à 2 %, la masse de SDS introduite est conservée à la dilution. Avec les volumes exprimés en microlitres, $2V=1\times(100+V)$, d’où **$V=100\,\mu\mathrm L$ par cupule**. Le volume final est $200\,\mu\mathrm L$.

> [!METHODE]
> Les solutions de lavage et d’incubation évacuées avant la révélation ne sont plus dans la cupule.

## Q27 — Architecture au moment de la lecture

> [!INDICATION]
> Placez d’abord l’anticorps du sérum entre l’antigène et l’anticorps de révélation. Situez ensuite l’ajout de SDS sur la chronologie.

Avant l’arrêt, le support retient l’antigène. Un anticorps du sérum de souris reconnaît cet antigène, et un anticorps secondaire couplé à la HRP reconnaît l’anticorps de souris. L’enzyme a produit en solution la forme colorée de l’ABTS. À la lecture, le SDS a été ajouté. Les protéines sont susceptibles d’être dénaturées et la géométrie native de l’empilement n’est plus assurée. C’est le produit coloré en solution qui absorbe à 405 nm.

![Figure 2 — Association des protéines avant l’arrêt et état de la cupule à la lecture.](figures/lecture-elisa.svg)

> [!JURY]
> Le jury distingue l’empilement avant l’arrêt de la réaction et son état à la lecture. Il demande une légende pour chaque élément.

## Q28 — Dilution en double

> [!INDICATION]
> Combien de fois faut-il prélever 100 microlitres dans le mélange ?

Chaque essai consomme $100\,\mu\mathrm L$. Pour deux essais, il faut au moins $200\,\mu\mathrm L$ de sérum dilué au cinquième. Le volume de sérum initial est $200/5=40\,\mu\mathrm L$ et le volume de PBS est $160\,\mu\mathrm L$. Mélanger ces volumes, puis répartir le mélange entre les deux cupules. Pour garder une marge de pipetage, $50\,\mu\mathrm L$ de sérum et $200\,\mu\mathrm L$ de PBS donnent $250\,\mu\mathrm L$ à la même dilution.

> [!METHODE]
> Une dilution au cinquième emploie une part de sérum pour quatre parts de diluant.

## Q29 — Spécificité pour les IgM

> [!INDICATION]
> À quelle étape distingue-t-on les anticorps dirigés contre l’antigène ? À laquelle distingue-t-on les classes IgG et IgM ?

On conserve l’antigène immobilisé et on remplace le secondaire de détection par un anticorps anti-IgM de souris, spécifique de la chaîne lourde μ, conjugué à la HRP si l’on conserve cette révélation. La reconnaissance initiale sélectionne les immunoglobulines dirigées contre l’antigène. La spécificité du secondaire détermine ensuite la classe d’immunoglobuline mesurée.

> [!METHODE]
> Un secondaire dirigé contre une chaîne légère commune à plusieurs classes ne suffirait pas à isoler le signal des IgM.

## Références

[Sujet officiel](https://concours-agro-veto.fr/sites/default/files/media/2025-10/tb_0325_sp.pdf) · [Rapport du jury TB 2025](https://concours-agro-veto.fr/sites/default/files/media/2025-10/rapport_concours_cpge_tb_2025_ecrit_de_biotechnologies.pdf)
