# CCINP MP — Sciences industrielles 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve MP7SI (mutualisée E3A-Polytetch), session 2022 : **4 heures, calculatrices autorisées**, 16 pages de sujet + document réponse de 4 pages (DR1 à DR5 et D6, à rendre avec la copie). Le sujet porte sur l’**Exolift** (Fixator), système autonome et portable d’aide à la montée d’échelle dans un parc éolien : une sangle est installée à demeure sur l’échelle, un galet motorisé y adhère, et l’ensemble {Exolift + technicien} se translate le long de la sangle. Le cahier des charges (D6) exige notamment : déplacer le système le long de la sangle (1), autonomie en énergie (1.2), sécurité (1.3), aucune résonance sous sollicitation sinusoïdale (1.3.2), accompagnement d’un utilisateur de 130 kg max (1.3.3), vitesse maximale 0,4 m/s (1.3.3.3.1).

**Découpage et notions mobilisées** — quatre parties indépendantes, **42 questions** :

| Partie | Questions | Notions du programme |
|---|---|---|
| Chaîne structurelle + fonctionnement général | Q1–Q5 | chaîne fonctionnelle (SADT), flux I/E/M ; fonction de Heaviside ; diagrammes d’états UML (états composites, transitions, gardes, actions entry/do) |
| Chaîne d’information | Q6–Q20 | régression linéaire (moindres carrés) et numpy ; filtrage numérique (moyenne glissante, Euler explicite, passe-bas) ; complexité ; base de données relationnelle et SQL |
| Chaîne d’énergie | Q21–Q30 | théorème de la résultante dynamique, théorème de l’énergie-puissance ; moteur à courant continu en régime transitoire (Laplace, Heaviside) ; fonction de transfert, forme canonique du 2nd ordre, diagrammes de Bode, résonance |
| Sécurité | Q31–Q42 | statique du solide (TMD), loi de Coulomb à la limite d’adhérence, loi de la sangle sur un cylindre, irréversibilité d’un réducteur |

**Difficulté et gestion du temps** : 4 h pour 42 questions, soit environ 5–6 minutes par question en moyenne — il faut avancer sans s’arrêter. Questions rapides et sûres : Q6–Q10 (numpy), Q11, Q14, Q18–Q20 (SQL), Q21, Q23, Q26, Q29, Q31–Q38, Q40. Questions qui demandent de la lecture de documents graphiques (DR1, DR2, DR5, figure 17) : les préparer au brouillon. La partie II rapporte beaucoup de points pour peu de temps.

**Limite de la source** : extraction texte sans OCR ; les diagrammes d’états (figures 6–7), les courbes (figures 8–13, 17) et les schémas des documents réponse (DR1, DR4, DR5) sont des images sans texte. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée.

## Chaîne structurelle de l’Exolift

Cette question sert à fixer le vocabulaire du sujet : la chaîne d’énergie (Alimenter → Moduler → Convertir → Adapter → Agir) et la chaîne d’information (Acquérir → Traiter). **Rappel de cours** : un flux d’information est noté I, un flux d’énergie E, un flux de matière M ; dans un IBD, chaque bloc reçoit des flux et en émet.

### Q1
> [!INDICATION]
> S’appuyer sur le diagramme de blocs interne de la figure 4 : chaque fonction de la chaîne d’énergie (Alimenter, Moduler, Convertir, Adapter, Agir) correspond à un composant du diagramme de définition des blocs de la figure 3.

> [!INDICATION]
> Pour la nature des flux : la chaîne d’énergie ne transporte que de l’énergie (E) jusqu’au galet, qui met en mouvement la sangle (matière, M) et donc l’Exolift ; la chaîne d’information ne transporte que des informations (I).

#### Solution
D’après la figure 4, la chaîne structurelle complétée du DR1 est :

```text
Chaîne d’énergie
  Alimenter  = batterie 3            flux E : énergie électrique
  Moduler    = carte de puissance     flux E : énergie électrique de puissance
  Convertir  = moteur 4               flux E : énergie électrique modulée -> énergie mécanique moteur
  Adapter    = réducteur 5            flux E : énergie mécanique moteur
  Agir       = galet motorisé 6       flux E : énergie mécanique galet
                                       la sangle (matière, flux M) transmet le déplacement
                                       -> Exolift en mouvement (déplacement)

Chaîne d’information
  Acquérir : commande utilisateur = interface homme/machine (panneau 2)   flux I : commandes
             poids utilisateur   = axe dynamométrique 7                     flux I : informations poids
             vitesse angulaire   = capteur à effet Hall                     flux I : vitesse moteur
             Exolift à l’arrêt   = capteurs de fin de course                flux I : fin de course
  Traiter  : carte de commande                                             flux I : ordres moteurs
```

> [!METHODE]
> Pour compléter une chaîne fonctionnelle, partir de l’IBD (figure 4) et faire correspondre chaque verbe de la chaîne (Alimenter…Agir / Acquérir…Traiter) à un bloc, puis qualifier chaque flèche.

## Partie I — Étude du fonctionnement général du système

Cette partie analyse la loi de commande de vitesse $v(F_m)$ (Q2–Q4) et l’opération de pesée modélisée par deux diagrammes d’états (Q5). **Rappel de cours** : la fonction de Heaviside $u$ vaut 0 pour $x<0$ et 1 pour $x\ge0$ ; $u(x-a)$ est donc le « créneau » qui passe à 1 en $a$. Dans un diagramme d’états UML, on exécute les actions `entry` à l’entrée d’un état, `do` en permanence dans l’état, et les actions de transition (après `/`) au franchissement ; une action monostable non réaffirmée éteint la led.

### Q2
> [!INDICATION]
> « Se laisser pendre sans toucher l’échelle » se traduit par une valeur particulière de $F_m$ ; lire ensuite la loi de vitesse de la figure 5 à cette abscisse.

#### Solution
Se laisser pendre signifie que tout le poids de l’utilisateur est repris par l’Exolift : $F_m = P_u$. Comme $P_u > 0{,}8P_u$, la figure 5 donne :

$$\boxed{v = v_{min}}$$

En descente « mains libres », l’Exolift descend à la **vitesse minimale constante $v_{min}$** : c’est le comportement le plus sûr (plus la charge suspendue est grande, plus la vitesse est faible).

### Q3
> [!INDICATION]
> Au point B, $F_m = 0{,}8P_u$. Ralentir = se suspendre davantage (comment varie $F_m$ ?) ; accélérer = monter par ses propres bras (comment varie $F_m$ ?). Relire ensuite la loi de part et d’autre de B.

#### Solution
- L’utilisateur **ralentit** (se repose sur l’Exolift) : $F_m$ augmente au-delà de $0{,}8P_u$ ; la loi est au palier, donc $v$ **reste à $v_{min}$** ;
- il **accélère** : $F_m$ diminue sous $0{,}8P_u$ ; on remonte le segment de droite de la figure 5, donc **$v$ augmente linéairement** (jusqu’à $v_{max}$ si $F_m \le 0{,}05P_u$).

### Q4
> [!INDICATION]
> Écrire d’abord $v(F_m)$ par morceaux (trois zones délimitées par 0,05Pu et 0,8Pu), puis traduire chaque morceau avec des $u$ décalés ; la pente du segment intermédiaire fait intervenir $v_{max}-v_{min}$ et $0{,}8P_u-0{,}05P_u = 0{,}75P_u$.

> [!INDICATION]
> Pour que $v$ revienne à $v_{min}$ au-delà de 0,8Pu, il faut « annuler » la poursuite de la droite : ajouter un terme en $u(F_m-0{,}8P_u)$.

#### Solution
La figure 5 se lit : $v=v_{max}$ pour $F_m\le0{,}05P_u$ ; droite de $v_{max}$ à $v_{min}$ entre $0{,}05P_u$ et $0{,}8P_u$ ; $v=v_{min}$ au-delà. Avec $k=\dfrac{v_{max}-v_{min}}{0{,}75P_u}$ :

$$\boxed{v(F_m) = v_{max} - k\,(F_m-0{,}05P_u)\,u(F_m-0{,}05P_u) + k\,(F_m-0{,}8P_u)\,u(F_m-0{,}8P_u)}$$

Vérification par morceaux : $F_m<0{,}05P_u$ → $v=v_{max}$ ; entre les deux seuils → $v$ linéaire de $v_{max}$ à $v_{min}$ ; au-delà de $0{,}8P_u$ → $v=v_{max}-k\times0{,}75P_u=v_{min}$. On peut réécrire le terme initial $v_{max}u(0{,}05P_u-F_m)$ puisque $u(0{,}05P_u-F_m)=1-u(F_m-0{,}05P_u)$.

> [!PIEGE]
> Ne pas oublier le troisième terme : sans $u(F_m-0{,}8P_u)$, la droite continuerait à descendre sous $v_{min}$.

### Q5
> [!INDICATION]
> Rejouer le scénario événement par événement (ON à t=0, m=1 à t=1, remontée à t=2, suspension à t=5, m=1 à t=8, remontée à t=12) en partant de l’état initial OFF et en notant l’état atteint à chaque instant entier de 0 à 14 s.

> [!INDICATION]
> La mesure dure 3 s (phases 1, 2, 3 d’une seconde) ; la moyenne de $P_u$ est calculée à la fin, puis comparée à $[F_{min},F_{max}]$. Les leds sont monostables : allumées seulement si l’action apparaît dans l’état courant. Que vaut la moyenne à t=4 (utilisateur remonté à t=2) ? Et à t=11 (suspendu depuis t=5) ?

#### Solution
| $t$ (s) | état actif | leds allumées | Pmes | défaut |
|---|---|---|---|---|
| 0 | pesée / attente (ON, suspendu) | 2, 3, 4 vert | 0 | 0 |
| 1 | mesure, phase 1 (m = 1, BIP) | 2 vert | 0 | 0 |
| 2 | phase 2 | 2, 3 vert | 0 | 0 |
| 3 | phase 3 | 2, 3, 4 vert | 0 | 0 |
| 4 | défaut de pesée ($P_u<F_{min}$) | toutes (1 à 5) rouge | 0 | 1 |
| 5 | défaut de pesée | toutes rouge | 0 | 1 |
| 6 | défaut de pesée | toutes rouge | 0 | 1 |
| 7 | attente (after 3 s) | 2, 3, 4 vert | 0 | 1 |
| 8 | mesure, phase 1 (m = 1, BIP) | 2 vert | 0 | 1 |
| 9 | phase 2 | 2, 3 vert | 0 | 1 |
| 10 | phase 3 | 2, 3, 4 vert | 0 | 1 |
| 11 | bonne pesée ($P_u$ OK) | toutes vert | 1 | 1 |
| 12 | bonne pesée | toutes vert | 1 | 1 |
| 13 | bonne pesée | toutes vert | 1 | 1 |
| 14 | attente (after 3 s) | 2, 3, 4 vert | 1 | 1 |

Remarque : à la lecture littérale du diagramme, `défaut` n’est remis à 0 que sur ON (action d’entrée de « pesée ») : il vaut 1 de $t=4$ jusqu’à la prochaine mise sous tension, même après une bonne pesée. (Figures 6–7 en images : cette lecture est celle imposée par le texte de l’énoncé ; limite signalée dans la revue.)

> [!METHODE]
> Pour remplir un chronogramme d’états : reporter d’abord les fronts des entrées, puis à chaque front tester la garde de la transition sortant de l’état courant, exécuter les actions de transition, entry et do du nouvel état.

## Partie II — Étude de la chaîne d’information (informatique pour tous)

Cette partie enchaîne l’étalonnage du capteur (Q6–Q10, régression linéaire), deux filtres numériques (Q11–Q17) et trois requêtes SQL (Q18–Q20). **Rappel de cours** : la méthode des moindres carrés minimise $S=\sum\varepsilon_i^2$ ; avec numpy, `np.dot(X,Y)` fait le produit scalaire de deux tableaux de même longueur et `np.sum(X)` leur somme, sans boucle. Un filtre passe-bas du premier ordre a pour équation $\tau\dfrac{du^f}{dt}+u^f=u$ avec $f_c=1/(2\pi\tau)$.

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
plt.plot(P, a*P + b)         # droite de régression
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
Plus $n$ est grand, plus le signal est **lissé** : le bruit est atténué (variance divisée environ par $n$). Mais le signal utile est déformé : fronts arrondis, retard d’environ $(n-1)/2$ échantillons (à $n=1000$, la courbe est quasiment plate autour de la moyenne). **Compromis réduction du bruit / fidélité du signal** (bande passante).

### Q14
> [!INDICATION]
> Euler explicite : remplacer la dérivée par $(u^f_{i+1}-u^f_i)/(t_{i+1}-t_i)$ dans l’équation du passe-bas, puis isoler $u^f_{i+1}$. Valeur initiale : prendre la première mesure.

#### Solution
Avec $\tau=1/(2\pi f)$ :

$$\boxed{u^f_{i+1}=u^f_i+\frac{t_{i+1}-t_i}{\tau}\left(u_i-u^f_i\right)}$$

et l’on propose $u^f_0=u_0$. C’est un schéma explicite (la nouvelle valeur ne dépend que de valeurs connues) ; il est stable si le pas de temps est inférieur à $2\tau$.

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
- Filtre passe-bas : une opération par échantillon → **$O(N)$** en temps, $O(N)$ en mémoire.
- Moyenne glissante : somme de $n$ termes par point → **$O(Nn)$** en direct, ramenable à **$O(N)$** par somme cumulée (on retranche la valeur qui sort de la fenêtre).

Pour $n$ fixé, les deux sont en $O(N)$ (optimisée), la moyenne glissante avec une constante $n$ fois plus grande ; pour $n$ grand, la version naïve devient $O(N^2)$ : **le passe-bas est asymptotiquement plus efficace**.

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

Cette partie modélise la dynamique de l’Exolift chargé de son utilisateur (Q21), la machine électrique et le réducteur (Q22–Q26), puis la stabilité via la fonction de transfert en perturbation et son diagramme de Bode (Q27–Q30). **Rappel de cours** : théorème de la résultante dynamique (TRD) pour un système en translation ; théorème de l’énergie-puissance (TEP) $dE_c/dt = P_{ext}$ ; en Laplace avec conditions de Heaviside, dériver = multiplier par $p$ ; forme canonique du second ordre $H(p)=\frac{G}{1+\frac{2z}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ ; diagramme de Bode : gain en dB = somme des gains, cassures à chaque pôle/zéro.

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
> Passer les trois équations du moteur en Laplace (Heaviside) ; la charge se ramène sur l’arbre moteur (rapport $\lambda$, bras de levier $R_g$) et la sortie cinématique est $V=R_g\lambda\Omega_m$. Quels blocs grisés complètent le schéma (1/(Rm+Lm p), Kc, Ke, 1/(Jeq p), Rg λ) ?

#### Solution
En Laplace (conditions initiales nulles) :

$$U_m(p)=(R_m+L_mp)I_m(p)+K_e\Omega_m(p)$$

$$C_m(p)=K_cI_m(p)$$

$$J_{eq}p\,\Omega_m(p)=C_m(p)-R_g\lambda\big(P_{ex}+P_u-F_{u\to ec}(p)\big)$$

$$V(p)=R_g\lambda\,\Omega_m(p)$$

Schéma-bloc complété :

```text
Vcons --Kada--> (+) --Um--> [1/(Rm+Lm p)] --Im--> [Kc] --Cm--> (-) --[1/(Jeq p)]--> Om --[Rg lam]--> V
                 ^ -                                  ^ -
                 |                                    Cr = Rg*lam*(Pex + Pu - Fu->ec)
                 +---- E = Ke*Om <--------------------+
```

### Q23
> [!INDICATION]
> Écrire l’énergie cinétique de {arbre, réducteur, galet} de deux façons : $\frac12 J_e\omega_m^2$ et la somme des trois termes ; tout ramener à l’arbre moteur avec $\omega_r=\omega_g=\lambda\omega_m$. $J_r$ est déjà ramené à l’arbre de sortie du réducteur ; convertir $J_g$ de kg·mm² en kg·m².

#### Solution
$\frac12 J_e\omega_m^2=\frac12 J_m\omega_m^2+\frac12 J_r\omega_r^2+\frac12 J_g\omega_g^2$ avec $\omega_r=\omega_g=\lambda\omega_m$, d’où :

$$\boxed{J_e=J_m+(J_r+J_g)\lambda^2}$$

$$J_e=1{,}9\times10^{-4}+(1{,}9\times10^{-2}+62{,}628\times10^{-6})\times\frac{1}{900}\approx 2{,}11\times10^{-4}\ \text{kg·m}^2$$

### Q24
> [!INDICATION]
> Liaisons parfaites = puissance nulle des efforts de liaison. Quelles puissances reste-t-il ? La sangle (brin mou négligé) exerce sur le galet un moment $-F_{s\to ex}R_g\vec{y}$ ; utiliser $v=R_g\omega_g$.

#### Solution
Il reste la puissance du couple moteur $C_m\omega_m$ et celle du moment de la sangle sur le galet, $-F_{s\to ex}R_g\omega_g=-F_{s\to ex}v$ :

$$\boxed{P_{ext}=C_m\omega_m-F_{s\to ex}v}$$

### Q25
> [!INDICATION]
> TEP : $\dfrac{d}{dt}\left(\frac12 J_e\omega_m^2\right)=P_{ext}$. Diviser par $\omega_m$ et remplacer $v$ par $R_g\lambda\omega_m$.

#### Solution
$J_e\omega_m\dfrac{d\omega_m}{dt}=C_m\omega_m-F_{s\to ex}v$, d’où en divisant par $\omega_m$ :

$$\boxed{J_e\frac{d\omega_m}{dt}=C_m-F_{s\to ex}R_g\lambda}$$

### Q26
> [!INDICATION]
> Éliminer $F_{s\to ex}$ entre Q21 et Q25 : exprimer $F_{s\to ex}$ avec Q21 (avec $\dfrac{dv}{dt}=R_g\lambda\dfrac{d\omega_m}{dt}$), injecter dans Q25, et identifier le coefficient de $\dfrac{d\omega_m}{dt}$.

#### Solution
De Q21 : $F_{s\to ex}=(m_e+m_u)(g+R_g\lambda\dfrac{d\omega_m}{dt})-F_{u\to ec}$. En injectant dans Q25 et en regroupant les termes en $\dfrac{d\omega_m}{dt}$ :

$$\boxed{J_{eq}=J_e+(m_e+m_u)(R_g\lambda)^2}$$

Valeur numérique ($m_u=130$ kg) : $J_{eq}\approx 2{,}11\times10^{-4}+141{,}5\times10^{-6}\approx 3{,}5\times10^{-4}$ kg·m².

> [!METHODE]
> « Ramener » une masse en translation sur un arbre tournant : la masse $m$ se comporte comme une inertie $m(R_g\lambda)^2$ (énergie cinétique $\frac12 m v^2 = \frac12 m(R_g\lambda\omega_m)^2$).

### Q27
> [!INDICATION]
> Entrées nulles sauf $F_{u\to ec}$ : $V_{cons}=0$ donc $U_m=0$, ce qui exprime $I_m$ (et $C_m$) en fonction de $\Omega_m$ via la f.c.e.m. Assembler avec l’équation mécanique, puis $V=R_g\lambda\Omega_m$. Mettre sous forme canonique (K, $\tau_z$, $\omega_0$, $z$) et comparer à l’expression numérique de l’énoncé.

#### Solution
$U_m=0$ donne $I_m(p)=-\dfrac{K_e\Omega_m(p)}{R_m+L_mp}$, donc $C_m(p)=-\dfrac{K_cK_e}{R_m+L_mp}\Omega_m(p)$. L’équation mécanique (terme constant éliminé en perturbation) :

$$\left[J_{eq}p+\frac{K_cK_e}{R_m+L_mp}\right]\Omega_m(p)=R_g\lambda F_{u\to ec}(p)$$

$$\boxed{H_{pert}(p)=\frac{-V(p)}{F_{u\to ec}(p)}=\frac{-R_g^2\lambda^2(R_m+L_mp)}{(R_m+L_mp)J_{eq}p+K_eK_c}}$$

puis, en normalisant par $K_eK_c$ :

$$H_{pert}(p)=-K\frac{1+\tau_zp}{1+\frac{2z}{\omega_0}p+\frac{p^2}{\omega_0^2}}$$

avec $K=\dfrac{R_g^2\lambda^2R_m}{K_eK_c}\approx1{,}7\times10^{-5}$ m·s⁻¹·N⁻¹, $\tau_z=\dfrac{L_m}{R_m}\approx3{,}5\times10^{-3}$ s, $\omega_0=\sqrt{\dfrac{K_eK_c}{L_mJ_{eq}}}\approx218$ rad/s, $z=\dfrac{R_mJ_{eq}\omega_0}{2K_eK_c}\approx0{,}65$ — conforme à l’expression numérique de l’énoncé.

### Q28
> [!INDICATION]
> Un Bode se trace par morceaux : gain = somme des contributions en dB, phase = somme des phases. Quels sont les pôles et zéros de $H_{pert}$ ? ($\omega_0=218$ rad/s pôle double amorti $z=0{,}65$ ; zéro $\omega_z=1/\tau_z$.)

> [!INDICATION]
> Gain de départ $20\log_{10}K$ ; pente $-40$ dB/déc après le pôle double, puis $-20$ dB/déc après le zéro. Le signe $-$ de $H_{pert}$ décale la phase de $-180°$. Le gain réel au pôle vaut $20\log_{10}K-20\log_{10}(2z)$.

#### Solution
Avec $K=1{,}7\times10^{-5}$, $\omega_0=218$ rad/s, $z=0{,}65$, $\omega_z=1/\tau_z\approx286$ rad/s :

$$G_{dB}(\omega)=20\log_{10}K+10\log_{10}\!\left(1+\frac{\omega^2}{\omega_z^2}\right)-20\log_{10}\left|1+\frac{2z\,j\omega}{\omega_0}+\frac{(j\omega)^2}{\omega_0^2}\right|$$

$$\varphi(\omega)=-180°+\arctan\frac{\omega}{\omega_z}-\arg\!\left(1+\frac{2z\,j\omega}{\omega_0}+\frac{(j\omega)^2}{\omega_0^2}\right)$$

Tracé sur le DR5 : palier à $\approx-95{,}4$ dB jusqu’à 218 rad/s, puis $-40$ dB/déc, puis $-20$ dB/déc au-delà de $\approx286$ rad/s (gain $\approx-131$ dB en $10^4$) ; gain réel à $\omega_0$ : $\approx-97{,}7$ dB. Phase : $-180°$ à basse fréquence, $-180°$ de plus au pôle double, $+90°$ au zéro → $-270°$ (soit $+90°$ modulo 360°) ; à constante de signe près, 0° → −180° → −90°.

> [!PIEGE]
> Ne pas oublier le signe $-$ de $H_{pert}$ (phase décalée de $-180°$) ni que le pôle est double (pente $-40$ dB/déc, pas $-20$).

### Q29
> [!INDICATION]
> L’utilisateur progresse de barreau en barreau : une sollicitation par barreau. La période = entraxe / vitesse.

#### Solution
Une sollicitation tous les $e=0{,}4$ m à $v=0{,}4$ m/s, soit $T=1$ s :

La période vaut $T = e/v = 1$ s, d’où :

$$\boxed{f_{sol} = 1\ \text{Hz}}$$

soit $\omega_{sol} = 2\pi \approx 6{,}28$ rad/s.

### Q30
> [!INDICATION]
> Comparer $\omega_{sol}$ à $\omega_0$ (et à la pulsation de résonance $\omega_0\sqrt{1-2z^2}$) : que vaut $|H|$ à basse fréquence ? En déduire l’amplitude de la fluctuation de vitesse $\Delta v=|H|\Delta F_{u\to ec}$.

#### Solution
$\omega_{sol}=6{,}28$ rad/s $\ll \omega_0=218$ rad/s (résonance vers $\approx86$ rad/s $\approx13{,}7$ Hz) : $|H(j\omega_{sol})|\approx K=1{,}7\times10^{-5}$, pas d’amplification. Avec $\Delta F_{u\to ec}=P_u\approx1275$ N, $\Delta v\approx0{,}02$ m/s, négligeable devant 0,4 m/s. **Pas de résonance à 1 Hz : l’exigence 1.3.2 est respectée.**

#### Compléments de cours — Partie III (dynamique, moteur, stabilité)

**TRD et TEP.** Pour un système indéformable en translation selon $\vec{z}$ : $\sum F_{ext,z}=m\dfrac{dv}{dt}$ (TRD) ; $\dfrac{dE_c}{dt}=P_{ext}$ (TEP), avec $E_c=\frac12 m v^2$ en translation, $\frac12 J\omega^2$ en rotation. Pour un ensemble {moteur + réducteur + galet + masse entraînée}, on ramène tout sur l’arbre moteur : inerties propres + masse ramenée $m(R_g\lambda)^2$.

**Moteur à courant continu en transitoire.** $u_m=(R_m+L_mp)i_m+K_e\omega_m$, $c_m=K_ci_m$ en Laplace (Heaviside) ; la constante de couple égale la constante de f.c.e.m. ($K_c=K_e$ ici). La charge se ramène en couple résistant $C_r$ par le rapport de réduction et le bras de levier.

**Fonction de transfert en perturbation.** On linearise autour du point de fonctionnement (les termes constants s’éliminent), on annule les entrées autres que la perturbation, et on met en forme canonique : gain statique $K$, pôle double $\omega_0$, amortissement $z$, zéro $\tau_z$. Diagramme de Bode : $G_{dB}=20\log_{10}|H(j\omega)|$, cassures à chaque pôle/zéro ($\pm20$ dB/déc par pôle simple, $\pm40$ pour un double), phase $\varphi=\arg H(j\omega)$ ; résonance si $z<1/\sqrt2$, à $\omega_r=\omega_0\sqrt{1-2z^2}$, avec amplification $\approx\frac{1}{2z\sqrt{1-z^2}}$.

## Partie IV — Assurer la sécurité du technicien

Cette partie étudie le contact galet/sangle à la limite d’adhérence (Q31–Q38) puis le dimensionnement du brin mou (Q39–Q41) et l’irréversibilité (Q42). **Rappel de cours** : loi de Coulomb à la limite d’adhérence $|T|=fN$ ; pour une sangle enroulée d’un angle $\alpha$ sur un cylindre, $T_{tendu}=T_{mou}e^{f\alpha}$ (loi de la sangle/cabestan), obtenue en écrivant l’équilibre d’un élément de sangle ($dF_n=Td\theta$, $dF_t=-dT$) et la loi de Coulomb.

### Q31
> [!INDICATION]
> Isoler {galet de renvoi + portion de sangle}. Quelles actions extérieures ? La liaison pivot parfaite a un moment nul en A. Exprimer le moment des deux tensions en A (même bras de levier R).

#### Solution
Le TMD en A sur {galet de renvoi + sangle}, inerties négligées, donne $T\,R-(T+dT)R=0$ :

$$\boxed{T=T'}$$

**Le galet de renvoi ne modifie pas la tension de la sangle.**

### Q32
> [!INDICATION]
> Moment en O = $\overrightarrow{OM}\wedge d\vec{F}$ avec $\overrightarrow{OM}=R_g\vec{n}$ et $d\vec{F}=dF_n\vec{n}+dF_t\vec{t}$ : quelle composante contribue ? Quelle est la valeur de $\vec{n}\wedge\vec{t}$ dans le paramétrage de la figure 16 ?

#### Solution
$\overrightarrow{OM}\wedge d\vec{F}=R_g\vec{n}\wedge(dF_n\vec{n}+dF_t\vec{t})=R_gdF_t(\vec{n}\wedge\vec{t})$. Avec $\vec{n}\wedge\vec{t}=\vec{y}$ :

$$\boxed{d\vec{M}_O=R_g\,dF_t\,\vec{y}}$$

(seule la composante tangentielle crée un moment en O).

### Q33
> [!INDICATION]
> Composition des vitesses : $\vec{V}(M,s/g)=\vec{V}(M,s/Ex)-\vec{V}(M,g/Ex)$, chaque terme s’écrit $\omega\vec{y}\wedge\overrightarrow{OM}$ avec $\overrightarrow{OM}=R_g\vec{n}$ et $\vec{y}\wedge\vec{n}=\vec{t}$. Le frottement de Coulomb s’oppose au glissement relatif : quel est le sens de $dF_t$ quand $\omega_g>\omega_s$ (montée) ?

#### Solution

$$\boxed{\vec{V}(M,s/g)=R_g(\omega_s-\omega_g)\vec{t}}$$

$dF_t$ (galet sur sangle) est opposé au glissement : en montée $\omega_g>\omega_s$ (la sangle est solidaire de l’échelle), le glissement est selon $-\vec{t}$ et $dF_t$ selon $+\vec{t}$ : le galet entraîne la sangle.

### Q34
> [!INDICATION]
> Énoncer la loi de Coulomb à la limite d’adhérence entre les deux composantes de l’effort élémentaire.

#### Solution

$$\boxed{|dF_t|=f\,dF_n}$$

### Q35
> [!INDICATION]
> PFS sur l’élément de sangle (masse négligeable) : $\vec{T}u_1+(\vec{T}+d\vec{T})u_2+d\vec{F}=\vec0$, avec $u_1$ et $u_2$ faisant un angle $d\theta$. Projeter sur la tangente et la normale au milieu de l’élément (les composantes des tensions font $\cos(d\theta/2)$ et $\sin(d\theta/2)$).

#### Solution
Projection sur $\vec{t}$ et $\vec{n}$ :

$$dF_t=-dT\cos\frac{d\theta}{2}$$

$$dF_n=(2T+dT)\sin\frac{d\theta}{2}$$

### Q36
> [!INDICATION]
> Développement limité à l’ordre 1 en $d\theta$ des deux relations exactes de Q35 : $\sin(d\theta/2)\approx d\theta/2$, $\cos(d\theta/2)\approx1$, et $dT\,d\theta$ est négligeable.

#### Solution

$$\boxed{dF_n=T\,d\theta}$$

$$\boxed{dF_t=-dT}$$

### Q37
> [!INDICATION]
> Combiner Q34 et Q36 : $|dT|=fT\,d\theta$. Choisir le signe de $dT$ (en montée, T décroît du brin tendu vers le brin mou) et intégrer de $\theta_{min}$ (où $T=P_{tot}$) à $\theta$.

#### Solution
$dT=-fT\,d\theta$ soit $\dfrac{dT}{T}=-f\,d\theta$, d’où :

$$\boxed{T(\theta)=P_{tot}\,e^{-f(\theta-\theta_{min})}}$$

### Q38
> [!INDICATION]
> Le couple transmis au galet = moment en O des deux tensions = $R_g(T_{tendu}-T_{mou})$ ; $T_{mou}=T(\theta_{min}+\alpha)$ avec $\alpha$ = angle d’enroulement total.

#### Solution

$$\boxed{C_t=R_gP_{tot}\left(1-e^{-f\alpha}\right)}$$

### Q39
> [!INDICATION]
> Réécrire la condition d’adhérence sous la forme $T_{tendu}\le T_{mou}e^{f\alpha}$. Que devient-elle si $T_{mou}\approx0$ (pas de contre-poids) ? Lire la figure 17 : pour un brin tendu fixé, comment évolue $T_{mou}$ avec $\alpha$, et quelle valeur faut-il pour transmettre ~1400 N à $\alpha=232°$ ?

#### Solution
Sans contre-poids, $T_{mou}\approx0$ et aucun couple n’est transmissible ($e^{f\alpha}\times0=0$) : le galet patine. La figure 17 montre qu’à brin tendu fixé, $T_{mou}$ décroît avec $\alpha$ et n’atteint 40 N que pour $\alpha$ proche de 232° : **le contre-poids garantit une tension minimale $T_{mou}\approx40$ N dans le brin mou, indispensable à la transmission du couple par adhérence** (et au maintien de la sangle plaquée sur le galet).

### Q40
> [!INDICATION]
> Poids du contre-poids = (masse suspendue + masse de la portion de sangle de 2 m) × g ; la masse linéique est 0,07 kg/m.

#### Solution
Masse totale $=4+2\times0{,}07=4{,}14$ kg :

$$\boxed{T_{mou}=4{,}14\times9{,}81\approx40{,}6\ \text{N}\approx40\ \text{N}}$$

### Q41
> [!INDICATION]
> Exigence 1.3.3 : utilisateur de 130 kg max, Exolift de 12 kg → calculer $P_{tot}$. Puis lire sur la figure 17 (zoom de droite) l’angle où la courbe de brin tendu ≈ 1400 N atteint $T_{mou}=40$ N, et comparer à 232°.

#### Solution

$$\boxed{P_{tot}=(130+12)\times9{,}81\approx1393\ \text{N}}$$

Condition d’adhérence $P_{tot}\le T_{mou}e^{f\alpha}$. Lecture de la figure 17 : la courbe ≈ 1400–1420 N coupe $T_{mou}=40$ N à $\alpha\approx230$–232°, donc $\alpha_{min}\approx232°$. Le constructeur a choisi 232° : **choix validé** (marge faible). (Image : à défaut, $f\approx0{,}87$ lu sur les courbes donne $\alpha_{min}=\ln(1393/40{,}6)/f\approx4{,}0$ rad $\approx230°$.)

> [!PIEGE]
> Ne pas oublier la masse de l’Exolift (12 kg) dans $P_{tot}$, et utiliser la masse linéique pour le brin mou en Q40.

### Q42
> [!INDICATION]
> Que se passe-t-il si l’alimentation est coupée et que le réducteur est réversible ? Penser au couple de charge (poids) et au sens de rotation.

#### Solution
Avec un réducteur **irréversible**, le couple de charge ne peut pas entraîner le moteur en arrière : si le courant est coupé (panne, arrêt d’urgence), l’Exolift **reste bloqué en position** et ne redescend pas — l’utilisateur ne peut pas chuter. C’est une sécurité passive conforme à l’exigence 1.3.

#### Compléments de cours — Partie IV (contact galet/sangle, adhérence)

**Équilibre d’un élément de sangle.** Pour un élément d’angle $d\theta$ : $dF_n=(2T+dT)\sin(d\theta/2)$ et $dF_t=-dT\cos(d\theta/2)$ ; au premier ordre, $dF_n=Td\theta$ et $dF_t=-dT$. Avec Coulomb à la limite ($|dF_t|=fdF_n$) : $\dfrac{dT}{T}=\pm f\,d\theta$, d’où la **loi de la sangle** $T_{tendu}=T_{mou}e^{f\alpha}$ (ou $T(\theta)=P_{tot}e^{-f(\theta-\theta_{min})}$). Le couple transmissible vaut $C_t=R_g(T_{tendu}-T_{mou})$.

**Rôle du contre-poids.** Sans tension minimale dans le brin mou, l’adhérence est impossible ($T_{tendu}\le T_{mou}e^{f\alpha}$ avec $T_{mou}\approx0$) : le contre-poids assure $T_{mou}\approx40$ N, ce qui permet de transmettre $P_{tot}\approx1400$ N avec $\alpha=232°$.

**Réducteur irréversible.** Le couple résistant ne peut pas faire tourner le moteur à l’envers : en cas de perte d’alimentation, le système reste bloqué (sécurité passive).

## Bilan

**Méthodes à retenir** :

- Chaînes fonctionnelles : IBD → composants et nature des flux (I/E/M) (Q1). Heaviside décalée pour une loi par morceaux (Q4) ; chronogrammes d’états rejoués front par front, actions entry/do, leds monostables (Q5).
- Régression linéaire sans boucle (`np.dot`, `np.sum`) (Q6–Q10) ; moyenne glissante ($O(Nn)$ ou $O(N)$ optimisée) et passe-bas par Euler explicite ($O(N)$) (Q11–Q17) ; SQL : COUNT/WHERE, JOIN, GROUP BY/AVG/ORDER BY (Q18–Q20).
- Mécanique : TRD sur l’ensemble {Exolift + utilisateur} (Q21), TEP sur {arbre, réducteur, galet} (Q24–Q25), inerties ramenées $J_e=J_m+(J_r+J_g)\lambda^2$, $J_{eq}=J_e+(m_e+m_u)(R_g\lambda)^2$ (Q23, Q26) ; moteur en Laplace, forme canonique $H_{pert}=-K\frac{1+\tau_zp}{1+\frac{2z}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ (Q27) ; Bode tracé par morceaux, résonance à $\omega_0\sqrt{1-2z^2}$ (Q28–Q30).
- Contact et sécurité : galet de renvoi = tension conservée (Q31) ; équilibre de l’élément de sangle $dF_n=Td\theta$, $dF_t=-dT$ (Q35–Q36) ; loi de la sangle $T=P_{tot}e^{-f(\theta-\theta_{min})}$, couple $C_t=R_gP_{tot}(1-e^{-f\alpha})$ (Q37–Q38) ; contre-poids $T_{mou}\approx40$ N, $\alpha=232°$ validé pour $P_{tot}\approx1393$ N (Q39–Q41) ; réducteur irréversible = blocage en panne (Q42).

**Pré-requis à revoir** : chaînes fonctionnelles et IBD, diagrammes d’états UML, moindres carrés et numpy vectorisé, discrétisation d’Euler, SQL (jointures, agrégats), TRD/TEP, moteur à courant continu en transitoire, formes canoniques et Bode, loi de Coulomb et loi de la sangle sur un cylindre.

**Questions classiques transposables** : Q4 (Heaviside), Q5 (diagramme d’états), Q7–Q10 (régression numpy), Q14–Q15 (Euler), Q17 (complexité), Q20 (SQL agrégat), Q21–Q26 (TRD/TEP et inerties ramenées), Q27–Q28 (forme canonique et Bode), Q36–Q38 (loi de la sangle), Q41 (dimensionnement par lecture de courbe).

**Limites** : les questions appuyées sur des documents images non OCRisés (figures 6–7, 8–13, 17, DR1, DR4, DR5) ont été traitées par la méthode, avec les valeurs déduites du texte ; les lectures graphiques (Q5, Q28, Q39, Q41) sont données à titre indicatif — la revue détaille ces limites.
