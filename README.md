# OpenVoiceOS STT plugin for sherpa-onnx
<!-- agent-hint
covers: what the plugin does, how to install it, its mycroft.conf keys and one Python example
source: ovos_stt_plugin_sherpa_onnx/__init__.py, setup.py, requirements.txt
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) speech-to-text plugin runs [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) offline models. Recognition runs on your device. The plugin transcribes one complete recording at a time, and it does not stream.

## Install

```bash
uv pip install --prerelease=allow ovos-stt-plugin-sherpa-onnx
```

The flag is necessary because the stable release does not have Qwen3-ASR or the Moonshine file names of these pages.

## Configuration

Set the plugin in `mycroft.conf`:

```json
{
  "stt": {
    "module": "ovos-stt-plugin-sherpa-onnx",
    "ovos-stt-plugin-sherpa-onnx": {
      "model": "sherpa-onnx-zipformer-en-libriheavy-20230830-large-punct-case",
      "model_type": "transducer",
      "encoder": "encoder-epoch-16-avg-2.int8.onnx",
      "decoder": "decoder-epoch-16-avg-2.int8.onnx",
      "joiner": "joiner-epoch-16-avg-2.int8.onnx",
      "tokens": "tokens.txt"
    }
  }
}
```

The plugin has no default model. Set `model`, or give the paths of your model files.

| Key | Default | Effect |
| :--- | :--- | :--- |
| `model` | none | Name of a model to download. See [models](docs/models.md). |
| `model_type` | `transducer` | Selects the sherpa-onnx loader. See [model types](docs/model-types.md). |
| `provider` | `cpu` | ONNX Runtime provider. Only `transducer` and `qwen3-asr` use it. |
| `model_dir` | none | Directory of a local model. Only `qwen3-asr` uses it. |
| `num_threads` | `2` | Number of threads. Only `qwen3-asr` uses it. |

Each model type also has keys for its file names. See [model types](docs/model-types.md).

You cannot select a language. The plugin does not pass `lang`, or the language of a request, to sherpa-onnx. A multilingual model thus runs with the sherpa-onnx default. For `whisper` and `nemo-canary` that default is English. See [issue #17](https://github.com/OpenVoiceOS/ovos-stt-plugin-sherpa-onnx/issues/17). The plugin reports an empty set of languages.

## Use from Python

```python
from ovos_plugin_manager.utils.audio import AudioData
from ovos_stt_plugin_sherpa_onnx import SherpaOnnxSTT

stt = SherpaOnnxSTT(config={
    "model": "sherpa-onnx-moonshine-base-en-int8",
    "model_type": "moonshine",
})
audio = AudioData.from_file("speech.wav")
print(stt.execute(audio))
```

Replace `speech.wav` with your own WAV, AIFF or FLAC file. The first run downloads the model.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Models](docs/models.md) | Where the model files come from, where the cache is, and how to use local files and Qwen3-ASR. |
| [Model types](docs/model-types.md) | The file keys of each `model_type`, their defaults and example models. |
| [STT plugins, OVOS technical manual](https://openvoiceos.github.io/beta-technical-manual/stt-plugins/) | How OpenVoiceOS uses speech-to-text plugins, and which other plugins exist. |

## Related projects

- [k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx): the speech recognition toolkit that this plugin wraps.
- [ovos-stt-plugin-onnx-asr](https://github.com/OpenVoiceOS/ovos-stt-plugin-onnx-asr): an offline OVOS STT plugin on the `onnx-asr` runtime.
- [ovos-stt-plugin-fasterwhisper](https://github.com/OpenVoiceOS/ovos-stt-plugin-fasterwhisper): an offline OVOS STT plugin for Whisper models.
- [ovos-plugin-manager](https://github.com/OpenVoiceOS/ovos-plugin-manager): finds and loads this plugin through the `opm.stt` entry point.

## License

Apache License 2.0. See [LICENSE](LICENSE). Each model has its own license.
