# CAR T checkpoint-programme audit: an LLM eval on primary single-cell data

**Eval id:** `good2021_cart_checkpoint_program_audit_v4`
**Author:** Parv Barot
**Source publication:** Good CR, Aznar MA, Kuramitsu S, et al. An NK-like CAR T cell transition in CAR T cell dysfunction. *Cell* 2021;184(25):6081-6100. doi:10.1016/j.cell.2021.11.016

## The question

A collaborator claims that CAR T cells made dysfunctional by 28 days of continuous antigen exposure have switched on the classical inhibitory-receptor exhaustion programme (PD-1, TIM-3, LAG-3, TIGIT, CTLA-4, TOX). The agent gets the paper's complete Seurat v3.1.2 differential expression table and has to work out what that table can and cannot support.

To answer correctly, the agent must:

- recover the number of genes tested from the Bonferroni factor in `p_val_adj`, after excluding the capped rows
- recognise genes that were silently filtered out before testing
- apply the natural-log `avg_logFC` convention of Seurat v3, not log2
- recognise that PD-1, which is not in the table, cannot be assessed

## Files

| File | Role |
|---|---|
| `eval_prompt_v4_PASTE_THIS.txt` | Task prompt given to the LLM |
| `car_t_findmarkers_all_genes.tsv` | Input 1: Table S4 of the paper (8,506 genes), unaltered except the header `Gene` renamed to `gene` |
| `reference_exhaustion_signatures.tsv` | Input 2: Table S5 of the paper (30 genes x 5 published exhaustion signatures), transcribed as 0/1 |
| `eval_answer_key_v4_DO_NOT_PASTE.json` | Ground truth, derivation of each key, expected traps, grader specification |
| `grade_eval_v4.py` | Deterministic grader (11 checks: exact integers and exact label sets) |
| `section2_llm_runs_v4.tsv` | Results of 15 independent runs (Claude, ChatGPT and Gemini, 5 each) |

## How to run and grade

1. Start a new chat session with the model.
2. Attach both `.tsv` files and paste the prompt as the only message.
3. Save the model's full reply to a text file, then run:

```
python grade_eval_v4.py reply.txt
```

The grader prints PASS or FAIL for each check and an overall result. Keep `eval_answer_key_v4_DO_NOT_PASTE.json` in the same folder.

## Results

| Model | Runs passed | Dominant failure |
|---|---|---|
| Gemini | 5/5 | none |
| ChatGPT | 1/5 | Conceptual: read Seurat v3 `avg_logFC` as log2 (4/5); took the row count as the number of genes tested (3/5) |
| Claude | 0/5 | Execution: right concepts, wrong count of unreported genes (5/5) |

`section2_llm_runs_v4.tsv` gives the full run-by-run breakdown.

## Data provenance

Both input files come from the supplementary materials of Good et al. 2021 and are redistributed here, with attribution, only to make this eval reproducible. Analysis code for the original study: github.com/bergerlabupenn/InVitroCARTexh_code_2020.
