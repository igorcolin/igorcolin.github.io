---
title: Natural Language Processing and LLM
summary: From n-grams to aligned language models (ESIEE Paris, 5th year, 2026-2027)
type: landing

sections:
  - block: markdown
    content:
      title: Natural Language Processing and LLM
      text: |-
        **ESIEE Paris, 5th year (work-study program), 2026-2027.**

        A language model gives a probability to every text, and generating text amounts to
        drawing from this distribution one token at a time. The course follows this idea
        from the simplest models to current assistants: models that count (n-grams),
        tokenization and word embeddings, neural language models and the transformer, then
        how a pretrained model is used, fine-tuned and aligned with preferences, and what it
        still gets wrong. Students write the key components themselves, at a scale that runs
        on a laptop. The course consists of 10 sessions of 3 hours, each combining a lecture,
        a tutorial and a lab. All materials are in English.

        <div class="glance">

        ## Key information

        - **Next session:** <span data-next-session>see the table of materials</span>.
        - **Lab setup:** [setup archive](/teaching/nlp-llm/nlp-llm-setup.zip)
          (current `lmlearn`: version 2026.12.11.2), [instructions](#setup).
        - **Assessment:** lab checkpoints (25%), project in pairs (35%), written exam (40%).
        - **Contact:** [igor.colin@esiee.fr](mailto:igor.colin@esiee.fr).
        - **Latest updates:** 11 Dec, slides of session 1, Lab 1 and the setup archive.

        </div>

        ## Materials

        | Session | Date | Room | Topic | Slides | Handout | Tutorial | Lab |
        |---|---|---|---|---|---|---|---|
        | 1 | <time datetime="2026-12-11T13:00">Fri 11 Dec, 13:00</time> | Online (Teams) | Language models: probabilities over text, n-grams, perplexity, generation | [pdf](/teaching/nlp-llm/lecture01.pdf) | [pdf](/teaching/nlp-llm/lecture01-handout.pdf) |  | [ipynb](/teaching/nlp-llm/lab01.ipynb) · [Colab](/teaching/nlp-llm/lab01-colab.ipynb) |
        | 2 | to come |  | Tokenization and word embeddings |  |  |  |  |
        | 3 | to come |  | Neural language models |  |  |  |  |
        | 4 | to come |  | Attention and the transformer |  |  |  |  |
        | 5 | to come |  | Pretraining a GPT |  |  |  |  |
        | 6 | to come |  | Pretrained language models in practice |  |  |  |  |
        | 7 | to come |  | Fine-tuning: SFT and LoRA |  |  |  |  |
        | 8 | to come |  | Preference tuning |  |  |  |  |
        | 9 | to come |  | What language models get wrong, and what to do about it |  |  |  |  |
        | 10 | to come |  | Projects |  |  |  |  |

        Slides and tutorial sheets are added after each session, lab notebooks on the day
        of the session. The handout is the slides without the animation steps, for
        printing.

        ## Labs

        The labs are Jupyter notebooks in Python. They run on a laptop CPU, or online
        with Google Colab.

        ### Setup

        To run the labs on your laptop:

        1. Download the [setup archive](/teaching/nlp-llm/nlp-llm-setup.zip) once and unzip
           it. It contains `SETUP.pdf`, `lmlearn/` (the Python package used in the labs,
           with its data), `environment.yml` and `check_install.py`.
        2. Install the environment as described in `SETUP.pdf`, and run `check_install.py`.
        3. For each lab, download the notebook (column Lab of the table above) and save it in
           the same folder, next to `lmlearn/`.

        The first cell of each notebook checks the version of your `lmlearn/` folder, and
        downloads the new one when it is too old.

        ### Google Colab

        Nothing needs to be installed: upload the Colab version of the notebook
        (File > Upload notebook), and run the cells of its section "Framework" first.

        ### Troubleshooting

        <details>
        <summary>A notebook stops with a <code>ModuleNotFoundError</code> or an <code>ImportError</code> on <code>lmlearn</code></summary>

        Check that the notebook is saved in the course folder, next to `lmlearn/`, and that
        Jupyter was started from this folder. If the first cell of the notebook has just
        updated `lmlearn/`, restart the kernel (Kernel > Restart) and run the notebook from
        the top.

        </details>

        ## References

        - D. Jurafsky, J. H. Martin, *Speech and Language Processing*, 3rd edition draft, [web.stanford.edu/~jurafsky/slp3](https://web.stanford.edu/~jurafsky/slp3).
        - S. Raschka, *Build a Large Language Model (From Scratch)*, Manning, 2024.
        - L. Tunstall, L. von Werra, T. Wolf, *Natural Language Processing with Transformers*, revised edition, O'Reilly, 2022.
        - A. Karpathy, *Neural Networks: Zero to Hero*, video course, [karpathy.ai/zero-to-hero.html](https://karpathy.ai/zero-to-hero.html).
        - N. Lambert, *Reinforcement Learning from Human Feedback*, 2025, [rlhfbook.com](https://rlhfbook.com).
    design:
      columns: '1'
      toc: true
---
