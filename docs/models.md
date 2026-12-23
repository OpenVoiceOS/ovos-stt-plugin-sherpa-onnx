# Models
<!-- agent-hint
covers: where the plugin gets model files and how it fails when a file is absent
source: ovos_stt_plugin_sherpa_onnx/__init__.py:SherpaOnnxSTT._load_model, SherpaOnnxSTT.download, setup.py
generated: no
verify: python3 docs/check_examples.py
see: model-types.md
-->

This page tells you how to give the plugin a model: a download by name, your own files, or a Qwen3-ASR export. The plugin loads the model when it starts.

## Download a model by name

Set `model` to the name of an archive on the [sherpa-onnx model release page](https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models), without `.tar.bz2`. Set `model_type` to match the model.

```json
{
  "model": "sherpa-onnx-moonshine-base-en-int8",
  "model_type": "moonshine"
}
```

The plugin does these steps:

1. It looks for the directory `sherpa-onnx/<model>` in the XDG cache directory, which is `~/.cache` by default.
2. If the directory does not exist, it downloads `https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/<model>.tar.bz2`.
3. It extracts the archive into `sherpa-onnx/`. The archive must contain a directory with the name of the model.
4. It reads each file key as a name relative to the model directory.

A download that raises an error removes the directory, and the next start downloads again. A process that stops during a download can leave a partial directory. The plugin does not download over an existing directory, so delete it by hand.

## Use your own files

Do not set `model`. Give the path of each file in the file keys of your model type. Use absolute paths, because a relative path starts at the working directory of the process.

```json
{
  "model_type": "transducer",
  "encoder": "/path/to/encoder.onnx",
  "decoder": "/path/to/decoder.onnx",
  "joiner": "/path/to/joiner.onnx",
  "tokens": "/path/to/tokens.txt"
}
```

## Qwen3-ASR

### The Oruk Fourier 2B export

This model is on Hugging Face, so it needs the `hub` extra:

```bash
uv pip install --prerelease=allow "ovos-stt-plugin-sherpa-onnx[hub]"
```

```json
{
  "model_type": "qwen3-asr",
  "model": "oruk/oruk-fourier-2b",
  "num_threads": 4
}
```

The plugin downloads `config.json` and `onnx/sherpa-int8/` from [oruk/oruk-fourier-2b](https://huggingface.co/oruk/oruk-fourier-2b). It uses revision `3fda023e157ce7986f137f76fcf326ed6e08fa73`. The files go to `sherpa-onnx/oruk-fourier-2b/<revision>/` in the XDG cache directory.

After the first download, set `HF_HUB_OFFLINE=1` to stop the network access of the Hugging Face library.

The Oruk weights are for English only and have the CC BY-NC 4.0 license. Hosted or API service and commercial use need a separate permission. Read the model card before you use the model.

### A local Qwen3-ASR export

Set `model_dir` to the directory that holds the frontend, the encoder, the decoder and the tokenizer. Do not set `model` to `oruk/oruk-fourier-2b`, because that name selects the download.

```json
{
  "model_type": "qwen3-asr",
  "model_dir": "/path/to/qwen3-asr"
}
```

## Load errors

| Error | Cause |
| :--- | :--- |
| `AssertionError` with a text such as `encoder model missing` or `tokens missing` | A file of the model type is not at its path. Check the file keys against the [model types](model-types.md). |
| `ValueError: unknown model type: <value>` | `model_type` has a value that the plugin does not know. |

The plugin does not check the files of `qwen3-asr` before it calls sherpa-onnx.

---
[Home](index.md) · [Model types →](model-types.md)
