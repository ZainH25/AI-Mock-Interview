---
tags:
- sentence-transformers
- sentence-similarity
- feature-extraction
- generated_from_trainer
- dataset_size:3000
- loss:CosineSimilarityLoss
base_model: sentence-transformers/all-MiniLM-L6-v2
widget:
- source_sentence: What is an IoT device? (25)
  sentences:
  - Flutter is an open-source UI framework developed by Google for cross-platform
    app development.
  - An IoT device is a mobile app for controlling smart devices.
  - An IoT device is a physical device connected to the internet that collects and
    exchanges data.
- source_sentence: What is an API? (31)
  sentences:
  - An API is a network security protocol.
  - A smart contract is a self-executing contract with the terms written in code.
  - An IoT device is a physical device connected to the internet that collects and
    exchanges data.
- source_sentence: What is a microservices architecture? (72)
  sentences:
  - Penetration testing is a way to clean malicious software from a system.
  - Penetration testing is a simulated cyberattack to identify security vulnerabilities.
  - Microservices architecture is a design approach where applications are developed
    as a collection of loosely coupled services.
- source_sentence: What is a smart contract? (22)
  sentences:
  - Overfitting is a process where models ignore training data.
  - A smart contract is a self-executing contract with the terms written in code.
  - Flutter is a programming language used only for AI applications.
- source_sentence: What is overfitting in machine learning? (66)
  sentences:
  - Overfitting happens when a model underperforms on training data.
  - An API (Application Programming Interface) allows communication between different
    software applications.
  - A data pipeline is a hardware device used to store big data.
pipeline_tag: sentence-similarity
library_name: sentence-transformers
---

# SentenceTransformer based on sentence-transformers/all-MiniLM-L6-v2

This is a [sentence-transformers](https://www.SBERT.net) model finetuned from [sentence-transformers/all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2). It maps sentences & paragraphs to a 384-dimensional dense vector space and can be used for semantic textual similarity, semantic search, paraphrase mining, text classification, clustering, and more.

## Model Details

### Model Description
- **Model Type:** Sentence Transformer
- **Base model:** [sentence-transformers/all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) <!-- at revision fa97f6e7cb1a59073dff9e6b13e2715cf7475ac9 -->
- **Maximum Sequence Length:** 256 tokens
- **Output Dimensionality:** 384 dimensions
- **Similarity Function:** Cosine Similarity
<!-- - **Training Dataset:** Unknown -->
<!-- - **Language:** Unknown -->
<!-- - **License:** Unknown -->

### Model Sources

- **Documentation:** [Sentence Transformers Documentation](https://sbert.net)
- **Repository:** [Sentence Transformers on GitHub](https://github.com/UKPLab/sentence-transformers)
- **Hugging Face:** [Sentence Transformers on Hugging Face](https://huggingface.co/models?library=sentence-transformers)

### Full Model Architecture

```
SentenceTransformer(
  (0): Transformer({'max_seq_length': 256, 'do_lower_case': False}) with Transformer model: BertModel 
  (1): Pooling({'word_embedding_dimension': 384, 'pooling_mode_cls_token': False, 'pooling_mode_mean_tokens': True, 'pooling_mode_max_tokens': False, 'pooling_mode_mean_sqrt_len_tokens': False, 'pooling_mode_weightedmean_tokens': False, 'pooling_mode_lasttoken': False, 'include_prompt': True})
  (2): Normalize()
)
```

## Usage

### Direct Usage (Sentence Transformers)

First install the Sentence Transformers library:

```bash
pip install -U sentence-transformers
```

Then you can load this model and run inference.
```python
from sentence_transformers import SentenceTransformer

# Download from the 🤗 Hub
model = SentenceTransformer("sentence_transformers_model_id")
# Run inference
sentences = [
    'What is overfitting in machine learning? (66)',
    'Overfitting happens when a model underperforms on training data.',
    'A data pipeline is a hardware device used to store big data.',
]
embeddings = model.encode(sentences)
print(embeddings.shape)
# [3, 384]

# Get the similarity scores for the embeddings
similarities = model.similarity(embeddings, embeddings)
print(similarities.shape)
# [3, 3]
```

<!--
### Direct Usage (Transformers)

<details><summary>Click to see the direct usage in Transformers</summary>

</details>
-->

<!--
### Downstream Usage (Sentence Transformers)

You can finetune this model on your own dataset.

<details><summary>Click to expand</summary>

</details>
-->

<!--
### Out-of-Scope Use

*List how the model may foreseeably be misused and address what users ought not to do with the model.*
-->

<!--
## Bias, Risks and Limitations

*What are the known or foreseeable issues stemming from this model? You could also flag here known failure cases or weaknesses of the model.*
-->

<!--
### Recommendations

*What are recommendations with respect to the foreseeable issues? For example, filtering explicit content.*
-->

## Training Details

### Training Dataset

#### Unnamed Dataset

* Size: 3,000 training samples
* Columns: <code>sentence_0</code>, <code>sentence_1</code>, and <code>label</code>
* Approximate statistics based on the first 1000 samples:
  |         | sentence_0                                                                        | sentence_1                                                                         | label                                                          |
  |:--------|:----------------------------------------------------------------------------------|:-----------------------------------------------------------------------------------|:---------------------------------------------------------------|
  | type    | string                                                                            | string                                                                             | float                                                          |
  | details | <ul><li>min: 9 tokens</li><li>mean: 11.96 tokens</li><li>max: 18 tokens</li></ul> | <ul><li>min: 10 tokens</li><li>mean: 15.81 tokens</li><li>max: 23 tokens</li></ul> | <ul><li>min: 0.0</li><li>mean: 0.61</li><li>max: 1.0</li></ul> |
* Samples:
  | sentence_0                                     | sentence_1                                                                                      | label            |
  |:-----------------------------------------------|:------------------------------------------------------------------------------------------------|:-----------------|
  | <code>What is an IoT device? (7)</code>        | <code>An IoT device is a mobile app for controlling smart devices.</code>                       | <code>0.0</code> |
  | <code>What is a smart contract? (36)</code>    | <code>A smart contract is a type of software that monitors user activity.</code>                | <code>0.0</code> |
  | <code>What is supervised learning? (53)</code> | <code>Supervised learning is a type of ML where the model is trained using labeled data.</code> | <code>1.0</code> |
* Loss: [<code>CosineSimilarityLoss</code>](https://sbert.net/docs/package_reference/sentence_transformer/losses.html#cosinesimilarityloss) with these parameters:
  ```json
  {
      "loss_fct": "torch.nn.modules.loss.MSELoss"
  }
  ```

### Training Hyperparameters
#### Non-Default Hyperparameters

- `num_train_epochs`: 100
- `multi_dataset_batch_sampler`: round_robin

#### All Hyperparameters
<details><summary>Click to expand</summary>

- `overwrite_output_dir`: False
- `do_predict`: False
- `eval_strategy`: no
- `prediction_loss_only`: True
- `per_device_train_batch_size`: 8
- `per_device_eval_batch_size`: 8
- `per_gpu_train_batch_size`: None
- `per_gpu_eval_batch_size`: None
- `gradient_accumulation_steps`: 1
- `eval_accumulation_steps`: None
- `torch_empty_cache_steps`: None
- `learning_rate`: 5e-05
- `weight_decay`: 0.0
- `adam_beta1`: 0.9
- `adam_beta2`: 0.999
- `adam_epsilon`: 1e-08
- `max_grad_norm`: 1
- `num_train_epochs`: 100
- `max_steps`: -1
- `lr_scheduler_type`: linear
- `lr_scheduler_kwargs`: {}
- `warmup_ratio`: 0.0
- `warmup_steps`: 0
- `log_level`: passive
- `log_level_replica`: warning
- `log_on_each_node`: True
- `logging_nan_inf_filter`: True
- `save_safetensors`: True
- `save_on_each_node`: False
- `save_only_model`: False
- `restore_callback_states_from_checkpoint`: False
- `no_cuda`: False
- `use_cpu`: False
- `use_mps_device`: False
- `seed`: 42
- `data_seed`: None
- `jit_mode_eval`: False
- `use_ipex`: False
- `bf16`: False
- `fp16`: False
- `fp16_opt_level`: O1
- `half_precision_backend`: auto
- `bf16_full_eval`: False
- `fp16_full_eval`: False
- `tf32`: None
- `local_rank`: 0
- `ddp_backend`: None
- `tpu_num_cores`: None
- `tpu_metrics_debug`: False
- `debug`: []
- `dataloader_drop_last`: False
- `dataloader_num_workers`: 0
- `dataloader_prefetch_factor`: None
- `past_index`: -1
- `disable_tqdm`: False
- `remove_unused_columns`: True
- `label_names`: None
- `load_best_model_at_end`: False
- `ignore_data_skip`: False
- `fsdp`: []
- `fsdp_min_num_params`: 0
- `fsdp_config`: {'min_num_params': 0, 'xla': False, 'xla_fsdp_v2': False, 'xla_fsdp_grad_ckpt': False}
- `fsdp_transformer_layer_cls_to_wrap`: None
- `accelerator_config`: {'split_batches': False, 'dispatch_batches': None, 'even_batches': True, 'use_seedable_sampler': True, 'non_blocking': False, 'gradient_accumulation_kwargs': None}
- `deepspeed`: None
- `label_smoothing_factor`: 0.0
- `optim`: adamw_torch
- `optim_args`: None
- `adafactor`: False
- `group_by_length`: False
- `length_column_name`: length
- `ddp_find_unused_parameters`: None
- `ddp_bucket_cap_mb`: None
- `ddp_broadcast_buffers`: False
- `dataloader_pin_memory`: True
- `dataloader_persistent_workers`: False
- `skip_memory_metrics`: True
- `use_legacy_prediction_loop`: False
- `push_to_hub`: False
- `resume_from_checkpoint`: None
- `hub_model_id`: None
- `hub_strategy`: every_save
- `hub_private_repo`: None
- `hub_always_push`: False
- `gradient_checkpointing`: False
- `gradient_checkpointing_kwargs`: None
- `include_inputs_for_metrics`: False
- `include_for_metrics`: []
- `eval_do_concat_batches`: True
- `fp16_backend`: auto
- `push_to_hub_model_id`: None
- `push_to_hub_organization`: None
- `mp_parameters`: 
- `auto_find_batch_size`: False
- `full_determinism`: False
- `torchdynamo`: None
- `ray_scope`: last
- `ddp_timeout`: 1800
- `torch_compile`: False
- `torch_compile_backend`: None
- `torch_compile_mode`: None
- `dispatch_batches`: None
- `split_batches`: None
- `include_tokens_per_second`: False
- `include_num_input_tokens_seen`: False
- `neftune_noise_alpha`: None
- `optim_target_modules`: None
- `batch_eval_metrics`: False
- `eval_on_start`: False
- `use_liger_kernel`: False
- `eval_use_gather_object`: False
- `average_tokens_across_devices`: False
- `prompts`: None
- `batch_sampler`: batch_sampler
- `multi_dataset_batch_sampler`: round_robin

</details>

### Training Logs
| Epoch   | Step  | Training Loss |
|:-------:|:-----:|:-------------:|
| 1.3333  | 500   | 0.0262        |
| 2.6667  | 1000  | 0.0012        |
| 4.0     | 1500  | 0.0007        |
| 5.3333  | 2000  | 0.0004        |
| 6.6667  | 2500  | 0.0003        |
| 8.0     | 3000  | 0.0002        |
| 9.3333  | 3500  | 0.0002        |
| 10.6667 | 4000  | 0.0001        |
| 12.0    | 4500  | 0.0001        |
| 13.3333 | 5000  | 0.0001        |
| 14.6667 | 5500  | 0.0001        |
| 16.0    | 6000  | 0.0001        |
| 17.3333 | 6500  | 0.0001        |
| 18.6667 | 7000  | 0.0           |
| 20.0    | 7500  | 0.0           |
| 21.3333 | 8000  | 0.0           |
| 22.6667 | 8500  | 0.0           |
| 24.0    | 9000  | 0.0           |
| 25.3333 | 9500  | 0.0001        |
| 26.6667 | 10000 | 0.0           |
| 28.0    | 10500 | 0.0           |
| 29.3333 | 11000 | 0.0           |
| 30.6667 | 11500 | 0.0           |
| 32.0    | 12000 | 0.0           |
| 33.3333 | 12500 | 0.0           |
| 34.6667 | 13000 | 0.0           |
| 36.0    | 13500 | 0.0           |
| 37.3333 | 14000 | 0.0           |
| 38.6667 | 14500 | 0.0           |
| 40.0    | 15000 | 0.0           |
| 41.3333 | 15500 | 0.0           |
| 42.6667 | 16000 | 0.0           |
| 44.0    | 16500 | 0.0           |
| 45.3333 | 17000 | 0.0           |
| 46.6667 | 17500 | 0.0           |
| 48.0    | 18000 | 0.0           |
| 49.3333 | 18500 | 0.0           |
| 50.6667 | 19000 | 0.0           |
| 52.0    | 19500 | 0.0           |
| 53.3333 | 20000 | 0.0           |
| 54.6667 | 20500 | 0.0           |
| 56.0    | 21000 | 0.0           |
| 57.3333 | 21500 | 0.0           |
| 58.6667 | 22000 | 0.0           |
| 60.0    | 22500 | 0.0           |
| 61.3333 | 23000 | 0.0           |
| 62.6667 | 23500 | 0.0           |
| 64.0    | 24000 | 0.0           |
| 65.3333 | 24500 | 0.0           |
| 66.6667 | 25000 | 0.0           |
| 68.0    | 25500 | 0.0           |
| 69.3333 | 26000 | 0.0           |
| 70.6667 | 26500 | 0.0           |
| 72.0    | 27000 | 0.0           |
| 73.3333 | 27500 | 0.0           |
| 74.6667 | 28000 | 0.0           |
| 76.0    | 28500 | 0.0           |
| 77.3333 | 29000 | 0.0           |
| 78.6667 | 29500 | 0.0           |
| 80.0    | 30000 | 0.0           |
| 81.3333 | 30500 | 0.0           |
| 82.6667 | 31000 | 0.0           |
| 84.0    | 31500 | 0.0           |
| 85.3333 | 32000 | 0.0           |
| 86.6667 | 32500 | 0.0           |
| 88.0    | 33000 | 0.0           |
| 89.3333 | 33500 | 0.0           |
| 90.6667 | 34000 | 0.0           |
| 92.0    | 34500 | 0.0           |
| 93.3333 | 35000 | 0.0           |
| 94.6667 | 35500 | 0.0           |
| 96.0    | 36000 | 0.0           |
| 97.3333 | 36500 | 0.0           |
| 98.6667 | 37000 | 0.0           |
| 100.0   | 37500 | 0.0           |


### Framework Versions
- Python: 3.11.11
- Sentence Transformers: 3.4.1
- Transformers: 4.48.3
- PyTorch: 2.5.1+cu124
- Accelerate: 1.3.0
- Datasets: 3.3.2
- Tokenizers: 0.21.0

## Citation

### BibTeX

#### Sentence Transformers
```bibtex
@inproceedings{reimers-2019-sentence-bert,
    title = "Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks",
    author = "Reimers, Nils and Gurevych, Iryna",
    booktitle = "Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing",
    month = "11",
    year = "2019",
    publisher = "Association for Computational Linguistics",
    url = "https://arxiv.org/abs/1908.10084",
}
```

<!--
## Glossary

*Clearly define terms in order to be accessible across audiences.*
-->

<!--
## Model Card Authors

*Lists the people who create the model card, providing recognition and accountability for the detailed work that goes into its construction.*
-->

<!--
## Model Card Contact

*Provides a way for people who have updates to the Model Card, suggestions, or questions, to contact the Model Card authors.*
-->