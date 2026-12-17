# CCINP PC — Modélisation de systèmes physiques ou chimiques 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/10b4edb077f5c290e26afde7c6a064a8ac45b081#diff-ddeff5a60c2a96578a85579afefb68c6b1a411da622e7797f5540d817dd3131f) |

## Présentation du sujet

Épreuve spécifique filière PC du concours CCINP, session 2024 (épreuve mutualisée avec E3A-Polytech, code PC7MO, **durée 4 h**, **calculatrices autorisées**). Le sujet, « En voiture ! », est composé de **trois parties indépendantes**, de **59 questions** et d'une annexe rappelant les commandes utiles de `numpy` et `matplotlib.pyplot` (création de matrice nulle, indexation à partir de zéro, `np.sum`, `plt.bar` et titres d'axes).

**Découpage et notions mobilisées** :

- **Partie I — Principe des capteurs pneumatiques (Q1–Q17)** : acoustique linéaire en géométrie 1D (conservation de la masse sur une tranche de fluide, équation d'Euler linéarisée, lois de comportement isentropique du gaz et du tube, équation de d'Alembert et célérité) ; puis **Python appliqué au traitement de données** (indexation d'un tableau à deux indices, somme d'une ligne, recherche de maximum avec mémorisation des indices, diagramme à bâtons).
- **Partie II — Modélisation microscopique d'un embouteillage (Q18–Q37)** : modèle de poursuite $\dot x_n=f(X_n)$ ; état uniforme et distance de sécurité ; **résolution numérique par la méthode d'Euler explicite** (remplissage d'une matrice) ; puis linéarisation (développement limité à l'ordre 1) et **équation de transport**, onde progressive de ralentissement.
- **Partie III — Batterie Li-ion (Q38–Q59)** : oxydo-réduction (degrés d'oxydation, demi-équations, capacité électrique $Q=nF$), **cristallographie** (réseau cfc, sites tétraédriques et octaédriques, rayons ioniques), **électronique** (ALI idéaux en régime linéaire, suiveur, diviseur de tension, charge à courant constant) et **intégration numérique** (méthode des trapèzes).

**Difficulté et gestion du temps** : 4 h pour 59 questions, soit environ 4 minutes par question en moyenne. Les parties sont indépendantes : en cas de blocage, passer à la suite. **Questions abordables à ne pas manquer** : Q1–Q4 (bilans directement guidés par l'énoncé), Q10–Q11 (célérité, formule directe), Q13–Q17 (Python, commandes de l'annexe), Q18–Q22 (étude de fonction et logarithme), Q23–Q30 (compléter un script ligne à ligne), Q38–Q45 (classification, rédox et capacité électrique), Q46–Q50 (cristallographie), Q51–Q57 (montage à ALI et trapèzes), Q58–Q59 (programme court et application numérique).

## Partie I — Principe des capteurs pneumatiques

Cette partie enchaîne l'établissement de l'équation de propagation dans le tube souple (Q1–Q11) et un traitement de données Python (Q12–Q17).

On note $\rho$ la masse volumique $\mu$ de l'énoncé, avec $\rho_0=\mu_0$ et $\rho_1=\mu_1$.

**Rappels de cours.** *Approximation acoustique* : chaque grandeur s'écrit valeur d'équilibre + petite perturbation d'ordre 1 ; on ne garde que les termes d'ordre 1 dans les équations. *Bilan de masse sur une tranche* $[x,x+dx]$ : variation de masse = masse entrante − masse sortante. *Équation d'Euler* (fluide parfait, sans pesanteur) : $\rho\frac{Dv}{Dt}=-\frac{\partial P}{\partial x}$, avec $\frac{Dv}{Dt}=\frac{\partial v}{\partial t}+v\frac{\partial v}{\partial x}$ (terme local + terme convectif). *Équation de d'Alembert 1D* : $\frac{\partial^2 u}{\partial t^2}=c^2\frac{\partial^2 u}{\partial x^2}$. *Python* : les tableaux sont indicés à partir de 0 ; `np.sum(ligne)` somme une ligne ; `plt.bar(x, hauteurs)` trace un diagramme à bâtons.

### Q1
> [!INDICATION]
> Quel volume occupe la tranche à chacun des deux instants ? Tenir compte de la variation de sa section.

#### Solution
La tranche d'air entre $x$ et $x+dx$ a pour masse à l'instant $t$ :

$$dm(t)=\rho(x,t)\,A(x,t)\,dx$$

et à l'instant $t+dt$ :

$$dm(t+dt)=\rho(x,t+dt)\,A(x,t+dt)\,dx$$

### Q2
> [!INDICATION]
> Quelle distance parcourt l'air en $dt$ au niveau de chaque face ? En déduire le volume qui la traverse.

#### Solution
On compte les flux algébriquement dans le sens des $x$ croissants. Le volume qui traverse la face en $x$ pendant $dt$ vaut $A(x,t)v(x,t)\,dt$. La masse entrante vaut donc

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

$$\bigl[(\rho A)(x,t+dt)-(\rho A)(x,t)\bigr]\,dx
=\bigl[(\rho A v)(x,t)-(\rho A v)(x+dx,t)\bigr]\,dt$$

En divisant par $dx\,dt$ puis en passant à la limite $dx,dt\to 0$, on obtient

$$\boxed{\frac{\partial(\rho A)}{\partial t}+\frac{\partial(\rho A v)}{\partial x}=0}$$

> [!METHODE]
> Toute équation de conservation sur une tranche 1D s'obtient ainsi : bilan entre t et t+dt, division par dx·dt, passage à la limite.

### Q4
> [!INDICATION]
> Développer $\rho A$ et $\rho Av$ en écartant les produits de perturbations tels que $\rho_1a_1$, qui sont d'ordre 2 ou plus.

> [!INDICATION]
> Dans l'équation de conservation, quels termes disparaissent parce que $\rho_0$ et $A_0$ sont constants ?

#### Solution
$\rho A\approx \rho_0A_0+\rho_0 a_1+A_0\rho_1$ et $\rho A v\approx \rho_0A_0 v$, d'où :

$$\boxed{\rho_0\frac{\partial a_1}{\partial t}+A_0\frac{\partial \rho_1}{\partial t}+\rho_0A_0\frac{\partial v}{\partial x}=0}\quad(1)$$

En divisant (1) par $\rho_0 A_0$, on obtient la forme utile en Q9

$$\frac{1}{A_0}\frac{\partial a_1}{\partial t}+\frac{1}{\rho_0}\frac{\partial \rho_1}{\partial t}+\frac{\partial v}{\partial x}=0$$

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
> Remplacer $\rho$ par $\rho_0+\rho_1$ et $P$ par $P_0+p_1$ dans l'équation d'Euler. Quels termes sont au moins d'ordre 2 ?

#### Solution
Les produits $v\,\partial_x v$ et $\rho_1\,\partial_t v$ sont d'ordre 2. Comme $P_0$ est uniforme, il reste

$$\boxed{\rho_0\frac{\partial v}{\partial t}=-\frac{\partial p_1}{\partial x}}\quad(2)$$

### Q7
> [!INDICATION]
> Calculer la pente de la courbe $A(P)$ à l'équilibre, à entropie constante.

#### Solution
À l'équilibre, la définition de $D$ donne $\left(\frac{\partial A}{\partial P}\right)_{S,0}=A_0D$. En développant $A(P_0+p_1)$ au premier ordre autour de $P_0$ et en retranchant $A_0$, on obtient

$$\boxed{a_1=A_0D\,p_1}\quad(3)$$

### Q8
> [!INDICATION]
> Appliquer le même développement à $\rho(P)$ en utilisant la définition de $\chi_s$.

#### Solution
De même, $\left(\frac{\partial\rho}{\partial P}\right)_{S,0}=\rho_0\chi_s$. Le développement de $\rho(P_0+p_1)$ au premier ordre donne

$$\boxed{\rho_1=\rho_0\chi_s\,p_1}\quad(4)$$

### Q9
> [!INDICATION]
> Porter (3) et (4) dans la forme normalisée de (1) pour éliminer $a_1$ et $\rho_1$.

#### Solution
$\frac{1}{A_0}\frac{\partial a_1}{\partial t}=D\frac{\partial p_1}{\partial t}$ et $\frac{1}{\rho_0}\frac{\partial\rho_1}{\partial t}=\chi_s\frac{\partial p_1}{\partial t}$, d'où :

$$\boxed{(\chi_s+D)\frac{\partial p_1}{\partial t}+\frac{\partial v}{\partial x}=0}\quad(5)$$

### Q10
> [!INDICATION]
> Dériver (5) par rapport à t et (2) par rapport à x, puis éliminer la dérivée croisée de v.

> [!INDICATION]
> Identifier c² et vérifier l'unité de c (Pa⁻¹ = m·s²·kg⁻¹).

#### Solution
On dérive (5) par rapport à $t$ et (2) par rapport à $x$. Pour des champs suffisamment réguliers, les dérivées croisées de $v$ coïncident.

$$(\chi_s+D)\frac{\partial^2 p_1}{\partial t^2}+\frac{\partial^2 v}{\partial x\,\partial t}=0$$

$$\rho_0\frac{\partial^2 v}{\partial x\,\partial t}=-\frac{\partial^2 p_1}{\partial x^2}$$

En éliminant $\frac{\partial^2 v}{\partial x\partial t}$ :

$$\frac{\partial^2 p_1}{\partial t^2}=c^2\frac{\partial^2 p_1}{\partial x^2}$$

$$\boxed{c=\frac{1}{\sqrt{\rho_0(\chi_s+D)}}}$$

Unités : $[\rho_0\chi_s]=\mathrm{s^2\,m^{-2}}$ donc $[c]=\mathrm{m\,s^{-1}}$. C'est l'équation de d'Alembert.

> [!METHODE]
> Pour obtenir une équation en $p_1$ seul, faire apparaître la même dérivée croisée de $v$ dans les deux équations, puis l'éliminer.

### Q11
> [!INDICATION]
> Exprimer $D$ et $\chi_s$ en $\mathrm{Pa^{-1}}$ et comparer au cas d'un tube rigide, pour lequel $D=0$.

#### Solution

$$c=\frac{1}{\sqrt{1{,}3\times(5{,}1+6{,}6)\times10^{-6}}}=\frac{1}{\sqrt{1{,}521\times10^{-5}}}$$

$$\boxed{c\approx 256\ \mathrm{m\,s^{-1}}\approx 2{,}6\times10^{2}\ \mathrm{m\,s^{-1}}}$$

C'est moins que dans l'air libre ($\approx 341\ \mathrm{m\,s^{-1}}$) : la distensibilité $D$ du tube « assouplit » le milieu et ralentit l'onde.

### Q12
> [!INDICATION]
> Pourquoi un tube usé fausse-t-il la mesure ? Penser étanchéité (fuites) et élasticité (la distensibilité D évolue).

#### Solution
Les écrasements répétés peuvent modifier la distensibilité $D$ du caoutchouc et provoquer des fuites. La surpression risque alors de devenir trop faible pour que le compteur détecte chaque passage. Le remplacement préventif limite ce risque. Le délai de 15 jours est une recommandation pratique que le modèle ne permet pas de calculer.

### Q13
> [!INDICATION]
> Une ligne du tableau = 24 valeurs = 24 heures = un jour.

#### Solution
Chaque ligne correspond à 24 heures. Le tableau comporte 10 lignes :

$$\boxed{\text{enregistrement de } 10 \text{ jours}}$$

### Q14
> [!INDICATION]
> Identifier le numéro du premier jour et l'heure de début du premier créneau. Lequel des deux nécessite un décalage d'indice ?

#### Solution

Dans l'algorithme 1, `file.readlines()` renvoie des chaînes de caractères. On suppose les lignes déjà converties en un tableau numérique `mesures`, comme le précise le texte du sujet. Le cinquième jour a pour indice 4 et la colonne 0 correspond à 0 h–1 h. Le créneau 13 h–14 h a donc pour indice 13.

```python
print(mesures[4][13])
```

> [!PIEGE]
> L'erreur classique est mesures[5][13] ou mesures[4][14] : oublier le décalage d'indice 0, ou confondre le numéro de l'heure avec l'indice de la colonne.

### Q15
> [!INDICATION]
> Le programme affiche directement `i` comme numéro du jour. Comment en déduire l'indice de la ligne à sommer ?

#### Solution
L'instruction 2.1 est `range(1, 11)` puisque le programme affiche `i` comme numéro du jour. L'instruction 2.2 est `np.sum(mesures[i-1])`.

```python
for i in range(1, 11):
    print('nombre de véhicules détectés le', i, 'ème jour :', np.sum(mesures[i-1]))
```

### Q16
> [!INDICATION]
> Parcourir tous les couples jour–heure et mémoriser les indices du maximum. Penser au cas où tous les comptages seraient nuls.

#### Solution
Instructions 3 : 3.1 = `range(10)`, 3.2 = `range(24)`, 3.3 = `mesures[i][j] >= max`, 3.4 = `mesures[i][j]`, 3.5 = `i+1, j`, 3.6 = `jour`, 3.7 = `heure`, 3.8 = `heure+1` :

```python
max = 0
for i in range(10):
    for j in range(24):
        if mesures[i][j] >= max:
            max = mesures[i][j]
            jour, heure = i+1, j
print('le pic vaut', max, 'véhicules/heure')
print('pic atteint le', jour, 'ème jour entre', heure, 'et', heure+1, 'heures')
```

Le test `>=` retient le dernier maximum et définit `jour` et `heure` même si tous les comptages sont nuls.

### Q17
> [!INDICATION]
> Repérer le type de graphique dans l'annexe B et le jour représenté dans le titre de la figure 4.

> [!INDICATION]
> Les abscisses de 1 à 24 correspondent aux heures de fin des créneaux. Relever les deux libellés d'axes.

#### Solution
Les six instructions 4.1 à 4.6 se lisent dans l'ordre dans les appels à `plt` ci-dessous. Les hauteurs sont les 24 valeurs du premier jour.

```python
heure = [k for k in range(1, 25)]
plt.bar(heure, mesures[0])
plt.grid()
plt.xlabel('Heure')
plt.ylabel('Nombre de véhicules')
plt.title('Nombre de véhicules détectés le premier jour')
```

Pour afficher chaque graduation de 1 à 24 comme sur la figure 4, on peut ajouter `plt.xticks(heure)`.

## Partie II — Modélisation microscopique d'un embouteillage routier

Cette partie propose un modèle de poursuite individuel (Q18–Q22), sa simulation par Euler explicite (Q23–Q31), puis l'équation continue de propagation du ralentissement (Q32–Q37).

**Rappels de cours.** *Modèle de poursuite* : $\dot x_n=f(x_{n-1}-x_n)$ avec $f$ croissante, nulle sous un seuil $X_{min}$, majorée par $V_{max}$. *Euler explicite* : $y_{m+1}=y_m+(t_{m+1}-t_m)\,f(t_m,y_m)$. *Développement limité à l'ordre 1* : $f(x)\approx f(a)+(x-a)f'(a)$.

*Équation de transport* : pour déterminer le sens de propagation, suivre un point du profil où l'argument de la fonction reste constant.

### Q18
> [!INDICATION]
> Étudier séparément les deux branches de $f$. Comparer leurs pentes au seuil et chercher la limite de $f$ lorsque $X$ tend vers l'infini.

> [!INDICATION]
> Vérifier une à une les trois propriétés exigées du modèle (croissante, entre 0 et Vmax, nulle sous Xmin).

#### Solution
La courbe est confondue avec l'axe des abscisses jusqu'à $X=7$ m. Pour $X>7$ m, la dérivée $f'(X)=1{,}5\,e^{-(X-7)/20}$ est positive et décroissante. La courbe est donc croissante et concave sur cette branche.

À 7 m, la pente à gauche est nulle et la pente à droite vaut $1{,}5\ \mathrm{s^{-1}}$. Il y a un **point anguleux**. La droite $f=30\ \mathrm{m\,s^{-1}}$ est asymptote horizontale.

```text
      f(X) (m/s)
      ^
 30   | - - - - - - - - - - - - - - - - - - - - - - - - - - -
      |                                       ****************
      |                                *******
      |                           *****
      |                       ****
 20   |                    ***
      |                 ***
      |               **
      |             **
      |            *
 10   |          **
      |         *
      |       **
      |      *
      |     *
  0   +====*--------------+--------------+--------------+-----> X (m)
      0    7             27             47             67
```

Pour placer la courbe, on peut utiliser $f(27)\approx 19{,}0\ \mathrm{m\,s^{-1}}$ et $f(47)\approx 25{,}9\ \mathrm{m\,s^{-1}}$.

La fonction est conforme au modèle. Elle est **croissante au sens large**, **comprise entre 0 et $V_{max}$** et **nulle pour $X\le X_{min}$**.

### Q19
> [!INDICATION]
> Dériver $X_n=x_{n-1}-x_n$ en utilisant l'hypothèse de trafic stationnaire.

> [!INDICATION]
> V = f(X) avec f croissante : comment varie X quand V augmente ? Que vaut f à l'infini ?

#### Solution
$\frac{dX_n}{dt}=\dot x_{n-1}-\dot x_n=V-V=0$ : $X$ est constante.

Comme $f$ est croissante, $X$ **augmente avec $V$**. Enfin $f(X)<V_{max}$ pour tout $X$ fini :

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
La règle donne $2\times 20=40$ m $>d\approx 29$ m : le modèle conduit à une distance intervéhiculaire **plus faible** que la recommandation du code de la route. À 40 m, le modèle imposerait $f(40)\approx 24\ \mathrm{m\,s^{-1}}>20\ \mathrm{m\,s^{-1}}$ : la règle des deux secondes est plus prudente.

### Q23
> [!INDICATION]
> resultat contient deux sous-listes : positions du véhicule de tête, puis instants. M est le nombre de positions.

#### Solution

Dans l'algorithme 2, `file.readlines()` renvoie des chaînes. On suppose, comme le prévoit l'énoncé, que `resultat` a déjà été converti en deux listes numériques, positions puis instants. La longueur de la première liste donne `M`.

```python
N, M = 10, len(resultat[0])    # 5.1 correspond à len(resultat[0])
```

### Q24
> [!INDICATION]
> Chercher dans l'annexe A la commande d'initialisation et repérer l'ordre des deux dimensions de la matrice.

#### Solution

```python
L = np.zeros((N, M))    # instruction 5.2
```

### Q25
> [!INDICATION]
> À t = 0, le véhicule n est à l'abscisse −n·d : remplir la colonne 0 de L par une boucle sur n.

#### Solution
5.3 = `range(N)`, 5.4 = `L[n, 0]`. Le membre de droite `= -d*n` figure déjà dans le programme.

```python
for n in range(N):
    L[n, 0] = -d*n
```

### Q26
> [!INDICATION]
> Dans l'annexe A, repérer la notation qui sélectionne toutes les colonnes d'une même ligne.

#### Solution

```python
L[0, :] = resultat[0]    # instruction 5.5
```

### Q27
> [!INDICATION]
> Traduire les deux branches de $f$ en Python. Vérifier que le cas $X=X_{min}$ est couvert.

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
> À quel instant la méthode d'Euler explicite évalue-t-elle la vitesse ? Utiliser la distance au véhicule précédent à cet instant.

#### Solution

Sur $[t_m,t_{m+1}]$, la méthode d'Euler explicite remplace la vitesse par sa valeur initiale $\dot x_n(t_m)=f(x_{n-1}^m-x_n^m)$ d'après (6). On obtient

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
> Quelles sont la ligne et la colonne déjà remplies ? Pour chaque nouvelle colonne, appliquer la récurrence de Q28 en utilisant le pas de temps correspondant.

#### Solution
7.2 = `1, M` et 7.3 = `(1, N)`. Les parenthèses de `range` sont déjà imprimées pour 7.2 seulement. L'instruction 7.4 remplit la colonne d'indice `m`.

```python
for m in range(1, M):
    for n in range(1, N):
        L[n, m] = L[n, m-1] + (T[m]-T[m-1])*f(L[n-1, m-1] - L[n, m-1])
```

> [!METHODE]
> Toutes les positions de la colonne `m` se calculent à partir de la colonne `m-1`. Il suffit donc que cette dernière soit entièrement connue avant de commencer l'itération.

### Q31
> [!INDICATION]
> Repérer à deux instants éloignés le couple de véhicules le plus resserré et relever la position de son milieu.

> [!INDICATION]
> Calculer la pente entre ces deux points dans le diagramme position–temps. Que représente son signe ?

#### Solution
Sur la figure 7, le milieu du couple le plus resserré passe d'environ 90 m à 6 s à environ 60 m à 17 s.  
Le ralentissement se propage donc vers les **$x$ décroissants** à la vitesse algébrique $(60-90)/(17-6)\approx -2{,}7\ \mathrm{m\,s^{-1}}$ par rapport à la route.

### Q32
> [!INDICATION]
> Dans la définition de $\dot y_n$, utiliser (6) pour la vitesse instantanée et la loi du trafic uniforme pour $V$.

#### Solution

On soustrait la vitesse uniforme $V=f(d)$ à la vitesse instantanée $\dot x_n=f(X_n)$, d'où

$$\boxed{\dot y_n(t)=f(X_n(t))-f(d)}$$

### Q33
> [!INDICATION]
> Développer $f(X_n)$ autour de $d$ à l'ordre 1 à l'aide de (7), puis remplacer dans la réponse à Q32.

#### Solution
$f(X_n)\approx f(d)+(X_n-d)f'(d)$, donc :

$$\boxed{\dot y_n=f'(d)\,(X_n-d)}\quad(8)$$

### Q34
> [!INDICATION]
> Dériver la définition de $X_n$ et utiliser (8) pour chacun des deux véhicules.

#### Solution

Pour $n\ge 2$, les deux véhicules suivent la loi (6). En soustrayant leurs vitesses, les termes $V$ se compensent. Il reste $\dot X_n=\dot y_{n-1}-\dot y_n$, soit au premier ordre

$$\dot X_n=f'(d)(X_{n-1}-d)-f'(d)(X_n-d)$$

$$\boxed{\dot X_n=f'(d)\,(X_{n-1}-X_n)}$$

### Q35
> [!INDICATION]
> Repérer le véhicule $n-1$ par rapport au véhicule $n$ dans la file de référence. Développer $X$ au premier ordre en espace.

> [!INDICATION]
> Combiner avec Q34 pour obtenir (9) et exprimer c.

#### Solution
L'abscisse de référence $x=-nd$ du véhicule $n$ reste fixe au cours du temps. Ainsi $X_n(t)=X(x,t)$ et $\dot X_n(t)=\partial_t X(x,t)$ à $x$ fixé. Le véhicule précédent a pour abscisse de référence $x+d$.

Si $X$ varie peu sur la distance $d$, le développement au premier ordre donne

$$X_{n-1}(t)=X(x+d,t)\approx X(x,t)+d\,\partial_x X(x,t).$$

Par Q34, on obtient

$$\frac{\partial X}{\partial t}=f'(d)\,d\,\frac{\partial X}{\partial x}$$

$$\boxed{\frac{\partial X}{\partial t}-c\,\frac{\partial X}{\partial x}=0}\quad(9)$$

$$\boxed{c=d\,f'(d)}$$

### Q36
> [!INDICATION]
> Tester les changements de variable t → −t puis x → −x dans (9) : l'équation est-elle invariante ?

#### Solution
À $c$ fixé, remplacer $t$ par $-t$ ou $x$ par $-x$ change le signe d'une seule des deux dérivées. On obtient dans chaque cas $\partial_t X+c\,\partial_x X=0$. La propagation n'est donc **invariante ni par renversement du temps seul ni par réflexion de l'espace seule**.

L'inversion simultanée de $x$ et $t$ conserve (9). Cette absence de symétrie séparée n'empêche pas de retrouver un profil antérieur par translation.

### Q37
> [!INDICATION]
> Injecter X(x,t) = g(x+ct) dans (9) ; en déduire la nature de la solution et le sens de propagation.

> [!INDICATION]
> Pour comparer à la figure 7, distinguer l'abscisse de référence d'une voiture et sa position sur la route.

#### Solution
$\frac{\partial X}{\partial t}=c\,g'$ et $\frac{\partial X}{\partial x}=g'$, donc $\frac{\partial X}{\partial t}-c\frac{\partial X}{\partial x}=0$ : ce sont des solutions. C'est une **onde progressive** vers les $x$ décroissants (car $x+ct=\text{cste}\Rightarrow x=\text{cste}-ct$), à la vitesse $c$.

$f'(d)=\frac{V_{max}}{20}e^{-(d-7)/20}=\frac{30}{20}\times\frac13=0{,}5\ \mathrm{s^{-1}}$ :

$$\boxed{c=d\,f'(d)\approx 29\times0{,}5\approx 14{,}5\ \mathrm{m\,s^{-1}}}$$

Le profil se déplace donc à $-14{,}5\ \mathrm{m\,s^{-1}}$ dans la **file de référence**, vers les véhicules de numéro croissant. La figure 7 montre bien cette remontée de la file.

Pour comparer les vitesses, il faut revenir à la **route**. Dans l'état uniforme, le véhicule repéré par $x=-nd$ se trouve en $x+Vt$. Au premier ordre, un point du profil pour lequel $x+ct$ reste constant a donc pour position sur la route $\text{cste}+(V-c)t$. Sa vitesse prévue est

$$V-c\approx +5{,}5\ \mathrm{m\,s^{-1}}.$$

Le modèle linéarisé ne reproduit donc pas le sens de propagation sur la route observé en Q31. Sur la figure 7, certains espacements tombent à environ 10 m, loin des 29 m de l'état uniforme. L'hypothèse de petite perturbation n'est plus vérifiée.

> [!METHODE]
> Avant de comparer une vitesse calculée à la pente d'une courbe expérimentale, vérifier dans quel référentiel chacune est définie.

## Partie III — Étude de la batterie d'une voiture électrique

Cette partie mêle chimie (redox Q38–Q45, cristallographie Q46–Q50) et physique (montage à ALI Q51–Q54, intégration numérique Q55–Q59).

**Rappels de cours.** *Classification* : partir de la configuration électronique de l'atome. *Rédox* : une quantité $n$ d'électrons échangés correspond à la charge $Q=nF$, avec $F=96\,500\ \mathrm{C\,mol^{-1}}$.

*Cristallographie* : l'énoncé modélise l'oxyde NMC 811 par $\mathrm{LiNiO_2}$. Pour le décompte des ions et des sites, tenir compte du partage entre mailles voisines.

*ALI idéal en régime linéaire* : courants d'entrée nuls et $V_+=V_-$ (court-circuit virtuel). *Trapèzes* : $\int_a^b f\approx(b-a)\frac{f(a)+f(b)}{2}$.

### Q38
> [!INDICATION]
> Écrire la configuration électronique de l'atome à partir de $Z$. Distinguer le numéro de la couche externe et le nombre d'électrons qu'elle porte.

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
**Remarque sur l'énoncé.** La page 11 parle de « décharge », mais la réduction de $\mathrm{Li^+}$ et son insertion dans le graphite décrivent la **charge**. On suit le sens demandé aux Q40 à Q42.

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

Le nickel s'oxyde en passant de $+\mathrm{III}$ à $+\mathrm{IV}$. Il cède un électron par ion lithium désinséré.

$$\mathrm{LiNiO_2 \to NiO_2 + Li^+ + e^-}$$

### Q43
> [!INDICATION]
> Additionner les demi-équations de Q41 et Q42. Quelles espèces se simplifient ? Dans quel sens le graphite lithié fournit-il des électrons au circuit extérieur ?

#### Solution
En additionnant Q41 et Q42, les ions $\mathrm{Li^+}$ et les électrons se simplifient. On obtient en **charge**

$$\boxed{\mathrm{LiNiO_2 + C_6 \to NiO_2 + LiC_6}}$$

En **décharge**, les deux demi-équations s'inversent et le nickel passe de $+\mathrm{IV}$ à $+\mathrm{III}$.

Anode : $\mathrm{LiC_6\to C_6+Li^++e^-}$ ; cathode : $\mathrm{NiO_2+Li^++e^-\to LiNiO_2}$ ; bilan :

$$\boxed{\mathrm{LiC_6 + NiO_2 \to C_6 + LiNiO_2}}$$

### Q44
> [!INDICATION]
> Déduire de Q42 la quantité d'électrons échangés par mole d'oxyde. Quelle masse correspond à cette quantité et combien de coulombs vaut un ampère-heure ?

#### Solution
D'après Q42, une mole de $\mathrm{LiNiO_2}$ échange une mole d'électrons. Elle fournit donc une charge $F$ pour une masse $M$, d'où

$$q=\frac{F}{M}=\frac{96\,500}{98}\ \mathrm{C\,g^{-1}}\approx 985\ \mathrm{C\,g^{-1}}$$

Comme $1\ \mathrm{A\,h}=3600\ \mathrm{C}$, la capacité massique vaut

$$\boxed{Q=\frac{F}{3600\,M}\approx 0{,}274\ \mathrm{A\,h\,g^{-1}}=274\ \mathrm{mA\,h\,g^{-1}}}$$

### Q45
> [!INDICATION]
> Cellules en parallèle : même tension. Modules en série : les tensions s'ajoutent.

#### Solution
Les 46 cellules en parallèle d'un module ont la même tension. On additionne donc seulement les tensions des 196 modules en série.

$$\boxed{U_{bat}=196\times 3{,}7=725{,}2\ \mathrm{V}\approx 725\ \mathrm{V}}$$

### Q46
> [!INDICATION]
> Dans une maille cfc, où sont placés les anions ? Subdiviser le cube en huit cubes identiques pour repérer les sites tétraédriques.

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
Les quatre anions $\mathrm{O^{2-}}$ de la maille représentent $4/2=2$ unités de formule $\mathrm{LiNiO_2}$. Il faut donc $2\ \mathrm{Ni}$ et $2\ \mathrm{Li^+}$ par maille.

Les huit sites tétraédriques sont intérieurs à la maille. Pour les sites octaédriques, le centre compte pour un et chaque milieu d'arête est partagé entre quatre mailles, soit $1+12/4=4$ sites.

L'occupation des sites octaédriques par les ions nickel vaut $\frac{2}{4}=\boxed{50\ \%}$. Celle des sites tétraédriques par les ions lithium vaut $\frac{2}{8}=\boxed{25\ \%}$.

### Q49
> [!INDICATION]
> Relier le centre de la maille au centre d'une face. Quelle fraction de l'arête mesure ce segment ?

#### Solution

Un ion nickel au centre de la maille est tangent aux anions situés au centre des faces. La distance entre leurs centres vaut $a/2$. On a donc

$$a=2\bigl(r(\mathrm{Ni})+r(\mathrm{O^{2-}})\bigr)=2\,(64+140)\ \mathrm{pm}$$

$$\boxed{a=408\ \mathrm{pm}=4{,}08\times10^{-10}\ \mathrm{m}}$$

### Q50
> [!INDICATION]
> Partir des coordonnées du site tétraédrique en Q46. Quelle distance sépare ce site du sommet le plus proche ?

#### Solution

Le site tétraédrique voisin de l'origine a pour coordonnées $(a/4,a/4,a/4)$. Sa distance à l'anion placé à l'origine est donc $\sqrt{3(a/4)^2}$. À la limite d'insertion, le cation est tangent à cet anion. On en déduit

$$r_{max}=\frac{\sqrt3}{4}a-r(\mathrm{O^{2-}}).$$

Avec la maille de Q49, on trouve

$$r_{max}=\frac{\sqrt3}{4}\times 408-140\approx 36{,}7\ \mathrm{pm}$$

$$\boxed{r_{max}\approx 37\ \mathrm{pm}\ (< 60\ \mathrm{pm})}$$

Si les anions étaient jointifs le long des diagonales des faces, on aurait $a\sqrt2=4r_{\mathrm{O}}$ et donc $r_{max}=(\frac{\sqrt6}{2}-1)r_{\mathrm{O}}\approx 31$ pm. Ici, c'est la valeur de 37 pm obtenue avec la maille de Q49 qu'il faut comparer aux 60 pm de $\mathrm{Li^+}$.

$$\boxed{\text{oui, le cristal est déformé par } \mathrm{Li^+}}$$

### Q51
> [!INDICATION]
> Appliquer la loi des nœuds en A. Que vaut le courant d'entrée d'un ALI idéal ?

#### Solution

L'entrée inverseuse de l'ALI1 n'absorbe aucun courant. Les deux résistances $R$ entre $V_1$ et $V_C$ forment un diviseur de tension symétrique, donc

$$\boxed{V_A=\frac{V_1+V_C}{2}}$$

### Q52
> [!INDICATION]
> Suivre le fil reliant la sortie de l'ALI2 à l'une de ses entrées. À quel potentiel se trouve l'autre entrée ?

#### Solution

L'ALI2 est monté en suiveur. Sa sortie D est reliée à l'entrée inverseuse, tandis que son entrée non inverseuse est au potentiel $U$. L'égalité des potentiels d'entrée en régime linéaire impose

$$\boxed{V_D=U}$$

### Q53
> [!INDICATION]
> Même diviseur de tension qu'en Q51, au nœud B, entre V2 et VD = U.

#### Solution

L'entrée non inverseuse de l'ALI1 n'absorbe aucun courant. Au nœud B, les deux résistances égales donnent la moyenne de $V_2$ et $V_D=U$.

$$\boxed{V_B=\frac{V_2+U}{2}}$$

### Q54
> [!INDICATION]
> Appliquer la loi d'Ohm à $R_1$ en suivant la flèche de $I$, puis utiliser l'égalité des potentiels d'entrée de l'ALI1.

> [!INDICATION]
> À quelle condition I est-elle constante ?

#### Solution

D'après la flèche de la figure 12, le courant traverse $R_1$ de C vers la cellule. La loi d'Ohm donne

$$V_C=U+R_1 I$$

En régime linéaire, $V_A=V_B$. Avec Q51 et Q53, on obtient

$$\frac{V_1+V_C}{2}=\frac{V_2+U}{2}$$

$$V_1+U+R_1 I=V_2+U$$

$$\boxed{I=\frac{V_2-V_1}{R_1}}$$

À $R_1$ fixée, $I$ est constante si et seulement si **$V_2-V_1$ est constante**. Pour la première phase, on peut par exemple fixer les deux tensions de façon que $V_2-V_1=R_1\times 2{,}8\ \mathrm{A}$.

> [!METHODE]
> Montage à ALI : entrée + sans courant → diviseurs de tension ; court-circuit virtuel V+ = V− pour relier les potentiels ; loi d'Ohm dans la résistance de charge.

### Q55
> [!INDICATION]
> Quelle grandeur mesure le débit de charge ? Intégrer en tenant compte de la charge initiale.

#### Solution

Le courant est compté positivement quand la cellule se charge. Il mesure la charge reçue par unité de temps.

$$I=\frac{dQ}{dt}$$

En intégrant avec $Q(0)=0$, on obtient

$$\boxed{Q(t)=\int_0^t I(t')\,dt'}$$

### Q56
> [!INDICATION]
> Dans l'intégrale donnant $Q_{k+1}$, appliquer la relation de Chasles en coupant l'intervalle en $t_k$.

#### Solution

En soustrayant les intégrales de Q55 aux instants $t_{k+1}$ et $t_k$, on obtient

$$\boxed{Q_{k+1}=Q_k+\int_{t_k}^{t_{k+1}} I(t)\,dt}$$

### Q57
> [!INDICATION]
> Appliquer la formule des trapèzes donnée dans l'énoncé à $I$ sur $[t_k,t_{k+1}]$, puis utiliser Q56.

#### Solution

$$\int_{t_k}^{t_{k+1}}I(t)\,dt\approx \frac{t_{k+1}-t_k}{2}\,(I_k+I_{k+1})$$

$$\boxed{Q_{k+1}\approx Q_k+\frac{t_{k+1}-t_k}{2}\,(I_k+I_{k+1})}$$

### Q58
> [!INDICATION]
> Partir de la charge initiale. Combien d'intervalles séparent les `N` mesures ? Ajouter une valeur à la liste après chaque intégration.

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
> Quelle masse faut-il pour que la capacité massique de Q44 conduise à la capacité mesurée ? Vérifier que les unités de charge sont cohérentes.

#### Solution

On divise la charge maximale mesurée par la capacité massique de Q44, en gardant sa valeur non arrondie.

$$m=\frac{Q_{max}\times 3600\times M}{F}=\frac{3{,}9\times 3600\times 98}{96\,500}$$

$$\boxed{m\approx 14{,}3\ \mathrm{g}\approx 14\ \mathrm{g}\ \text{de } \mathrm{LiNiO_2}}$$

## Bilan

**Méthodes à retenir** :

- *Acoustique linéaire 1D* : bilan de masse sur une tranche + Euler linéarisé + lois de comportement ($a_1=A_0Dp_1$, $\rho_1=\rho_0\chi_sp_1$) → d'Alembert, $c=1/\sqrt{\rho_0(\chi_s+D)}\approx 256\ \mathrm{m\,s^{-1}}$ (Q1–Q11). L'astuce est d'éliminer les dérivées croisées de $v$ en dérivant chaque équation par rapport à l'autre variable.
- *Python données* : indexation 0, `np.sum(mesures[i-1])`, double boucle avec test et mémorisation des indices, `plt.bar` + `grid`/`xlabel`/`ylabel`/`title` (Q13–Q17).
- *Trafic* : état uniforme $V=f(d)$ ($d=7+20\ln3\approx 29$ m à 20 m/s) ; Euler explicite sur une matrice de positions ; linéarisation (DL ordre 1) → équation de transport $\partial_t X-c\partial_x X=0$. L'onde remonte la file à $c=d\,f'(d)\approx 14{,}5\ \mathrm{m\,s^{-1}}$ dans la coordonnée de référence. Sur la route, la figure 7 donne environ $-3\ \mathrm{m\,s^{-1}}$ (Q18–Q37).
- *Batterie Li-ion* : en décharge, $\mathrm{LiC_6+NiO_2\to C_6+LiNiO_2}$, capacité $0{,}274\ \mathrm{A\,h\,g^{-1}}$, $U_{bat}\approx 725$ V.
  Dans le modèle cfc, on compte 4 O²⁻, 2 Ni (50 % octaédrique) et 2 Li+ (25 % tétraédrique) par maille, $a=408$ pm, $r_{max}$ tétraédrique ≈ 37 pm < 60 pm (Li+ déforme le cristal).
  Pour la charge, $I=(V_2-V_1)/R_1$. La méthode des trapèzes donne $Q_{k+1}\approx Q_k+\frac{\Delta t_k}{2}(I_k+I_{k+1})$, $Q_{max}=3{,}9$ A·h → $m\approx 14$ g (Q38–Q59).

**Prérequis à revoir** : équations de bilan sur une tranche de fluide et linéarisation ; dérivée particulaire et équation de d'Alembert ; DL à l'ordre 1 et méthode d'Euler explicite ; équations différentielles et rédox (d.o., F) ; cristallographie des réseaux cfc et rayons de sites ; ALI idéal (court-circuit virtuel, suiveur, diviseur de tension) ; méthode des trapèzes.

**Questions classiques transposables à d'autres sujets** : Q3–Q4 (bilan linéarisé), Q10 (célérité d'une onde 1D), Q14–Q16 (indexation et recherche de max en Python), Q21 (résolution avec logarithme), Q28/Q30 (Euler explicite matriciel), Q35–Q37 (équation de transport et onde progressive), Q44 (capacité massique, F), Q49–Q50 (géométrie des sites cfc), Q54 (ALI et source de courant constant), Q57–Q58 (trapèzes en Python).
