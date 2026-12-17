# Agro-Véto TB — Biotechnologies 2025 · Corrigé brut

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

Cette édition partielle traite 10 des 29 questions du cahier. Elle couvre les questions 3, 4, 18, 21 et 24 à 29.

## Q3 — Teneur en bases G et C

La teneur en G + C est la proportion molaire de guanine et de cytosine parmi les quatre bases de l’ADN, soit $100(n_G+n_C)/(n_A+n_T+n_G+n_C)$. Pour un ADN double brin, elle peut être estimée à partir d’une courbe de fusion. Lors du chauffage, les deux brins se séparent et l’absorbance à 260 nm augmente (effet hyperchrome). La température au milieu de cette transition est la température de fusion. Pour des ADN longs comparés dans les mêmes conditions de force ionique, une teneur en GC plus élevée correspond généralement à une température de fusion plus élevée. On convertit la mesure en estimation à l’aide d’un étalonnage réalisé dans ces conditions.

## Q4 — Organisation en opéron

Un opéron regroupe des gènes dont la transcription dépend d’un même promoteur. Chez les bactéries, un ARN messager polycistronique peut ainsi porter les séquences codant plusieurs protéines. Une régulation commune permet de produire ensemble des protéines participant à la même fonction lorsque cette fonction est utile à la cellule.

## Q18 — Pont disulfure

Deux chaînes latérales de cystéine portent chacune une fonction thiol. Leur oxydation forme une liaison covalente entre les deux atomes de soufre. En notant $R$ et $R'$ les restes des chaînes, on obtient le schéma moléculaire suivant.

$$R{-}\mathrm{CH_2}{-}\mathrm{SH}+\mathrm{HS}{-}\mathrm{CH_2}{-}R'\ \longrightarrow\ R{-}\mathrm{CH_2}{-}\mathrm{S}{-}\mathrm{S}{-}\mathrm{CH_2}{-}R' +2\mathrm{H^+}+2e^-.$$

La paire de cystéines ainsi reliée est appelée cystine. Le pont peut unir deux régions d’une même chaîne ou deux chaînes distinctes.

## Q21 — Conditions réductrices

Un agent réducteur tel que le DTT peut convertir un pont disulfure en deux thiols. Les deux parties de la protéine perdent alors cette contrainte covalente. Sans réducteur, un pont déjà présent peut subsister et contribuer au maintien de la structure. L’absence de réducteur ne prouve pas, à elle seule, qu’un pont s’est formé.

## Q24 — Dénaturation par le SDS

Le dodécylsulfate de sodium (SDS) est un tensioactif anionique. Sa chaîne hydrophobe interagit avec des régions apolaires du polypeptide, ce qui déstabilise le repliement natif. Ses têtes sulfate portent des charges négatives. La protéine dépliée, associée au SDS, peut perdre son activité. La chaîne polypeptidique reste entière.

![Figure 1 — Protéine repliée puis chaîne dépliée associée au SDS.](figures/denaturation-sds.svg)

## Q25 — Arrêt de la révélation

L’enzyme portée par l’anticorps secondaire, la peroxydase HRP, catalyse la formation du produit coloré à partir de l’ABTS. L’ajout de SDS dénature cette enzyme et arrête la réaction colorée. On peut alors comparer les absorbances à 405 nm après un même temps de développement.

## Q26 — Volume de solution d’arrêt

La cupule contient $100\,\mu\mathrm L$ de solution d’ABTS, sans SDS. Si on ajoute $V$ de solution à 2 %, la masse de SDS introduite est conservée à la dilution. Avec les volumes exprimés en microlitres, $2V=1\times(100+V)$, d’où **$V=100\,\mu\mathrm L$ par cupule**. Le volume final est $200\,\mu\mathrm L$.

## Q27 — Architecture au moment de la lecture

Avant l’arrêt, le support retient l’antigène. Un anticorps du sérum de souris reconnaît cet antigène, et un anticorps secondaire couplé à la HRP reconnaît l’anticorps de souris. L’enzyme a produit en solution la forme colorée de l’ABTS. À la lecture, le SDS a été ajouté. Les protéines sont susceptibles d’être dénaturées et la géométrie native de l’empilement n’est plus assurée. C’est le produit coloré en solution qui absorbe à 405 nm.

![Figure 2 — Association des protéines avant l’arrêt et état de la cupule à la lecture.](figures/lecture-elisa.svg)

## Q28 — Dilution en double

Chaque essai consomme $100\,\mu\mathrm L$. Pour deux essais, il faut au moins $200\,\mu\mathrm L$ de sérum dilué au cinquième. Le volume de sérum initial est $200/5=40\,\mu\mathrm L$ et le volume de PBS est $160\,\mu\mathrm L$. Mélanger ces volumes, puis répartir le mélange entre les deux cupules. Pour garder une marge de pipetage, $50\,\mu\mathrm L$ de sérum et $200\,\mu\mathrm L$ de PBS donnent $250\,\mu\mathrm L$ à la même dilution.

## Q29 — Spécificité pour les IgM

On conserve l’antigène immobilisé et on remplace le secondaire de détection par un anticorps anti-IgM de souris, spécifique de la chaîne lourde μ, conjugué à la HRP si l’on conserve cette révélation. La reconnaissance initiale sélectionne les immunoglobulines dirigées contre l’antigène. La spécificité du secondaire détermine ensuite la classe d’immunoglobuline mesurée.

## Références

[Sujet officiel](https://concours-agro-veto.fr/sites/default/files/media/2025-10/tb_0325_sp.pdf) · [Rapport du jury TB 2025](https://concours-agro-veto.fr/sites/default/files/media/2025-10/rapport_concours_cpge_tb_2025_ecrit_de_biotechnologies.pdf)
