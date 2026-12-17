# BCE ECE — Mathématiques E (ESSEC-HEC) 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f63f9c6c320b16136c6c4f5167047c188ee09632#diff-e15187c5e6a09f0a6621214ce4fc7504d7e01ac051e98e1e435b7e673057e30e) |

## Présentation du sujet

Épreuve de **Mathématiques E (ESSEC-HEC)** du concours **BCE**, option économique, session **2021** (code sujet 288, mercredi 28 avril 2021, 4 heures, sans calculatrice). Le sujet est un problème unique en trois parties et 17 questions, qui étudie un modèle de propagation d'un virus inspiré du modèle de Cori.

- **Partie 1 (questions 1 à 5)** : lois composées. Une variable $Z$ suit la loi $\mu(Y)$ quand son paramètre est lui-même aléatoire. On établit $\mathbb{P}([Z=k]) = E(f_k(Y))$ (1) et $E(Z) = E(g(Y))$ (2), puis on traite trois exemples. Outils : probabilités totales, théorème de transfert (discret et à densité), séries géométriques, intégrales impropres, Scilab.
- **Partie 2 (questions 6 à 11)** : le modèle. Le nombre $Z_{n+1}$ d'infectés du jour $n+1$ suit une loi de Poisson de paramètre aléatoire $Y_n$. On obtient la récurrence (3) sur $z_n = E(Z_n)$ et un critère d'extinction presque sûre. Outils : espérance, limite monotone, convergence en loi.
- **Partie 3 (questions 12 à 17)** : limite de $(z_n)$ selon que $r_n\alpha$ est durablement inférieur à 1, supérieur à 1 ou égal à 1. Outils : suites, puis réduction d'une matrice (valeurs propres par résolution de système, sans déterminant).

La partie 3 se traite sans les deux premières (hors question 17). Les questions 1, 2, 4, 5, 6, 9, 12a, 13 et 14 sont abordables et rapportent vite ; les questions 10b, 15c et 16a demandent plus de soin. Notations : $f_k(t) = \mathbb{P}([X_t = k])$, $(\star)$ désigne la définition de $I_n$.

## Partie 1 - Lois composées

L'idée directrice : conditionner par la valeur de $Y$. Sur l'événement $[Y = y]$, la variable $Z$ coïncide avec $X_y$, qui est indépendante de $Y$.

### Q1

> [!INDICATION]
> Une loi géométrique est le rang du premier succès. Quel événement, écrit avec `rand()`, a pour probabilité $t$ ?

> [!INDICATION]
> La boucle `while` doit continuer tant qu'il y a échec ; `Z` s'obtient en appelant la fonction avec la valeur simulée de $Y$.

#### Solution

`rand()` simule une variable de loi uniforme sur $]0,1[$ : l'événement `rand()>t` a pour probabilité $1-t$ (échec), son contraire a pour probabilité $t$ (succès). La fonction `X` doit renvoyer le rang du premier succès dans une suite d'épreuves indépendantes, qui suit la loi géométrique $\mathcal{G}(t)$ ; on appelle ensuite `X` avec la valeur simulée de $Y$.

```scilab
function r=X(t)
r=1
while rand()>t
r=r+1
end
endfunction

Y=rand()
Z=X(Y)
disp(Z)
```

Ici $Y$ suit la loi uniforme sur $J = ]0,1[$ et, les appels à `rand()` étant indépendants, `X(t)` est indépendante de `Y` : `Z` simule bien une variable de loi $\mathcal{G}(Y)$.

> [!PIEGE]
> Écrire `while rand()<t` simulerait une loi géométrique de paramètre $1-t$ : la condition du `while` est la condition d'**échec**.

### Q2

> [!INDICATION]
> a) Que vaut $Z$ lorsque $Y = y$ ? Remplacer $Z$ par cette variable dans l'intersection, puis utiliser l'indépendance.

> [!INDICATION]
> b) Les événements $[Y = y]$ forment un système complet ; la somme obtenue se lit comme une espérance grâce au théorème de transfert.

> [!INDICATION]
> c) Calculer $f_k(n)$ : pour quels $n$ est-il non nul ? Il reste une série géométrique.

#### Solution

**a)** Soit $y \in Y(\Omega)$ et $k \in \mathbb{N}$. Par définition de $Z$, si $Y(\omega) = y$ alors $Z(\omega) = X_y(\omega)$, donc

$$[Z = k] \cap [Y = y] = [X_y = k] \cap [Y = y]$$

Comme $X_y$ et $Y$ sont indépendantes :

$$\mathbb{P}([Z = k] \cap [Y = y]) = \mathbb{P}([X_y = k])\,\mathbb{P}([Y = y]) = f_k(y)\,\mathbb{P}([Y = y])$$

Si $\mathbb{P}([Y = y]) \neq 0$, on divise par $\mathbb{P}([Y=y])$ : **$\mathbb{P}_{[Y=y]}([Z = k]) = f_k(y)$**.

**b)** $Y$ étant discrète, $([Y = y])_{y \in Y(\Omega)}$ est un système complet d'événements. La formule des probabilités totales et la question a) donnent

$$\mathbb{P}([Z = k]) = \sum_{y \in Y(\Omega)} \mathbb{P}([Z = k] \cap [Y = y]) = \sum_{y \in Y(\Omega)} f_k(y)\,\mathbb{P}([Y = y])$$

La variable $f_k(Y)$ est à valeurs dans $[0,1]$, donc bornée : elle admet une espérance et, par le théorème de transfert, cette somme est $E(f_k(Y))$. Ainsi

$$\boxed{\mathbb{P}([Z = k]) = E(f_k(Y))}$$

**c)** Ici $f_k(n) = \mathbb{P}([X_n = k]) = \dfrac{1}{n}$ si $1 \le k \le n$ et $f_k(n) = 0$ sinon. En particulier $f_0 = 0$, donc $\mathbb{P}([Z = 0]) = 0$. Pour $k \in \mathbb{N}^*$, la question b) donne (somme d'une série géométrique de raison $1-p \in ]0,1[$) :

$$\mathbb{P}([Z = k]) = \sum_{n=k}^{+\infty} \frac{1}{n}\, n p^2 (1-p)^{n-1} = p^2 \sum_{n=k}^{+\infty} (1-p)^{n-1} = p^2\,\frac{(1-p)^{k-1}}{1-(1-p)} = p(1-p)^{k-1}$$

**$Z$ suit la loi géométrique de paramètre $p$.**

> [!PIEGE]
> En a), on ne peut pas écrire directement « $Z$ et $Y$ sont indépendantes » : c'est faux en général. L'indépendance porte sur $X_y$ (à $y$ fixé) et $Y$. En c), la somme commence à $n = k$ et non à $n = 1$.

### Q3

> [!INDICATION]
> a) Écrire $E(g(Y))$ par le théorème de transfert, puis remplacer $g(y)$ par sa définition : l'espérance d'une variable à valeurs dans $\mathbb{N}$.

> [!INDICATION]
> b) Après inversion des sommes, la somme intérieure est exactement celle de la question 2b.

#### Solution

**a)** $Y$ est discrète et $E(g(Y))$ existe ; par le théorème de transfert,

$$E(g(Y)) = \sum_{y \in Y(\Omega)} g(y)\,\mathbb{P}([Y = y])$$

Or $X_y$ est à valeurs dans $\mathbb{N}$ et admet une espérance : $g(y) = E(X_y) = \displaystyle\sum_{k=0}^{+\infty} k\,\mathbb{P}([X_y = k]) = \sum_{k=0}^{+\infty} k f_k(y)$. En multipliant cette série convergente par la constante $\mathbb{P}([Y=y])$ :

$$E(g(Y)) = \sum_{y \in Y(\Omega)} \left( \sum_{k=0}^{+\infty} k f_k(y)\,\mathbb{P}([Y = y]) \right)$$

**b)** En inversant l'ordre des sommes (admis), puis en utilisant (1) :

$$E(g(Y)) = \sum_{k=0}^{+\infty} k \left( \sum_{y \in Y(\Omega)} f_k(y)\,\mathbb{P}([Y = y]) \right) = \sum_{k=0}^{+\infty} k\,\mathbb{P}([Z = k])$$

$Z$ est à valeurs dans $\mathbb{N}$ et la série à termes positifs $\sum k\,\mathbb{P}([Z=k])$ converge, donc converge absolument : **$E(Z)$ existe et $E(Z) = E(g(Y))$**.

> [!METHODE]
> Pour prouver qu'une variable à valeurs dans $\mathbb{N}$ admet une espérance, il suffit que la série $\sum k\,\mathbb{P}([Z = k])$ converge : ses termes étant positifs, la convergence absolue est automatique. Il faut le dire.

### Q4

> [!INDICATION]
> a) Appliquer (1) avec le théorème de transfert pour une variable à densité : on obtient une intégrale sur $[0,1]$. Un changement de variable affine la rend immédiate.

> [!INDICATION]
> Pour l'espérance de $Z$, regarder la nature de la série de terme général $k\,\mathbb{P}([Z=k])$. En b), l'existence de $E(g(Y))$ est une question de convergence d'intégrale en 0.

#### Solution

**a)** Pour $k \in \mathbb{N}^*$ et $t \in ]0,1[$, $f_k(t) = t(1-t)^{k-1}$. D'après (1) et le théorème de transfert ($Y$ admet pour densité la fonction égale à 1 sur $]0,1[$ et nulle ailleurs ; $t \mapsto t(1-t)^{k-1}$ est continue sur $[0,1]$) :

$$\mathbb{P}([Z = k]) = E(f_k(Y)) = \int_0^1 t(1-t)^{k-1}\,dt$$

Le changement de variable affine $u = 1-t$ donne

$$\mathbb{P}([Z = k]) = \int_0^1 (1-u)u^{k-1}\,du = \frac{1}{k} - \frac{1}{k+1}$$

$$\boxed{\forall k \in \mathbb{N}^*,\quad \mathbb{P}([Z = k]) = \frac{1}{k(k+1)}}$$

$Z$ est à valeurs dans $\mathbb{N}^*$ ($f_0 = 0$) et $k\,\mathbb{P}([Z = k]) = \dfrac{1}{k+1} \sim \dfrac{1}{k}$, terme général positif d'une série divergente (série harmonique). **$Z$ n'admet pas d'espérance.**

**b)** $X_t$ suit la loi $\mathcal{G}(t)$ : $E(X_t) = g(t) = \dfrac{1}{t}$. Par le théorème de transfert, $g(Y) = \dfrac{1}{Y}$ admet une espérance si et seulement si $\displaystyle\int_0^1 \frac{dt}{t}$ converge. Or $\displaystyle\int_\varepsilon^1 \frac{dt}{t} = -\ln \varepsilon \to +\infty$ quand $\varepsilon \to 0^+$. **$E(g(Y))$ n'existe pas**, ce qui est cohérent avec la question a) : l'hypothèse de la question 3 n'est pas vérifiée, et $E(Z)$ n'existe pas non plus.

> [!METHODE]
> Contrôle rapide : $\displaystyle\sum_{k=1}^{+\infty} \left(\frac{1}{k} - \frac{1}{k+1}\right) = 1$ par télescopage. Vérifier que les probabilités trouvées somment à 1 détecte la plupart des erreurs de calcul.

### Q5

> [!INDICATION]
> a) Même démarche qu'en 4a avec la densité exponentielle, puis un changement de variable affine pour faire apparaître $\mathrm{e}^{-x}$.

> [!INDICATION]
> b) Intégrer par parties sur un segment $[0,A]$ en dérivant la puissance, puis faire tendre $A$ vers $+\infty$.

> [!INDICATION]
> c) et d) Écrire $\mathbb{P}([Z+1 = j])$ sous la forme $p(1-p)^{j-1}$ ; pour la cohérence, calculer $g(t) = E(X_t)$.

#### Solution

**a)** Pour $t \ge 0$ et $k \in \mathbb{N}$, $f_k(t) = \mathrm{e}^{-t}\dfrac{t^k}{k!}$ (formule valable aussi en $t = 0$ avec la convention du sujet : $f_0(0) = 1$ et $f_k(0) = 0$ si $k \ge 1$). $Y$ admet pour densité $t \mapsto \lambda \mathrm{e}^{-\lambda t}$ sur $[0,+\infty[$, nulle sur $]-\infty,0[$. La variable $f_k(Y)$ est bornée, donc admet une espérance ; d'après (1) et le théorème de transfert,

$$\mathbb{P}([Z = k]) = E(f_k(Y)) = \int_0^{+\infty} \mathrm{e}^{-t}\frac{t^k}{k!}\,\lambda \mathrm{e}^{-\lambda t}\,dt = \int_0^{+\infty} \frac{t^k}{k!}\,\lambda \mathrm{e}^{-(\lambda+1)t}\,dt$$

Le changement de variable affine $x = (\lambda+1)t$ (soit $t = \dfrac{x}{\lambda+1}$, $dt = \dfrac{dx}{\lambda+1}$), licite sur une intégrale convergente, donne

$$\mathbb{P}([Z = k]) = \int_0^{+\infty} \frac{x^k}{(\lambda+1)^k\,k!}\,\lambda \mathrm{e}^{-x}\,\frac{dx}{\lambda+1} = \frac{\lambda}{(\lambda+1)^{k+1}} \int_0^{+\infty} \frac{x^k}{k!}\,\mathrm{e}^{-x}\,dx$$

**b)** Pour $k \in \mathbb{N}$, soit $\mathcal{H}_k$ la propriété : « $\displaystyle\int_0^{+\infty} \frac{x^k}{k!}\mathrm{e}^{-x}\,dx$ converge et vaut 1 ».

*Initialisation.* Pour $A > 0$, $\displaystyle\int_0^A \mathrm{e}^{-x}\,dx = 1 - \mathrm{e}^{-A} \to 1$ quand $A \to +\infty$ : $\mathcal{H}_0$ est vraie.

*Hérédité.* Soit $k \in \mathbb{N}$ tel que $\mathcal{H}_k$ soit vraie, et $A > 0$. Les fonctions $x \mapsto \dfrac{x^{k+1}}{(k+1)!}$ et $x \mapsto -\mathrm{e}^{-x}$ sont de classe $C^1$ sur $[0,A]$ ; par intégration par parties,

$$\int_0^A \frac{x^{k+1}}{(k+1)!}\,\mathrm{e}^{-x}\,dx = \left[-\frac{x^{k+1}}{(k+1)!}\,\mathrm{e}^{-x}\right]_0^A + \int_0^A \frac{x^k}{k!}\,\mathrm{e}^{-x}\,dx = -\frac{A^{k+1}}{(k+1)!}\,\mathrm{e}^{-A} + \int_0^A \frac{x^k}{k!}\,\mathrm{e}^{-x}\,dx$$

Quand $A \to +\infty$, le premier terme tend vers 0 par croissances comparées et le second vers 1 par $\mathcal{H}_k$ : $\mathcal{H}_{k+1}$ est vraie.

Par récurrence :

$$\boxed{\forall k \in \mathbb{N},\quad \int_0^{+\infty} \frac{x^k}{k!}\,\mathrm{e}^{-x}\,dx = 1}$$

**c)** D'après a) et b), $Z$ est à valeurs dans $\mathbb{N}$ et

$$\boxed{\forall k \in \mathbb{N},\quad \mathbb{P}([Z = k]) = \frac{\lambda}{(\lambda+1)^{k+1}}}$$

$Z+1$ est à valeurs dans $\mathbb{N}^*$ et, pour $j \in \mathbb{N}^*$,

$$\mathbb{P}([Z + 1 = j]) = \mathbb{P}([Z = j-1]) = \frac{\lambda}{\lambda+1}\left(\frac{1}{\lambda+1}\right)^{j-1} = \frac{\lambda}{\lambda+1}\left(1 - \frac{\lambda}{\lambda+1}\right)^{j-1}$$

**$Z+1$ suit la loi géométrique de paramètre $\dfrac{\lambda}{\lambda+1}$.**

**d)** $E(Z+1) = \dfrac{\lambda+1}{\lambda}$, donc par linéarité

$$\boxed{E(Z) = \frac{\lambda+1}{\lambda} - 1 = \frac{1}{\lambda}}$$

Ici $g(t) = E(X_t) = t$ pour tout $t \ge 0$, donc $g(Y) = Y$ et $E(g(Y)) = E(Y) = \dfrac{1}{\lambda}$ : **le résultat est cohérent avec (2)**.

> [!PIEGE]
> L'intégration par parties se fait sur un segment $[0,A]$, jamais directement sur $[0,+\infty[$ : on passe à la limite ensuite. La récurrence doit porter sur la convergence **et** la valeur de l'intégrale.

## Partie 2 - Le modèle de Cori

On applique la partie 1 avec la loi de Poisson : $X_t$ suit $\mathcal{P}(t)$, donc $g(t) = t$ et $f_0(t) = \mathrm{e}^{-t}$. Tout le reste est du calcul d'espérances et de probabilités d'événements.

### Q6

> [!INDICATION]
> Quels individus sont contagieux le jour $n$ ? Les classer selon le nombre $k$ de jours écoulés depuis leur infection et dire pourquoi $k$ ne dépasse ni $d$ ni $n$.

#### Solution

Le jour $n$, les individus contagieux sont ceux qui ont été infectés $k$ jours plus tôt avec $0 \le k \le d$ (la contagiosité dure $d+1$ jours) et $n - k \ge 0$ (aucune infection avant le jour 0), c'est-à-dire $k \in [\![0, \min(n,d)]\!]$. Pour un tel $k$, il y a $Z_{n-k}$ individus infectés le jour $n-k$, chacun de contagiosité $\alpha_k$ le jour $n$ : leur contribution est $\alpha_k Z_{n-k}$. La contagiosité globale de la population le jour $n$ est la somme de ces contributions :

$$I_n = \sum_{k=0}^{\min(n,d)} \alpha_k Z_{n-k}$$

### Q7

> [!INDICATION]
> a) Espérance d'un produit de variables indépendantes, puis égalité (2) : que vaut $g$ pour une loi de Poisson ?

> [!INDICATION]
> b) L'existence de $E(Z_{n+1})$ dépend de celle de tous les $E(Z_j)$ précédents : la récurrence doit être forte.

#### Solution

**a)** $R_n$ et $I_n$ sont indépendantes et admettent une espérance, donc $Y_n = R_n I_n$ admet une espérance et

$$E(Y_n) = E(R_n)\,E(I_n) = r_n E(I_n)$$

$Z_{n+1}$ suit la loi $\mathcal{P}(Y_n)$, où $Y_n$ est à valeurs dans $J = \mathbb{R}^+$ : on est dans le cadre de la partie 1 avec $X_t$ de loi $\mathcal{P}(t)$, donc $g(t) = E(X_t) = t$ (y compris pour $t = 0$) et $g(Y_n) = Y_n$. Comme $E(g(Y_n)) = E(Y_n)$ existe, l'égalité (2) s'applique : **$E(Z_{n+1})$ existe et $E(Z_{n+1}) = E(Y_n) = r_n E(I_n)$**.

**b)** Montrons par récurrence forte que, pour tout $n \in \mathbb{N}$, $E(Z_0), \dots, E(Z_n)$ existent.

*Initialisation.* $Z_0 = 1$ est constante : $z_0 = 1$ existe.

*Hérédité.* Soit $n \in \mathbb{N}$ tel que $E(Z_0), \dots, E(Z_n)$ existent. Par $(\star)$, $I_n$ est une combinaison linéaire de $Z_0, \dots, Z_n$ : elle admet une espérance et, par linéarité, $E(I_n) = \displaystyle\sum_{k=0}^{\min(n,d)} \alpha_k z_{n-k}$. D'après a), $E(Z_{n+1})$ existe et

$$\boxed{z_{n+1} = r_n \sum_{k=0}^{\min(n,d)} \alpha_k z_{n-k}}$$

La récurrence est établie, ainsi que la relation (3) pour tout $n \in \mathbb{N}$.

> [!PIEGE]
> $E(R_nI_n) = E(R_n)E(I_n)$ exige l'indépendance de $R_n$ et $I_n$ : c'est une hypothèse du sujet, à citer.

### Q8

> [!INDICATION]
> Il faut garder en mémoire tous les $z_i$ déjà calculés (la récurrence remonte jusqu'à $d$ rangs en arrière). Attention : les indices Scilab commencent à 1.

#### Solution

On range $z_0, \dots, z_n$ dans un vecteur ligne `v`, les indices Scilab commençant à 1 : `v(i+1)` contient $z_i$ et `Delta(k+1)` contient $\alpha_k$.

```scilab
function r=z(Delta,n)
d=length(Delta)-1
v=zeros(1,n+1)
v(1)=1
for m=0:n-1
    s=0
    for k=0:min(m,d)
        s=s+Delta(k+1)*v(m-k+1)
    end
    v(m+2)=(m+2)/(m+1)*s
end
r=v(n+1)
endfunction
```

À l'étape `m`, on calcule $z_{m+1} = r_m \displaystyle\sum_{k=0}^{\min(m,d)} \alpha_k z_{m-k}$ avec $r_m = \dfrac{m+2}{m+1}$ ; pour `n=0` la boucle n'est pas exécutée et la fonction renvoie $z_0 = 1$.

### Q9

> [!INDICATION]
> Relier $\mathbb{P}(U_n \cap V_n)$ à $\mathbb{P}(U_n \cup V_n)$ et majorer cette dernière par 1 : on obtient un encadrement.

#### Solution

Pour tout $n$, $\mathbb{P}(U_n \cup V_n) = \mathbb{P}(U_n) + \mathbb{P}(V_n) - \mathbb{P}(U_n \cap V_n)$ et $\mathbb{P}(U_n \cup V_n) \le 1$, donc

$$\mathbb{P}(U_n) + \mathbb{P}(V_n) - 1 \le \mathbb{P}(U_n \cap V_n) \le 1$$

Le minorant tend vers $1 + 1 - 1 = 1$. Par encadrement, **$\displaystyle\lim_{n \to +\infty} \mathbb{P}(U_n \cap V_n) = 1$**.

### Q10

> [!INDICATION]
> a) Écrire $B$ comme une réunion des $A_n$ et regarder la monotonie de la suite $(A_n)$.

> [!INDICATION]
> b) Si personne n'a été infecté pendant $d+1$ jours consécutifs, que vaut la contagiosité globale $I$ le dernier de ces jours ? Que dit alors la convention sur la loi de Poisson de paramètre 0 ?

> [!INDICATION]
> c) et d) Un sens vient de $A_n \subset [Z_n = 0]$, l'autre de b) et de la question 9. Pour la convergence en loi, écrire la fonction de répartition de la variable nulle.

#### Solution

**a)** $B$ est réalisé si et seulement s'il existe un jour $n \ge 1$ à partir duquel plus aucun individu n'est infecté : $B = \displaystyle\bigcup_{n=1}^{+\infty} A_n$. Comme $A_n = [Z_n = 0] \cap A_{n+1} \subset A_{n+1}$, la suite $(A_n)$ est croissante et, par le théorème de la limite monotone,

$$\mathbb{P}(B) = \lim_{n \to +\infty} \mathbb{P}(A_n)$$

**b)** Soit $n \in \mathbb{N}^*$. Pour $p \ge d$, on note $C_p = \displaystyle\bigcap_{k=n}^{n+p} [Z_k = 0]$ ; la suite $(C_p)_{p \ge d}$ est décroissante.

*Premier cas : $\mathbb{P}(C_d) = 0$.* Pour $p \ge d$, $C_p \subset C_d$ donc $0 \le \mathbb{P}(C_p) \le \mathbb{P}(C_d) = 0$ : $\mathbb{P}(C_p) = \mathbb{P}(C_d)$.

*Second cas : $\mathbb{P}(C_d) \neq 0$.* Montrons par récurrence sur $p \ge d$ que $\mathbb{P}(C_p) = \mathbb{P}(C_d)$. C'est vrai pour $p = d$. Soit $p \ge d$ tel que $\mathbb{P}(C_p) = \mathbb{P}(C_d)$, donc $\mathbb{P}(C_p) \neq 0$ et

$$\mathbb{P}(C_{p+1}) = \mathbb{P}(C_p \cap [Z_{n+p+1} = 0]) = \mathbb{P}(C_p)\,\mathbb{P}_{C_p}([Z_{n+p+1} = 0])$$

Si $C_p$ est réalisé, alors $Z_{n+p-k} = 0$ pour tout $k \in [\![0,d]\!]$ (car $n \le n+p-k \le n+p$), donc, puisque $\min(n+p,d) = d$, $I_{n+p} = \displaystyle\sum_{k=0}^{d} \alpha_k Z_{n+p-k} = 0$ et $Y_{n+p} = R_{n+p} I_{n+p} = 0$. Comme $Z_{n+p+1}$ suit la loi $\mathcal{P}(Y_{n+p})$, lorsque $Y_{n+p} = 0$ elle coïncide avec une variable de loi de Poisson de paramètre 0, presque sûrement nulle. Donc $\mathbb{P}_{C_p}([Z_{n+p+1} = 0]) = 1$ et $\mathbb{P}(C_{p+1}) = \mathbb{P}(C_p) = \mathbb{P}(C_d)$.

Dans les deux cas, pour tout $p \ge d$ :

$$\mathbb{P}\left(\bigcap_{k=n}^{n+p} [Z_k = 0]\right) = \mathbb{P}\left(\bigcap_{k=n}^{n+d} [Z_k = 0]\right)$$

Enfin $A_n = \displaystyle\bigcap_{p \ge d} C_p$ avec $(C_p)$ décroissante : par le théorème de la limite monotone, $\mathbb{P}(A_n) = \displaystyle\lim_{p \to +\infty} \mathbb{P}(C_p)$, limite d'une suite constante. Donc

$$\boxed{\mathbb{P}(A_n) = \mathbb{P}\left(\bigcap_{k=n}^{n+d} [Z_k = 0]\right)}$$

**c)** D'après a), $B$ est presque sûr si et seulement si $\displaystyle\lim_{n \to +\infty} \mathbb{P}(A_n) = 1$.

*Sens direct.* Si $\mathbb{P}(A_n) \to 1$ : comme $A_n \subset [Z_n = 0]$, $\mathbb{P}(A_n) \le \mathbb{P}([Z_n = 0]) \le 1$ et, par encadrement, $\mathbb{P}([Z_n = 0]) \to 1$.

*Sens réciproque.* Si $\mathbb{P}([Z_n = 0]) \to 1$ : pour chaque $j \in [\![0,d]\!]$, $\mathbb{P}([Z_{n+j} = 0]) \to 1$ quand $n \to +\infty$. En appliquant $d$ fois la question 9 (récurrence finie sur le nombre d'événements), $\mathbb{P}\left(\displaystyle\bigcap_{j=0}^{d} [Z_{n+j} = 0]\right) \to 1$, c'est-à-dire $\mathbb{P}(A_n) \to 1$ d'après b).

**$B$ est presque sûr si et seulement si $\displaystyle\lim_{n \to +\infty} \mathbb{P}([Z_n = 0]) = 1$.**

**d)** La variable certaine nulle a pour fonction de répartition $F$ : $F(x) = 0$ si $x < 0$, $F(x) = 1$ si $x \ge 0$, continue en tout point de $\mathbb{R}^*$. Notons $F_n$ la fonction de répartition de $Z_n$. Pour $x < 0$, $F_n(x) = 0 = F(x)$ car $Z_n \ge 0$. Donc $(Z_n)$ converge en loi vers 0 si et seulement si, pour tout $x > 0$, $F_n(x) \to 1$.

- Si c'est le cas, avec $x = \dfrac{1}{2}$ : $Z_n$ étant à valeurs entières, $F_n\left(\tfrac{1}{2}\right) = \mathbb{P}([Z_n = 0]) \to 1$.
- Réciproquement, si $\mathbb{P}([Z_n = 0]) \to 1$, alors pour tout $x > 0$, $\mathbb{P}([Z_n = 0]) \le F_n(x) \le 1$, donc $F_n(x) \to 1$ par encadrement.

**La condition $\lim \mathbb{P}([Z_n = 0]) = 1$ équivaut à la convergence en loi de $(Z_n)$ vers 0.**

> [!METHODE]
> Limite monotone : $\mathbb{P}\left(\bigcup A_n\right) = \lim \mathbb{P}(A_n)$ pour une suite croissante, $\mathbb{P}\left(\bigcap C_p\right) = \lim \mathbb{P}(C_p)$ pour une suite décroissante. La monotonie de la suite d'événements doit être justifiée avant d'appliquer le théorème.

> [!PIEGE]
> En b), une probabilité conditionnelle $\mathbb{P}_{C_p}$ n'a de sens que si $\mathbb{P}(C_p) \neq 0$ : c'est la raison de la distinction de cas demandée. En d), la convergence en loi ne s'examine qu'aux points de continuité de $F$ : le point 0 est exclu.

### Q11

> [!INDICATION]
> a) Appliquer (1) avec $k = 0$ : que vaut $\mathbb{P}([X_t = 0])$ pour une loi de Poisson ?

> [!INDICATION]
> b) Minorer $\mathrm{e}^{-Y_n}$, prendre l'espérance, reconnaître $E(Y_n)$ grâce à la question 7a, puis conclure avec la question 10c.

#### Solution

**a)** $Z_{n+1}$ suit la loi $\mathcal{P}(Y_n)$ et, pour $t \ge 0$, $f_0(t) = \mathbb{P}([X_t = 0]) = \mathrm{e}^{-t}$ (vrai aussi pour $t = 0$). L'égalité (1) avec $k = 0$ donne

$$\boxed{\mathbb{P}([Z_{n+1} = 0]) = E(f_0(Y_n)) = E\left(\mathrm{e}^{-Y_n}\right)}$$

**b)** La fonction $\varphi : x \mapsto \mathrm{e}^{-x} - 1 + x$ est dérivable sur $\mathbb{R}$, de dérivée $\varphi'(x) = 1 - \mathrm{e}^{-x}$, négative sur $\mathbb{R}^-$ et positive sur $\mathbb{R}^+$ : $\varphi$ admet un minimum en 0, égal à $\varphi(0) = 0$. Donc $\mathrm{e}^{-x} \ge 1 - x$ pour tout réel $x$.

Ainsi $\mathrm{e}^{-Y_n} \ge 1 - Y_n$ et, par croissance de l'espérance et la question 7a ($E(Y_n) = E(Z_{n+1}) = z_{n+1}$) :

$$1 - z_{n+1} \le E\left(\mathrm{e}^{-Y_n}\right) = \mathbb{P}([Z_{n+1} = 0]) \le 1$$

Comme $z_{n+1} \to 0$, par encadrement $\mathbb{P}([Z_n = 0]) \to 1$. D'après la question 10c, **$B$ est presque sûr**.

## Partie 3 - Limite du nombre moyen de contaminations journalières

Partie d'analyse et d'algèbre linéaire, indépendante des précédentes. À garder en tête : $\displaystyle\sum_{k=0}^{d} a_k = 1$, $a_k > 0$ pour tout $k$ et, les $r_n = E(R_n)$ étant positifs, $z_n \ge 0$ pour tout $n$ (récurrence immédiate avec (3), ou $z_n = E(Z_n)$ avec $Z_n \ge 0$).

### Q12

> [!INDICATION]
> a) La fonction est polynomiale. Pour l'existence de $\theta$ : supposer l'inégalité contraire pour tout $\theta \in ]0,1[$ et passer à la limite en 1.

> [!INDICATION]
> b) Récurrence forte, initialisée sur les $d+1$ rangs $N, \dots, N+d$ grâce à la définition de $M$. Dans l'hérédité, factoriser $\theta^{n-d}$ pour faire apparaître l'inégalité de a).

#### Solution

**a)** La fonction $t \mapsto \displaystyle\sum_{k=0}^{d} a_k t^{d-k}$ est polynomiale, donc continue en 1 :

$$\boxed{\lim_{t \to 1} \sum_{k=0}^{d} a_k t^{d-k} = \sum_{k=0}^{d} a_k = 1}$$

Supposons par l'absurde que, pour tout $\theta \in ]0,1[$, $\theta^{d+1} < \rho \displaystyle\sum_{k=0}^{d} a_k \theta^{d-k}$. En faisant tendre $\theta$ vers 1, les inégalités devenant larges à la limite, on obtient $1 \le \rho$, ce qui contredit $\rho < 1$. **Il existe donc $\theta \in ]0,1[$ tel que $\theta^{d+1} \ge \rho \displaystyle\sum_{k=0}^{d} a_k \theta^{d-k}$.**

**b)** Récurrence forte sur $n \ge N$ ; on note que $M \ge 0$.

*Initialisation.* Pour $n \in [\![N, N+d]\!]$, $\dfrac{z_n}{\theta^n} \le M$ par définition de $M$, donc $z_n \le M\theta^n$.

*Hérédité.* Soit $n \ge N+d$ tel que $z_j \le M\theta^j$ pour tout $j \in [\![N, n]\!]$. Comme $n \ge d$, (3) s'écrit $z_{n+1} = r_n \alpha \displaystyle\sum_{k=0}^{d} a_k z_{n-k}$. Pour $k \in [\![0,d]\!]$, $n-k \in [\![N,n]\!]$, donc $0 \le z_{n-k} \le M\theta^{n-k}$ ; de plus $0 \le r_n\alpha \le \rho$ car $n \ge N$. Donc

$$z_{n+1} \le \rho \sum_{k=0}^{d} a_k M \theta^{n-k} = M\theta^{n-d}\,\rho \sum_{k=0}^{d} a_k \theta^{d-k} \le M\theta^{n-d}\,\theta^{d+1} = M\theta^{n+1}$$

Par récurrence, **pour tout $n \ge N$, $z_n \le M\theta^n$**.

**c)** Pour $n \ge N$, $0 \le z_n \le M\theta^n$ et $\theta^n \to 0$ car $\theta \in ]0,1[$. Par encadrement, **$\displaystyle\lim_{n \to +\infty} z_n = 0$**.

> [!PIEGE]
> Une inégalité stricte devient large par passage à la limite : on obtient $1 \le \rho$, pas $1 < \rho$ (cela suffit pour la contradiction). En b), multiplier des inégalités membre à membre suppose des termes positifs : la positivité des $z_n$ et de $r_n\alpha$ sert ici.

### Q13

> [!INDICATION]
> a) Écrire les composantes de $U_{n+1}$ en fonction de celles de $U_n$ : la première vient de la récurrence, les autres sont un simple décalage.

> [!INDICATION]
> b) Récurrence immédiate, puis lire la première ligne de l'égalité $U_{n+1} = AU_n$.

#### Solution

**a)** Sous $(H_3)$, $r_n\alpha = 1$ et, avec la convention $z_{-1} = \dots = z_{-d} = 0$, la relation (3) s'écrit pour tout $n \in \mathbb{N}$ (les termes ajoutés sont nuls) :

$$z_{n+1} = \sum_{k=0}^{d} a_k z_{n-k}$$

Soit $A$ la matrice carrée d'ordre $d+1$ dont la première ligne est $L$ et dont la ligne $i$, pour $i \in [\![2, d+1]\!]$, a un coefficient 1 en colonne $i-1$ et des 0 ailleurs :

$$A = \begin{pmatrix} a_0 & a_1 & \cdots & a_{d-1} & a_d \\ 1 & 0 & \cdots & 0 & 0 \\ 0 & 1 & \ddots & \vdots & \vdots \\ \vdots & \ddots & \ddots & 0 & 0 \\ 0 & \cdots & 0 & 1 & 0 \end{pmatrix}$$

La première composante de $AU_n$ est $\displaystyle\sum_{k=0}^{d} a_k z_{n-k} = z_{n+1}$ et, pour $i \ge 2$, sa $i$-ième composante est la $(i-1)$-ième composante de $U_n$, soit $z_{n-(i-2)} = z_{(n+1)-(i-1)}$ : c'est la $i$-ième composante de $U_{n+1}$. Donc **$U_{n+1} = AU_n$ pour tout $n \in \mathbb{N}$**.

**b)** $U_0 = A^0 U_0$ et, si $U_n = A^n U_0$, alors $U_{n+1} = AU_n = A^{n+1}U_0$ : par récurrence, $U_n = A^n U_0$ pour tout $n \ge 0$. La première composante de $U_{n+1} = AU_n$ est le produit de la première ligne $L$ de $A$ par $U_n$, d'où

$$\boxed{z_{n+1} = LU_n = LA^nU_0}$$

> [!METHODE]
> Une récurrence linéaire d'ordre $d+1$ se ramène à une récurrence d'ordre 1 sur le vecteur des $d+1$ derniers termes : $U_{n+1} = AU_n$. L'étude de $(z_n)$ devient celle des puissances de $A$.

### Q14

> [!INDICATION]
> a) Sans déterminant : résoudre $AX = \lambda X$. Les deux dernières équations expriment tout en fonction de la dernière inconnue ; la première donne une condition polynomiale sur $\lambda$, dont 1 est racine évidente.

> [!INDICATION]
> b) et c) La résolution de a) donne déjà la forme des vecteurs propres. Ensuite, un système linéaire $3 \times 3$.

> [!INDICATION]
> d) Appliquer $A^n$ à la décomposition de $U_0$ et lire la première composante.

#### Solution

Ici $A = \begin{pmatrix} \frac{1}{6} & \frac{2}{3} & \frac{1}{6} \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}$.

**a)** Soit $\lambda \in \mathbb{R}$ et $X = \begin{pmatrix} x \\ y \\ t \end{pmatrix}$. On a

$$AX = \lambda X \iff \begin{cases} \frac{1}{6}x + \frac{2}{3}y + \frac{1}{6}t = \lambda x \\ x = \lambda y \\ y = \lambda t \end{cases} \iff \begin{cases} y = \lambda t \\ x = \lambda^2 t \\ \left(6\lambda^3 - \lambda^2 - 4\lambda - 1\right)t = 0 \end{cases}$$

Si $6\lambda^3 - \lambda^2 - 4\lambda - 1 \neq 0$, alors $t = 0$ puis $X = 0$ : $\lambda$ n'est pas valeur propre. Sinon, les solutions sont les $t\begin{pmatrix} \lambda^2 \\ \lambda \\ 1 \end{pmatrix}$, $t \in \mathbb{R}$ : $\lambda$ est valeur propre. Or 1 est racine évidente et

$$6\lambda^3 - \lambda^2 - 4\lambda - 1 = (\lambda - 1)(6\lambda^2 + 5\lambda + 1) = (\lambda-1)(2\lambda+1)(3\lambda+1)$$

$$\boxed{\mathrm{Sp}(A) = \left\{1, -\frac{1}{2}, -\frac{1}{3}\right\}}$$

**b)** D'après a), le sous-espace propre associé à $\lambda$ est engendré par $\begin{pmatrix} \lambda^2 \\ \lambda \\ 1 \end{pmatrix}$, colinéaire à $\begin{pmatrix} 1 \\ 1/\lambda \\ 1/\lambda^2 \end{pmatrix}$. D'où

$$\boxed{V_1 = \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix},\qquad V_2 = \begin{pmatrix} 1 \\ -2 \\ 4 \end{pmatrix},\qquad V_3 = \begin{pmatrix} 1 \\ -3 \\ 9 \end{pmatrix}}$$

Ces trois vecteurs propres sont associés à des valeurs propres distinctes : la famille $(V_1, V_2, V_3)$ est libre, de cardinal $3 = \dim \mathcal{M}_{3,1}(\mathbb{R})$ ; c'est une base de $\mathcal{M}_{3,1}(\mathbb{R})$.

**c)** $U_0 = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}$ et

$$U_0 = s_1V_1 + s_2V_2 + s_3V_3 \iff \begin{cases} s_1 + s_2 + s_3 = 1 \\ s_1 - 2s_2 - 3s_3 = 0 \\ s_1 + 4s_2 + 9s_3 = 0 \end{cases}$$

$L_3 - L_2$ donne $s_2 = -2s_3$, puis $L_2$ donne $s_1 = -s_3$ et $L_1$ donne $-2s_3 = 1$.

$$\boxed{(s_1, s_2, s_3) = \left(\frac{1}{2},\ 1,\ -\frac{1}{2}\right)}$$

**d)** Par la question 13b, et comme $A^nV_1 = V_1$, $A^nV_2 = \left(-\frac{1}{2}\right)^n V_2$, $A^nV_3 = \left(-\frac{1}{3}\right)^n V_3$ :

$$U_n = A^nU_0 = s_1V_1 + s_2\left(-\frac{1}{2}\right)^n V_2 + s_3\left(-\frac{1}{3}\right)^n V_3$$

En lisant la première composante :

$$z_n = \frac{1}{2} + \left(-\frac{1}{2}\right)^n - \frac{1}{2}\left(-\frac{1}{3}\right)^n$$

Comme $\left|-\frac{1}{2}\right| < 1$ et $\left|-\frac{1}{3}\right| < 1$, **la suite $(z_n)$ converge vers $s_1 = \dfrac{1}{2}$**.

> [!METHODE]
> Contrôles sans calculatrice : vérifier $AV_2 = -\frac{1}{2}V_2$ et $AV_3 = -\frac{1}{3}V_3$ ligne par ligne, puis tester la formule de $z_n$ pour $n = 0$ et $n = 1$ ($z_0 = 1$, $z_1 = a_0 z_0 = \frac{1}{6}$).

### Q15

> [!INDICATION]
> a) Même résolution qu'en 14a, avec $d+1$ inconnues : exprimer chaque $x_i$ en fonction de $x_d$.

> [!INDICATION]
> b) et c) Tester le critère de a). Pour $-1$ : séparer les termes d'indice pair et impair. Pour $|\lambda| > 1$ : inégalité triangulaire, puis majorer $|\lambda|^k$ par $|\lambda|^d$.

#### Solution

**a)** Soit $\lambda \in \mathbb{R}$ et $X = \begin{pmatrix} x_0 \\ \vdots \\ x_d \end{pmatrix}$. On a

$$AX = \lambda X \iff \begin{cases} \displaystyle\sum_{k=0}^{d} a_k x_k = \lambda x_0 \\ x_{i-1} = \lambda x_i \quad \text{pour tout } i \in [\![1,d]\!] \end{cases}$$

Les $d$ dernières équations équivalent à $x_i = \lambda^{d-i} x_d$ pour tout $i \in [\![0,d]\!]$. En reportant dans la première et en posant $j = d-k$ :

$$AX = \lambda X \iff X = x_d \begin{pmatrix} \lambda^d \\ \vdots \\ \lambda \\ 1 \end{pmatrix} \ \text{ et } \ x_d\left(\lambda^{d+1} - \sum_{j=0}^{d} a_{d-j}\lambda^j\right) = 0$$

- Si $\lambda^{d+1} \neq \displaystyle\sum_{k=0}^{d} a_{d-k}\lambda^k$, alors $x_d = 0$ et $X = 0$ : $\lambda \notin \mathrm{Sp}(A)$.
- Si $\lambda^{d+1} = \displaystyle\sum_{k=0}^{d} a_{d-k}\lambda^k$, l'ensemble des solutions est la droite engendrée par le vecteur non nul $\begin{pmatrix} \lambda^d \\ \vdots \\ \lambda \\ 1 \end{pmatrix}$ : $\lambda \in \mathrm{Sp}(A)$.

**Donc $\lambda \in \mathrm{Sp}(A)$ si et seulement si $\lambda^{d+1} = \displaystyle\sum_{k=0}^{d} a_{d-k}\lambda^k$, et chaque sous-espace propre est de dimension 1.**

**b)** $\displaystyle\sum_{k=0}^{d} a_{d-k}\,1^k = \sum_{k=0}^{d} a_k = 1 = 1^{d+1}$ : **1 est valeur propre de $A$**. D'après a), le sous-espace propre associé est engendré par la colonne dont tous les coefficients valent 1 ; la somme des composantes de $c$ fois cette colonne vaut $c(d+1)$, donc $c = 1$ :

$$\boxed{V = \begin{pmatrix} 1 \\ \vdots \\ 1 \end{pmatrix}}$$

**c)** Posons $S = \displaystyle\sum_{k=0}^{d} a_{d-k}(-1)^k = P - Q$, où $P$ est la somme des $a_{d-k}$ pour $k$ pair et $Q$ celle pour $k$ impair. On a $P \ge a_d > 0$, $Q \ge a_{d-1} > 0$ (car $d \ge 1$) et $P + Q = 1$, donc $-1 = -(P+Q) < P - Q < P + Q = 1$. Ainsi $|S| < 1$ alors que $\left|(-1)^{d+1}\right| = 1$ : l'égalité de a) est fausse pour $\lambda = -1$, donc **$-1 \notin \mathrm{Sp}(A)$**.

Soit $\lambda$ tel que $|\lambda| > 1$ et supposons $\lambda \in \mathrm{Sp}(A)$. Par a) et l'inégalité triangulaire, puisque $|\lambda|^k \le |\lambda|^d$ pour $k \le d$ :

$$|\lambda|^{d+1} = \left|\sum_{k=0}^{d} a_{d-k}\lambda^k\right| \le \sum_{k=0}^{d} a_{d-k}|\lambda|^k \le |\lambda|^d \sum_{k=0}^{d} a_{d-k} = |\lambda|^d$$

En divisant par $|\lambda|^d > 0$, on obtient $|\lambda| \le 1$ : contradiction. **Si $|\lambda| > 1$, alors $\lambda \notin \mathrm{Sp}(A)$.**

> [!PIEGE]
> Le déterminant d'une matrice d'ordre $d+1$ et le polynôme caractéristique sont hors programme en voie économique : on détermine le spectre en résolvant $AX = \lambda X$. L'inégalité stricte $|S| < 1$ utilise $a_k > 0$ pour **tout** $k$ et $d \ge 1$.

### Q16

> [!INDICATION]
> a) Calculer les composantes de $AW$, puis utiliser $b_0 = 1$ et la relation $b_j = a_j + b_{j+1}$.

> [!INDICATION]
> b) et c) Écrire la condition d'appartenance à $H$ : c'est une équation du premier degré en $s$. Ensuite décomposer $U_0 = sV + (U_0 - sV)$ et se souvenir que $V$ est un vecteur propre pour la valeur propre 1.

#### Solution

**a)** Soit $W \in H$. On a $AW = \begin{pmatrix} w'_0 \\ \vdots \\ w'_d \end{pmatrix}$ avec $w'_0 = \displaystyle\sum_{k=0}^{d} a_k w_k$ et $w'_k = w_{k-1}$ pour $k \in [\![1,d]\!]$. Comme $b_0 = 1$, $b_d = a_d$ et $b_j = a_j + b_{j+1}$ pour $j \in [\![0,d-1]\!]$ :

$$\sum_{k=0}^{d} b_k w'_k = \sum_{k=0}^{d} a_k w_k + \sum_{j=0}^{d-1} b_{j+1} w_j = \sum_{j=0}^{d-1} (a_j + b_{j+1}) w_j + a_d w_d = \sum_{j=0}^{d} b_j w_j = 0$$

Donc **$AW \in H$**.

**b)** $U_0 - sV = \begin{pmatrix} 1-s \\ -s \\ \vdots \\ -s \end{pmatrix}$, donc

$$U_0 - sV \in H \iff b_0(1-s) - s\sum_{k=1}^{d} b_k = 0 \iff s \sum_{k=0}^{d} b_k = b_0 = 1$$

Comme $\displaystyle\sum_{k=0}^{d} b_k > 0$, il existe un unique tel réel. De plus $\displaystyle\sum_{k=0}^{d} b_k = \sum_{k=0}^{d}\sum_{i=k}^{d} a_i = \sum_{i=0}^{d} (i+1)a_i$, d'où

$$\boxed{s = \frac{1}{\displaystyle\sum_{k=0}^{d} b_k} = \frac{1}{\displaystyle\sum_{i=0}^{d} (i+1)a_i}}$$

(Dans l'exemple de la question 14 : $\frac{1}{6} + 2 \times \frac{2}{3} + 3 \times \frac{1}{6} = 2$ et $s = \frac{1}{2} = s_1$.)

**c)** Posons $W = U_0 - sV \in H$. Comme $AV = V$, $A^nV = V$ pour tout $n$, et $LV = \displaystyle\sum_{k=0}^{d} a_k = 1$. D'après la question 13b :

$$z_{n+1} = LA^nU_0 = s\,LA^nV + LA^nW = s + LA^nW$$

Or $LA^nW \to 0$ (admis), donc **$\displaystyle\lim_{n \to +\infty} z_n = s$**.

> [!METHODE]
> Un résultat général se contrôle sur le cas particulier déjà traité : la formule de $s$ doit redonner $s_1 = \frac{1}{2}$ pour les données de la question 14.

### Q17

> [!INDICATION]
> Regarder d'abord la limite de $z_n$ sous chaque hypothèse (condition nécessaire de convergence), puis utiliser la majoration géométrique de la question 12b. Pour l'interprétation : que compte la somme des $z_n$ ?

#### Solution

- Sous $(H_1)$ : pour $n \ge N$, $0 \le z_n \le M\theta^n$ (question 12b) avec $\theta \in ]0,1[$. La série géométrique $\sum \theta^n$ converge ; par comparaison de séries à termes positifs, $\sum z_n$ converge.
- Sous $(H_2)$ : $z_n \to +\infty$, la série diverge grossièrement.
- Sous $(H_3)$ : $z_n \to s > 0$ (question 16), le terme général ne tend pas vers 0 : la série diverge grossièrement.

**La série $\sum z_n$ converge sous la seule hypothèse $(H_1)$.**

*Interprétation.* $z_n$ est le nombre moyen d'individus infectés le jour $n$ ; la somme $\displaystyle\sum_{n=0}^{+\infty} z_n$ s'interprète comme le nombre moyen total d'individus infectés pendant toute la durée de la contamination. Le produit $r_n\alpha$ est le nombre moyen de personnes qu'un individu infecté contamine. S'il reste, à partir d'un certain jour, inférieur à une constante $\rho < 1$ (hypothèse $(H_1)$), le virus n'atteint en moyenne qu'un nombre fini d'individus ; de plus $z_n \to 0$ et, d'après la question 11b, la contamination s'éteint presque sûrement au bout d'un nombre fini de jours. Si ce produit vaut 1 $(H_3)$ ou reste supérieur à une constante $\rho > 1$ $(H_2)$, le nombre moyen de contaminations journalières se stabilise à un niveau strictement positif ou tend vers $+\infty$, et le nombre moyen total d'individus infectés est infini.

> [!PIEGE]
> $z_n \to 0$ ne suffit pas à faire converger une série : sous $(H_1)$, c'est la majoration par une suite géométrique qui conclut, pas la seule limite nulle.

## Bilan

- **Méthodes à retenir** : conditionner par la valeur du paramètre aléatoire (probabilités totales, puis théorème de transfert) ; intégrer par parties sur un segment avant de passer à la limite ; théorème de la limite monotone pour les réunions croissantes et les intersections décroissantes ; ramener une récurrence linéaire d'ordre $d+1$ à $U_{n+1} = AU_n$ ; trouver un spectre en résolvant $AX = \lambda X$.
- **Résultats du problème** : $\mathbb{P}([Z=k]) = E(f_k(Y))$ et $E(Z) = E(g(Y))$ ; $z_{n+1} = r_n \sum_{k=0}^{\min(n,d)} \alpha_k z_{n-k}$ ; extinction presque sûre dès que $z_n \to 0$ ; $z_n \to 0$ sous $(H_1)$, $z_n \to +\infty$ sous $(H_2)$, $z_n \to s = \dfrac{1}{\sum_{i=0}^{d}(i+1)a_i}$ sous $(H_3)$.
- **Prérequis à revoir** : lois géométrique, de Poisson, uniforme et exponentielle (espérances comprises) ; théorème de transfert ; séries géométriques et critères de comparaison ; convergence en loi ; valeurs propres et sous-espaces propres ; boucles `for` et `while` en Scilab.
- **Questions transposables** : simulation d'une loi géométrique (1), intégrales $\int_0^{+\infty} \frac{x^k}{k!}\mathrm{e}^{-x}\,dx$ (5b), probabilité d'une intersection d'événements presque sûrs à la limite (9), majoration géométrique d'une suite récurrente (12), matrice compagnon d'une récurrence linéaire (13 à 15).
