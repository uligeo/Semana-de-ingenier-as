"""Genera el audio del resumen Solarpunk con la voz de Valeria."""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("ELEVENLABS_API_KEY")
VALERIA_VOICE_ID = "wzzMCl8AwWvwlFXGf3Wb"
OUTPUT_DIR = Path(__file__).parent / "Literature Review Output"
NARRATION_FILE = OUTPUT_DIR / "narracion_solarpunk.txt"
OUTPUT_FILE = OUTPUT_DIR / "solarpunk_resumen_valeria.mp3"


def main() -> None:
    if not API_KEY:
        print("Falta ELEVENLABS_API_KEY en .env")
        sys.exit(1)

    if not NARRATION_FILE.exists():
        print(f"No se encontró el guion: {NARRATION_FILE}")
        sys.exit(1)

    text = NARRATION_FILE.read_text(encoding="utf-8").strip()
    if not text:
        print("El guion de narración está vacío.")
        sys.exit(1)

    from elevenlabs.client import ElevenLabs

    client = ElevenLabs(api_key=API_KEY)

    print(f"Generando audio con voz Valeria ({len(text.split())} palabras)...")

    try:
        audio = client.text_to_speech.convert(
            text=text,
            voice_id=VALERIA_VOICE_ID,
            model_id="eleven_multilingual_v2",
            output_format="mp3_44100_128",
        )

        with open(OUTPUT_FILE, "wb") as f:
            for chunk in audio:
                if isinstance(chunk, bytes):
                    f.write(chunk)

    except Exception as error:
        message = str(error)
        if "401" in message or "unauthorized" in message.lower():
            print("Error de autenticación. Revisa tu API key.")
        else:
            print(f"Error al generar audio: {message}")
        sys.exit(1)

    size_kb = OUTPUT_FILE.stat().st_size / 1024
    print(f"Audio guardado en: {OUTPUT_FILE} ({size_kb:.0f} KB)")


if __name__ == "__main__":
    main()
