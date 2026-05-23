import os
import sys
from lightning_client import LightningClient

class ProducerAgent:
    def __init__(self, api_key=None):
        self.client = LightningClient(api_key)
        self.context = []

    def handle_request(self, user_input, audio_feedback_path=None):
        """
        Main entry point for user interaction.
        """
        if audio_feedback_path and os.path.exists(audio_feedback_path):
            print(f"Analyzing audio feedback from: {audio_feedback_path}...")
            # Multimodal analysis
            prompt = f"Analyze this audio render of our current FL Studio project. The user says: '{user_input}'. What changes should we make? Provide a brief analysis and then generate the code for a .pys script to improve it."
            response = self.client.analyze_audio(audio_feedback_path, prompt)
            analysis = response['choices'][0]['message']['content']
            print("\n--- Analysis ---\n")
            print(analysis)

            # Extract script if the model provided one in the same response
            # Or make a second call for a clean script
            if "import fl_score" in analysis:
                self._save_script(analysis, "adjustment.pys")
            else:
                script = self.client.generate_pys_script(f"Based on this analysis: {analysis}, generate the .pys script.")
                self._save_script(script, "adjustment.pys")
        else:
            # Text-only architectural generation
            print(f"Generating architectural script for: '{user_input}'...")
            script = self.client.generate_pys_script(user_input)
            self._save_script(script, "generated_pattern.pys")

    def _save_script(self, content, filename):
        # Ensure clean python code
        if "```python" in content:
            content = content.split("```python")[1].split("```")[0].strip()
        elif "```" in content:
            content = content.split("```")[1].split("```")[0].strip()

        with open(filename, "w") as f:
            f.write(content)
        print(f"\n✅ Script saved to: {filename}")
        print("Move this file to your FL Studio 'Scripts/Piano roll' folder.")

if __name__ == "__main__":
    agent = ProducerAgent()
    if len(sys.argv) > 1:
        user_msg = sys.argv[1]
        audio_path = sys.argv[2] if len(sys.argv) > 2 else None
        agent.handle_request(user_msg, audio_path)
    else:
        print("Usage: python producer_agent.py \"Your request\" [path_to_audio.wav]")
