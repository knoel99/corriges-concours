# BCE B/L — Mathématiques B/L (ESSEC-HEC) 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de **Mathématiques B/L** de la **Banque commune d'épreuves (BCE)**, session **2025**, filière **B/L** (voie littéraire), sujet conçu par **ESSEC Business School – HEC Paris**, programme de mathématiques de la filière B/L (programme ENS B/L). Code sujet **284**, énoncé de **5 pages**, publié en avril 2025 (`2025-04/284.pdf` sur concours-bce.com/annales), « IMPRIMERIE NATIONALE – 25 1178 – D'après documents fournis ».

Ce guide accompagne le corrigé brut. Son mode d'emploi habituel est : chercher seul sur le sujet, lire une indication en cas de blocage, réessayer, puis seulement lire la solution. **Ici, aucune solution question par question n'est fournie** : la raison en est donnée dans la section suivante, et elle tient à la source, pas à la matière.

## Limite de la source et conduite à tenir

Dans le dépôt, le fichier texte du sujet (`data/sources/annales/bce_b-l_mathematiques-b-l-essec-hec_2025/sujet.txt`, 206 octets) ne contient que la page de garde et la pagination :

```text
Code sujet : 284
Pages 1/5 à 5/5 (« Tournez la page S.V.P. »)
IMPRIMERIE NATIONALE – 25 1178 – D'après documents fournis
```

(sauts de page du fichier d'origine remplacés par des fins de ligne). Le PDF associé (`sujet.pdf`, 2,3 Mo) est un **scan de 5 pages dont chaque page est une image pleine page, sans couche de texte** : les outils de lecture de texte ne peuvent pas en transcrire le corps. Aucun énoncé, aucune question numérotée, aucune donnée numérique ni figure n'est lisible.

> [!INDICATION]
> Une transcription lisible de l'énoncé (fichier `sujet.md`, ou OCR du PDF `284.pdf`) est le prérequis absolu : c'est elle qui fait foi pour la numérotation des questions, jamais une reconstruction de mémoire.

> [!INDICATION]
> Ne jamais inventer une question, une donnée numérique ou une figure illisible : un champ illisible vaut « ? », et la limite est consignée dans la revue.

> [!PIEGE]
> Ne pas confondre cette épreuve avec les épreuves de mathématiques des voies ECG/ECT de la même banque (codes 282 à 298) : la filière B/L a son propre programme (programme ENS B/L) et sa propre épreuve (code 284).

> [!METHODE]
> Dès qu'une transcription lisible est disponible : lire l'intégralité des 5 pages avant de commencer, noter la numérotation exacte des questions, repérer les questions indépendantes et les chaînes de questions, et traiter d'abord les questions courtes.

## Rappels de cours — programme de mathématiques de la filière B/L

Ces rappels portent sur le programme de l'épreuve, indépendamment de l'énoncé illisible ; ils préparent la rédaction du corrigé question par question.

### Analyse

**Suites.** Toute suite monotone est convergente ; si $(u_n)$ est croissante et non majorée, alors $u_n \to +\infty$. Deux suites équivalentes ($u_n \sim v_n$) ont même limite finie ou infinie.

**Séries à termes positifs.** Si $0 \le u_n \le v_n$ et $\sum v_n$ converge, alors $\sum u_n$ converge. Critère de Riemann :

$$\int_1^{+\infty} \frac{dt}{t^{\alpha}} \text{ converge si et seulement si } \alpha > 1$$

**Intégration sur un segment.** Formule fondamentale :

$$\int_a^b f'(t)\,dt = f(b) - f(a)$$

Intégration par parties :

$$\int_a^b u(t)v'(t)\,dt = \bigl[u(t)v(t)\bigr]_a^b - \int_a^b u'(t)v(t)\,dt$$

Changement de variable $t = \varphi(x)$ avec $\varphi$ de classe $C^1$ :

$$\int_{\varphi(a)}^{\varphi(b)} f(t)\,dt = \int_a^b f(\varphi(x))\,\varphi'(x)\,dx$$

**Intégrales généralisées.** Convergence par comparaison au voisinage d'une borne (critères de Riemann) ; valeur usuelle :

$$\int_0^1 t^{\alpha}\,dt = \frac{1}{\alpha+1} \quad (\alpha > -1)$$

**Développements usuels.** Formule de Taylor-Young à l'ordre $n$ en $a$ :

$$f(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}(x-a)^k + o\bigl((x-a)^n\bigr)$$

### Algèbre linéaire

**Espaces vectoriels de dimension finie.** Si $f : E \to F$ est linéaire et $\dim E$ finie :

$$\dim E = \dim \ker f + \dim \operatorname{Im} f$$

**Matrices.** Une matrice carrée $A$ est inversible si et seulement si $\det A \neq 0$. Exemple de matrice $2 \times 2$ :

$$A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$$

$$\det A = ad - bc$$

**Réduction.** Valeurs propres : $\lambda \in \mathbb{R}$ (ou $\mathbb{C}$) tel que $\ker(A - \lambda I) \neq \{0\}$. Une matrice est diagonalisable si et seulement si la somme des dimensions des sous-espaces propres égale la dimension de l'espace ; polynôme scindé à racines simples pour la diagonalisabilité en dimension finie (critère suffisant usuel).

### Probabilités

**Lois usuelles discrètes.** Loi de Poisson de paramètre $\lambda > 0$, pour $k \in \mathbb{N}$ :

$$\mathbb{P}(X = k) = e^{-\lambda}\frac{\lambda^k}{k!}$$

Loi binomiale $\mathcal{B}(n, p)$ : $\mathbb{P}(X=k) = \binom{n}{k} p^k (1-p)^{n-k}$.

**Variables à densité.** Si $X$ admet une densité $f$ :

$$\mathbb{P}(X \in I) = \int_I f(x)\,dx$$

Loi normale centrée réduite :

$$f(x) = \frac{1}{\sqrt{2\pi}}\,e^{-x^2/2}$$

**Espérance et variance.** Pour une variable à densité :

$$\mathbb{E}(X) = \int_{\mathbb{R}} x f(x)\,dx$$

$$\mathbb{V}(X) = \mathbb{E}\bigl(X^2\bigr) - \bigl(\mathbb{E}(X)\bigr)^2$$

**Inégalités et théorèmes limites.** Inégalité de Markov (pour $X \ge 0$) :

$$\mathbb{P}(X \ge a) \le \frac{\mathbb{E}(X)}{a}$$

Inégalité de Bienaymé-Tchebychev :

$$\mathbb{P}\bigl(|X - \mathbb{E}(X)| \ge \varepsilon\bigr) \le \frac{\mathbb{V}(X)}{\varepsilon^2}$$

Loi faible des grands nombres : pour $(X_n)$ i.i.d. d'espérance $\mu$ et de variance $\sigma^2$, avec $S_n = X_1 + \dots + X_n$ :

$$\frac{S_n}{n} \xrightarrow{\mathbb{P}} \mu$$

Théorème central limite :

$$\frac{S_n - n\mu}{\sigma\sqrt{n}} \xrightarrow{\mathcal{L}} \mathcal{N}(0, 1)$$

## Bilan

- **Méthode à retenir** : la production d'un corrigé question par question exige une transcription lisible de l'énoncé ; sans elle, on documente la limite au lieu d'inventer (règle « n'invente rien », appliquée ici à l'ensemble du sujet, pas seulement aux figures).
- **Prérequis à revoir** (programme B/L) : suites et séries, intégration sur un segment et intégrales généralisées, rang et réduction des endomorphismes, lois usuelles et théorèmes limites — rappels donnés ci-dessus.
- **Questions transposables** : aucune, l'énoncé n'ayant pas été lu ; les corrigés des sessions voisines de la même épreuve (par exemple la session 2026, dont le texte est lisible) montrent la structure attendue d'un brut et d'un guidé pour cette épreuve.
- **Limites** : numérotation et texte des questions, données numériques, figures et modalités exactes non lus ; détaillés dans la revue. Pour terminer ce corrigé, fournir une transcription du PDF `284.pdf` (sujet.md ou OCR) : le brut et le guidé seront alors rédigés dans la numérotation exacte du sujet, avec `### Q<n>`, `#### Solution`, indications graduées et rappels de cours par question.
