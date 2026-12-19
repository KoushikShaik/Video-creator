"""Edge TTS provider tool — free Microsoft Edge neural voices, no API key.

Uses the `edge-tts` Python package (pip install edge-tts), which talks to the
same online service the Edge browser's "Read aloud" uses. Zero cost, no key,
many languages (including Telugu: te-IN-MohanNeural / te-IN-ShrutiNeural).
Also writes word-boundary timings so captions can sync without Whisper.
"""

from __future__ import annotations

import asyncio
import json
import time
from pathlib import Path
from typing import Any

from tools.base_tool import (
    BaseTool,
    Determinism,
    ExecutionMode,
    ResourceProfile,
    RetryPolicy,
    ToolResult,
    ToolRuntime,
    ToolStability,
    ToolStatus,
    ToolTier,
)


class EdgeTTS(BaseTool):
    name = "edge_tts"
    version = "0.1.0"
    tier = ToolTier.VOICE
    capability = "tts"
    provider = "edge_tts"
    stability = ToolStability.BETA
    execution_mode = ExecutionMode.SYNC
    determinism = Determinism.DETERMINISTIC
    runtime = ToolRuntime.API  # free online service, needs internet, no key

    dependencies = ["python:edge_tts"]
    install_instructions = (
        "pip install edge-tts\n"
        "No API key needed. Free. Needs internet access.\n"
        "List voices: python -m edge_tts --list-voices"
    )
    agent_skills = ["text-to-speech"]

    capabilities = ["text_to_speech", "word_timestamps", "multilingual", "free"]
    supports = {
        "voice_cloning": False,
        "multilingual": True,
        "offline": False,
        "native_audio": True,
        "word_timestamps": True,
    }
    best_for = [
        "zero-cost natural narration (English male: en-US-AndrewNeural, en-US-GuyNeural)",
        "Telugu narration (te-IN-MohanNeural male, te-IN-ShrutiNeural female)",
        "word-boundary timings for caption sync",
    ]
    not_good_for = ["voice cloning", "offline use", "heavy emotional acting"]

    input_schema = {
        "type": "object",
        "required": ["text"],
        "properties": {
            "text": {"type": "string"},
            "voice": {"type": "string", "default": "en-US-AndrewNeural"},
            "rate": {"type": "string", "default": "+0%", "description": "e.g. +10% or -5%"},
            "pitch": {"type": "string", "default": "+0Hz"},
            "volume": {"type": "string", "default": "+0%"},
            "output_path": {"type": "string"},
        },
    }

    resource_profile = ResourceProfile(
        cpu_cores=1, ram_mb=128, vram_mb=0, disk_mb=10, network_required=True
    )
    retry_policy = RetryPolicy(max_retries=2, retryable_errors=["NoAudioReceived", "ConnectionError"])
    idempotency_key_fields = ["text", "voice", "rate", "pitch", "volume"]
    side_effects = ["writes mp3 to output_path", "writes <output>.words.json word timings"]
    user_visible_verification = ["Listen to the narration for pronunciation and pacing"]

    def get_status(self) -> ToolStatus:
        try:
            import edge_tts  # noqa: F401
            return ToolStatus.AVAILABLE
        except ImportError:
            return ToolStatus.UNAVAILABLE

    def estimate_cost(self, inputs: dict[str, Any]) -> float:
        return 0.0

    def execute(self, inputs: dict[str, Any]) -> ToolResult:
        if self.get_status() != ToolStatus.AVAILABLE:
            return ToolResult(success=False, error="edge-tts not installed. " + self.install_instructions)
        start = time.time()
        try:
            result = asyncio.run(self._generate(inputs))
        except Exception as exc:
            return ToolResult(success=False, error=f"Edge TTS failed: {exc}")
        result.duration_seconds = round(time.time() - start, 2)
        return result

    async def _generate(self, inputs: dict[str, Any]) -> ToolResult:
        import edge_tts

        voice = inputs.get("voice") or inputs.get("voice_id") or "en-US-AndrewNeural"
        out = Path(inputs.get("output_path", "tts_output.mp3"))
        out.parent.mkdir(parents=True, exist_ok=True)

        comm = edge_tts.Communicate(
            inputs["text"],
            voice,
            rate=inputs.get("rate", "+0%"),
            pitch=inputs.get("pitch", "+0Hz"),
            volume=inputs.get("volume", "+0%"),
            boundary="WordBoundary",
        )
        words: list[dict[str, Any]] = []
        with open(out, "wb") as fh:
            async for chunk in comm.stream():
                if chunk["type"] == "audio":
                    fh.write(chunk["data"])
                elif chunk["type"] == "WordBoundary":
                    # offset/duration are in 100-ns ticks
                    words.append({
                        "word": chunk["text"],
                        "start": round(chunk["offset"] / 1e7, 3),
                        "end": round((chunk["offset"] + chunk["duration"]) / 1e7, 3),
                    })
        if not out.exists() or out.stat().st_size == 0:
            return ToolResult(success=False, error="Edge TTS produced no audio")

        words_path = out.with_suffix(".words.json")
        words_path.write_text(json.dumps(words, ensure_ascii=False, indent=2), encoding="utf-8")

        return ToolResult(
            success=True,
            data={
                "provider": self.provider,
                "voice": voice,
                "text_length": len(inputs["text"]),
                "output": str(out),
                "word_timings": str(words_path),
                "format": "mp3",
                "cost_usd": 0.0,
            },
            artifacts=[str(out), str(words_path)],
            model=voice,
        )
