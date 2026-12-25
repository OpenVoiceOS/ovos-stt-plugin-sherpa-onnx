# ovos-stt-plugin-sherpa-onnx

An OpenVoiceOS STT plugin that runs sherpa-onnx offline recognizers. Entry point group `opm.stt`, name `ovos-stt-plugin-sherpa-onnx`, class `SherpaOnnxSTT`.

## Map

| Path | Content |
| :--- | :--- |
| `ovos_stt_plugin_sherpa_onnx/__init__.py` | The whole plugin: model download, one loader branch for each `model_type`, `execute`. The `__main__` block holds example configs. |
| `ovos_stt_plugin_sherpa_onnx/version.py` | Version block that the release workflows edit. |
| `setup.py`, `requirements.txt` | Packaging, entry point, `hub` extra. |
| `tests/test_fourier_download.py` | Qwen3-ASR tests with mocks. |
| `README.md`, `docs/` | User documentation. |

## Commands

`.github/workflows/build_tests.yml` runs on each push with Python 3.11. It builds the packages and installs them:

```bash
python -m pip install build wheel
python setup.py sdist bdist_wheel
pip install .
```

No workflow runs the tests or a linter. To run the tests locally:

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[hub]" pytest
.venv/bin/python -m pytest tests
```

Check the docs tables against the code:

```bash
python3 docs/check_examples.py
```

## Rules

The tests enforce these:

- `oruk/oruk-fourier-2b` downloads one pinned revision, with `config.json` and `onnx/sherpa-int8/*` only.
- `model_dir` with `qwen3-asr` calls no download.
- The Qwen3-ASR loader gets the default file names, `provider` `cpu` and `num_threads`.

The workflows do these:

- `release_workflow.yml` publishes an alpha to PyPI when a pull request merges into `dev`. Do not edit `version.py` by hand.
- `publish_stable.yml` publishes a stable release on a push to `master`.
- `conventional-label.yaml` labels a pull request from its conventional title.

Keep the tables in `docs/model-types.md` and `README.md` equal to the code. A new `model_type` needs a row in the table of file keys and defaults.
