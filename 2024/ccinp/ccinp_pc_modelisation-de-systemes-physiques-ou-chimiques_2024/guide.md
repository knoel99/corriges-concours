# CCINP PC — Modélisation de systèmes physiques ou chimiques 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique filière PC du concours CCINP, session 2024 (épreuve mutualisée avec E3A-Politech, code PC7MO, **durée 4 h**, **calculatrices autorisées**). Le sujet, « En voiture ! », est composé de **trois parties indépendantes**, de **59 questions** et d'une annexe rappelant les commandes utiles de `numpy` et `matplotlib.pyplot` (création de matrice nulle, indexation 0-based, `np.sum`, `plt.bar` et titres d'axes).

**Découpage et notions mobilisées** :

- **Partie I — Principe des capteurs pneumatiques (Q1–Q17)** : acoustique linéaire en géométrie 1D (conservation de la masse sur une tranche de fluide, équation d'Euler linéarisée, lois de comportement isentropique du gaz et du tube, équation de d'Alembert et célérité) ; puis **Python appliqué au traitement de données** (indexation d'un tableau à deux indices, somme d'une ligne, recherche de maximum avec mémorisation des indices, diagramme à bâtons).
- **Partie II — Modélisation microscopique d'un embouteillage (Q18–Q37)** : modèle de poursuite $\dot x_n=f(X_n)$ ; état uniforme et distance de sécurité ; **résolution numérique par la méthode d'Euler explicite** (remplissage d'une matrice) ; puis linéarisation (développement limité à l'ordre 1) et **équation de transport**, onde progressive de ralentissement.
- **Partie III — Batterie Li-ion (Q38–Q59)** : oxydo-réduction (degrés d'oxydation, demi-équations, capacité électrique $Q=nF$), **cristallographie** (réseau cfc, sites tétraédriques et octaédriques, rayons ioniques), **électronique** (ALI idéaux en régime linéaire, suiveur, diviseur de tension, charge à courant constant) et **intégration numérique** (méthode des trapèzes).

**Difficulté et gestion du temps** : 4 h pour 59 questions, soit environ 4 minutes par question en moyenne. Les parties sont indépendantes : en cas de blocage, passer à la suite. **Questions abordables à ne pas manquer** : Q1–Q4 (bilans directement guidés par l'énoncé), Q10–Q11 (célérité, formule directe), Q13–Q17 (Python, commandes de l'annexe), Q18–Q22 (étude de fonction et logarithme), Q23–Q30 (compléter un script ligne à ligne), Q38–Q45 (redox et cours de cristallographie), Q51–Q57 (montage à ALI et trapèzes), Q58–Q59 (programme court et application numérique).

**Limite de la source** : extraction texte sans OCR ; les figures (schémas du tube, du trafic, de la cellule, du montage à ALI figure 12, courbes de charge figure 11, diagramme simulé figure 7) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte ou de la théorie, avec la limite signalée (voir la revue).

## Partie I — Principe des capteurs pneumatiques

Cette partie enchaîne l'établissement de l'équation de propagation dans le tube souple (Q1–Q11) et un traitement de données Python (Q12–Q17).

**Rappels de cours.** *Approximation acoustique* : chaque grandeur s'écrit valeur d'équilibre + petite perturbation d'ordre 1 ; on ne garde que les termes d'ordre 1 dans les équations. *Bilan de masse sur une tranche* $[x,x+dx]$ : variation de masse = masse entrante − masse sortante. *Équation d'Euler* (fluide parfait, sans pesanteur) : $\rho\frac{Dv}{Dt}=-\frac{\partial P}{\partial x}$, avec $\frac{Dv}{Dt}=\frac{\partial v}{\partial t}+v\frac{\partial v}{\partial x}$ (terme local + terme convectif). *Équation de d'Alembert 1D* : $\frac{\partial^2 u}{\partial t^2}=c^2\frac{\partial^2 u}{\partial x^2}$. *Python* : les tableaux sont indicés à partir de 0 ; `np.sum(ligne)` somme une ligne ; `plt.bar(x, hauteurs)` trace un diagramme à bâtons.

### Q1
> [!INDICATION]
> La masse d'une tranche de fluide est le produit masse volumique × section × épaisseur.

> [!INDICATION]
> Exprimer cette masse aux deux instants t et t+dt, en faisant intervenir ρ(x,·), A(x,·) et dx.

#### Solution
La tranche d'air entre $x$ et $x+dx$ a pour masse à l'instant $t$ :

$$dm(t)=\rho(x,t)\,A(x,t)\,dx$$

et à l'instant $t+dt$ :

$$dm(t+dt)=\rho(x,t+dt)\,A(x,t+dt)\,dx$$

### Q2
> [!INDICATION]
> Pendant dt, le fluide qui entre en x est celui contenu dans le cylindre de base A(x,t) et de longueur v(x,t)dt.

#### Solution
Masse entrante pendant $dt$ :

$$\delta m_e=\rho(x,t)\,v(x,t)\,A(x,t)\,dt$$

Masse sortante en $x+dx$ pendant la même durée :

$$\delta m_s=\rho(x+dx,t)\,v(x+dx,t)\,A(x+dx,t)\,dt$$

### Q3
> [!INDICATION]
> Bilan de masse : variation de la masse du système entre t et t+dt = masse entrante − masse sortante.

> [!INDICATION]
> Diviser par dx·dt et passer à la limite dx, dt → 0 pour faire apparaître des dérivées partielles.

#### Solution
$dm(t+dt)-dm(t)=\delta m_e-\delta m_s$, soit

$$\bigl[\rho A\bigr](x,t+dt)-\bigl[\rho A\bigr](x,t)=\bigl[\rho A v\bigr](x,t)-\bigl[\rho A v\bigr](x+dx,t)$$

À la limite $dx,dt\to 0$ :

$$\boxed{\frac{\partial(\rho A)}{\partial t}+\frac{\partial(\rho A v)}{\partial x}=0}$$

> [!METHODE]
> Toute équation de conservation sur une tranche 1D s'obtient ainsi : bilan entre t et t+dt, division par dx·dt, passage à la limite.

### Q4
> [!INDICATION]
> Développer ρA et ρAv à l'ordre 1 : les produits de deux perturbations (ρ1a1, ρ1v, a1v) sont d'ordre 2 et disparaissent.

> [!INDICATION]
> Diviser le résultat par ρ0A0 pour obtenir la forme (1) de l'énoncé.

#### Solution
$\rho A\approx \rho_0A_0+\rho_0 a_1+A_0\rho_1$ et $\rho A v\approx \rho_0A_0 v$, d'où :

$$\rho_0\frac{\partial a_1}{\partial t}+A_0\frac{\partial \rho_1}{\partial t}+\rho_0A_0\frac{\partial v}{\partial x}=0$$

$$\boxed{\frac{1}{A_0}\frac{\partial a_1}{\partial t}+\frac{1}{\rho_0}\frac{\partial \rho_1}{\partial t}+\frac{\partial v}{\partial x}=0}\quad(1)$$

> [!PIEGE]
> Ne garder que les termes d'ordre 1 : une équation « linéarisée » ne contient aucun produit de perturbations.

### Q5
> [!INDICATION]
> Écrire l'équation d'Euler d'un fluide parfait (pas de viscosité), sans pesanteur, projetée sur l'axe du tube.

#### Solution
En écoulement unidirectionnel :

$$\rho\left(\frac{\partial v}{\partial t}+v\frac{\partial v}{\partial x}\right)=-\frac{\partial P}{\partial x}$$

La dérivée particulaire comporte le **terme local** $\frac{\partial v}{\partial t}$ et le **terme convectif** $v\frac{\partial v}{\partial x}$.

### Q6
> [!INDICATION]
> Linéariser Euler : remplacer ρ par ρ0 et P par P0+p1 ; quel terme devient d'ordre 2 ?

#### Solution
Le terme convectif $v\frac{\partial v}{\partial x}$ est d'ordre 2, il disparaît ; il reste :

$$\boxed{\rho_0\frac{\partial v}{\partial t}=-\frac{\partial p_1}{\partial x}}\quad(2)$$

### Q7
> [!INDICATION]
> Dans D = (1/A)(∂A/∂P)_S, remplacer A par A0 et ∂A/∂P par ∂a1/∂p1 (les corrections sont d'ordre 1 sur des dérivées de perturbations).

#### Solution
$D=\frac{1}{A_0}\frac{\partial a_1}{\partial p_1}$, donc $a_1$ est proportionnelle à $p_1$ :

$$\boxed{a_1=A_0D\,p_1}\quad(3)$$

### Q8
> [!INDICATION]
> Même démarche avec χ_s = (1/ρ)(∂ρ/∂P)_S.

#### Solution
$\chi_s=\frac{1}{\rho_0}\frac{\partial\rho_1}{\partial p_1}$, donc :

$$\boxed{\rho_1=\rho_0\chi_s\,p_1}\quad(4)$$

### Q9
> [!INDICATION]
> Porter (3) et (4) dans (1) : éliminer a1 et ρ1 pour ne garder que p1 et v.

#### Solution
$\frac{1}{A_0}\frac{\partial a_1}{\partial t}=D\frac{\partial p_1}{\partial t}$ et $\frac{1}{\rho_0}\frac{\partial\rho_1}{\partial t}=\chi_s\frac{\partial p_1}{\partial t}$, d'où :

$$\boxed{(\chi_s+D)\frac{\partial p_1}{\partial t}+\frac{\partial v}{\partial x}=0}\quad(5)$$

### Q10
> [!INDICATION]
> Dériver (5) par rapport à t et (2) par rapport à x, puis éliminer la dérivée croisée de v.

> [!INDICATION]
> Identifier c² et vérifier l'unité de c (Pa⁻¹ = m·s²·kg⁻¹).

#### Solution

$$(\chi_s+D)\frac{\partial^2 p_1}{\partial t^2}+\frac{\partial^2 v}{\partial x\,\partial t}=0$$

$$\rho_0\frac{\partial^2 v}{\partial x\,\partial t}=-\frac{\partial^2 p_1}{\partial x^2}$$

En éliminant $\frac{\partial^2 v}{\partial x\partial t}$ :

$$\frac{\partial^2 p_1}{\partial t^2}=c^2\frac{\partial^2 p_1}{\partial x^2},\qquad \boxed{c=\frac{1}{\sqrt{\rho_0(\chi_s+D)}}}$$

Unités : $[\rho_0\chi_s]=\mathrm{s^2\,m^{-2}}$ donc $[c]=\mathrm{m\,s^{-1}}$. C'est l'équation de d'Alembert.

> [!METHODE]
> Pour passer d'un système couplé (équations en p1 et v) à une seule équation en p1 : dériver chaque équation par rapport à la variable manquante et éliminer.

### Q11
> [!INDICATION]
> Application numérique directe de c = 1/√(ρ0(χ_s+D)). Comparer à la célérité dans l'air libre, 1/√(ρ0χ_s).

#### Solution

$$c=\frac{1}{\sqrt{1{,}3\times(5{,}1+6{,}6)\times10^{-6}}}=\frac{1}{\sqrt{1{,}521\times10^{-5}}}$$

$$\boxed{c\approx 256\ \mathrm{m\,s^{-1}}\approx 2{,}6\times10^{2}\ \mathrm{m\,s^{-1}}}$$

C'est moins que dans l'air libre ($\approx 341\ \mathrm{m\,s^{-1}}$) : la distensibilité $D$ du tube « assouplit » le milieu et ralentit l'onde.

### Q12
> [!INDICATION]
> Pourquoi un tube usé fausse-t-il la mesure ? Penser étanchéité (fuites) et élasticité (la distensibilité D évolue).

#### Solution
En vieillissant, le caoutchouc se microfissure (fuites : la surpression n'est plus transmise intacte) et perd de son élasticité. Le compteur détecte alors mal, voire pas du tout, le passage des roues. Changer le tube après 15 jours garantit la fiabilité du comptage (l'archive de l'exemple couvre 10 jours < 15 jours).

### Q13
> [!INDICATION]
> Une ligne du tableau = 24 valeurs = 24 heures = un jour.

#### Solution
Le tableau comporte 10 lignes :

$$\boxed{\text{enregistrement de } 10 \text{ jours}}$$

### Q14
> [!INDICATION]
> Les indices Python commencent à 0 : 5ᵉ jour → ligne 4 ; créneau 13 h–14 h → colonne 13 (colonne 0 = 0 h–1 h).

#### Solution

```python
print(mesures[4][13])
```

> [!PIEGE]
> L'erreur classique est mesures[5][13] ou mesures[4][14] : oublier le décalage d'indice 0, ou confondre le numéro de l'heure avec l'indice de la colonne.

### Q15
> [!INDICATION]
> Boucler sur les 10 lignes et sommer chaque ligne avec np.sum (annexe A).

#### Solution
Instruction 2.1 = `range(10)`, instruction 2.2 = `np.sum(mesures[i])` :

```python
for i in range(10):
    print('nombre de véhicules détectés le', i+1, 'ème jour :', np.sum(mesures[i]))
```

### Q16
> [!INDICATION]
> Double boucle sur i (jours) et j (heures) ; tester si la valeur dépasse le max courant, et dans ce cas mémoriser la valeur, le jour (i+1) et l'heure (j).

#### Solution
3.1 = `range(10)`, 3.2 = `range(24)`, 3.3 = `mesures[i][j] > max`, 3.4 = `mesures[i][j]`, 3.5 = `i+1, j`, 3.6 = `jour`, 3.7 = `heure`, 3.8 = `heure+1` :

```python
max = 0
for i in range(10):
    for j in range(24):
        if mesures[i][j] > max:
            max = mesures[i][j]
            jour, heure = i+1, j
print('le pic vaut', max, 'véhicules/heure')
print('pic atteint le', jour, 'ème jour entre', heure, 'et', heure+1, 'heures')
```

### Q17
> [!INDICATION]
> Annexe B : plt.bar(x, hauteurs) trace les bâtons ; plt.grid() affiche la grille ; plt.xlabel/ylabel titrent les axes ; plt.title nomme le graphique.

> [!INDICATION]
> La figure 4 représente le premier jour : les hauteurs sont la ligne 0 du tableau.

#### Solution
4.1 = `bar`, 4.2 = `mesures[0]`, 4.3 = `grid()`, 4.4 = `xlabel('heure de la journée')`, 4.5 = `ylabel('nombre de véhicules')`, 4.6 = `title('nombre de véhicules détectés par heure le premier jour')` :

```python
heure = [k for k in range(1, 25)]
plt.bar(heure, mesures[0])
plt.grid()
plt.xlabel('heure de la journée')
plt.ylabel('nombre de véhicules')
plt.title('nombre de véhicules détectés par heure le premier jour')
```

## Partie II — Modélisation microscopique d'un embouteillage routier

Cette partie propose un modèle de poursuite individuel (Q18–Q22), sa simulation par Euler explicite (Q23–Q31), puis l'équation continue de propagation du ralentissement (Q32–Q37).

**Rappels de cours.** *Modèle de poursuite* : $\dot x_n=f(x_{n-1}-x_n)$ avec $f$ croissante, nulle sous un seuil $X_{min}$, majorée par $V_{max}$. *Euler explicite* : $y_{m+1}=y_m+(t_{m+1}-t_m)\,f(t_m,y_m)$. *Développement limité à l'ordre 1* : $f(x)\approx f(a)+(x-a)f'(a)$. *Équation de transport* : $\partial_t u-c\,\partial_x u=0$, solutions $u(x,t)=g(x+ct)$ (onde progressive vers les x décroissants si c > 0).

### Q18
> [!INDICATION]
> Allure de 1 − exp(−(X−Xmin)/20) : valeur et pente en Xmin, concavité, asymptote.

> [!INDICATION]
> Vérifier une à une les trois propriétés exigées du modèle (croissante, entre 0 et Vmax, nulle sous Xmin).

#### Solution
$f(X)=0$ pour $X\le 7$ m ; pour $X\ge 7$ m, $f$ part de 0 avec la pente $f'(7)=V_{max}/20=1{,}5\ \mathrm{s^{-1}}$, croît de façon concave et tend vers l'asymptote $V_{max}=30\ \mathrm{m\,s^{-1}}$. Valeurs : $f(27)\approx 19{,}0$ ; $f(47)\approx 25{,}9\ \mathrm{m\,s^{-1}}$.

Oui : $f$ est **croissante**, **comprise entre 0 et $V_{max}$**, et **nulle pour $X\le X_{min}$** : conforme au modèle.

### Q19
> [!INDICATION]
> X = x_{n−1} − x_n ; dériver cette définition en trafic stationnaire (tous les ẋ_n = V).

> [!INDICATION]
> V = f(X) avec f croissante : comment varie X quand V augmente ? Que vaut f à l'infini ?

#### Solution
$\frac{dX_n}{dt}=\dot x_{n-1}-\dot x_n=V-V=0$ : $X$ est constante. Comme $f$ est croissante, $X$ **augmente avec $V$**. Enfin $f(X)<V_{max}$ pour tout $X$ fini :

$$\boxed{V<V_{max}\ \text{toujours}}$$

### Q20
> [!INDICATION]
> Que vaut f(X) si X ≤ Xmin ?

#### Solution
Si $X\le X_{min}$, $f(X)=0$ : les véhicules sont à l'arrêt, le trafic est **embouteillé (bouchon)**.

### Q21
> [!INDICATION]
> Résoudre V = Vmax(1 − exp(−(d−Xmin)/20)) : isoler l'exponentielle, puis passer au logarithme.

#### Solution

$$20=30\left(1-e^{-(d-7)/20}\right)$$

$$e^{-(d-7)/20}=\frac{1}{3}$$

$$\boxed{d=7+20\ln 3\approx 29{,}0\ \mathrm{m}}$$

### Q22
> [!INDICATION]
> La règle des deux secondes à V = 20 m/s donne une distance V×2 s ; comparer à d.

#### Solution
La règle donne $2\times 20=40$ m $>d\approx 29$ m : le modèle conduit à une distance intervéhiculaire **plus faible** que la recommandation du code de la route. À 40 m, le modèle imposerait $f(40)\approx 24\ \mathrm{m\,s^{-1}}>20\ \mathrm{m\,s^{-1}}$ : la règle des deux secondes est plus conservative.

### Q23
> [!INDICATION]
> resultat contient deux sous-listes : positions du véhicule de tête, puis instants. M est le nombre de positions.

#### Solution

```python
M = len(resultat[0])    # instruction 5.1
```

### Q24
> [!INDICATION]
> Annexe A : np.zeros((n, m)) crée une matrice n×m de zéros.

#### Solution

```python
L = np.zeros((N, M))    # instruction 5.2
```

### Q25
> [!INDICATION]
> À t = 0, le véhicule n est à l'abscisse −n·d : remplir la colonne 0 de L par une boucle sur n.

#### Solution
5.3 = `range(N)`, 5.4 = `L[n, 0] = -d*n` :

```python
for n in range(N):
    L[n, 0] = -d*n
```

### Q26
> [!INDICATION]
> La ligne 0 de L (véhicule de tête) est la première sous-liste de resultat ; en Python, L[0,:] désigne toute la ligne 0.

#### Solution

```python
L[0, :] = resultat[0]    # instruction 5.5
```

### Q27
> [!INDICATION]
> Traduire la définition par morceaux de f : if X ≥ Xmin, renvoyer Vmax(1−exp(−(X−Xmin)/20)) ; else renvoyer 0.

#### Solution
6.1 = `X >= Xmin`, 6.2 = `Vmax*(1-np.exp(-(X-Xmin)/20))`, 6.3 = `return 0` :

```python
Vmax, Xmin = 30, 7
def f(X):
    if X >= Xmin:
        return Vmax*(1-np.exp(-(X-Xmin)/20))
    else:
        return 0
```

> [!PIEGE]
> `np.exp`, pas `exp` seul, si l'on n'a pas fait `from numpy import *` ; et le `return 0` doit être dans le `else`.

### Q28
> [!INDICATION]
> Écrire ẋ_n = f(x_{n−1}−x_n), puis appliquer Euler explicite : x_n^{m+1} = x_n^m + (t_{m+1}−t_m) × (dérivée évaluée en m).

#### Solution

$$\boxed{x_n^{m+1}=x_n^{m}+\left(t_{m+1}-t_m\right)f\!\left(x_{n-1}^{m}-x_n^{m}\right)}$$

### Q29
> [!INDICATION]
> T récupère la seconde sous-liste de resultat, celle des instants.

#### Solution

```python
T = resultat[1]    # instruction 7.1
```

### Q30
> [!INDICATION]
> Double boucle : m de 1 à M−1 (la colonne 0 est initialisée), n de 1 à N−1 (la ligne 0 est le véhicule de tête) ; appliquer la récurrence de Q28 avec les éléments de L et de T.

#### Solution
7.2 = `1, M`, 7.3 = `1, N`, 7.4 :

```python
for m in range(1, M):
    for n in range(1, N):
        L[n, m] = L[n, m-1] + (T[m]-T[m-1])*f(L[n-1, m-1] - L[n, m-1])
```

> [!METHODE]
> Dans une matrice de positions, l'indice de ligne est le numéro du véhicule et l'indice de colonne l'instant : la récurrence « descend » en n (on connaît la ligne n−1) et avance en m.

### Q31
> [!INDICATION]
> Sur la figure 7, suivre une ligne de niveau du ralentissement : vers quels x se propage-t-elle quand t augmente ?

> [!INDICATION]
> La vitesse de propagation se calcule en Q35–Q37 : c = d·f'(d).

#### Solution
Le front de ralentissement se propage vers les $x$ **décroissants** : la perturbation remonte la file depuis le véhicule de tête vers l'arrière, en sens contraire du déplacement. Sa vitesse vaut (théorie) :

$$\boxed{c=d\,f'(d)\approx 14{,}5\ \mathrm{m\,s^{-1}}\ \text{vers les } x \text{ décroissants}}$$

(figure 7 en image non OCRisée : la valeur est celle, déductible, de la théorie ; l'ordre de grandeur lu sur le graphique est d'une dizaine de m/s vers l'amont).

### Q32
> [!INDICATION]
> ẏ_n = ẋ_n − V ; remplacer ẋ_n par f(X_n) (relation (6)) et V par f(d) (état uniforme).

#### Solution

$$\boxed{\dot y_n(t)=f(X_n(t))-f(d)}$$

### Q33
> [!INDICATION]
> DL de f(X_n) autour de d à l'ordre 1 (formule (7) de l'énoncé) ; reporter dans Q32.

#### Solution
$f(X_n)\approx f(d)+(X_n-d)f'(d)$, donc :

$$\boxed{\dot y_n=f'(d)\,(X_n-d)}\quad(8)$$

### Q34
> [!INDICATION]
> Ẋ_n = ẋ_{n−1} − ẋ_n = f(X_{n−1}) − f(X_n) ; appliquer (8) aux véhicules n−1 et n et simplifier.

#### Solution

$$\dot X_n=f'(d)(X_{n-1}-d)-f'(d)(X_n-d)$$

$$\boxed{\dot X_n=f'(d)\,(X_{n-1}-X_n)}$$

### Q35
> [!INDICATION]
> En milieu continu, X_{n−1}(t) = X(x+d, t) avec x = x_n ; faire un DL à l'ordre 1 en espace.

> [!INDICATION]
> Combiner avec Q34 pour obtenir (9) et exprimer c.

#### Solution
$X(x+d,t)\approx X(x,t)+d\frac{\partial X}{\partial x}$, donc avec Q34 :

$$\frac{\partial X}{\partial t}=f'(d)\,d\,\frac{\partial X}{\partial x}$$

$$\boxed{\frac{\partial X}{\partial t}-c\,\frac{\partial X}{\partial x}=0}\quad(9),\qquad \boxed{c=d\,f'(d)}$$

### Q36
> [!INDICATION]
> Tester les changements de variable t → −t puis x → −x dans (9) : l'équation est-elle invariante ?

#### Solution
Sous $t\to -t$ ou $x\to -x$, (9) devient $\frac{\partial X}{\partial t}+c\frac{\partial X}{\partial x}=0$, différente de (9) : l'équation est **irréversible dans le temps et selon $x$**. Elle sélectionne un unique sens de propagation.

### Q37
> [!INDICATION]
> Injecter X(x,t) = g(x+ct) dans (9) ; en déduire la nature de la solution et le sens de propagation.

> [!INDICATION]
> Calculer f'(d) explicitement, puis c = d·f'(d) ; comparer à la figure 7.

#### Solution
$\frac{\partial X}{\partial t}=c\,g'$ et $\frac{\partial X}{\partial x}=g'$, donc $\frac{\partial X}{\partial t}-c\frac{\partial X}{\partial x}=0$ : ce sont des solutions. C'est une **onde progressive** vers les $x$ décroissants (car $x+ct=\text{cste}\Rightarrow x=\text{cste}-ct$), à la vitesse $c$.

$f'(d)=\frac{V_{max}}{20}e^{-(d-7)/20}=\frac{30}{20}\times\frac13=0{,}5\ \mathrm{s^{-1}}$ :

$$\boxed{c=d\,f'(d)\approx 29\times0{,}5\approx 14{,}5\ \mathrm{m\,s^{-1}}}$$

$c$ est la **vitesse de remontée du ralentissement dans la file** ; conforme à la figure 7 (propagation vers l'arrière de la file).

> [!METHODE]
> Équation de transport ∂_t u − c ∂_x u = 0 : solutions g(x+ct), onde progressive vers les x décroissants à la vitesse c.

## Partie III — Étude de la batterie d'une voiture électrique

Cette partie mêle chimie (redox Q38–Q45, cristallographie Q46–Q50) et physique (montage à ALI Q51–Q54, intégration numérique Q55–Q59).

**Rappels de cours.** *Classification* : Li (Z=3) est un alcalin (colonne 1, période 2). *Redox* : degré d'oxydation, demi-équations, capacité $Q=nF$ avec $F=96\,500$ C·mol⁻¹. *Réseau cfc* : 4 anions par maille (8 sommets × 1/8 + 6 faces × 1/2), 8 sites tétraédriques et 4 sites octaédriques par maille ; site octaédrique central : $r_++r_-=a/2$ ; site tétraédrique : distance centre-sommet $=\frac{\sqrt3}{4}a$. *ALI idéal en régime linéaire* : courants d'entrée nuls et $V_+=V_-$ (court-circuit virtuel) ; suiveur : sortie rebouclée sur −. *Trapèzes* : $\int_a^b f\approx(b-a)\frac{f(a)+f(b)}{2}$.

### Q38
> [!INDICATION]
> Configuration électronique de Z = 3 → période (couche n=2) et colonne (un électron sur la couche externe).

#### Solution
$1s^2 2s^1$ : **2ᵉ ligne (période 2), 1ʳᵉ colonne (groupe 1, alcalins)**.

### Q39
> [!INDICATION]
> Quelle configuration adopte Li+ ? La comparer à celle d'un gaz noble.

#### Solution
Li+ a la configuration $1s^2$ de l'hélium : règle du **duet** saturée, d'où sa stabilité.

### Q40
> [!INDICATION]
> Réduction de Li+ en Li (un électron) ; puis insertion de l'atome Li dans C6.

#### Solution

$$\mathrm{Li^+ + e^- \to Li}$$

$$\mathrm{Li + C_6 \to LiC_6}$$

### Q41
> [!INDICATION]
> Combiner les deux demi-étapes de Q40 en une seule demi-équation.

#### Solution

$$\boxed{\mathrm{Li^+ + e^- + C_6 \to LiC_6}}$$

### Q42
> [!INDICATION]
> d.o. de Li (+I) et de O (−II) connus ; écrire la neutralité de LiNiO2 puis de NiO2 pour trouver d.o.(Ni). Demi-équation de désinsertion de Li+.

#### Solution
LiNiO2 : $1+x-4=0$ :

$$\boxed{\mathrm{d.o.(Ni)=+III\ dans\ LiNiO_2}}$$

NiO2 : $x-4=0$ :

$$\boxed{\mathrm{d.o.(Ni)=+IV\ dans\ NiO_2}}$$

$$\mathrm{LiNiO_2 \to NiO_2 + Li^+ + e^-}$$

### Q43
> [!INDICATION]
> En décharge, l'anode (graphite) s'oxyde (inverse de Q41) et la cathode se réduit (inverse de Q42) ; écrire le bilan.

#### Solution
Anode : $\mathrm{LiC_6\to C_6+Li^++e^-}$ ; cathode : $\mathrm{NiO_2+Li^++e^-\to LiNiO_2}$ ; bilan :

$$\boxed{\mathrm{LiC_6 + NiO_2 \to C_6 + LiNiO_2}}$$

### Q44
> [!INDICATION]
> Une mole de LiNiO2 échange une mole d'électrons (Q42) : charge par mole = F, puis par gramme (diviser par M), puis convertir en A·h (diviser par 3600).

#### Solution

$$q=\frac{F}{M}=\frac{96\,500}{98}\approx 985\ \mathrm{C\,g^{-1}}$$

$$\boxed{Q=\frac{F}{3600\,M}\approx 0{,}27\ \mathrm{A\,h\,g^{-1}}\ (\approx 273\ \mathrm{mA\,h\,g^{-1}})}$$

### Q45
> [!INDICATION]
> Cellules en parallèle : même tension. Modules en série : les tensions s'ajoutent.

#### Solution

$$\boxed{U_{bat}=196\times 3{,}7=725{,}2\ \mathrm{V}\approx 725\ \mathrm{V}}$$

### Q46
> [!INDICATION]
> Dans une maille cfc, où sont les anions ? Compter les sites tétraédriques (8) et octaédriques (4) et donner leurs positions.

#### Solution
O²⁻ aux **8 sommets et centres des 6 faces**. Sites tétraédriques (8/maille) : centres des 8 petits cubes, type $(\frac14,\frac14,\frac14)a$. Sites octaédriques (4/maille) : centre de la maille $(\frac12,\frac12,\frac12)$ et milieux des 12 arêtes.

### Q47
> [!INDICATION]
> Compter les anions avec les contributions 1/8 (sommet) et 1/2 (face).

#### Solution

$$Z(\mathrm{O^{2-}})=8\times\frac18+6\times\frac12=4$$

$$\boxed{4\ \text{ions } \mathrm{O^{2-}} \text{ par maille}}$$

### Q48
> [!INDICATION]
> Neutralité avec 4 O²⁻ par maille et la formule LiNiO2 (Ni et Li en proportion égale) : combien de Ni et de Li+ par maille ? Taux d'occupation = nombre d'ions placés / nombre de sites disponibles.

#### Solution
Il faut $2\ \mathrm{Ni}$ et $2\ \mathrm{Li^+}$ par maille. Occupation des sites octaédriques : $\frac{2}{4}=\boxed{50\ \%}$. Occupation des sites tétraédriques : $\frac{2}{8}=\boxed{25\ \%}$.

### Q49
> [!INDICATION]
> En site octaédrique central, le cation touche les anions des faces suivant la demi-arête : r(Ni) + r(O²⁻) = a/2.

#### Solution

$$a=2\,(64+140)\ \mathrm{pm}$$

$$\boxed{a=408\ \mathrm{pm}=4{,}08\times10^{-10}\ \mathrm{m}}$$

### Q50
> [!INDICATION]
> En site tétraédrique, la distance centre du site–sommet vaut (√3/4)a ; le rayon maximal admissible vérifie r_max + r(O²⁻) = (√3/4)a. Comparer à r(Li+) = 60 pm.

#### Solution

$$r_{max}=\frac{\sqrt3}{4}\times 408-140\approx 36{,}7\ \mathrm{pm}$$

$$\boxed{r_{max}\approx 37\ \mathrm{pm}\ (< 60\ \mathrm{pm})}$$

(limite cfc compact : $r_{max}=(\frac{\sqrt6}{2}-1)r_\mathrm{O}\approx 31$ pm, même conclusion). Donc :

$$\boxed{\text{oui, le cristal est déformé par } \mathrm{Li^+}}$$

### Q51
> [!INDICATION]
> ALI idéal : aucun courant dans l'entrée −. Les deux résistances R entre V1 et VC forment donc un diviseur de tension dont le point milieu est A.

#### Solution

$$\boxed{V_A=\frac{V_1+V_C}{2}}$$

### Q52
> [!INDICATION]
> ALI2 est en suiveur : entrée + au potentiel U de la cellule, sortie rebouclée sur l'entrée − (point D). Appliquer le court-circuit virtuel V+ = V−.

#### Solution

$$V_D=V_-=V_+=U$$

$$\boxed{V_D=U}$$

### Q53
> [!INDICATION]
> Même diviseur de tension qu'en Q51, au nœud B, entre V2 et VD = U.

#### Solution

$$\boxed{V_B=\frac{V_2+U}{2}}$$

### Q54
> [!INDICATION]
> Loi d'Ohm dans R1 parcourue par I entre C et la cellule (tension U) : VC = U + R1I. Écrire le court-circuit virtuel de ALI1 (VA = VB) avec Q51 et Q53, et conclure.

> [!INDICATION]
> À quelle condition I est-elle constante ?

#### Solution

$$V_C=U+R_1 I$$

$$\frac{V_1+V_C}{2}=\frac{V_2+U}{2}\ \Rightarrow\ V_1+U+R_1I=V_2+U$$

$$\boxed{I=\frac{V_2-V_1}{R_1}}$$

$I$ est constante si **$V_2-V_1$ est constante** ($R_1$ fixée) — réalisé en phase 1 où $V_1$ et $V_2$ sont fixes.

> [!METHODE]
> Montage à ALI : entrée + sans courant → diviseurs de tension ; court-circuit virtuel V+ = V− pour relier les potentiels ; loi d'Ohm dans la résistance de charge.

### Q55
> [!INDICATION]
> L'intensité est le débit de charge : I = dQ/dt. Primitive avec Q(0) = 0.

#### Solution

$$I=\frac{dQ}{dt}$$

$$\boxed{Q(t)=\int_0^t I(t')\,dt'}$$

### Q56
> [!INDICATION]
> Relation de Chasles sur l'intégrale entre t_k et t_{k+1}.

#### Solution

$$\boxed{Q_{k+1}=Q_k+\int_{t_k}^{t_{k+1}} I(t)\,dt}$$

### Q57
> [!INDICATION]
> Appliquer la formule des trapèzes (donnée dans l'énoncé) à I sur [t_k, t_{k+1}] : (b−a)(f(a)+f(b))/2.

#### Solution

$$\int_{t_k}^{t_{k+1}}I(t)\,dt\approx \frac{t_{k+1}-t_k}{2}\,(I_k+I_{k+1})$$

$$\boxed{Q_{k+1}\approx Q_k+\frac{t_{k+1}-t_k}{2}\,(I_k+I_{k+1})}$$

### Q58
> [!INDICATION]
> Initialiser charge = [0] ; boucler sur k en appliquant la récurrence de Q57 ; afficher la dernière valeur (charge[-1]).

> [!PIEGE]
> `temps` est en heures et `intensite` en ampères : le produit donne directement des A·h.

#### Solution

```python
charge = [0]
for k in range(len(intensite)-1):
    charge.append(charge[k] + (temps[k+1]-temps[k])*(intensite[k]+intensite[k+1])/2)
Qmax = charge[-1]
print('Qmax =', Qmax, 'A.h')
```

### Q59
> [!INDICATION]
> Reprendre la capacité massique de Q44 (en A·h·g⁻¹) : m = Qmax / (capacité massique). Convertir Qmax en coulombs (× 3600) ou utiliser directement Q44 en A·h·g⁻¹.

#### Solution

$$m=\frac{Q_{max}\times 3600\times M}{F}=\frac{3{,}9\times 3600\times 98}{96\,500}$$

$$\boxed{m\approx 14{,}3\ \mathrm{g}\approx 14\ \mathrm{g}\ \text{de } \mathrm{LiNiO_2}}$$

## Bilan

**Méthodes à retenir** :

- *Acoustique linéaire 1D* : bilan de masse sur une tranche + Euler linéarisé + lois de comportement ($a_1=A_0Dp_1$, $\rho_1=\rho_0\chi_sp_1$) → d'Alembert, $c=1/\sqrt{\rho_0(\chi_s+D)}\approx 256\ \mathrm{m\,s^{-1}}$ (Q1–Q11). L'astuce est d'éliminer les dérivées croisées de $v$ en dérivant chaque équation par rapport à l'autre variable.
- *Python données* : indexation 0, `np.sum(mesures[i])`, double boucle avec test et mémorisation des indices, `plt.bar` + `grid`/`xlabel`/`ylabel`/`title` (Q13–Q17).
- *Trafic* : état uniforme $V=f(d)$ ($d=7+20\ln3\approx 29$ m à 20 m/s) ; Euler explicite sur une matrice de positions ; linéarisation (DL ordre 1) → équation de transport $\partial_t X-c\partial_x X=0$, onde progressive de ralentissement vers les x décroissants, $c=d\,f'(d)\approx 14{,}5\ \mathrm{m\,s^{-1}}$, irréversible en t et en x (Q18–Q37).
- *Batterie Li-ion* : redox $\mathrm{LiC_6+NiO_2\to C_6+LiNiO_2}$, capacité $0{,}27\ \mathrm{A\,h\,g^{-1}}$, $U_{bat}\approx 725$ V ; cfc : 4 O²⁻/maille, 2 Ni (50 % octaédrique) et 2 Li+ (25 % tétraédrique), $a=408$ pm, $r_{max}$ tétraédrique ≈ 37 pm < 60 pm (Li+ déforme le cristal) ; charge CC-CV : $I=(V_2-V_1)/R_1$ ; trapèzes $Q_{k+1}\approx Q_k+\frac{\Delta t_k}{2}(I_k+I_{k+1})$, $Q_{max}=3{,}9$ A·h → $m\approx 14$ g (Q38–Q59).

**Pré-requis à revoir** : équations de bilan sur une tranche de fluide et linéarisation ; dérivée particulaire et équation d'Alembert ; DL à l'ordre 1 et méthode d'Euler explicite ; équations différentielles et rédox (d.o., F) ; cristallographie des réseaux cfc et rayons de sites ; ALI idéal (court-circuit virtuel, suiveur, diviseur de tension) ; méthode des trapèzes.

**Questions classiques transposables à d'autres sujets** : Q3–Q4 (bilan linéarisé), Q10 (célérité d'une onde 1D), Q14–Q16 (indexation et recherche de max en Python), Q21 (résolution avec logarithme), Q28/Q30 (Euler explicite matriciel), Q35–Q37 (équation de transport et onde progressive), Q44 (capacité massique, F), Q49–Q50 (géométrie des sites cfc), Q54 (ALI et source de courant constant), Q57–Q58 (trapèzes en Python).

**Limites** : les figures du sujet sont des images non OCRisées (notamment figures 7, 11, 12) ; les questions concernées ont été traitées par la méthode et les réponses déductibles du texte ou de la théorie — détail dans la revue.
