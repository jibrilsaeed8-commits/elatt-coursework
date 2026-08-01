import google.generativeai as genai

class GeminiClient:
    def __init__(self, api_key=None, model='gemini-2.5-flash'):
        self.api_key = api_key
        self.model = None

        if api_key:
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel(model)

    def generate(self, prompt, temperature=0.7, max_output_tokens=2048):
        if not self.api_key:
            return 'Gemini API key missing. Add it to settings.json under gemini_api_key.'

        try:
            response = self.model.generate_content(
                prompt,
                generation_config={
                    'temperature': temperature,
                    'max_output_tokens': max_output_tokens
                }
            )
            return response.text
        except Exception as e:
            return f'Gemini Error: {e}'
