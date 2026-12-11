"""Fonctions de tracé fournies pour les TP.

Pas besoin de lire ce fichier pour faire les exercices : chaque fonction
prend les données ou le modèle entraîné et produit une figure.
"""

import time

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import ConnectionPatch, Ellipse

BLEU, ROUGE, VERT, ORANGE = "#2A78D6", "#C61748", "#1BAF7A", "#EDA100"
TEXTE, GRIS, GRILLE = "#52514E", "#A3A29C", "#E6E5E1"
COULEURS = [BLEU, ROUGE, VERT, ORANGE]
FONDS = ["#d6e6f8", "#f6d3dd", "#cdeee1", "#fbe8bd"]
MARQUEURS = "o^sD"


def style():
    """Un style sobre et lisible pour toutes les figures du TP."""
    plt.rcParams.update({
        "figure.figsize": (6, 3.6), "figure.dpi": 100,
        "font.size": 10, "axes.titlesize": 11, "axes.labelsize": 10,
        "axes.prop_cycle": plt.cycler(color=COULEURS),
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.edgecolor": GRIS, "axes.labelcolor": TEXTE, "axes.titlecolor": TEXTE,
        "axes.grid": True, "axes.axisbelow": True, "grid.color": GRILLE,
        "xtick.color": TEXTE, "ytick.color": TEXTE,
        "lines.linewidth": 2, "legend.frameon": False,
    })


def points(X, y, ax=None, noms=None, s=16):
    """Nuage de points, une couleur et un marqueur par classe."""
    ax = ax or plt.gca()
    X, y = np.asarray(X), np.asarray(y)
    for k, c in enumerate(np.unique(y)):
        ax.scatter(X[y == c, 0], X[y == c, 1], color=COULEURS[k], marker=MARQUEURS[k], s=s,
                   linewidths=0, zorder=3, label=None if noms is None else noms[k])
    if noms is not None:
        ax.legend()
    return ax


def _cadre(ax):
    ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    for sp in ax.spines.values():
        sp.set_visible(True); sp.set_color(GRIS)


def frontiere(modele, X, y, ax=None, titre=None, proba=False, axes=False):
    """Régions prédites par le modèle (ou probabilité de la 2e classe), frontière, données."""
    ax = ax or plt.gca()
    X, y = np.asarray(X), np.asarray(y)
    classes = np.unique(y)
    x0, x1 = X[:, 0].min() - .5, X[:, 0].max() + .5
    y0, y1 = X[:, 1].min() - .5, X[:, 1].max() + .5
    xx, yy = np.meshgrid(np.linspace(x0, x1, 300), np.linspace(y0, y1, 300))
    G = np.c_[xx.ravel(), yy.ravel()]
    if proba:
        P = modele.predict_proba(G)[:, 1].reshape(xx.shape)
        ax.contourf(xx, yy, P, levels=np.linspace(0, 1, 11), cmap="RdBu_r", alpha=.35)
        ax.contour(xx, yy, P, levels=[.5], colors=TEXTE, linewidths=1.5)
    else:
        Z = np.searchsorted(classes, modele.predict(G)).reshape(xx.shape)
        niveaux = np.arange(len(classes) + 1) - .5
        ax.contourf(xx, yy, Z, levels=niveaux, colors=FONDS[:len(classes)])
        ax.contour(xx, yy, Z, levels=niveaux[1:-1], colors=TEXTE, linewidths=1.5)
    points(X, y, ax=ax)
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1)
    if not axes:
        _cadre(ax)
    if titre:
        ax.set_title(titre)
    return ax


def residus(x, y, y_pred, ax=None):
    """Données, droite ajustée, et les écarts verticaux que les moindres carrés minimisent."""
    ax = ax or plt.gca()
    x, y, y_pred = map(np.ravel, (x, y, y_pred))
    o = np.argsort(x)
    ax.vlines(x, np.minimum(y, y_pred), np.maximum(y, y_pred), color=ROUGE, lw=1, alpha=.7,
              label="résidus")
    ax.scatter(x, y, s=16, color=TEXTE, zorder=3, label="données")
    ax.plot(x[o], y_pred[o], color=BLEU, label="modèle")
    ax.legend(loc="upper left")
    ax.set_xlabel("x"); ax.set_ylabel("y")
    return ax


def coefficients(noms, coefs, ax=None, titre="Coefficients du modèle"):
    """Barres horizontales triées : le signe et la force de l'effet de chaque variable."""
    ax = ax or plt.gca()
    noms, coefs = np.asarray(noms), np.asarray(coefs)
    o = np.argsort(np.abs(coefs))
    ax.barh(noms[o], coefs[o], color=[ROUGE if c > 0 else BLEU for c in coefs[o]])
    ax.axvline(0, color=GRIS, lw=1)
    ax.set_title(titre)
    ax.grid(axis="y", visible=False)
    return ax


def perceptron_etapes(X, y, historique, etapes):
    """La frontière du perceptron à quelques itérations, points mal classés entourés."""
    X, y = np.asarray(X), np.asarray(y)
    fig, axes = plt.subplots(1, len(etapes), figsize=(2.8 * len(etapes), 2.8))
    x0, x1 = X[:, 0].min() - .5, X[:, 0].max() + .5
    y0, y1 = X[:, 1].min() - .5, X[:, 1].max() + .5
    xx = np.linspace(x0, x1, 2)
    for ax, t in zip(axes, etapes):
        w, theta = historique[t]
        points(X, y, ax=ax, s=10)
        mal = np.sign(X @ w + theta) != y
        if abs(w[1]) > 1e-12:
            ax.plot(xx, -(w[0] * xx + theta) / w[1], color=TEXTE)
        ax.scatter(X[mal, 0], X[mal, 1], s=55, facecolors="none", edgecolors=TEXTE, lw=1, zorder=4)
        nb = int(mal.sum())
        ax.set_xlim(x0, x1); ax.set_ylim(y0, y1)
        _cadre(ax)
        ax.set_title(f"itération {t} : {nb} erreur{'s' if nb > 1 else ''}")
    fig.tight_layout()
    return fig


def ellipses(X, y, ax=None, commune=True):
    """Niveaux (1 et 2 écarts-types) des gaussiennes estimées sur chaque classe.
    commune=True : même covariance pour toutes les classes (LDA) ; False : une par classe (QDA)."""
    ax = ax or plt.gca()
    X, y = np.asarray(X), np.asarray(y)
    lim = ax.get_xlim(), ax.get_ylim()
    classes = np.unique(y)
    centres = [X[y == c].mean(0) for c in classes]
    covs = [np.cov(X[y == c].T) for c in classes]
    if commune:
        poids = [np.sum(y == c) - 1 for c in classes]
        covs = [sum(p * S for p, S in zip(poids, covs)) / sum(poids)] * len(classes)
    for k, (m, S) in enumerate(zip(centres, covs)):
        val, vec = np.linalg.eigh(S)
        angle = np.degrees(np.arctan2(vec[1, 1], vec[0, 1]))
        for r in (1, 2):
            ax.add_patch(Ellipse(m, 2 * r * np.sqrt(val[1]), 2 * r * np.sqrt(val[0]), angle=angle,
                                 fill=False, color=COULEURS[k], lw=1.2, zorder=4))
    ax.set_xlim(lim[0]); ax.set_ylim(lim[1])
    return ax


def complexite(valeurs, err_train, err_test, modeles, X, y, etiquette="complexité",
               inverse=False, log=False):
    """Erreurs d'apprentissage et de test en fonction d'un hyperparamètre,
    avec en miniature la frontière de trois modèles : sous-apprentissage,
    meilleur compromis, sur-apprentissage.
    inverse=True quand la complexité décroît avec l'hyperparamètre (k du kNN)."""
    valeurs, err_train, err_test = map(np.asarray, (valeurs, err_train, err_test))
    best = int(np.argmin(err_test))
    choix = [len(valeurs) - 1, best, 0] if inverse else [0, best, len(valeurs) - 1]
    noms = ["sous-apprentissage", "meilleur compromis", "sur-apprentissage"]
    fig = plt.figure(figsize=(11, 3.6))
    ax = fig.add_axes([0.27, 0.16, 0.46, 0.76])
    ax.plot(valeurs, err_train, "o--", ms=3, mfc="white", label="apprentissage")
    ax.plot(valeurs, err_test, "s-", ms=3, mfc="white", label="test")
    if log:
        ax.set_xscale("log")
    if inverse:
        ax.invert_xaxis()
    ax.set_xlabel(f"{etiquette} (complexité croissante →)")
    ax.set_ylabel("taux d'erreur")
    ax.set_ylim(bottom=min(0, err_train.min()), top=max(err_test.max(), err_train.max()) * 1.6)
    ax.legend(loc="lower left")
    cadres = [[0.01, 0.3, 0.2, 0.5], [0.42, 0.5, 0.15, 0.32], [0.79, 0.3, 0.2, 0.5]]
    ancres = [(1, .4), (.5, 0), (0, .4)]
    for i, nom, cadre, ancre in zip(choix, noms, cadres, ancres):
        sub = fig.add_axes(cadre)
        frontiere(modeles[i], X, y, ax=sub)
        sub.set_title(f"{nom}\n{etiquette} = {valeurs[i]}", fontsize=9,
                      color=TEXTE if i == best else GRIS)
        fig.add_artist(ConnectionPatch(ancre, (valeurs[i], err_test[i]), "axes fraction", "data",
                                       axesA=sub, axesB=ax, color=GRIS, lw=.8, ls=":"))
        ax.plot(valeurs[i], err_test[i], "s", color=ROUGE, ms=7, zorder=4)
    return fig


def confusion(y_vrai, y_pred, noms=("négatif", "positif"), ax=None):
    """Matrice de confusion : comptes et nature de chaque case, erreurs en rose.
    noms = (classe 0, classe 1) ; la classe 1 est le « positif », le cas à détecter."""
    from sklearn.metrics import confusion_matrix
    ax = ax or plt.gca()
    M = confusion_matrix(y_vrai, y_pred, labels=[1, 0])
    nature = [["vrais positifs", "faux négatifs"], ["faux positifs", "vrais négatifs"]]
    for i in range(2):
        for j in range(2):
            ax.add_patch(plt.Rectangle((j, 1 - i), 1, 1, color="#cdeee1" if i == j else "#f6d3dd",
                                       ec="white", lw=3))
            ax.text(j + .5, 1.58 - i, M[i, j], ha="center", va="center", fontsize=18,
                    weight="bold", color=TEXTE)
            ax.text(j + .5, 1.25 - i, nature[i][j], ha="center", va="center", fontsize=9, color=GRIS)
    ax.set_xlim(0, 2); ax.set_ylim(0, 2)
    ax.set_xticks([.5, 1.5], [f"prédit {noms[1]}", f"prédit {noms[0]}"])
    ax.set_yticks([1.5, .5], [f"vrai {noms[1]}", f"vrai {noms[0]}"])
    ax.tick_params(length=0); ax.grid(False)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.set_aspect("equal")
    return ax


def roc(y_vrai, proba, seuils=(0.2, 0.5, 0.8), ax=None):
    """Courbe ROC, avec la position de quelques seuils de décision."""
    from sklearn.metrics import roc_auc_score, roc_curve
    ax = ax or plt.gca()
    fpr, tpr, thr = roc_curve(y_vrai, proba)
    ax.plot(fpr, tpr, color=BLEU, label=f"AUC = {roc_auc_score(y_vrai, proba):.3f}")
    ax.plot([0, 1], [0, 1], ls="--", color=GRIS, lw=1, label="hasard")
    for j, s in enumerate(seuils):
        k = np.argmin(np.abs(thr - s))
        ax.plot(fpr[k], tpr[k], "o", color=ROUGE, zorder=4)
        ax.annotate(f"seuil {s}", (fpr[k], tpr[k]), xytext=(40, -25 - 22 * j),
                    textcoords="offset points", fontsize=9, color=ROUGE,
                    arrowprops=dict(arrowstyle="-", color=ROUGE, lw=.6))
    ax.set_xlabel("taux de faux positifs"); ax.set_ylabel("taux de vrais positifs (rappel)")
    ax.legend(loc="lower right")
    ax.set_aspect("equal")
    return ax


def erreurs_images(images, vrais, preds, n=8):
    """Les premières images mal classées, avec la prédiction et la vraie valeur."""
    vrais, preds = np.asarray(vrais), np.asarray(preds)
    mal = np.flatnonzero(vrais != preds)[:n]
    fig, axes = plt.subplots(1, len(mal), figsize=(1.3 * len(mal), 1.9))
    for ax, i in zip(np.atleast_1d(axes), mal):
        ax.imshow(images[i], cmap="gray_r")
        ax.set_title(f"prédit {preds[i]}\nvrai {vrais[i]}", fontsize=10, color=ROUGE)
        ax.axis("off")
    return fig


def mots_importants(mots, coefs, n=8, classes=("normal", "spam"), ax=None):
    """Les mots qui poussent le plus vers chaque classe (coefficients d'un modèle linéaire)."""
    ax = ax or plt.figure(figsize=(6, 4.2)).gca()
    mots, coefs = np.asarray(mots), np.asarray(coefs)
    o = np.argsort(coefs)
    idx = np.r_[o[:n], o[-n:]]
    ax.barh(range(2 * n), coefs[idx], color=[BLEU] * n + [ROUGE] * n)
    ax.set_yticks(range(2 * n), mots[idx])
    ax.axvline(0, color=GRIS, lw=1)
    ax.text(0.02, 0.98, f"← {classes[0]}", transform=ax.transAxes, color=BLEU, va="top")
    ax.text(0.98, 0.02, f"{classes[1]} →", transform=ax.transAxes, color=ROUGE, ha="right")
    ax.grid(axis="y", visible=False)
    return ax


def vitesse(tailles=(10**2, 10**3, 10**4, 10**5, 10**6)):
    """Temps d'une somme de carrés : boucle Python contre NumPy, pour plusieurs tailles."""
    t_boucle, t_numpy = [], []
    for n in tailles:
        a = np.random.rand(n)
        t0 = time.perf_counter(); sum(v * v for v in a)
        t1 = time.perf_counter(); np.sum(a ** 2)
        t2 = time.perf_counter()
        t_boucle.append(t1 - t0); t_numpy.append(t2 - t1)
    ax = plt.figure(figsize=(5, 3.4)).gca()
    ax.loglog(tailles, t_boucle, "o-", label="boucle Python")
    ax.loglog(tailles, t_numpy, "s-", label="NumPy")
    ax.text(tailles[-1], t_boucle[-1], f"  x{t_boucle[-1] / t_numpy[-1]:.0f}", color=TEXTE,
            va="center")
    ax.set_xlabel("taille du tableau"); ax.set_ylabel("temps (s)")
    ax.legend(); ax.set_title("Somme des carrés")
    return ax
