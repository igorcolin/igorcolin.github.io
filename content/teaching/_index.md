---
title: Teaching
summary: My courses and lab sessions
type: landing

cascade:
  - _target:
      kind: page
    params:
      show_breadcrumb: true

sections:
  - block: markdown
    content:
      text: |-
        ## Sequential Decision

        ESIEE Paris, 5th year, 2026-2027. Bandits, reinforcement learning and learning
        from preferences: slides, tutorial sheets and lab notebooks.
        [Course page](/teaching/sequential-decision/)
    design:
      columns: '1'

  - block: markdown
    content:
      text: |-
        ## Natural Language Processing and LLM

        ESIEE Paris, 5th year, 2026-2027. From n-grams to aligned language models:
        slides, tutorial sheets and lab notebooks.
        [Course page](/teaching/nlp-llm/)
    design:
      columns: '1'

  - block: markdown
    content:
      text: |-
        ## Formation Machine Learning

        **Slides.**
        [Jour 1 : apprentissage supervisé](/teaching/formation-ml/slides_jour1.pdf) ·
        [Jour 2 : les principales méthodes supervisées](/teaching/formation-ml/slides_jour2.pdf)

        **Travaux pratiques (notebooks Jupyter).**
        Trois TP en Python, à faire dans l'ordre. Chaque notebook est une version
        « étudiant » avec des blocs `# A COMPLETER` à remplir. Téléchargez le fichier
        (clic droit, enregistrer le lien) puis ouvrez-le avec Jupyter.

        - **TP0 : Prise en main Python** (optionnel) : Python, NumPy, Matplotlib,
          pandas et un premier modèle scikit-learn de bout en bout.
          [Télécharger le notebook](/teaching/formation-ml/tp0_intro_python_etudiant.ipynb)
          · [corrigé](/teaching/formation-ml/tp0_intro_python_corrige.ipynb)
        - **TP1 : Apprentissage supervisé** : kNN, régression linéaire, perceptron
          codé à la main, LDA/QDA vs régression logistique, évaluation (ROC/AUC),
          pipeline sur tabulaire / images / texte.
          [Télécharger l'archive](/teaching/formation-ml/tp1_apprentissage_supervise.zip)
          · [corrigé](/teaching/formation-ml/tp1_apprentissage_supervise_corrige.ipynb)
        - **TP2 : Apprentissage non supervisé** : K-means et compression d'image,
          PCA, puis modules à la carte (détection d'anomalies, NMF, réseaux de
          neurones, clustering spectral).
          [Télécharger le notebook](/teaching/formation-ml/tp2_non_supervise_etudiant.ipynb)
          · [corrigé](/teaching/formation-ml/tp2_non_supervise_corrige.ipynb)

        Environnement : `numpy`, `scikit-learn`, `matplotlib`, `pandas`, et `torch`
        pour le TP2. Tout tourne sur CPU. Les TP0 et TP1 utilisent un petit fichier de
        fonctions de tracé, [outils.py](/teaching/formation-ml/outils.py), inclus dans
        l'archive du TP1 et téléchargé automatiquement au premier lancement s'il manque.
    design:
      columns: '1'
---
