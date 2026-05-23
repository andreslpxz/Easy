import requests
import json
import os
import base64

class LightningClient:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv("LIGHTNING_API_KEY")
        self.url = "https://lightning.ai/api/v1/chat/completions"
        self.model = "lightning-ai/gemma-4-31B-it"

    def chat(self, messages):
        """
        Standard chat completion.
        messages: List of dicts with role and content.
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        data = {
            "model": self.model,
            "messages": messages
        }

        response = requests.post(self.url, headers=headers, data=json.dumps(data))
        response.raise_for_status()
        return response.json()

    def analyze_audio(self, audio_path, prompt):
        """
        Sends audio to the multimodal model.
        Note: Assuming the API supports audio content type.
        """
        with open(audio_path, "rb") as audio_file:
            audio_data = base64.b64encode(audio_file.read()).decode('utf-8')

        messages = [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {
                        "type": "audio",
                        "audio": {
                            "data": audio_data,
                            "format": audio_path.split('.')[-1]
                        }
                    }
                ]
            }
        ]

        return self.chat(messages)

    def generate_pys_script(self, task_description):
        """
        Helper to generate a specific .pys script based on a description.
        """
        system_prompt = (
            "You are a music production assistant for FL Studio. "
            "Generate ONLY Python code for a Piano Roll Script (.pys). "
            "Use the 'fl_score' module. "
            "Respond with the code block only, no explanation."
        )

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": task_description}
        ]

        response = self.chat(messages)
        content = response['choices'][0]['message']['content']

        # Clean up code blocks if the model includes them
        if "```python" in content:
            content = content.split("```python")[1].split("```")[0].strip()
        elif "```" in content:
            content = content.split("```")[1].split("```")[0].strip()

        return content

if __name__ == "__main__":
    # Quick test structure (won't run without key)
    print("LightningClient initialized. Use generate_pys_script or analyze_audio.")
