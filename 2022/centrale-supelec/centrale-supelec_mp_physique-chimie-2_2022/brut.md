# Centrale-Supélec MP — Physique-chimie 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/031e93ea2d46f51e8f8c1fc75e9674fe8969e2fd#diff-d56c3e94af9de85a009007cfcbe787f39e370d757c68b649b79612aa2c41a2ff) |

## Présentation du sujet

L'épreuve dure quatre heures, calculatrice autorisée. Ses 47 questions portent sur quatre fonctions d'une bouée houlographe : protéger sa coque de la corrosion, maintenir un accéléromètre vertical, filtrer son signal et mesurer l'inclinaison de la bouée par induction mutuelle.

## Partie I — Prévention de la corrosion

### I.A — Thermodynamique de la corrosion du fer

### Q1
#### Solution

Les potentiels croissants favorisent les degrés d'oxydation croissants. À degré d'oxydation fixé, les formes hydrolysées se rencontrent du côté des pH élevés.

| Étage du diagramme | Domaines à inscrire de gauche à droite |
|---|---|
| Inférieur, fer au degré 0 | $\mathrm{Fe(s)}$ |
| Intermédiaire, fer au degré II | $\mathrm{Fe^{2+}(aq)}$, puis $\mathrm{Fe(OH)_2(s)}$, puis $\mathrm{HFeO_2^-(aq)}$ en milieu très basique |
| Supérieur, fer au degré III | $\mathrm{Fe^{3+}(aq)}$ en milieu très acide, puis $\mathrm{FeOOH(s)}$ |

### Q2
#### Solution

Soit $E_f$ l'ordonnée de la frontière horizontale $\mathrm{Fe^{2+}/Fe}$ sur l'échelle de l'électrode standard à hydrogène (ESH). Avec $c^\circ=1\ \mathrm{mol\,L^{-1}}$, la relation de Nernst donne
$$E_f=E^\circ+\frac{0{,}06\ \mathrm V}{2}\log_{10}(C_{\rm tra}/c^\circ).$$
Sur la figure A, on lit $E_f\simeq-0{,}65\ \mathrm V$. Ainsi,
$$
\begin{aligned}
E^\circ(\mathrm{Fe^{2+}/Fe})&=E_f+0{,}18\ \mathrm V\\
&\simeq-0{,}47\ \mathrm V.
\end{aligned}
$$

La frontière verticale $\mathrm{Fe^{2+}/Fe(OH)_2}$ se situe à $p\simeq9{,}5$. À l'apparition du précipité, $K_s=(C_{\rm tra}/c^\circ)10^{2(p-14)}$, d'où
$$
\begin{aligned}
\mathrm pK_s&=34-2p\\
&\simeq15.
\end{aligned}
$$

### Q3
#### Solution

La demi-équation de réduction est
$$\mathrm{FeOOH(s)}+3\mathrm{H^+}+e^-\rightleftharpoons\mathrm{Fe^{2+}}+2\mathrm{H_2O}.$$
À activité de $\mathrm{Fe^{2+}}$ fixée, le terme dépendant du pH dans le potentiel de Nernst est $-3(0{,}06\ \mathrm V)\,\mathrm{pH}$. **La pente est de $-0{,}18\ \mathrm V$ par unité de pH.**

### Q4
#### Solution

À pH 7, le milieu oxygéné est oxydant et la forme ferrique stable est $\mathrm{FeOOH(s)}$. Le dioxygène est réduit et le fer passe du degré 0 au degré III. Le bilan thermodynamique est
$$\boxed{4\mathrm{Fe(s)}+3\mathrm{O_2}+2\mathrm{H_2O}\longrightarrow4\mathrm{FeOOH(s)}}.$$

### I.B — Cinétique de la corrosion de l'acier

### Q5
#### Solution

On utilise un **potentiostat à trois électrodes**, plongeant dans la même solution de NaCl saturée en dioxygène à pH 8,2. Voici les connexions externes, avec l'acier comme borne commune des deux circuits.

```text
Acier ─┬── ampèremètre ── générateur commandé ── platine
       └── voltmètre à grande impédance ──────── ECS
```

| Connexion | Électrode et fonction |
|---|---|
| Travail | Pièce d'acier de surface exposée $S$ |
| Référence | Électrode au calomel saturé (ECS), jonction proche de l'acier ; mesure de tension à très grande impédance |
| Contre-électrode | Platine ; fermeture du circuit de courant avec l'acier |

Le potentiostat balaie la consigne $U=E_{\rm acier}-E_{\rm ECS}$ en ajustant le courant entre travail et contre-électrode. Il enregistre ce courant $I$, compté positivement pour une oxydation de l'acier. On trace $j=I/S$ en fonction de $U$. Le courant dans la référence est négligeable.

### Q6
#### Solution

- **(a), branche anodique :** $\mathrm{Fe(s)}\longrightarrow\mathrm{Fe^{2+}}+2e^-$.
- **(b), branche cathodique avec palier :** $\mathrm{O_2}+2\mathrm{H_2O}+4e^-\longrightarrow4\mathrm{OH^-}$. L'apport de dioxygène limite le courant.
- **(c), potentiels très négatifs :** la réduction de l'eau, $2\mathrm{H_2O}+2e^-\longrightarrow\mathrm{H_2}+2\mathrm{OH^-}$, s'ajoute à celle du dioxygène. Elle explique la nouvelle augmentation de $|j|$.

### Q7
#### Solution

Pour $p_{\mathrm{H_2}}=p^\circ$, le potentiel d'équilibre est $-0{,}06\times8{,}2=-0{,}492\ \mathrm V$ par rapport à l'ESH, soit $-0{,}742\ \mathrm V$ par rapport à l'ECS. Le coude où le courant cathodique plonge, au début de la branche hydrogène de la figure 2, se situe vers $U_H=-0{,}95\ \mathrm V$ par rapport à l'ECS. La surtension signée est donc
$$\boxed{\eta_c=U_H+0{,}742\ \mathrm V\simeq-0{,}21\ \mathrm V}.$$

### Q8
#### Solution

Sur **chacune des trois courbes** de la figure B, entourer la portion cathodique aplatie avant la descente aux potentiels les plus négatifs. Les intervalles ci-dessous repèrent les portions à entourer. Le palier à $2\ \mathrm{m\,s^{-1}}$ reste incliné.

| Vitesse ($\mathrm{m\,s^{-1}}$) | Potentiel par rapport à l'ECS ($\mathrm V$) |
|---:|---:|
| 0 | de $-0{,}94$ à $-0{,}79$ |
| 2 | de $-0{,}81$ à $-0{,}73$ |
| 5 | de $-0{,}73$ à $-0{,}69$ |

### Q9
#### Solution

L'écoulement renouvelle la solution près du métal et amincit la couche de diffusion. À concentration de dioxygène inchangée au loin, le flux de $\mathrm{O_2}$ vers la surface, donc le courant cathodique limite en valeur absolue, augmente. En corrosion libre, le courant anodique doit compenser le courant cathodique : **la dissolution du métal est accélérée**.

### I.C — Protection par anode sacrificielle

### Q10
#### Solution

| Cadre de la figure C | Espèce à inscrire |
|---|---|
| Haut, à gauche | $\mathrm{OH^-(aq)}$, produit à la surface de l'acier |
| Haut, au milieu | $\mathrm{O_2(aq)}$, réduit à la surface de l'acier |
| Haut, à droite | $\mathrm{Al^{3+}(aq)}$, produit à la surface de l'aluminium |
| Intérieur du métal | $e^-$, de l'aluminium vers l'acier |

L'aluminium est l'anode consommée ; l'acier est polarisé cathodiquement. Le courant dans l'eau est ionique.

### Q11
#### Solution

Au potentiel commun $U_*$, le courant extérieur est nul. Pour des surfaces égales,
$$\boxed{j_{\rm corr}=j_{\rm Al}(U_*)=-j_{\rm acier}(U_*)}.$$
Il faut réfléchir la branche cathodique de l'acier par rapport à $j=0$ et lire l'ordonnée de son intersection avec la branche anodique de l'aluminium.

Sur la figure 2, l'intersection se situe vers $U_*=-0{,}75\ \mathrm V$ par rapport à l'ECS. On lit **$j_{\rm corr}\simeq1{,}6\times10^{-5}\ \mathrm{A\,cm^{-2}}$**.

### Q12
#### Solution

Pour une surface $S$, l'aluminium perdu a pour masse $\rho_{\rm Al}S\Delta e_{\rm Al}$. Chaque mole dissoute libère une charge $3\mathcal F$. Ainsi,
$$\boxed{\frac{\Delta e_{\rm Al}}{\Delta t}=\frac{M_{\rm Al}j_{\rm corr}}{3\mathcal F\rho_{\rm Al}}}.$$
Le coefficient en unités SI vaut $3{,}43\times10^{-11}\ \mathrm{m^3\,C^{-1}}$. Pour une année,
$$\boxed{\Delta e_{\rm Al}=0{,}108\ \mathrm{mm}\ \frac{j_{\rm corr}}{10^{-5}\ \mathrm{A\,cm^{-2}}}}.$$
Avec la valeur lue en Q11, on trouve **environ $0{,}17\ \mathrm{mm}$ en un an**.

### Q13
#### Solution

À ce rythme, la perte en trois ans serait de l'ordre de $0{,}52\ \mathrm{mm}$, très inférieure aux $30\ \mathrm{mm}$ disponibles. Consommer toute l'épaisseur en trois ans correspondrait à $10\ \mathrm{mm\,an^{-1}}$, soit environ $9{,}2\times10^{-4}\ \mathrm{A\,cm^{-2}}$ **sur l'anode**.

La surface géométrique de la sphère est $\pi D^2\simeq1{,}54\ \mathrm{m^2}$, soit environ 510 fois $30\ \mathrm{cm^2}$. Pour la bouée, c'est **l'intensité**, non la densité de courant, qui se conserve :
$$S_{\rm anodes}j_{\rm Al}=S_{\rm acier,actif}|j_{\rm acier}|.$$
Une petite surface anodique alimentant une grande surface cathodique peut s'user bien plus vite qu'en Q12. Immersion partielle, passivation, vitesse de l'eau, nombre d'anodes et renouvellement préventif interdisent de déduire une durée exacte des seules dimensions.

## Partie II — La plateforme stabilisatrice

### II.A — Flottabilité

### Q14
#### Solution

Le poids est $\rho V\vec g$ et la poussée $-\rho_\ell V\vec g$. Pour le solide homogène complètement immergé, leurs points d'application coïncident. La résultante est
$$\boxed{\vec F=(\rho-\rho_\ell)V\vec g}.$$
Lâché au repos, le solide **coule** si $\rho>\rho_\ell$ et **remonte** si $\rho<\rho_\ell$ ; dans ce dernier cas, à l'équilibre en surface, la fraction immergée vaut $\rho/\rho_\ell$ si l'on néglige l'air. Pour $\rho=\rho_\ell$, la flottabilité est neutre.

### Q15
#### Solution

Dans le référentiel en translation accélérée, la force d'inertie par unité de masse est $-\vec a_e$. Le liquide au repos vérifie $\nabla p=\rho_\ell(\vec g-\vec a_e)$. La poussée est donc **l'opposée du poids apparent du fluide déplacé** :
$$\boxed{\vec\Pi=-m_{\text{déplacé}}(\vec g-\vec a_e)}.$$
Elle s'applique toujours au centre de masse du fluide déplacé.

### II.B — Horizontalité statique de la plateforme

### Q16
#### Solution

Posons $\delta m_i=(\rho_i-\rho_\ell)V_i$. Le poids et la poussée sur chaque partie ont pour résultante $\delta m_i\vec g$ en $G_i$. Comme $\delta m_0=0$,
$$\boxed{\vec R=(\delta m_1+\delta m_2)\vec g}.$$
$$\boxed{\vec\Gamma_C=(\delta m_1\overrightarrow{CG_1}+\delta m_2\overrightarrow{CG_2})\wedge\vec g}.$$
La tension, non incluse dans $\vec R$, a un moment nul en $C$.

### Q17
#### Solution

La compensation des propensions à flotter et à couler s'écrit $\vec R=\vec 0$, soit
$$\boxed{(\rho_\ell-\rho_1)V_1=(\rho_2-\rho_\ell)V_2}.$$

### Q18
#### Solution

On a $\delta m_2=-\delta m_1=M_m$ avec
$$\boxed{M_m=(\rho_2-\rho_\ell)V_2>0}.$$
La différence $\overrightarrow{CG_2}-\overrightarrow{CG_1}$ vaut $\overrightarrow{G_1G_2}$. Il reste un couple, indépendant du point de réduction :
$$\boxed{\vec\Gamma_C=M_m\overrightarrow{G_1G_2}\wedge\vec g}.$$

### Q19
#### Solution

Considérons un dipôle rigide portant les charges $-q$ et $+q$ respectivement en $G_1$ et $G_2$. Dans un champ électrique uniforme $\vec E$, sa résultante électrique est nulle.

Les correspondances sont $q\leftrightarrow M_m$, $\vec E\leftrightarrow\vec g$ et $\vec p=q\overrightarrow{G_1G_2}\leftrightarrow M_m\overrightarrow{G_1G_2}$. Le couple électrique **$\vec p\wedge\vec E$** correspond exactement à celui de Q18.

### Q20
#### Solution

Si $\alpha$ est l'angle entre $\overrightarrow{G_1G_2}$ et $\vec g$, l'énergie potentielle, à une constante près, est $-M_mG_1G_2\,g\cos\alpha$. Elle est minimale pour **$\overrightarrow{G_1G_2}$ vertical, dirigé vers le bas** ; l'équilibre opposé est instable.

```text
G1 ↑                        ↑ G1
    ╲                       ╱
     G2 ↓              ↓ G2
rappel horaire       rappel antihoraire
```

Dans les deux inclinaisons autour de la position stable, les forces ramènent $G_2$ à la verticale sous $G_1$.

### Q21
#### Solution

La vis déplace latéralement du métal, donc le centre de la contribution lourde. On la règle pour que la droite joignant les centres des contributions légère et lourde soit **perpendiculaire au disque**. Son alignement stable avec la verticale assure alors l'horizontalité de la plateforme.

### II.C — Oscillations du pendule et longueur effective

### Q22
#### Solution

Le moment cinétique en $O$ autour de l'axe de rotation vaut $m_{\rm eff}\ell^2\dot\theta$. La tension n'a pas de moment ; le poids apparent fournit le moment $-m_{\rm app}g\ell\sin\theta$. D'où, en linéarisant,
$$\boxed{\ddot\theta+\omega_0^2\theta=0}.$$
L'identification de $\omega_0^2=m_{\rm app}g/(m_{\rm eff}\ell)$ à $g/\ell_{\rm eff}$ donne
$$\boxed{\ell_{\rm eff}=\ell\,\frac{m_{\rm eff}}{m_{\rm app}}}.$$

### Q23
#### Solution

On a $m_{\rm eff}=20{,}8\rho_0V_0$ et $m_{\rm app}=0{,}01\rho_0V_0$. Dans le vide, la longueur intervenant dans la période est $\ell$. Par suite,
$$\boxed{\frac{T_0}{T_{0\,\rm vide}}=\sqrt{\frac{\ell_{\rm eff}}{\ell}}=\sqrt{2080}\simeq46}.$$

### Q24
#### Solution

La longueur du pendule simple de même période est
$$\ell_{\rm eff}=g\left(\frac{T_0}{2\pi}\right)^2\simeq3{,}98\times10^2\ \mathrm m.$$
**Les 400 m sont cohérents.** Avec les hypothèses de Q23, la longueur réelle est
$$\boxed{\ell=\ell_{\rm eff}/2080\simeq0{,}19\ \mathrm m}.$$

### II.D — Effet stabilisateur

### Q25
#### Solution

Dans $\mathcal R_S$, les deux forces à préciser sont
$$\boxed{\vec\Pi=-\rho_\ell V_0(\vec g-\vec a)}$$
et la force d'inertie d'entraînement
$$\boxed{\vec F_{\rm ie}=-\rho_0V_0\vec a}.$$
Avec le poids, leur somme vaut $m_{\rm app}(\vec g-\vec a)$. Les axes de $\mathcal R_S$ ne tournent pas.

### Q26
#### Solution

Pour le sens de $\theta$ de la figure 5, la tangente orientée aux $\theta$ croissants est $-\cos\theta\,\vec u_x+\sin\theta\,\vec u_z$. La projection tangentielle donne
$$m_{\rm eff}\ell\ddot\theta=m_{\rm app}(a\cos\theta-g\sin\theta)-\beta\ell\dot\theta.$$
Au premier ordre, on obtient
$$\boxed{\ddot\theta+\frac{\omega_0}{Q}\dot\theta+\omega_0^2\theta=\frac{a(t)}{\ell_{\rm eff}}}$$
avec
$$\boxed{Q=\frac{m_{\rm eff}\omega_0}{\beta}}.$$

### Q27
#### Solution

En régime sinusoïdal établi, les dérivations première et seconde multiplient l'amplitude complexe par $j\omega$ et $-\omega^2$. Ainsi,
$$\boxed{\theta_m=\frac{a_0/\ell_{\rm eff}}{\omega_0^2-\omega^2+j\omega\omega_0/Q}}.$$

### Q28
#### Solution

À fréquence nulle, $\theta_0=a_0/g$. En normalisant par cette valeur,
$$\boxed{H(j\omega)=\frac{1}{1-(\omega/\omega_0)^2+j\omega/(Q\omega_0)}}.$$
C'est un **passe-bas du deuxième ordre**, de gain statique unité.

### Q29
#### Solution

Sans liquide, on néglige la poussée, la masse ajoutée et le frottement. La pulsation propre devient $\sqrt{g/\ell}$ et le terme dissipatif disparaît :
$$\boxed{H_1(j\omega)=\frac{1}{1-\ell\omega^2/g}}.$$
À la résonance, le modèle sans dissipation n'admet pas de réponse sinusoïdale établie bornée.

### Q30
#### Solution

Avec le liquide, $f_0\simeq1/40=0{,}025\ \mathrm{Hz}$, sous la bande de houle. Sans liquide, la valeur de $\ell$ estimée en Q24 donne $f_1\simeq1{,}1\ \mathrm{Hz}$ : l'inclinaison suit presque statiquement les accélérations lentes et peut être amplifiée près de la résonance. La plateforme immergée atténue beaucoup mieux les perturbations sur la partie haute de la bande ; le gain asymptotique décroît de $40\ \mathrm{dB}$ par décade.

Sur la figure 6, le gain de la plateforme immergée décroît sur la bande $[0{,}03\,;\,1]\ \mathrm{Hz}$. Son maximum dans cette bande est atteint à $0{,}03\ \mathrm{Hz}$ et vaut environ $-19\ \mathrm{dB}$. Pour $a_0=1\ \mathrm{m\,s^{-2}}$, la référence statique $a_0/g$ vaut $5{,}84^\circ$. L'amplitude maximale cherchée vaut donc
$$\boxed{|\theta|_{\max}\simeq5{,}84^\circ\,10^{-19/20}\simeq0{,}7^\circ}.$$

## Partie III — Traitement du signal

### Q31
#### Solution

Le **filtre C** convient. Il comporte deux résistances en série sur le trajet du signal, avec un condensateur vers la masse après chacune. À basse fréquence, les condensateurs équivalent à des circuits ouverts et $U_s\simeq U$. À haute fréquence, le condensateur de sortie ramène celle-ci à la masse.

Le condensateur en série de A bloque le signal à basse fréquence. Dans B, le condensateur en parallèle de la première résistance relie directement l'entrée à la sortie à haute fréquence.

### Q32
#### Solution

Posons $Z_C=1/(j\omega C)$. Après la première résistance, l'impédance vers la masse est
$$Z_p=\left(\frac1{Z_C}+\frac1{R+Z_C}\right)^{-1}.$$
Les diviseurs de tension, le premier chargé par toute la suite du montage, donnent
$$\boxed{H_F(j\omega)=\frac{Z_p}{R+Z_p}\,\frac{Z_C}{R+Z_C}}.$$

### Q33
#### Solution

Choisissons une coupure à $-3\ \mathrm{dB}$ à $f_c=1\ \mathrm{Hz}$. Avec $x=2\pi fRC$,
$$|H_F|^{-2}=1+7x^2+x^4.$$
La coupure correspond à $x_c^4+7x_c^2=1$, d'où
$$RC=\frac{1}{2\pi f_c}\sqrt{\frac{\sqrt{53}-7}{2}}\simeq5{,}96\times10^{-2}\ \mathrm s.$$
Un choix est **$R\simeq60\ \mathrm{k\Omega}$ et $C=1{,}0\ \mathrm{\mu F}$**. Le produit $RC$ seul est imposé par ce choix de coupure.

### Q34
#### Solution

Un filtrage numérique possible est une **sélection des fréquences par blocs**. Choisissons $N=1024$ échantillons à $f_e=10{,}24\ \mathrm{Hz}$ ; le pas fréquentiel est $0{,}010\ \mathrm{Hz}$. Pour chaque bloc d'indice $b$ :

1. Calculer $X_m=\sum_{k=0}^{N-1}U_{bN+k}\exp(-2\pi jmk/N)$, pour $0\le m<N$.
2. Garder $Y_m=X_m$ pour $0\le m\le100$ ou $924\le m\le1023$ ; mettre les autres $Y_m$ à zéro. Les derniers indices représentent les fréquences négatives à conserver.
3. Restituer les échantillons par transformation inverse :
$$\boxed{U_{S,bN+k}=\frac1N\sum_{m=0}^{N-1}Y_m\exp(2\pi jmk/N)}.$$

Ce traitement élimine les composantes discrètes au-delà de $1\ \mathrm{Hz}$ ; il ne corrige pas un repliement spectral déjà survenu à l'acquisition.

### Q35
#### Solution

Pour un signal réel, le spectre non redondant est à afficher de 0 à la fréquence de Nyquist $f_e/2$.
$$\boxed{f\in[0\,;\,1{,}28]\ \mathrm{Hz}}.$$
Le pas vaut $2{,}56/512=0{,}005\ \mathrm{Hz}$, soit les indices 0 à 256 inclus. On peut restreindre l'affichage utile à la houle, de $0{,}03$ à $1\ \mathrm{Hz}$.

## Partie IV — Mesure de l'inclinaison de la bouée

### IV.A — Champ magnétique produit par des bobines de Helmholtz

### Q36
#### Solution

La distribution des courants est invariante par rotation autour de $(\Omega,\vec u_3)$. Chaque plan méridien est un plan d'antisymétrie des courants : le champ magnétique y est tangent, sans composante azimutale. **Une coupe méridienne suffit donc à reconstruire le champ.**

Sur l'axe, l'invariance de révolution impose un champ axial, orienté par la règle de la main droite vers $+\vec u_3$. Le plan médian $x_3=0$ est un plan de symétrie des courants : le champ y est normal à ce plan, donc aussi axial.

Sur D, tracer des flèches horizontales vers la droite en $\Omega$ et aux abscisses $x_3=\pm0{,}20\ \mathrm m$ sur l'axe. Dans le plan médian, le profil $x_3=0$ de E donne une flèche vers la droite à $x_1=\pm0{,}10\ \mathrm m$ et vers la gauche à $x_1=\pm0{,}30\ \mathrm m$, où le champ revient.

### Q37
#### Solution

L'équation est **$\operatorname{div}\vec B=0$**. Le flux est constant le long d'un tube de champ. Pour un tube mince entourant l'axe et limité par une même ligne de la carte mise en révolution, on doit avoir $B_{\rm axe}(z)\pi h(z)^2\simeq\mathrm{constante}$, où $h$ est le rayon du tube et $z=x_3$.

Sur D, suivre la ligne qui passe par $A$ et mesurer sa distance à l'axe dans les plans de cote $z=0$ et $z=0{,}20\ \mathrm m$. Sur E, relever la valeur du champ axial aux mêmes cotes.

| $z$ (m) | Rayon $h$ lu sur D (cm) | $B_{\rm axe}$ lu sur E (µT) | Flux approché (Wb) |
|---:|---:|---:|---:|
| $0$ | $3{,}9$ | $4{,}5$ | $2{,}2\times10^{-8}$ |
| $0{,}20$ | $5{,}0$ | $2{,}8$ | $2{,}2\times10^{-8}$ |

Le tube s'élargit là où le champ diminue. Les deux estimations du flux coïncident à la précision des lectures.

### Q38
#### Solution

Le théorème d'Ampère donne $\oint_{\mathcal C}\vec B\cdot\mathrm d\vec\ell=\mu_0 I_{\text{enlacé}}$. La ligne fermée $\mathcal C$ enlace la section supérieure de la seule bobine $\mathcal C'_1$, en $(x_3,x_1)=(-0{,}10\,;\,0{,}20)\ \mathrm m$. La circulation attendue en valeur absolue est $\mu_0 N_1i_1=1{,}26\times10^{-6}\ \mathrm{T\,m}$.

En suivant la ligne et en utilisant l'échelle de gris de D, on estime le champ moyen à $8\ \mathrm{\mu T}$ sur l'arc foncé de $D$ à $E$, et à $3\ \mathrm{\mu T}$ sur l'arc de retour, de longueur comparable. Le champ est tangent partout dans le sens de parcours choisi. La circulation vaut donc environ
$$\left|\oint_{\mathcal C}\vec B\cdot\mathrm d\vec\ell\right|\simeq(8+3)\times10^{-6}\ \mathrm T\times0{,}12\ \mathrm m\simeq1{,}3\times10^{-6}\ \mathrm{T\,m}.$$
Cette estimation est compatible avec le courant enlacé de $1\ \mathrm A$.

### Q39
#### Solution

Sur le second graphique de E, sélectionner le profil axial à $x_3=0{,}20\ \mathrm m$. À $x_1=0{,}05\ \mathrm m$, on lit $B_3(A)\simeq2{,}8\ \mathrm{\mu T}$.

Sur le premier graphique, sélectionner le profil radial à $r=0{,}05\ \mathrm m$. À $x_3=0{,}20\ \mathrm m$, on lit $B_r(A)\simeq+0{,}45\ \mathrm{\mu T}$.

Sur D, la ligne passant par $A$ monte de 0,044 à 0,060 m lorsque $x_3$ passe de 0,15 à 0,25 m. La pente d'environ $0{,}16$ est cohérente avec le rapport $B_r/B_3$ puisque $x_{1A}>0$. L'angle avec l'axe vaut **environ $9^\circ$**.

### Q40
#### Solution

Par symétrie de révolution,
$$\frac{\partial(rB_r)}{\partial r}=-r\frac{\partial B_3}{\partial x_3}.$$
Près de l'axe, le champ est régulier et $B_3(r,x_3)=B_{\rm axe}(x_3)+O(r^2)$. En intégrant de 0 à $r$, la borne en 0 est nulle et l'on obtient
$$\boxed{B_r(r,x_3)=-\frac r2\,\frac{\mathrm dB_{\rm axe}}{\mathrm dx_3}+O(r^3)}.$$

### Q41
#### Solution

Tracer sur E la tangente à $B_{\rm axe}$ en $x_3=0{,}20\ \mathrm m$. Elle passe approximativement par $(0{,}15\ \mathrm m\,;\,3{,}6\ \mathrm{\mu T})$ et $(0{,}25\ \mathrm m\,;\,1{,}9\ \mathrm{\mu T})$. Sa pente est donc de l'ordre de $-17\ \mathrm{\mu T\,m^{-1}}$. Le premier ordre donne alors
$$-\frac{0{,}05\ \mathrm m}{2}B'_{\rm axe}(0{,}20\ \mathrm m)\simeq+0{,}43\ \mathrm{\mu T}.$$
**L'accord avec les quelque $0{,}45\ \mathrm{\mu T}$ de Q39 est bon**, à quelques pour cent près.

### Q42
#### Solution

Sur le premier graphique de E, on lit $B_{\rm axe}(0)\simeq4{,}5\ \mathrm{\mu T}$. On divise cette valeur par $N_1i_1=1\ \mathrm A$.
$$\boxed{\mu\simeq4{,}5\times10^{-6}\ \mathrm{T\,A^{-1}}}.$$

### Q43
#### Solution

Sur le profil $x_3=R_1/4=0{,}050\ \mathrm m$ du second graphique de E, tracer les horizontales à $0{,}9 B_{\rm axe}(0)$ et $1{,}1 B_{\rm axe}(0)$. Le niveau inférieur, voisin de $4{,}05\ \mathrm{\mu T}$, est atteint en premier en partant de l'axe. L'abscisse positive de l'intersection donne
$$\boxed{r_{\max}\simeq0{,}17\ \mathrm m}.$$
Sur D, tracer le rectangle $-0{,}050\ \mathrm m\le x_3\le0{,}050\ \mathrm m$, $-0{,}17\ \mathrm m\le x_1\le0{,}17\ \mathrm m$. Sa révolution autour de l'axe $x_3$ donne le cylindre demandé.

### IV.B — Exploitation du couplage électromagnétique

### Q44
#### Solution

Le flux totalisé dans les $N_2$ spires, dû au **seul** courant $i_1$, vaut $\Phi_{2\leftarrow1}=Mi_1$. La normale orientée de la sonde étant $\vec u_z$, le champ quasi uniforme donne
$$\boxed{M=\mu N_1N_2\pi R_2^2\,(\vec u_3\cdot\vec u_z)}.$$
Sur la figure 8, $\vec u_3$ bascule de l'horizontale vers le bas pour $\varphi>0$. Le produit scalaire vaut $-\sin\varphi$, donc
$$\boxed{M=-\mu N_1N_2\pi R_2^2\sin\varphi}.$$

### Q45
#### Solution

En convention récepteur aux deux bobines, avec $M$ algébrique cohérent avec les orientations des courants,
$$\boxed{u_1=\frac{\mathrm d}{\mathrm dt}(L_1i_1+Mi_2)}$$
et
$$\boxed{u_2=\frac{\mathrm d}{\mathrm dt}(Mi_1+L_2i_2)}.$$
À inclinaison fixée, $M$ est constant et se place devant la dérivée des courants. En régime sinusoïdal, si $Z_V$ est l'impédance d'entrée du voltmètre, la relation de charge est $\underline u_2=-Z_V\underline i_2$. Le courant dans le voltmètre, pris en convention récepteur, est opposé à $i_2$.

### Q46
#### Solution

La sonde débite dans une impédance très grande, donc $i_2\simeq0$. À inclinaison fixe pendant la mesure, $u_1=L_1\dot i_1$ et $u_2=M\dot i_1$, d'où
$$\boxed{u_2=\frac{M}{L_1}u_1}.$$
Si l'inclinaison varie sensiblement pendant la mesure, il faut conserver aussi le terme $i_1\dot M$ dans $u_2$.

### Q47
#### Solution

Le rapport des amplitudes donne
$$|M|=L_1\frac{U_{2m}}{U_{1m}}=1{,}224\times10^{-4}\ \mathrm H.$$
La valeur maximale du couplage $\mu N_1N_2\pi R_2^2$ vaut environ $3{,}53\times10^{-4}\ \mathrm H$. Pour une inclinaison positive inférieure à un angle droit,
$$\boxed{\varphi=\arcsin\!\left(\frac{|M|}{\mu N_1N_2\pi R_2^2}\right)\simeq20^\circ}.$$
On retient **$|M|\simeq0{,}12\ \mathrm{mH}$**.

## Bilan

La protection de l'acier se comprend par compensation des courants sur deux métaux ; sa durée dépend des surfaces actives. La plateforme doit sa longue période au cumul d'un **faible poids apparent** et d'une **forte inertie effective**. Le filtrage électrique sélectionne ensuite la bande utile de houle. Enfin, la tension induite dans la sonde mesure la composante verticale d'un champ lié à la coque, donc le sinus de son inclinaison.
