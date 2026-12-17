# Mines-Ponts PSI — Sciences industrielles 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le MC²E est un robot de chirurgie endoscopique à trois axes de rotation et un axe de translation. Les rotations orientent l’instrument autour de l’incision ; la translation permet de tirer un organe en régulant l’effort. L’épreuve dure 4 h, calculatrice autorisée. Les 25 questions portent successivement sur l’architecture, le maintien statique, la cinématique, la commande en effort et un essai sous perturbation respiratoire.

Les valeurs qui devaient être lues sur les figures, fiches constructeur ou courbes absentes de l’extraction ne sont pas assimilées à des données connues.

## Partie 1 — Présentation générale du système MC²E

### Q1
#### Solution

**Le point de concours doit coïncider avec le point d’insertion du trocart dans l’abdomen.** Toute rotation autour d’un axe passant par ce point laisse ce point fixe. Le chirurgien peut donc réorienter la pince sans lui imposer de déplacement transversal au niveau de l’incision, ce qui limite les sollicitations de la paroi. La translation axiale reste possible pour régler la profondeur.

## Partie 2 — Validation des performances statiques des motorisations

### Q2
#### Solution

Isoler l’ensemble $(1+2+3)$, dont le poids est appliqué en $G$. Les actions mutuelles entre ses solides, notamment les couples des axes 2 et 3, sont intérieures. Appliquer **le théorème du moment statique en $O_0$, projeté sur $\vec z_1$**. La réaction de la liaison pivot parfaite $0/1$ n’a pas de moment suivant son axe. Restent le couple $C_{m01}$ et le moment du poids sur cet axe.

### Q3
#### Solution

Avec $\overrightarrow{O_0G}=l\vec z_2$ et le poids $-Mg\vec z_0$, l’équilibre de Q2 donne
$$C_{m01}=Mgl\,(\vec z_1\wedge\vec z_2)\cdot\vec z_0.$$

La rotation d’angle $\alpha_2$ autour de $\vec x_1$ donne $\vec z_1\wedge\vec z_2=\sin\alpha_2\,\vec x_1$. Or $\vec x_1\cdot\vec z_0=\sin\theta_1\sin\alpha_1$. Ainsi,
$$\boxed{C_{m01}=Mgl\sin\alpha_2\sin\theta_1\sin\alpha_1}$$

Pour $l=0{,}05\,\mathrm m$, $\theta_1=45^\circ$, $\alpha_1=70^\circ$ et $\alpha_2=-70^\circ$ :
$$C_{m01}\simeq -(0{,}306\,\mathrm{N\,m\,kg^{-1}})\,M.$$

Le signe est celui du couple exercé sur (1) selon l’axe orienté de l’annexe 3. La masse $M$ n’est pas lisible. Le **module de $0{,}4\,\mathrm{N\,m}$ imposé pour la suite** correspondrait à une masse d’environ $1{,}3\,\mathrm{kg}$.

### Q4
#### Solution

Soit $i_1$ le rapport positif « vitesse moteur / vitesse de sortie » du réducteur de M1. Le couple demandé de $0{,}4\,\mathrm{N\,m}$ est un couple **en sortie**. Pour une transmission idéale, le couple moteur nécessaire vaut $0{,}4/i_1$ en $\mathrm{N\,m}$. Si un rendement de transmission $\eta_1$ est retenu dans le pré-dimensionnement, le critère moteur devient
$$\boxed{C_{\mathrm{M1,adm}}\ \geq\ \frac{0{,}4\,\mathrm{N\,m}}{\eta_1 i_1}}.$$

Il faut utiliser le couple admissible pendant la durée de maintien, et vérifier aussi que le réducteur admet $0{,}4\,\mathrm{N\,m}$ en sortie. Le rapport et les caractéristiques de couple ne sont pas lisibles : **la marge de tenue de M1 ne peut pas être chiffrée**.

### Q5
#### Solution

Pour $N$ périodes par voie et par tour moteur, le comptage des deux fronts sur les deux voies donne $4N$ incréments par tour. Le pas de mesure est donc
$$\boxed{q_m=\frac{360^\circ}{4N}}.$$

Sur l’axe de sortie, le pas équivalent est $q_1=q_m/i_1$. L’écart de quantification vaut au plus un demi-pas pour un arrondi au plus proche ; ce n’est pas une garantie d’exactitude absolue. Le choix est satisfaisant si le pas, **rapporté à l’axe visé par l’exigence 1.1.2**, est inférieur ou égal au pas maximal spécifié. Ni $N$ ni la valeur de cette exigence ne sont lisibles.

## Partie 3 — Validation des performances géométriques et cinématiques du MC²E

### Q6
#### Solution

On additionne les quatre torseurs cinématiques en $O_0$. Chacun des pivots y apporte une rotation et une vitesse de point nulle. La glissière apporte une translation pure :
$$\begin{aligned}
\vec\Omega(4/0)&=\dot\theta_1\vec z_1+\dot\theta_2\vec z_2+\dot\theta_3\vec z_3,\\
\vec V(O_0,4/0)&=\dot z\,\vec z_3.
\end{aligned}$$

En configuration régulière, les trois directions de rotation engendrent l’espace. C’est le torseur d’une **liaison sphère-cylindre**, ou linéaire annulaire, en $O_0$, d’axe $\vec z_3$ : trois rotations et une translation axiale. **La mobilité de la chaîne ouverte est $m_c=4$.**

### Q7
#### Solution

Les deux conditions de vitesse transversale nulle imposées par la sphère-cylindre sont déjà satisfaites d’après Q6. La liaison libre, elle, n’impose aucune condition. La mobilité reste donc 4 dans les deux cas. Pour une boucle spatiale, $m_c-h=\sum f_i-6$, où $f_i$ est le nombre de libertés de chaque liaison.

| Grandeur ou propriété | Sphère-cylindre | Liaison libre |
|---|---:|---:|
| $m_c$ | 4 | 4 |
| $h$ | $4-(4+4-6)=2$ | $4-(4+6-6)=0$ |
| Efforts transmissibles au point d’insertion ? | Oui, transversaux | Non |
| Facilité de montage ? | Non, centrage requis | Oui |
| Rigidité accrue par le contact ? | Oui | Non |

**La sphère-cylindre représente mieux le guidage physique de la pince dans le trocart** : un appui latéral est possible. La souplesse des tissus atténue les conséquences de l’hyperstatisme du modèle rigide. La liaison libre est une approximation pertinente lorsque les efforts de ce contact sont négligés.

## Partie 4 — Validation des performances de l’asservissement d’effort

### Q8
#### Solution

| Chaîne | Fonction | Composants |
|---|---|---|
| Information | Acquérir, coder | Capteur d’effort ; codeurs pour les positions angulaires ; entrées de l’interface pour les mesures et la consigne |
| Information | Traiter | Calculateur : compensation, comparaison à la consigne, correction |
| Information | Communiquer l’ordre | Sortie de l’interface de communication vers le variateur |
| Énergie | Alimenter | Alimentation alternatif/continu |
| Énergie | Distribuer, moduler | Variateur |
| Énergie | Convertir | Moteur M4 |
| Énergie | Transmettre et adapter | Réducteur, poulies, courroies, pignons et six galets |
| Action | Agir sur l’organe | Pince entraînée en translation par adhérence |

## 4.1 — Validation du choix d’implantation du capteur d’effort

### Q9
#### Solution

Notons $\vec S=\vec R_{\mathrm{ressort}\to E}$, avec $S_z$ et $S_y$ ses projections sur $\vec z_3$ et $\vec y_3$. L’équilibre de l’ensemble pesé de masse $m_E$ donne
$$\vec R_{\mathrm{capteur}\to E}=m_Eg\vec z_0-\vec S.$$

En configuration 1, pince verticale avec $\vec z_3=\vec z_0$ en accord avec la tare de l’essai :
$$\begin{aligned}
F_z^{(1)}&=m_Eg-S_z^{(1)},\\
F_y^{(1)}&=-S_y^{(1)}.
\end{aligned}$$

Si le ressort travaille suivant l’axe de la pince, $S_y^{(1)}=0$. **La mesure axiale brute contient le poids** : elle n’est pas le seul effort de la pince sur le ressort, qui est $-\vec S$.

### Q10
#### Solution

Définissons l’inclinaison orientée $\beta$ dans le plan de l’étude par $\vec z_0=\cos\beta\,\vec z_3+\sin\beta\,\vec y_3$. Dans la configuration 2,
$$\begin{aligned}
F_z^{(2)}&=m_Eg\cos\beta-S_z^{(2)},\\
F_y^{(2)}&=m_Eg\sin\beta-S_y^{(2)}.
\end{aligned}$$

Il faut connaître **l’orientation instantanée du repère du capteur par rapport à la verticale**, donc les projections de $\vec z_0$ dans ce repère. Elles sont calculables à partir des positions articulaires et de la géométrie connue. Le poids $m_Eg$ est un paramètre constant à identifier.

### Q11
#### Solution

Sans interaction, $\vec S=\vec 0$. Les couples de composantes théoriques $(F_y,F_z)$ sont $(0,m_Eg)$ et $(m_Eg\sin\beta,m_Eg\cos\beta)$. La masse de définition et l’angle coté de la figure ne sont pas lisibles. Les mesures permettent néanmoins deux contrôles :

- Les normes mesurées valent $12{,}7530\,\mathrm N$ et $12{,}7741\,\mathrm N$. Leur écart relatif est **$0{,}17\,\%$** environ, alors qu’une rotation seule conserve la norme.
- La première mesure axiale donne une masse apparente de $1{,}300\,\mathrm{kg}$ ; la seconde orientation apparente est $\arctan(4{,}382/11{,}999)\simeq20{,}06^\circ$. Avec les références **inférées et arrondies** $1{,}30\,\mathrm{kg}$ et $20^\circ$, la comparaison est :

| Configuration | $F_y$ calculé | $F_z$ calculé | Écarts mesure/calcul |
|---|---:|---:|---|
| 1 | $0\,\mathrm N$ | $12{,}753\,\mathrm N$ | $0{,}0222\,\mathrm N$ sur $y$, soit $0{,}17\,\%$ du poids ; nul sur $z$ par construction |
| 2 | $4{,}362\,\mathrm N$ | $11{,}984\,\mathrm N$ | $0{,}46\,\%$ sur $y$ ; $0{,}13\,\%$ sur $z$ |

Ces écarts ne constituent pas un étalonnage indépendant. **On retranche à la mesure en charge la tare à vide pour la même orientation**, composante par composante, afin d’obtenir l’effort de la pince sur le ressort.

## 4.2 — Équation de mouvement

### Q12
#### Solution

La courroie entre les poulies impose $R_i|\omega_i|=R_e|\omega_e|$. Posons $a=|r|R_i/R_e$ ; ainsi $|\omega_e|=a|\omega_m|$. Les deux pignons tournent en sens opposés, à vitesses de même module. Les galets de même rayon ont un module commun de vitesse angulaire $|\omega_G|$.

Dans le montage où chaque pignon entraîne directement le premier galet de sa rangée, $|\omega_G|=|\omega_e|$. Le roulement sur la pince donne $|v|=R_g|\omega_G|$. Avec $\sigma=\pm1$ pour le sens moteur qui fait monter la pince :
$$\boxed{v(t)=\lambda\omega_m(t)}$$
$$\boxed{z(t)=\lambda\theta_m(t)}$$
où $\lambda=\sigma R_g a$ pour cet entraînement direct. La seconde relation suppose les conditions initiales nulles. Le sens de montage n’est pas visible ; si la prise de courroie impose un rapport supplémentaire $\rho=|\omega_G/\omega_e|$, la formule générale est $\lambda=\sigma R_g\rho a$.

### Q13
#### Solution

La somme des énergies des pièces tournantes et de la pince en translation est donnée par
$$2E_c=I_m\omega_m^2+(I_r+I_i)\omega_i^2+(I_e+2I_p)\omega_e^2+6I_g\omega_G^2+m_4v^2.$$

En identifiant à $J\omega_m^2$, on obtient, pour l’entraînement direct des rangées :
$$\boxed{J=I_m+r^2(I_r+I_i)+a^2\left(I_e+2I_p+6I_g+m_4R_g^2\right)}.$$

Avec la notation générale de Q12, le terme $6I_g+m_4R_g^2$ dans la parenthèse est multiplié par $\rho^2$. Les courroies sans masse n’ajoutent pas d’inertie.

### Q14
#### Solution

Pour l’ensemble en mouvement, rotor compris, stator et ressort exclus :

- puissance extérieure du moteur : $\mathcal P_m=C_m\omega_m$ ;
- puissance extérieure du ressort : $\mathcal P_s=-kz\dot z$ ;
- puissances des réactions parfaites avec le bâti : nulles ;
- pesanteur : écartée dans ce modèle de mouvement, conformément à l’énoncé ;
- somme des puissances intérieures de transmission : nulle, les transmissions étant idéales et les contacts sans glissement.

Ainsi **la puissance totale à retenir est $C_m\omega_m-kz\dot z$**.

### Q15
#### Solution

Le théorème de l’énergie cinétique donne
$$J\omega_m\dot\omega_m=C_m\omega_m-kz\lambda\omega_m.$$

Avec $z=\lambda\theta_m$, l’identification à $J\ddot\theta_m=C_m-C_e$ conduit à
$$\boxed{C_e(t)=k\lambda^2\theta_m(t)}.$$

La raideur ramenée à l’arbre est $K_{C\theta}=k\lambda^2>0$ ; elle ne dépend pas du choix de $\sigma$.

## 4.3 — Modèle de connaissance de l’asservissement

### Q16
#### Solution

Notons $K=K_{C\theta}$. À conditions initiales nulles, les trois blocs physiques successifs, identifiés par leurs entrées et sorties, sont :
$$\begin{aligned}
H_1(p)=\frac{\Omega_m}{C_m-C_e}&=\frac{1}{Jp},\\
H_2(p)=\frac{\theta_m}{\Omega_m}&=\frac{1}{p},\\
H_3(p)=\frac{C_e}{\theta_m}&=K.
\end{aligned}$$

### Q17
#### Solution

Le ressort exerce déjà un retour mécanique : au moteur, $Jp^2\theta_m=C_m-C_e$. Il en résulte $C_e/C_m=K/(Jp^2+K)$. En fermant le retour unitaire de commande avec $H_{\mathrm{cor}}=1$ :
$$\boxed{H_{\mathrm{BF}}(p)=\frac{K}{Jp^2+2K}}.$$

Pour une consigne en échelon d’amplitude $C_{c0}$ :
$$C_e(t)=\frac{C_{c0}}{2}\left[1-\cos\left(\sqrt{\frac{2K}{J}}\,t\right)\right],\qquad t\geq0.$$

**La réponse oscille sans amortissement et n’a pas de valeur finale.** Cet asservissement ne convient pas au maintien d’un effort constant.

### Q18
#### Solution

Le retour négatif de vitesse ajoute le terme résistant $B\Omega_m$. La boucle d’effort ouverte, mais le retour tachymétrique fermé, donne
$$H_{\mathrm{BO}}(p)=\frac{K}{Jp^2+Bp+K}.$$

L’identification du dénominateur normalisé à $(1+\tau p)^2$ donne
$$\boxed{\tau=\sqrt{\frac{J}{K}}}$$
$$\boxed{B=2\sqrt{JK}}.$$

### Q19
#### Solution

Écrivons le PI sous la forme $H_{\mathrm{cor}}(p)=\kappa(1+T_i p)/(T_i p)$, avec $\kappa=K_i$ dans la convention du gain proportionnel. Si le gain $K_i$ est placé devant $(1+T_i p)/p$, alors $\kappa=K_iT_i$.

La boucle ouverte $L(p)=H_{\mathrm{cor}}(p)/(1+\tau p)^2$ possède un intégrateur. En boucle fermée stable, pour un échelon non nul :
$$\boxed{\varepsilon_\infty=\lim_{p\to0}\frac{C_{c0}}{1+L(p)}=0}.$$

**La précision statique sur une consigne constante est assurée dans le modèle.**

### Q20
#### Solution

On place le zéro du PI sur l’un des deux pôles stables du procédé :
$$\boxed{T_i=\tau}.$$

Après simplification,
$$\begin{aligned}
L(p)&=\frac{\kappa}{\tau p(1+\tau p)},\\
H_{\mathrm{BF}}(p)&=\frac{\kappa}{\tau^2p^2+\tau p+\kappa}.
\end{aligned}$$

Les paramètres canoniques sont $K_{\mathrm{BF}}=1$, $\omega_0=\sqrt{\kappa}/\tau$ et $\xi=1/(2\sqrt{\kappa})$.

### Q21
#### Solution

Changer $K_i$ translate le module de boucle ouverte de $20\log_{10}(K_i/1)$ en dB par rapport au tracé de référence, sans changer la phase. Pour chaque gain candidat, relever la pulsation de coupure à 0 dB. Avec $x_c=\tau\omega_c$ :
$$\begin{aligned}
x_c\sqrt{1+x_c^2}&=\kappa,\\
M_\varphi&=90^\circ-\arctan x_c .
\end{aligned}$$

La marge de gain est infinie dans le modèle, la phase n’atteignant pas $-180^\circ$ à pulsation finie. Sur les courbes fermées, relever $\omega_0$ à la phase $-90^\circ$, ou exploiter le pic de résonance s’il existe. Le module à $\omega_0$ vaut $1/(2\xi)$. Lire sur les abaques le dépassement et le temps réduit $\omega_0T_{r,5\%}$.

**Retenir un gain dont la marge de phase est suffisante et dont le dépassement et le temps de réponse sont inférieurs aux maxima prescrits.** Les tracés, les valeurs de gain proposées et les seuils ne sont pas lisibles : il n’est pas possible de désigner numériquement ce gain.

### Q22
#### Solution

Voici le tableau pour le gain retenu, avec $u_5(\xi)$ le temps de réponse à 5 % en temps réduit, lu sur l’abaque.

| Critère | Valeur du modèle |
|---|---|
| Marges de stabilité | $M_G=+\infty$ ; $M_\varphi=90^\circ-\arctan x_c$ |
| Premier dépassement $D$ en pourcentage | $100\exp(-\pi\xi/\sqrt{1-\xi^2})$ si $0<\xi<1$ ; zéro si $\xi\geq1$ |
| Temps de réponse à 5 % | $T_{r,5\%}=u_5(\xi)/\omega_0$ |
| Erreur statique sur échelon | $0$ |

Pour tracer la réponse, porter $C_e(0)=0$, une tangente initiale horizontale, l’asymptote $C_{c0}$ et la bande de $\pm5\,\%$ autour de cette valeur. Pour $\xi<1$, poser $\omega_d=\omega_0\sqrt{1-\xi^2}$ ; la courbe est donnée par
$$\frac{C_e(t)}{C_{c0}}=1-e^{-\xi\omega_0t}\left(\cos\omega_dt+\frac{\xi\omega_0}{\omega_d}\sin\omega_dt\right).$$

Le premier extremum est en $t_p=\pi/\omega_d$ au niveau $C_{c0}(1+D/100)$. Placer $T_{r,5\%}$ à **l’entrée définitive** dans la bande. Si $\xi\geq1$, la réponse est monotone. **La stabilité pour $\kappa>0$ et l’erreur statique nulle sont acquises ; les autres validations chiffrées dépendent des lectures manquantes.**

## 4.4 — Validation de la performance de limitation d’effort

### Q23
#### Solution

L’interférence géométrique $d_4+2R_g-e$ est partagée entre deux galets :
$$\begin{aligned}
e_G&=\frac{d_4+2R_g-e}{2}=1{,}4\,\mathrm{mm},\\
N&=k_G e_G=2{,}8\,\mathrm N .
\end{aligned}$$

L’effort tangentiel total transmissible par adhérence est $6fN=6{,}72\,\mathrm N$. Avec l’effort extérieur de $8\,\mathrm N$ vers le bas et le poids de la pince, il faudrait fournir vers le haut $8+m_4g\simeq8{,}98\,\mathrm N$. Cette valeur excède la capacité des contacts.

**La pince glisse.** Le seuil d’effort extérieur descendant équilibrable est d’environ $6{,}72-0{,}981=5{,}74\,\mathrm N$, donc inférieur à $8\,\mathrm N$. Même en négligeant le poids, le verdict est inchangé.

## Partie 5 — Étude des performances en régulation d’effort lors de l’opération

### Q24
#### Solution

La perturbation imposée a une période attendue $T=1/f\simeq4\,\mathrm s$. Pour maintenir au contact un effort voisin de $-0{,}5\,\mathrm N$, **c’est la position de la pince qui doit suivre le gonflement et le dégonflement** ; une variation périodique de l’effort autour de la consigne traduit un rejet imparfait de la perturbation.

Sur plusieurs cycles établis, mesurer $T=(t_{n+q}-t_n)/q$ entre extrema homologues, la course $z_{\max}-z_{\min}$, l’effort moyen et l’écart maximal $\max_t|F(t)-F_c|$. Rapporter ce dernier à $|F_c|$ pour un écart relatif et le comparer à l’exigence 1.2.2.5 dans l’unité prescrite. La consigne ne représente qu’environ $1/16$ de la limite de $8\,\mathrm N$. **Les amplitudes et l’erreur effectivement enregistrées ne sont pas disponibles.**

### Q25
#### Solution

**L’hypothèse d’un environnement mécanique fixe est à reconsidérer.** Même à raideur constante, la déformation de l’organe dépend de la position de la pince *relative à l’organe*. Il faut remplacer une loi en $kz(t)$, à origine fixe, par une loi en $k[z(t)-z_{\mathrm{org}}(t)]$ autour de l’équilibre. Si la paroi suit la respiration, l’hypothèse de $O_0$ fixe dans le référentiel de la salle est également discutable.

Un autre diagnostic, si l’enregistrement montre des sauts d’effort aux inversions de vitesse, est la remise en cause des **liaisons sans frottement**, notamment au passage dans le guide étanche. La seule fréquence du respirateur ne permet pas d’attribuer les écarts à ce dernier phénomène.

## Bilan

Le concours des axes préserve le point d’insertion, mais n’élimine pas les efforts de contact possibles au trocart. La mesure d’effort exige une tare orientée. La transmission ramène le ressort à une raideur $k\lambda^2$ sur le moteur ; le retour tachymétrique amortit la dynamique et le PI annule l’erreur statique. La limitation par adhérence intervient bien avant que la pince puisse équilibrer la charge descendante de $8\,\mathrm N$. La conformité dynamique chiffrée et les performances mesurées sur mannequin nécessitent les courbes originales.
