# École polytechnique — Mécanique (Paris, 3e série) 1855 · Corrigé brut

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | xhigh · ultrafast | 04/12/2026 | — |

## Équilibre sur le plan incliné

Soit $\alpha$ l’angle du plan avec l’horizontale, $0\le\alpha<90^\circ$, et $P=mg$ le poids. Pour que le corps reste au repos, les projections normale et tangentielle de la réaction du plan doivent être
$$N=P\cos\alpha,\qquad T=P\sin\alpha,$$
le frottement étant dirigé vers le haut de la pente lorsque $\alpha>0$. Si $\mu$ désigne le coefficient de frottement statique, l’adhérence réclame $|T|\le\mu N$. On trouve la condition de non-glissement
$$\boxed{\tan\alpha\le\mu,\qquad\text{soit}\qquad \alpha\le\varphi=\arctan\mu.}$$
En deçà de cet angle de frottement, le contact fournit juste $P\sin\alpha$. À l’angle limite, $T=\mu N$. Au-delà, aucune réaction admissible ne peut équilibrer le poids et le corps tend à descendre. Sur un plan horizontal, $T=0$, quel que soit le coefficient.

Pour un solide étendu, la résultante de contact doit en outre équilibrer le moment du poids. Elle est verticale, de norme $P$, et sa droite d’action doit passer par le centre de gravité. La verticale de ce centre doit donc rencontrer le polygone de sustentation, c’est-à-dire l’enveloppe convexe de la zone d’appui. Sur sa frontière, le solide est à la limite du basculement. Pour un bloc à base plane, **l’équilibre exige conjointement une adhérence suffisante et un appui qui permette d’équilibrer le moment du poids**.
