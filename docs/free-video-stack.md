# Free video stack (zero cost)

Everything below needs no paid API key.

| Step | Tool | Notes |
|---|---|---|
| Voice-over | `edge_tts` (`tools/audio/edge_tts_tool.py`) | `pip install edge-tts`; internet required, no key. Writes mp3 plus `.words.json` word timings. English `en-US-AndrewNeural`, Telugu `te-IN-MohanNeural`. |
| Transcription / caption timing | `transcriber` (faster-whisper) | `pip install faster-whisper`; first run downloads the model from Hugging Face (free). Set `HF_HUB_DISABLE_SYMLINKS_WARNING=1` on Windows to silence warnings. |
| Composition | HyperFrames (`npx hyperframes`) | Node 22+; `npx hyperframes init <dir>`, `check`, `render`. Low RAM (under 8 GB): use `--workers 2`. |
| Post / mix / encode | FFmpeg | `loudnorm`, trim, concat, compressed copy. |

## One-time setup

```powershell
pip install edge-tts faster-whisper
npx --yes hyperframes --version
```

## Verify

```powershell
python -c "from tools.tool_registry import registry; registry.discover(); print(registry._tools['edge_tts'].get_status())"
python -c "from tools.video.hyperframes_compose import HyperFramesCompose; print(HyperFramesCompose().execute({'operation':'doctor'}).success)"
```

Verified 2026-12-19: Edge TTS (English and Telugu), faster-whisper on the generated voice, and a
1080x1920 HyperFrames render with the voice track mixed in (3 s, about 16 s render time).
Style reference: `skills/creative/gt-sekai-explainer-style.md`.
