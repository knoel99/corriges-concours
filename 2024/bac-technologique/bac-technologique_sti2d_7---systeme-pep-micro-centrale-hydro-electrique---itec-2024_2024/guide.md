# Bac technologique STI2D — 7 - Système PEP micro-centrale hydro-électrique - ITEC 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a27caf15e67ade6f5fa4af409da0dd8776d8ddf0#diff-86a3db0d306ed4a19a60551c86c6072e7239e4d316c4bffd0b9a2455f7267453) |

## Présentation du sujet

L'oral de contrôle d'ingénierie, innovation et développement durable (ITEC, session 2024) dure 20 minutes, avec une heure de préparation et dix minutes pour exposer les conclusions avant l'entretien. La calculatrice est autorisée. L'étude porte sur le système PEP, qui commande l'injection d'eau d'une turbine Pelton et remplace une commande à vérin oléohydraulique.

La partie commune (Q1 à Q5) relie le choix d'une solution technique aux objectifs de développement durable, puis mobilise le bilan de puissance, la lecture de diagrammes SysML et la cinématique du vérin. La partie spécifique (Q6 à Q9) suit le cheminement d'un dimensionnement, du bilan des actions mécaniques au choix d'une nuance de matériau.

Les calculs de puissance et de durée sont courts. L'abaque logarithmique et le choix final du matériau demandent davantage d'attention. Pendant la préparation, consacrer environ 25 minutes à chaque partie et garder 10 minutes pour organiser l'exposé autour des résultats et de leurs justifications. Chercher chaque réponse avant de lire l'indication, puis réessayer avant d'ouvrir la solution.

## Partie relative aux enseignements communs

L'étude part du site de Saint-Crépin et descend jusqu'à la commande de fermeture, décrite par un diagramme de blocs et un algorigramme.

### Q1

> [!INDICATION]
> Chercher ce qui change quand seule la commande de l'injecteur est remplacée. Penser à la fois au milieu proche de la centrale et à l'entretien de l'équipement.

#### Solution

La production hydroélectrique est commune aux deux configurations. Le changement porte sur le fluide employé par la commande.

- **ODD 6 — Eau propre et assainissement.** L'absence de circuit de puissance à l'huile pour l'actionnement retire une source de fuite d'huile hydraulique à proximité du cours d'eau.
- **ODD 12 — Consommation et production responsables.** Le vérin électrique évite l'usage d'huile hydraulique comme fluide d'actionnement. Cela évite aussi les déchets d'huile associés à l'entretien du circuit remplacé.

### Q2

> [!INDICATION]
> Utiliser le débit et la chute comme les deux coordonnées d'un point. Vérifier les unités des axes avant de placer ce point dans le domaine demandé.

> [!INDICATION]
> Pour la deuxième validation, calculer la grandeur en sortie de l'installation avec le rendement, puis l'exprimer dans la même unité que la valeur seuil de la définition.

#### Solution

Un mètre cube contient $1\,000\ \mathrm{L}$. Le débit fourni par le sujet devient

$$Q=250\ \mathrm{L\cdot s^{-1}}$$

Sur la figure 2, on porte le débit en abscisse et la hauteur de $270\ \mathrm{m}$ en ordonnée. Les deux axes sont gradués de façon logarithmique. Le point ainsi placé est à l'intérieur du contour rouge correspondant aux turbines Pelton. **L'implantation d'une turbine Pelton est donc possible.**

Le rendement prend en compte les pertes de conversion et donne la fraction de la puissance hydraulique disponible sous forme électrique. Avec les unités de l'énoncé, la puissance au débit maximal s'écrit

$$P_{\text{élec}}=g\,h_{\mathrm{chute}}\,Q\,\eta_{\mathrm{insta}}$$

$$P_{\text{élec}}=9{,}8\times270\times250\times0{,}8\ \mathrm{W}$$

Le produit vaut $529\,200\ \mathrm{W}$. En mégawatts, cela donne

$$\boxed{P_{\text{élec}}\approx 0{,}53\ \mathrm{MW}}$$

Le dossier définit une micro-centrale par une puissance inférieure à $2\ \mathrm{MW}$. **Le site relève de cette catégorie.**

> [!METHODE]
> La puissance hydraulique est le produit du débit massique par l'énergie de chute d'un kilogramme d'eau. Avec un débit volumique en mètres cubes par seconde, on multiplie d'abord par la masse volumique de l'eau, voisine de $1\,000\ \mathrm{kg\cdot m^{-3}}$. Avec le débit en litres par seconde, la convention de l'énoncé exploite directement la masse d'environ un kilogramme par litre d'eau.

### Q3

> [!INDICATION]
> Partir de la légende du DTR3 et retrouver l'intitulé de chaque composant dans le diagramme de blocs. Examiner ensuite s'il reçoit de l'énergie pour produire un mouvement ou s'il fournit une information sur l'état du mécanisme.

#### Solution

Le DTR3 désigne l'actionneur complet par le repère 1. Dans le diagramme de définition des blocs (BDD) du DTR4, il correspond au bloc **Vérin électrique**. Il se trouve dans la **chaîne de puissance**. À partir de l'alimentation électrique de 24 V, le motoréducteur produit une rotation et le système vis-écrou transforme cette rotation en translation de la tige. Celle-ci met en mouvement le levier qui commande le pointeau.

Le repère 2 correspond au bloc **Capteur de fin de course**, de la **chaîne d'information**. Sa fonction est d'**acquérir** l'information d'arrivée en butée, utilisée pour couper l'alimentation du moteur. Le BDD indique deux capteurs. Celui de fermeture est utilisé dans la séquence de la Q4.

> [!METHODE]
> Classer un composant d'après sa fonction. Le capteur de fin de course relève de l'acquisition même s'il provoque directement une coupure électrique.

### Q4

> [!INDICATION]
> Repérer les cases qui posent une question et celles qui donnent un ordre. Suivre, en particulier, les flèches qui ramènent au même test.

> [!INDICATION]
> Distinguer l'événement qui autorise le départ du déplacement de celui qui indique que le mouvement est terminé.

#### Solution

| Case | Proposition | Rôle dans la séquence |
| --- | --- | --- |
| A | **2** | Tester la demande de fermeture de l'injection en urgence. La branche « non » maintient l'attente en A. |
| B | **1** | Alimenter le moteur du vérin dans le sens de la fermeture. |
| C | **4** | Tester la détection de fin de course en fermeture. La branche « non » maintient la surveillance en C. |
| D | **3** | Couper l'alimentation du moteur du vérin électrique. La case suivante affiche « Injecteur fermé ». |

Une condition se formule comme une question à réponse oui ou non. Une action se rédige avec un verbe à l'infinitif.

### Q5

> [!INDICATION]
> Prendre dans le DTR6 la vitesse correspondant exactement au rapport spécifié. Utiliser la course pour obtenir la durée du déplacement, puis chercher la durée exigée dans le DTR7.

#### Solution

Pour un mouvement à vitesse constante, la distance parcourue est le produit de la vitesse par la durée. On isole la durée de fermeture sur la course $L$.

$$t_{\mathrm{ferm}}=\frac{L}{v}$$

La ligne 1L du DTR6 fournit $v=30\ \mathrm{mm\cdot s^{-1}}$. La course est de $80\ \mathrm{mm}$. En divisant la course en millimètres par la vitesse en millimètres par seconde, on obtient directement une durée en secondes.

$$t_{\mathrm{ferm}}=\frac{80}{30}\ \mathrm{s}$$

$$\boxed{t_{\mathrm{ferm}}\approx 2{,}67\ \mathrm{s}}$$

Cette durée nominale est inférieure aux $3\ \mathrm{s}$ indiquées par l'exigence de vitesse Id 2 du DTR7. **Le système est suffisamment réactif dans les conditions du calcul.**

Le résultat concerne la course du vérin qui déplace le pointeau. Le déflecteur évoqué dans la mise en situation sert à dévier rapidement le jet hors de la roue et à permettre ensuite une fermeture de l'arrivée d'eau sans provoquer de coup de bélier.

## Partie relative à l'enseignement spécifique

Les actions sur le levier bascule chargent l'axe en B. La contrainte simulée impose une limite élastique minimale, puis l'environnement et l'empreinte de production orientent le choix du matériau.

### Q6

> [!INDICATION]
> Isoler le levier 3 et reprendre les trois actions du DTR8. Écrire les conditions d'équilibre en translation et en rotation.

> [!INDICATION]
> Choisir comme point de calcul des moments le point d'application de l'action dont la direction est inconnue.

#### Solution

Le levier 3 reçoit les forces de la tige 10 en A, de la biellette 5 en B et du bâti 2 en C. À l'équilibre, leur somme vectorielle et la somme des moments en tout point sont nulles. La première condition s'écrit

$$\boxed{\vec{A}_{10\to 3}+\vec{B}_{5\to 3}+\vec{C}_{2\to 3}=\vec{0}}$$

Les forces en A et B sont verticales. La composante horizontale de la force en C doit donc être nulle pour que le levier reste en équilibre.

On calcule les moments en C selon l'axe perpendiculaire au plan. La force appliquée en C a un moment nul. Il reste

$$\boxed{M_C(\vec{A}_{10\to 3})+M_C(\vec{B}_{5\to 3})=0}$$

> [!METHODE]
> Le moment d'une force par rapport à un point s'obtient, dans le plan, à partir de son intensité et de la distance perpendiculaire du point à sa droite d'action. On affecte un signe au moment selon que la force tend à faire tourner le solide dans le sens positif ou dans le sens inverse.

### Q7

> [!INDICATION]
> Lire la borne supérieure de l'échelle de contrainte du DTR9. Convertir l'unité du logiciel en mégapascals.

> [!INDICATION]
> Partir de la condition d'élasticité en service avec le coefficient de sécurité. Isoler la caractéristique minimale du matériau à choisir.

#### Solution

Le DTR9 simule l'ouverture de l'injecteur sous charge maximale. Le haut de la légende de von Mises donne la valeur de contrainte à retenir pour l'axe en B.

$$\boxed{\sigma_{\max}=1{,}649\times10^8\ \mathrm{N\cdot m^{-2}}}$$

Un newton par mètre carré vaut un pascal. La conversion en mégapascals donne

$$\sigma_{\max}=164{,}9\ \mathrm{MPa}$$

On note $R_e$ la limite élastique et $k_s$ le coefficient de sécurité. La contrainte admissible est

$$\sigma_{\mathrm{adm}}=\frac{R_e}{k_s}$$

Il faut que la contrainte maximale reste inférieure ou égale à cette contrainte admissible. La limite élastique minimale se calcule donc par

$$R_{e,\min}=k_s\,\sigma_{\max}$$

En multipliant $164{,}9\ \mathrm{MPa}$ par $1{,}6$, on trouve

$$\boxed{R_{e,\min}\approx 264\ \mathrm{MPa}}$$

> [!PIEGE]
> Le coefficient divise la limite élastique quand on calcule la contrainte admissible. Il multiplie la contrainte simulée quand on cherche la limite élastique minimale. Le sujet fixe ensuite un seuil de sélection de $300\ \mathrm{MPa}$ pour la Q8.

### Q8

> [!INDICATION]
> Sur le DTR10, placer le seuil sur l'axe de la limite élastique et le prolonger horizontalement. Examiner les domaines qui possèdent au moins une portion du côté admissible.

#### Solution

Pour cette question, la condition imposée est

$$R_e\ge 300\ \mathrm{MPa}$$

Sur l'axe logarithmique, le seuil est légèrement sous le milieu graphique entre les graduations 100 et $1\,000\ \mathrm{MPa}$. Le milieu d'une décennie correspond à la moyenne géométrique des bornes, ici environ $316\ \mathrm{MPa}$.

Les domaines qui possèdent une partie au-dessus du seuil représentent les familles suivantes.

| Familles | Matériaux utilisables pour certaines nuances |
| --- | --- |
| Aciers et fontes | **Acier faiblement allié, fonte de fer ductile (nodulaire), acier à basse teneur en carbone, acier inoxydable.** |
| Alliages non ferreux | **Alliages de cuivre, de zinc, d'aluminium, de nickel, de titane et de tungstène.** Le domaine du zinc dépasse de peu le seuil. |

La borne supérieure apparente de l'argent reste légèrement sous la ligne des $300\ \mathrm{MPa}$. La lecture à cette échelle appelle une vérification sur une fiche matière pour les valeurs proches du seuil. Dans une famille retenue, on doit vérifier la limite élastique garantie de la nuance choisie.

### Q9

> [!INDICATION]
> Appliquer les exigences Id 3 et Id 4 aux seules familles admissibles à la Q8. Repérer lequel des deux critères apparaît directement sur le diagramme de choix.

> [!INDICATION]
> Pour le bilan, retrouver à quel endroit du mécanisme s'applique chaque effort. Puis rapprocher chaque exigence du résultat qui permet de l'évaluer.

#### Solution

L'exigence Id 3 impose la tenue en milieu humide. La famille des aciers inoxydables présente cette aptitude et comprend des nuances satisfaisant le seuil mécanique. Pour l'Id 4, l'abscisse du DTR10 donne l'empreinte de production primaire par kilogramme. L'inox est placé à gauche des alliages d'aluminium, de nickel et de titane. Pour les familles situées à gauche de l'inox, dont les alliages de cuivre, il faudrait documenter à la fois la tenue dans ce milieu et la limite élastique de la nuance retenue.

On lit environ 4 kg de CO₂ par kilogramme d'alliage de cuivre, contre 5,5 pour l'inox. À masse égale, un alliage de cuivre satisfaisant les deux conditions précédentes serait donc préférable pour l'Id 4. Le DTR10 ne donne aucune indication sur la corrosion et ne permet donc pas de désigner avec certitude le matériau admissible de plus faible empreinte.

**On choisit pour l'axe en B un acier inoxydable de nuance garantissant une limite élastique d'au moins $300\ \mathrm{MPa}$.** Le DTR1 indique déjà l'emploi d'inox 316L pour plusieurs autres pièces. La spécification de l'axe dépend de la limite élastique garantie pour son propre état de livraison.

Pour l'effort d'injection (Id 1), le dessin du DTR1 place A plus loin de C que B. Les forces en A et B étant verticales dans le modèle du DTR8, leurs bras de levier par rapport à C sont les distances horizontales $d_A$ et $d_B$. La relation des moments établie à la Q6 donne, en intensité,

$$F_B=F_A\,\frac{d_A}{d_B}$$

Puisque $d_A>d_B$, la biellette reçoit un effort amplifié. Elle le transmet au pointeau dans le modèle idéal. Au point étudié, avec $4\,130\ \mathrm{N}$ à l'entrée du levier, l'effort disponible est donc supérieur aux $500\ \mathrm{N}$ exigés. L'effort réel sur l'ensemble de la course demanderait des données de géométrie et de pertes supplémentaires.

Le temps nominal vérifie l'Id 2. À charge maximale simulée, la contrainte de l'axe reste sous la contrainte admissible pour la nuance retenue avec le coefficient de sécurité demandé. Le PEP respecte ainsi les critères mécaniques étudiés. Le choix de l'inox répond au besoin de tenue en milieu humide et limite l'empreinte de production. Le vérin électrique retire une source de pollution par l'huile hydraulique. Le bilan carbone des commandes complètes demanderait les masses et les données du cycle de vie.

## Bilan

Associer chaque exigence à un résultat avec ses conditions de validité. Retenir la conversion des unités pour l'abaque, le rôle des tests dans l'algorigramme et le choix du pivot pour le calcul des moments. Pour le matériau, appliquer le coefficient de sécurité avant de comparer les nuances admissibles sur la résistance au milieu et l'empreinte de production.
