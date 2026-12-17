# ENS MP — Physique MPI 2009 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve commune aux ENS de Paris, Lyon et Cachan dure cinq heures. La calculatrice est autorisée. Les 68 questions d’« Ouverture à la physique des instabilités » sont réparties en trois problèmes indépendants.

- **Q1 à Q19**. Un circuit LC montre comment la modulation d’un paramètre peut injecter de l’énergie. Le même mécanisme, appliqué à l’encensoir de Saint-Jacques de Compostelle, mène à l’équation de Mathieu et à un diagramme de stabilité avec et sans frottement.
- **Q20 à Q46**. Le bilan local d’un filament chauffé par effet Joule mène à un profil diffusif et à une production d’entropie. Lorsque la résistivité dépend de la température, sa courbe permet de compter les états stationnaires et de prévoir une hystérésis.
- **Q47 à Q68**. Le saut de pression de Laplace et la condition d’équilibre des phases donnent la relation de Gibbs-Thomson. Le bilan de chaleur latente fixe ensuite le profil stationnaire, puis une relation de dispersion décrit sa stabilité.

Les débuts de partie donnent des points d’entrée indépendants. Les Q1 à Q3, Q7 à Q9, Q20 à Q22 et Q47 à Q51 demandent surtout des lois de base et une convention de signe soignée. Réserver du temps aux bilans de Q23 et Q53, qui servent plusieurs fois, puis aux diagrammes de Q12, Q19 et Q40 à Q44. Les Q63 à Q68 repartent d’une relation de dispersion donnée et restent accessibles après un blocage sur la construction du profil.

Pour travailler avec ce corrigé, essayer le calcul ou le tracé avant d’ouvrir une indication. Pour les questions de stabilité, écrire à chaque fois l’état de référence, la perturbation étudiée et le signe qui traduit sa croissance.

## Première partie — Étude d’une instabilité paramétrique

## I. Origine physique de l’instabilité

Le circuit LC sert à identifier les phases favorables à l’apport d’énergie. **Rappel de cours.** À capacité constante, la somme de l’énergie électrique du condensateur et de l’énergie magnétique de la bobine se conserve en l’absence de résistance. Quand la capacité est modifiée par une action mécanique, il faut inclure le travail de cette action dans le bilan. Sur un saut très bref, la charge et le courant sont continus, tandis que la tension du condensateur peut changer.

## A. Approche qualitative

### Q1

> [!INDICATION]
> Exprimer la capacité du condensateur plan en fonction de l’écartement. Choisir ensuite la forme de l’énergie qui utilise la grandeur conservée pendant le déplacement.

#### Solution

Pour le condensateur plan, $C(e)=\varepsilon_0 S/e=C_0 e_0/e$. À charge fixée, son énergie vaut

$$\mathcal U_{\rm el}(e,q)=\frac{q^2}{2 C_0}\frac{e}{e_0}$$

La variation lors de l’écartement des armatures de $e_{\min}=e_0(1-\epsilon)$ à $e_{\max}=e_0(1+\epsilon)$ est donc

$$\boxed{\Delta\mathcal U_{\rm el}=\frac{\epsilon q(t)^2}{C_0}}$$

> [!PIEGE]
> Dans un condensateur isolé pendant la commutation, choisir $q$ comme variable. La tension peut sauter car la relation entre la charge et la tension dépend de la capacité.

### Q2

> [!INDICATION]
> Se demander où est stockée l’énergie du circuit LC à un instant où la charge du condensateur s’annule.

#### Solution

**La variation est nulle pour $q(t)=0$.** L’énergie électrostatique est nulle avant et après le saut. Le courant dans la bobine est continu pendant la commutation, donc l’énergie magnétique est également inchangée.

### Q3

> [!INDICATION]
> Comparer l’énergie avant et après une descente du créneau. Entre deux commutations, s’appuyer sur la conservation de l’énergie du circuit idéal.

#### Solution

Un rapprochement à charge fixée fait diminuer l’énergie de $\epsilon q^2/C_0$ en valeur absolue, sauf à charge nulle. En synchronisant l’étape CD avec un zéro de $q$, on peut revenir à $e_{\min}$ **sans rendre l’énergie acquise à l’écartement AB**. Cet écartement a lieu en un extremum de $q$, où l’apport est maximal pour l’oscillation considérée.

### Q4

> [!INDICATION]
> Repérer sur la figure les sauts de l’écartement. Placer ensuite les instants où toute l’énergie est électrostatique et ceux où elle est magnétique.

> [!INDICATION]
> Sur un palier de capacité constante, déterminer la forme temporelle de l’énergie à partir de la forme sinusoïdale de la charge.

#### Solution

Soit $E_n$ l’énergie juste avant le $n$-ième écartement. Le courant étant nul à l’extremum de charge, l’énergie est alors entièrement électrostatique et le saut la multiplie par

$$R=\frac{1+\epsilon}{1-\epsilon}$$

La décharge entre B et C convertit $R E_n$ en énergie magnétique. Au retour CD, $\mathcal U_{\rm el}$ reste nulle. Pendant DE l’énergie revient intégralement au condensateur, si bien que $E_{n+1}=R E_n$. On obtient, **à chaque extremum, une crête rehaussée par un saut vertical**, suivie d’une descente jusqu’à zéro au milieu du créneau. Entre deux commutations, l’arc est un morceau de cosinus carré ou de sinus carré. En notant $t_B$ l’instant de AB et $t_D$ l’instant de CD, et en posant $\omega_\pm=\sqrt{(1\pm\epsilon)/(LC_0)}$, on trace

$$\mathcal U_{\rm el}(t)=R E_n\cos^2\!\bigl(\omega_+(t-t_B)\bigr)$$

entre B et C, puis

$$\mathcal U_{\rm el}(t)=R E_n\sin^2\!\bigl(\omega_-(t-t_D)\bigr)$$

entre D et E. Ainsi, sur la figure 1 b, les valeurs aux points A, B, C, D et E sont respectivement $E_n$, $R E_n$, $0$, $0$ et $R E_n$. Les crêtes suivent une enveloppe géométrique croissante.

> [!METHODE]
> Pour dessiner une énergie en présence de commutations, placer d’abord deux points au même instant de chaque commutation pour représenter les limites à gauche et à droite. Compléter ensuite chaque portion libre avec l’énergie du circuit sur ce palier.

### Q5

> [!INDICATION]
> Reporter les deux périodes demandées sur le chronogramme, en partant d’un extremum de charge. Examiner la phase de la charge aux fronts montant et descendant du créneau.

> [!INDICATION]
> À faible modulation, estimer la charge aux commutations en utilisant le tracé libre. Vérifier si les deux travaux d’un cycle se compensent au premier ordre.

#### Solution

Prolongeons d’abord le créneau à rapport cyclique $1/2$ de la figure 1, avec montée à un extremum initial de $q$. Pour repérer les commutations, on se sert de la période $T_0$ à l’ordre dominant en $\epsilon$.

| Période du créneau | Retour à $e_{\min}$ | Tracé de $\mathcal U_{\rm el}$ sur un créneau |
|---|---|---|
| $T_0$ | À $T_0/2$, sur une crête | Saut de $E_n$ à $R E_n$, puis un lobe de cette hauteur. Saut descendant à $E_n$, puis un lobe de hauteur $E_n$. Les deux sauts se compensent à cet ordre. |
| $3T_0/2$ | À $3T_0/4$, à un zéro de $\mathcal U_{\rm el}$ | Saut de $E_n$ à $R E_n$, un lobe complet et un demi-lobe descendant, raccord continu en zéro, puis un demi-lobe montant et un lobe complet. Les crêtes suivantes sont relevées d’un facteur $R$ par créneau. |

Si l’on impose au contraire que **tout retour ait lieu à un zéro de $q$**, on peut omettre des commutations pour espacer les montées de deux ou trois demi-périodes. Par exemple, on revient à $e_{\min}$ au premier zéro après la montée et on y demeure jusqu’à l’extremum sélectionné. Dans ce cas, pour les deux périodes, le tracé contient respectivement deux ou trois lobes entre deux sauts montants, l’énergie est continue au retour et $E_{n+1}=R E_n$. Les durées exactes entre extrema et zéros s’obtiennent avec $\omega_+$ et $\omega_-$, selon le plateau. La période seule ne fixe pas la phase du retour.

> [!METHODE]
> Dans la lecture synchronisée sur la charge, on peut calculer le temps exact entre deux montées espacées de $m$ demi-oscillations. Si le retour a lieu au premier zéro, on effectue un quart de période à $e_{\max}$, puis un nombre impair de quarts de période à $e_{\min}$. En notant $T_+$ et $T_-$ les périodes correspondantes, on obtient
>
> $$T_e=\frac{T_+}4+\frac{(2m-1)T_-}4$$
>
> Ce calcul montre comment le tracé à $T_0$ fixé se rattache au procédé réglé sur les passages de la charge.

## B. Mise en œuvre expérimentale

### Q6

> [!INDICATION]
> Orienter le courant de la sortie du multiplieur vers le condensateur. Relever les potentiels à ses deux extrémités et écrire la tension aux bornes de la bobine réelle.

> [!INDICATION]
> Éliminer le courant avec la loi du condensateur, puis utiliser la phase imposée de la tension excitatrice avant d’identifier les coefficients.

#### Solution

La sortie du multiplieur alimente la branche $(L,r)$ et le condensateur. L’entrée du multiplieur n’absorbe aucun courant. Avec $i=\dot q$ dirigé vers l’armature de potentiel $u=q/C$, la loi des mailles donne

$$L\ddot q+r\dot q+\frac{q}{C}=u_s$$

Or $u_s=-k U_e \cos(\omega_e t)q/C$. En identifiant les coefficients après division par $L$,

$$\boxed{\ddot q+2\lambda\omega_0\dot q+\omega_0^2\bigl(1+2f\cos(\omega_e t)\bigr)q=0}$$

Ici $\omega_0=1/\sqrt{LC}$, $\lambda=r/(2L\omega_0)$ et $f=k U_e/2$.

> [!PIEGE]
> Le symbole $i=0$ de la figure 2 désigne le courant absorbé par l’entrée idéale, repéré par sa flèche. Le courant du condensateur circule dans la branche de la bobine et le générateur d’excitation règle le gain du multiplieur.

## II. Instabilité paramétrique du grand encensoir de Saint-Jacques de Compostelle

Le déplacement de la suspension modifie la pesanteur effective dans son repère. **Rappels de cours.** Un repère en translation accélérée introduit une seule force d’inertie, opposée à son accélération. La projection tangentielle écarte la tension du fil. Pour tester la stabilité de l’équilibre bas, on garde le premier ordre en angle et le coefficient périodique dans son intégralité. Une modulation de ce coefficient peut amplifier une petite oscillation même en l’absence d’une force additive.

## A. Équation de Mathieu

### Q7

> [!INDICATION]
> Dans le référentiel de la suspension, ajouter la force d’inertie d’entraînement. Comparer sa direction à celle de la pesanteur.

#### Solution

Le référentiel $\mathcal R'$ est en translation d’accélération $\ddot h\,\vec e_z$. La force d’inertie d’entraînement est $-m\ddot h\,\vec e_z$.

Elle se combine avec le poids $mg_0\vec e_z$ en un champ effectif suivant $\vec e_z$, d’intensité algébrique $g(t)=g_0-\ddot h(t)$.

Comme $\ddot h=-\omega_e^2h$, on obtient

$$\boxed{g(t)=g_0+\omega_e^2h(t)}$$

La tension du fil est radiale. La projection tangentielle donne $\ell\ddot\theta=-g(t)\sin\theta$, équation d’un pendule dans ce champ.

### Q8

> [!INDICATION]
> Projeter la résultante sur la tangente à la trajectoire. Regrouper dans le coefficient de $\sin\theta$ un terme constant et un terme sinusoïdal.

#### Solution

En remplaçant $h(t)$ par $h_0\cos(\omega_e t)$ dans le résultat précédent,

$$\boxed{\ddot\theta+\omega_0^2\bigl(1+2f\cos(\omega_e t)\bigr)\sin\theta=0}$$

On identifie $\omega_0=\sqrt{g_0/\ell}$ et $f=h_0\omega_e^2/(2g_0)$, sans dimension.

### Q9

> [!INDICATION]
> Préciser la grandeur petite au démarrage. Développer la fonction non linéaire qui dépend de cette grandeur.

#### Solution

Au démarrage, $|\theta|\ll 1$, donc $\sin\theta=\theta+O(\theta^3)$. Au premier ordre,

$$\boxed{\ddot\theta+\omega_0^2\bigl(1+2f\cos(\omega_e t)\bigr)\theta=0}$$

## B. Diagramme de stabilité des solutions

### Q10

> [!INDICATION]
> Pour différencier l’essai, séparer l’enveloppe exponentielle de la partie sinusoïdale et développer le produit des deux cosinus.

> [!INDICATION]
> Passer si besoin à une combinaison de $\cos(\omega t)$ et $\sin(\omega t)$. Les deux coefficients doivent satisfaire un système homogène qui admet un vecteur non nul.

#### Solution

Avec $\omega=\omega_e/2$ et $\Omega=\omega/\omega_0$, écrivons $\theta=e^{\mu\omega_0 t}(a\cos\omega t+b\sin\omega t)$. Les produits trigonométriques se développent ainsi.

$$2\cos(2\omega t)\cos(\omega t)=\cos(3\omega t)+\cos(\omega t)$$

$$2\cos(2\omega t)\sin(\omega t)=\sin(3\omega t)-\sin(\omega t)$$

En éliminant la composante à $3\omega$, les coefficients de $\cos\omega t$ et $\sin\omega t$ donnent

$$
\begin{pmatrix}
1-\Omega^2+\mu^2+f & 2\mu\Omega \\
-2\mu\Omega & 1-\Omega^2+\mu^2-f
\end{pmatrix}
\begin{pmatrix}a\\ b\end{pmatrix}
=\begin{pmatrix}0\\0\end{pmatrix}
$$

Le déterminant doit s’annuler. En développant $(1-\Omega^2+\mu^2)^2-f^2+4\mu^2\Omega^2$, on obtient

$$\boxed{\mu^4+2(\Omega^2+1)\mu^2+(\Omega^2-1)^2-f^2=0}$$

> [!METHODE]
> L’exponentielle se factorise dans les deux conditions sur les quadratures. Les termes hors diagonale proviennent de la dérivation du produit de l’enveloppe et de la sinusoïde. Lorsque $\mu=0$, ils disparaissent dans le modèle idéal et les deux quadratures se découplent. Elles définissent les deux bords de la bande principale.

### Q11

> [!INDICATION]
> Traiter l’équation bicarrée comme un trinôme en $\mu^2$. Chercher à quelle condition l’une des deux racines permet un exposant réel strictement positif.

#### Solution

Les deux racines en $X=\mu^2$ sont

$$X_\pm=-(1+\Omega^2)\pm\sqrt{4\Omega^2+f^2}$$

$X_-$ est négative et seule $X_+$ peut être positive. Dans ce cas, $\mu=+\sqrt{X_+}$ donne une perturbation qui croît exponentiellement. Or $\sqrt{4\Omega^2+f^2}>1+\Omega^2$ équivaut à

$$\boxed{f^2>(1-\Omega^2)^2}$$

L’égalité correspond à l’exposant nul qui repère le seuil.

> [!METHODE]
> Pour visualiser la croissance à l’intérieur de la bande, poser $\epsilon=\Omega-1$. Si $f$ et $|\epsilon|$ sont petits du même ordre, le terme $\mu^4$ est d’ordre supérieur.
>
> Le coefficient de $\mu^2$ vaut environ $4$ et le désaccord au carré vaut environ $4\epsilon^2$.
>
> Au premier ordre, le taux sans dimension sur la branche croissante est
>
> $$\mu\simeq\frac12\sqrt{f^2-4\epsilon^2}$$
>
> Cette approximation donne à la fois le maximum à la résonance et l’annulation aux bords, à l’ordre considéré.

### Q12

> [!INDICATION]
> À abscisse fixée, comparer l’ordonnée $f$ au seuil. Pour tracer la frontière, traiter les deux côtés de la valeur où le seuil s’annule.

#### Solution

Dans le plan demandé, $\Omega$ est en abscisse et $f$ en ordonnée. Dans le demi-plan $f\geq 0$, la frontière est

$$\boxed{f_c(\Omega)=|1-\Omega^2|}$$

On trace l’arc $1-\Omega^2$ décroissant jusqu’au point $(1,0)$, puis l’arc $\Omega^2-1$ croissant. **L’intérieur de la langue d’instabilité est au-dessus de la frontière**. Sous la courbe, la troncature à la fondamentale ne donne pas de croissance exponentielle, et sur la courbe on est au seuil. Le calcul concerne le voisinage de $\Omega=1$ et les faibles $f$.

```text
f
↑       zone instable
│  ╲              ╱
│    ╲           ╱    f_c
│      ╲       ╱
│ stable ╲   ╱ stable
└──────────●──────────→ Ω
           1
```

### Q13

> [!INDICATION]
> Comparer le seuil sur l’axe de la résonance puis à distance de cet axe. Se rappeler que l’exposant positif décrit la croissance d’une perturbation déjà présente.

#### Solution

**À la résonance paramétrique $\omega_e=2\omega_0$, toute excitation non nulle rend l’équilibre instable** dans le modèle sans dissipation puisque $f_c(1)=0$. Pour $f\ll1$, le taux de croissance à cette pulsation vaut $\mu\omega_0\simeq f\omega_0/2$. Hors résonance, l’excitation doit dépasser $f_c(\Omega)=|1-\Omega^2|$. À fréquence fixée, dépasser davantage ce seuil augmente le taux de croissance, comme l’indique $X_+$.

### Q14

> [!INDICATION]
> Revenir à la définition de $\Omega$ à partir de la pulsation excitatrice. Linéariser le seuil en fonction du désaccord relatif, puis prendre la différence entre les deux bords de la bande.

#### Solution

Puisque $\omega_e=2\omega_0(1+\epsilon)$, on a $\Omega=1+\epsilon$ et $f_c=|2\epsilon+\epsilon^2|\simeq2|\epsilon|$. La zone instable est à l’ordre dominant $-f/2<\epsilon<f/2$. Sa largeur totale en pulsation d’excitation, autour de $\omega_e=2\omega_0$, est donc

$$\boxed{\Delta\omega_e\simeq 2f\omega_0}$$

Si la largeur est exprimée avec la variable $\omega=\omega_e/2$ introduite en Q10, elle est $\Delta\omega\simeq f\omega_0$ autour de $\omega=\omega_0$.

> [!PIEGE]
> Étiqueter l’axe de pulsation avant de donner une largeur. La pulsation de l’oscillation retenue dans le calcul est la moitié de la pulsation appliquée. La largeur totale se mesure entre les deux seuils.

### Q15

> [!INDICATION]
> Projeter l’équation sur l’harmonique de pulsation $3\omega$. Repérer quel terme issu de la fondamentale l’alimente.

> [!INDICATION]
> Comparer le dénominateur qui apparaît dans la réponse à $3\omega$ au désaccord de la fondamentale. Vérifier aussi par quel facteur l’harmonique revient sur la fondamentale.

#### Solution

Avec les phases nulles, en substituant $\theta=\theta_0\cos\omega t+\theta_1\cos3\omega t$ et en négligeant le terme à $5\omega$, la projection sur $\cos3\omega t$ donne

$$(\omega_0^2-9\omega^2)\theta_1+f\omega_0^2\theta_0=0$$

D’où

$$\boxed{\frac{\theta_1}{\theta_0}=\frac{f}{9\Omega^2-1}}$$

Près de la résonance, le dénominateur vaut environ $8$. À amplitude $\theta_0$ fixée, $\theta_1$ est donc du même ordre que $f$, en prenant $\theta_0$ comme unité d’amplitude.

Le terme réinjecté dans l’équation de la fondamentale, $f\omega_0^2\theta_1$, est en $O(f^2\omega_0^2\theta_0)$, d’où la validité de la troncature au premier ordre en $f$.

> [!METHODE]
> Comparer les ordres dans l’équation de la fondamentale. La troisième harmonique étant loin de la pulsation propre, son amplitude relative est petite. Son effet sur la fondamentale passe par le coefficient de modulation et acquiert donc un facteur petit supplémentaire.

## C. Introduction d’un terme de dissipation

### Q16

> [!INDICATION]
> Appliquer le théorème du moment cinétique autour de la suspension dans son référentiel. Identifier le moment d’inertie et conserver le terme proportionnel à la vitesse angulaire.

#### Solution

Le moment d’inertie par rapport à l’axe de rotation passant par $O'$ est $m\ell^2$. Le moment résistant divisé par $m\ell^2$ vaut $-2\lambda\omega_0\dot\theta$ sur cet axe. Le théorème du moment cinétique dans $\mathcal R'$, avec le poids effectif de Q7, mène après linéarisation à

$$\boxed{\ddot\theta+2\lambda\omega_0\dot\theta+\omega_0^2\bigl(1+2f\cos(\omega_e t)\bigr)\theta=0}$$

### Q17

> [!INDICATION]
> Chercher la condition d’existence d’une oscillation sans croissance au seuil. Au premier harmonique, la dérivée de la sinusoïde décale sa phase d’un quart de période.

> [!INDICATION]
> Reprendre la comparaison des coefficients du cosinus et du sinus en incluant l’amortissement. Le déterminant s’annule sur la frontière.

#### Solution

On reprend les deux amplitudes $a,b$ de Q10. La dérivée due au frottement modifie le coefficient diagonal commun en $A(\mu)=1-\Omega^2+\mu^2+2\lambda\mu$ et le module du coefficient hors diagonale en $B(\mu)=2\Omega(\mu+\lambda)$. Le déterminant nul donne

$$f^2=A(\mu)^2+B(\mu)^2$$

Le second membre croît pour $\mu\geq 0$ puisque sa dérivée vaut $4(\mu+\lambda)(1+\Omega^2+\mu^2+2\lambda\mu)>0$. Le seuil d’apparition d’une racine réelle positive est atteint pour $\mu=0$, d’où

$$\boxed{f_c^2=(1-\Omega^2)^2+4\Omega^2\lambda^2}$$

### Q18

> [!INDICATION]
> Près de la résonance, conserver les termes dominants en désaccord et en amortissement. Pour une hauteur $f$ donnée, regarder si la droite horizontale coupe encore les deux bords.

#### Solution

À $f$ fixé, le seuil est relevé par la dissipation, donc la zone instable se resserre. En posant $\epsilon=\Omega-1$ et en considérant un régime faiblement dissipatif, $f_c^2\simeq4(\epsilon^2+\lambda^2)$ à l’ordre dominant près de $\Omega=1$. Pour $f>2\lambda$, cela donne la largeur, dans la variable $\Omega$,

$$\boxed{\Delta\Omega\simeq\sqrt{f^2-4\lambda^2}}$$

Sans dissipation, elle valait $f$. Pour $f<2\lambda$, ce modèle local au premier ordre ne prévoit aucune bande instable près de la résonance.

### Q19

> [!INDICATION]
> Comparer les deux seuils à abscisse identique. Pour chercher le point bas de la nouvelle frontière, travailler sur son carré, vu comme un polynôme en $\Omega^2$.

#### Solution

La frontière est la courbe $f_c$ de Q17, au-dessus de celle de Q12 pour $\Omega>0$. Le creux anguleux de Q12 est remplacé par un minimum arrondi situé à une hauteur positive.

Pour $\lambda<1/\sqrt{2}$, la dérivée de $f_c^2$ est $4\Omega(\Omega^2-1+2\lambda^2)$. Le creux se place donc en $\Omega_*=\sqrt{1-2\lambda^2}$, à la hauteur $f_c(\Omega_*)=2\lambda\sqrt{1-\lambda^2}$. En particulier, $f_c(1)=2\lambda$.

```text
f
↑                 zone instable
│  ╲                             ╱
│    ╲                         ╱
│      ╲_____________________╱     frontière f_c
│          zone stable
└─────────────────┬──────────────→ Ω
                  Ω*
```

**Une excitation finie est nécessaire même à proximité de la résonance.** Sous la frontière la perturbation est amortie, sur la frontière le mode au seuil est neutre, et au-dessus il croît. Si $\lambda\geq1/\sqrt{2}$, la formule tronquée donne une frontière croissante pour $\Omega\geq 0$, de minimum $1$, hors du domaine d’excitation faible étudié.

> [!METHODE]
> La position du minimum vaut $\sqrt{1-2\lambda^2}$ pour le faible amortissement. Son décalage par rapport à $1$ est d’ordre $\lambda^2$. C’est pour cela que le développement local de Q18 donne une bande centrée en $1$ à son ordre de précision.

## Deuxième partie — Étude d’une lampe fer-hydrogène

## I. Cas où la résistance est indépendante de $T$

Le premier bilan porte sur une tranche du fil. **Rappels de cours.** Un flux surfacique en watts par mètre carré devient une puissance en le multipliant par la surface traversée. Le terme Joule, déjà volumique, se multiplie par le volume. Le premier principe est un bilan avec transfert et stockage, tandis que le second principe contient en plus une production locale, positive ou nulle.

## A. Établissement de l’équation d’évolution

### Q20

> [!INDICATION]
> Prendre comme repère un métal usuel à température ambiante. Donner un ordre de grandeur et l’unité de chacune des deux conductivités.

#### Solution

Pour un métal à température ambiante, des ordres de grandeur usuels, compatibles avec le cas du fer, sont

$$\gamma\sim 10^7\,\mathrm{S\,m^{-1}}$$

$$\lambda\sim 10^2\,\mathrm{W\,m^{-1}\,K^{-1}}$$

### Q21

> [!INDICATION]
> Associer chaque densité de flux à sa force motrice locale. Vérifier le signe du flux thermique dans le cas d’un profil décroissant.

#### Solution

La loi de Fourier relie la densité de flux thermique conductif $\mathbf j_{\mathrm{cd}}$ au gradient de la température.

$$\boxed{\mathbf j_{\mathrm{cd}}=-\lambda\nabla T}$$

La loi d’Ohm locale dans un conducteur isotrope au repos relie la densité de courant $\mathbf j$ au champ électrique $\mathbf E$.

$$\boxed{\mathbf j=\gamma\mathbf E}$$

### Q22

> [!INDICATION]
> Dans un tronçon de section uniforme, exprimer la densité de courant. Multiplier la puissance volumique reçue par le volume et la durée considérés.

#### Solution

La densité de courant uniforme sur la section vaut $\mathbf j=(I/A)\mathbf e_x$. La puissance électrique volumique reçue est $\mathbf j\cdot\mathbf E$. On intègre sur la tranche de volume $A\,\mathrm dx$ et sur la durée $\mathrm dt$.

$$\boxed{\delta^2 W=\frac{I^2}{\gamma A}\,\mathrm dx\,\mathrm dt}$$

### Q23

> [!INDICATION]
> Isoler la tranche comprise entre $x$ et $x+\mathrm dx$. Distinguer les apports par les sections, la perte par la surface latérale et la puissance électrique.

> [!INDICATION]
> Évaluer la surface latérale de la tranche et développer le flux sortant au premier ordre. Diviser le bilan par la capacité thermique de la tranche.

#### Solution

Sur la tranche $[x,x+\mathrm dx]$, la capacité thermique est $\mu c A\,\mathrm dx$ et le bilan d’énergie par unité de longueur s’écrit

$$\mu c A\,\partial_t T=-A\,\partial_x j_{\mathrm{cd}}-2\pi a h(T-T_e)+\frac{\rho I^2}{A}$$

Ici $j_{\mathrm{cd}}=-\lambda\partial_x T$ est la composante axiale signée. Son terme dans le bilan provient de la différence des puissances conductives aux deux extrémités. L’échange radiatif et convectif sort par la surface latérale $2\pi a\,\mathrm dx$. En divisant le bilan par $\mu c A$, on obtient

$$\boxed{\partial_t T=D\,\partial_x^2 T-\alpha(T-T_e)+\beta\rho I^2}$$

$$D=\frac{\lambda}{\mu c}$$

$$\alpha=\frac{2h}{\mu c a}$$

$$\beta=\frac{1}{\mu c A^2}$$

> [!METHODE]
> Vérifier les dimensions avant de résoudre. Le coefficient $D$ se mesure en $\mathrm{m^2\,s^{-1}}$ et $\alpha$ en $\mathrm{s^{-1}}$. Le terme source $\beta\rho I^2$ s’exprime en $\mathrm{K\,s^{-1}}$.
>
> La longueur de Q24 doit donc être construite en combinant la diffusion et le temps caractéristique $1/\alpha$.

## B. Étude du régime stationnaire

## Profil de température en régime stationnaire

### Q24

> [!INDICATION]
> En régime stationnaire, chercher une solution particulière constante, puis résoudre l’équation homogène associée.

> [!INDICATION]
> Utiliser la condition au point d’ancrage et la finitude de la température à grande distance.

#### Solution

La solution particulière constante pour $T-T_e$ vaut $\beta\rho I^2/\alpha$. L’équation homogène associée admet des solutions en $\exp(\pm x/\delta)$, où $\delta=\sqrt{D/\alpha}$. Ainsi

$$\boxed{\delta=\sqrt{\frac{\lambda a}{2h}}}$$

La température reste bornée à l’infini, donc l’exponentielle croissante est éliminée. La condition $T(0)=T_e$ fixe le coefficient de l’exponentielle décroissante.

$$\boxed{T(x)=T_e+\frac{\beta\rho I^2}{\alpha}(1-\mathrm e^{-x/\delta})}$$

### Q25

> [!INDICATION]
> Distinguer la température limite de la limite du profil d’excès de température. Pour placer l’allure, donner le point de départ, l’asymptote et la concavité.

#### Solution

Pour $I\ne 0$, le profil de $T-T_e$ part de zéro, croît avec une pente initiale $(T_\ell-T_e)/\delta$, est concave vers le bas et tend asymptotiquement vers $T_\ell-T_e$. À $x=\delta$, il atteint la fraction $1-\mathrm e^{-1}$ du plateau.

$$\boxed{T_\ell=T_e+\frac{\rho I^2}{2\pi^2a^3h}}$$

```text
T − Tₑ
  ↑
  │ · · · · · · · · · · ·  Tℓ − Tₑ
  │             ╭────────
  │        ╭────╯
  │    ╭───╯
  │ ╭──╯
  ●─────────────────────→ x
```

Pour $I=0$, le profil est identiquement nul.

### Q26

> [!INDICATION]
> Examiner le bilan local en régime stationnaire. Vérifier si la production par effet Joule et la perte latérale s’équilibrent déjà à chaque abscisse.

#### Solution

Le débit thermique conductif algébrique à travers une section droite vaut

$$A j_{\mathrm{cd}}(x)=-\frac{A\lambda(T_\ell-T_e)}{\delta}\,\mathrm e^{-x/\delta}$$

Il est dirigé vers le contact froid et sa valeur absolue décroît avec $x$. **Le débit conductif n’est donc pas conservé** pour $I\ne 0$. Le bilan stationnaire compense sa variation par la différence entre production Joule et perte thermique latérale. Loin du contact, ces deux termes se compensent localement.

> [!PIEGE]
> La stationnarité signifie que la tranche n’accumule plus d’énergie. Une puissance conductrice peut varier spatialement dès lors que des sources ou des pertes de chaleur interviennent dans la tranche.

## Mise en évidence du caractère dissipatif du système. Création d’entropie

### Q27

> [!INDICATION]
> Écrire le second principe pour la tranche, puis traduire la stationnarité de la température en termes de stockage d’entropie.

#### Solution

En régime stationnaire, l’entropie de la tranche fixe est indépendante du temps. Le second principe donne, en comptant positivement l’entropie d’échange nette reçue,

$$\boxed{\delta^2S_c=-\delta^2S_{\mathrm{ech}}}$$

### Q28

> [!INDICATION]
> Appliquer à la section le rapport entre chaleur transférée et température. Conserver une convention orientée, même si le flux réel pointe vers les $x$ décroissants.

#### Solution

À la section d’abscisse $x$, le flux entrant algébrique vaut $A j_{\mathrm{cd}}(x)$. À travers cette section interne au filament, la température est continue et vaut $T(x)$.

$$\boxed{\delta S_{\mathrm{ech}}^e=\frac{A j_{\mathrm{cd}}(x)}{T(x)}\,\mathrm dt}$$

### Q29

> [!INDICATION]
> Séparer le transfert par la section en $x+\mathrm dx$ du transfert latéral. Utiliser la température du réservoir dans le bilan qui inclut l’irréversibilité du contact.

#### Solution

Le flux sortant algébrique de la face droite s’évalue en $x+\mathrm dx$ à la température locale de cette face. Le flux latéral est compté à la température $T_e$ du milieu extérieur pour inclure dans $\delta^2S_c$ l’irréversibilité du transfert à l’interface, comme dans le bilan demandé.

$$\boxed{\delta S_{\mathrm{ech}}^s=\left[\frac{A j_{\mathrm{cd}}(x+\mathrm dx)}{T(x+\mathrm dx)}+\frac{2\pi a h(T(x)-T_e)}{T_e}\,\mathrm dx\right]\mathrm dt}$$

La variation de $T$ le long de la surface latérale ne modifie cette expression qu’à un ordre supérieur en $\mathrm dx$.

> [!METHODE]
> Le bilan global demandé place la coupure de température entre la surface du filament et le réservoir dans le domaine où l’on compte la production. En plaçant la coupure juste à l’intérieur du filament, on emploierait la température locale du fil pour le terme d’échange et on retrouverait séparément la production à l’interface.

### Q30

> [!INDICATION]
> Développer la contribution axiale sous la forme de la dérivée d’un quotient. Remplacer la dérivée du flux grâce au bilan d’énergie stationnaire.

> [!INDICATION]
> Regrouper les deux termes d’échange latéral et faire apparaître le produit du flux et de la différence des inverses de température.

#### Solution

En retranchant l’entropie entrante de l’entropie sortante, puis en passant à la limite par unité de longueur et de temps, on obtient

$$\sigma(x)=A\frac{\mathrm d}{\mathrm dx}\left(\frac{j_{\mathrm{cd}}}{T}\right)+\frac{2\pi a h(T-T_e)}{T_e}$$

Le bilan énergétique stationnaire donne

$$A\frac{\mathrm d j_{\mathrm{cd}}}{\mathrm dx}=\frac{\rho I^2}{A}-2\pi a h(T-T_e)$$

On dérive le quotient et on remplace $j_{\mathrm{cd}}$ par $-\lambda T'$, d’où

$$\boxed{\sigma(x)=\frac{\rho I^2}{AT}+\frac{\lambda A}{T^2}\left(\frac{\mathrm d T}{\mathrm dx}\right)^2+2\pi a h(T-T_e)\left(\frac{1}{T_e}-\frac{1}{T}\right)}$$

### Q31

> [!INDICATION]
> Rattacher chaque terme de la production d’entropie au transport ou à la conversion qui lui correspond.

#### Solution

Les trois termes de Q30 proviennent respectivement de **l’effet Joule**, de **la conduction thermique sous gradient** et du **transfert radiatif et convectif entre milieux à températures différentes**. Pour ce dernier, $(T-T_e)(1/T_e-1/T)=(T-T_e)^2/(T_e T)$.

> [!METHODE]
> La positivité de la production s’examine terme par terme. Dans le terme de contact, la force thermodynamique est une différence d’inverses de températures. Écrire leur différence avec un dénominateur commun fait apparaître le carré du saut de température.

### Q32

> [!INDICATION]
> Utiliser l’annulation de la production totale d’entropie à l’équilibre, puis examiner chaque terme de la somme pour un filament de résistivité positive.

#### Solution

À l’équilibre thermodynamique, le taux de création d’entropie est nul. Chaque terme de Q30 est positif ou nul. Pour un filament de résistivité positive, l’annulation du terme Joule impose $I=0$. Cette condition est suffisante sous les conditions aux limites de Q24, qui donnent alors $T(x)=T_e$ partout. **L’état stationnaire est un équilibre exactement lorsque le courant est nul.**

### Q33

> [!INDICATION]
> Supprimer les termes associés au courant et à l’échange latéral. Imposer la positivité de la production d’entropie pour un gradient de température non nul.

#### Solution

En conduction pure, seuls subsistent les transferts conductifs internes.

$$\boxed{\sigma(x)=\frac{\lambda A}{T^2}\left(\frac{\mathrm d T}{\mathrm dx}\right)^2}$$

Puisque $\sigma$ doit être positive ou nulle pour tout gradient, $\lambda\ge 0$. La conductivité d’un métal conducteur de chaleur est strictement positive.

### Q34

> [!INDICATION]
> Comparer le sens du transfert thermique et le signe de la différence des inverses de température. La même énergie quitte le corps chaud et entre dans le corps froid.

#### Solution

Pour un échange de conductance thermique positive $G$, des corps aux températures de surface $T_1$ et $T_2$ s’échangent la puissance algébrique $\dot Q=G(T_1-T_2)$, de 1 vers 2. Le corps 2 reçoit le flux d’entropie $\dot Q/T_2$ et le corps 1 cède $\dot Q/T_1$. La différence donne la production d’entropie

$$\dot S_c=G\frac{(T_1-T_2)^2}{T_1T_2}$$

**Un transfert spontané entre températures de surface différentes crée de l’entropie.**

### Q35

> [!INDICATION]
> Évaluer le nombre d’atomes par unité de volume d’un métal et prendre un ordre de grandeur du nombre d’électrons libres par atome.

> [!INDICATION]
> Isoler le temps caractéristique dans l’expression de la conductivité statique, puis introduire les ordres de grandeur numériques.

#### Solution

En comptant de l’ordre d’un électron de conduction par atome, on estime la densité électronique par $\mu N_{\!A}/M$, où $M$ est la masse molaire du métal et $N_{\!A}$ la constante d’Avogadro. Avec une masse volumique de l’ordre de $8\times10^3\,\mathrm{kg\,m^{-3}}$ et une masse molaire de l’ordre de $6\times10^{-2}\,\mathrm{kg\,mol^{-1}}$, on obtient

$$\boxed{N\sim 10^{29}\,\mathrm{m^{-3}}}$$

Le modèle fourni donne le temps de relaxation

$$\tau=\frac{m_e\gamma_0}{Ne^2}$$

Avec cet ordre de grandeur pour $N$, la conductivité de Q20 et les constantes fournies, on obtient

$$\boxed{\tau\sim 10^{-14}\,\mathrm s}$$

### Q36

> [!INDICATION]
> Calculer la puissance moyenne en une période avec le champ et le courant réels. En notation complexe, identifier la composante du courant en phase avec le champ.

#### Solution

Pour un champ d’amplitude $E_0$ fixée, la puissance volumique moyenne est le produit de $E_0^2/2$ par $\operatorname{Re}\gamma(\omega)$. On obtient

$$\langle\mathbf j\cdot\mathbf E\rangle=\frac{\gamma_0 E_0^2}{2(1+\omega^2\tau^2)}$$

Le premier terme du développement de $\gamma(\omega)$ pour $\omega\tau\gg1$ est $-\mathrm i\gamma_0/(\omega\tau)$. Le courant est donc en quadrature avec le champ à cet ordre. **La dissipation tend vers zéro**, avec un terme résiduel d’ordre $(\omega\tau)^{-2}$ tant que la fréquence est finie.

> [!PIEGE]
> Dans l’écriture complexe, le module de la conductivité renseigne sur l’amplitude du courant. La dissipation fait intervenir sa partie réelle. En haute fréquence, le module décroît en $1/(\omega\tau)$ alors que la puissance décroît en $1/(\omega\tau)^2$ à amplitude de champ fixée.

### Q37

> [!INDICATION]
> Écrire le bilan avec la température du réservoir. Ajouter et retrancher le terme de transfert évalué à la température du système pour isoler la production interne.

#### Solution

Pour un système fermé au contact d’un extérieur à $T_e$, le bilan s’écrit

$$\mathrm dS=\frac{\delta Q}{T_e}+\delta S_c$$

L’irréversibilité du transfert entre l’extérieur et la limite du système, où la température est $T$, produit l’entropie $\delta Q(1/T-1/T_e)$. En retranchant cette contribution de la création totale, on obtient

$$\boxed{\delta S_c^{\mathrm{int}}=\delta S_c-\delta Q\left(\frac1T-\frac1{T_e}\right)}$$

$$\boxed{\mathrm dS=\frac{\delta Q}{T}+\delta S_c^{\mathrm{int}}}$$

### Q38

> [!INDICATION]
> Une production d’entropie nulle impose d’examiner séparément l’intérieur et les échanges avec l’extérieur. Distinguer le cas d’un échange de chaleur de celui où cet échange est nul.

#### Solution

La réversibilité impose simultanément $\delta S_c^{\mathrm{int}}=0$ et $\delta Q(1/T-1/T_e)=0$ puisque les productions interne et externe sont toutes deux positives ou nulles. Une transformation réversible est quasi statique et dépourvue de mécanismes dissipatifs. Si elle comporte des échanges de chaleur, ils se font dans la limite d’un écart de température nul. En l’absence d’échange thermique, cette condition sur les températures ne s’applique pas. La réversibilité des échanges thermiques à écart de température infinitésimal est au cœur du raisonnement de **Sadi Carnot**. La formulation en termes d’entropie, $\mathrm dS=\delta Q_{\mathrm{rev}}/T$, est l’égalité de **Rudolf Clausius**.

> [!METHODE]
> Pour un transfert thermique réversible, la température de l’extérieur peut être ajustée au fur et à mesure que le système se réchauffe. La condition porte sur l’écart à l’instant de chaque transfert.

## II. Cas où $\rho$ dépend de $T$ — Recherche des solutions stationnaires stables

Le modèle devient ici homogène en température. **Rappel de cours.** Pour une équation scalaire $\dot T=F(T)$, on cherche d’abord les zéros de $F$. Au voisinage d’un zéro simple $T^*$, le signe de $F'(T^*)$ donne celui de l’exposant de la perturbation. Quand la dérivée s’annule, il faut examiner les termes suivants ou le signe de $F$ à gauche et à droite.

## A. Approche qualitative

### Q39

> [!INDICATION]
> Utiliser le modèle homogène pour supprimer le terme de conduction, puis isoler la résistivité dans le bilan stationnaire à courant imposé.

#### Solution

Dans l’approximation homogène, où l’on néglige l’effet du contact froid, le bilan stationnaire égale par unité de longueur la production Joule et les pertes de surface.

$$\frac{\rho(T)I^2}{A}=2\pi a h(T-T_e)$$

Pour $I\ne0$, le point de fonctionnement est l’intersection de la courbe $\rho(T)$ et de la droite $y(T)$.

$$\boxed{y(T)=p(T-T_e)}$$

$$p=\frac{2\pi^2a^3h}{I^2}$$

L’ordonnée à l’origine est $-pT_e$. Lorsque $I=0$, le bilan donne directement $T^*=T_e$.

### Q40

> [!INDICATION]
> Tracer mentalement une famille de droites passant par un point fixe. La pente varie avec le courant. Repérer les droites limites qui touchent la courbe sans la traverser.

> [!INDICATION]
> Entre les deux tangences, classer les intersections par température croissante. Refaire le décompte de part et d’autre des deux pentes limites.

#### Solution

Toutes les droites passent par $(T_e,0)$. Leur pente diminue lorsque $|I|$ augmente. Sur la figure 4, tracer les deux droites issues de ce point tangentes à la courbe. Notons $B$ le point de tangence de plus faible température et $C$ celui de plus forte température. Les pentes correspondantes sont respectivement $p_{\min}$ et $p_{\max}$. Les intensités correspondantes sont

$$I_+=\sqrt{\frac{2\pi^2a^3 h}{p_{\min}}}$$

$$I_-=\sqrt{\frac{2\pi^2a^3 h}{p_{\max}}}$$

Pour une sécante dont la pente est comprise entre ces deux pentes, les intersections se lisent, de gauche à droite, sur la branche froide, sur la portion montante située entre $B$ et $C$, puis sur la branche chaude.

| Courant | Intersections distinctes |
|---|---|
| $0<\lvert I\rvert<I_-$ | Une intersection froide |
| $\lvert I\rvert=I_-$ | Une intersection froide et le point double $C$ |
| $I_-<\lvert I\rvert<I_+$ | Trois intersections, froide, intermédiaire et chaude |
| $\lvert I\rvert=I_+$ | Le point double $B$ et une intersection chaude |
| $\lvert I\rvert>I_+$ | Une intersection chaude |

La figure 4 ne donne pas d’échelles numériques pour déterminer $I_-$ ou $I_+$.

> [!METHODE]
> Pour reproduire le tracé, regarder la pente de la sécante issue de $(T_e,0)$ comme une fonction de $T$. La droite est tangente lorsque cette pente a un extremum. Si des mesures de résistivité étaient fournies, on pourrait rechercher ces extrema en dérivant $\rho(T)/(T-T_e)$, puis convertir les pentes obtenues en intensités.

## B. Stabilité des solutions stationnaires

### Q41

> [!INDICATION]
> Soustraire l’équation satisfaite par le point fixe. Développer la résistivité autour de sa valeur au point de fonctionnement et garder les termes linéaires.

#### Solution

Le bilan homogène non stationnaire s’écrit

$$\dot T=\beta I^2\bigl[\rho(T)-p(T-T_e)\bigr]$$

On introduit $T=T^*+\epsilon$ et on développe $\rho(T)$ au premier ordre en $\epsilon$. Le terme d’ordre zéro s’annule par définition de $T^*$.

$$\boxed{\dot\epsilon=\kappa\bigl[\tilde p(T^*)-p\bigr]\epsilon}$$

Ici $\kappa=\beta I^2$, $\tilde p(T^*)=\rho'(T^*)$ est la pente de la tangente à $\rho$ en $T^*$, et $p$ est la pente de la droite de fonctionnement.

### Q42

> [!INDICATION]
> Comparer la pente locale de la résistivité à celle de la droite de bilan. Relier cette comparaison au signe de l’exposant d’une petite perturbation.

> [!INDICATION]
> Sur la figure, regarder comment se comporte l’écart entre les deux courbes de part et d’autre d’une intersection.

#### Solution

Une perturbation décroît exponentiellement si $\rho'(T^*)<p$ et croît si $\rho'(T^*)>p$. Dans ce dernier cas, la tangente à la courbe $\rho(T)$ est plus inclinée que la droite issue de $(T_e,0)$ qui passe par le point de fonctionnement.

La **zone instable** est ainsi l’arc ouvert de la courbe $\rho(T)$ compris entre $B$ et $C$. Les branches froide et chaude sont stables en dehors des tangences. Aux points de tangence, le terme linéaire est nul. Pour une tangence simple, le terme quadratique donne une attraction d’un côté et un éloignement de l’autre.

> [!METHODE]
> La comparaison des pentes revient à donner le signe de la puissance nette après une petite hausse de température. Quand la pente Joule dépasse la pente des pertes, une hausse s’auto-entretient. Lorsque les pentes coïncident au repli, l’examen de l’ordre deux permet de distinguer les comportements de chaque côté.

### Q43

> [!INDICATION]
> Exprimer le courant en fonction de la température et utiliser cette dernière comme paramètre du tracé. Reporter les deux tangences sur les axes demandés.

> [!INDICATION]
> Étudier le signe de la dérivée de $I^2(T)$ pour relier les changements de sens du tracé aux changements de stabilité.

#### Solution

La courbe se construit en choisissant $T^*\ge T_e$ comme paramètre, puis en reportant l’abscisse positive

$$I(T^*)=\sqrt{\frac{2\pi^2a^3h(T^*-T_e)}{\rho(T^*)}}$$

Dans le plan où $I$ est en abscisse, elle monte depuis $(0,T_e)$ jusqu’au repli $B$ d’abscisse $I_+$. Elle revient vers la gauche en montant jusqu’au repli $C$ d’abscisse $I_-$. Elle repart ensuite vers la droite en montant. Le trajet entre les replis est **instable** et les deux branches extérieures sont **stables**.

Une verticale d’abscisse $I\in(I_-,I_+)$ coupe ainsi, du bas vers le haut, les points de fonctionnement froid, intermédiaire et chaud. Pour un courant signé, on complète le tracé par symétrie par rapport à l’axe $I=0$.

```text
T*
↑                                   branche chaude
│                                    ╱
│                  C ●──────────────╯
│                     · · ·
│                           · · ·
│                                · ● B
│                         ╭────────╯
│        branche froide ╱
│  Tₑ ●───────────────╯
└────────────────────┬─────────────┬────→ I
                     I₋            I₊
       ─ stable        · instable
```

### Q44

> [!INDICATION]
> Suivre un point de fonctionnement stable pendant une montée lente du courant, puis pendant une descente. Identifier où chacune des branches suivies s’arrête.

> [!INDICATION]
> Exprimer d’abord la condition sur les valeurs minimale et maximale du courant. L’amplitude requise dépend ensuite de la valeur moyenne choisie.

#### Solution

En régime suffisamment lent, à courant positif croissant, on suit la branche froide jusqu’au voisinage de $I_+$, puis la température augmente rapidement vers la branche chaude. Au retour, on suit cette dernière jusqu’au voisinage de $I_-$, où l’on retombe sur la branche froide. Dans la limite quasi statique, les sauts sont verticaux dans le plan XY et relient les deux branches aux abscisses des replis. **Le tracé forme une boucle d’hystérésis, sans suivre la branche intermédiaire instable.**

Pour observer les deux sauts au cours d’un cycle, il faut balayer en deçà de $I_-$ et au-delà de $I_+$. En écrivant l’intervalle balayé sous la forme $[I_0-I_a,I_0+I_a]$, la demi-amplitude optimale a pour borne inférieure $(I_+-I_-)/2$, atteinte en limite lorsque $I_0=(I_++I_-)/2$. L’excursion crête à crête correspondante est $I_+-I_-$. En pratique, il faut franchir les deux seuils.

Si le balayage part de $I=0$, son maximum doit dépasser $I_+$. Avec un courant alternatif centré sur zéro, les mêmes changements de branche se produisent de part et d’autre de zéro, car l’échauffement dépend de $I^2$.

> [!PIEGE]
> Les courbes d’équilibre et de balayage se construisent sur les mêmes axes. Le repli fixe le lieu d’un saut dans la limite lente. À fréquence finie, la température met du temps à rejoindre l’autre branche et les segments rapides peuvent être inclinés.

## C. Étude à tension imposée

### Q45

> [!INDICATION]
> À tension imposée, considérer une longueur finie de filament ou un champ axial imposé dans le modèle homogène. Exprimer la puissance Joule avec la résistance au dénominateur.

#### Solution

On applique la tension $U$ sur une longueur uniforme finie $\ell$ du filament, soit un champ imposé de norme $|U|/\ell$. La résistance vaut $\rho(T)\ell/A$, donc la puissance Joule par unité de longueur vaut $A U^2/(\rho(T)\ell^2)$. Le bilan stationnaire devient

$$\boxed{\rho(T)(T-T_e)=\frac{a}{2h}\left(\frac U\ell\right)^2}$$

Pour $U\ne0$, la droite de Q39 est remplacée, dans le plan $(T,\rho)$, par l’hyperbole décroissante d’équation $\rho=a(U/\ell)^2/[2h(T-T_e)]$, pour $T>T_e$. Elle coupe une seule fois la courbe croissante de la figure 4. Pour $U=0$, on retrouve $T^*=T_e$.

### Q46

> [!INDICATION]
> Imaginer une petite hausse de température au voisinage du point fixe. Comparer les variations de la puissance électrique reçue et de la perte de chaleur.

#### Solution

À tension imposée, une hausse de température accroît la résistance et diminue la puissance de Joule $U^2/R$. En même temps, la perte thermique augmente. La puissance nette devient négative et ramène le filament vers le point de fonctionnement. Une baisse de température produit l’effet inverse. **Le point stationnaire est stable pour toute valeur de $U$**, dans le modèle homogène.

> [!METHODE]
> Pour décider du signe de la rétroaction thermique, écrire explicitement la puissance dans la variable tenue constante par le générateur. Avec un chauffage Joule, le rôle de la résistance change lorsqu’on passe d’un pilotage en courant à un pilotage en tension.

## Troisième partie — Instabilité de croissance de Mullins-Sekerka

## I. Mise en place du problème — Description des conditions aux limites

Deux conditions s’appliquent à l’interface. **Rappels de cours.** L’équilibre local entre deux phases d’un corps pur impose l’égalité de leurs potentiels chimiques. Le travail de création de surface rend possible une différence de pression entre les deux phases. Le premier principe relie ensuite la vitesse de solidification à la chaleur conduite dans les deux milieux.

### Q47

> [!INDICATION]
> Partir du travail nécessaire pour créer un élément de surface. Exprimer son unité de deux manières équivalentes.

#### Solution

Le travail de création d'une aire $\mathrm dS$ vaut $\gamma\,\mathrm dS$. La tension superficielle est donc une énergie par unité de surface, en $\mathrm{J\,m^{-2}}$ ou $\mathrm{N\,m^{-1}}$.

$$\boxed{[\gamma]=\mathsf{M}\mathsf{T}^{-2}}$$

## A. Relation de Gibbs-Thomson

### Q48

> [!INDICATION]
> Prendre le même point de développement pour les deux phases. Sur la figure 7, identifier celle dont la pression change quand l’interface devient courbe.

#### Solution

Le liquide reste à la pression $P_0$. La pression du solide est $P^*=P_0+2\gamma/R$. Les coefficients molaires des développements sont évalués en $(P_0,T_0)$.

$$\mu_\ell(P_0,T^*)\simeq\mu_\ell(P_0,T_0)-s_{m,\ell}(T^*-T_0)$$

$$\mu_s(P^*,T^*)\simeq\mu_s(P_0,T_0)+v_{m,s}(P^*-P_0)-s_{m,s}(T^*-T_0)$$

### Q49

> [!INDICATION]
> Soustraire les développements à l’équilibre puis ramener les grandeurs molaires à des grandeurs massiques. Utiliser les relations de Laplace et de chaleur latente.

#### Solution

Les potentiels chimiques sont égaux pour l'interface plane et pour l'interface courbe à leurs équilibres respectifs. En soustrayant les développements de Q48, puis en divisant par la masse molaire, on obtient

$$0=\frac{P^*-P_0}{\rho}+(s_\ell-s_s)(T^*-T_0)$$

On prend $s_\ell-s_s\simeq L/T_0$ à l'ordre considéré et on substitue le saut de pression de Laplace.

$$\boxed{T^*\simeq T_0\left(1-\frac{2\gamma}{R\rho L}\right)}$$

La courbure convexe du germe abaisse sa température de fusion.

> [!PIEGE]
> Évaluer les deux développements autour d’un état plan commun, puis garder une convention molaire ou massique cohérente. Le saut de pression est positif du côté solide pour la calotte convexe de la figure 7.

### Q50

> [!INDICATION]
> Ramener $\rho L$ à une énergie par unité de volume. Comparer cette grandeur au terme de pression introduit par la courbure.

#### Solution

$\gamma/R$ s'exprime en pascals, comme $\rho L$ qui est une énergie par unité de volume. Le correctif $2\gamma/(R\rho L)$ est donc sans dimension et le produit par $T_0$ est bien une température.

### Q51

> [!INDICATION]
> Faire disparaître la courbure dans la relation de Laplace et dans celle de Gibbs–Thomson.

#### Solution

Quand $R$ tend vers l'infini, la courbure s'annule et le saut de pression tend vers zéro. L'équilibre de coexistence est alors celui de l'interface plane.

$$\boxed{T^*=T_0}$$

## B. Bilan d'énergie à la traversée de l'interface

### Q52

> [!INDICATION]
> Suivre la chaleur libérée lors de la solidification. Comparer la température du liquide près du front à celle du liquide loin de la zone où cette chaleur est dégagée.

#### Solution

La solidification libère de la chaleur latente. Dans le liquide, la température au voisinage du front est plus élevée qu'au loin, où le liquide reste sous-refroidi. La température diminue donc quand on s'éloigne du front selon $+\vec e_z$. **Le gradient thermique du côté liquide pointe vers le front**, tandis que la chaleur diffuse du front vers le liquide.

### Q53

> [!INDICATION]
> Pendant $\mathrm dt$, calculer la masse solidifiée sous une petite surface d’interface. Donner un signe distinct aux flux sortant du volume de bilan vers chaque phase.

> [!INDICATION]
> Pour obtenir une condition locale, diviser par l’aire et la durée. Faire tendre ensuite l’épaisseur du volume de bilan vers zéro.

#### Solution

Pendant $\mathrm dt$, le front balaie, pour une aire $S$, un volume $SV(t)\,\mathrm dt$. La masse solidifiée libère une chaleur $\rho LSV(t)\,\mathrm dt$.

Pour une tranche de contrôle entourant le front, la chaleur qui sort est $S[j_\ell(z(t)^+)-j_s(z(t)^-)]\,\mathrm dt$, où $j_s$ et $j_\ell$ sont les projections des flux selon $+\vec e_z$.

À la limite d'une tranche mince, le stockage sensible y tend vers zéro et la chaleur libérée égale le flux net sortant intégré sur $\mathrm dt$. La loi de Fourier donne

$$\boxed{\rho LV(t)=\lambda_s\left.\frac{\partial T}{\partial z}\right|_{z(t)^-}-\lambda_\ell\left.\frac{\partial T}{\partial z}\right|_{z(t)^+}}$$

> [!METHODE]
> Pour vérifier le signe, prendre le cas d’un solide isotherme. Le liquide est plus froid quand $z$ augmente, donc $\partial_z T|_{z(t)^+}<0$. Le débit de chaleur part alors du front vers le liquide et le membre de droite donne bien une vitesse de solidification positive.

## II. Recherche de la solution stationnaire

La température stationnaire est étudiée dans le repère attaché au front. **Rappel de cours.** La diffusivité thermique d’une phase de conductivité $\lambda$ et de capacité calorifique volumique $\rho c$ vaut $D=\lambda/(\rho c)$. Elle a la dimension d’une longueur au carré divisée par un temps. La translation du repère introduit une seconde échelle, celle du déplacement du front pendant la diffusion.

### Q54

> [!INDICATION]
> Écrire la même température comme fonction des coordonnées du laboratoire et des coordonnées mobiles. Appliquer la règle de la chaîne à la dérivée à position fixe dans le laboratoire.

#### Solution

On note $\widetilde T(\tilde z,\tilde t)$ la température dans le repère mobile, avec $\tilde z=z-Vt$ et $\tilde t=t$. À $z$ fixé, la règle de dérivation en chaîne donne

$$\left.\frac{\partial T}{\partial t}\right|_z=\left.\frac{\partial\widetilde T}{\partial\tilde t}\right|_{\tilde z}-V\frac{\partial\widetilde T}{\partial\tilde z}$$

La dérivée seconde spatiale est inchangée par la translation à $t$ fixé. En partant de $\partial_t T=D\partial_z^2 T$ dans le laboratoire, on trouve

$$\boxed{\frac{\partial\widetilde T}{\partial\tilde t}-V\frac{\partial\widetilde T}{\partial\tilde z}=D\frac{\partial^2\widetilde T}{\partial\tilde z^2}}$$

> [!PIEGE]
> La dérivée temporelle stationnaire est celle à $\tilde z$ fixé. À un point fixe du laboratoire, le front se rapproche et la température peut changer. C’est ce que représente le terme $-V\partial_{\tilde z}\widetilde T$.

### Q55

> [!INDICATION]
> Annuler la dérivée temporelle dans le repère mobile. Fixer les constantes d’intégration avec la température au front plan et celle loin dans le liquide.

#### Solution

Pour $V>0$, le profil stationnaire dans le liquide vérifie $D_\ell\theta_\ell''+V\theta_\ell'=0$. Une première intégration donne une dérivée proportionnelle à $\exp(-V\tilde z/D_\ell)$. Le profil tend vers $T_\infty$ au loin et vaut $T_0$ au front plan.

$$\boxed{\delta_\ell=\frac{D_\ell}{V}}$$

$$\boxed{\theta_\ell(\tilde z)=T_\infty+(T_0-T_\infty)e^{-\tilde z/\delta_\ell}}$$

### Q56

> [!INDICATION]
> Un point matériel fixe dans le laboratoire a une abscisse variable dans le repère d’interface. Utiliser la condition imposée en ce point à tout instant pour contraindre le profil stationnaire.

#### Solution

La même équation dans le solide donne $\theta_s(\tilde z)=C_1+C_2e^{-V\tilde z/D_s}$. Au front plan, $\theta_s(0)=T_0$. À l'autre extrémité, $\theta_s(-Vt)=T_0$. Pour $t>0$, ces deux conditions donnent $C_2=0$ puis $C_1=T_0$.

$$\boxed{\theta_s(\tilde z)=T_0}$$

### Q57

> [!INDICATION]
> Construire les deux branches à partir de leurs expressions. Marquer au front la continuité de la température et regarder séparément les deux pentes.

#### Solution

Le profil présente un plateau à $T_0$ de $-Vt$ à $0$. Il est continu en $0$, puis décroît exponentiellement vers l'asymptote horizontale $T_\infty$, avec une pente initiale $-(T_0-T_\infty)/\delta_\ell$ côté liquide.

```text
Température
 T₀       ───────────╮
                     ⋮╲
                     ⋮ ╲__
 T∞       ···········⋮····╰────────··
          ───────────┼───────────────→ z̃
          −Vt        0
```

### Q58

> [!INDICATION]
> Comparer les temps de diffusion et d’avancée du front sur une distance inconnue. On peut aussi regarder à quel endroit l’excès de température est divisé par un facteur $\mathrm e$.

#### Solution

$\delta_\ell$ est l'épaisseur caractéristique de la couche thermique dans le liquide. À la distance $\delta_\ell$ du front, l'écart à $T_\infty$ vaut $(T_0-T_\infty)/e$. À cette échelle, le temps de diffusion $\delta_\ell^2/D_\ell$ égale le temps d'avance du front $\delta_\ell/V$.

### Q59

> [!INDICATION]
> Dériver les deux profils à l’interface et employer la relation entre conductivité et diffusivité dans le liquide. Utiliser le fait que la recherche porte sur un front avançant à vitesse non nulle.

#### Solution

Le gradient dans le solide est nul. À droite du front, $\theta_\ell'(0^+)=-(T_0-T_\infty)/\delta_\ell$. Le bilan de Q53 donne

$$\rho LV=\lambda_\ell\frac{T_0-T_\infty}{\delta_\ell}$$

En utilisant $D_\ell=\lambda_\ell/(\rho c)$ et $\delta_\ell=D_\ell/V$, on trouve $\rho LV=\rho c V(T_0-T_\infty)$. Pour un front avançant à la vitesse $V>0$, la condition est

$$\boxed{\Delta=1}$$

> [!METHODE]
> Relire le résultat en énergie par masse. Dans cette solution, la chaleur latente libérée par une unité de masse de solide réchauffe la même masse de liquide du niveau lointain au niveau du front. La vitesse disparaît car elle intervient à la fois dans le débit de solidification et dans le gradient de la couche thermique.

## III. Instabilité de forme — Croissance dendritique

On examine la réponse du front à une perturbation géométrique. **Rappels de cours.** Une isotherme est partout orthogonale au gradient de température. Une perturbation sinusoïdale peut être caractérisée par sa longueur d’onde, sa fréquence et son taux de croissance. La partie réelle de son amplitude complexe est la perturbation physique. Le facteur exponentiel réel gouverne l’évolution du relief, tandis que le facteur oscillant gouverne sa phase.

### Q60

> [!INDICATION]
> Tracer en chaque point la normale à l’isotherme vers les températures décroissantes. Pour comparer les intensités, examiner l’espacement local des isothermes.

> [!INDICATION]
> Lire l’effet de la symétrie du dessin en comparant les positions de B et D. À la pointe, utiliser la normale commune imposée par cette symétrie.

#### Solution

On applique $\vec j_{\mathrm{th}}=-\lambda_\ell\nabla T$ à la figure 10. Les flèches sont normales aux isothermes et dirigées vers les températures décroissantes, globalement du solide vers le liquide. Avec $z$ orienté vers la droite et $x$ vers le haut, le tracé se lit ainsi.

| Point | Sens de la flèche |
| --- | --- |
| A | Vers la droite, presque parallèle à $+\vec e_z$ |
| B | En oblique vers la droite et vers le haut |
| C | Vers la droite suivant l'axe de symétrie |
| D | En oblique vers la droite et vers le bas |
| E | Vers la droite, presque parallèle à $+\vec e_z$ |
| F | Vers la droite, parallèle à $+\vec e_z$ |

Pour des écarts de température égaux entre isothermes successives, on trace une flèche plus longue au sommet C, où les isothermes se resserrent, que dans la zone plus éloignée du défaut.

> [!METHODE]
> Une carte d’isothermes se lit comme une carte de niveau. La direction se construit à la règle à partir de la tangente locale. La norme se compare par la distance entre courbes lorsque deux pas successifs correspondent au même écart de température.

### Q61

> [!INDICATION]
> Sur le dessin, comparer l’évacuation de chaleur à la pointe et loin du défaut. Relier la chaleur évacuée à la masse qui peut se solidifier.

#### Solution

À pas de température égal entre isothermes, leur écartement moindre au sommet C traduit une évacuation de chaleur plus forte par unité d’aire. À flux solide négligeable, le bilan de chaleur latente lie la vitesse normale à ce flux évacué. La vitesse est donc plus grande au sommet que sur les portions quasi planes du front. **La saillie prend de l'avance et son amplitude augmente.**

### Q62

> [!INDICATION]
> Faire avancer le front localement selon les vitesses relatives anticipées à la question précédente. Regarder ce que le facteur temporel de la perturbation impose pour que le relief s’accentue.

#### Solution

Dans un repère qui suit l'avance moyenne, prolonger la pointe de la figure 10 vers $+z$ en laissant les portions éloignées du défaut sur le front plan de référence. Courber vers le liquide les isothermes proches de la pointe, avec un resserrement au sommet. Les isothermes éloignées redeviennent presque rectilignes, parallèles à la direction $x$. Dans le laboratoire, ce tracé est en outre translaté de l'avance du front de référence.

L'amplitude de la perturbation est proportionnelle à $e^{\sigma t}$. La condition de croissance est

$$\boxed{\sigma>0}$$

### Q63

> [!INDICATION]
> Pour une longueur d’onde donnée, utiliser la norme du vecteur d’onde. Factoriser le polynôme de dispersion pour trouver ses zéros, puis dériver pour placer son maximum.

#### Solution

Pour $k=2\pi/\lambda\geq 0$, posons $b=d_0\delta_\ell(1+n)>0$. La courbe $\sigma(k)=Vk(1-bk^2)$ part de l'origine avec la pente $V>0$. Sa dérivée vaut $V(1-3bk^2)$.

Le maximum est donc atteint en $k_m=1/\sqrt{3b}$, puis la courbe redescend et coupe l'axe en $k_c=1/\sqrt b$. Au-delà elle est négative.

$$\boxed{\|\vec k\|\in\,]0,k_c[}$$

```text
σ
↑             ● maximum
│           ╱   ╲
│        ╱        ╲
│     ╱             ╲
●─────────────────────●────────────→ k
0             kₘ      k_c ╲
                           ╲
```

> [!PIEGE]
> La notation $k$ est parfois utilisée pour une composante signée. Ici la dispersion est écrite en fonction de la norme, qui vaut $2\pi/\lambda$. Deux perturbations qui se déduisent en changeant le sens du vecteur d’onde ont le même taux de croissance dans ce milieu isotrope.

### Q64

> [!INDICATION]
> Partir du bord de la bande instable du côté des grandes valeurs de $k$. Transformer ce bord en une longueur d’onde et préciser le statut du bord lui-même.

#### Solution

Une longueur d'onde est instable si $2\pi/\lambda<k_c$. La longueur d’onde de coupure, marginale, vaut $2\pi/k_c$, d’où

$$\boxed{\lambda_c=2\pi\sqrt{d_0\delta_\ell(1+n)}}$$

Les structures de longueur d'onde strictement supérieure à $\lambda_c$ peuvent croître.

### Q65

> [!INDICATION]
> Relier la capacité thermique de l’eau à l’énergie requise pour réchauffer une masse connue. Utiliser l’équivalence entre un litre d’eau et environ un kilogramme.

#### Solution

Près de la fusion, les grandeurs usuelles de l'eau liquide sont

$$c\simeq 4{,}2\times10^3\,\mathrm{J\,kg^{-1}\,K^{-1}}$$

$$\rho\simeq 10^3\,\mathrm{kg\,m^{-3}}$$

### Q66

> [!INDICATION]
> Mettre toutes les données en unités SI, puis calculer la diffusivité thermique. Évaluer séparément la longueur issue de la capillarité et l’épaisseur du profil thermique.

#### Solution

Avec $T_0\simeq 273\,\mathrm K$, $L\simeq 3\times10^5\,\mathrm{J\,kg^{-1}}$ et $V\simeq 10^{-5}\,\mathrm{m\,s^{-1}}$, les longueurs caractéristiques valent

$$d_0=\frac{\gamma T_0c}{\rho L^2}$$

$$\boxed{d_0\simeq 4\times10^{-10}\,\mathrm m}$$

$$\delta_\ell=\frac{\lambda_\ell}{\rho c V}$$

$$\boxed{\delta_\ell\simeq 2\times10^{-2}\,\mathrm m}$$

### Q67

> [!INDICATION]
> Une longueur typique peut être associée au mode qui croît le plus vite. Déterminer sa longueur d’onde à partir de la dispersion et la comparer à l’échelle de coupure.

#### Solution

Avec $n\simeq 1$, la coupure vaut $\lambda_c\simeq 3\times10^{-5}\,\mathrm m$. Dans le régime linéaire, la longueur caractéristique qui se dégage le plus vite correspond au maximum de $\sigma$ calculé en Q63.

$$\lambda_m=\sqrt{3}\,\lambda_c$$

Avec les valeurs intermédiaires avant arrondi, on trouve $\lambda_m\simeq 5\times10^{-5}\,\mathrm m$. **L’échelle typique prédite est de quelques dizaines de micromètres.**

> [!METHODE]
> Le bord de la bande est donné par un zéro du taux de croissance. L’échelle sélectionnée au début de l’évolution peut être estimée par le maximum du taux, à condition que les perturbations initiales contiennent ce mode. L’épaisseur et la forme d’une dendrite développée relèvent ensuite d’un régime non linéaire.

### Q68

> [!INDICATION]
> Repérer dans la dispersion le terme proportionnel à la tension superficielle. Vérifier comment il modifie le taux de croissance et la taille minimale des structures.

#### Solution

Comme $d_0$ est proportionnel à $\gamma$, la tension superficielle renforce le terme négatif en $k^3$ de $\sigma(k)$. Elle augmente $\lambda_c$ et réduit l'intervalle des nombres d'onde instables. La correction de Gibbs-Thomson abaisse la température d’équilibre au sommet des saillies convexes, surtout pour les fortes courbures. À température du liquide donnée, elle réduit ainsi le sous-refroidissement local qui favorise leur croissance. **La tension superficielle stabilise les courtes longueurs d'onde.**

## Bilan

Les trois problèmes illustrent trois calculs de stabilité à savoir refaire.

| Système | Grandeur qui évolue | Calcul à reproduire |
| --- | --- | --- |
| Encensoir | L’enveloppe d’une oscillation | Identifier l’harmonique presque résonante, former le petit système homogène et chercher le passage de son exposant par zéro. |
| Filament | L’écart de température au point fixe | Construire le bilan des puissances, linéariser son membre de droite et lire son signe sur les pentes des courbes. |
| Front de solidification | L’amplitude d’un relief de longueur d’onde donnée | Étudier le signe du taux de croissance et placer sa coupure ainsi que son maximum sur des axes légendés. |

Pour vérifier ces raisonnements, reprendre le cas sans excitation pour l’oscillateur, sans courant pour le filament et sans courbure pour l’interface. Dans un bilan thermique, distinguer le volume qui stocke l’énergie des surfaces qui la laissent passer. Aux frontières de stabilité, un taux linéaire nul indique un seuil. Les termes d’ordre supérieur ou le protocole de pilotage interviennent alors dans le comportement effectif.

Entraînement possible sur le sujet lui-même. Reconstituer de mémoire les trois tracés de seuil, puis vérifier les unités d’une largeur en pulsation, d’un taux de création d’entropie par longueur et d’un nombre d’onde de coupure. Enfin, expliquer en une phrase par problème la rétroaction qui permet à une petite fluctuation de croître.
