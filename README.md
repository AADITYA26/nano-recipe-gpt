# nano-recipe-gpt 🍳

A minimal, character-level GPT (based on [Andrej Karpathy's "Let's build GPT" / nanoGPT](https://www.youtube.com/watch?v=kCc8FmEb1nY)) trained to generate cooking recipes from scratch.

Give it a prompt like `Recipe: Chocolate` and it'll hallucinate a full recipe — title, ingredient list, and numbered instructions — in the style of the training data.

## How it works

This is the same architecture from Karpathy's video: a decoder-only transformer with multi-head self-attention, trained at the character level (no tokenizer, no external embeddings — just raw characters in, characters out). It's small enough to train on a single GPU (or slowly on CPU) and is meant for learning, not production use.

## Project structure

```
nano-recipe-gpt/
├── data/
│   └── recipes.txt          # training corpus (recipe text)
├── checkpoints/             # saved model weights (created after training)
├── train.py                 # training script
├── generate.py              # generate recipes from a trained checkpoint
├── csv_to_recipes_txt.py    # converts a RecipeNLG-style CSV into data/recipes.txt
├── requirements.txt
└── README.md
```

## Setup

```bash
git clone https://github.com/yourusername/nano-recipe-gpt.git
cd nano-recipe-gpt
pip install -r requirements.txt
```

## Data

`data/recipes.txt` should contain recipes formatted like this:

```
Recipe: No-Bake Nut Cookies
Ingredients:
- 1 c. firmly packed brown sugar
- 1/2 c. evaporated milk
- 1/2 tsp. vanilla
Instructions:
1. In a heavy 2-quart saucepan, mix brown sugar, nuts, evaporated milk and butter.
2. Stir over medium heat until mixture bubbles all over top.
###
```

The `###` separator marks the end of each recipe and helps the model learn boundaries.

### Building your own dataset

If you have a CSV like [RecipeNLG](https://www.kaggle.com/datasets/paultimothymooney/recipenlg) (columns: `title`, `ingredients`, `directions`, ...), convert it with:

```bash
python csv_to_recipes_txt.py
```

Edit `INPUT_CSV`, `MAX_RECIPES`, and `MAX_OUTPUT_BYTES` at the top of the script to control how much data to convert. The script streams the CSV row-by-row, so it works fine on multi-GB files.

## Training

```bash
python train.py
```

Key hyperparameters (edit at the top of `train.py`):

| Param | Default | Notes |
|---|---|---|
| `block_size` | 256 | context length in characters |
| `batch_size` | 64 | |
| `n_embd` | 384 | embedding dimension |
| `n_head` | 6 | attention heads |
| `n_layer` | 6 | transformer blocks |
| `max_iters` | 5000 | training steps |
| `learning_rate` | 3e-4 | |

Training prints estimated train/val loss every `eval_interval` steps, generates a sample recipe at the end, and saves a checkpoint to `checkpoints/recipe_gpt.pt`.

> 💡 With a small dataset (~1MB), the model may overfit / produce repetitive output. More data and more training steps generally produce more coherent recipes.

## Generating recipes

```bash
python generate.py --prompt "Recipe: Chocolate" --max_new_tokens 500
```

Sample output (after training on a small dataset, character-level output won't always be grammatically perfect — that's part of the fun):

```
Recipe: Chocolate Chip Cake
Ingredients:
- 1 c. sugar
- 1/2 c. butter
- 2 eggs
Instructions:
1. Mix all ingredients together.
2. Bake at 350° for 30 minutes.
###
```

## Acknowledgements

- Architecture and training loop adapted from Andrej Karpathy's [nanoGPT](https://github.com/karpathy/nanoGPT) and his [video walkthrough](https://www.youtube.com/watch?v=kCc8FmEb1nY).
- Recipe data format inspired by [RecipeNLG](https://github.com/Glorf/recipenlg).

## License

MIT
