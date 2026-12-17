# Agro-Véto BCPST — Physique-chimie, résolution de problème 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction (tour 1) | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

*Chant de basse fréquence du rorqual commun* · A BCPST – 0320. Les 28 questions numérotées sont traitées. Les distances de la dernière partie sont données en kilomètres ou mégamètres selon la figure officielle.

## I — Propagation du son dans l’océan

### 1.1 — Réfraction de la lumière

> [!INDICATION]
> Mesurer tous les angles à partir de la normale.

#### Solution

L’indice optique est $n=c_{vide}/v$. Le rayon incident, la normale et le rayon réfracté sont coplanaires, et $n_1\sin i=n_2\sin r$. Si $n_2>n_1$, $r<i$ : le rayon réfracté se rapproche de la normale. Le premier panneau montre les trois directions.

![Figure 1 — Réfraction et réflexion dans le plan d’incidence](figures/dioptres.svg)

### 1.2 — Dioptre acoustique

> [!INDICATION]
> Choisir un indice sans dimension variant en sens inverse de la célérité.

#### Solution

Un dioptre acoustique est une surface séparant deux milieux aux propriétés acoustiques différentes. Avec une célérité de référence $c_0$, on pose $n=c_0/c$. La loi de réfraction devient $\sin i_1/c_1=\sin i_2/c_2$.

### 1.3 — Réflexion totale

> [!INDICATION]
> Chercher à quel angle le rayon réfracté deviendrait tangent à l’interface.

#### Solution

Du milieu inférieur 2 vers le milieu supérieur 1, $\sin i_1=(c_1/c_2)\sin i_2$. Pour $c_2<c_1$, le rayon réfracté cesse d’exister si $i_2>\arcsin(c_2/c_1)$. À la limite, le rayon réfracté rase la séparation. Au-delà, il y a réflexion totale.

### 1.4 — Confinement entre deux couches

> [!INDICATION]
> Passer de l’angle par rapport à l’horizontale à son complément.

#### Solution

L’incidence à chaque interface vaut $i=\pi/2-\theta$. Les couches extérieures ayant la même célérité, le rayon subit une réflexion totale en haut et en bas dès que $\cos\theta>c_2/c_1$. Le domaine est $0\leq\theta<\arccos(1480/1510)\simeq11,44°$, avec rayon réfracté rasant à la limite. Le rayon horizontal reste à profondeur constante et les autres rayons admis zigzaguent.

![Figure 2 — Trajets piégés pour des profils de célérité discrets et continus](figures/chenaux.svg)

### 1.5 — Confinement dans cinq couches

> [!INDICATION]
> Conserver la composante horizontale de la lenteur dans les traversées.

#### Solution

En posant $p=\cos\theta/c_3$, un rayon ne pénètre pas dans une couche de célérité $c$ si $pc>1$. Il reste donc dans la couche 3 pour $0\leq\theta<\arccos(1480/1490)\simeq6,64°$. Il reste dans l’ensemble 2–3–4 pour $0\leq\theta<\arccos(1480/1510)\simeq11,44°$. Entre les deux angles critiques, il traverse 2 et 4 puis se réfléchit aux interfaces externes avec 1 et 5. Son angle avec l’horizontale est plus faible dans 2 et 4. La couche 4 plus épaisse allonge le trajet entre deux passages dans 3. Aux bornes, la réfraction est rasante.

### 1.6 — Profil continu

> [!INDICATION]
> Remplacer chaque petite cassure due à une strate par une variation continue de direction.

#### Solution

Le rayon se courbe vers les zones de faible célérité. De part et d’autre du minimum, il s’aplatit en approchant d’un niveau de retournement, puis repart vers le minimum. Il décrit donc une trajectoire ondulée comprise entre deux profondeurs, sans atteindre ni la surface ni le fond (troisième panneau de la figure 2).

### 1.7 — Réflexion en surface

> [!INDICATION]
> Dessiner les angles de part et d’autre de la normale.

#### Solution

Le rayon réfléchi appartient au plan formé par le rayon incident et la normale. Son angle avec la normale vaut l’angle d’incidence et son sens de propagation s’éloigne de l’interface (second panneau de la figure 1).

### 1.8 — Chenal polaire

> [!INDICATION]
> Identifier ce qui renvoie le rayon en haut et en bas.

#### Solution

La célérité augmente avec la profondeur. Un rayon faiblement incliné vers le bas se courbe vers la surface, atteint une profondeur de retournement puis remonte. Il se réfléchit sur la surface et repart vers le bas. Il reste dans un chenal superficiel, limité en haut par une réflexion sur la surface et en bas par le gradient continu. Dans le chenal profond, deux retournements continus encadrent le minimum interne (dernier panneau de la figure 2).

### 1.9 — Réflectivité de la surface libre

> [!INDICATION]
> Comparer les deux impédances $Z=\rho c$ avant de calculer le rapport.

#### Solution

On trouve $Z_{eau}=1,5\times10^6$ et $Z_{air}=408\ \mathrm{kg\,m^{-2}\,s^{-1}}$. Ainsi $R=[(Z_{eau}-Z_{air})/(Z_{eau}+Z_{air})]^2\simeq0,9989$. Environ 99,9 % de la puissance incidente est réfléchie à incidence normale. L’image du miroir est cohérente.

## II — Amortissement par relaxation chimique

### 2.1 — Vitesse globale

> [!INDICATION]
> Soustraire la vitesse inverse à la vitesse directe pour une étape élémentaire.

#### Solution

Avec les notations du sujet, $v=\mathrm dx/\mathrm dt=k_{12}ab-k_{21}x$. Le premier terme traduit l’association de l’acide borique et de l’ion hydroxyde, le second la décomposition du borate.

### 2.2 — Équilibre

> [!INDICATION]
> À l’équilibre, les deux réactions élémentaires se compensent.

#### Solution

$k_{12}a_e b_e=k_{21}x_e$. Le quotient $x_e/(a_e b_e)$ vaut $k_{12}/k_{21}$ quand les concentrations utilisent les unités de l’énoncé.

### 2.3 — Bilan de matière

> [!INDICATION]
> Une mole de borate formée consomme une mole de chacun des deux réactifs.

#### Solution

$\Delta a=\Delta b=-\Delta x$ et $\Delta a_e=\Delta b_e=-\Delta x_e$. Donc $a_0=a_e+\Delta x_e$, $b_0=b_e+\Delta x_e$, puis $a=a_e+\Delta x_e-\Delta x$ et $b=b_e+\Delta x_e-\Delta x$.

### 2.4 — Équation de relaxation

> [!INDICATION]
> Faire le développement au premier ordre autour de l’équilibre final.

#### Solution

Posons $u=\Delta x-\Delta x_e$. On a $a=a_e-u$, $b=b_e-u$ et $x=x_e+u$. En développant $k_{12}(a_e-u)(b_e-u)-k_{21}(x_e+u)$, le terme constant s’annule à l’équilibre. Au premier ordre, $\mathrm du/\mathrm dt=-[k_{12}(a_e+b_e)+k_{21}]u$. Avec $\tau^{-1}=k_{12}(a_e+b_e)+k_{21}$, cela donne $\mathrm d\Delta x/\mathrm dt+\Delta x/\tau=\Delta x_e/\tau$.

### 2.5 — Réponse à l’échelon

> [!INDICATION]
> Imposer la continuité de la concentration à l’instant initial.

#### Solution

Pour $t\geq0$, $\Delta x=\Delta x_e(1-e^{-t/\tau})$. La courbe part de zéro avec une pente $\Delta x_e/\tau$, reste croissante et concave si $\Delta x_e>0$ et approche asymptotiquement $\Delta x_e$. Après $\tau$, elle atteint environ 63 % de l’écart final.

![Figure 3 — Réponse à un échelon et seuil de relaxation](figures/relaxation.svg)

### 2.6 — Fonction de transfert

> [!INDICATION]
> En régime sinusoïdal forcé, la dérivée devient une multiplication par $\mathrm i\omega$.

#### Solution

$(1+\mathrm i\omega\tau)\underline{\Delta x}=\underline{\Delta x_e}$. Ainsi $H=1/(1+\mathrm i\omega\tau)$, $H_0=1$ et $\omega_0=1/\tau$.

### 2.7 — Gain et coupure

> [!INDICATION]
> Prendre le module de la relation précédente.

#### Solution

$G=1/\sqrt{1+(\omega\tau)^2}$. La condition $G=1/\sqrt2$ donne $\omega_c=1/\tau$ en $\mathrm{rad\,s^{-1}}$.

### 2.8 — Nature du filtre

> [!INDICATION]
> Évaluer les limites de $G$ pour les fréquences très basses et très hautes.

#### Solution

Le gain vaut un à fréquence nulle et tend vers zéro aux hautes fréquences. La concentration en borate répond donc comme un passe-bas du premier ordre.

### 2.9 — Fréquence du chant et relaxation

> [!INDICATION]
> Comparer les fréquences et identifier quelle grandeur est filtrée.

#### Solution

On obtient $1/\tau=1,2\times10^7(3,4\times10^{-4}+10^{-6})+48=4,14\times10^3\ \mathrm{s^{-1}}$, soit $f_c\simeq659\ \mathrm{Hz}$. À 20 Hz, $f/f_c\simeq0,030$ : la concentration suit presque en phase l’équilibre déplacé par la pression. Ce faible retard indique une faible dissipation par relaxation à cette fréquence. Le gain chimique décrit la réponse du borate, distincte de l’amplitude du chant transmis.

## III — Divergence géométrique et pertes

### 3.1 — Intensité de référence

> [!INDICATION]
> Convertir le micropascal en pascals avant d’élever au carré.

#### Solution

$I_0=p_0^2/(\rho c)=(10^{-6})^2/(1,0\times10^3\times1,5\times10^3)\simeq6,7\times10^{-19}\ \mathrm{W\,m^{-2}}$.

### 3.2 — Niveau en décibels

> [!INDICATION]
> Exprimer le rapport des pressions à partir du rapport des intensités dans un même milieu.

#### Solution

Comme $I/I_0=(p_e/p_0)^2$, il vient $L=10\log_{10}(I/I_0)$ en décibels.

### 3.3 — Étalement sphérique

> [!INDICATION]
> Écrire le débit d’énergie à travers deux sphères concentriques.

#### Solution

Sans dissipation, $4\pi r^2 I(r)=4\pi r_s^2 I(r_s)=\Phi$. Donc $I(r)/I(r_s)=(r_s/r)^2$ et $L=L_s-20\log_{10}(r/r_s)$.

### 3.4 — Étalement cylindrique

> [!INDICATION]
> Égaler la puissance totale initiale à celle qui traverse la surface latérale du cylindre.

#### Solution

La puissance est $4\pi r_s^2 I_s$ près de la source et $2\pi rh I$ dans le chenal à grande distance. Donc $I/I_s=2r_s^2/(rh)$ et $L=L_s+10\log_{10}2-10\log_{10}(h/r_s)-10\log_{10}(r/r_s)$.

### 3.5 — Distance de demi-intensité

> [!INDICATION]
> Traduire un facteur deux en différence de niveau.

#### Solution

Une division de l’intensité par deux correspond à une perte de $10\log_{10}2\simeq3,01\ \mathrm{dB}$. Pour le seul amortissement, $r=3,01/(3\times10^{-7})\simeq1,0\times10^7\ \mathrm m$, soit environ 10 000 km.

## IV — Portée du chant

### 4.1 — Portée sphérique selon le bruit de fond

> [!INDICATION]
> Prendre le niveau du bruit comme seuil de détection et résoudre l’égalité.

#### Solution

Avec $\alpha=0$, $r_{\max}=r_s10^{(180-L_{bruit})/20}$. Les trois seuils 84, 75 et 70 dB donnent respectivement environ 63 km avec les navires, 178 km dans les conditions anciennes modérées et 316 km par temps très calme.

### 4.2 — Correction dissipative

> [!INDICATION]
> Multiplier chaque distance en mètres par $\alpha$.

#### Solution

Pour les trois distances, les pertes dissipatives valent environ 0,019, 0,053 et 0,095 dB. Elles sont négligeables à la précision des niveaux considérés.

### 4.3 — Part de puissance confinée

> [!INDICATION]
> Calculer la fraction de l’aire de la sphère couverte par la ceinture angulaire.

#### Solution

L’émission étant isotrope, la fraction confinée vaut $4\pi r_s^2\sin\theta_L/(4\pi r_s^2)=\sin\theta_L$. Il en résulte $I/I_s=2r_s^2\sin\theta_L/(rh)$ avant absorption. Le niveau diminue en plus de $\alpha r$, d’où $L=L_s-10\log_{10}(h/r_s)+10\log_{10}(2\sin\theta_L)-10\log_{10}(r/r_s)-\alpha r$.

### 4.4 — Lecture des trois portées dans le chenal

> [!INDICATION]
> Soustraire chaque bruit de fond aux 180 dB de la source avant de lire l’abscisse de la figure 6.

#### Solution

Les pertes admissibles valent 96, 105 et 110 dB. Leurs intersections avec la courbe se lisent vers 1,0, 5,9 et 12 Mm, soit environ 1 000, 5 900 et 12 000 km respectivement. L’unité de l’axe est le mégamètre. La résolution numérique de la formule donne 1,03, 5,85 et 12,06 Mm.

### 4.5 — Portée biologique et bruit maritime

> [!INDICATION]
> Comparer les ordres de grandeur à géométrie donnée.

#### Solution

Le chenal peut porter le chant sur des milliers de kilomètres lorsque le bruit ambiant est faible. Avec le seuil retenu, le bruit associé au trafic ramène la portée calculée dans le chenal à environ un sixième de la portée ancienne modérée et un douzième de celle par temps calme. Les distances concernent une détection dans le modèle proposé. Le succès de la communication entre animaux dépend aussi des trajets disponibles et de leur sensibilité.
