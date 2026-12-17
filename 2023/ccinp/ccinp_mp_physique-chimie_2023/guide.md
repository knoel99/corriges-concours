# CCINP MP — Physique-chimie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e3a640a983aeb9f8889af3279c930caf7d72a26e#diff-5cf29841a1d605aa8877a079f4acaf90667a5065e05f82950a99172cd18eba3e) |

## Présentation du sujet

Épreuve spécifique de Physique-Chimie du concours CCINP, filière MP, session 2023 (MP2PC, durée 4 h, **calculatrices autorisées**). Intitulé « Le soleil a rendez-vous avec la pluie » : **8 parties indépendantes et 43 questions** qui suivent la pluie de sa chute (mécanique) jusqu'à l'arc-en-ciel (optique) et au traitement chimique des eaux de pluie (électrolyse).

**Découpage et notions mobilisées** :

- **Partie I** (Q1–Q4) : mécanique du point dans le référentiel terrestre galiléen, poids, frottement fluide quadratique, vitesse limite d'une goutte sphérique ;
- **Partie II** (Q5–Q8) : oscillateur harmonique amorti forcé (masse-ressort avec frottement visqueux), régime critique, impulsion de force modélisée par un créneau, lien amplitude ↔ diamètre ;
- **Partie III** (Q9–Q12) : électrostatique — plan infini chargé, symétries et invariances, théorème de Gauss, condensateur plan, capteur piézoélectrique ;
- **Partie IV** (Q13–Q18) : comptage de gouttes (géométrie du cylindre balayé), distribution de Marshall-Palmer (moyenne, intégrales), surface maximale du capteur, intensité de pluie R et pluviomètre ;
- **Partie V** (Q19–Q22) : chaîne de traitement du signal (filtre passe-haut, amplificateur inverseur, racine carrée), disdromètre optique : durée du signal ↔ vitesse, amplitude ↔ diamètre ;
- **Partie VI** (Q23–Q28) : optique géométrique — lois de Descartes, déviation d'un rayon dans une goutte (1 réflexion, 2 réfractions), extremum de déviation, arc-en-ciel principal ;
- **Partie VII** (Q29–Q33) : interférences de deux ondes lumineuses (cohérence, différence de marche, intensité), arcs surnuméraires ;
- **Partie VIII** (Q34–Q43) : électrochimie — électrolyse de l'eau (bilan, $\Delta_r G^\circ$, $K^\circ$, $\Delta_r H^\circ$, tension minimale), surtensions sur platine, électrolyse d'une eau salée (production de $\mathrm{Cl_2}$), dosage du débit de traitement.

**Difficulté et gestion du temps** : 4 h pour 43 questions, soit environ 5 minutes par question en moyenne — les 8 parties étant indépendantes, on peut avancer sans bloquer et revenir en arrière. Questions rapides à ne pas manquer : Q2 (homogénéité), Q5–Q7 (équilibre, mise en équation, ordre de grandeur), Q10–Q12 (Gauss, condensateur, proportionnalité), Q14 (moyenne de Marshall-Palmer), Q16–Q17 (intensité R), Q23–Q25 (Descartes, déviation, extremum), Q34–Q36 et Q38 (électrolyse de l'eau, calculs directs), Q39 (surtensions), Q43 (bilan redox). Les questions de lecture graphique (Q4, Q26, Q30, Q39) se traitent par la méthode même si la figure est imprécise.

## Partie I — Vitesse des gouttes de pluie

Cette partie pose le modèle de la chute : une goutte sphérique soumise à son poids et à une traînée quadratique. **Rappel de cours** : dans un référentiel galiléen, la seconde loi de Newton s'écrit $m\vec{a} = \sum\vec{F}$ ; en régime permanent la vitesse limite s'obtient en annulant la résultante des forces ; une traînée quadratique s'écrit $-C\rho_{fluide}S v^2$ le long de la vitesse.

### Q1
> [!INDICATION]
> Rappeler le principe d'inertie, puis distinguer le poids de la résultante des forces exercées sur la goutte.

> [!INDICATION]
> Exprimer la masse d'une sphère de diamètre D et de masse volumique ρ.

#### Solution
Un **référentiel galiléen** est un référentiel dans lequel le principe d'inertie est vérifié : tout corps isolé (ou pseudo-isolé) y est au repos ou en mouvement rectiligne uniforme. Le référentiel terrestre en est une bonne approximation à l'échelle de la chute.

La goutte étant sphérique : $m = \rho\,\dfrac{\pi D^3}{6}$. Son poids, force de pesanteur exercée sur la goutte, est $\vec{P} = m\vec{g}$ avec $\vec{g} = g\vec{e_z}$ :
$$\boxed{\vec{P} = \rho\,\frac{\pi D^3}{6}\,g\,\vec{e_z}}$$

### Q2
> [!INDICATION]
> Le coefficient C est une constante sans dimension : comparer les dimensions des deux membres de la formule.

#### Solution
$[C\pi\rho_a D^2 v^2] = \mathrm{kg\,m^{-3}}\cdot \mathrm{m^2}\cdot \mathrm{m^2\,s^{-2}} = \mathrm{kg\,m\,s^{-2}} = \mathrm{N}$ : la formule est homogène à une force.

### Q3
> [!INDICATION]
> Écrire la seconde loi de Newton projetée sur Oz, puis chercher la vitesse pour laquelle l'accélération s'annule (régime permanent).

> [!INDICATION]
> Comparer les puissances de $D$ qui interviennent dans la masse et dans la force de frottement.

#### Solution
Seconde loi de Newton sur $Oz$ (vertical descendant), $v = \dot{z}$ :
$$m\frac{dv}{dt} = mg - C\pi\rho_a D^2 v^2$$
Vitesse limite ($dv/dt = 0$) : $mg = C\pi\rho_a D^2 v_{lim}^2$, d'où
$$v_{lim}^2 = \frac{\rho\,\dfrac{\pi D^3}{6}\,g}{C\pi\rho_a D^2}$$
qui se simplifie en
$$v_{lim}^2 = \frac{\rho g}{6C\rho_a}\,D$$
$$\boxed{\vec{v}_{lim} = K\sqrt{D}\,\vec{e_z}}$$
$$K = \sqrt{\frac{\rho g}{6C\rho_a}}$$
Numériquement $K = \sqrt{\dfrac{1000\times9{,}8}{6\times0{,}060\times1{,}3}} \approx 145\ \mathrm{m^{1/2}\,s^{-1}}$, puis $v_{lim}(1\ \mathrm{mm}) \approx 4{,}6\ \mathrm{m/s}$, $v_{lim}(3\ \mathrm{mm}) \approx 7{,}9\ \mathrm{m/s}$, $v_{lim}(5\ \mathrm{mm}) \approx 10{,}2\ \mathrm{m/s}$.

> [!METHODE]
> Vitesse limite avec traînée quadratique : annuler la résultante des forces ; l'exposant de D se lit sur les dimensions (volume ∝ D³, section ∝ D² → v² ∝ D).

### Q4
> [!INDICATION]
> Interpréter la figure 1 : où la courbe mesurée s'écarte-t-elle du modèle en √D ? Quelles propriétés de l'écoulement ou de la goutte changent aux deux extrémités de la plage de diamètres ?

#### Solution
La courbe en pointillés de la figure 1 sort des barres d’incertitude pour les petites et les grosses gouttes. À $D=1$ mm, on lit environ $4{,}0$ m/s en trait plein contre $4{,}7$ m/s en pointillés.

L'accord est bon vers $2{,}5$ mm. À $5$ mm, la vitesse mesurée plafonne vers $9{,}1$ m/s, alors que la courbe en pointillés atteint environ $10{,}6$ m/s. Ces pointillés correspondent à $K\simeq150\ \mathrm{m^{1/2}\,s^{-1}}$, valeur adoptée en partie II. Le calcul de Q3 donne un coefficient légèrement inférieur.

La loi de traînée à **coefficient constant** est donc insuffisante. Pour les petites gouttes, la résistance de l'air peut s'écarter de la loi quadratique. Les grosses gouttes réelles peuvent s'aplatir, ce qui augmente la traînée par rapport au modèle sphérique.

> [!PIEGE]
> Comparer les courbes aux barres d'incertitude. La figure permet de tester le modèle, mais elle n'identifie pas à elle seule la cause de chaque désaccord.

## Partie II — Disdromètre à impact avec platine

Cette partie modélise la platine par un oscillateur amorti soumis à un créneau de force (l'impact). **Rappel de cours** : équation canonique $\ddot{Z} + \gamma\dot{Z} + \beta Z = F/M$ ; régime critique quand $\gamma^2 = 4\beta$ (réponse la plus rapide sans dépassement, racine double $-\gamma/2$) ; pour un échelon de force, la solution vaut $F_0/k$ en régime permanent.

### Q5
> [!INDICATION]
> À l'équilibre, la platine est immobile : écrire que la résultante des forces (poids + ressort) est nulle.

#### Solution
La figure 2 place le ressort **sous** la platine. À l'équilibre, le ressort comprimé exerce une force vers le haut qui compense le poids.
$$k(l_0-l_{eq}) = Mg$$
$$\boxed{l_{eq} = l_0 - \frac{Mg}{k}}$$

### Q6
> [!INDICATION]
> Faire le bilan des forces sur la platine déplacée de Z par rapport à l'équilibre (poids, ressort, frottement visqueux $-\lambda\dot Z$, force d'impact F(t)), appliquer la seconde loi de Newton, et utiliser la condition d'équilibre de Q5 pour éliminer les termes constants.

#### Solution
L'axe est dirigé vers le bas. Quand la platine descend de $Z$, la longueur du ressort devient $l=l_{eq}-Z$ et sa force se projette selon $k(l-l_0)$.
$$M\ddot{Z} = Mg + k(l_{eq}-Z-l_0) - \lambda\dot{Z} + F(t)$$
Les termes constants se compensent puisque $Mg = k(l_0-l_{eq})$ d'après Q5.
$$\boxed{\ddot{Z} + \gamma\dot{Z} + \beta Z = \frac{F(t)}{M}}$$
$$\gamma = \frac{\lambda}{M}$$
$$\beta = \frac{k}{M}$$

### Q7
> [!INDICATION]
> Pendant quel intervalle la force est-elle non nulle ? Quelle distance caractéristique la goutte parcourt-elle alors ?

> [!INDICATION]
> Employer le facteur correctif $\xi$ et la valeur de $K$ imposée en partie II. Convertir le diamètre en mètres.

#### Solution
$\tau$ est la **durée de l'impact** (contact goutte-platine). Le contact dure de l'ordre du temps nécessaire pour parcourir un diamètre à la vitesse d'arrivée, soit $\tau\approx D/v_{lim}$. Pour $D = 2{,}5$ mm : $v_{lim} = 150\times\sqrt{2{,}5\times10^{-3}} = 7{,}5\ \mathrm{m/s}$, donc
$$\tau = \frac{0{,}65\times2{,}5\times10^{-3}}{7{,}5} \approx \boxed{2{,}2\times10^{-4}\ \mathrm{s} \approx 0{,}22\ \mathrm{ms}}$$

### Q8
> [!INDICATION]
> a) À raideur et masse fixées, chercher la limite entre le régime oscillant et le régime apériodique.

> [!INDICATION]
> b) Ajouter à la solution particulière constante la solution homogène associée à une racine double. Utiliser la position et la vitesse initiales pour déterminer les deux constantes.

> [!INDICATION]
> c) Étudier l'écart relatif au régime permanent à la fin du créneau. Dans la force d'impact, remplacer successivement $\tau$ et $v_{lim}$ par leurs expressions en fonction du diamètre.

#### Solution
a) La réponse la plus rapide sans oscillation à $\beta$ fixé est celle du régime critique. Le polynôme caractéristique $s^2+\gamma s+\beta$ a alors une racine double, donc $\gamma^2-4\beta=0$, soit
$$\boxed{\beta = \frac{\gamma^2}{4}}$$

b) Avec $\beta = \gamma^2/4$ : $Z(t) = \dfrac{F_0}{k} + (A+Bt)e^{-\gamma t/2}$.

Les conditions initiales $Z(0)=0$, $\dot Z(0)=0$ donnent $A = -F_0/k$, $B = \gamma A/2 = -\gamma F_0/(2k)$ :
$$\boxed{Z(t) = \frac{F_0}{k}\left[1 - \left(1+\frac{\gamma t}{2}\right)e^{-\gamma t/2}\right]}$$

c) Pour tout temps fini, $(1+\gamma\tau/2)e^{-\gamma\tau/2}$ reste strictement positif. On peut seulement approcher $F_0/k$ en choisissant $\gamma\tau\gg1$. Par exemple, pour $\gamma\tau=10$, l'écart relatif vaut $6e^{-5}\approx 4\,\%$.

Avec $\tau=\xi D/v_{lim}$ et $v_{lim}=K\sqrt D$, on obtient
$$F_0 = \frac{m v_{lim}}{\tau}$$
$$F_0 = \frac{m v_{lim}^2}{\xi D}$$
$$F_0 = \frac{m K^2}{\xi}$$
$$F_0 = \frac{\rho\pi K^2}{6\xi}D^3$$
$$\boxed{Z(\tau) \approx \frac{F_0}{k} \propto D^{\alpha} \ \text{avec}\ \alpha = 3}$$

d) Posons $a=\gamma/2$ et $f(t)=1-(1+at)e^{-at}$ pour $t\ge 0$. Le déplacement croît à partir de zéro avec une tangente horizontale. À $t=\tau$, la suppression de la force équivaut à ajouter un échelon de valeur $-F_0$. Par superposition, pour $t\ge\tau$,
$$Z(t)=\frac{F_0}{k}\big[f(t)-f(t-\tau)\big].$$
Comme $f'(t)=a^2t e^{-at}$, la vitesse reste positive à $\tau$. Elle s'annule lorsque $t=(t-\tau)e^{a\tau}$, puis devient négative. Le maximum se situe donc **juste après** $\tau$ lorsque $\gamma\tau\gg1$, puis la platine revient vers zéro sans osciller.
$$t_{\max}=\tau+\frac{\tau}{e^{a\tau}-1}.$$

```text
 Z(t)
   ↑
F₀/k · · · · · · · · · · · · · · · · ·
   │          ╭──────────╮
   │       ╭──╯          ┆╰──╮
   │     ╭─╯             ┆   ╰─╮
   │   ╭─╯               ┆     ╰──╮
   │╭──╯                 ┆        ╰──────────
   └─────────────────────┴─────────────────────→ t
   0                     τ                    2τ
```

e) La mesure de $Z_{max} \approx Z(\tau)$ donne $D$ :
$$\boxed{D \approx \left(\frac{6\xi\,k\,Z_{max}}{\rho\pi K^2}\right)^{1/3}}$$

> [!METHODE]
> Pour un créneau de force, comparer le temps caractéristique $2/\gamma$ du régime critique à la durée $\tau$ de l'impact. Si le premier est très petit devant la seconde, l'amplitude approche $F_0/k$.

## Partie III — Disdromètre à impact avec piézoélectrique

Cette partie relie la force d'impact à la tension du capteur. **Rappel de cours**. En un point d'un plan de symétrie de la distribution où le champ est défini, le champ électrique appartient à ce plan. Le théorème de Gauss permet ensuite de calculer sa norme. Pour les deux électrodes, on superpose les champs.

### Q9
> [!INDICATION]
> Quelles sont les invariances de la distribution (translations dans le plan) ? Quels plans sont plans de symétrie ? En déduire la direction de E et la variable dont il dépend.

#### Solution
Tout plan vertical passant par $M$ est un plan de symétrie de la distribution. Le champ en $M$ appartient à chacun de ces plans, donc à leur intersection, la verticale passant par $M$. Les translations parallèles à l'électrode laissent la distribution invariante. Le champ dépend donc seulement de $z$.
$$\boxed{\vec{E}(M) = E(z)\,\vec{e_z}}$$

### Q10
> [!INDICATION]
> Énoncer le théorème de Gauss. Quelle surface de Gauss choisir pour un plan infini chargé ? Attention : par symétrie, le champ a même module des deux côtés du plan.

#### Solution
Le **théorème de Gauss** relie le flux sortant à travers une surface fermée à la charge qu'elle renferme.
$$\oint \vec{E}\cdot d\vec{S} = \frac{Q_{int}}{\varepsilon_0}.$$
On prend un cylindre d'axe $Oz$ dont les bases de section $S'$ sont symétriques par rapport au plan chargé. La composante verticale du champ vaut $E_+$ en haut et $-E_+$ en bas. Les normales sortantes sont opposées, donc les flux s'ajoutent. Le flux latéral est nul car le champ est vertical.
La densité surfacique est $\sigma=Q/S$. On a donc
$$2E_+S'=\frac{\sigma S'}{\varepsilon_0}.$$
$$\boxed{\vec{E} = \pm\frac{Q}{2\varepsilon_0 S}\,\vec{e_z}}$$
(signe $+$ pour $z > e/2$, signe $-$ pour $z < e/2$).

Sur la nappe idéale elle-même, à $z=e/2$, le champ n'a pas de valeur unique. Les deux signes donnent ses limites de part et d'autre.

### Q11
> [!INDICATION]
> Superposer les champs créés par les deux plans : où se compensent-ils, où s'ajoutent-ils ? Dans un matériau de permittivité ε, remplacer ε₀ par ε.

#### Solution
Sur la figure 3, l'axe $Oz$ est dirigé vers le haut. Entre les électrodes, les deux champs sont dirigés vers le bas, de la positive vers la négative. Ils s'ajoutent dans le vide.
$$\boxed{\vec{E}_{vide} = -\frac{Q}{\varepsilon_0 S}\,\vec{e_z}}$$
À l'extérieur, ils se compensent. Entre les électrodes, dans le matériau de permittivité $\varepsilon$, on obtient
$$\boxed{\vec{E}_{piezo} = -\frac{Q}{\varepsilon S}\,\vec{e_z}}$$

### Q12
> [!INDICATION]
> Orienter la tension et intégrer le champ entre les deux électrodes. Quelle loi relie la charge à la force ? Réutiliser le modèle de la partie II.

#### Solution
Avec l'axe $Oz$ orienté vers le haut sur la figure 3, choisissons la tension de l'électrode positive par rapport à la négative. Le champ est uniforme entre elles.
$$u=V(e/2)-V(-e/2)=-E_z\,e.$$
$$u=\frac{Qe}{\varepsilon S}.$$
Comme $Q\propto F(t)$ et que $F(t)=F_0=\dfrac{\rho\pi K^2}{6\xi}D^3$ pour $0<t<\tau$ (Q8c), on en déduit
$$\boxed{u(t) \propto D^3}$$

> [!PIEGE]
> L'impulsion reçue vaut $F_0\tau=m v_{lim}$. Pour retrouver la force, il faut la diviser par la durée de contact. Ici $v_{lim}/\tau=K^2/\xi$ est indépendant de $D$.

## Partie IV — Dimensionnement et étalonnage du disdromètre à impact

Cette partie compte les gouttes balayant la surface du capteur et relie l'histogramme des tailles à l'intensité de pluie. **Rappel de cours** : une population de gouttes de vitesse $v$ et de densité volumique $N$ donne un débit surfacique de gouttes $N v$ ; l'intensité $R$ (hauteur d'eau par unité de temps) est le flux de volume d'eau $\int n(D) v(D) \pi D^3/6\, dD$.

Pour intégrer, utiliser le changement de variable $x = D/D_0$ et $\int_0^\infty x e^{-x}dx = 1$.

### Q13
> [!INDICATION]
> Quelles gouttes tombent sur $S$ pendant la durée $\tau$ ? Penser au cylindre balayé à la vitesse $v_{lim}$ pendant $\tau$, puis remplacer $\tau$ par son expression.

> [!INDICATION]
> Comparer le temps moyen entre deux arrivées à la durée de l'impact. Quelle borne cela impose-t-il au nombre moyen de gouttes reçues pendant cette durée ?

#### Solution
Les gouttes qui arrivent pendant $\tau$ occupaient initialement un cylindre de volume $S v_{lim}\tau$. En multipliant par la densité volumique $N$, on obtient
$$G = N\,S\,v_{lim}\,\tau$$
$$\boxed{G = NS\xi D}$$
On dimensionne le capteur en imposant $G\le 1$ **en moyenne**. Pour des arrivées aléatoires, ce critère ne garantit pas l'absence de tout chevauchement.
$$\boxed{S_{max} = \frac{1}{N\xi D}}$$

### Q14
> [!INDICATION]
> Le diamètre moyen est la moyenne de D pondérée par n(D) : poser x = D/D₀ dans les deux intégrales et utiliser l'intégrale donnée.

#### Solution
$$\langle D\rangle = \frac{\int_0^\infty D n(D)dD}{\int_0^\infty n(D)dD}$$
En posant $x=D/D_0$ et en utilisant l'intégrale donnée, on trouve
$$\int_0^\infty D n(D)\,dD=n_0D_0^2\int_0^\infty x e^{-x}\,dx=n_0D_0^2,$$
$$\int_0^\infty n(D)\,dD=n_0D_0\int_0^\infty e^{-x}\,dx=n_0D_0.$$
$$\boxed{\langle D\rangle = D_0}$$

### Q15
> [!INDICATION]
> Comparer le comptage sur un intervalle commun et le comptage des impacts en cours. Pour ce dernier, quelle durée $\tau(D)$ attribuer à chaque classe ? Utiliser l'intégrale de Q14.

> [!INDICATION]
> Convertir $n_0$ en $\mathrm{m^{-4}}$ et $D_0$ en mètres avant l'application numérique. Comparer la taille du disque de surface $S_{max}$ à l'échelle de 10 cm de la photo 2.

#### Solution
Pendant une durée commune $\tau$ fixée, le nombre moyen de gouttes reçues est
$$G_\tau=S\tau\int_0^\infty n(D)v_{lim}(D)\,dD.$$
Pour la distribution de Marshall et Palmer, le changement de variable $x=D/D_0$ donne
$$G_\tau=S\tau K n_0D_0^{3/2}\int_0^\infty \sqrt{x}\,e^{-x}\,dx.$$
Pour le dimensionnement, chaque classe contribue pendant **sa propre durée d'impact** $\tau(D)$. Le nombre moyen d'impacts en cours à un instant donné s'obtient en multipliant le débit de chaque classe par cette durée.
$$dG=S\,n(D)v_{lim}(D)\tau(D)\,dD=S\xi D\,n(D)\,dD.$$
En intégrant avec Q14 et en imposant $G\le 1$ comme en Q13, on obtient
$$\boxed{G=S\xi\int_0^\infty n(D)D\,dD=S\xi n_0D_0^2}$$
$$\boxed{S_{max} = \frac{1}{\xi n_0 D_0^2}}$$
Avec $\xi = 6{,}5$, $n_0 = 8{,}0\times10^6\ \mathrm{m^{-4}}$, $D_0 = 1{,}5\times10^{-3}$ m,
le dénominateur vaut $6{,}5\times 8{,}0\times10^6\times 2{,}25\times10^{-6}=117\ \mathrm{m^{-2}}$.
$$\boxed{S_{max} \approx 8{,}5\times10^{-3}\ \mathrm{m^2} \approx 85\ \mathrm{cm^2}}$$
Un disque de cette surface a pour diamètre $2\sqrt{S_{max}/\pi}\approx 10{,}4$ cm. C'est cohérent avec la taille du disque visible sur la photo 2, où la flèche donne une échelle de 10 cm.

> [!PIEGE]
> Piège d'unités : n₀ est donné en m⁻³·mm⁻¹ ; avec D₀ en mm, n₀D₀² vaut 1,8×10⁴ m⁻³·mm = 18 m⁻². Toujours tout convertir en SI avant de conclure.

### Q16
> [!INDICATION]
> Quel volume d'eau chaque goutte apporte-t-elle ? Combien de gouttes frappent une unité de surface par unité de temps ?

#### Solution
Le flux de gouttes par unité de surface est $N v_{lim}(D_0)$. Chaque goutte apporte un volume $\pi D_0^3/6$. Leur produit donne la hauteur d'eau par unité de temps.
$$\boxed{R = N\,v_{lim}(D_0)\,\frac{\pi D_0^3}{6}}$$

### Q17
> [!INDICATION]
> Appliquer Q16 à chaque tranche de diamètres, puis poser $x=D/D_0$. Ne pas oublier le facteur issu de $dD$ et la conversion finale en mm/h.

#### Solution
La densité volumique des gouttes de diamètres entre $D$ et $D+dD$ vaut $n(D)\,dD$. On additionne les contributions de Q16.
$$R = \int_0^\infty n(D)v_{lim}(D)\frac{\pi D^3}{6}dD$$
Avec $v_{lim}=K\sqrt D$ et la loi de Marshall-Palmer, on pose $D=D_0x$. Le volume apporte trois puissances de $D_0$, la vitesse une demi-puissance et $dD$ une puissance supplémentaire.
$$R=\frac{\pi K n_0}{6} D_0^{9/2}\int_0^\infty x^{7/2}e^{-x}\,dx.$$
En utilisant la valeur approchée $11{,}6$ fournie et $1\ \mathrm{m/s}=3{,}6\times10^6\ \mathrm{mm/h}$, on obtient
$$R = \frac{\pi\times150\times8{,}0\times10^6\times(1{,}5\times10^{-3})^{9/2}\times11{,}6}{6} \approx 1{,}4\times10^{-3}\ \mathrm{m/s}$$
$$\boxed{R \approx 5{,}1\times10^3\ \mathrm{mm\,h^{-1}}}$$

### Q18
> [!INDICATION]
> Exprimer l'effectif $N_i$ d'une classe en fonction de sa densité volumique, de la surface et de la durée de mesure. Quels facteurs disparaissent quand on réinjecte ce résultat dans la formule de $R$ ?

#### Solution
La figure 4 donne directement les effectifs $N_i$ recueillis sur $S=80\ \mathrm{cm^2}$ en $T=24$ h. En attribuant à chaque goutte le diamètre central $D_i$ de sa classe, on a $N_i \approx n(D_i)\,\delta D_i\,S\,v_{lim}(D_i)\,T$, donc
$$R \approx \sum_i n(D_i)v_{lim}(D_i)\frac{\pi D_i^3}{6}\delta D_i$$
$$R \approx \frac{\pi}{6ST}\sum_i N_i D_i^3$$
**Méthode** : multiplier chaque effectif par le volume $\pi D_i^3/6$ d'une goutte de la classe, sommer, diviser par $S\times 24\ \mathrm{h}$, convertir en mm/h. La vitesse de chute s'élimine : on compte des volumes d'eau reçus.

## Partie V — Disdromètre optique

Cette partie traite le signal du disdromètre optique : un faisceau est occulté par le passage d'une goutte. **Rappel de cours** : un circuit RC avec sortie sur la résistance réalise un filtre passe-haut (élimination de la composante continue) ; un AOP en montage inverseur (deux résistances égales) réalise un gain −1 ; la racine carrée transforme une occultation surfacique (∝ D²) en signal linéaire en D.

### Q19
> [!INDICATION]
> Quel composant en série bloque la composante continue et laisse passer les variations ? Quel circuit actif peut réaliser un gain de $-1$ ?

#### Solution
- Élimination de la composante continue par un **filtre RC passe-haut** avec un condensateur en série, une résistance entre la sortie et la masse et la tension de sortie prise aux bornes de la résistance. On choisit $RC$ grand devant la durée du passage pour peu déformer l'impulsion.
- inversion par un **AOP en montage inverseur** (gain $-1$, deux résistances égales).

### Q20
> [!INDICATION]
> Lire la figure 6 : le signal est nul avant t₀ et après t₃, maximal entre t₁ et t₂. Que se passe-t-il pendant [t₁, t₂] ? Pendant [t₀, t₁] ?

> [!INDICATION]
> Repérer le moment où le bas de la goutte rencontre le haut du faisceau et celui où il atteint le bas du faisceau. Quelle distance a-t-il parcourue ?

#### Solution
Entre $t_1$ et $t_2$ la goutte est entièrement dans le faisceau : elle parcourt $h - D$ ; pendant l'entrée $[t_0,t_1]$ elle parcourt $D$. On a $v(t_2 - t_0) = h$ :
$$v = \frac{1{,}0\times10^{-2}}{(2{,}8-1{,}3)\times10^{-3}}$$
$$\boxed{v \approx 6{,}7\ \mathrm{m/s}}$$
(Cohérence : $D = v(t_1-t_0) \approx 2{,}0$ mm et $v(t_3-t_0) = h+D = 12$ mm.)

### Q21
> [!INDICATION]
> Quelle tension obtient-on juste avant la racine carrée ? Comparer la surface projetée de la goutte à la section du faisceau.

#### Solution
Après suppression de $kI_0$ et inversion, la tension vaut $kI(t)$. On a donc $s(t)=\sqrt{kI(t)}$. Pour un faisceau uniformément éclairé et une goutte entièrement dans le faisceau, la fraction occultée est le rapport de l'aire projetée $\pi D^2/4$ à la section $hl$ du faisceau.
$$I_{max} = I_0\frac{\pi D^2}{4hl}$$
$$s_{max} = \sqrt{\frac{\pi k I_0}{4hl}}\,D$$
$$\boxed{s_{max} = K'D}$$
$$K' = \sqrt{\frac{\pi k I_0}{4hl}}$$

> [!METHODE]
> C'est le passage à la racine carrée qui rend le signal proportionnel à D et non à D² : l'occultation est une grandeur surfacique.

### Q22
> [!INDICATION]
> Quelles informations indépendantes peut-on tirer de la durée et de l'amplitude du signal optique ? Quelle hypothèse sur la vitesse fait-on pour interpréter un impact ?

#### Solution
Le disdromètre optique est **non intrusif** et mesure **simultanément la vitesse et le diamètre** grâce aux temps de passage et à l'amplitude du signal. Ces deux mesures sont indépendantes de la loi de chute supposée pour le modèle à impact.

## Partie VI — Théorie géométrique de l'arc-en-ciel

Cette partie explique l'arc-en-ciel principal par l'optique géométrique dans une goutte sphérique. **Rappel de cours** : lois de Descartes ($\sin i = n\sin r$) ; déviation à chaque interface (réfraction : $i-r$ ; réflexion interne : $\pi - 2r$) ; un extremum de la déviation totale produit une accumulation de rayons (caustique).

### Q23
> [!INDICATION]
> Énoncer les deux lois de Descartes de la réfraction et les appliquer à l'interface air/eau ($n_{air}=1$).

#### Solution
(1) Le rayon réfracté est dans le plan d'incidence ; (2) $n_1\sin i_1 = n_2\sin i_2$. Ici :
$$\boxed{\sin i = n\sin r}$$

### Q24
> [!INDICATION]
> Compter les déviations : réfraction à l'entrée, réflexion à l'intérieur, réfraction à la sortie. Quelle est la déviation d'une réflexion interne sur une sphère ?

#### Solution
Chaque corde intérieure fait le même angle avec les rayons de la sphère à ses extrémités, car ils forment un triangle isocèle avec cette corde. La loi de la réflexion conserve cet angle $r$, puis la réfraction à la sortie redonne l'angle $i$.

Déviations : $i-r$ (entrée), $\pi-2r$ (réflexion interne), $i-r$ (sortie). Avec la convention de l'énoncé :
$$\Delta = 2(i-r) + (\pi-2r)$$
$$\boxed{\Delta = \pi - 4r + 2i}$$
$$\Delta(x) = \pi + 2\arcsin x - 4\arcsin\frac{x}{n}$$

### Q25
> [!INDICATION]
> Dériver $\Delta(x)$ avec la formule donnée pour $\arcsin$. Une fois le point stationnaire trouvé, étudier le signe de la dérivée de part et d'autre.

#### Solution
$$\frac{d\Delta}{dx} = \frac{2}{\sqrt{1-x^2}} - \frac{4}{n\sqrt{1-x^2/n^2}}$$
L'annulation de cette dérivée donne, après élévation au carré :
$$\frac{4}{1-x^2} = \frac{16}{n^2-x^2}$$
$$n^2 - x^2 = 4 - 4x^2$$
$$3x^2 = 4-n^2$$
$$\boxed{x_m = \sin i_m}$$
$$\sin i_m = \sqrt{\frac{4-n^2}{3}}$$
Pour l'eau, $1<n<2$. Sur $[0,1[$, les deux termes que l'on soustrait dans la dérivée sont positifs. Leur différence a donc le signe de la différence de leurs carrés, soit celui de $3x^2+n^2-4$. La dérivée passe du signe négatif au signe positif en $x_m$. C'est bien un **minimum**.

### Q26
> [!INDICATION]
> Que vaut $d\Delta/di$ au voisinage de l'extremum ? Que dire alors de l'ensemble des rayons émergents issus d'incidences voisines de $i_m$ ?

#### Solution
Sur la figure 8, quand $i$ passe de $50^\circ$ à $70^\circ$, la déviation reste comprise entre environ $137{,}5^\circ$ et $140^\circ$. La tangente est horizontale au minimum, vers $i_m=60^\circ$ à la précision du tracé.

Tout un intervalle d'incidences voisines de $i_m$ envoie donc de la lumière dans un petit intervalle angulaire autour de $\Delta_m$. Cette **accumulation de lumière** explique la luminosité de l'arc.

### Q27
> [!INDICATION]
> Appliquer les formules de Q25 et Q24 avec $n=1{,}343$ pour le violet et $n=1{,}330$ pour le rouge. Garder la précision de $x_m$, de $i_m$ et de $r_m$ jusqu'au calcul de la déviation en degrés.

#### Solution
On calcule $i_m=\arcsin x_m$ et $r_m=\arcsin(x_m/n)$, puis $\Delta_m=180^\circ+2i_m-4r_m$ sans arrondir les valeurs intermédiaires.

- Violet ($\lambda=400$ nm, $n=1{,}343$) avec $i_m\simeq58{,}83^\circ$ et $r_m\simeq39{,}58^\circ$.

$$\boxed{x_m\simeq0{,}856\quad\text{et}\quad\Delta_m\simeq139{,}4^\circ}$$

- Rouge ($\lambda=700$ nm, $n=1{,}330$) avec $i_m\simeq59{,}58^\circ$ et $r_m\simeq40{,}42^\circ$.

$$\boxed{x_m\simeq0{,}862\quad\text{et}\quad\Delta_m\simeq137{,}5^\circ}$$

### Q28
> [!INDICATION]
> Placer l'œil du côté du Soleil. Distinguer la direction de propagation de la lumière reçue et la direction dans laquelle l'observateur regarde la goutte. Comment passe-t-on de la déviation au rayon angulaire de l'arc ?

#### Solution
Le Soleil est dans le dos de l'observateur. La direction de propagation du rayon émergent fait l'angle $\Delta_m$ avec celle du rayon incident. Pour regarder la goutte, l'œil vise dans le sens opposé au rayon émergent. Le rayon angulaire de l'arc autour du point antisolaire vaut donc $180^\circ-\Delta_m$.

```text
Soleil                         Rideau de pluie
  ──────────────────────────────→● rouge
                               ↙ │
                             ╱   │
                           ╱     │
  ───────────────────────╳──────→● bleu
                       ╱      ↙  │
                     ╱     ╱     │
                   ↙    ╱        │
                 ╱   ↙           │
               ╱  ╱              │
             ╱ ╱                 │
           ╱╱                    │
  Œil    ○·······················→ direction antisolaire
```

Le schéma exagère la séparation des couleurs. D'après Q27, le rayon angulaire vaut $42{,}5^\circ$ pour le rouge et $40{,}6^\circ$ pour le violet. Le bleu, d'indice intermédiaire, se situe entre les deux. **Le rouge est à l'extérieur de l'arc et le bleu plus à l'intérieur.**

## Partie VII — Théorie ondulatoire de l'arc-en-ciel

Cette partie justifie les arcs surnuméraires par les interférences de deux rayons émergents parallèles. **Rappel de cours**. L'œil mesure une intensité moyenne. Le terme d'interférence dépend de la variation du déphasage pendant la durée de réponse du détecteur. Des rayons parallèles sont focalisés dans le plan focal image d'une lentille convergente.

### Q29
> [!INDICATION]
> a) ω = 2πc/λ avec λ entre 400 et 700 nm. b) Quelle est la durée de réponse de l'œil (persistance rétinienne) ? c) Développer ⟨s²⟩ avec s = s₁+s₂ et la formule du cosinus produit ; quels termes ont une moyenne nulle ?

> [!INDICATION]
> d) Lorsque les phases initiales sont égales, isoler dans le déphasage le facteur $2\pi/\lambda$. Quelle longueur multiplie ce facteur ?

#### Solution
a) $\omega = 2\pi c/\lambda \in [2{,}7\times10^{15}; 4{,}7\times10^{15}]$ rad/s, soit quelques $10^{15}\ \mathrm{rad/s}$.

b) La moyenne est calculée sur la durée de réponse de l'œil, $\tau \approx 0{,}1$ s (persistance rétinienne), très grande devant $2\pi/\omega \sim 10^{-15}$ s.

c) Posons $A_j=\omega_j t-k_j x_j+\varphi_j$. En développant le carré de $s_1+s_2$ et en utilisant la moyenne de $\cos^2$ sur un grand nombre de périodes, on obtient
$$\boxed{I(P)=I_1+I_2+I_{12}(P)}$$
avec $I_j=Ka_j^2/2$ et
$$I_{12}(P)=Ka_1a_2\left\langle\cos(A_1+A_2)+\cos(A_1-A_2)\right\rangle_\tau.$$
Le terme à la pulsation $\omega_1+\omega_2$ est négligeable en moyenne. Pour l'autre terme, posons $\Delta\omega=\omega_1-\omega_2$ et notons $\psi$ le déphasage $A_1-A_2$ au milieu de la durée d'observation. En intégrant le cosinus sur cet intervalle, il vient
$$
\frac{1}{\tau}\int_{-\tau/2}^{\tau/2}\cos(\psi+\Delta\omega\,u)\,du
=\cos\psi\,\frac{\sin(\Delta\omega\,\tau/2)}{\Delta\omega\,\tau/2}.
$$
Le quotient de sinus par son argument vaut 1 par continuité à pulsations égales. Si $|\Delta\omega|\tau\gg1$, le terme croisé devient négligeable. Des interférences bien visibles demandent des ondes cohérentes, de déphasage constant ou très lentement variable pendant la mesure.

Pour $\omega_1=\omega_2$ et les phases initiales constantes du sujet,
$$I_{12}(P)=Ka_1a_2\cos\!\big(k(x_2-x_1)+\varphi_1-\varphi_2\big).$$
Même alors, le terme croisé s’annule en $P$ si une amplitude est nulle ou si le déphasage vaut $\pi/2$ modulo $\pi$.

d) Avec $\omega_1=\omega_2=\omega$, $\varphi_1=\varphi_2$ et $k = 2\pi n/\lambda$, le cosinus est pair et $Ka_1a_2=2\sqrt{I_1I_2}$ pour des amplitudes positives. On pose $\delta(P)=n(x_1-x_2)$ et on obtient
$$I_{12} = 2\sqrt{I_1I_2}\cos\left(\frac{2\pi\,\delta(P)}{\lambda}\right)$$
$$\boxed{I(P) = I_1+I_2+2\sqrt{I_1I_2}\cos\left(\frac{2\pi\delta(P)}{\lambda}\right)}$$

### Q30
> [!INDICATION]
> Repérer les valeurs de la différence de marche qui donnent un maximum, puis un minimum. Que suggère le contraste des premières franges de la photo 5 ?

#### Solution
À intensités fixées, $I(\delta)$ est une sinusoïde de période $\lambda$, centrée sur $I_1+I_2$. Elle atteint ses maxima pour $\delta=m\lambda$ et ses minima pour $\delta=(m+1/2)\lambda$, avec $m\in\mathbb Z$.

```text
             I
             ↑
       I_max ●──╮             ╭──●──╮             ╭──●
             │   ╲           ╱       ╲           ╱
     I₁ + I₂ ├····╲·········╱·········╲·········╱····
             │     ╲       ╱           ╲       ╱
       I_min │      ╰──●──╯             ╰──●──╯
             └─────────┬─────────┬─────────┬─────────┬──→ δ
             0        λ/2        λ       3λ/2       2λ
```

D'après Q29d, $I_{max}=(\sqrt{I_1}+\sqrt{I_2})^2$ et $I_{min}=(\sqrt{I_1}-\sqrt{I_2})^2$. Les premières franges de la photo 5 sont très contrastées, donc **les deux intensités sont voisines**. Un minimum nul impliquerait $I_1=I_2$. La photographie seule ne permet pas de trancher l'égalité exacte.

### Q31
> [!INDICATION]
> Dans quel plan une lentille convergente forme-t-elle l'image d'un faisceau de rayons parallèles ?

#### Solution
Ils interfèrent **à l'infini** : dans le plan focal d'une lentille convergente, en pratique **sur la rétine de l'œil** (le cristallin focalise les rayons parallèles).

### Q32
> [!INDICATION]
> Relier deux franges claires consécutives à deux ordres d'interférence successifs. Quelle variation de $\delta/D$ faut-il produire en changeant de direction ?

#### Solution
$$\boxed{D[\cos i_2 - \cos i_1 - 2n(\cos r_2 - \cos r_1)] = m\lambda, \ m\in\mathbb{Z}}$$
Écrivons $\delta=D f(\theta)$, où $\theta$ repère la direction d'observation. Entre deux franges claires consécutives, $f$ varie en valeur absolue de $\lambda/D$. Pour une même direction où $f'(\theta)\ne 0$, on obtient localement
$$|\Delta\theta|\simeq\frac{\lambda}{D\,|f'(\theta)|}.$$
**Les petites gouttes donnent les franges les plus espacées.** L'espacement n'est pas uniforme puisque la pente de $f$ dépend de la direction.

### Q33
> [!INDICATION]
> Calculer $r_1$ et $r_2$ par la loi de Descartes, puis isoler le coefficient $B$ de $D$ dans la différence de marche. Quelle est la valeur de $\delta$ pour l'ordre $-2$ ?

#### Solution
D'après la loi de Descartes, $r_j=\arcsin(\sin i_j/n)$.

Pour $i_1=50{,}13^\circ$, $i_2=67{,}98^\circ$ et $n=1{,}330$, on trouve $r_1\simeq35{,}24461^\circ$ et $r_2\simeq44{,}18939^\circ$.

On pose $\delta=BD$. En conservant toute la précision des angles dans le calcul,
$$
\begin{aligned}
B&=\cos i_2-\cos i_1-2n(\cos r_2-\cos r_1)\\
 &\simeq -0{,}266117638+0{,}265085440\\
 &\simeq -1{,}03220\times10^{-3}.
\end{aligned}
$$
La frange claire d'ordre $-2$ vérifie $BD=-2\lambda$. Pour $\lambda=700$ nm,
$$D=\frac{-2\times700\times10^{-9}}{-1{,}03220\times10^{-3}}\ \mathrm{m}.$$
$$\boxed{D\simeq1{,}36\ \mathrm{mm}}$$

Le parallélisme est approché dans les données. Avec les angles fournis, Q24 donne des déviations de $139{,}28^\circ$ et $139{,}20^\circ$. Le calcul conserve ces incidences et admet le parallélisme demandé.

> [!PIEGE]
> Les deux termes de $B$ sont proches en valeur absolue et de signes opposés. Garder les angles en mémoire dans la calculatrice et n'arrondir qu'après la soustraction.

## Partie VIII — Valorisation des eaux de pluie par électrolyse en ligne

Dernière partie, l'électrolyse de l'eau pure puis d'une eau salée. **Rappel de cours**. L'oxydation a lieu à l'anode et la réduction à la cathode. Pour la réaction écrite dans le sens de l'électrolyse, on a $E^\circ_{cell}=E^\circ_{cathode}-E^\circ_{anode}$ et $\Delta_r G^\circ=-nFE^\circ_{cell}$. La constante d'équilibre vaut $K^\circ=\exp[-\Delta_r G^\circ/(RT)]$.

Les potentiels d'équilibre se calculent par la loi de Nernst, avec $RT\ln(10)/F\simeq0{,}06$ V à 298 K. Les surpotentiels seuils fournis s'ajoutent algébriquement à ces potentiels.

### Q34
> [!INDICATION]
> Dans l'eau pure, quelles espèces peuvent être oxydées à l'anode et réduites à la cathode (Pt inerte) ? Équilibrer les demi-réactions pour une unité stœchiométrique d'eau.

#### Solution
Anode (+) : $\mathrm{H_2O} \rightarrow \tfrac12\mathrm{O_2} + 2\mathrm{H^+} + 2e^-$ ; cathode (−) : $2\mathrm{H^+} + 2e^- \rightarrow \mathrm{H_2}$ ; bilan :
$$\boxed{\mathrm{H_2O(l)} \rightarrow \mathrm{H_2(g)} + \tfrac12\mathrm{O_2(g)}}$$

### Q35
> [!INDICATION]
> Combien d'électrons sont échangés pour une mole d'eau ? Relier l'enthalpie libre standard à la différence des potentiels standard, en respectant le sens de la réaction, puis à la constante d'équilibre.

#### Solution
Pour une mole d'eau, deux moles d'électrons sont échangées. Dans le sens de l'électrolyse, $E^\circ_{cell}=0-1{,}23=-1{,}23$ V.
$$\Delta_r G^\circ=-2F E^\circ_{cell}=237\,390\ \mathrm{J/mol}\simeq+237\ \mathrm{kJ/mol}.$$
Comme $\Delta_r G^\circ=-RT\ln K^\circ$, on trouve
$$K^\circ=\exp\left(-\frac{237\,390}{8{,}31\times 298}\right).$$
$$\boxed{K^\circ \approx 2{,}3\times10^{-42}}$$

### Q36
> [!INDICATION]
> Appliquer la loi de Hess, puis étudier le signe de la dérivée de $\ln K^\circ$ par rapport à la température.

#### Solution
Le dihydrogène et le dioxygène gazeux sont les corps simples de référence à 298 K. Leurs enthalpies standard de formation sont nulles. La loi de Hess donne
$$\Delta_r H^\circ=\Delta_f H^\circ(\mathrm{H_2})+\tfrac12\Delta_f H^\circ(\mathrm{O_2})-\Delta_f H^\circ(\mathrm{H_2O,l}).$$
$$\boxed{\Delta_r H^\circ=+285{,}5\ \mathrm{kJ/mol}}$$
La réaction est endothermique. La relation de van ’t Hoff, $d\ln K^\circ/dT=\Delta_r H^\circ/(RT^2)>0$, montre que l'augmentation de température favorise l'électrolyse.

On peut aussi calculer $\Delta_r S^\circ=(\Delta_r H^\circ-\Delta_r G^\circ)/T\simeq161\ \mathrm{J\,mol^{-1}\,K^{-1}}$ à 298 K. En supposant l'enthalpie et l'entropie standard de réaction constantes, $\Delta_r G^\circ=\Delta_r H^\circ-T\Delta_r S^\circ$ et donc $U_{min}=\Delta_r G^\circ/(2F)$ diminuent quand $T$ augmente. Une **température élevée** est préférable.

### Q37
> [!INDICATION]
> Repérer la borne de potentiel le plus élevé grâce à la flèche de $U$. Utiliser les demi-équations de Q34 pour orienter le mouvement des électrons dans chacun des fils. Quelles particules transportent le courant dans la solution ?

#### Solution
La flèche de $U$ pointe vers la gauche sur la figure 10. La borne positive alimente donc l'anode à gauche et la borne négative est reliée à la cathode à droite.

```text
                          ← U
             ┌───── (+ générateur −) ─────┐
             │                            │
       I ↓   │   ↑ e⁻              e⁻ ↓   │   ↑ I
             │                            │
        O₂ ↑ │                            │ ↑ H₂
       │  anode (+)      I →       cathode (−)  │
       │     │          H⁺ →              │     │
       │     │          ← OH⁻             │     │
       └────────────────────────────────────────┘
```

Les électrons vont de l'anode à la borne positive et de la borne négative à la cathode. Le courant circule en sens inverse dans chaque fil. Dans la solution, les cations se dirigent vers la cathode et les anions vers l'anode.

### Q38
> [!INDICATION]
> Écrire les deux potentiels d'équilibre pour des gaz à 1 bar. Que deviennent les termes en pH dans leur différence ?

#### Solution
Pour des pressions de gaz de 1 bar, la loi de Nernst à 298 K donne, en volts,
$$E(\mathrm{O_2/H_2O})=1{,}23-0{,}06\,\mathrm{pH},$$
$$E(\mathrm{H^+/H_2})=-0{,}06\,\mathrm{pH}.$$
Au démarrage, le pH est le même aux deux électrodes. Les deux corrections se compensent dans la tension réversible.
$$U_{min} = E(\mathrm{O_2/H_2O}) - E(\mathrm{H^+/H_2})$$
$$\boxed{U_{min} = 1{,}23\ \mathrm{V}}$$

### Q39
> [!INDICATION]
> Relier le signe du courant à la nature de la réaction. Additionner à chaque potentiel d'équilibre le surpotentiel seuil correspondant, en conservant son signe.

#### Solution
Sur la figure 11, la branche de courant négatif correspond à la réduction des ions $\mathrm{H^+}$ du couple $\mathrm{H^+/H_2}$ à la cathode et la branche de courant positif à l'oxydation de l'eau du couple $\mathrm{O_2/H_2O}$ à l'anode. Les repères $0$ et $1{,}23$ V sont les potentiels standard.

Les surpotentiels seuils déplacent le potentiel de l'anode de $+0{,}77$ V et celui de la cathode de $-0{,}07$ V. À pH commun, les termes en pH de Q38 s'éliminent encore.
$$U_{cin} = (1{,}23 + 0{,}77) - (0 - 0{,}07)$$
$$\boxed{U_{cin} = 2{,}07\ \mathrm{V}}$$

### Q40
> [!INDICATION]
> Quelle est la concentration en ions de l'eau pure à 298 K ? Que devient la résistance de la solution, et donc le courant sous une tension à peine supérieure au seuil ?

#### Solution
À 298 K, l'eau pure contient très peu d'ions, $[\mathrm{H^+}]=[\mathrm{OH^-}]=10^{-7}\ \mathrm{mol/L}$. Sa conductivité est donc très faible et la résistance $R$ de la solution très grande. Pour une tension imposée juste au-dessus du seuil, la chute ohmique $RI$ ne peut dépasser $U-U_{cin}$, d'où un courant **extrêmement faible**.

### Q41
> [!INDICATION]
> Déduire la concentration molaire du sel de sa concentration massique. Utiliser la loi de Nernst avant d'appliquer les surpotentiels. Quel rôle joue le pH dans la comparaison des deux oxydations possibles ?

#### Solution
L'ajout de NaCl apporte des ions $\mathrm{Na^+}$ et $\mathrm{Cl^-}$ de même concentration initiale. Avec $M(\mathrm{NaCl})=58{,}5\ \mathrm{g/mol}$,
$$c=\frac{0{,}100\ \mathrm{g/L}}{58{,}5\ \mathrm{g/mol}}\simeq1{,}71\times10^{-3}\ \mathrm{mol/L}.$$

**À la cathode**, le couple $\mathrm{Na^+/Na}$ a un potentiel d'équilibre $-2{,}71+0{,}06\log_{10}(c/c^\circ)\simeq-2{,}88$ V, avec $c^\circ=1\ \mathrm{mol/L}$. La réduction de l'eau en dihydrogène reste donc privilégiée, son seuil valant $-0{,}06\,\mathrm{pH}-0{,}07$ V.

**À l'anode**, l'oxydation des chlorures concurrence celle de l'eau. Pour les pressions de gaz de 1 bar, la loi de Nernst et les surpotentiels sur platine donnent les seuils suivants, en volts.
$$
\begin{aligned}
E_{a,\mathrm{Cl_2}}&=1{,}36-0{,}06\log_{10}(c/c^\circ)+0{,}08\\
&\simeq 1{,}61,\\
E_{a,\mathrm{O_2}}&=1{,}23-0{,}06\,\mathrm{pH}+0{,}77\\
&=2{,}00-0{,}06\,\mathrm{pH}.
\end{aligned}
$$

Le pH local de l'eau de pluie n'est pas donné. À pH 7, le seuil du dioxygène est de $1{,}58$ V, légèrement inférieur à celui du dichlore. À la concentration initiale, l'ordre s'inverse pour un pH inférieur à environ $6{,}6$. Les deux oxydations peuvent coexister si les deux seuils sont dépassés.

Dans le cas de la **production de dichlore envisagée par le sujet**, seule la réaction anodique change. La réduction cathodique de Q34 s'écrit ici avec l'eau et les ions hydroxyde.

- Anode $\displaystyle 2\mathrm{Cl^-}\rightarrow\mathrm{Cl_2}+2e^-$.
- Cathode $\displaystyle 2\mathrm{H_2O}+2e^-\rightarrow\mathrm{H_2}+2\mathrm{OH^-}$.

En additionnant les deux demi-équations, on obtient
$$\boxed{2\mathrm{Cl^-} + 2\mathrm{H_2O} \rightarrow \mathrm{Cl_2(g)} + \mathrm{H_2(g)} + 2\mathrm{OH^-}}$$

### Q42
> [!INDICATION]
> Pour chaque mole de chlorure oxydée, combien de moles d'électrons l'anode libère-t-elle ? Comparer la charge nécessaire par mètre cube à celle que délivre le générateur en une heure.

#### Solution
On suppose que tous les ions chlorure ajoutés sont oxydés et que la totalité du courant sert à l'oxydation des chlorures à l'anode. D'après Q41, chaque ion chlorure libère un électron. La charge nécessaire par unité de volume est donc, avec $c=100/58{,}5\simeq1{,}71\ \mathrm{mol/m^3}$,
$$\frac{Q}{V}=Fc\simeq1{,}65\times10^5\ \mathrm{C/m^3}.$$
En une heure, $Q=I\Delta t=10\times3600=3{,}6\times10^4$ C. Le volume correspondant est $V=Q/(Fc)\simeq0{,}218\ \mathrm{m^3}$, soit un débit théorique
$$\boxed{\frac{V}{\Delta t}\simeq0{,}22\ \mathrm{m^3/h}\simeq220\ \mathrm{L/h}}.$$
Le débit réel dépend de la fraction de chlorure à convertir et du rendement faradique de production du dichlore.

### Q43
> [!INDICATION]
> Équilibrer l'équation avec les deux acides indiqués. Comparer ensuite le nombre d'oxydation du chlore dans le réactif et dans chacun des produits.

#### Solution
$$\boxed{\mathrm{Cl_2 + H_2O \rightarrow HClO + HCl}}$$
Cl passe de 0 à $+1$ (HClO) et $-1$ (HCl) : c'est une **réaction d'oxydo-réduction** (dismutation), pas une réaction acido-basique.

#### Compléments de cours — arc-en-ciel et interférences (parties VI–VII)

**Déviation dans une goutte sphérique.** Pour un rayon subissant $p\ge1$ réflexions internes, la déviation totale vaut $\Delta = 2(i-r) + p(\pi - 2r)$ ; l'arc-en-ciel principal correspond à $p = 1$. En dérivant par rapport à $x=\sin i$ comme en Q25, on trouve $\Delta'(x)=2/\sqrt{1-x^2}-2(p+1)/\sqrt{n^2-x^2}$.

L'extremum de $\Delta$ est atteint pour $\sin^2 i_m = \dfrac{(p+1)^2 - n^2}{(p+1)^2 - 1}$, ce qui redonne $\sin i_m = \sqrt{(4-n^2)/3}$ pour $p = 1$ : au voisinage de $i_m$, l'énergie se concentre (caustique), ce qui explique la luminosité de l'arc.

Pour l’arc principal, l'observateur voit l'arc sous le rayon angulaire $180^\circ - \Delta_m \approx 42^\circ$ autour du point antisolaire ; la dispersion ($n$ décroît du violet au rouge) place le rouge à l'extérieur.

**Interférences de deux ondes lumineuses.** Pour observer des franges stables, le déphasage doit rester pratiquement constant pendant la durée de détection. Dans le cas de Q29d, les phases initiales sont égales. L'intensité résultante vaut $I=I_1+I_2+2\sqrt{I_1I_2}\cos(2\pi\delta/\lambda)$, où $\delta$ est la différence des chemins optiques.

À partir des extrema de Q30, le contraste vaut $V=(I_{max}-I_{min})/(I_{max}+I_{min})=2\sqrt{I_1I_2}/(I_1+I_2)$. Il vaut 1 pour deux intensités égales et non nulles. Pour les arcs surnuméraires, deux rayons émergents parallèles interfèrent à l'infini. À direction donnée, la différence de marche est proportionnelle au diamètre, ce qui explique l'espacement plus grand des franges des petites gouttes.

## Bilan

**Méthodes à retenir** :

- **Mécanique du point** : vitesse limite = annulation de la résultante des forces (équilibre entre poids et traînée quadratique) → $v_{lim} = K\sqrt{D}$ ; validité du modèle limitée aux tailles intermédiaires (Q1–Q4).
- **Oscillateur amorti forcé** : équation canonique, régime critique $\beta = \gamma^2/4$, réponse la plus rapide sans oscillation ; créneau de force de durée $\tau = \xi D/v_{lim}$ ; si $\gamma\tau \gg 1$, amplitude $\approx F_0/k \propto D^3$ (Q5–Q8).
- **Électrostatique** : symétries/invariances → direction du champ ; théorème de Gauss sur un cylindre à cheval sur un plan infini chargé ($|E| = \sigma/(2\varepsilon_0)$) ; condensateur plan ($|E| = Q/(\varepsilon S)$) ; capteur piézoélectrique : $u \propto F \propto D^3$ (Q9–Q12).
- **Comptage et intensité de pluie** : débit surfacique de gouttes $Nv$ ; cylindre balayé $S v \tau$ ; Marshall-Palmer : $\langle D\rangle = D_0$, $S_{max} = 1/(\xi n_0 D_0^2)$ ; $R = \int n v \pi D^3/6\, dD$ ; depuis un histogramme, $R \approx \frac{\pi}{6ST}\sum N_i D_i^3$ (Q13–Q18).
- **Traitement du signal optique** : passe-haut (condensateur) → inversion (AOP inverseur) → racine carrée ; intervalle $t_2-t_0$ pour traverser l'épaisseur $h$ ↔ vitesse ($v = h/(t_2-t_0)$), amplitude ↔ diamètre ($s_{max} = K'D$) (Q19–Q22).
- **Optique géométrique de l'arc-en-ciel** : $\Delta = \pi - 4r + 2i$, extremum en $\sin i_m = \sqrt{(4-n^2)/3}$, accumulation de lumière vers $\Delta_m$ ; $\Delta_m$ violet ≈ 139,4° > rouge ≈ 137,5° → rouge à l'extérieur de l'arc (Q23–Q28).
- **Interférences**. Le déphasage doit rester stable à l'échelle de la détection. Pour deux ondes synchrones de même phase initiale, $I=I_1+I_2+2\sqrt{I_1I_2}\cos(2\pi\delta/\lambda)$ et $\delta=n(x_1-x_2)$. Les rayons parallèles interfèrent à l'infini. Les franges claires vérifient $\delta=m\lambda$ et sont plus espacées pour les petites gouttes (Q29–Q33).
- **Électrochimie** : électrolyse de l'eau $\mathrm{H_2O} \rightarrow \mathrm{H_2} + \tfrac12\mathrm{O_2}$, $\Delta_r G^\circ \approx +237$ kJ/mol, $K^\circ \approx 2{,}3\times10^{-42}$, $U_{min} = 1{,}23$ V, $U_{cin} = 2{,}07$ V avec les surtensions Pt.
  En présence de NaCl, la concurrence entre les oxydations de l'eau et des chlorures dépend du pH et de la concentration en chlorure. Le débit théorique de Q42 vaut environ 0,22 m³/h à 10 A. La réaction $\mathrm{Cl_2 + H_2O \rightarrow HClO + HCl}$ est une dismutation (redox) (Q34–Q43).

**Pré-requis à revoir** : seconde loi de Newton et régimes permanents, oscillateur du second ordre (formes canoniques, régime critique), théorème de Gauss et condensateur plan, lois de Descartes et déviation, interférences à deux ondes (cohérence, différence de marche), thermodynamique et cinétique électrochimiques (Nernst, surtensions).

**Questions classiques transposables** : Q3 (vitesse limite avec traînée quadratique), Q8 (réponse à un créneau, régime critique), Q10 (champ d'un plan infini par Gauss), Q14–Q15 (moyenne d'une distribution exponentielle, surface maximale), Q17 (intensité de pluie), Q20–Q21 (disdromètre optique), Q24–Q27 (arc-en-ciel, extremum de déviation), Q29–Q32 (interférences), Q35–Q39 (électrolyse : $K^\circ$, $U_{min}$, surtensions).

**Grandeurs numériques de référence du sujet** (à vérifier dans vos calculs)

- Chute et impact, $K \approx 145\ \mathrm{m^{1/2}\,s^{-1}}$ ; $v_{lim}$ = 4,6 / 7,9 / 10,2 m/s pour 1 / 3 / 5 mm ; $\tau(2{,}5\ \mathrm{mm}) \approx 0{,}22$ ms ; $\alpha = 3$.
- Surface et intensité de pluie, $S_{max} \approx 85\ \mathrm{cm^2}$ ; $R \approx 5{,}1\times10^3$ mm/h.
- Disdromètre optique, $v \approx 6{,}7$ m/s et $D \approx 2$ mm.
- Arc-en-ciel, $\Delta_m$ = 139,4° (violet) / 137,5° (rouge) ; $D \approx 1{,}36$ mm (Q33).
- Électrolyse, $K^\circ \approx 2{,}3\times10^{-42}$ ; $U_{min} = 1{,}23$ V ; $U_{cin} = 2{,}07$ V ; $V/\Delta t \approx 0{,}22\ \mathrm{m^3/h}$.
