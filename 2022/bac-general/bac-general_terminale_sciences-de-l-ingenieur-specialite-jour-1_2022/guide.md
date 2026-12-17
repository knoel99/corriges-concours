# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/90392edac6a47f290cc03ed6ec63d5859aa46125#diff-8d4211477db1462cb020be68a8b2299b84524b6033e51587bcbcb9d2ec1dfd77) |

## Présentation du sujet

L’épreuve du 11 mai 2022 dure quatre heures. Le sujet annonce trois heures à titre indicatif pour les sciences de l’ingénieur (coefficient 12) et une heure pour les sciences physiques (coefficient 4). Les deux parties se traitent sur des copies séparées.

En sciences de l’ingénieur, les Q1.1 à Q1.7 sur la stabilité du NINO sont obligatoires. Le choix A porte ensuite sur les béquilles et s’appuie sur le DR1. Le choix B traite l’autonomie et utilise le DR2. Les calculs de freinage, de répartition des forces et de charge mobilisent des modèles simples. La principale difficulté consiste à relier chaque résultat à l’exigence précise du cahier des charges.

En sciences physiques, le candidat choisit deux exercices. La panenka utilise la deuxième loi de Newton et les équations horaires. Le yaourt mobilise le premier principe, une évolution exponentielle et l’annexe à compléter. Le son combine un modèle d’atténuation et une étude des interférences. Les exercices de physique recommencent chacun à Q1.

Commencer la partie NINO par l’étude commune puis réserver un temps pour reporter les résultats sur le document-réponse. En physique, viser environ vingt-cinq minutes par exercice laisse quelques minutes pour vérifier les unités, les légendes, les conversions et l’annexe si l’exercice B est choisi. Les deux choix du NINO et les trois exercices de physique sont corrigés pour permettre l’entraînement sur tout le sujet.

## Partie 1 — Sciences de l’ingénieur

Le déplacement du NINO est commandé par l’inclinaison du buste. L’analyse distingue le déplacement, le transfert de l’usager à l’arrêt et la planification d’un trajet.

## Sous-partie 1 (obligatoire) — Stabilité et sécurité dans les différents cas d’utilisation

On suit d’abord l’angle du siège, puis la vitesse et la position du transporteur. Dans la dernière situation, l’usager prend appui sur la poignée pendant qu’il change de siège.

**Rappel de cours.** Un asservissement mesure une grandeur, la compare à la consigne et commande un actionneur. Le régime transitoire suit la perturbation. Pour évaluer le retour à l’équilibre, on relève le temps de retour, le dépassement éventuel et l’écart qui subsiste en régime établi. Pour un mouvement d’accélération constante, la courbe de la vitesse en fonction du temps est une droite.

### Q1.1

> [!INDICATION]
> Relever dans la présentation un choix lié à l’apparence du transporteur et une fonctionnalité qui caractérise son usage. Relier chacun à l’exigence d’image.

#### Solution

Le NINO propose un **design fonctionnel et esthétique** étudié pour valoriser son utilisateur. C’est aussi un **transporteur connecté**. L’application Ninedroid permet de configurer les modes de déplacement et de consulter notamment la charge de la batterie et la distance parcourue.

### Q1.2

> [!INDICATION]
> Dans la figure 3, chercher l’orientation du siège imposée par Id.1.1. Traduire l’orientation relative du siège et de la route par la valeur de l’angle étudié.

#### Solution

L’exigence Id.1.1 de la figure 3 impose que le siège reste parallèle à la route. L’angle d’inclinaison final du châssis par rapport à la route doit donc être nul.

$$
\boxed{\beta_{\mathrm{final}}=0^\circ}
$$

### Q1.3

> [!INDICATION]
> Construire une grille de comparaison avec les trois critères d’Id.1.1.1. Exprimer le seuil de dépassement en degrés pour l’inclinaison du buste simulée.

> [!INDICATION]
> Repérer sur chaque courbe le temps de retour, le pic au-delà de la position finale attendue et le niveau atteint à la fin du tracé.

#### Solution

Pour la perturbation de valeur absolue $30^\circ$, l’exigence Id.1.1.1 demande un temps de rejet inférieur à $0{,}1\,\mathrm{s}$, un dépassement inférieur à $10\,\%$ de l’amplitude de la perturbation et une erreur statique nulle. Le dépassement doit donc rester inférieur à $3^\circ$.

| Réglage | Lecture de la figure 6 | Décision |
|---|---|---|
| 1 | L’angle revient au voisinage de zéro avant $0{,}1\,\mathrm{s}$, avec un dépassement d’environ $5^\circ$. | Dépassement trop élevé. |
| 2 | L’angle se stabilise légèrement au-dessus de $0^\circ$. | Erreur statique non nulle. |
| 3 | Le dépassement est d’environ $2^\circ$ et l’angle revient au voisinage de zéro avant $0{,}1\,\mathrm{s}$, avec une valeur finale nulle à la précision du tracé. | Les trois critères sont satisfaits. |

**Seul le réglage 3 satisfait l’exigence Id.1.1.1.**

> [!METHODE]
> Pour lire le temps de rejet, partir du début de la perturbation, vers $0{,}01\,\mathrm{s}$ sur la figure 6. L’excursion initiale se produit du côté de la perturbation. Le dépassement se mesure de l’autre côté de la position d’équilibre visée, lors du retour. Le seuil de $3^\circ$ sert à lire ce pic.

### Q1.4

> [!INDICATION]
> Si le passager garde la même inclinaison, examiner ce que devient l’accélération. Préparer l’application numérique avec l’unité angulaire demandée par la loi.

#### Solution

À inclinaison du buste constante, après la phase transitoire, l’accélération est constante et dirigée suivant l’axe du déplacement. Le NINO est en **translation rectiligne uniformément variée**. Pour le freinage étudié, cette translation est décélérée.

$$
\alpha=\frac{\pi}{6}\,\mathrm{rad}
$$

$$
A=-2{,}1\,\alpha
$$

$$
\boxed{A\simeq-1{,}1\,\mathrm{m\,s^{-2}}}
$$

> [!PIEGE]
> La proportionnalité à $\alpha$ est donnée pour une mesure en radians. On convertit un angle en degrés en le multipliant par $\pi/180$. Pendant le freinage, la vitesse initiale est positive et l’accélération signée est négative.

### Q1.5

> [!INDICATION]
> Convertir la vitesse maximale en mètres par seconde et écrire l’expression de la vitesse pendant le freinage. À quelle valeur de la vitesse correspond l’instant cherché ?

> [!INDICATION]
> Tracer mentalement la droite de la vitesse en fonction du temps. La distance parcourue se lit comme l’aire sous la portion qui va du début du freinage à l’arrêt.

#### Solution

La vitesse initiale vaut $v_0=10/3{,}6\,\mathrm{m\,s^{-1}}$. Pendant le freinage, $v(t)=v_0+At$. À l’arrêt, la vitesse est nulle.

$$
t_{\text{arrêt}}=\frac{v_0}{|A|}
$$

$$
\boxed{t_{\text{arrêt}}\simeq 2{,}5\,\mathrm{s}}
$$

La vitesse décroît linéairement de $v_0$ à zéro. La distance est le produit de la durée par la vitesse moyenne $v_0/2$.

$$
d_{\mathrm{freinage}}=\frac{v_0^2}{2|A|}
$$

$$
\boxed{d_{\mathrm{freinage}}\simeq 3{,}5\,\mathrm{m}}
$$

La distance calculée est inférieure à la limite de $4\,\mathrm{m}$. **L’exigence Id.1.4 est satisfaite dans la situation modélisée.**

> [!METHODE]
> À accélération constante, la durée est proportionnelle à la vitesse de départ et la distance est proportionnelle à son carré. En gardant la même décélération, doubler la vitesse multiplie par quatre la distance de freinage.

### Q1.6

> [!INDICATION]
> Examiner les deux ordonnées séparément. Relever le maximum puis la tendance de l’inclinaison, et lire la position du transporteur en fin de graphe.

> [!INDICATION]
> Vérifier le facteur d’échelle imprimé sur l’axe de l’inclinaison. Relire ensuite l’exigence qui concerne le déplacement au sol pendant le transfert.

#### Solution

Après l’action sur la poignée, l’inclinaison passe par un maximum d’environ $3{,}1\times10^{-3}\,{}^\circ$ vers $0{,}08\,\mathrm{s}$, puis revient au voisinage de zéro. Le siège retrouve une orientation parallèle au sol dans la simulation.

Sur la même durée, $x(t)$ décroît et atteint environ $-0{,}074\,\mathrm{m}$ à $0{,}50\,\mathrm{s}$. Le NINO s’est donc déplacé d’environ $7\,\mathrm{cm}$ dans le sens négatif de l’axe choisi. **L’exigence d’immobilité Id.2.3 est enfreinte.**

> [!PIEGE]
> La position $x(t)$ est mesurée par rapport au départ. Un signe négatif indique ici une translation dans le sens opposé à l’axe positif. Le graphe de $\beta(t)$ renseigne sur l’orientation du siège.

### Q1.7

> [!INDICATION]
> Identifier l’action que l’asservissement exerce pour redresser le siège. Chercher ensuite quel dispositif peut reprendre les efforts de l’usager pendant le transfert.

#### Solution

Lorsqu’il rétablit l’horizontalité du siège, l’auto-balancement commande la rotation des roues, ce qui déplace le transporteur. Au transfert, **les béquilles sont mises en appui au sol et l’auto-balancement est désactivé**. Les appuis des béquilles stabilisent alors le NINO avec les roues au sol, pendant que l’usager prend appui sur la poignée.

## Sous-partie 2 (choix A) — Validation de la solution de béquille

La figure 11 règle la position de la béquille. Les figures 12 et 13 servent à déterminer où mesurer la vitesse de la tige et quelle tension lui correspond. Le DR1 donne ensuite les charges pour l’étude statique.

**Rappel de cours.** Un mouvement uniforme parcourt une distance égale au produit de la vitesse par la durée. Un vérin à vis-écrou convertit une rotation en translation. Pour un système immobile, l’équilibre impose une somme des forces nulle et un moment résultant nul. Le moment d’une force par rapport à un point dépend de la distance de ce point à la droite d’action.

### Q1.8

> [!INDICATION]
> Sur la figure 11, repérer la cote du sol par rapport au centre de la roue. Chercher le point de contact compatible avec les deux conditions de l’énoncé.

> [!INDICATION]
> Encadrer cette cote dans le tableau pour lire la course. Utiliser la durée maximale pour déterminer la vitesse minimale.

#### Solution

L’axe vertical du schéma est orienté vers le haut, avec l’origine à l’axe de la roue. Le sol se trouve à une cote égale à l’opposé du rayon de la roue.

$$
y_{\mathrm{sol}}=-\frac{390}{2}\,\mathrm{mm}
$$

Pour que la béquille touche le sol et que la roue reste en appui, le point $A$ doit atteindre exactement la cote du sol.

$$
\boxed{y_A=-195\,\mathrm{mm}}
$$

Le tableau de la figure 11 encadre cette cote entre $-194{,}6\,\mathrm{mm}$ pour $54{,}2\,\mathrm{mm}$ de course et $-195{,}2\,\mathrm{mm}$ pour $54{,}3\,\mathrm{mm}$. Par interpolation locale, la course vaut environ $54{,}27\,\mathrm{mm}$, arrondie à **$54{,}3\,\mathrm{mm}$**.

La tige part de la position escamotée. Sa vitesse uniforme minimale est obtenue pour la durée maximale de $5\,\mathrm{s}$.

$$
v_{\min}=\frac{c}{t_{\max}}
$$

$$
\boxed{v_{\min}\simeq 10{,}9\,\mathrm{mm\,s^{-1}}}
$$

> [!METHODE]
> La cote et la course sont liées localement. Entre deux lignes du tableau, on peut estimer la course à la même fraction de l’intervalle que la cote recherchée. Pour $y_A$, les roues et la jambe touchent simultanément le sol à la cote limite. Une cote plus élevée laisse la béquille en l’air. Une course au-delà du contact tend à soulever le châssis dans le modèle rigide.

### Q1.9

> [!INDICATION]
> Suivre la puissance de la batterie jusqu’à la tige. Repérer le bloc où la nature du mouvement change et regarder de quel côté se trouve la sortie recherchée.

#### Solution

Le capteur doit mesurer une **vitesse de translation de la tige**. Sur la figure 12, cette grandeur est accessible en sortie du système vis-écrou. Le repère 2 est électrique et les repères 3 et 4 sont sur la partie mécanique en rotation.

**Raccorder le port 1 au repère 5.**

> [!METHODE]
> L’unité affichée sur le capteur aide à reconnaître le domaine physique. Une vitesse en $\mathrm{mm\,s^{-1}}$ correspond ici au déplacement linéaire d’une pièce mobile. Le domaine électrique porte une tension et un courant. Le domaine de la rotation transmet une vitesse angulaire et un couple.

### Q1.10

> [!INDICATION]
> Aller de la vitesse imposée vers la courbe, puis redescendre sur l’axe des tensions. Reprendre la relation donnée pour isoler le rapport cyclique.

#### Solution

Sur la figure 13, l’horizontale à $11\,\mathrm{mm\,s^{-1}}$ coupe la caractéristique pour une tension d’environ **$27\,\mathrm V$**. Le rapport cyclique $r$ satisfait $U_{\mathrm{moteur}}=rU_{\mathrm{bat}}$, avec $U_{\mathrm{bat}}=55\,\mathrm V$ pour le modèle du vérin.

$$
r=\frac{U_{\mathrm{moteur}}}{U_{\mathrm{bat}}}
$$

$$
\boxed{r\simeq0{,}49}
$$

Cela correspond à **environ $49\,\%$**.

> [!PIEGE]
> Ici la tension est la grandeur recherchée. Commencer la lecture sur l’axe vertical. Le rapport cyclique est un nombre entre zéro et un, que l’on multiplie par cent pour l’exprimer en pourcentage.

### Q1.11

> [!INDICATION]
> Isoler le système demandé et placer les forces en leurs points d’application. Dans le plan de symétrie, les actions des deux roues se regroupent en E.

> [!INDICATION]
> Choisir un point de calcul des moments qui simplifie les actions du poids et des roues. Comparer les bras de levier des deux béquilles.

#### Solution

Sur le DR1, tracer le poids $\vec P$ de l’ensemble S en G, vertical vers le bas. On modélise les appuis ponctuels par des contacts sans frottement sur le sol horizontal. Tracer donc verticalement vers le haut les réactions du sol en A et B et, en E, la résultante des actions du sol sur les roues en C et D.

```text
             G
             ↓ P
   ↑ R_A     ↑ R_E     ↑ R_B
   A         E         B  ─── sol
```

On note $R_A$ et $R_B$ les intensités des réactions des béquilles dans le modèle du DR1. Les droites d’action du poids et de la résultante des roues passent par $G$. Avec les bras de levier égaux de longueur $\ell$ pour les deux béquilles, le moment total en $G$ donne

$$
\ell(R_B-R_A)=0
$$

Comme les réactions ont la même direction et le même sens, on obtient

$$
\boxed{\vec R_A=\vec R_B}
$$

> [!METHODE]
> Le bras de levier d’une force est la distance du point choisi à sa droite d’action. Ici, choisir G fait disparaître les contributions du poids et de la réaction en E. Les deux autres moments ont des signes opposés, car les béquilles sont situées de part et d’autre de la verticale passant par G.

### Q1.12

> [!INDICATION]
> Recenser les masses qui composent l’ensemble dans chaque colonne du DR1. Projeter ensuite l’équilibre des forces sur l’axe vertical.

> [!INDICATION]
> Compter tous les appuis dans la somme des forces. Le tableau rapporte un effort pour une seule béquille et un effort pour une seule roue.

#### Solution

Pour une masse totale $m_S$, le poids vaut $P=m_Sg$. À l’équilibre, la somme des forces projetée sur la verticale montante donne

$$
2R_A+2R_C=P
$$

Le DR1 fixe $R_A=R_B=180\,\mathrm N$ dans les trois cas. D’après l’énoncé, les réactions en C et D sont égales. Chacune a donc pour intensité

$$
\boxed{R_C=\frac{P-2R_A}{2}}
$$

| Grandeur | NINO seul | NINO et passager de 40 kg | NINO et passager de 90 kg |
|---|---:|---:|---:|
| Masse totale (kg) | 48 | 88 | 138 |
| Poids total $P$ (N) | 470,88 | 863,28 | 1 353,78 |
| Effort en A ou B (N) | 180 | 180 | 180 |
| **Effort en C ou D (N)** | **55,44** | **251,64** | **496,89** |

> [!METHODE]
> Après avoir déduit du poids total les deux réactions des béquilles, partager l’effort vertical restant entre les deux roues. Conserver les valeurs non arrondies pour calculer les pourcentages de la question suivante.

### Q1.13

> [!INDICATION]
> Pour chaque charge, rapporter l’effort d’un seul appui au poids de la colonne. Repérer la plus faible des parts obtenues, puis confronter cette valeur au seuil.

#### Solution

Le pourcentage du poids sur un appui de réaction d’intensité $R$ est $100R/P$.

| Part du poids total | NINO seul | NINO et passager de 40 kg | NINO et passager de 90 kg |
|---|---:|---:|---:|
| En A ou B | 38,2 % | 20,9 % | 13,3 % |
| En C ou D | 11,8 % | 29,1 % | 36,7 % |

La plus petite part du poids vaut environ $11{,}8\,\%$, sur une roue du transporteur seul. Elle dépasse le seuil de $10\,\%$. **L’exigence Id.2.2.1 est satisfaite pour les trois chargements étudiés avec le modèle du DR1.**

> [!METHODE]
> Pour contrôler le tableau, additionner deux fois la part d’une béquille et deux fois la part d’une roue. Le total doit être proche de $100\,\%$. À effort de béquille fixé, cette part décroît quand le poids augmente, tandis que la part portée par chaque roue croît. Les chargements extrêmes permettent ainsi de contrôler les charges intermédiaires dans le même modèle.

## Sous-partie 2 (choix B) — Prédiction d’autonomie sur un parcours donné

Le fichier GPX fournit les points. À partir des tronçons, on calcule une durée et une puissance absorbée, puis on cumule les énergies. L’état de charge met ce bilan en relation avec la capacité énergétique de la batterie.

**Rappel de cours.** Dans un triangle rectangle, la tangente de l’angle est le rapport du côté opposé au côté adjacent. L’énergie est le produit d’une puissance constante par une durée. Avec une puissance en watts, une durée en secondes donne des joules et une durée en heures donne des wattheures. Une capacité en ampères-heures mesure une quantité de charge électrique.

### Q1.14

> [!INDICATION]
> Compter les décimales pour les angles et regarder comment s’écrit l’altitude. Imaginer la différence angulaire entre deux points consécutifs d’une promenade à l’échelle du globe.

#### Solution

Le fichier GPX affiche **l’élévation au mètre et la latitude et la longitude au millionième de degré**. Deux points successifs d’un parcours urbain sont très proches à l’échelle de la Terre. Leur écart angulaire est donc très petit et il faut suffisamment de décimales pour distinguer ces points et estimer la longueur des tronçons. Les décimales du fichier indiquent la résolution de l’enregistrement.

> [!METHODE]
> Le dernier chiffre fourni indique le pas de résolution du fichier. La précision physique du capteur s’évaluerait en comparant ses relevés à des positions de référence.

### Q1.15

> [!INDICATION]
> Orienter le dénivelé dans le sens de parcours. Dans le triangle de la figure 19, repérer les côtés à utiliser pour la tangente, puis pour le théorème de Pythagore.

> [!INDICATION]
> Pour l’application numérique, reprendre les deux premières altitudes du DR2 et la distance projetée déjà calculée par le logiciel.

#### Solution

L’écart d’altitude est orienté de $i$ vers $i+1$. La pente en pourcentage est cent fois le rapport du dénivelé à la longueur horizontale. La longueur réelle est l’hypoténuse du triangle rectangle de la figure 19.

$$
\boxed{\mathrm{denivele}[i]=\mathrm{elevation}[i+1]-\mathrm{elevation}[i]}
$$

$$
\boxed{\mathrm{pente}[i]=100\,\frac{\mathrm{denivele}[i]}{\mathrm{distance\_projetee}[i]}}
$$

$$
\boxed{\mathrm{distance\_reelle}[i]=\sqrt{\mathrm{distance\_projetee}[i]^2+\mathrm{denivele}[i]^2}}
$$

Sur le tronçon $1\to2$ du DR2, l’altitude passe de $87\,\mathrm m$ à $89\,\mathrm m$ pour une distance horizontale de $17{,}47\,\mathrm m$. Le dénivelé est de $2\,\mathrm m$.

$$
\mathrm{pente}[1]=100\,\frac{2}{17{,}47}
$$

$$
\mathrm{distance\_reelle}[1]=\sqrt{17{,}47^2+2^2}\,\mathrm m
$$

**À inscrire dans le DR2** — pente $11{,}45\,\%$ et distance réelle $17{,}58\,\mathrm m$.

> [!PIEGE]
> Le signe du dénivelé distingue une montée d’une descente. La pente utilise la distance horizontale. La distance réelle combine les deux côtés perpendiculaires et reste positive quand le dénivelé change de signe.

### Q1.16

> [!INDICATION]
> Lire l’équation sous le tableau de la figure 20. Traduire sa puissance de degré deux dans la syntaxe Python et identifier la condition donnée pour employer le polynôme.

> [!INDICATION]
> Sur le dernier tronçon, lire directement la valeur de la pente dans la colonne en pourcentage du DR2. Vérifier ensuite quelle branche du code doit être exécutée.

#### Solution

Pour une pente positive, la figure 20 donne la puissance en watts par le polynôme $0{,}5p^2+27{,}7p+53$, avec $p$ exprimé en pourcentage. Pour une pente négative ou nulle, on retient la valeur à pente nulle.

Les trois blancs du DR2 sont, dans l’ordre, `pente[i]`, `0.5 * pente[i]**2 + 27.7 * pente[i] + 53` et `53`. Pour rendre la fonction exécutable en Python, on écrit les mots-clés en minuscules et on remplace `pente[i]` par un nom de paramètre simple dans sa définition.

```python
def calc_P_absorbee(pente):
    if pente > 0:
        return 0.5 * pente**2 + 27.7 * pente + 53
    return 53
```

Dans la boucle, le résultat de `calc_P_absorbee(pente[i])` est affecté à `P_absorbee[i]`. Le DR2 donne une pente de $12{,}24\,\%$ pour le dernier tronçon.

$$
P_{\text{absorbée}}[174]=(0{,}5\times12{,}24^2+27{,}7\times12{,}24+53)\,\mathrm W
$$

$$
\boxed{P_{\text{absorbée}}[174]\simeq467{,}0\,\mathrm W}
$$

> [!METHODE]
> La fonction reçoit une valeur scalaire. L’indexation du tableau des pentes se fait à l’appel. Dans le polynôme, la variable est la valeur numérique indiquée dans la colonne « pente % ». Pour la pente du dernier tronçon, on saisit donc `12.24`. À la jonction des deux cas, le polynôme donne bien la même valeur que la branche de pente négative.

### Q1.17

> [!INDICATION]
> Employer la distance réelle et convertir la vitesse en mètres par seconde. Dans le produit de la puissance par la durée, préparer la conversion nécessaire pour obtenir des wattheures.

> [!INDICATION]
> La colonne de droite du DR2 donne une consommation cumulée. Identifier la ligne qui contient le cumul d’énergie avant le dernier tronçon.

#### Solution

Le dernier tronçon mesure $49{,}4\,\mathrm m$. La vitesse de déplacement vaut $6/3{,}6\,\mathrm{m\,s^{-1}}$.

$$
t[174]=\frac{\mathrm{distance\_reelle}[174]}{v}
$$

$$
\boxed{t[174]\simeq29{,}6\,\mathrm s}
$$

Pour obtenir l’énergie en wattheures avec une puissance en watts, la durée doit être exprimée en heures. Le DR2 donne $150\,\mathrm{Wh}$ consommés au terme du tronçon précédent.

$$
E_{\mathrm{conso}}[174]=\frac{P_{\text{absorbée}}[174]\,t[174]}{3600}
$$

$$
\boxed{E_{\mathrm{conso}}[174]\simeq3{,}84\,\mathrm{Wh}}
$$

$$
E_{\mathrm{conso\_totale}}=150\,\mathrm{Wh}+E_{\mathrm{conso}}[174]
$$

$$
\boxed{E_{\mathrm{conso\_totale}}\simeq154\,\mathrm{Wh}}
$$

> [!PIEGE]
> Pour l’énergie, $1\,\mathrm{Wh}$ correspond à $3\,600\,\mathrm J$. On peut garder $t[174]=29{,}64\,\mathrm s$ et la puissance non arrondie jusqu’à l’étape du cumul. La valeur $2{,}6\,\mathrm{Wh}$ inscrite sur la ligne précédente représente l’énergie d’un seul tronçon.

### Q1.18

> [!INDICATION]
> Commencer par un seul pack. Associer l’addition des tensions ou des capacités au type de montage en série ou en parallèle.

> [!INDICATION]
> Vérifier l’unité de l’énergie cherchée en combinant la tension nominale et la capacité totale.

#### Solution

Chaque élément est donné pour $3{,}6\,\mathrm V$ et une capacité minimale de $2{,}9\,\mathrm{Ah}$ (figure 22). Les tensions des quinze éléments en série s’ajoutent dans un pack. Les quatre packs en parallèle ont la même tension et leurs capacités s’additionnent.

$$
U_{\mathrm{bat}}=15U_{\text{élément}}
$$

$$
\boxed{U_{\mathrm{bat}}=54\,\mathrm V}
$$

$$
C_{\mathrm{bat}}=4C_{\text{élément}}
$$

$$
\boxed{C_{\mathrm{bat}}=11{,}6\,\mathrm{Ah}}
$$

$$
E_{\mathrm{bat},100\,\%}=U_{\mathrm{bat}}C_{\mathrm{bat}}
$$

$$
\boxed{E_{\mathrm{bat},100\,\%}\simeq626\,\mathrm{Wh}}
$$

> [!METHODE]
> En série, le même courant traverse chaque élément, tandis que les différences de potentiel s’additionnent. En parallèle, les packs sont à la même tension et contribuent ensemble à la charge fournie. La tension de cette association se calcule avec les valeurs nominales de la figure 22.

### Q1.19

> [!INDICATION]
> Repérer les nouvelles valeurs fixées dans l’énoncé. Calculer l’énergie restante, la rapporter à la quantité d’énergie stockée à pleine charge et comparer au seuil.

#### Solution

Avec les valeurs imposées à cette question, la batterie pleine contient initialement $620\,\mathrm{Wh}$. Après consommation de $155\,\mathrm{Wh}$, il reste $465\,\mathrm{Wh}$.

$$
\mathrm{SOC}=100\,\frac{E_{\mathrm{init}}-E_{\mathrm{conso\_totale}}}{E_{\mathrm{bat},100\,\%}}
$$

$$
\mathrm{SOC}=100\,\frac{620-155}{620}
$$

**L’état de charge final est de 75 %.** Il dépasse de 45 points le seuil de 30 %. Le NINO peut effectuer la promenade modélisée avec la réserve demandée.

> [!METHODE]
> On peut vérifier la réserve directement en énergie. À pleine charge, le seuil de $30\,\%$ correspond à $0{,}30\times620\,\mathrm{Wh}$, soit $186\,\mathrm{Wh}$. L’énergie estimée en fin de parcours, $465\,\mathrm{Wh}$, est supérieure à cette réserve.

## Partie 2 — Sciences physiques

Chaque exercice peut être abordé directement. Pour les schémas, indiquer les axes ou le sens de propagation, et placer les grandeurs aux points auxquels elles se rapportent.

## Exercice A — La panenka

Le tir est étudié après le départ du ballon. Le chronométrage et la hauteur de passage permettent de reconstruire les deux composantes de la vitesse initiale.

**Rappel de cours.** Dans un référentiel galiléen, la résultante des forces sur un point matériel de masse constante est le produit de sa masse par son accélération. Une première intégration de l’accélération donne la vitesse. Une seconde donne la position. Les conditions initiales fixent les constantes d’intégration.

### Q1

> [!INDICATION]
> Délimiter la phase du mouvement étudiée et faire l’inventaire des interactions encore présentes entre le ballon et son environnement.

#### Solution

Pendant le vol, l’air est négligé et le ballon a quitté le pied et le sol. **Le ballon est uniquement soumis à son poids** $\vec P=m\vec g$, appliqué au centre de gravité $G$, vertical vers le bas.

```text
  (●) G
   ↓  poids P
```

> [!METHODE]
> Pour le bilan d’une force, placer l’origine de la flèche au point d’application. Indiquer sa direction, son sens et le nom de l’action. La flèche du poids part du centre de gravité et suit la verticale descendante.

### Q2

> [!INDICATION]
> Appliquer la deuxième loi de Newton, puis projeter sur les deux axes de la figure. Le choix d’un axe vertical ascendant fixe le signe de la composante verticale.

#### Solution

Dans le référentiel terrestre supposé galiléen, la deuxième loi de Newton donne $m\vec a=\vec P$. Comme l’axe $y$ est orienté vers le haut et $x$ vers la cage, les coordonnées sont

$$
\boxed{\vec a=\begin{pmatrix}0\\-g\end{pmatrix}}
$$

### Q3

> [!INDICATION]
> Intégrer séparément sur les deux axes. Fixer les constantes de la vitesse avec les composantes de lancement.

> [!INDICATION]
> Pour la seconde intégration, utiliser la position initiale visible sur le schéma. Vérifier les expressions obtenues en les dérivant.

#### Solution

Par intégration des composantes de l’accélération, les vitesses sont $v_x(t)=v_{0x}$ et $v_y(t)=v_{0y}-gt$. Le centre du ballon part de l’origine du repère. Une seconde intégration donne

$$
\boxed{x(t)=v_{0x}t}
$$

$$
\boxed{y(t)=v_{0y}t-\frac{1}{2}gt^2}
$$

> [!METHODE]
> Le bilan des conditions initiales est différent à chaque intégration. Pour la vitesse, on connaît les deux composantes initiales. Pour la position, l’origine du repère a été choisie au point de départ. Une équation horaire se contrôle en retrouvant d’abord la vitesse par dérivation, puis l’accélération.

### Q4

> [!INDICATION]
> Éliminer le temps pour déterminer la forme de la courbe. Utiliser le signe du terme de degré deux et placer le point de passage sur la ligne de but.

#### Solution

En éliminant $t$ entre les équations horaires, on obtient

$$
y(x)=\frac{v_{0y}}{v_{0x}}x-\frac{g}{2v_{0x}^{\,2}}x^2
$$

Tracer **un arc de parabole concave vers le bas**, partant de $O$ avec la direction de $\vec v_0$. Pour ce tir, le ballon franchit la ligne de but au point $B$ de coordonnées $(D,h/2)$, dans la branche descendante comme le confirment les vitesses de la Q5.

```text
 y ↑           g ↓           ligne de but
   │                              ┆╲    ← barre (hauteur h)
   │             ········         ┆ ╲
   │     v₀  ····        ····     ┆  ╲
   │     ↗···                ·····●   ╲   B (hauteur h/2)
   │  ···                         ┆    ╲
 O └──────────────────────────────┴─────┴──→ x
                                  D
```

> [!METHODE]
> Le sommet de l’arc est atteint lorsque la vitesse verticale s’annule. D’après les composantes obtenues à la Q5, cette date vaut environ $0{,}61\,\mathrm s$. Le passage à $0{,}96\,\mathrm s$ se situe donc après le sommet.

### Q5

> [!INDICATION]
> À la date mesurée sur la vidéo, exprimer les deux coordonnées du ballon à partir de la géométrie de la cage et de la distance de tir. Remplacer ces coordonnées dans les lois horaires.

> [!INDICATION]
> Isoler l’inconnue dans chaque équation. Sur l’axe vertical, le terme gravitationnel doit être pris en compte avant de diviser par le temps.

#### Solution

À la date $t_b$, le ballon est à l’abscisse $D$ et approximativement à la hauteur $h/2$. L’évaluation des deux équations horaires à cette date donne

$$
v_{0x}=\frac{D}{t_b}
$$

$$
v_{0y}=\frac{h/2+\tfrac12 gt_b^2}{t_b}
$$

Avec $D=11\,\mathrm m$ et $t_b=0{,}96\,\mathrm s$, on trouve **$v_{0x}\simeq11{,}5\,\mathrm{m\,s^{-1}}$**. En prenant $h=2{,}44\,\mathrm m$ et $g=9{,}81\,\mathrm{m\,s^{-2}}$, on obtient **$v_{0y}\simeq6{,}0\,\mathrm{m\,s^{-1}}$**.

> [!METHODE]
> Le repère décrit une coupe verticale suivant la direction du tir. Le milieu de la cage dans le sens de la largeur situe le tir dans cette coupe. Le milieu dans le sens de la hauteur fixe l’ordonnée à utiliser dans le calcul.

### Q6

> [!INDICATION]
> Former la norme du vecteur vitesse à partir des deux composantes. Comparer la valeur obtenue à la vitesse de référence dans une unité commune.

#### Solution

La norme de la vitesse initiale se calcule à partir des deux composantes.

$$
v_0=\sqrt{v_{0x}^{\,2}+v_{0y}^{\,2}}
$$

$$
v_0\simeq12{,}9\,\mathrm{m\,s^{-1}}
$$

Après conversion, **$v_0\simeq47\,\mathrm{km\,h^{-1}}$**. Cette vitesse représente environ $39\,\%$ des $120\,\mathrm{km\,h^{-1}}$ d’un penalty classique. La comparaison confirme la faible vitesse imprimée au ballon.

> [!PIEGE]
> La comparaison porte sur la vitesse initiale entière. La composante horizontale n’est qu’un des côtés du triangle des vitesses. Pour passer de mètres par seconde à kilomètres par heure, multiplier par $3{,}6$.

## Exercice B — La fermentation lactique du yaourt

La première expérience sert à identifier les paramètres d’un modèle de refroidissement, puis à calculer le temps passé dans une plage de température. L’annexe permet de refaire une partie de l’analyse par lecture graphique, avec deux enveloppes isolantes.

**Rappel de cours.** Un transfert thermique reçu est positif avec la convention du sujet. Pour une capacité thermique constante, la variation d’énergie interne est proportionnelle à la variation de température. Le modèle du premier ordre décrit l’évolution de l’écart à la température ambiante par une exponentielle décroissante.

### Q1

> [!INDICATION]
> Comparer la température du lait à celle de la pièce et en déduire le signe du transfert que le système est censé recevoir.

#### Solution

Le récipient et le lait sont initialement plus chauds que l’air ambiant. Tant que $T(t)>T_{\mathrm{ext}}$, la loi de Newton donne $Q<0$ pour le transfert reçu par le système. **Le transfert thermique a lieu du système vers le milieu extérieur.**

### Q2

> [!INDICATION]
> Construire l’écart de température dans l’ordre « après moins avant ». Le signe de cette différence suffit à trouver celui de la variation d’énergie.

#### Solution

Pour la capacité thermique constante $C$, la variation d’énergie interne s’écrit

$$
\boxed{\Delta U=C\bigl[T(t+\Delta t)-T(t)\bigr]}
$$

Au cours du refroidissement, la température diminue. Avec $C>0$, on a donc **$\Delta U<0$**.

### Q3

> [!INDICATION]
> Identifier les échanges d’énergie retenus pour le récipient et son contenu. Égaler la variation d’énergie interne au transfert reçu.

> [!INDICATION]
> Faire apparaître le taux de variation de la température en divisant par la durée. Après passage à la limite, chercher le regroupement des constantes qui possède la dimension d’un temps.

#### Solution

Le système est au repos et ne reçoit aucun travail dans le modèle. Le premier principe se réduit à $\Delta U=Q$. En remplaçant les deux expressions, puis en divisant par $\Delta t$, on obtient

$$
C\,\frac{T(t+\Delta t)-T(t)}{\Delta t}=hS\bigl[T_{\mathrm{ext}}-T(t)\bigr]
$$

À la limite lorsque $\Delta t$ tend vers zéro,

$$
C\,\frac{\mathrm dT}{\mathrm dt}=hS\bigl[T_{\mathrm{ext}}-T(t)\bigr]
$$

En posant la durée caractéristique

$$
\boxed{\tau=\frac{C}{hS}}
$$

et en divisant par $C$, l’équation s’écrit

$$
\boxed{\frac{\mathrm dT}{\mathrm dt}+\frac{T(t)}{\tau}=\frac{T_{\mathrm{ext}}}{\tau}}
$$

> [!METHODE]
> Le produit $hS$ s’exprime en watts par kelvin et $C$ en joules par kelvin. Le rapport $C/(hS)$ a l’unité du joule par watt, donc de la seconde. Cette analyse dimensionnelle permet de vérifier l’expression de la durée caractéristique.

### Q4

> [!INDICATION]
> Lire séparément l’ordonnée à l’origine, l’asymptote et la constante qui règle l’échelle de temps dans l’exposant.

#### Solution

Dans l’expression $27+29\,\mathrm e^{-t/38}$, avec $t$ en minutes, le terme constant est la température ambiante. Le coefficient de l’exponentielle est l’écart initial à l’ambiance.

$$
\boxed{T_{\mathrm{ext}}=27\,^\circ\mathrm C}
$$

$$
\boxed{T_0=56\,^\circ\mathrm C}
$$

Le dénominateur dans l’exposant fixe **$\tau=38\,\mathrm{min}$**.

> [!PIEGE]
> Le coefficient placé devant l’exponentielle mesure l’excès initial de température. Pour calculer la température initiale, évaluer toute l’expression au temps zéro, lorsque l’exponentielle vaut un.

### Q5

> [!INDICATION]
> Représenter une courbe de refroidissement avec une bande horizontale entre les deux températures optimales. Repérer le sens de traversée de la bande.

> [!INDICATION]
> Trouver les dates de franchissement en isolant l’exponentielle et en prenant le logarithme. Comparer la durée obtenue à la durée minimale.

#### Solution

La température décroît de $56\,^\circ\mathrm C$ à $27\,^\circ\mathrm C$. Le temps de passage à une température $\theta$ est

$$
t_\theta=\tau\ln\!\left(\frac{T_0-T_{\mathrm{ext}}}{\theta-T_{\mathrm{ext}}}\right)
$$

$$
t_{45}=38\ln\!\left(\frac{29}{18}\right)\,\mathrm{min}
$$

$$
t_{42}=38\ln\!\left(\frac{29}{15}\right)\,\mathrm{min}
$$

Le système entre dans la plage optimale vers $18\,\mathrm{min}$ et en sort vers $25\,\mathrm{min}$. **Il y reste environ sept minutes**, durée très inférieure aux trois à quatre heures demandées. La condition de température pour la fermentation échoue.

> [!METHODE]
> Pour la logarithmisation, on écrit d’abord le rapport des écarts à l’ambiante. Ce rapport est positif et sans dimension. L’intervalle utile commence à l’entrée dans la plage et sa durée s’obtient en soustrayant les deux dates.

### Q6

> [!INDICATION]
> Dans la solution exponentielle, évaluer l’écart à l’ambiante lorsque le temps vaut la durée caractéristique. Construire l’ordonnée correspondante à partir des températures initiale et finale.

> [!INDICATION]
> Tracer cette ordonnée dans l’annexe. Lire sur l’axe des temps les deux intersections en distinguant les symboles de la légende.

#### Solution

Pour un refroidissement exponentiel, la durée caractéristique est l’abscisse du point où l’écart à la température ambiante est divisé par $\mathrm e$.

$$
T(\tau)=T_{\mathrm{ext}}+\frac{T_0-T_{\mathrm{ext}}}{\mathrm e}
$$

Avec la température initiale voisine de $56\,^\circ\mathrm C$ et la température finale proche de $27\,^\circ\mathrm C$, tracer une horizontale vers $37{,}7\,^\circ\mathrm C$ dans l’annexe. Les projections sur l’axe des temps donnent **environ $70\,\mathrm{min}$ pour le carton seul et $90\,\mathrm{min}$ pour l’aluminium associé au carton**. L’ajout de la feuille augmente la durée caractéristique.

> [!METHODE]
> Après une durée caractéristique, il reste environ $37\,\%$ de l’écart initial à l’ambiante. On peut prolonger la tendance des premiers points jusqu’à l’origine pour estimer $T_0$ et prendre la température vers laquelle convergent les derniers points pour $T_{\mathrm{ext}}$. La comparaison reste lisible à l’échelle des graduations.

### Q7

> [!INDICATION]
> Comparer les durées nécessaires pour que les deux systèmes atteignent la même température. Relier le rythme de refroidissement aux échanges d’énergie avec l’extérieur.

#### Solution

Avec la feuille d’aluminium, la température reste plus élevée lors du refroidissement. À capacité thermique comparable, la puissance thermique cédée au milieu extérieur est donc plus faible à écart de température donné. **La feuille ralentit le refroidissement.** Elle peut en particulier réduire les pertes par rayonnement en réfléchissant une partie du rayonnement thermique.

### Q8

> [!INDICATION]
> Sélectionner la série correspondant à la troisième expérience. Repérer par deux horizontales l’entrée et la sortie de la plage de fermentation.

#### Solution

Sur l’annexe, tracer les horizontales à $45\,^\circ\mathrm C$ et $42\,^\circ\mathrm C$. Pour les points en croix (aluminium et carton), les abscisses lues sont environ $42\,\mathrm{min}$ et $59\,\mathrm{min}$.

$$
\Delta t_{\mathrm{opt}}=t_{42}-t_{45}
$$

**La plage optimale est maintenue environ $17\,\mathrm{min}$**, ce qui reste très inférieur à la durée requise de trois à quatre heures.

> [!METHODE]
> L’annexe fournit des points de mesure. Pour chaque seuil, estimer le passage entre les deux points qui l’encadrent. La lecture à quelques minutes près suffit, car la durée à vérifier est de plusieurs heures.

### Q9

> [!INDICATION]
> Même avec les enveloppes, une partie de l’énergie quitte le système. Quel échange supplémentaire peut stabiliser la température ?

#### Solution

La yaourtière électrique fournit de l’énergie thermique pour compenser les pertes vers l’extérieur. **La régulation maintient le mélange entre $42$ et $45\,^\circ\mathrm C$ pendant plusieurs heures**, ce qui permet de respecter la condition de température de la fermentation.

> [!METHODE]
> Au maintien en température, la variation moyenne d’énergie interne est proche de zéro. La puissance thermique apportée par le chauffage compense alors les pertes, et la régulation adapte cet apport quand la température varie.

## Exercice C — La physique du son sur un mobile multifonction (téléphone portable)

La première expérience compare les mesures de niveau sonore à un modèle de propagation. Dans la deuxième, un déplacement uniforme du téléphone récepteur transforme la succession spatiale des maxima en une succession temporelle.

**Rappel de cours.** L’intensité est une puissance par unité de surface. Le niveau en décibels est calculé par un logarithme du rapport à l’intensité de référence. La longueur d’onde est la distance parcourue par l’onde en une période. Des ondes sinusoïdales de même fréquence peuvent se renforcer ou s’atténuer suivant leur déphasage lorsqu’elles se superposent.

### Q1

> [!INDICATION]
> Former le rapport de l’intensité mesurée à l’intensité de référence et appliquer la relation du cours qui donne un niveau en décibels.

#### Solution

Le niveau d’intensité sonore $L_1$ est défini par

$$
L_1=10\log_{10}\!\left(\frac{I_1}{I_0}\right)
$$

$$
L_1=10\log_{10}\!\left(\frac{2{,}0\times10^{-7}}{1{,}0\times10^{-12}}\right)\,\mathrm{dB}
$$

$$
\boxed{L_1\simeq 53\,\mathrm{dB}}
$$

> [!METHODE]
> Former d’abord le rapport avec les deux intensités en $\mathrm{W\,m^{-2}}$. Les unités s’annulent et le résultat du calcul logarithmique est un niveau en décibels.

### Q2

> [!INDICATION]
> Dessiner deux surfaces centrées sur la même source. Comparer la puissance totale qui traverse chacune en l’absence de pertes.

> [!INDICATION]
> Relier l’intensité locale à la puissance totale et à la surface sur laquelle elle se distribue. Quelle grandeur géométrique varie avec la distance ?

#### Solution

En l’absence de pertes dans le milieu, toute sphère centrée sur la source isotrope $S$ est traversée par la puissance totale $\mathcal P$ émise. En coupe, dessiner deux cercles concentriques de rayons $r_1$ et $r_2$, avec $r_2>r_1$, et des flèches radiales sortantes.

```text
              sphère de rayon r₂
             .-----------------.
           .'    .---------.    '.
          /    .' sphère r₁ '.    \
         |←── | ←──── S ────→ | ──→|
          \    '.           .'    /
           '.    '---------'    .'
             '-----------------'
```

Chaque sphère reçoit la même puissance totale. L’aire de répartition croît comme le carré de son rayon, d’où une intensité locale moindre à plus grande distance.

$$
\boxed{I(r)=\frac{\mathcal P}{4\pi r^2}}
$$

**L’atténuation est géométrique car elle provient de l’augmentation de la surface traversée par l’onde.**

### Q3

> [!INDICATION]
> Écrire le rapport des intensités aux deux distances. Le facteur de proportionnalité s’élimine. Isoler la distance recherchée en utilisant sa positivité.

#### Solution

Le rapport des intensités dans le modèle est

$$
\frac{I(d')}{I(d)}=\left(\frac{d}{d'}\right)^2
$$

En égalant ce rapport à $1/2$ et en prenant la distance positive, on trouve **la réponse c**.

$$
\boxed{d'=\sqrt{2}\,d}
$$

### Q4

> [!INDICATION]
> Confronter les hypothèses de propagation à la description des appareils. Examiner les changements possibles d’orientation ou de direction entre la source et le récepteur.

#### Solution

Le haut-parleur et le microphone sont directifs. Si le changement de position modifie l’angle sous lequel le haut-parleur émet vers le microphone ou l’angle d’incidence sur le microphone, le signal mesuré varie aussi avec ces angles. **Cette directivité explique un écart possible avec le modèle de la source isotrope.** Des réflexions sur la table ou les murs peuvent également modifier l’intensité relevée.

### Q5

> [!INDICATION]
> Relier la célérité, la longueur d’onde et la fréquence. Utiliser les valeurs en unités du système international.

#### Solution

La longueur d’onde vaut

$$
\lambda=\frac{c}{f}
$$

$$
\boxed{\lambda=0{,}17\,\mathrm m}
$$

On a utilisé $c=3{,}4\times10^2\,\mathrm{m\,s^{-1}}$ et $f=2{,}00\times10^3\,\mathrm{Hz}$.

### Q6

> [!INDICATION]
> Sur le schéma de dessus, joindre chacun des deux haut-parleurs au microphone du mobile 3. Examiner comment ces trajets varient pendant le déplacement.

> [!INDICATION]
> Quel effet produit l’addition de deux signaux sinusoïdaux qui arrivent avec des déphasages différents suivant le point d’observation ?

#### Solution

Les deux haut-parleurs $S_1$ et $S_2$ émettent à la même fréquence. Au point $M$, le microphone du mobile 3 reçoit la superposition des deux ondes. Le déphasage à l’arrivée dépend notamment de la différence de trajet $S_2M-S_1M$, qui varie quand $M$ se déplace le long de la règle.

```text
              trajet S₁M           O
 mobile 1  S₁ ● · · ·              │ règle
              ↕        · · ·       │
              b               · · ·● M (mobile 3)
              ↕        · · ·       │
 mobile 2  S₂ ● · · ·              │
              ←──────── D ────────→↓ x
              trajet S₂M
```

**Il s’agit d’interférences sonores.** Pour un déphasage d’émission stable pendant la mesure, le signal est renforcé là où les ondes arrivent en phase et atténué là où elles arrivent en opposition de phase.

> [!METHODE]
> Ce sont les variations instantanées de pression qui se superposent. À chaque instant, on additionne leurs valeurs algébriques. Pour des amplitudes individuelles fixées, l’amplitude résultante est maximale en phase et minimale en opposition de phase. Les effets successifs observés le long de la règle traduisent le changement du déphasage à la réception.

### Q7

> [!INDICATION]
> Compter les divisions entre deux sommets successifs de l’enveloppe et les convertir en durée. Utiliser la vitesse du récepteur pour trouver la distance correspondante.

> [!INDICATION]
> On peut mesurer l’écart entre le premier et le troisième maximum et le ramener à un seul intervalle afin de limiter l’incertitude de lecture.

#### Solution

Sur la figure 3, les maxima successifs de l’amplitude sont espacés d’un peu moins de deux divisions, chaque division valant une seconde. L’intervalle temporel $\Delta t$ entre deux maxima est donc proche de $1{,}9\,\mathrm s$.

$$
i=v\,\Delta t
$$

$$
\boxed{i\simeq0{,}19\,\mathrm m}
$$

Cette lecture correspond à un interfrange d’environ $20\,\mathrm{cm}$.

> [!METHODE]
> Les maxima occupent une petite largeur sur le tracé. Une lecture sur deux intervalles donne près de quatre secondes au total. L’ordre de grandeur de l’interfrange se déduit alors de la distance parcourue en environ deux secondes.

### Q8

> [!INDICATION]
> Suivre l’effet d’une hausse de fréquence sur la longueur d’onde, puis sur le facteur qui fixe l’interfrange. Relier ensuite la distance entre deux maxima au temps nécessaire pour la parcourir.

#### Solution

À célérité constante, $\lambda=c/f$ diminue quand la fréquence augmente. À $D$ et $b$ constants, la relation fournie montre que l’interfrange $i$ est proportionnel à $\lambda$. Il diminue donc. À vitesse de déplacement constante, la période spatiale parcourue est convertie en durée par

$$
\Delta t=\frac{i}{v}
$$

**L’interfrange et la période temporelle de la variation d’amplitude diminuent tous deux.**

> [!PIEGE]
> La période du son émis est $1/f$. La période relevée sur l’enveloppe est le temps que met le récepteur à aller d’un maximum spatial au suivant. Elle dépend donc aussi de sa vitesse.

### Q9

> [!INDICATION]
> Appliquer la formule complète, avec la racine carrée. Comparer le résultat au relevé de la figure en tenant compte de la précision de la lecture.

#### Solution

On applique la relation fournie, avec $b=D=1{,}0\,\mathrm m$ et $\lambda=0{,}17\,\mathrm m$.

$$
i=\frac{\lambda D}{b}\sqrt{1+\frac{b^2}{4D^2}}
$$

$$
i=0{,}17\sqrt{1+\frac14}\,\mathrm m
$$

$$
\boxed{i\simeq0{,}19\,\mathrm m}
$$

La valeur est en accord avec les quelque $20\,\mathrm{cm}$ obtenus par lecture de la figure 3, compte tenu de la précision du graphe et de la vitesse de déplacement donnée.

> [!METHODE]
> Le quotient $b/D$ vaut un dans le montage. Le facteur sous la racine apparaît donc dans l’application numérique. Pour apprécier l’accord, tenir compte de l’épaisseur du trait sur la figure et du caractère approximatif de la vitesse de déplacement.

## Bilan

En asservissement, lire séparément le temps de retour, le dépassement et l’erreur statique. Pour le transfert du NINO, confronter aussi le déplacement au sol au cahier des charges. Le bilan des forces et des moments permet ensuite de justifier la répartition du poids sur les appuis.

Dans le calcul d’autonomie, distinguer la puissance instantanée de l’énergie cumulée. Vérifier l’unité de la durée avant de multiplier et garder les chiffres intermédiaires jusqu’au résultat. Un tableau de charges ou de consommations se contrôle en retrouvant le poids total ou le cumul attendu.

En physique, repérer les conditions initiales avant d’intégrer les équations du mouvement. Pour un refroidissement, travailler avec l’écart à l’ambiante et calculer le temps passé dans la plage demandée. Dans l’expérience acoustique, les graduations temporelles de l’enregistrement deviennent des distances par la vitesse du récepteur.
