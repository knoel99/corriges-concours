# CCINP MP — Sciences industrielles 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/31bbe3e325da0eaa95f9ff45709a56178e586503#diff-1d6a232df851a05b2e7be140a33492ef3f02c1b3b4c84eedc515754a26eb40df) |

## Présentation du sujet

Épreuve MP7SI (mutualisée avec e3a-Polytech), session 2022 : **4 heures, calculatrices autorisées**, 16 pages de sujet + document réponse de 4 pages (DR1 à DR5 et D6, à rendre avec la copie). Le sujet porte sur l’**Exolift** (Fixator), système autonome et portable d’aide à la montée d’échelle dans un parc éolien : une sangle est installée à demeure sur l’échelle, un galet motorisé y adhère, et l’ensemble {Exolift + technicien} se translate le long de la sangle. Le cahier des charges (D6) exige notamment : déplacer le système le long de la sangle (1), autonomie en énergie (1.2), sécurité (1.3), aucune résonance sous sollicitation sinusoïdale (1.3.2), accompagnement d’un utilisateur de 130 kg max (1.3.3), vitesse maximale 0,4 m/s (1.3.3.3.1).

**Découpage et notions mobilisées** — quatre parties indépendantes, **42 questions** :

| Partie | Questions | Notions du programme |
|---|---|---|
| Chaîne structurelle + fonctionnement général | Q1–Q5 | chaînes d’information et d’énergie, diagrammes SysML, flux I/E/M ; fonction de Heaviside ; diagrammes d’états UML (états composites, transitions, gardes, actions entry/do) |
| Chaîne d’information | Q6–Q20 | régression linéaire (moindres carrés) et numpy ; filtrage numérique (moyenne glissante, Euler explicite, passe-bas) ; complexité ; base de données relationnelle et SQL |
| Chaîne d’énergie | Q21–Q30 | théorème de la résultante dynamique, théorème de l’énergie-puissance ; moteur à courant continu en régime transitoire (Laplace, Heaviside) ; fonction de transfert, forme canonique du 2nd ordre, diagrammes de Bode, résonance |
| Sécurité | Q31–Q42 | théorème du moment dynamique (TMD), loi de Coulomb à la limite d’adhérence, loi de la sangle sur un cylindre, irréversibilité d’un réducteur |

**Difficulté et gestion du temps** : 4 h pour 42 questions, soit environ 5–6 minutes par question en moyenne — il faut avancer sans s’arrêter. Questions rapides et sûres : Q6–Q10 (numpy), Q11, Q14, Q18–Q20 (SQL), Q21, Q23, Q26, Q29, Q31–Q38, Q40. Questions qui demandent de la lecture de documents graphiques (DR1, DR2, DR5, figure 17) : les préparer au brouillon.

## Chaîne structurelle de l’Exolift

Cette question sert à fixer le vocabulaire du sujet : la chaîne d’énergie (Alimenter → Moduler → Convertir → Adapter → Agir) et la chaîne d’information (Acquérir → Traiter). **Rappel de cours** : un flux d’information est noté I, un flux d’énergie E, un flux de matière M ; les flèches du diagramme de blocs internes (IBD) indiquent les échanges entre les composants.

### Q1
> [!INDICATION]
> S’appuyer sur le diagramme de blocs interne de la figure 4 : chaque fonction de la chaîne d’énergie (Alimenter, Moduler, Convertir, Adapter, Agir) correspond à un composant du diagramme de définition des blocs de la figure 3.

> [!INDICATION]
> Suivre séparément les flèches qui transmettent la puissance, celles qui véhiculent des mesures ou des ordres et les deux flèches verticales du bloc « Agir ». Quel objet change d’état ?

#### Solution
D’après la figure 4, la chaîne structurelle complétée du DR1 est :

```text
Chaîne d’énergie
  Alimenter  = batterie 3
      | E  énergie électrique de puissance
  Moduler    = carte de puissance
      | E  énergie électrique modulée
  Convertir  = moteur 4
      | E  énergie mécanique de rotation du moteur
  Adapter    = réducteur 5
      | E  énergie mécanique de rotation du galet
  Agir       = galet motorisé 6
  Exolift à l’arrêt --M--> Agir --M--> Exolift en mouvement

Chaîne d’information
  Acquérir (les trois entrées et les signaux transmis sont des flux I)
    Commande utilisateur  -> interface homme/machine (panneau 2)
    Poids utilisateur     -> axe dynamométrique 7
    Vitesse du moteur 4   -> capteur à effet Hall
  Traiter = carte de commande, qui reçoit ces trois informations
  Carte de commande --I (ordres moteurs)--> carte de puissance
```

> [!METHODE]
> Pour compléter une chaîne fonctionnelle, partir de l’IBD (figure 4) et faire correspondre chaque verbe de la chaîne (Alimenter…Agir / Acquérir…Traiter) à un bloc, puis qualifier chaque flèche.

## Partie I — Étude du fonctionnement général du système

Cette partie analyse la loi de commande de vitesse $v(F_m)$ (Q2–Q4) et l’opération de pesée modélisée par deux diagrammes d’états (Q5). **Rappel de cours** : la fonction de Heaviside $u$ vaut 0 pour $x<0$ et 1 pour $x\ge0$ ; $u(x-a)$ est donc l’échelon qui passe à 1 en $a$. Dans un diagramme d’états UML, on exécute les actions `entry` à l’entrée d’un état, `do` en permanence dans l’état, et les actions de transition (après `/`) au franchissement ; une action monostable non réaffirmée éteint la led.

### Q2
> [!INDICATION]
> « Se laisser pendre sans toucher l’échelle » se traduit par une valeur particulière de $F_m$ ; lire ensuite la loi de vitesse de la figure 5 à cette abscisse.

#### Solution
Se laisser pendre signifie que tout le poids de l’utilisateur est repris par l’Exolift : $F_m = P_u$. Comme $P_u > 0{,}8P_u$, la figure 5 donne :

$$\boxed{v = 0}$$

**L’Exolift s’arrête** tant que l’utilisateur reste entièrement suspendu.

### Q3
> [!INDICATION]
> Au point B, $F_m = 0{,}8P_u$. Ralentir = se suspendre davantage (comment varie $F_m$ ?) ; accélérer = monter par ses propres bras (comment varie $F_m$ ?). Relire ensuite la loi de part et d’autre de B.

#### Solution
Le point B marque la fin de la branche décroissante, juste avant la coupure à $0{,}8P_u$. La vitesse y tend vers $v_{min}$.

- Si l’utilisateur **ralentit**, il se suspend davantage. L’effort dépasse $0{,}8P_u$ et **l’Exolift s’arrête**.
- S’il **accélère**, il soulage l’Exolift. Quand $F_m$ diminue de B vers A, **la vitesse augmente linéairement** jusqu’à $v_{max}$ pour $F_m=0{,}3P_u$. Elle reste maximale jusqu’à $0{,}05P_u$, puis s’annule en dessous de ce seuil.

### Q4
> [!INDICATION]
> Repérer sur la figure 5 les deux sauts et le point où commence la pente. Calculer cette pente à partir des coordonnées de A et B.

> [!INDICATION]
> Un échelon décalé déclenche le premier saut. Pour limiter la rampe au segment AB, multiplier son expression par une différence de deux échelons.

#### Solution
Notons $F_1=0{,}05P_u$, $F_A=0{,}3P_u$ et $F_B=0{,}8P_u$. La pente de AB vaut $-k$ avec

$$k=\frac{v_{max}-v_{min}}{F_B-F_A}
=\frac{v_{max}-v_{min}}{0{,}5P_u}.$$

En partant du terme imposé par l’énoncé, on obtient

$$\boxed{\begin{aligned}
v(F_m)={}&v_{max}\,u(F_m-F_1)\\
&-k(F_m-F_A)\,u(F_m-F_A)\\
&+\big[k(F_m-F_B)-v_{min}\big]\,u(F_m-F_B).
\end{aligned}}$$

La consigne est nulle en dessous de $F_1$, puis égale à $v_{max}$ jusqu’à $F_A$.

De A à B, elle décroît selon $v_{max}-k(F_m-F_A)$. Dès $F_B$, les trois termes se compensent car $k(F_B-F_A)=v_{max}-v_{min}$.

> [!PIEGE]
> Au seuil $F_B$, la convention $u(0)=1$ donne déjà $v=0$. L’ordonnée $v_{min}$ du point B est la limite à gauche.

### Q5
> [!INDICATION]
> Rejouer le scénario événement par événement (ON à t=0, m=1 à t=1, remontée à t=2, suspension à t=5, m=1 à t=8, remontée à t=12) en partant de l’état initial OFF et en notant l’état atteint à chaque instant entier de 0 à 14 s.

> [!INDICATION]
> La mesure dure 3 s (phases 1, 2, 3 d’une seconde) ; la moyenne de $P_u$ est calculée à la fin, puis comparée à $[F_{min},F_{max}]$. Les leds sont monostables : allumées seulement si l’action apparaît dans l’état courant. Que vaut la moyenne à t=4 (utilisateur remonté à t=2) ? Et à t=11 (suspendu depuis t=5) ?

#### Solution
| $t$ (s) | état actif | leds allumées | Pmes | défaut |
|---|---|---|---|---|
| 0 | attente (ON, suspendu) | 2, 3, 4 vertes | 0 | 0 |
| 1 | mesure, phase 1 (m = 1, BIP) | 2 verte | 0 | 0 |
| 2 | phase 2 | 2, 3 vertes | 0 | 0 |
| 3 | phase 3 | 2, 3, 4 vertes | 0 | 0 |
| 4 | défaut de pesée ($P_u<F_{min}$) | toutes (1 à 5) rouges | 0 | 1 |
| 5 | défaut de pesée | toutes rouges | 0 | 1 |
| 6 | défaut de pesée | toutes rouges | 0 | 1 |
| 7 | attente | 2, 3, 4 vertes | 0 | 0 |
| 8 | mesure, phase 1 (m = 1, BIP) | 2 verte | 0 | 0 |
| 9 | phase 2 | 2, 3 vertes | 0 | 0 |
| 10 | phase 3 | 2, 3, 4 vertes | 0 | 0 |
| 11 | bonne pesée ($F_{min}\le P_u\le F_{max}$) | toutes vertes | 1 | 0 |
| 12 | bonne pesée | toutes vertes | 1 | 0 |
| 13 | bonne pesée | toutes vertes | 1 | 0 |
| 14 | attente | 2, 3, 4 vertes | 1 | 0 |

La première moyenne est trop faible puisque l’utilisateur remonte sur l’échelle à 2 s. Après les 3 s d’affichage en rouge, **l’entrée dans « attente » remet `défaut` à 0 dès 7 s** (figure 6). La seconde mesure est valide, car l’utilisateur reste suspendu de 8 à 11 s. `Pmes` passe alors à 1 et conserve cette valeur au retour en attente à 14 s.

> [!METHODE]
> Reporter les changements des entrées et les échéances des temporisations. À chaque événement, vérifier les conditions des transitions et appliquer les actions de transition, puis celles du nouvel état.

## Partie II — Étude de la chaîne d’information (informatique pour tous)

Cette partie enchaîne l’étalonnage du capteur (Q6–Q10, régression linéaire), deux filtres numériques (Q11–Q17) et trois requêtes SQL (Q18–Q20). **Rappel de cours** : la méthode des moindres carrés minimise $S=\sum\varepsilon_i^2$ ; avec numpy, `np.dot(X,Y)` fait le produit scalaire de deux tableaux de même longueur et `np.sum(X)` la somme des éléments de `X`, sans boucle. Un filtre passe-bas du premier ordre a pour équation $\tau\dfrac{du^f}{dt}+u^f=u$ avec $f_c=1/(2\pi\tau)$.

### Q6
> [!INDICATION]
> $\varepsilon_i$ est l’écart entre la valeur mesurée et la valeur modélisée par la droite $u=aP+b$ au point $P_i$.

#### Solution

$$\boxed{\varepsilon_i = u_i - (aP_i+b)}$$

### Q7
> [!INDICATION]
> $S_{PP}=\sum P_i^2$ et $S_{Pu}=\sum P_iu_i$ sont des produits scalaires de tableaux : les calculer avec `np.dot`, sans boucle.

#### Solution
```python
SPP = np.dot(P, P)      # S_PP = somme des Pi^2
SPu = np.dot(P, u)      # S_Pu = somme des Pi * ui
```

### Q8
> [!INDICATION]
> $S_P$ et $S_u$ sont de simples sommes d’éléments de tableau.

#### Solution
```python
SP = np.sum(P)          # S_P = somme des Pi
Su = np.sum(u)          # S_u = somme des ui
```

### Q9
> [!INDICATION]
> Réutiliser telles quelles les formules de l’énoncé pour $a$ et $b$, avec $N$ = longueur des tableaux (`len(P)`).

#### Solution
```python
N = len(P)
a = (N*SPu - SP*Su) / (N*SPP - SP**2)
b = (SP*SPu - Su*SPP) / (SP**2 - N*SPP)
```

### Q10
> [!INDICATION]
> Deux appels à `plt.plot` : le premier avec l’argument `'o'` pour tracer les points seuls, le second pour la droite $u=aP+b$.

#### Solution
```python
plt.plot(P, u, 'o')          # points expérimentaux seuls
x = np.array([0, 600])       # bornes en newtons de la figure 9
plt.plot(x, a*x + b)
plt.xlim(0, 600)
plt.ylim(0, 6)
plt.xlabel('Poids pendu (N)')
plt.ylabel('Tension de sortie (V)')
plt.show()
```

### Q11
> [!INDICATION]
> Appliquer la définition de la moyenne glissante avec n = 3 : pour i < n−1, moyenne des i+1 premières valeurs ; sinon moyenne des n dernières. Poser le calcul à chaque indice.

#### Solution
Avec $u=[-2,\,0,\,-1,\,2{,}5,\,3]$ :

| $i$ | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| $u_i$ | $-2$ | 0 | $-1$ | $2{,}5$ | 3 |
| $u_i^f$ | $-2$ | $-1$ | $-1$ | $0{,}5$ | $1{,}5$ |

($u_1^f=(-2+0)/2=-1$ ; $u_2^f=(-2+0-1)/3=-1$ ; $u_3^f=(0-1+2{,}5)/3=0{,}5$ ; $u_4^f=(-1+2{,}5+3)/3=1{,}5$.)

$$\boxed{u^f=[-2,\,-1,\,-1,\,0{,}5,\,1{,}5]}$$

### Q12
> [!INDICATION]
> Une boucle sur les indices, deux cas selon que $i<n-1$ ; dans chaque cas `np.sum` sur la bonne fenêtre, divisée par la largeur de la fenêtre.

#### Solution
```python
def filtre_mg(u, n):
    N = len(u)
    uf = np.zeros(N)
    for i in range(N):
        if i < n - 1:
            uf[i] = np.sum(u[:i+1]) / (i+1)
        else:
            uf[i] = np.sum(u[i-n+1:i+1]) / n
    return uf
```

### Q13
> [!INDICATION]
> Comparer les courbes n = 20, 100, 1000 de la figure 11 sous deux angles : amplitude du bruit résiduel, et déformation/retard du signal utile (fronts, niveau moyen).

#### Solution
Quand l’ordre $n$ augmente, la moyenne **atténue le bruit** mais introduit un **retard** et déforme aussi le signal utile. Sur la figure 11, pour $n=1000$, le premier pic est fortement atténué et les oscillations suivantes sont à peine visibles. L’ordre $n=100$ préserve mieux ces variations tout en lissant davantage le bruit que $n=20$.

### Q14
> [!INDICATION]
> Évaluer le second membre de l’équation donnant la dérivée à l’instant $t_i$. Quelle mesure est déjà disponible à l’initialisation ?

#### Solution
Euler explicite remplace la dérivée en $t_i$ par $\dfrac{u^f_{i+1}-u^f_i}{t_{i+1}-t_i}$. On l’égale à $(u_i-u^f_i)/\tau$ avec $\tau=1/(2\pi f)$, d’où

$$\boxed{u^f_{i+1}=u^f_i+\frac{t_{i+1}-t_i}{\tau}\left(u_i-u^f_i\right)}$$

et l’on propose $u^f_0=u_0$. À pas constant $\Delta t$, une erreur sur la valeur initiale est multipliée à chaque pas par $1-\Delta t/\tau$. Elle décroît en valeur absolue si $0<\Delta t<2\tau$.

### Q15
> [!INDICATION]
> Programmer la relation de Q14 dans une boucle ; $\tau$ se déduit de la fréquence de coupure $f$ passée en argument.

#### Solution
```python
def filtre_pb(u, temps, f):
    N = len(u)
    tau = 1 / (2*np.pi*f)
    uf = np.zeros(N)
    uf[0] = u[0]
    for i in range(N-1):
        uf[i+1] = uf[i] + (temps[i+1]-temps[i])/tau * (u[i]-uf[i])
    return uf
```

### Q16
> [!INDICATION]
> Relier $f$ à $\tau=1/(2\pi f)$ : $f$ grande = $\tau$ petite. Observer la figure 12 (f = 20, 100, 300 Hz) : quelle courbe est la plus proche du signal brut ?

#### Solution
Plus $f$ est **élevée**, plus $\tau$ est petite et plus le filtré **ressemble au brut** (peu de lissage ; $f=300$ Hz reste proche du signal non filtré). Plus $f$ est **faible**, plus le lissage est fort ($f=20$ Hz très aplati) au prix d’un retard et d’une déformation du signal utile. Même compromis bruit/fidélité que la moyenne glissante.

### Q17
> [!INDICATION]
> Compter les opérations élémentaires par échantillon pour chaque méthode en fonction de N (nombre de points) et de n (ordre de la moyenne). La moyenne glissante peut-elle être optimisée ?

#### Solution
Le **filtre passe-bas** effectue un nombre constant d’opérations par échantillon. Son coût temporel est $\Theta(N)$.

La **moyenne glissante de Q12** additionne $\min(i+1,n)$ valeurs à l’indice $i$. Pour $1\le n\le N$, le nombre total de valeurs à sommer est

$$\begin{aligned}
\sum_{i=0}^{N-1}\min(i+1,n)
&=\frac{n(n-1)}{2}+(N-n+1)n\\
&=Nn-\frac{n(n-1)}{2}.
\end{aligned}$$

Son coût est donc $\Theta(Nn)$. **À ordre fixé, les deux méthodes sont linéaires en $N$**, même sans optimisation. Si $n$ est proportionnel à $N$, seule la moyenne directe devient quadratique. Pour $n>N$, elle le reste puisque chaque somme porte sur les $i+1$ premières mesures.

En mettant à jour la somme par ajout de la mesure entrante et retrait de la mesure sortante, on retrouve un coût $\Theta(N)$ quel que soit l’ordre.

### Q18
> [!INDICATION]
> Compter les lignes de la table `etalonnages` vérifiant une condition sur `numero_capteur` : `COUNT(*)` + `WHERE`.

#### Solution
```sql
SELECT COUNT(*)
FROM etalonnages
WHERE numero_capteur = 3;
```

### Q19
> [!INDICATION]
> Il faut joindre les deux tables (clef `capteurs.num` = `etalonnages.numero_capteur`), filtrer sur le nom de l’entreprise, et ne renvoyer que `date` et `R2`.

#### Solution
```sql
SELECT e.date, e.R2
FROM etalonnages e
JOIN capteurs c ON e.numero_capteur = c.num
WHERE c.entreprise = 'XXX';
```

### Q20
> [!INDICATION]
> Grouper par entreprise après la jointure, agréger avec `AVG(R2)`, et trier le résultat par ordre alphabétique (`ORDER BY`).

#### Solution
```sql
SELECT c.entreprise, AVG(e.R2) AS moyenne_R2
FROM capteurs c
JOIN etalonnages e ON e.numero_capteur = c.num
GROUP BY c.entreprise
ORDER BY c.entreprise ASC;
```

> [!METHODE]
> En SQL, penser « FROM/JOIN → WHERE → GROUP BY → SELECT/ORDER BY » : la jointure rassemble les lignes des deux tables, le filtre sélectionne, l’agrégat calcule par groupe, le tri ordonne le résultat final.

## Partie III — Étude de la chaîne d’énergie

Cette partie modélise la dynamique de l’Exolift chargé de son utilisateur (Q21), la machine électrique et le réducteur (Q22–Q26), puis la stabilité via la fonction de transfert en perturbation et son diagramme de Bode (Q27–Q30). **Rappel de cours** : théorème de la résultante dynamique (TRD) pour un système en translation ; théorème de l’énergie-puissance (TEP) $dE_c/dt = P_{ext}+P_{int}$ ; en Laplace avec conditions de Heaviside, dériver = multiplier par $p$ ; forme canonique du second ordre $H(p)=\frac{G}{1+\frac{2z}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ ; diagramme de Bode : gain en dB = somme des gains, cassures à chaque pôle/zéro.

### Q21
> [!INDICATION]
> Isoler {Exolift + utilisateur} : les efforts internes (mousqueton) disparaissent. Quelles sont les trois actions extérieures selon $\vec{z}$ ? L’échelle pousse l’utilisateur vers le haut avec $+F_{u\to ec}\vec{z}$.

> [!INDICATION]
> Appliquer le TRD selon $\vec{z}$ à la masse $m_e+m_u$ accélérée à $\dfrac{dv}{dt}$.

#### Solution
Actions extérieures sur {Exolift + utilisateur} : poids $-(m_e+m_u)g\vec{z}$, action de la sangle $F_{s\to ex}\vec{z}$, action de l’échelle sur l’utilisateur $+F_{u\to ec}\vec{z}$. Le TRD selon $\vec{z}$ donne :

$$\boxed{(m_e+m_u)\frac{dv}{dt}=F_{s\to ex}+F_{u\to ec}-(m_e+m_u)g}$$

### Q22
> [!INDICATION]
> Repérer l’entrée et la sortie de chacun des deux blocs grisés du DR4. Éliminer le courant entre l’équation électrique et celle du couple.

#### Solution
En Laplace (conditions initiales nulles) :

$$U_m(p)=(R_m+L_mp)I_m(p)+K_e\Omega_m(p)$$

$$C_m(p)=K_cI_m(p)$$

En éliminant $I_m$, on obtient les deux blocs grisés du DR4.

- Sur la chaîne directe, de $U_m-E$ à $C_m$, le bloc vaut $\boxed{\dfrac{K_c}{R_m+L_m p}}$.
- Sur le retour, de $\Omega_m$ à $E$, le bloc vaut $\boxed{K_e}$. La force contre-électromotrice est soustraite à $U_m$.

### Q23
> [!INDICATION]
> Écrire l’énergie cinétique de {arbre, réducteur, galet} de deux façons : $\frac12 J_e\omega_m^2$ et la somme des trois termes ; tout ramener à l’arbre moteur avec $\omega_r=\omega_g=\lambda\omega_m$. $J_r$ est déjà ramené à l’arbre de sortie du réducteur ; convertir $J_g$ de kg·mm² en kg·m².

#### Solution
$\frac12 J_e\omega_m^2=\frac12 J_m\omega_m^2+\frac12 J_r\omega_r^2+\frac12 J_g\omega_g^2$ avec $\omega_r=\omega_g=\lambda\omega_m$, d’où :

$$\boxed{J_e=J_m+(J_r+J_g)\lambda^2}$$

$$J_e=1{,}9\times10^{-4}+(1{,}9\times10^{-2}+62{,}628\times10^{-6})\times\frac{1}{900}\approx 2{,}11\times10^{-4}\ \text{kg·m}^2$$

### Q24
> [!INDICATION]
> Calculer les puissances dues aux rotations par rapport au châssis. Quel est le moment résistant de la sangle quand la tension du brin mou est négligée ?

#### Solution
On calcule les puissances des rotations par rapport au châssis. Celui-ci est en translation et les masses des pièces tournantes sont négligées, donc les forces d’inertie d’entraînement ne contribuent pas à ce bilan. Les pivots parfaits ont une puissance relative nulle.

Le couple moteur fournit $c_m\omega_m$. En négligeant le brin mou, la tension du brin tendu vaut $F_{s\to ex}$. Elle exerce sur le galet un moment résistant $-R_g F_{s\to ex}\vec y$. Sans glissement, $v=R_g\omega_g=R_g\lambda\omega_m$, d’où

$$\begin{aligned}
P_{\text{sangle}}&=-F_{s\to ex}R_g\omega_g=-F_{s\to ex}v,\\
P_{ext}&=c_m\omega_m-F_{s\to ex}v.
\end{aligned}$$

### Q25
> [!INDICATION]
> Appliquer le TEP à l’ensemble des pièces tournantes. Utiliser ensuite la relation de roulement sans glissement pour exprimer l’accélération angulaire en fonction de l’accélération verticale.

#### Solution
Les liaisons internes sont parfaites et le réducteur a un rendement unitaire. Le **théorème de l’énergie-puissance** donne donc

$$\frac{d}{dt}\left(\frac12 J_e\omega_m^2\right)
=c_m\omega_m-F_{s\to ex}v.$$

En mouvement, on divise par $\omega_m$ et on utilise $v=R_g\lambda\omega_m$. On obtient $J_e\dot\omega_m=c_m-R_g\lambda F_{s\to ex}$, soit, en fonction de la vitesse demandée,

$$\boxed{\frac{J_e}{R_g\lambda}\frac{dv}{dt}
=c_m-R_g\lambda F_{s\to ex}.}$$

### Q26
> [!INDICATION]
> Éliminer $F_{s\to ex}$ entre Q21 et Q25 : exprimer $F_{s\to ex}$ avec Q21 (avec $\dfrac{dv}{dt}=R_g\lambda\dfrac{d\omega_m}{dt}$), injecter dans Q25, et identifier le coefficient de $\dfrac{d\omega_m}{dt}$.

#### Solution
De Q21 : $F_{s\to ex}=(m_e+m_u)(g+R_g\lambda\dfrac{d\omega_m}{dt})-F_{u\to ec}$. En injectant dans Q25 et en regroupant les termes en $\dfrac{d\omega_m}{dt}$ :

$$J_{eq}\dot\omega_m=c_m+R_g\lambda\big[F_{u\to ec}-(m_e+m_u)g\big],$$

$$\boxed{J_{eq}=J_e+(m_e+m_u)(R_g\lambda)^2}$$

Valeur numérique ($m_u=130$ kg) : $J_{eq}\approx 2{,}11\times10^{-4}+141{,}5\times10^{-6}\approx 3{,}5\times10^{-4}$ kg·m².

> [!METHODE]
> « Ramener » une masse en translation sur un arbre tournant : la masse $m$ se comporte comme une inertie $m(R_g\lambda)^2$ (énergie cinétique $\frac12 m v^2 = \frac12 m(R_g\lambda\omega_m)^2$).

**Signe sur le DR4.** Le premier sommateur de la branche supérieure forme $F_{u\to ec}-P_{ex}-P_u$. D’après le bilan mécanique, il faut **ajouter** cette différence multipliée par $R_g\lambda$ à $c_m$. Le DR4 imprimé la soustrait. Cette inversion change le signe du transfert de perturbation, sans modifier $J_{eq}$.

### Q27
> [!INDICATION]
> Annuler les autres entrées, puis exprimer le couple moteur en fonction de la vitesse angulaire à l’aide de Q22. Suivre les signes des deux sommateurs du DR4 et comparer avec Q26 avant de normaliser le dénominateur.

#### Solution
$U_m=0$ donne $I_m(p)=-\dfrac{K_e\Omega_m(p)}{R_m+L_mp}$, donc $C_m(p)=-\dfrac{K_cK_e}{R_m+L_mp}\Omega_m(p)$. En suivant le signe imprimé sur le DR4, on a donc

$$\left[J_{eq}p+\frac{K_cK_e}{R_m+L_mp}\right]\Omega_m(p)
=-R_g\lambda\,F_{u\to ec}(p).$$

Comme $V(p)=R_g\lambda\,\Omega_m(p)$, la définition $H_{pert}=-V/F_{u\to ec}$ donne

$$\begin{aligned}
H_{pert}(p)&=\frac{(R_g\lambda)^2(R_m+L_mp)}
{K_eK_c+J_{eq}R_m p+J_{eq}L_m p^2}\\
&=\boxed{K\,\frac{1+\tau_z p}{1+\dfrac{2z}{\omega_0}p+\dfrac{p^2}{\omega_0^2}}}.
\end{aligned}$$

Par identification, pour $m_u=130\ \mathrm{kg}$,

$$\begin{aligned}
K&=\frac{(R_g\lambda)^2R_m}{K_eK_c}
\approx 1{,}71\times10^{-5}\ \mathrm{m\,s^{-1}\,N^{-1}},\\
\tau_z&=\frac{L_m}{R_m}\approx3{,}55\times10^{-3}\ \mathrm{s},\\
\omega_0&=\sqrt{\frac{K_eK_c}{L_mJ_{eq}}}\approx216{,}5\ \mathrm{rad/s},\\
z&=\frac{R_mJ_{eq}\omega_0}{2K_eK_c}\approx0{,}651.
\end{aligned}$$

Avec le signe mécanique de Q26, le second membre de l’équation en $\Omega_m$ est positif et le rapport $-V/F_{u\to ec}$ est l’opposé du transfert ci-dessus. **Pour Q28 à Q30, on utilise la fonction numérique imposée en III.3**, de gain statique positif et de pulsation propre $218\ \mathrm{rad/s}$.

### Q28
> [!INDICATION]
> Décomposer la fonction numérique de III.3 en un gain, un zéro réel et un facteur du second ordre. Additionner leurs contributions en décibels et leurs phases.

> [!INDICATION]
> Pour les courbes réelles, calculer le module et l’argument du dénominateur complexe en tenant compte du signe de sa partie réelle.

#### Solution
La fonction donnée a un gain $K=1{,}7\times10^{-5}$, deux pôles complexes conjugués ($\omega_0=218\ \mathrm{rad/s}$, $z=0{,}65$) et un zéro de pulsation $\omega_z=1/(3{,}5\times10^{-3})\approx285{,}7\ \mathrm{rad/s}$.

**Asymptotes du DR5.**

- Le gain vaut $20\log_{10}K\approx-95{,}4$ dB jusqu’à $\omega_0$.
- La pente passe à $-40$ dB/décade jusqu’à $\omega_z$, où le gain atteint $-100{,}1$ dB. Elle vaut ensuite $-20$ dB/décade et le gain atteint $-131$ dB en $10^4\ \mathrm{rad/s}$.
- La phase vaut $0^\circ$ avant $\omega_0$, $-180^\circ$ entre les deux cassures et $-90^\circ$ après $\omega_z$.

**Courbes réelles.** On calcule le gain et la phase par

$$G_{dB}(\omega)=20\log_{10}K+10\log_{10}\!\left(1+\frac{\omega^2}{\omega_z^2}\right)-20\log_{10}\left|1+\frac{2z\,j\omega}{\omega_0}+\frac{(j\omega)^2}{\omega_0^2}\right|$$

$$\varphi(\omega)=\arctan\frac{\omega}{\omega_z}
-\arg\!\left(1-\frac{\omega^2}{\omega_0^2}+j\frac{2z\omega}{\omega_0}\right).$$

| Pulsation (rad/s) | Gain réel (dB) | Phase réelle (°) |
|---:|---:|---:|
| 1 | −95,39 | −0,1 |
| 10 | −95,38 | −1,4 |
| 100 | −94,80 | −17,8 |
| 138 | −94,64 | −28,2 |
| 218 | −95,68 | −52,7 |
| 285,7 | −97,72 | −67,8 |
| 500 | −103,62 | −84,8 |
| 1 000 | −110,58 | −89,4 |
| 10 000 | −130,97 | −90,0 |

Sur les tracés ci-dessous, l’abscisse est la pulsation en rad/s, en échelle logarithmique. Les étoiles représentent la réponse réelle et les pointillés les asymptotes là où elles s’en écartent.

```text
Gain (dB)
  -94 |                               ******
  -96 |*******************************......**
  -98 |                                       **
 -100 |                                       ..*
 -102 |                                         .*
 -104 |                                          .**
 -106 |                                            .*
 -108 |                                             .*
 -110 |                                               **
 -112 |                                                 *
 -114 |                                                  **
 -116 |                                                    *
 -118 |                                                     **
 -120 |                                                       **
 -122 |                                                         *
 -124 |                                                          **
 -126 |                                                            *
 -128 |                                                             **
 -130 |                                                               **
 -132 |
      +---------------+---------------+---------------+---------------+
      1               10              100             1000            10000

Phase (degrés)
    0 |****************************.........:
      |                            ******   :
      |                                  ** :
  -45 |                                    **
      |                                     :**
      |                                     :  ***
  -90 |                                     : :...**********************
      |                                     : :
      |                                     : :
 -135 |                                     : :
      |                                     : :
      |                                     : :
 -180 |                                     :.:
      +---------------+---------------+---------------+---------------+
      1               10              100             1000            10000
```

> [!PIEGE]
> À $\omega_0$, le module du dénominateur vaut $2z$, mais celui du numérateur vaut $K\sqrt{1+(\omega_0/\omega_z)^2}$. Le zéro influe déjà sur le gain réel à cette pulsation.

### Q29
> [!INDICATION]
> L’utilisateur progresse de barreau en barreau : une sollicitation par barreau. La période = entraxe / vitesse.

#### Solution
On compte une sollicitation tous les $e=0{,}4$ m à $v=0{,}4$ m/s.

La période vaut $T = e/v = 1$ s, d’où :

$$\boxed{f_{sol} = 1\ \text{Hz}}$$

soit $\omega_{sol} = 2\pi \approx 6{,}28$ rad/s.

### Q30
> [!INDICATION]
> Placer la pulsation de Q29 sur le diagramme de gain. Pour examiner l’exigence 1.3.2 à toute fréquence, chercher le maximum du module au carré, en conservant le zéro du numérateur.

#### Solution
À $\omega_{sol}=2\pi\ \mathrm{rad/s}$, le gain est d’environ $-95{,}4$ dB. Une perturbation sinusoïdale d’amplitude $\Delta F_{u\to ec}$ en newtons produit une oscillation de vitesse de même fréquence, d’amplitude

$$\Delta v=|H_{pert}(j\omega_{sol})|\,\Delta F_{u\to ec}
\approx 1{,}7\times10^{-5}\,\Delta F_{u\to ec}\quad\text{en m/s}.$$

L’amplitude de l’effort n’est pas précisée. **Il n’y a pas de résonance pour la montée à 1 Hz.**

Pour vérifier la portée de l’exigence 1.3.2, posons $x=(\omega/218)^2$ et $a=(0{,}0035\times218)^2=0{,}582169$. Avec le zéro du numérateur,

$$\frac{|H_{pert}(j\omega)|^2}{K^2}=\frac{1+ax}{1-0{,}31x+x^2}.$$

La dérivée par rapport à $x$ a le signe de $a+0{,}31-2x-ax^2$. Elle passe du positif au négatif pour $x\simeq0{,}400$. Le gain présente donc un faible maximum de $1{,}091K$ vers $138\ \mathrm{rad/s}$, soit $21{,}9\ \mathrm{Hz}$. **L’exigence est satisfaite pour la sollicitation étudiée, mais sa formulation générale dans D6 n’est pas vérifiée à toute fréquence.**

#### Compléments de cours — Partie III (dynamique, moteur, stabilité)

**TRD et TEP.** Pour un système indéformable en translation selon $\vec{z}$ : $\sum F_{ext,z}=m\dfrac{dv}{dt}$ (TRD) ; $\dfrac{dE_c}{dt}=P_{ext}$ (TEP), avec $E_c=\frac12 m v^2$ en translation, $\frac12 J\omega^2$ en rotation. Pour un ensemble {moteur + réducteur + galet + masse entraînée}, on ramène tout sur l’arbre moteur : inerties propres + masse ramenée $m(R_g\lambda)^2$.

**Moteur à courant continu en transitoire.** $U_m=(R_m+L_mp)I_m+K_e\Omega_m$, $C_m=K_cI_m$ en Laplace (Heaviside) ; la constante de couple égale la constante de f.c.e.m. ($K_c=K_e$ ici). La charge se ramène en couple résistant $C_r$ par le rapport de réduction et le bras de levier.

**Fonction de transfert en perturbation.** On linéarise autour du point de fonctionnement et on annule les entrées autres que la perturbation. Ici, le dénominateur a deux pôles complexes conjugués et le numérateur a un zéro en $p=-1/\tau_z$. Pour le diagramme de Bode, on additionne les gains en décibels et les phases des facteurs. La formule $\omega_r=\omega_0\sqrt{1-2z^2}$ pour $0<z<1/\sqrt2$ suppose un second ordre à numérateur constant. En Q30, il faut tenir compte du zéro.

## Partie IV — Assurer la sécurité du technicien

Cette partie étudie le contact galet/sangle à la limite d’adhérence (Q31–Q38) puis le dimensionnement du brin mou (Q39–Q41) et l’irréversibilité (Q42). **Rappel de cours** : la loi de Coulomb relie les composantes tangentielle et normale du contact à la limite d’adhérence, $|dF_t|=f\,dF_n$ ; pour une sangle enroulée d’un angle $\alpha$ sur un cylindre, $T_{tendu}=T_{mou}e^{f\alpha}$ (loi de la sangle/cabestan), obtenue en écrivant l’équilibre d’un élément de sangle ($dF_n=Td\theta$, $dF_t=-dT$) et la loi de Coulomb.

### Q31
> [!INDICATION]
> Isoler le galet de renvoi et la portion de sangle en contact avec lui. Sur quel axe projeter le bilan des moments pour éliminer la réaction de la liaison pivot parfaite ?

#### Solution
On isole le galet de renvoi de centre A et la portion de sangle en contact. Leurs masses et inerties sont négligées. La liaison pivot parfaite ne transmet aucun moment **suivant son axe** $(A,\vec y)$. Les tensions $T$ et $T'$ des deux brins ont le même bras de levier $R$, rayon du galet, et des moments opposés en sens. Le **théorème du moment dynamique** projeté sur cet axe donne

$$\begin{aligned}
R(T-T')&=0,\\
T&=T'.
\end{aligned}$$

**Le galet de renvoi ne modifie pas la valeur de la tension dans la sangle.**

### Q32
> [!INDICATION]
> Moment en O = $\overrightarrow{OM}\wedge d\vec{F}$ avec $\overrightarrow{OM}=R_g\vec{n}$ et $d\vec{F}=dF_n\vec{n}+dF_t\vec{t}$ : quelle composante contribue ? Quelle est la valeur de $\vec{n}\wedge\vec{t}$ dans le paramétrage de la figure 16 ?

#### Solution
$\overrightarrow{OM}\wedge d\vec{F}=R_g\vec{n}\wedge(dF_n\vec{n}+dF_t\vec{t})=R_gdF_t(\vec{n}\wedge\vec{t})$. Avec $\vec{n}\wedge\vec{t}=\vec{y}$ :

$$\boxed{d\vec{M}_O=R_g\,dF_t\,\vec{y}}$$

(seule la composante tangentielle crée un moment en O).

### Q33
> [!INDICATION]
> Écrire les vitesses des deux points coïncidents en M dans le référentiel du châssis. Pour orienter le frottement, imaginer le sens du glissement si le galet moteur commençait à patiner.

#### Solution
Dans le repère du châssis, les deux vitesses au contact s’écrivent $\omega_s\vec y\wedge\overrightarrow{OM}$ et $\omega_g\vec y\wedge\overrightarrow{OM}$. Puisque $\vec y\wedge\vec n=\vec t$, leur différence donne

$$\boxed{\vec{V}(M,s/g)=R_g(\omega_s-\omega_g)\vec{t}}$$

À la limite d’adhérence, $\omega_s=\omega_g$ et la vitesse de glissement est encore nulle. En montée, si le galet moteur commençait à patiner, il tournerait plus vite que la portion de sangle ($\omega_g>\omega_s$). La sangle tendrait donc à glisser selon $-\vec t$ par rapport au galet. L’effort tangentiel du galet sur la sangle s’oppose à cette tendance et s’exerce selon **$+\vec t$**, d’où $dF_t>0$.

### Q34
> [!INDICATION]
> Énoncer la loi de Coulomb à la limite d’adhérence entre les deux composantes de l’effort élémentaire.

#### Solution
À la limite d’adhérence, la loi de Coulomb donne $|dF_t|=f\,dF_n$. Avec le sens trouvé en Q33,

$$\boxed{dF_t=f\,dF_n}.$$

### Q35
> [!INDICATION]
> Suivre le repérage des brins sur la figure 16. Écrire l’équilibre de l’élément de sangle, puis décomposer les deux vecteurs unitaires dans la base locale en M. Quel angle font-ils avec les deux sens de la tangente ?

#### Solution
La phrase de la page 14 intervertit les brins par rapport à la figure 16. On suit la figure, en accord avec Q36 et Q37. La tension vaut $T$ du côté tendu et $T+dT$ du côté mou.

La masse de l’élément est négligée. Le **principe fondamental de la dynamique** donne donc un bilan de forces nul,

$$T\vec u_2+(T+dT)\vec u_1+d\vec F=\vec 0.$$

Avec $\delta=d\theta/2$, les deux directions font entre elles l’angle $\pi-d\theta$ et vérifient

$$\begin{aligned}
\vec u_2&=-\cos\delta\,\vec t-\sin\delta\,\vec n,\\
\vec u_1&=\phantom{-}\cos\delta\,\vec t-\sin\delta\,\vec n.
\end{aligned}$$

Sur la tangente, les composantes des tensions se retranchent. Sur la normale, elles s’ajoutent. On obtient

$$dF_t=-dT\cos\frac{d\theta}{2}$$

$$dF_n=(2T+dT)\sin\frac{d\theta}{2}$$

### Q36
> [!INDICATION]
> Développement limité à l’ordre 1 en $d\theta$ des deux relations exactes de Q35 : $\sin(d\theta/2)\approx d\theta/2$, $\cos(d\theta/2)\approx1$, et $dT\,d\theta$ est négligeable.

#### Solution
Au premier ordre, $\sin(d\theta/2)\simeq d\theta/2$ et $\cos(d\theta/2)\simeq1$. Le produit $dT\,d\theta$ est du second ordre. En reportant dans Q35, on obtient

$$\boxed{dF_n=T\,d\theta}$$

$$\boxed{dF_t=-dT}$$

### Q37
> [!INDICATION]
> Combiner Q34 et Q36 : $|dT|=fT\,d\theta$. Choisir le signe de $dT$ (en montée, T décroît du brin tendu vers le brin mou) et intégrer de $\theta_{min}$ (où $T=P_{tot}$) à $\theta$.

#### Solution
Les équations de Q34 et Q36 donnent $dT=-fT\,d\theta$. En intégrant $dT/T=-f\,d\theta$ à partir de $T(\theta_{min})=P_{tot}$, on trouve

$$\boxed{T(\theta)=P_{tot}\,e^{-f(\theta-\theta_{min})}}$$

### Q38
> [!INDICATION]
> Intégrer le moment élémentaire de Q32 sur tout l’arc de contact. Utiliser Q36 pour passer de l’effort tangentiel à la variation de tension.

#### Solution
D’après Q32 et Q36, la composante suivant $\vec y$ du moment élémentaire du **galet sur la sangle** vaut $R_g\,dF_t=-R_g\,dT$. Avec $\theta_{max}=\theta_{min}+\alpha$, le couple transmis vaut donc

$$C_t=-R_g\int_{T(\theta_{min})}^{T(\theta_{max})}dT
=R_g\big[T(\theta_{min})-T(\theta_{max})\big].$$

En appliquant Q37 avec $\alpha$ en radians, on obtient

$$\boxed{C_t=R_gP_{tot}\left(1-e^{-f\alpha}\right)}.$$

### Q39
> [!INDICATION]
> Repérer sur le zoom de la figure 17 la tension minimale du brin mou à l’angle retenu par le constructeur. Que deviendrait la transmission si ce brin était libre ?

#### Solution
La figure 17 donne la tension minimale $T_{mou}=T_{tendu}e^{-f\alpha}$ à la limite d’adhérence. À $232^\circ$, on lit environ $37\ \mathrm{N}$ sur la courbe correspondant à $1\,420\ \mathrm{N}$ dans le brin tendu.

Sans contrepoids et en négligeant la masse de la sangle, la tension du brin mou serait nulle. La condition $T_{tendu}\le T_{mou}e^{f\alpha}$ serait alors impossible à satisfaire sous charge. **Le contrepoids maintient la tension nécessaire pour éviter le patinage.**

### Q40
> [!INDICATION]
> Poids du contre-poids = (masse suspendue + masse de la portion de sangle de 2 m) × g ; la masse linéique est 0,07 kg/m.

#### Solution
Masse totale $=4+2\times0{,}07=4{,}14$ kg :

$$\boxed{T_{mou}=4{,}14\times9{,}81\approx 40{,}6\ \text{N}}$$

### Q41
> [!INDICATION]
> Calculer le poids maximal à partir de D6 et de la masse de l’Exolift indiquée en Q41. Sur le zoom de la figure 17, partir de la tension obtenue en Q40 et rechercher l’intersection avec la courbe majorant ce poids.

#### Solution

$$\boxed{P_{tot}=(130+12)\times9{,}81\approx1393\ \text{N}}$$

Dans le modèle de Q37, $T_{tendu}=P_{tot}$. La condition d’adhérence est $T_{mou}\ge P_{tot}e^{-f\alpha}$. Sur le zoom de la figure 17, l’horizontale $T_{mou}=40{,}6\ \mathrm{N}$ coupe la courbe de $1\,420\ \mathrm{N}$, légèrement majorante, vers **$226^\circ$**.

Pour affiner la lecture, le point relevé en Q39 donne $f\simeq\ln(1420/37)/(232\pi/180)\simeq0{,}90$. Avec le poids calculé, on trouve

$$\alpha_{min}=\frac{1}{f}\ln\left(\frac{P_{tot}}{T_{mou}}\right)
\simeq3{,}93\ \mathrm{rad}\simeq225^\circ.$$

**Le choix de $232^\circ$ est validé.** Même sur la courbe majorante, l’angle retenu dépasse d’environ $6^\circ$ le minimum requis.

> [!PIEGE]
> Ne pas oublier la masse de l’Exolift (12 kg) dans $P_{tot}$, et utiliser la masse linéique pour le brin mou en Q40.

### Q42
> [!INDICATION]
> Que se passe-t-il si l’alimentation est coupée et que le réducteur est réversible ? Penser au couple de charge (poids) et au sens de rotation.

#### Solution
Un réducteur **irréversible** empêche la charge appliquée au galet d’entraîner l’arbre moteur. En cas de coupure de l’alimentation, le poids de l’ensemble ne peut donc pas provoquer la redescente par rotation du galet. **Le maintien en position suppose que la sangle reste en adhérence sur le galet.**

#### Compléments de cours — Partie IV (contact galet/sangle, adhérence)

**Équilibre d’un élément de sangle.** Pour un élément d’angle $d\theta$ : $dF_n=(2T+dT)\sin(d\theta/2)$ et $dF_t=-dT\cos(d\theta/2)$ ; au premier ordre, $dF_n=Td\theta$ et $dF_t=-dT$.

Avec Coulomb à la limite ($|dF_t|=fdF_n$) : $\dfrac{dT}{T}=\pm f\,d\theta$, d’où la **loi de la sangle** $T_{tendu}=T_{mou}e^{f\alpha}$ (ou $T(\theta)=P_{tot}e^{-f(\theta-\theta_{min})}$). Le couple transmissible vaut $C_t=R_g(T_{tendu}-T_{mou})$.

**Rôle du contre-poids.** Sans tension minimale dans le brin mou, l’adhérence est impossible ($T_{tendu}\le T_{mou}e^{f\alpha}$ avec $T_{mou}\approx0$) : le contre-poids assure $T_{mou}\approx40{,}6$ N, ce qui permet de transmettre $P_{tot}\approx1400$ N avec $\alpha=232^\circ$.

**Réducteur irréversible.** La charge ne peut pas entraîner le moteur par le galet. La tenue de la sangle reste nécessaire.

## Bilan

**Méthodes à retenir** :

- Chaînes fonctionnelles : IBD → composants et nature des flux (I/E/M) (Q1). Heaviside décalée pour une loi par morceaux (Q4) ; chronogrammes d’états rejoués front par front, actions entry/do, leds monostables (Q5).
- Régression linéaire sans boucle (`np.dot`, `np.sum`) (Q6–Q10) ; moyenne glissante ($O(Nn)$ ou $O(N)$ optimisée) et passe-bas par Euler explicite ($O(N)$) (Q11–Q17) ; SQL : COUNT/WHERE, JOIN, GROUP BY/AVG/ORDER BY (Q18–Q20).
- Mécanique : TRD sur l’ensemble {Exolift + utilisateur} (Q21), TEP sur {arbre, réducteur, galet} (Q24–Q25), inerties ramenées $J_e=J_m+(J_r+J_g)\lambda^2$, $J_{eq}=J_e+(m_e+m_u)(R_g\lambda)^2$ (Q23, Q26) ; moteur en Laplace, forme canonique du DR4 $H_{pert}=K\frac{1+\tau_z p}{1+\frac{2z}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ (Q27) ; Bode tracé par morceaux, recherche du maximum de la réponse complète (Q28–Q30).
- Contact et sécurité : galet de renvoi = tension conservée (Q31) ; équilibre de l’élément de sangle $dF_n=Td\theta$, $dF_t=-dT$ (Q35–Q36) ; loi de la sangle $T=P_{tot}e^{-f(\theta-\theta_{min})}$, couple $C_t=R_gP_{tot}(1-e^{-f\alpha})$ (Q37–Q38).
- Contrepoids $T_{mou}\approx40{,}6$ N, $\alpha=232^\circ$ validé pour $P_{tot}\approx1393$ N (Q39–Q41) ; maintien en position par le réducteur irréversible sous réserve d’adhérence (Q42).

**Prérequis à revoir** : chaînes fonctionnelles et IBD, diagrammes d’états UML, moindres carrés et numpy vectorisé, discrétisation d’Euler, SQL (jointures, agrégats), TRD/TEP, moteur à courant continu en transitoire, formes canoniques et Bode, loi de Coulomb et loi de la sangle sur un cylindre.

**Questions classiques transposables** : Q4 (Heaviside), Q5 (diagramme d’états), Q7–Q10 (régression numpy), Q14–Q15 (Euler), Q17 (complexité), Q20 (SQL agrégat), Q21–Q26 (TRD/TEP et inerties ramenées), Q27–Q28 (forme canonique et Bode), Q36–Q38 (loi de la sangle), Q41 (dimensionnement par lecture de courbe).
