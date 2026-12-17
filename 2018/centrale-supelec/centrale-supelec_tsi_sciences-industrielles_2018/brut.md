# Centrale-Supélec TSI — Sciences industrielles 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

La dépose de bagages automatisée doit coucher un bagage de masse maximale 50 kg sans que son mouvement dépasse 1 260 mm de hauteur. Le cycle du basculeur dure 8 s. La partie I présente ces exigences ; les parties II et III étudient le guidage du chariot et le dimensionnement du motoréducteur. La partie IV détermine la fréquence d'alimentation de la machine asynchrone (MAS) par trois méthodes. La partie V examine l'influence de la modélisation de la charge.

## Partie II — Validation de l’exigence de compacité du DBA

### Q1
#### Solution

Comptons l'inclinaison $\alpha$ de la base $OAB$ depuis l'horizontale $\vec x_0$. Les segments $OA$ et $AB$ ont même direction et même sens ; $BC$ est perpendiculaire à $AB$. La projection verticale de $\overrightarrow{OC}=\overrightarrow{OA}+\overrightarrow{AB}+\overrightarrow{BC}$ donne

$$\boxed{y_C=(r+b)\sin\alpha+h\cos\alpha}$$

En repérage par l'angle complémentaire $\beta$ de la base avec la verticale, la même altitude s'écrit $(r+b)\cos\beta+h\sin\beta$.

### Q2
#### Solution

Le maximum est atteint lorsque $\overrightarrow{OC}$ est vertical, position traversée pendant la rotation. C'est aussi la position définie par $\tan\alpha=(r+b)/h$, soit $\alpha\simeq60{,}8^\circ$ depuis l'horizontale. Par le théorème de Pythagore,

$$y_{C,\max}=\sqrt{(r+b)^2+h^2}$$

Avec $r+b=1\,200\ \mathrm{mm}$ et $h=670\ \mathrm{mm}$, on trouve **1 374 mm**, soit **114 mm au-dessus de la limite**. La rotation simple ne respecte pas l'exigence 1.3.

### Q3
#### Solution

Pour $G_1$ guidé par la rampe curviligne, **la trajectoire de $C_1$ est curviligne**. C'est le profil décalé de la rampe, d'une distance égale au rayon du galet suivant la normale au contact.

### Q4
#### Solution

Pour $G_2$ guidé par la rampe rectiligne descendante, le décalage normal est constant : **$C_2$ décrit un segment de droite parallèle à cette rampe**.

### Q5
#### Solution

Il faut comparer le sommet de la courbe de la figure 7, sur tout l'intervalle de 0 à 3 s, à $1{,}260\ \mathrm m$. **La conclusion visée pour le guidage à deux rampes est le respect de l'exigence 1.3** : une trajectoire contenue dans la plage graduée, jusqu'à $1{,}25\ \mathrm m$, reste sous la limite. L'extrait conserve les graduations mais pas le trait de la courbe ; il ne permet pas de mesurer le sommet ni la marge effective.

## Partie III — Dimensionnement du moteur

### III.A — Recherche de la vitesse de rotation maximale en vue du dimensionnement de la machine triphasée

### Q6
#### Solution

Le déplacement angulaire vaut l'aire du trapèze de vitesse. Pour le premier demi-tour,

$$\pi=\omega_{\max}\left(\frac{t_1}{2}+t_2-t_1+\frac{t_3-t_2}{2}\right)$$

D'où

$$\boxed{\omega_{\max}=\frac{2\pi}{t_3+t_2-t_1}\simeq1{,}257\ \mathrm{rad\,s^{-1}}}$$

Le second trapèze donne le même résultat : la somme de ses bases temporelles est $(t_7-t_4)+(t_6-t_5)=5\ \mathrm s$.

### Q7
#### Solution

Avec $k=\omega_r/\omega_{\mathrm{mot}}=1/107{,}7$, la vitesse maximale du moteur est $\omega_{\mathrm{mot,max}}=\omega_{\max}/k$, soit **$135{,}3\ \mathrm{rad\,s^{-1}}$**. En tours par minute :

$$\boxed{N_{\mathrm{mot,max}}=\frac{60}{2\pi}\frac{\omega_{\max}}{k}\simeq1\,292\ \mathrm{tr\,min^{-1}}}$$

### III.B — Recherche du couple moteur maximal en vue du dimensionnement de la machine asynchrone

### Q8
#### Solution

Notons un torseur réduit en $P$ par $(\vec F\,;\vec M_P)_P$. Chaque contact sphère-plan parfait transmet une force normale, sans moment au contact :

$$T^{1}_{S_0\to S_1}=(N_1\vec x_{11}\,;\vec 0)_{A_1}$$

$$T^{2}_{S_0\to S_1}=(N_2\vec x_{12}\,;\vec 0)_{A_2}$$

**Ce sont des glisseurs** pour des réactions non nulles.

### Q9
#### Solution

Les deux supports passent par $I$. Les moments des deux réactions en $I$ sont donc nuls. La somme s'écrit

$$T^{1}_{S_0\to S_1}+T^{2}_{S_0\to S_1}=(N_1\vec x_{11}+N_2\vec x_{12}\,;\vec 0)_I$$

**C'est un glisseur dont le support passe par $I$**, les deux normales étant non parallèles et la résultante non nulle dans la configuration chargée.

### Q10
#### Solution

La bielle, de poids négligé, est en équilibre sous les seules forces de ses deux pivots en $B$ et $D$. Ces forces sont opposées et portées par $(BD)$. Ainsi,

$$T_{S_2\to S_1}=(\lambda_B\vec x_2\,;\vec 0)_B$$

**$F_B=|\lambda_B|$** est la norme de l'effort axial.

### Q11
#### Solution

Pour $S_1$, les réactions des rampes ont un moment nul en $I$. Le théorème du moment statique suivant $\vec z_0$ donne

$$L_2\lambda_B\sin(\alpha_2-\alpha_{12})-mgx_G=0$$

Dans la configuration indiquée, $\lambda_B<0$. La bielle exerce en $B$ la force $-F_B\vec x_2$, avec

$$\boxed{F_B=\frac{mgx_G}{L_2\sin(\alpha_{12}-\alpha_2)}}$$

### Q12
#### Solution

La bielle exerce donc sur la manivelle, en $D$, la force $+F_B\vec x_2$. En isolant $S_3$ et en prenant le moment en $E$, on élimine la réaction du pivot. Le moment de la force en $D$ suivant $\vec z_0$ vaut $RF_B\sin(\alpha_2-\alpha_3)$. D'où

$$\boxed{C_{\mathrm{red}}-RF_B\sin(\alpha_3-\alpha_2)=0}$$

### Q13
#### Solution

En substituant le résultat de Q11,

$$\boxed{C_{\mathrm{red}}=\frac{Rmgx_G}{L_2}\frac{\sin(\alpha_3-\alpha_2)}{\sin(\alpha_{12}-\alpha_2)}}$$

Avec $m=80\ \mathrm{kg}$, $x_G=0{,}506\ \mathrm m$ et $L_2=0{,}140\ \mathrm m$, on obtient $F_B\simeq2{,}94\ \mathrm{kN}$. Pour $R=0{,}086\ \mathrm m$ et $\alpha_3-\alpha_2=88^\circ$, le **couple maximal en sortie vaut environ $252\ \mathrm{N\,m}$**.

### Q14
#### Solution

Pour le réducteur idéal, $C_m\omega_{\mathrm{mot}}=C_{\mathrm{red}}\omega_r$. Le couple à fournir en entrée vaut donc

$$\boxed{C_m=kC_{\mathrm{red}}\simeq2{,}34\ \mathrm{N\,m}}$$

### III.C — Validation du choix de la motorisation du basculeur et détermination des caractéristiques du variateur

### Q15
#### Solution

Dans le modèle de dimensionnement, la puissance mécanique fournie par la MAS est $p(t)=C_r(t)\omega_{\mathrm{mot}}(t)$, avec le couple signé de la figure A. Le module de la puissance au palier vaut $P_0=2{,}34\times135{,}3\simeq316{,}6\ \mathrm W$. Les points à placer sont :

| $t$ (s) | 0 | 0,5 | 2,5 | 3 | 5 | 5,5 | 7,5 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $p$ (W) | 0 | 317 | 317 | 0 | 0 | −317 | −317 | 0 |

Les paliers sont horizontaux. Sur les raccordements, multiplier les ordonnées instantanées : avec des rampes de couple et de vitesse homothétiques, de facteur normalisé $s$ variant entre 0 et 1, la puissance est $+P_0s^2$ au premier mouvement et $-P_0s^2$ au second.

**Le choix de la MAS convient pour ce cycle modélisé** : $317<730$ en watts, $1\,292<1\,430$ en tours par minute et $2{,}34<4{,}9$ en newtons-mètres.

### Q16
#### Solution

- **De 0 à 3 s : fonctionnement moteur.** En mouvement, vitesse et couple sont positifs ; la MAS fournit de l'énergie mécanique.
- **De 5 à 8 s : fonctionnement générateur.** La rotation conserve son sens mais le couple est négatif ; le mécanisme entraîne la MAS, qui le freine.

La puissance mécanique est nulle aux instants d'arrêt.

### Q17
#### Solution

Le variateur doit **accepter les deux signes de puissance côté machine** : deux quadrants suffisent pour une vitesse de même signe et des couples de signes opposés. Une structure à récupération comprend un redresseur actif triphasé réversible, un bus continu à condensateur et un onduleur triphasé à modulation de largeur d'impulsions (MLI). Si le renvoi au réseau n'est pas demandé, un pont de diodes en entrée et un hacheur de freinage sur résistance au niveau du bus permettent de dissiper l'énergie reçue.

## Partie IV — Paramétrage du variateur de vitesse associé à la machine asynchrone du basculeur

### IV.A — Problématique, objectif et démarches d’études

On cherche la fréquence qui donne la vitesse mécanique $\Omega_* = 135{,}3\ \mathrm{rad\,s^{-1}}$ au palier, compte tenu du glissement.

### IV.B — Détermination des valeurs des paramètres du schéma équivalent d’un enroulement statorique de la MAS

### Q18
#### Solution

Pour la plaque $230/400\ \mathrm V$, **un enroulement est prévu pour $V=230\ \mathrm V$ efficaces**. Le réseau délivre $400\ \mathrm V$ entre phases. Le **couplage étoile** applique à chaque enroulement $400/\sqrt{3}\simeq230\ \mathrm V$ ; le triangle lui appliquerait $400\ \mathrm V$.

### Q19
#### Solution

La vitesse synchrone $N_s=60f/p$ doit être proche de la vitesse nominale en charge, et supérieure à celle-ci en fonctionnement moteur. À 50 Hz, c'est $1\,500\ \mathrm{tr\,min^{-1}}$ qui correspond aux $1\,430\ \mathrm{tr\,min^{-1}}$ de la plaque. Ainsi **$p=2$ paires de pôles**, et

$$\boxed{\Omega_s=\frac{2\pi f}{p}\simeq157{,}1\ \mathrm{rad\,s^{-1}}}$$

### Q20
#### Solution

Le schéma par phase donne $I^2=V^2/[(R/g)^2+X^2]$. La puissance active transmise au rotor est

$$P_{\mathrm{tr}}=3\frac Rg I^2$$

Les pertes Joule rotoriques valent $3RI^2=gP_{\mathrm{tr}}$. Sans pertes mécaniques, $C_m\Omega=(1-g)P_{\mathrm{tr}}$. Or $\Omega=(1-g)\Omega_s$, d'où $P_{\mathrm{tr}}=C_m\Omega_s$ et, par continuité aux points limites,

$$\boxed{C_m=\frac{3V^2}{\Omega_s}\frac{R/g}{(R/g)^2+X^2}}$$

### Q21
#### Solution

En multipliant numérateur et dénominateur de la fraction par $g^2$, la dépendance en $g$ est celle de $Rg/(R^2+X^2g^2)$. Sa dérivée est du signe de $R^2-X^2g^2$. Sur la branche moteur, le maximum est atteint pour

$$\boxed{g_{\max}=\frac RX}$$

En substituant ce glissement :

$$\boxed{C_{\max}=\frac{3V^2}{2\Omega_s X}}$$

Le glissement $-R/X$ correspond au minimum sur la branche génératrice.

### Q22
#### Solution

La plaque donne $C_{\max}=2{,}6C_n=12{,}74\ \mathrm{N\,m}$. On en déduit, à 50 Hz,

$$\boxed{X=\frac{3V^2}{2\Omega_s C_{\max}}\simeq39{,}65\ \Omega}$$

### Q23
#### Solution

Au démarrage, le rotor est immobile, donc **$g_d=1$**. D'après Q20,

$$\boxed{C_d=\frac{3V^2}{\Omega_s}\frac{R}{R^2+X^2}}$$

### Q24
#### Solution

On a $C_d=1{,}16C_n\simeq5{,}684\ \mathrm{N\,m}$. Posons $H=3V^2/(\Omega_s C_d)$. L'équation à résoudre est

$$R^2-HR+X^2=0$$

Les deux racines $(H\pm\sqrt{H^2-4X^2})/2$ valent environ $9{,}34\ \Omega$ et $168{,}4\ \Omega$. **On retient $R\simeq9{,}3\ \Omega$**, la petite racine prescrite.

### IV.C — Détermination de l’expression du couple résistant exercé par le mécanisme sur l’arbre de la MAS

### Q25
#### Solution

Pour la loi $C_r=K_r\omega_{\mathrm{mot}}$ du premier mouvement, le point de palier de la figure 15 donne

$$\boxed{K_r=\frac{2{,}34}{135{,}3}\simeq1{,}73\times10^{-2}\ \mathrm{N\,m\,s\,rad^{-1}}}$$

### IV.D — Détermination de la valeur de réglage du paramètre fréquence du variateur par résolution simplifiée

### Q26
#### Solution

Avec $C_r$ compté positivement lorsqu'il résiste à la rotation positive, le théorème du moment dynamique sur l'arbre moteur s'écrit

$$\boxed{J_e\frac{\mathrm d\omega_{\mathrm{mot}}}{\mathrm dt}=C_m-C_r}$$

En régime permanent à vitesse constante, la dérivée est nulle : **$C_m=C_r$**.

### Q27
#### Solution

À la vitesse demandée, $C_r=2{,}34\ \mathrm{N\,m}$. Dans la caractéristique simplifiée, avec $V=230\ \mathrm V$ et $R=9{,}3\ \Omega$, on remplace $g$ par $1-p\Omega_*/\omega$. En posant $a=C_rR/(3pV^2)$, il vient

$$a\omega^2-\omega+p\Omega_*=0$$

La racine de faible glissement est $\omega=2p\Omega_* /(1+\sqrt{1-4ap\Omega_*})$ ; l'autre est hors de la partie utile. Ainsi **$\omega\simeq275{,}8\ \mathrm{rad\,s^{-1}}$** et

$$\boxed{F_{\mathrm{par}}=\frac{\omega}{2\pi}\simeq43{,}90\ \mathrm{Hz}}$$

Cette première valeur utilise la tension nominale dans la formule simplifiée. Si l'on y applique déjà la loi $V/f$ constant introduite en Q28, elle donne $44{,}14\ \mathrm{Hz}$.

### IV.E — Détermination de la valeur de réglage du paramètre fréquence du variateur par résolution numérique

### Q28
#### Solution

Comme $\Omega_s=2\pi f/p$ et $X=2\pi fL$, le maximum de couple s'écrit

$$C_{\max}=\frac{3p}{8\pi^2 L}\left(\frac Vf\right)^2$$

**La commande à $V/f$ constant conserve le couple maximal** dans ce modèle et dans la plage où la tension demandée est disponible. Le coefficient par enroulement vaut

$$\boxed{K_f=\frac{230}{50}=4{,}60\ \mathrm{V\,Hz^{-1}}}$$

### Q29
#### Solution

Posons $d=2\pi f-p\omega_{\mathrm{mot}}$, de sorte que $g=d/(2\pi f)$. En substituant $V=K_f f$ et $X=2\pi fL$ dans le résultat de Q20, on obtient

$$\boxed{C_m(f,\omega_{\mathrm{mot}})=\frac{3pR K_f^2}{4\pi^2}\frac{d}{R^2+L^2d^2}}$$

### Q30
#### Solution

La vitesse $\Omega_*$ est imposée, la fréquence $F$ est l'inconnue. La fonction du programme doit renvoyer l'écart de couples

$$\boxed{\texttt{f}(F)=C_m(F,\Omega_*)-K_r\Omega_*}$$

### Q31
#### Solution

```python
import math

def dichotomie(f, vmin, vmax, epsilon):
    while vmax - vmin >= epsilon:
        vmed = (vmax + vmin) / 2
        if f(vmin) * f(vmed) <= 0:
            vmax = vmed
        else:
            vmin = vmed
    return (vmin + vmax) / 2

V = 230
p = 2
R = 9.3
X = 39.65
L = X / (2 * math.pi * 50)
omegamot = 135.3
Kr = 2.34 / omegamot
Kf = V / 50

def f(F):
    d = 2 * math.pi * F - p * omegamot
    Cm = (3 * p * R * Kf**2 / (4 * math.pi**2)) * d / (R**2 + (L*d)**2)
    Cr = Kr * omegamot
    return Cm - Cr

a = 1
b = 50
epsilon = 0.001
Fpar = dichotomie(f, a, b, epsilon)
print("Fpar = ", Fpar)
```

### Q32
#### Solution

Avec les arrondis de Q31, l'affichage est `Fpar =  44.15351104736328`, soit **$F_{\mathrm{par}}\simeq44{,}15\ \mathrm{Hz}$**. L'intersection des caractéristiques correspond à $(135{,}3\ \mathrm{rad\,s^{-1}}\,;\,2{,}34\ \mathrm{N\,m})$. Pour retrouver la fréquence sur la figure C, c'est l'abscisse du **zéro de $C_m$**, soit la vitesse synchrone proche de $138{,}7\ \mathrm{rad\,s^{-1}}$, qu'il faut multiplier par $p/(2\pi)$.

### IV.F — Détermination de la valeur de réglage du paramètre fréquence du variateur par simulation du modèle acausal

### Q33
#### Solution

Pour **Gear Box**, le rapport vitesse d'entrée sur vitesse de sortie vaut **107,7** ; le gain de vitesse sortie/entrée est $k=1/107{,}7$.

Le **Rotational Damper** est en sortie de réducteur. Si $D$ est son coefficient, la conservation de la puissance dissipée impose $D\omega_r^2=K_r\omega_{\mathrm{mot}}^2$. Il faut régler

$$\boxed{D=\frac{K_r}{k^2}\simeq2{,}01\times10^2\ \mathrm{N\,m\,s\,rad^{-1}}}$$

### Q34
#### Solution

Les points voisins de la cible sur la figure 19 sont approximativement $(42\ \mathrm{Hz}\,;\,131\ \mathrm{rad\,s^{-1}})$ et $(44\ \mathrm{Hz}\,;\,137\ \mathrm{rad\,s^{-1}})$. Une interpolation locale donne

$$\boxed{F_{\mathrm{par}}\simeq42+(44-42)\frac{135{,}3-131}{137-131}\simeq43{,}4\ \mathrm{Hz}}$$

### IV.G — Synthèse des résultats

### Q35
#### Solution

Les trois réglages sont respectivement **43,90 Hz** (simplifié à tension nominale), **44,15 Hz** (numérique à $V/f$ constant) et **environ 43,4 Hz** (simulation). En conservant l'interpolation non arrondie, les écarts deux à deux sont d'environ $0{,}25$, $0{,}47$ et $0{,}72\ \mathrm{Hz}$, soit **moins de 2 %**. Ils ne remettent pas en cause le dimensionnement pour un cycle de l'ordre de 8 s. La conformité à une durée stricte se vérifie sur le cycle complet : la seule comparaison des fréquences de palier ne fournit pas une tolérance sur le temps.

## Partie V — Conclusions

### Q36
#### Solution

**Le principe d'équilibre des couples ne change pas, mais le modèle de charge à y introduire change.** Le couple du mécanisme réel dépend de sa configuration ; $2{,}34\ \mathrm{N\,m}$ est un maximum de dimensionnement et non une valeur nécessairement entretenue pendant tout le palier. Un calcul au maximum reste possible pour le cas défavorable. Pour conserver exactement la même vitesse malgré une variation du couple, il faudrait adapter la fréquence ; pour choisir une fréquence de palier unique, il faut vérifier le temps de cycle obtenu avec la charge réelle.

### Q37
#### Solution

Pour une charge non linéaire connue $C_r(\Omega)$, on peut toujours calculer **le zéro de $C_m(F,\Omega_*)-C_r(\Omega_*)$**, sans inversion analytique de la loi de charge. Une loi tabulée peut également être exploitée par interpolation.

Si la charge dépend aussi de la position, **le modèle acausal** permet de remplacer l'amortisseur linéaire par la loi de couple ou par le mécanisme lui-même. Il résout conjointement les équations électriques et mécaniques ; on vérifie les vitesses, les angles parcourus et la durée du cycle, plutôt qu'un seul point de fonctionnement.

## Bilan

La rotation simple dépasse le gabarit de 114 mm, ce qui justifie l'étude du guidage à deux rampes. La MAS de 730 W satisfait les besoins modélisés en vitesse, en couple et en puissance, à condition que le variateur gère le freinage générateur. Le réglage de départ est voisin de **44 Hz** ; sa validation finale porte sur le demi-tour effectué à chaque mouvement et sur la durée du cycle en charge.
