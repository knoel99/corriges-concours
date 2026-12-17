# X-ENS PSI — Physique PSI 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve dure quatre heures, sans calculatrice, et comporte 61 questions. Elle suit le trajet d’un signal de résonance magnétique nucléaire (RMN), du champ appliqué jusqu’au spectre utilisé pour reconnaître une molécule.

- **Partie I, Q1 à Q12.** Le théorème d’Ampère fixe le courant nécessaire au champ statique. Le calcul des pertes Joule et un bilan thermique expliquent le passage du cuivre au supraconducteur.
- **Partie II, Q13 à Q29.** Le théorème du moment cinétique établit la précession. Les niveaux de spin et la statistique de Boltzmann expliquent le faible moment résultant à l’équilibre. Les équations de relaxation et la loi de Faraday donnent le signal mesurable.
- **Partie III, Q30 à Q45.** Le circuit RLC se règle à la fréquence de Larmor. Le diagramme de Bode, le calcul du transitoire et les statistiques de mesures répétées montrent comment le signal est transmis et comment le bruit est réduit.
- **Partie IV, Q46 à Q61.** Le blindage, les couplages et les intégrales des massifs permettent de lire un spectre. Le sujet termine par la sensibilité de la RMN, l’IRM et la résonance paramagnétique électronique.

Les Q3, Q13 à Q17, Q30 à Q32 et Q46 à Q52 s’appuient sur des relations directes. Garder du temps pour les chaînes de calcul Q19 à Q29 et Q37 à Q45, dont les résultats se réutilisent. En cas de blocage, une expression fournie par l’énoncé permet souvent de continuer. Les figures sont absentes de l’extraction texte. Les lectures de la sonde, du diagramme de Bode et des spectres ont été vérifiées dans le PDF local, avec la précision permise par les tracés.

## Partie I — Génération du champ magnétique $\vec B_0$

Le champ intérieur d’un solénoïde et le champ de fuite d’une bobine finie répondent à des questions différentes. Le premier se calcule par une circulation d’Ampère exploitant les symétries. Le second dépend de la géométrie du dispositif et des éléments qui guident le champ.

**Rappel de cours.** Pour un système qui n’accumule plus d’énergie, la puissance reçue équilibre la puissance perdue. Dans le modèle convectif, $h$ est un coefficient par unité de surface et par kelvin. Quand un liquide bout à température fixée, la chaleur reçue se déduit de la masse vaporisée et de la chaleur latente.

**I.1 — Descriptif de la RMN**

La résonance permet aux noyaux de spin non nul d'absorber de l'énergie à une fréquence qui dépend du champ et de l'environnement chimique. Le signal est détecté au cours de la relaxation.

**I.2 — Génération du champ magnétique $\vec B_0$**

### Q1

> [!INDICATION]
> Chercher les transformations qui ramènent la distribution de courant sur elle-même. En un point de l’espace, repérer aussi un plan de symétrie des courants.

> [!INDICATION]
> Choisir un rectangle dont deux côtés sont axiaux. Utiliser un contour dans une région sans courant, puis un contour qui traverse le bobinage.

#### Solution

On assimile les spires à une nappe cylindrique de courant. Elle porte $n$ spires par mètre, parcourues par le courant $I$ selon $\vec u_\varphi$. Les rotations autour de l'axe et les translations le long de celui-ci imposent que les composantes du champ en base cylindrique ne dépendent que de $r$. Le plan perpendiculaire à l'axe passant par le point d'observation est un plan de symétrie des courants. Le champ, vecteur axial, est donc perpendiculaire à ce plan.

$$\vec B(r)=B_z(r)\,\vec u_z$$

Sur un rectangle dont les deux grands côtés de longueur $\ell$ sont parallèles à l'axe, le théorème d'Ampère montre que $B_z$ est constant dans chaque région sans courant. Sur un rectangle qui traverse la nappe, dont le côté intérieur est orienté selon $+\vec u_z$, il donne

$$(B_{\rm int}-B_{\rm ext})\ell=\mu_0nI\ell$$

Le champ propre de la bobine est nul à l'infini transversal, donc $B_{\rm ext}=0$.

$$\boxed{\vec B_{\rm int}=\mu_0nI\,\vec u_z}$$

$$\boxed{\vec B_{\rm ext}=\vec 0}$$

La nappe idéale présente une discontinuité tangentielle en $r=R$.

> [!METHODE]
> Dans ce raisonnement, le théorème d’Ampère fixe une différence entre les champs intérieur et extérieur. On fixe le champ extérieur en imposant la condition à l’infini pour le champ propre de la bobine. Un champ uniforme extérieur imposé changerait cette condition.

### Q2

> [!INDICATION]
> Comparer le champ extérieur du modèle infini à celui d’une bobine réelle. À grande distance, quel modèle magnétique décrit une bobine finie ?

#### Solution

Dans le modèle infini, le champ extérieur est nul partout. L'existence d'une ligne où la norme du champ vaut $5\times10^{-4}\,\mathrm T$ s'explique par la longueur finie du solénoïde, qui crée un champ de fuite. Loin de la bobine, il décroît comme l'inverse du cube de la distance dans l'approximation dipolaire. **À géométrie et blindage fixés, une excitation plus forte éloigne la ligne de seuil.** Sa position précise dépend du champ extérieur réel.

> [!PIEGE]
> Une isoligne rassemble des points ayant la même norme de champ. Une ligne de champ est tangente au vecteur champ en chacun de ses points. La limite tracée au sol est une isoligne de la norme du champ.

### Q3

> [!INDICATION]
> Isoler la grandeur qui apparaît dans le champ intérieur et donner son unité avant le calcul numérique.

#### Solution

$$\boxed{nI=\frac{B_0}{\mu_0}}$$

Pour $B_0=12\,\mathrm T$, l'intensité linéique vaut environ **$9{,}5\times10^6\,\mathrm{A\,m^{-1}}$**.

### Q4

> [!INDICATION]
> Partir de la résistance d’un conducteur de section uniforme. Relier la largeur d’une spire jointive au nombre de spires par mètre.

> [!INDICATION]
> Calculer séparément la longueur d’un tour, la longueur totale du fil et sa section dans le plan qui coupe la spire.

#### Solution

Notons $\ell$ la longueur de la bobine, $D$ son diamètre moyen et $a$ l'épaisseur radiale de cuivre.

Les spires jointives ont une largeur axiale $1/n$, donc une section conductrice $a/n$ par spire. La longueur du conducteur vaut environ $n\ell\pi D$, en assimilant chaque tour à un cercle de diamètre $D$. Il vient

$$\boxed{R_{\rm Cu}=\frac{\rho_{\rm Cu}\pi D\ell}{a}\,n^2}$$

Pour $D=\ell=1\,\mathrm m$ et $a=0{,}25\,\mathrm m$, le coefficient de $n^2$ vaut **$2{,}1\times10^{-7}\,\Omega\,\mathrm m^2$**.

> [!METHODE]
> La formule $R=\rho L_{\mathrm{fil}}/S_{\mathrm{fil}}$ contient deux facteurs dépendant du nombre de spires. Le bobinage plus serré allonge le conducteur et réduit la section disponible par tour. Le contrôle des unités permet de retrouver le carré de la densité de spires.

### Q5

> [!INDICATION]
> Faire le bilan d’énergie d’un système constitué de la bobine seule. Identifier la puissance qu’elle reçoit et celle qu’elle cède à l’air.

#### Solution

Soit $S$ la surface exposée à l'air et $T_{\rm ext}$ sa température loin de la bobine. Le régime permanent impose l'égalité entre puissance Joule et puissance thermique évacuée d'après la loi de Newton.

$$R_{\rm Cu}I^2=hS(T-T_{\rm ext})$$

$$\boxed{T=T_{\rm ext}+\frac{\rho_{\rm Cu}\pi D\ell}{ahS}\left(\frac{B_0}{\mu_0}\right)^2}$$

### Q6

> [!INDICATION]
> Éliminer le nombre de spires dans la puissance Joule au moyen des résultats des Q3 et Q4. Choisir une surface d’échange et comparer la température obtenue à la donnée sur le cuivre.

> [!INDICATION]
> Pour discuter la rétroaction thermique, identifier la grandeur électrique qui doit être maintenue quand le champ est imposé.

#### Solution

Au champ imposé à la Q3, la dissipation Joule vaut

$$P_J=\frac{\rho_{\rm Cu}\pi D\ell}{a}\left(\frac{B_0}{\mu_0}\right)^2$$

On trouve $P_J\simeq1{,}9\times10^7\,\mathrm W$. En prenant pour $S$ l'aire de la face cylindrique extérieure, de diamètre $D+a$,

$$T-T_{\rm ext}=\frac{P_J}{h\pi(D+a)\ell}$$

L'élévation de température est d'environ **$5\times10^5\,\mathrm K$**. Le diamètre moyen donnerait $6{,}2\times10^5\,\mathrm K$ et la prise en compte d'autres faces exposées conserve l'ordre de grandeur. Le cuivre fond dès $1085\,^\circ\mathrm C$. La valeur calculée indique que le régime supposé est inaccessible. De plus, la résistance du cuivre augmente avec la température et, au courant fixé par le champ demandé, accroît les pertes Joule.

> [!PIEGE]
> Le sens de la rétroaction dépend du mode d’alimentation. Ici le champ demandé fixe $nI$, et le nombre de spires est fixé pour une bobine donnée. En raisonnant à courant maintenu, on applique $P_J=RI^2$.

### Q7

> [!INDICATION]
> Penser aux deux propriétés, électrique et magnétique, qui distinguent l’état supraconducteur. Situer la découverte au début de la physique des très basses températures.

#### Solution

Sous une température critique et dans les limites de champ et de courant du matériau, un supraconducteur présente une **résistance électrique continue nulle**. Dans l'état de Meissner, le champ magnétique est expulsé du volume du matériau. **Kamerlingh Onnes a découvert la supraconductivité du mercure en 1911.**

### Q8

> [!INDICATION]
> Suivre le trajet de la chaleur de la pièce vers le bobinage. Associer à chaque bain sa température et sa fonction.

#### Solution

**L'hélium liquide maintient la bobine à $4\,\mathrm K$**. La gaine de diazote liquide à $77\,\mathrm K$ intercepte une partie des apports de chaleur provenant de l'extérieur et réduit la charge thermique de l'étage à hélium. Le rayonnement thermique et la conduction par les supports ou les traversées entraînent progressivement la vaporisation des liquides.

> [!METHODE]
> Un écran thermique intermédiaire intercepte des échanges avant l’étage le plus froid. Les deux bains restent à la température de changement d’état tant que liquide et vapeur coexistent à la pression indiquée.

### Q9

> [!INDICATION]
> Convertir chaque volume de liquide perdu en masse, puis en énergie. Rapporter ces énergies à leurs durées respectives en secondes.

#### Solution

Pour un volume $V$ évaporé en une durée $\Delta t$, avec la masse volumique du liquide $\rho$ et l'enthalpie massique de vaporisation $L_{\rm vap}$, le bilan donne

$$P=\frac{\rho V L_{\rm vap}}{\Delta t}$$

Pour le diazote, $40\,\mathrm L$ par semaine correspondent à **$10{,}6\,\mathrm W$**. Pour l'hélium, $50\,\mathrm L$ en quatre semaines correspondent à **$5{,}4\times10^{-2}\,\mathrm W$**.

La seconde puissance caractérise la charge thermique à $4\,\mathrm K$ au voisinage du bobinage. Les deux étages reçoivent ensemble environ **$11\,\mathrm W$**.

> [!PIEGE]
> Chaque débit de vaporisation renseigne sur la chaleur absorbée à la température de cet étage. L’hélium est le seul bain qui permet d’estimer la charge à $4\ \mathrm K$. Une puissance thermique dans le bain ne donne pas directement la puissance électrique d’une installation frigorifique.

### Q10

> [!INDICATION]
> Comparer la puissance qu’il est nécessaire d’évacuer pour chaque dispositif à champ donné. Distinguer les pertes dans le fil et les apports extérieurs.

#### Solution

Un bobinage supraconducteur permet d'entretenir un courant intense, donc un champ fort, **sans dissipation Joule dans l'enroulement en régime permanent**. Il faut maintenir le refroidissement et compenser les apports thermiques du cryostat, très inférieurs aux pertes Joule estimées pour le cuivre au même champ.

> [!METHODE]
> Comparer les deux dispositifs à même champ permet d’évaluer l’intérêt du changement de matériau. Dans le modèle à cuivre, la comparaison doit se faire avec les puissances calculées avant de supposer que les températures prédites sont matériellement accessibles.

### Q11

> [!INDICATION]
> Chercher une source permanente de champ magnétique qui ne requiert pas le passage d’un courant dans un fil.

#### Solution

On peut produire le champ statique avec **des aimants permanents**, par exemple en disposant les pièces magnétiques autour d'un entrefer où l'on place l'échantillon. Il n'y a alors aucun courant d'excitation à entretenir.

### Q12

> [!INDICATION]
> Prendre pour repère la rémanence des matériaux à aimantation permanente. Penser à l’effet de la géométrie sur le champ dans l’entrefer.

#### Solution

Avec des matériaux à forte rémanence, tels que les aimants au néodyme-fer-bore, l'ordre de grandeur réalisable dans un entrefer adapté est **le tesla**. Le champ et son homogénéité dépendent de la géométrie.

> [!METHODE]
> La rémanence donne une échelle de champ pour le matériau. Dans la zone utile, le champ et son homogénéité dépendent aussi de la distribution des aimants et de l’entrefer.

## Partie II — Effet du champ magnétique : approche classique et quantique

Suivre séparément le moment d’un proton et la somme des moments de l’échantillon. Le premier modèle explique la fréquence de précession. Le second introduit les populations, le basculement produit par l’impulsion et le retour vers l’équilibre.

**Rappel de cours.** Le moment des actions mécaniques fait varier le moment cinétique selon le théorème du moment cinétique. Une différence d’énergie entre deux états se compare à $k_BT$ pour les populations et à $h\nu$ pour une transition radiative. Après l’impulsion, la composante parallèle tend vers sa valeur d’équilibre avec un temps caractéristique $T_1$. La composante transverse tourne et son enveloppe décroît avec le temps caractéristique $T_2$. La sonde détecte la variation de flux par induction.

**II.1 — Étude classique de la précession de Larmor (effet gyroscopique microscopique)**

### Q13

> [!INDICATION]
> À norme de moment fixée, examiner l’énergie potentielle en fonction de l’angle avec le champ.

#### Solution

En notant $\theta$ l'angle entre $\vec M$ et $\vec B_0$, l'énergie potentielle est

$$E_p=-\|\vec M\|B_0\cos\theta$$

Elle est minimale pour $\theta=0$. **À l'équilibre stable, le moment est parallèle au champ et de même sens**, selon $+\vec u_z$.

### Q14

> [!INDICATION]
> Écrire le théorème du moment cinétique pour le spin et déduire l’équation du moment magnétique.

> [!INDICATION]
> Former deux produits scalaires de cette équation, avec le moment lui-même et avec la direction axiale. Interpréter ensuite les deux invariants géométriquement.

#### Solution

Le théorème du moment cinétique appliqué à $\vec\sigma$, avec $\vec M=\gamma\vec\sigma$, donne

$$\frac{\mathrm d\vec M}{\mathrm dt}=\gamma\,\vec M\times\vec B_0$$

**a.** Comme la dérivée de $\vec M$ est orthogonale à $\vec M$, la dérivée de $\|\vec M\|^2$ est nulle. **La norme est constante.**

**b.** Le produit vectoriel est aussi orthogonal à $\vec B_0$. **La composante $M_z$ est constante.**

**c.** Le quotient $\cos\theta=M_z/\|\vec M\|$ est constant. Comme $\theta\in[0,\pi]$, **l'angle $\theta$ est constant**.

**d.** L'extrémité de $\vec M$ reste à l'intersection d'une sphère de rayon $\|\vec M\|$ et du plan de cote $M_z$. La vitesse de cette extrémité est tangentielle et de norme constante, non nulle pour $0<\theta<\pi$. Elle décrit alors un cercle centré sur l'axe $(Oz)$, de rayon

$$\boxed{r_M=\|\vec M\|\sin\theta}$$

Le cercle se réduit à un point pour un moment colinéaire au champ.

> [!METHODE]
> Lorsque la dérivée d’un vecteur est orthogonale au vecteur, elle peut modifier sa direction en laissant sa norme fixe. Une deuxième orthogonalité avec une direction fixe ajoute un invariant de projection. Les deux contraintes se lisent alors sur la trajectoire de l’extrémité du vecteur.

### Q15

> [!INDICATION]
> Comparer l’équation d’évolution à la forme donnée pour une rotation. Respecter l’ordre des termes du produit vectoriel.

#### Solution

L'équation de Q14 s'écrit

$$\frac{\mathrm d\vec M}{\mathrm dt}=(-\gamma\vec B_0)\times\vec M$$

La vitesse de rotation autour de l'axe du champ est donc décrite par

$$\boxed{\vec\omega_0=-\gamma\vec B_0}$$

> [!PIEGE]
> Le vecteur rotation est orienté. Sa norme, la pulsation scalaire, est positive. Le signe de la projection du vecteur sur l’axe ne devient donc pas un signe négatif pour la fréquence de Larmor.

### Q16

> [!INDICATION]
> Dans le gradient de l’énergie d’interaction, faire varier la position à orientation du dipôle donnée.

#### Solution

Le champ permanent est uniforme. À orientation du dipôle fixée, le scalaire $\vec M\cdot\vec B_0$ est indépendant de la position.

$$\boxed{\vec F_m=\vec 0}$$

> [!METHODE]
> Le couple caractérise la variation de l’énergie avec l’orientation. La force traduit sa variation avec la position. Dans un champ uniforme, un moment qui n’est pas aligné peut subir un couple pendant que la résultante des forces reste nulle.

### Q17

> [!INDICATION]
> Utiliser la norme du vecteur de précession. Passer des radians par seconde aux tours par seconde.

#### Solution

$$\boxed{f_0=\frac{\gamma B_0}{2\pi}}$$

Avec $B_0=11{,}75\,\mathrm T$, on obtient **$f_0\simeq5{,}00\times10^8\,\mathrm{Hz}$**, soit environ 500 MHz.

### Q18

> [!INDICATION]
> Chercher un instrument qui exploite un axe de rotation pour mesurer une orientation. Pour le phénomène naturel, penser à un astre en rotation soumis à un couple.

#### Solution

Le gyroscope d'une **centrale inertielle** exploite l'effet gyroscopique pour mesurer les changements d'orientation. La **précession de l'axe de rotation de la Terre** sous les couples gravitationnels de la Lune et du Soleil est un exemple naturel macroscopique.

**II.2 — Approche quantique et statistique du phénomène d’aimantation paramagnétique associée aux noyaux**

### Q19

> [!INDICATION]
> Insérer les deux projections permises dans l’énergie du dipôle. Pour le tracé, repérer l’ordonnée à l’origine et la pente de chaque niveau.

> [!INDICATION]
> Appliquer ensuite la relation entre l’énergie du photon et sa fréquence. Comparer avec la fréquence de la Q17.

#### Solution

**a.** En introduisant les valeurs possibles de $\sigma_z$ dans $E_p=-\gamma\sigma_z B_0$, on obtient

$$E_\pm=\mp\frac{\gamma\hbar B_0}{2}$$

$$\boxed{\Delta E=\gamma\hbar B_0}$$

**b.** Le diagramme des niveaux a pour abscisse $B_0$ et ordonnée $E$. Les deux demi-droites partent de l'origine.

Le niveau $E_+$ descend avec la pente $-\gamma\hbar/2$. Le niveau $E_-$ monte avec la pente $+\gamma\hbar/2$.

    E
    ↑       / E₋
    |     /
    |   /
    O─────────→ B₀
    |   \
    |     \
    |       \ E₊

**c.** L'énergie du photon vérifie $hf=\Delta E$. Par conséquent,

$$\boxed{f=\frac{\gamma B_0}{2\pi}}$$

La transition radiative a pour fréquence celle de la précession classique.

> [!METHODE]
> Les indices $+$ et $-$ désignent le signe de la projection du spin. Comparer explicitement les énergies avant d’identifier l’état stable ou de former la différence mise en relation avec la fréquence.

### Q20

> [!INDICATION]
> Diviser les deux poids de Boltzmann, puis employer la conservation de l’effectif total pour déterminer les deux populations.

> [!INDICATION]
> Dans les cas limites, comparer l’énergie thermique à l’écart entre niveaux et repérer lequel a l’énergie la plus faible.

#### Solution

**a.** La loi de Maxwell-Boltzmann donne

$$\boxed{\frac{N^+}{N^-}=\exp\!\left(\frac{\gamma\hbar B_0}{k_BT}\right)}$$

**b.** La somme des populations vaut $N$. Avec $x'=\gamma\hbar B_0/(k_BT)$, il vient

$$\boxed{N^+=\frac{N}{1+e^{-x'}}}$$

$$\boxed{N^-=\frac{N}{1+e^{x'}}}$$

**c.** **Quand $x'\to0$**, à champ faible ou température élevée, les deux niveaux se peuplent à parts égales. **Quand $x'\to+\infty$**, à champ fort ou très basse température, l'état $+$ de plus basse énergie contient pratiquement les $N$ protons.

> [!METHODE]
> Le quotient fait disparaître le facteur de normalisation des poids. La somme des populations réintroduit ensuite l’information sur l’effectif total.

### Q21

> [!INDICATION]
> Considérer une rotation autour du champ et rechercher les composantes du moment moyen qui peuvent rester invariantes. Examiner ensuite le couple sur ce moment.

#### Solution

À l'équilibre, la distribution des moments possède la symétrie de rotation autour de $\vec B_0$. Les composantes transversales moyennes se compensent et l'état qui contribue selon $+\vec u_z$ est plus peuplé. **Le moment total d'équilibre est orienté selon $+\vec u_z$**. Son produit vectoriel avec le champ est nul, de sorte que la précession autour de l'axe ne le modifie pas.

> [!PIEGE]
> La précession d’un dipôle incliné et l’évolution du moment total d’équilibre sont deux descriptions d’objets différents. L’équilibre ne sélectionne aucun azimut, tandis que l’impulsion étudiée ensuite crée une composante transversale cohérente.

### Q22

> [!INDICATION]
> Additionner les contributions axiales en tenant compte de leurs signes. Avec les populations de la Q20, faire apparaître les exponentielles opposées dans la définition de la tangente hyperbolique.

#### Solution

Chaque proton de l'état $+$ apporte une projection $+\gamma\hbar/2$ et chaque proton de l'état $-$ une projection opposée. On a donc

$$\vec M_0=(N^+-N^-)\frac{\gamma\hbar}{2}\,\vec u_z$$

Les expressions de Q20 donnent

$$N^+-N^-=N\,\frac{e^{x'/2}-e^{-x'/2}}{e^{x'/2}+e^{-x'/2}}$$

$$\boxed{\vec M_0=N\frac{\gamma\hbar}{2}\tanh\!\left(\frac{x'}{2}\right)\vec u_z}$$

### Q23

> [!INDICATION]
> Comparer l’écart Zeeman à l’énergie d’agitation thermique. Dans le régime trouvé, développer les deux exponentielles de la définition de la tangente hyperbolique.

> [!INDICATION]
> Appliquer le développement au véritable argument de la tangente hyperbolique dans la Q22.

#### Solution

**a.** À $300\,\mathrm K$ et $11{,}75\,\mathrm T$, le rapport de l'écart des niveaux à l'énergie thermique s'écrit

$$x'=\frac{\gamma\hbar B_0}{k_BT}$$

On trouve **$x'\simeq8{,}0\times10^{-6}$**.

**b.** Les populations sont très proches. Au voisinage de $u=0$, les développements utiles sont

$$e^{u}=1+u+O(u^2)$$

$$e^{-u}=1-u+O(u^2)$$

Dans la définition de $\tanh u$, le numérateur vaut donc $2u+O(u^2)$ et le dénominateur $2+O(u^2)$. Ainsi $\tanh u\sim u$ et l’on obtient

$$\vec M_0\simeq N\frac{\gamma\hbar x'}{4}\,\vec u_z$$

$$\boxed{\vec M_0\simeq\frac{N\gamma^2\hbar^2 B_0}{4k_BT}\,\vec u_z}$$

> [!METHODE]
> Pour développer une fonction de l’écart énergétique, repérer son argument exact. Le choix de l’échelle $k_BT$ donne un nombre sans dimension. Le facteur deux issu de l’argument de la tangente hyperbolique se combine à celui du moment d’un spin.

### Q24

> [!INDICATION]
> Reprendre l’expression simplifiée en faisant varier un paramètre à la fois. Pour le rôle du rapport gyromagnétique, distinguer moment individuel et déséquilibre de population.

#### Solution

**a.** **$\|\vec M_0\|$ est proportionnelle à $B_0$** dans ce régime. L'écart d'énergie augmente avec le champ, ce qui accroît l'excès de population dans l'état de plus basse énergie.

**b.** **$\|\vec M_0\|$ varie comme $1/T$**. À champ donné, l'agitation thermique favorise une répartition plus égale entre les deux états.

**c.** **$\|\vec M_0\|$ varie comme $\gamma^2$**. Le rapport gyromagnétique fixe à la fois la valeur du moment individuel et l'écart d'énergie responsable de la différence de population.

> [!METHODE]
> La loi linéaire en champ est une conséquence de l’approximation de faible polarisation. Si l’écart d’énergie devient grand devant l’énergie thermique, la tangente hyperbolique de Q22 approche sa borne de saturation.

**II.3 — Étude de la relaxation**

### Q25

> [!INDICATION]
> Projeter chacun des trois termes de l’équation vectorielle sur l’axe du champ. Étudier l’évolution de l’écart à la valeur finale.

#### Solution

**a.** La précession et la relaxation transversale ont une projection nulle sur $\vec u_z$. L'équation projetée s'écrit

$$\frac{\mathrm d M_z}{\mathrm dt}=\frac{M_0-M_z}{T_1}$$

**b.** L'écart $M_z-M_0$ décroît exponentiellement avec le temps caractéristique $T_1$. Avec $M_z(0)=0$, on obtient

$$\boxed{M_z(t)=M_0(1-e^{-t/T_1})}$$

> [!METHODE]
> Pour un retour à une valeur constante, prendre l’écart à cette valeur comme inconnue transforme l’équation affine en équation homogène. Vérifier séparément la condition initiale et le régime de temps long.

### Q26

> [!INDICATION]
> Projeter sur le plan transverse et dériver le produit donné à la question b. Regrouper les termes associés à la relaxation.

> [!INDICATION]
> Pour vérifier la solution, calculer séparément la dérivée de chaque composante et contrôler le signe du mouvement dès l’instant initial.

#### Solution

**a.** La projection sur le plan transverse donne

$$\frac{\mathrm d\vec M_\perp}{\mathrm dt}=\vec\omega_0\times\vec M_\perp-\frac{\vec M_\perp}{T_2}$$

**b.** En dérivant le produit $\vec M_1=e^{t/T_2}\vec M_\perp$, le terme issu du facteur exponentiel compense la relaxation transversale.

$$\frac{\mathrm d\vec M_1}{\mathrm dt}=\vec\omega_0\times\vec M_1$$

**c.** Avec $\vec\omega_0=-\omega_0\vec u_z$, les projections donnent

$$\frac{\mathrm d M_{1x}}{\mathrm dt}=\omega_0 M_{1y}$$

$$\frac{\mathrm d M_{1y}}{\mathrm dt}=-\omega_0 M_{1x}$$

**d.** Les fonctions $M_{1x}=-M_0\sin(\omega_0t)$ et $M_{1y}=-M_0\cos(\omega_0t)$ vérifient le système par dérivation. À $t=0$, elles donnent bien $\vec M_1(0)=-M_0\vec u_y$. Par retour à $\vec M_\perp$,

$$\boxed{\vec M_\perp(t)=-M_0e^{-t/T_2}\bigl[\sin(\omega_0t)\vec u_x+\cos(\omega_0t)\vec u_y\bigr]}$$

> [!PIEGE]
> L’exponentielle ôte l’amortissement de la norme transversale. La convention sur le produit vectoriel fixe le sens dans lequel tourne le vecteur restant. Le signe de la première dérivée de la composante selon $x$ fournit un contrôle local.

**II.4 — Étude de la force électromotrice**

### Q27

> [!INDICATION]
> Comparer le temps mis par la perturbation électromagnétique à traverser la sonde à une période de précession. Quantifier, si besoin, le retard de phase maximal correspondant à la borne du sujet.

#### Solution

Pour la dimension caractéristique $d$ du circuit, on compare le temps de propagation $d/c$ à la période $1/f_0$, soit $d$ à la longueur d'onde

$$\lambda=\frac{c}{f_0}$$

La longueur d'onde est d'environ $0{,}60\,\mathrm m$ et la période de $2\,\mathrm{ns}$. La borne $d<0{,}10\,\mathrm m$ donne un retard inférieur à $0{,}33\,\mathrm{ns}$, soit $d/\lambda<1/6$. **L'approximation est acceptable pour une sonde de quelques centimètres.** Pour une dimension proche du décimètre, le déphasage de propagation peut approcher un radian et la séparation des échelles devient insuffisante pour une approximation précise.

> [!METHODE]
> Un critère en longueur d’onde se traduit en phase par $\Delta\varphi=2\pi d/\lambda$. Cette seconde présentation permet de juger la précision d’un traitement par circuit localisé lorsque la comparaison des longueurs est marginale.

### Q28

> [!INDICATION]
> Identifier la composante de moment qui traverse la bobine via son flux. Appliquer la loi de Faraday puis dériver le produit formé par l’enveloppe et l’oscillation.

#### Solution

**a.** La précession fait varier la projection $M_x$ du moment total. Le flux du champ des protons à travers la bobine varie donc, ce qui induit une force électromotrice.

**b.** La loi de Faraday donne

$$e(t)=-k\,\frac{\mathrm dM_x}{\mathrm dt}$$

La dérivation de l'oscillation amortie conduit à

$$\boxed{e(t)=kM_0e^{-t/T_2}\left[\omega_0\cos(\omega_0t)-\frac{\sin(\omega_0t)}{T_2}\right]}$$

> [!PIEGE]
> Dans la dérivée d’un produit, la variation de l’enveloppe donne un terme supplémentaire. Il faut d’abord obtenir l’expression exacte avant d’utiliser les ordres de grandeur de l’enveloppe et de la porteuse.

### Q29

> [!INDICATION]
> Comparer les amplitudes du sinus et du cosinus obtenus à la Q28. Pour la dépendance au champ, tenir compte du facteur issu de la dérivation en plus du moment à l’équilibre.

#### Solution

**a.** Le terme en sinus a une amplitude relative $1/(\omega_0T_2)$. Ici $\omega_0$ est de l'ordre de $3\times10^9\,\mathrm{rad\,s^{-1}}$ pour $T_2$ de l'ordre de la seconde. On peut donc écrire

$$\boxed{e(t)\simeq kM_0\omega_0e^{-t/T_2}\cos(\omega_0t)}$$

**b.** En remplaçant $M_0$ par son expression de Q23 et $\omega_0$ par $\gamma B_0$, on obtient pour l'amplitude initiale

$$\boxed{e_0=\frac{kN\gamma^3\hbar^2B_0^2}{4k_BT}}$$

Pour le proton, elle croît comme $B_0^2$ et comme $\gamma^3$. Pour un rapport gyromagnétique signé, l'échelle de l'amplitude est en $|\gamma|^3$.

**c.** **Un champ accru renforce le signal induit** à géométrie, température et nombre de spins fixés. Il augmente également la fréquence de Larmor. À écart de déplacement chimique donné, l'écart en hertz croît avec cette fréquence, ce qui aide à séparer les raies.

> [!METHODE]
> Les deux contributions sont déphasées d’un quart de période. On compare leurs amplitudes, ce qui reste pertinent aux dates où l’un des termes instantanés s’annule. La dépendance du signal en champ tient à la polarisation et à la vitesse de variation du flux.

## Partie III — Étude de l’acquisition du signal RMN

L’étude se fait d’abord à fréquence d’excitation imposée, puis dans le domaine temporel à la mise en route. En régime établi, les impédances complexes donnent le module et la phase de la fonction de transfert. Pour le transitoire, on revient à la loi des mailles et aux grandeurs continues du circuit.

**Rappel de cours.** En tension, le gain logarithmique est $20\log_{10}|H|$. La bande passante est l’écart entre les deux coupures et le facteur de qualité augmente quand la bande se resserre autour de la résonance. Pour une somme de bruits indépendants, les variances s’additionnent. Le signal déterministe et le bruit suivent donc des lois d’échelle différentes quand les acquisitions se répètent.

**III.1 — Circuit de détection**

### Q30

> [!INDICATION]
> Remplacer le condensateur et la bobine par leurs comportements limites, en suivant le courant qui traverse la résistance de sortie.

#### Solution

La sortie est prise aux bornes de $R$. À basse fréquence, le condensateur se comporte comme un interrupteur ouvert. À haute fréquence, l’impédance de la bobine devient très grande. Dans les deux cas, le courant et donc la tension de sortie tendent vers zéro. Aux fréquences intermédiaires, les réactances peuvent se compenser. **Le circuit est un filtre passe-bande.**

### Q31

> [!INDICATION]
> Former l’impédance de la maille entière. Écrire ensuite la tension de sortie comme le produit du courant par l’impédance de la seule résistance de détection.

#### Solution

En régime sinusoïdal, les impédances des dipôles en série s’additionnent. La tension complexe de sortie est $U_S=RI$.

$$\boxed{H(j\omega)=\frac{R}{R_{\mathrm{tot}}+j\left(L\omega-\frac{1}{C\omega}\right)}}$$

> [!METHODE]
> Les impédances en série se somment car elles voient le même courant. Le résultat d’un diviseur de tension dépend de l’élément sur lequel la sortie est mesurée.

### Q32

> [!INDICATION]
> Factoriser la même échelle d’impédance dans les deux termes réactifs. Vérifier que le dénominateur normalisé a une partie réelle égale à l’unité.

#### Solution

En posant $s=\omega\sqrt{LC}$, on obtient la relation suivante.

$$L\omega-\frac{1}{C\omega}=\sqrt{\frac{L}{C}}\left(s-\frac1s\right)$$

La division du numérateur et du dénominateur par $R_{\mathrm{tot}}$ donne la forme demandée avec $a=R/R_{\mathrm{tot}}$.

$$\boxed{b=\frac{\sqrt{L/C}}{R_{\mathrm{tot}}}}$$

### Q33

> [!INDICATION]
> Pour maximiser le module, rendre minimale la valeur absolue de la réactance totale. Pour la coupure, élever au carré le rapport d’amplitudes imposé.

> [!INDICATION]
> Déterminer les deux valeurs positives de la fréquence réduite qui donnent les réactances opposées, puis soustraire ces racines avant de rétablir les unités.

#### Solution

**a.** Le module $|H|$ mesure le rapport des amplitudes de sortie et d’entrée.

$$|H(j\omega)|=\frac{a}{\sqrt{1+b^2(s-1/s)^2}}$$

Le maximum est atteint lorsque le carré dans le dénominateur s’annule, donc pour $s=1$.

$$\boxed{H_{\max}=a}$$

$$\boxed{\omega_{\mathrm r}=\frac1{\sqrt{LC}}}$$

**b.** Aux coupures, la relation porte sur le module.

$$\left|s-\frac1s\right|=\frac1b$$

Pour $s>0$, les deux équations du second degré donnent les racines suivantes, avec $s_-<1<s_+$.

$$s_\pm=\frac{\sqrt{4+b^{-2}}\pm b^{-1}}{2}$$

Leur différence est $1/b$. En rétablissant la pulsation, on en déduit la largeur de bande.

$$\Delta\omega=\frac1{b\sqrt{LC}}$$

$$\boxed{\Delta\omega=\frac{R_{\mathrm{tot}}}{L}}$$

**c.** La définition du facteur de qualité donne $Q=b$.

$$\boxed{Q=\frac1{R_{\mathrm{tot}}}\sqrt{\frac LC}}$$

> [!METHODE]
> Une mesure à mi-puissance correspond à une amplitude divisée par $\sqrt 2$ pour une résistance donnée. Le problème définit la bande passante par ce critère. Élever l’amplitude au carré pour vérifier le rapport de puissances.

### Q34

> [!INDICATION]
> Retrouver les comportements asymptotiques de la fonction complexe afin de lire à la fois la pente du gain et la phase. Pour l’atténuation à la coupure, prendre le maximum comme référence.

#### Solution

**a.** À basse fréquence, $H$ est équivalent à $jRC\omega$. Le gain augmente de $20\ \mathrm{dB}$ par décade et la phase tend vers $+90^\circ$.

À haute fréquence, $H$ est équivalent à $R/(jL\omega)$. Le gain décroît de $20\ \mathrm{dB}$ par décade et la phase tend vers $-90^\circ$.

À la résonance, le gain est maximal et la phase est nulle.

$$G_{\max}=20\log_{10} a$$

Le PDF de la figure 4 montre un pic étroit vers $500\ \mathrm{MHz}$, d’environ $-6\ \mathrm{dB}$, cohérent avec $a\simeq 0{,}5$.

**b.** La comparaison avec le maximum se fait à partir du rapport des amplitudes.

$$\boxed{G_{\mathrm c}-G_{\max}=20\log_{10}\left(\frac1{\sqrt2}\right)}$$

L’atténuation supplémentaire est d’environ **$3{,}0\ \mathrm{dB}$**, ce qui place les coupures vers $-9\ \mathrm{dB}$ sur ce diagramme.

> [!PIEGE]
> Le zéro de phase au pic renseigne sur la compensation des réactances. Le zéro de la graduation en décibels correspond, lui, à un rapport d’amplitudes unitaire. Dans ce montage, la résistance de la bobine intervient dans la hauteur du pic.

### Q35

> [!INDICATION]
> Superposer mentalement la bande occupée par le signal et le diagramme du filtre. Choisir la position de la bande qui préserve le mieux l’amplitude utile.

#### Solution

L’accord place la résonance électrique à la pulsation de Larmor $\omega_0$. Le signal utile, centré sur cette pulsation, bénéficie du gain maximal et d’un déphasage nul au centre. **Les composantes suffisamment éloignées sont atténuées.**

### Q36

> [!INDICATION]
> Repartir de l’expression approchée d’une capacité plane. Chercher quel paramètre géométrique est réglable au moyen de lames mobiles.

#### Solution

Pour deux électrodes planes séparées par une distance $d$, de surface en regard $S$ et de permittivité interposée $\varepsilon$, la capacité s’estime par la relation suivante.

$$C\simeq\frac{\varepsilon S}{d}$$

**On peut faire varier la surface de recouvrement** par rotation d’un jeu de lames mobiles, ou modifier leur écartement.

### Q37

> [!INDICATION]
> Combiner la définition du facteur de qualité et l’accord. Vérifier que les estimations correspondent bien à une fréquence de plusieurs centaines de mégahertz.

#### Solution

**a.** L’accord impose $\omega_0=1/\sqrt{LC}$, et la question 33 donne $Q=L\omega_0/R_{\mathrm{tot}}$. Aux valeurs nominales proposées, $\omega_0\simeq 3{,}1\times10^9\ \mathrm{rad\,s^{-1}}$.

$$L=\frac{QR_{\mathrm{tot}}}{\omega_0}$$

$$\boxed{L\simeq 3{,}2\times10^{-8}\ \mathrm H}$$

$$C=\frac1{QR_{\mathrm{tot}}\omega_0}$$

$$\boxed{C\simeq 3{,}2\times10^{-12}\ \mathrm F}$$

**b.** Ces valeurs, une trentaine de nanohenrys et quelques picofarads, sont cohérentes avec un accord à très haute fréquence. **Les inductances des connexions et les capacités parasites peuvent devenir comparables** aux valeurs recherchées.

> [!METHODE]
> Comparer chaque composant à l’ordre de grandeur de ses parasites aide à décider jusqu’à quelle fréquence l’approximation du dipôle idéal reste pertinente. La fréquence élevée justifie de discuter les connexions aussi bien que la bobine et le condensateur.

### Q38

> [!INDICATION]
> Écrire la pulsation comme la somme de la pulsation centrale et d’un écart. Développer le terme inverse en fonction de l’écart relatif, puis l’évaluer aux deux extrémités.

#### Solution

À l’accord, $s=\omega/\omega_0$. Aux deux bords de la bande, en posant $\epsilon=s-1$,

$$\epsilon_\pm=\pm\frac3{\omega_0T_2}$$

$$\epsilon_\pm\simeq\pm9{,}5\times10^{-10}$$

Le terme réduit s’écrit exactement

$$s-\frac1s=\frac{\omega}{\omega_0}-\frac{\omega_0}{\omega}$$

Le développement de $1/(1+\epsilon)$ à l’ordre un donne

$$s-\frac1s=2\epsilon+O(\epsilon^2)$$

$$\boxed{\left(s-\frac1s\right)_\pm\simeq\pm1{,}9\times10^{-9}}$$

> [!PIEGE]
> Le texte extrait écrase les fractions. Dans le PDF, le second terme est l’inverse du premier, $\omega_0/\omega$. Quand on développe de part et d’autre de l’accord, chaque terme apporte une variation de premier ordre.

### Q39

> [!INDICATION]
> Comparer le terme imaginaire du dénominateur à sa partie réelle pour la plus grande valeur trouvée à la Q38. En déduire l’effet du filtre sur chaque composante de Fourier.

#### Solution

**a.** La fonction $s-1/s$ est croissante pour $s>0$. La question 38 borne donc sur toute la bande utile le terme réactif réduit du dénominateur.

$$Q\left|s-\frac1s\right|\lesssim 2\times10^{-7}$$

$$\boxed{H(j\omega)\simeq a}$$

**b.** Chaque composante spectrale utile est multipliée par le même facteur réel $a$. Les composantes de pulsation négative suivent la relation conjuguée, puisque le circuit est réel. Dans l’approximation de bande retenue et une fois le transitoire du filtre passé,

$$\boxed{u_S(t)\simeq a\,e(t)}$$

> [!METHODE]
> Une réponse $H$ presque constante en module et en phase sur toute la bande utile reproduit la forme d’onde à un facteur réel près dans ce cas. Un gain maximal en un seul point ne suffirait pas à établir cette propriété.

### Q40

> [!INDICATION]
> Écrire la loi des mailles en faisant figurer la charge du condensateur. Dériver seulement après avoir choisi le sens de la charge et du courant.

#### Solution

**a.** On note $q$ la charge de l’armature dans laquelle entre le courant orienté. La relation courant-charge et la loi des mailles donnent

$$i=\dot q$$

$$e=L\dot i+R_{\mathrm{tot}}i+\frac qC$$

**b.** On dérive l’équation de maille pour $t>0$ et on emploie $R_{\mathrm{tot}}/L=\omega_0/Q$ et $1/(LC)=\omega_0^2$.

$$\boxed{\ddot i+\frac{\omega_0}{Q}\dot i+\omega_0^2i=\frac{\dot e}{L}}$$

### Q41

> [!INDICATION]
> Écrire le polynôme caractéristique et étudier son discriminant. Utiliser la grande valeur du facteur de qualité pour approcher la partie imaginaire des racines.

#### Solution

L’équation caractéristique du régime libre est du second degré. Pour $Q>1/2$, ses racines sont complexes conjuguées.

$$p_\pm=-\frac{\omega_0}{2Q}\pm j\omega_0\sqrt{1-\frac1{4Q^2}}$$

À $Q=100$, la pulsation de l’oscillation libre diffère de $\omega_0$ en valeur relative d’environ $1/(8Q^2)$, soit $1{,}25\times 10^{-5}$. Sur la durée utile du transitoire, on peut remplacer cette pulsation par $\omega_0$.

$$\boxed{i_h(t)\simeq e^{-\omega_0t/(2Q)}\left[A\cos(\omega_0t)+B\sin(\omega_0t)\right]}$$

### Q42

> [!INDICATION]
> Établir les conditions initiales juste avant la mise en route. Repérer les grandeurs d’état continues avec une excitation qui subit un saut fini.

> [!INDICATION]
> Pour la dérivée à droite, évaluer la loi des mailles avant dérivation à l’instant de mise en route.

#### Solution

Avant la mise en service, $e$ et $q$ sont nuls, donc $i$ est nul. La source présente un saut fini et la loi des mailles comporte une inductance finie. Par continuité de la charge et du courant,

$$q(0^+)=0$$

$$\boxed{i(0^+)=0}$$

La loi des mailles prise juste après la mise en service donne

$$\boxed{\dot i(0^+)=\frac{kM_0\omega_0}{L}}$$

À gauche de zéro, $\dot i$ vaut zéro. Les deux dérivées unilatérales diffèrent.

> [!PIEGE]
> L’inductance interdit un saut du courant pour une tension bornée. Elle autorise un saut de sa dérivée. La maille écrite avant de dériver s’emploie des deux côtés de la commutation.

### Q43

> [!INDICATION]
> Former le quotient des enveloppes exponentielles, puis prendre le logarithme. Comparer le seuil temporel obtenu à la durée typique d’un enregistrement.

#### Solution

**a.** Le rapport des deux exponentielles est

$$\frac{e^{-\omega_0t/(2Q)}}{e^{-t/T_2}}=e^{-(\omega_0/(2Q)-1/T_2)t}$$

Le coefficient $\omega_0/(2Q)-1/T_2$ est positif. Le rapport devient inférieur à $10^{-2}$ lorsque

$$\boxed{t>\frac{\ln(100)}{\omega_0/(2Q)-1/T_2}}$$

Le seuil vaut environ $2{,}9\times10^{-7}\ \mathrm s$.

**b.** Ce seuil est négligeable devant la durée d’un enregistrement, généralement supérieure à $T_2$, de l’ordre de la seconde. L’expression se réduit sur pratiquement tout l’enregistrement à

$$\boxed{u_S(t)\simeq a k M_0\omega_0\cos(\omega_0 t)e^{-t/T_2}}$$

> [!METHODE]
> Un processus d’établissement se juge en comparant son enveloppe à celle du régime observé. Comparer leurs constantes de temps, puis chiffrer le seuil de tolérance. Le résultat vaut pour les temps d’observation où le terme transitoire est négligeable.

**III.2 — Statistique d’acquisition du signal**

### Q44

> [!INDICATION]
> Comparer l’étendue de la fenêtre spectrale à la bande passante de la sonde. Utiliser ensuite la superposition des réponses de la maille linéaire.

#### Solution

Pour une fenêtre de demi-largeur $1\ \mathrm{kHz}$ vers $500\ \mathrm{MHz}$, l’écart relatif des fréquences utiles au centre est au plus de l’ordre de $2\times10^{-6}$. Ainsi, $Q|s-1/s|$ reste de l’ordre de $4\times10^{-4}$ au plus.

La largeur de bande du filtre vaut $f_0/Q$, soit environ $5\ \mathrm{MHz}$.

Tous les groupes subissent donc le même facteur de transfert $a$ avec une excellente approximation. Par linéarité du circuit,

$$\boxed{u_S(t)\simeq a\sum_i e_i(t)}$$

Cette somme vaut $a\,e(t)$ après le bref transitoire d’établissement.

> [!METHODE]
> L’élargissement dû à la relaxation et l’étendue des fréquences entre familles de spins sont deux échelles différentes. Chaque comparaison à la bande du filtre doit utiliser celle qui représente l’ensemble du signal considéré.

### Q45

> [!INDICATION]
> Fixer un instant de mesure. Développer la variance de la somme en séparant les termes diagonaux et les termes croisés.

> [!INDICATION]
> Dans le rapport demandé, compter la croissance de l’amplitude utile et celle de l’écart type du bruit. Examiner le sens de la variation avant de chercher une durée.

#### Solution

**a.** À $t$ fixé, notons $B(t)=\sum_{k=1}^{N'}b_k(t)$. La moyenne de chaque bruit est nulle.

$$\boxed{\mathbb E[B(t)]=0}$$

L’indépendance annule les covariances pour $k\ne\ell$. Les termes diagonaux sont les variances individuelles.

$$\boxed{\operatorname{Var}(B(t))=N'\sigma_b^2}$$

**b.** La somme des mesures vaut $N'u_S(t)+B(t)$.

$$\boxed{\mathbb E[u_{S,\mathrm{exp,total}}(t)]=N'u_S(t)}$$

**c.** L’écart type du bruit total est $\sqrt{N'}\,\sigma_b$. Avec l’amplitude efficace initiale de la porteuse demandée, extrapolée à partir du régime après le transitoire,

$$\boxed{\mathrm{RSB}_{N'}=\sqrt{N'}\,\frac{a k M_0\omega_0}{\sqrt2\,\sigma_b}}$$

Le rapport croît comme $\sqrt{N'}$. Le signal s’additionne de façon cohérente alors que l’écart type du bruit croît plus lentement.

**d.** **La réduction du rapport signal sur bruit d’un facteur 5 est impossible** en répétant la mesure dans ce modèle. Pour réduire le bruit relatif d’un facteur 5, il faut multiplier le rapport signal sur bruit par 5, soit effectuer $N'=25$ enregistrements. Avec une durée par enregistrement de l’ordre de $T_2$,

$$t_{\mathrm{acq}}\sim25T_2$$

$$\boxed{t_{\mathrm{acq}}\sim25\ \mathrm s}$$

Le délai de récupération de l’aimantation entre les impulsions peut augmenter la durée réelle.

> [!PIEGE]
> L’indépendance annule les covariances entre acquisitions différentes. Pour un bruit centré, chaque terme diagonal est au contraire l’espérance d’un carré. Un bruit commun à toutes les acquisitions introduirait des covariances et changerait la loi en racine.

## Partie IV — Applications : étude de spectres de RMN et techniques connexes

La lecture d’un spectre suit trois opérations. Repérer d’abord les massifs distincts. Compter ensuite les raies de chaque massif. Comparer enfin les aires à l’aide de la courbe d’intégration lorsqu’elle est fournie.

**Rappel de cours.** Le déplacement chimique est une différence relative à une référence, exprimée en ppm. La constante de couplage donne l’écart entre deux raies voisines en hertz. Dans le modèle de couplage simple, les projections des spins voisins s’additionnent. Les différentes configurations peuvent mener à une même contribution au champ local, ce qui explique les intensités au sein d’un multiplet.

**IV.1 — Étude d’un spectre**

### Q46

> [!INDICATION]
> Additionner les deux vecteurs magnétiques en tenant compte du sens du champ électronique.

#### Solution

Le champ électronique est opposé au champ appliqué.

$$\vec B_{\mathrm{loc}}=-\sigma\vec B_0$$

Le champ subi par le proton est la somme des deux champs.

$$\boxed{\vec B'_0=(1-\sigma)\vec B_0}$$

Il garde le sens de $\vec B_0$ puisque $\sigma<1$.

### Q47

> [!INDICATION]
> Exprimer le champ effectif de l’échantillon et celui de la référence sous un champ appliqué commun. Examiner le facteur commun au numérateur et au dénominateur.

#### Solution

On compare l’échantillon et la référence au même champ appliqué $B_0$. Si $\sigma_{\mathrm r}$ est la constante d’écran de la référence, son champ effectif est $B'_{\mathrm r}=(1-\sigma_{\mathrm r})B_0$. En insérant aussi le résultat de la question 46, on trouve

$$\delta=\frac{(1-\sigma)B_0-(1-\sigma_{\mathrm r})B_0}{(1-\sigma_{\mathrm r})B_0}$$

$$\boxed{\delta=\frac{\sigma_{\mathrm r}-\sigma}{1-\sigma_{\mathrm r}}}$$

Le champ appliqué se simplifie. **Les positions des massifs en ppm sont ainsi comparables entre des spectromètres de champs différents.** En balayage de champ à fréquence fixée, on compare des champs appliqués de résonance. Dans ce cas, les champs effectifs de résonance sont égaux.

> [!METHODE]
> Dans la convention à fréquence fixée, notons $B_{\rm s,app}$ et $B_{\rm r,app}$ les champs appliqués à la résonance. L’égalité des champs effectifs impose $(1-\sigma)B_{\rm s,app}=(1-\sigma_{\rm r})B_{\rm r,app}$. Le rapport $(B_{\rm r,app}-B_{\rm s,app})/B_{\rm s,app}$ redonne le même déplacement chimique.

### Q48

> [!INDICATION]
> Chercher une grandeur géométrique définie par un rapport de deux longueurs et qui dispose de plusieurs conventions de mesure.

#### Solution

**Un angle plan** est sans dimension. On peut l’exprimer en radians ou en degrés.

$$\boxed{\pi\ \mathrm{rad}=180^\circ}$$

### Q49

> [!INDICATION]
> Parcourir la formule développée de l’éthanol en formant les groupes de protons équivalents. Tenir compte de la rotation rapide et de la symétrie donnée.

#### Solution

Les trois protons de $\mathrm{CH_3}$ sont équivalents par rotation rapide du groupe. Les deux protons de $\mathrm{CH_2}$ sont équivalents par symétrie dans le milieu considéré. Le proton de $\mathrm{OH}$ constitue un troisième environnement. **L’éthanol donne trois massifs**, auxquels le spectre ajoute le pic du TMS, référence à $0\ \mathrm{ppm}$.

> [!METHODE]
> Le déplacement chimique classe les noyaux par environnement moyen sur la durée de l’observation. Il faut compter les familles avant de compter les raies à l’intérieur de chaque famille.

### Q50

> [!INDICATION]
> Énumérer les configurations de deux spins à deux projections. Regrouper celles qui donnent la même somme des projections.

#### Solution

Dans l’approximation de la question 23, les deux orientations de chaque spin sont pratiquement équiprobables. Les quatre configurations des deux protons sont alors équiprobables si on néglige leurs corrélations. On les regroupe par la somme des projections, en unités de $\hbar$.

| Configurations | Projection totale | Probabilité |
| --- | --- | --- |
| $\uparrow\uparrow$ | $+1$ | $1/4$ |
| $\uparrow\downarrow$ ou $\downarrow\uparrow$ | $0$ | $1/2$ |
| $\downarrow\downarrow$ | $-1$ | $1/4$ |

**Les quatre configurations produisent trois valeurs distinctes du champ dû aux spins voisins.**

### Q51

> [!INDICATION]
> Associer l’aire de chaque raie au nombre de configurations du voisin qui produisent cette raie. Demander dans quel cas les hauteurs suivent la même règle.

#### Solution

Les deux configurations de projection totale nulle donnent le même déplacement du signal et leurs contributions s’ajoutent. À réponse identique pour chaque configuration, les probabilités de la question 50 donnent **les aires relatives $1:2:1$ pour le triplet du $\mathrm{CH_3}$**. Les hauteurs suivent le même rapport si les largeurs et les formes des raies sont identiques.

> [!PIEGE]
> Les rapports issus du dénombrement portent sur les aires des raies. Une raie plus large peut avoir une hauteur plus faible malgré une aire égale.

### Q52

> [!INDICATION]
> Compter le nombre de protons équivalents voisins qui sont couplés au méthylène. Regrouper les configurations selon le nombre de spins orientés dans un même sens.

#### Solution

Le groupe $\mathrm{CH_2}$ est couplé aux trois protons équivalents du méthyle. Parmi les huit configurations équiprobables, les sommes de projection $+3/2$ et $-3/2$ ont chacune une réalisation. Les sommes $+1/2$ et $-1/2$ en ont chacune trois. Le proton hydroxyle est découplé dans les conditions du sujet.

**Le $\mathrm{CH_2}$ donne un quadruplet**, d’aires idéales $1:3:3:1$.

> [!METHODE]
> Avec $m$ voisins tous équivalents et couplés de la même façon, les $m+1$ valeurs possibles de la projection totale donnent les multiplicités du modèle de premier ordre. Les effectifs des configurations sont les coefficients du binôme. Quand les voisins ne sont pas équivalents, leurs couplages peuvent devoir être traités séparément.

### Q53

> [!INDICATION]
> Sur l’axe en ppm, mesurer la distance entre les raies extrêmes d’un massif. Diviser par le nombre d’intervalles, puis comparer les deux multiplets.

#### Solution

Sur la figure 5 du PDF, les deux raies extrêmes du triplet se situent vers $0{,}98$ et $1{,}22\ \mathrm{ppm}$. On divise leur écart par deux. Pour le quadruplet, on divise par trois l’écart entre les extrêmes, proches de $3{,}32$ et $3{,}67\ \mathrm{ppm}$. Les deux lectures donnent, à la précision du graphe,

$$\boxed{\Delta\delta\simeq 0{,}12\ \mathrm{ppm}}$$

Cet écart commun correspond au couplage réciproque entre $\mathrm{CH_3}$ et $\mathrm{CH_2}$.

> [!METHODE]
> Mesurer l’étendue de plusieurs intervalles et diviser par leur nombre réduit l’incertitude liée à l’épaisseur du trait imprimé. L’axe décroissant de la figure n’affecte pas l’espacement, qui est une valeur absolue.

### Q54

> [!INDICATION]
> Revenir de l’écart en ppm à la fraction sans dimension. Pour obtenir un écart absolu, déterminer la fréquence porteuse au champ indiqué dans cette question.

#### Solution

La fréquence de référence est voisine de la fréquence de Larmor à $1\ \mathrm T$.

$$\nu_{\mathrm r}\simeq \frac{\gamma B_0}{2\pi}$$

$$\nu_{\mathrm r}\simeq 4{,}26\times10^7\ \mathrm{Hz}$$

Dans le produit qui convertit l’écart en fréquence, on utilise la valeur sans dimension de $\Delta\delta$, soit $0{,}12\times10^{-6}$.

$$J=\nu_{\mathrm r}|\Delta\delta|$$

$$\boxed{J\simeq 5\ \mathrm{Hz}}$$

> [!PIEGE]
> Le ppm est un facteur $10^{-6}$, tandis que le mégahertz vaut $10^6$ hertz. Une fréquence en mégahertz multipliée par un écart numérique en ppm donne donc directement l’écart en hertz.

### Q55

> [!INDICATION]
> Compter les protons équivalents par famille. Comparer les intégrales des massifs complets à partir de ces effectifs.

#### Solution

L’aire de chaque massif est proportionnelle au nombre de protons de la famille correspondante. **Les aires intégrées du triplet $\mathrm{CH_3}$, du quadruplet $\mathrm{CH_2}$ et du singulet $\mathrm{OH}$ suivent le rapport $3:2:1$.** On additionne toutes les raies d’un massif pour sa contribution.

> [!METHODE]
> Une intégration de spectre se lit sur les variations de hauteur de la courbe cumulative sous forme de marches. Les variations successives sont proportionnelles au nombre de protons représentés, même si les massifs ont des multiplicités différentes.

### Q56

> [!INDICATION]
> Commencer par compter les marches et comparer leurs hauteurs. Relever ensuite la multiplicité du massif qui correspond à chacune d’elles.

> [!INDICATION]
> Éliminer les molécules qui donnent un nombre différent de familles, puis regarder quelles structures peuvent produire le plus petit massif et ses couplages.

#### Solution

Sur la figure 7 du PDF, la courbe intégrée monte en trois marches de hauteurs proportionnelles à $1$, $2$ et $3$ de gauche à droite. Les massifs associés sont un singulet, un quadruplet et un triplet.

| Centre lu sur le graphe | Multiplicité | Aire relative | Attribution |
| --- | --- | --- | --- |
| $\simeq 5{,}8\ \mathrm{ppm}$ | Singulet | $1$ | $\mathrm{COOH}$ |
| $\simeq 2{,}9\ \mathrm{ppm}$ | Quadruplet | $2$ | $\mathrm{CH_2}$ |
| $\simeq 1{,}5\ \mathrm{ppm}$ | Triplet | $3$ | $\mathrm{CH_3}$ |

Le $\mathrm{CH_2}$ et le $\mathrm{CH_3}$ se couplent mutuellement. Le proton acide fournit le singulet dans les conditions du spectre. Parmi les autres candidats, la propanone aurait un massif, l’éthanoate de méthyle deux singulets et le butanal quatre familles. La butanone donnerait un singulet d’aire $3$ et le propanal un proton aldéhydique couplé au $\mathrm{CH_2}$ voisin. **La molécule est l’acide propanoïque $\mathrm{CH_3{-}CH_2{-}COOH}$.**

> [!METHODE]
> La butanone illustre la limite d’une identification par multiplicités seules. Elle possède aussi un groupe éthyle et un groupe isolé. L’aire du singulet sert à distinguer ces structures sans recourir à des tables de déplacements chimiques.

### Q57

> [!INDICATION]
> Inverser l’expression de l’amplitude de la Q29 au seuil de détection. Calculer ensuite le volume intérieur de l’échantillon.

> [!INDICATION]
> Passer du nombre de spins au nombre de molécules en comptant les seuls protons qui contribuent à la raie employée. Convertir le volume en litres avant de donner la molarité.

#### Solution

**a.** On utilise l’amplitude de la force électromotrice déduite à la question 29, avec la température ambiante de la question 23. Pour le seuil $e_{\min}$,

$$N_{\min}=\frac{4k_BT e_{\min}}{k\gamma^3\hbar^2B_0^2}$$

Avec $e_{\min}\sim 1\ \mathrm{\mu V}$, $B_0\simeq12\ \mathrm T$ et $k$ d’ordre unité en unités SI,

$$\boxed{N_{\min}\sim5\times10^{14}\ \text{protons équivalents}}$$

**b.** Le volume du cylindre de diamètre $d$ et de hauteur $h_{\text{éch}}$ vaut

$$V=\frac{\pi d^2h_{\text{éch}}}{4}$$

$$V\simeq 3{,}9\times10^{-4}\ \mathrm L$$

Si chaque molécule fournit $n_{\mathrm H}$ protons équivalents à la raie utilisée, la concentration minimale est

$$c_{\min}=\frac{N_{\min}}{n_{\mathrm H}N_AV}$$

$$\boxed{c_{\min}\sim\frac{2\times10^{-6}}{n_{\mathrm H}}\ \mathrm{mol\,L^{-1}}}$$

Pour une raie à un seul proton par molécule, cela représente environ $2\ \mathrm{\mu mol\,L^{-1}}$.

> [!PIEGE]
> Un seuil sur une raie s’exprime en spins contribuant à cette raie. Une molécule qui possède plusieurs familles de protons répartit ces spins entre plusieurs massifs. La conversion de litres en mètres cubes doit être cohérente avec l’unité demandée pour la concentration.

**IV.2 — Techniques connexes**

### Q58

> [!INDICATION]
> Demander quelle fraction des atomes de carbone ou d’oxygène possède le spin étudié dans un échantillon ordinaire. Relier cette fraction au nombre de noyaux détectables.

#### Solution

À abondance isotopique naturelle, les isotopes $\mathrm{{}^{13}C}$ et surtout $\mathrm{{}^{17}O}$ sont minoritaires. La majorité des atomes de carbone et d’oxygène de l’éthanol sont sous forme $\mathrm{{}^{12}C}$ et $\mathrm{{}^{16}O}$, de spin nul. **Le nombre de noyaux contribuant au signal est donc faible**, ce qui rend la détection moins aisée qu’en RMN du proton.

> [!METHODE]
> L’accessibilité d’une RMN dépend à la fois de la proportion de noyaux actifs et de leurs propriétés magnétiques. Ici, la faible abondance des isotopes étudiés suffit à prévoir qualitativement un signal peu intense.

### Q59

> [!INDICATION]
> Raisonner en nombre d’atomes. Identifier le constituant majoritaire du corps et compter ses atomes d’hydrogène par molécule.

#### Solution

**L’hydrogène est le plus abondant en nombre d’atomes.** L’eau représente une grande part de la masse du corps et fournit deux atomes d’hydrogène pour un atome d’oxygène. Les molécules organiques, en particulier les lipides, sont elles aussi riches en hydrogène. La faible masse d’un atome d’hydrogène permet une abondance atomique élevée même si sa fraction massique est inférieure à celle de l’oxygène.

### Q60

> [!INDICATION]
> Calculer le rapport gyromagnétique avec la formule écrite dans l’énoncé. Comme pour le proton, convertir la pulsation de précession en fréquence.

#### Solution

En prenant la valeur absolue du rapport gyromagnétique et la formule fournie,

$$|\gamma_e|=\frac{e}{2m_e}$$

$$\boxed{|\gamma_e|\simeq8{,}8\times10^{10}\ \mathrm{rad\,s^{-1}\,T^{-1}}}$$

Pour un champ de l’ordre de $1{,}2\ \mathrm T$,

$$f_e=\frac{|\gamma_e|B_0}{2\pi}$$

$$\boxed{f_e\simeq 1{,}7\times10^{10}\ \mathrm{Hz}}$$

Cela correspond au **domaine des micro-ondes**. Cette valeur numérique utilise le rapport imposé par le sujet.

> [!PIEGE]
> La formule imposée utilise la valeur associée au facteur orbital. Pour le spin d’un électron libre, le facteur spectroscopique vaut environ 2 dans la relation $|\gamma_e|=g_e e/(2m_e)$. La fréquence physique correspondante serait environ deux fois plus grande, toujours dans les micro-ondes.

### Q61

> [!INDICATION]
> Penser aux différents types de transitions provoquées par la lumière et à leurs domaines spectraux.

#### Solution

On peut citer la **spectroscopie UV-visible** pour les transitions électroniques, la **spectroscopie infrarouge d’absorption** et la **spectroscopie Raman** pour les vibrations moléculaires, ainsi que la **spectroscopie atomique d’émission ou d’absorption** pour identifier des éléments.

## Bilan

- **Faire apparaître le paramètre qui commande l’approximation.** En Q23, on compare l’écart Zeeman à l’énergie thermique. En Q27, on compare la taille du circuit à la longueur d’onde. En Q39 et Q44, on compare la bande du signal à celle du filtre.
- **Tenir ensemble le sens de rotation et la phase mesurée.** Enchaîner les Q14, Q15, Q26 et Q28 permet de contrôler le produit vectoriel, les conditions initiales et le signe de la force électromotrice.
- **Distinguer les échelles de temps.** La précession fixe la porteuse. La relaxation transverse fixe l’enveloppe utile. Le circuit a son propre temps d’établissement, tandis que la relaxation longitudinale compte pour le délai entre acquisitions.
- **Exploiter tout le spectre.** Les Q49 à Q56 combinent trois informations complémentaires, les positions, les couplages et les aires. Refaire l’attribution de la figure 7 à partir des seules marches d’intégration et des multiplicités vérifie qu’on sait utiliser ces informations ensemble.

Les montages à revoir en priorité sont le solénoïde et le RLC série. Pour reprendre les calculs de sensibilité, partir du moment à l’équilibre, justifier l’approximation de faible polarisation, puis suivre l’effet de chaque paramètre jusqu’à l’amplitude détectée.
