# Model types
<!-- agent-hint
covers: the file keys, defaults and example models of each model_type
source: ovos_stt_plugin_sherpa_onnx/__init__.py:SherpaOnnxSTT._load_model and the __main__ block
generated: no
verify: python3 docs/check_examples.py
see: models.md
-->

`model_type` selects the sherpa-onnx loader. Use this page to set the file names of your model.

## Example

The file names in a model archive can differ from the defaults. Set each key that differs:

```json
{
  "model": "sherpa-onnx-whisper-turbo",
  "model_type": "whisper",
  "encoder": "turbo-encoder.int8.onnx",
  "decoder": "turbo-decoder.int8.onnx",
  "tokens": "turbo-tokens.txt"
}
```

## File keys and defaults

The `provider` column says if the loader gets the `provider` key.

| `model_type` | File keys and defaults | `provider` |
| :--- | :--- | :--- |
| `transducer` | `encoder`=`encoder.onnx`, `decoder`=`decoder.onnx`, `joiner`=`joiner.onnx`, `tokens`=`tokens.txt` | yes |
| `moonshine` | `encoder`=`encode.int8.onnx`, `uncached_decoder`=`uncached_decode.int8.onnx`, `cached_decoder`=`cached_decode.int8.onnx`, `preprocessor`=`preprocess.onnx`, `tokens`=`tokens.txt` | no |
| `whisper` | `encoder`=`encoder.onnx`, `decoder`=`decoder.onnx`, `tokens`=`tokens.txt` | no |
| `fire-red-asr` | `encoder`=`encoder.onnx`, `decoder`=`decoder.onnx`, `tokens`=`tokens.txt` | no |
| `nemo-canary` | `encoder`=`encoder.onnx`, `decoder`=`decoder.onnx`, `tokens`=`tokens.txt` | no |
| `paraformer` | `model_file`=`model.onnx`, `tokens`=`tokens.txt` | no |
| `sense-voice` | `model_file`=`model.onnx`, `tokens`=`tokens.txt` | no |
| `nemo-ctc` | `model_file`=`model.onnx`, `tokens`=`tokens.txt` | no |
| `zipformer-ctc` | `model_file`=`model.onnx`, `tokens`=`tokens.txt` | no |
| `wenet-ctc` | `model_file`=`model.onnx`, `tokens`=`tokens.txt` | no |
| `tdnn-ctc` | `model_file`=`model.onnx`, `tokens`=`tokens.txt` | no |
| `telespeech-ctc` | `model_file`=`model.onnx`, `tokens`=`tokens.txt` | no |
| `dolphin-ctc` | `model_file`=`model.onnx`, `tokens`=`tokens.txt` | no |
| `medasr-ctc` | `model_file`=`model.onnx`, `tokens`=`tokens.txt` | no |
| `omnilingual-asr-ctc` | `model_file`=`model.onnx`, `tokens`=`tokens.txt` | no |
| `qwen3-asr` | `conv_frontend`=`conv_frontend.onnx`, `encoder`=`encoder.int8.onnx`, `decoder`=`decoder.int8.onnx`, `tokenizer`=`tokenizer` (directory) | yes |
| `funasr-nano` | `llm`=`llm.onnx`, `encoder_adaptor`=`encoder_adaptor.onnx`, `embedding`=`embedding.onnx`, `tokenizer`=`Qwen3-0.6B` (directory) | no |

## Example models

Each row gives a model name and the keys that you set in addition to `model` and `model_type`. For Qwen3-ASR, see [models](models.md).

| `model_type` | `model` | Keys to set |
| :--- | :--- | :--- |
| `transducer` | `sherpa-onnx-zipformer-en-libriheavy-20230830-large-punct-case` | `encoder`=`encoder-epoch-16-avg-2.int8.onnx`, `decoder`=`decoder-epoch-16-avg-2.int8.onnx`, `joiner`=`joiner-epoch-16-avg-2.int8.onnx` |
| `moonshine` | `sherpa-onnx-moonshine-base-en-int8` | none |
| `whisper` | `sherpa-onnx-whisper-turbo` | `encoder`=`turbo-encoder.int8.onnx`, `decoder`=`turbo-decoder.int8.onnx`, `tokens`=`turbo-tokens.txt` |
| `fire-red-asr` | `sherpa-onnx-fire-red-asr-large-zh_en-2025-02-16` | `encoder`=`encoder.int8.onnx`, `decoder`=`decoder.int8.onnx` |
| `nemo-canary` | `sherpa-onnx-nemo-canary-180m-flash-en-es-de-fr-int8` | `encoder`=`encoder.int8.onnx`, `decoder`=`decoder.int8.onnx` |
| `paraformer` | `sherpa-onnx-paraformer-en-2024-03-09` | `model_file`=`model.int8.onnx` |
| `sense-voice` | `sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2025-09-09` | `model_file`=`model.int8.onnx` |
| `nemo-ctc` | `sherpa-onnx-nemo-ctc-en-citrinet-512` | `model_file`=`model.int8.onnx` |
| `zipformer-ctc` | `sherpa-onnx-zipformer-ctc-en-2023-10-02` | `model_file`=`model.int8.onnx` |
| `wenet-ctc` | `sherpa-onnx-en-wenet-librispeech` | none |
| `tdnn-ctc` | `sherpa-onnx-tdnn-yesno` | `model_file`=`model-epoch-14-avg-2.int8.onnx` |
| `telespeech-ctc` | `sherpa-onnx-telespeech-ctc-int8-zh-2024-06-04` | `model_file`=`model.int8.onnx` |
| `dolphin-ctc` | `sherpa-onnx-dolphin-base-ctc-multi-lang-int8-2025-04-02` | `model_file`=`model.int8.onnx` |
| `medasr-ctc` | `sherpa-onnx-medasr-ctc-en-int8-2025-12-25` | `model_file`=`model.int8.onnx` |
| `omnilingual-asr-ctc` | `sherpa-onnx-omnilingual-asr-1600-languages-1B-ctc-int8-2025-11-12` | `model_file`=`model.int8.onnx` |
| `funasr-nano` | `sherpa-onnx-funasr-nano-int8-2025-12-30` | `llm`=`llm.int8.onnx`, `embedding`=`embedding.int8.onnx`, `encoder_adaptor`=`encoder_adaptor.int8.onnx` |

---
[← Models](models.md) · [Home](index.md)
