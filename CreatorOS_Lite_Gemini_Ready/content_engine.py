from gemini_client import GeminiClient
from settings import SettingsManager


class ContentEngine:
    def __init__(self, api_key=None, model='gemini-2.5-flash'):

        # Load API key from settings.json if not provided
        if not api_key:
            settings = SettingsManager()
            api_key = settings.get('gemini_api_key', '')

        print(
            "Loaded API Key:",
            api_key[:10] + "..." if api_key else "NONE"
        )

        self.ai = GeminiClient(
            api_key=api_key,
            model=model
        )

    def generate_video_ideas(self, topic, tone='Modern', length='Five ideas'):
        prompt = (
            f'Generate {length} compelling video ideas for a creator in the niche "{topic}". '
            f'Use a {tone.lower()} tone and include title, description, and hashtag suggestions.'
        )
        return self.ai.generate(prompt)

    def generate_script(self, topic, script_type='Long-form Script'):
        prompt = (
            f'Create a professional {script_type.lower()} for a creator working on "{topic}". '
            'Include an engaging hook, organized sections, audience-facing call-to-action, and polish for creator use.'
        )
        return self.ai.generate(prompt)

    def generate_seo_report(self, topic):
        prompt = (
            f'Produce an SEO analysis for "{topic}". Include keyword ideas, ranking suggestions, '
            'meta description recommendations, and a prioritized optimization plan.'
        )
        return self.ai.generate(prompt)

    def generate_competitor_analysis(self, competitor_name, niche='creator economy'):
        prompt = (
            f'Analyze the competitor "{competitor_name}" in the {niche} space. '
            'Provide channel strengths, audience strategy ideas, content opportunities, and tactical growth recommendations.'
        )
        return self.ai.generate(prompt)

    def generate_trend_insights(self, niche='creator economy'):
        prompt = (
            f'Identify current trends and emerging content opportunities in the {niche} niche. '
            'List 5 creator-friendly topic ideas, growth signals, and how to adapt them into videos, shorts, and community posts.'
        )
        return self.ai.generate(prompt)

    def generate_comment_replies(self, comment, tone='Friendly', video_topic=''):
        context = f' The comment was left on a video about "{video_topic}".' if video_topic else ''
        prompt = (
            f'A viewer left this comment on a creator\'s video: "{comment}".{context} '
            f'Write 3 different short reply options in a {tone.lower()} tone, labelled Option 1, Option 2, and Option 3. '
            'Each reply should sound human, acknowledge the viewer, and encourage further engagement.'
        )
        return self.ai.generate(prompt)

    def calculate_creator_score(self, recent_projects, traffic_estimate=0):
        score = min(
            100,
            max(
                15,
                20 + len(recent_projects) * 4 + int(traffic_estimate / 50)
            )
        )

        return (
            f'Creator Score: {score}/100\n'
            f'Recent project count: {len(recent_projects)}\n'
            f'Estimated growth momentum: {traffic_estimate} points.'
        )

    def build_content_pipeline(self, projects):
        prompt = (
            'Outline a creator-first content pipeline board for the following active projects: '
            f'{projects}. Include stages for ideation, planning, production, revision, and publishing.'
        )
        return self.ai.generate(prompt)

    def prompt_templates(self):
        return {
            'Video Idea Booster':
                'Generate 5 video ideas for [topic] that target high-engagement trends.',

            'Script Hook':
                'Create a 30-second YouTube hook for [topic] that drives clicks and watch time.',

            'SEO Optimizer':
                'List keyword clusters and a meta description for [topic].',

            'Competitor Insight':
                'Compare my channel to [competitor] and recommend growth tactics.',

            'Content Calendar':
                'Build a weekly content calendar for [topic] with publishing dates and channel goals.'
        }