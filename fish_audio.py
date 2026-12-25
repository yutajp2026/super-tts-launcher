import requests
import gradio as gr


def tts(prompt: str, key: str) -> bytes | None:
    if not key:
        gr.Warning("Fish Audio:API Keyを入力してください。")
        return None

    with open("openrouter_api_key.txt", "w", encoding="utf-8") as f:
        f.write(key)

    if not prompt:
        gr.Warning("Fish Audio:プロンプトを入力してください。")
        return None

    response = requests.post(
        url="https://openrouter.ai/api/v1/audio/speech",
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
        },
        json={
            "model": "fish-audio/s3-pro:free",
            "input": prompt,
            "response_format": "mp3",
            "provider": {"only": ["fish-audio"]},
        },
        timeout=120,
    )
    response.raise_for_status()

    gr.Info("Fish Audio (fish-audio/s3-pro:free) で音声を生成しました。")
    return response.content