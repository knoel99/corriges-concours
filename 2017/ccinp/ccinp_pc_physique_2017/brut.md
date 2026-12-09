# CCINP PC — Physique 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière PC, session 2017 : code PCPH003, mercredi 3 mai 2017, 8 h – 12 h (durée 4 h), sujet « d'après documents fournis » (pied de page de l'Imprimerie nationale, réf. 17 1184).

**Limite de la source, majeure.** Le fichier source `data/sources/annales/ccinp_pc_physique_2017/sujet.txt` (14 014 octets, 480 lignes, lu en entier) est une extraction textuelle corrompue du PDF : toute la couche de prose — titre du problème, découpage en parties, énoncés et numérotation des questions, données chiffrées, légendes des figures — a été perdue (polices à encodage personnalisé sans table de transcodage). Ne sont lisibles que l'en-tête (« SESSION 2017 », « PCPH003 », « EPREUVE SPECIFIQUE - FILIERE PC », « PHYSIQUE », « Mercredi 3 mai : 8 h - 12 h »), le N.B. de rédaction, le pied de page et les symboles mathématiques (lettres grecques et opérateurs, parenthèses vidées de leurs lettres latines). Le PDF source (`sujet.pdf`) n'est pas lisible en lecture textuelle (fichier binaire). **Aucun numéro de question ni aucun énoncé n'est récupérable.**

Les seuls fragments lisibles situent le sujet dans le registre de la **propagation des ondes dans un fluide réel, au voisinage d'un état d'équilibre** (acoustique avec effets visqueux et thermiques). On relève notamment, dans l'ordre du texte :

- le tenseur des contraintes d'un fluide visqueux $\Sigma = -p\,\mathrm{I} + \eta(\ldots)$ et l'équation de Navier-Stokes

$$
\rho\left(\frac{\partial\vec{v}}{\partial t} + (\vec{v}\cdot\nabla)\vec{v}\right) = -\nabla p + \eta\,\Delta\vec{v}
$$

- la linéarisation acoustique $\rho(M,t) = \rho_0 + \rho'(M,t)$, $p = p_0 + p'$, avec $\rho_0 \gg \rho'$, et la compressibilité isentropique

$$
\chi = \frac{1}{\rho}\left(\frac{\partial\rho}{\partial p}\right)_S
$$

$$
\frac{1}{c^2} = \rho\,\chi
$$

- le régime harmonique complexe $\mathrm{Re}[\,\underline{P}\,e^{i\omega t}\,]$ et l'onde plane $e^{i(\omega t - kx)}$, avec les règles de correspondance $\partial/\partial t \to i\omega$, $\nabla \to -ik\,\vec{u_x}$, $\Delta \to -k^2$, et les relations $\omega = 2\pi f$, $k = 2\pi/\lambda$, $c = \omega/k$ et $c = \lambda f$ ;
- la viscosité cinématique $\nu = \eta/\rho$, une profondeur de pénétration visqueuse de la forme $\delta^2 = \eta/(\pi\rho f)$ et un nombre d'onde de cisaillement $k = (1-i)\sqrt{\pi\rho f/\eta}$ ;
- une relation de dispersion à quatre racines $\lambda_\alpha, \lambda_\beta, \lambda_\gamma, \lambda_\delta$ (complexes conjuguées deux à deux), issue d'un déterminant dont la matrice est illisible ;
- un coefficient d'atténuation de la forme $\alpha \approx \eta\,\omega^2/(2\rho c^3)$ (atténuation de Stokes).

L'inventaire détaillé des fragments, avec le rappel de cours correspondant à chacun, figure dans le corrigé guidé.

## Bilan

- **Couvert ici** : l'identité de l'épreuve (concours CCINP, filière PC, session 2017, PCPH003, mercredi 3 mai 2017, 8 h – 12 h) et le domaine général du problème, lus dans l'en-tête et les fragments mathématiques de la source.
- **Non couvert, et volontairement non reconstitué** : conformément à la règle « n'invente rien », aucune question (numérotation, énoncé, données chiffrées, figure) n'a été inventée. Le corrigé question par question (`### Q<n>` puis `#### Solution`) ne peut pas être produit à partir de cette extraction corrompue sans fabrication : aucune section de ce type n'est donc ouverte dans ce brut, et cette limite est documentée dans la revue.
- **Pour produire le corrigé complet** : il faut une extraction lisible de l'énoncé (réextraction du PDF avec tables de transcodage, ou OCR, ou transcription du sujet). Le corrigé pourra alors être rédigé dans la numérotation exacte du sujet, question par question.
