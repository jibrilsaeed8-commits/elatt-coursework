import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
from pathlib import Path
from datetime import datetime

from database import DatabaseManager
from settings import SettingsManager
from content_engine import ContentEngine
from export_manager import export_project


class CreatorOSUI:
    def __init__(self, root):
        self.root = root
        self.settings = SettingsManager()
        ctk.set_appearance_mode(self.settings.data.get('theme', 'dark'))
        ctk.set_default_color_theme('dark-blue')

        self.db = DatabaseManager()
        self.engine = ContentEngine()

        self.current_project_id = None
        self.current_output_textbox = None
        self.autosave_enabled = self.settings.data.get('autosave_enabled', True)
        self.notification_after_id = None

        self.setup_main_window()
        self.build_interface()
        self.show_page('Dashboard')
        self.schedule_autosave()

    def setup_main_window(self):
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(1, weight=1)

    def build_interface(self):
        self.sidebar_frame = ctk.CTkFrame(self.root, width=260, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky='nsew')
        self.sidebar_frame.grid_rowconfigure(12, weight=1)

        self.page_container = ctk.CTkFrame(self.root, corner_radius=0)
        self.page_container.grid(row=0, column=1, sticky='nsew', padx=(0, 10), pady=10)
        self.page_container.grid_rowconfigure(0, weight=1)
        self.page_container.grid_columnconfigure(0, weight=1)

        self.build_sidebar()
        self.build_header()
        self.build_pages()

    def build_sidebar(self):
        logo = ctk.CTkLabel(
            self.sidebar_frame,
            text='CreatorOS Lite',
            font=ctk.CTkFont(size=20, weight='bold'),
            anchor='w',
        )
        logo.grid(row=0, column=0, padx=20, pady=(24, 12), sticky='w')

        self.nav_buttons = {}
        pages = [
            'Dashboard',
            'Content Studio',
            'Script Studio',
            'SEO Studio',
            'Competitor Studio',
            'Planner Studio',
            'Trend Discovery',
            'Reply Studio',
            'Analytics',
            'Project History',
            'Settings',
        ]
        for index, page_name in enumerate(pages, start=1):
            btn = ctk.CTkButton(
                self.sidebar_frame,
                text=page_name,
                corner_radius=12,
                fg_color='transparent',
                hover_color='#2e2e2e',
                command=lambda page=page_name: self.show_page(page),
                anchor='w',
            )
            btn.grid(row=index, column=0, padx=18, pady=6, sticky='ew')
            self.nav_buttons[page_name] = btn

        self.theme_switch = ctk.CTkSwitch(
            self.sidebar_frame,
            text='Dark Mode',
            command=self.toggle_theme,
            progress_color='#2a9d8f',
            button_color='#1f6a8b',
        )
        self.theme_switch.grid(row=20, column=0, padx=18, pady=16, sticky='ew')
        self.theme_switch.select() if self.settings.data.get('theme', 'dark') == 'dark' else self.theme_switch.deselect()

    def build_header(self):
        self.header_frame = ctk.CTkFrame(self.page_container, fg_color='transparent')
        self.header_frame.grid(row=0, column=0, sticky='ew')
        self.header_frame.grid_columnconfigure(5, weight=1)

        self.project_name_entry = ctk.CTkEntry(self.header_frame, placeholder_text='Project name', width=280)
        self.project_name_entry.grid(row=0, column=0, padx=(16, 10), pady=10)

        self.project_studio = ctk.StringVar(value='Content Studio')
        self.project_stage_menu = ctk.CTkOptionMenu(
            self.header_frame,
            values=['Content Studio', 'Script Studio', 'SEO Studio', 'Competitor Studio', 'Planner Studio', 'Reply Studio'],
            variable=self.project_studio,
            width=180,
        )
        self.project_stage_menu.grid(row=0, column=1, padx=10, pady=10)

        self.save_button = ctk.CTkButton(
            self.header_frame,
            text='Save Project',
            command=self.save_current_project,
            width=140,
        )
        self.save_button.grid(row=0, column=2, padx=10, pady=10)

        self.export_button = ctk.CTkButton(
            self.header_frame,
            text='Export',
            command=self.export_current_project,
            width=100,
        )
        self.export_button.grid(row=0, column=3, padx=10, pady=10)

        self.search_entry = ctk.CTkEntry(self.header_frame, placeholder_text='Search projects or ideas...')
        self.search_entry.grid(row=0, column=4, padx=10, pady=10, sticky='ew')

        self.search_button = ctk.CTkButton(
            self.header_frame,
            text='Search',
            width=90,
            command=self.search_projects,
        )
        self.search_button.grid(row=0, column=5, padx=(0, 16), pady=10)

        self.notification_label = ctk.CTkLabel(self.page_container, text='', anchor='w')
        self.notification_label.grid(row=2, column=0, padx=16, pady=(0, 10), sticky='ew')

    def build_pages(self):
        self.pages = {}
        self.pages['Dashboard'] = self.build_dashboard_page()
        self.pages['Content Studio'] = self.build_content_studio_page()
        self.pages['Script Studio'] = self.build_script_studio_page()
        self.pages['SEO Studio'] = self.build_seo_studio_page()
        self.pages['Competitor Studio'] = self.build_competitor_page()
        self.pages['Planner Studio'] = self.build_planner_page()
        self.pages['Trend Discovery'] = self.build_trend_page()
        self.pages['Reply Studio'] = self.build_reply_studio_page()
        self.pages['Analytics'] = self.build_analytics_page()
        self.pages['Project History'] = self.build_projects_page()
        self.pages['Settings'] = self.build_settings_page()

    def show_page(self, page_name):
        if self.current_output_textbox:
            self.current_output_textbox.configure(state='normal')
        for name, page in self.pages.items():
            page.grid_forget()
        page = self.pages.get(page_name)
        if page:
            page.grid(row=1, column=0, sticky='nsew', padx=16, pady=(0, 16))
            self.current_page = page_name
            self.set_active_nav(page_name)
            self.update_page_state(page_name)

    def set_active_nav(self, page_name):
        for name, button in self.nav_buttons.items():
            button.configure(fg_color='transparent')
        active = self.nav_buttons.get(page_name)
        if active:
            active.configure(fg_color='#3a3a3a')

    def update_page_state(self, page_name):
        output = getattr(self, f'{page_name.lower().replace(" ", "_")}_output', None)
        if output:
            self.current_output_textbox = output
            self.current_output_textbox.configure(state='normal')
        else:
            self.current_output_textbox = None

    def show_notification(self, message, duration=None):
        self.notification_label.configure(text=message)
        if self.notification_after_id:
            self.page_container.after_cancel(self.notification_after_id)
        self.notification_after_id = self.page_container.after(
            duration or self.settings.data.get('notification_duration_ms', 3200),
            lambda: self.notification_label.configure(text=''),
        )

    def toggle_theme(self):
        mode = 'dark' if self.theme_switch.get() else 'light'
        ctk.set_appearance_mode(mode)
        self.settings.update('theme', mode)
        self.show_notification(f'{mode.title()} mode activated')

    def schedule_autosave(self):
        if self.autosave_enabled:
            self.page_container.after(self.settings.data.get('autosave_interval_seconds', 300) * 1000, self.autosave)

    def autosave(self):
        self.save_current_project(autosave=True)
        self.schedule_autosave()

    def save_current_project(self, autosave=False):
        if not self.current_output_textbox:
            self.show_notification('Nothing to save yet. Generate content first.')
            return

        name = self.project_name_entry.get().strip() or f'{self.current_page} Project'
        studio = self.project_studio.get()
        content = self.current_output_textbox.get('0.0', 'end').strip()
        details = f'Page: {self.current_page}'
        tags = studio
        status = 'Active'

        try:
            self.current_project_id = self.db.save_project(
                name=name,
                studio=studio,
                content=content,
                details=details,
                tags=tags,
                status=status,
                project_id=self.current_project_id,
            )
            self.db.add_history(self.current_project_id, 'Auto-save' if autosave else 'Save', f'Saved content for {self.current_page}')
            if not autosave:
                self.show_notification(f'Project saved as "{name}"')
        except Exception as exc:
            self.show_notification(f'Error saving project: {exc}')

    def export_current_project(self):
        if not self.current_output_textbox:
            self.show_notification('Generate content before exporting.')
            return

        title = self.project_name_entry.get().strip() or f'{self.current_page} Export'
        content = self.current_output_textbox.get('0.0', 'end').strip()
        folder = Path(self.settings.data.get('default_export_folder', Path.cwd()))
        folder.mkdir(parents=True, exist_ok=True)

        file_type = 'docx'
        if self.current_page == 'Dashboard':
            file_type = 'txt'
        export_file = folder / f'{title.replace(" ", "_")}.{file_type}'

        try:
            export_project(str(export_file), title, content, file_type=file_type)
            self.show_notification(f'Exported to {export_file.name}')
        except Exception as exc:
            self.show_notification(f'Export failed: {exc}')

    def search_projects(self):
        query = self.search_entry.get().strip()
        if not query:
            self.show_notification('Enter a search keyword.')
            return
        results = self.db.search_projects(query)
        self.render_project_search(results)
        self.show_notification(f'Found {len(results)} matching projects')

    def build_dashboard_page(self):
        frame = ctk.CTkFrame(self.page_container)
        frame.grid_columnconfigure((0, 1), weight=1)

        summary = self.db.get_summary_metrics()
        cards = [
            ('Projects', summary['project_count']),
            ('Active', summary['active_projects']),
            ('Completed', summary['completed_projects']),
        ]
        for index, (title, value) in enumerate(cards):
            card = ctk.CTkFrame(frame, corner_radius=16, fg_color='#2e2e2e')
            card.grid(row=0, column=index, padx=10, pady=(10, 6), sticky='nsew')
            ctk.CTkLabel(card, text=title, font=ctk.CTkFont(size=16, weight='bold')).pack(padx=12, pady=(14, 4), anchor='w')
            ctk.CTkLabel(card, text=str(value), font=ctk.CTkFont(size=38, weight='bold')).pack(padx=12, pady=(0, 14), anchor='w')

        activity_box = ctk.CTkFrame(frame, corner_radius=16)
        activity_box.grid(row=1, column=0, columnspan=3, padx=10, pady=10, sticky='nsew')
        activity_box.grid_rowconfigure(0, weight=1)
        activity_box.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(activity_box, text='Quick Launch & Insights', font=ctk.CTkFont(size=18, weight='bold')).grid(row=0, column=0, padx=16, pady=(16, 8), sticky='w')
        dashboard_text = ctk.CTkTextbox(activity_box, width=1040, height=260)
        dashboard_text.grid(row=1, column=0, padx=16, pady=(0, 16), sticky='nsew')
        insight_text = (
            'CreatorOS Lite is ready for your next project. Use the sidebar to switch between studios, '
            'build scripts, fine-tune SEO, analyze competitors, track plans, and export professional deliverables. '
            'All generation is powered by the Google Gemini API.'
        )
        dashboard_text.insert('0.0', insight_text)
        dashboard_text.configure(state='disabled')
        self.dashboard_output = dashboard_text
        return frame

    def build_content_studio_page(self):
        frame = ctk.CTkFrame(self.page_container)
        frame.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(frame, text='Content Studio', font=ctk.CTkFont(size=22, weight='bold')).grid(row=0, column=0, columnspan=2, sticky='w', padx=16, pady=(16, 8))
        self.content_topic_entry = ctk.CTkEntry(frame, placeholder_text='Enter a topic, niche, or campaign brief')
        self.content_topic_entry.grid(row=1, column=0, columnspan=2, padx=16, pady=8, sticky='ew')

        self.content_style = ctk.CTkOptionMenu(frame, values=['Modern', 'Bold', 'Professional', 'Conversational'], width=180)
        self.content_style.grid(row=2, column=0, padx=16, pady=8, sticky='w')

        self.content_length = ctk.CTkOptionMenu(frame, values=['3 ideas', '5 ideas', '7 ideas'], width=180)
        self.content_length.grid(row=2, column=1, padx=16, pady=8, sticky='w')

        action_frame = ctk.CTkFrame(frame, fg_color='transparent')
        action_frame.grid(row=3, column=0, columnspan=2, padx=16, pady=8, sticky='ew')
        action_frame.grid_columnconfigure((0, 1, 2), weight=1)

        ctk.CTkButton(action_frame, text='Generate Video Ideas', command=self.generate_video_ideas).grid(row=0, column=0, padx=6, pady=6, sticky='ew')
        ctk.CTkButton(action_frame, text='Generate Titles + Descriptions', command=self.generate_titles_descriptions).grid(row=0, column=1, padx=6, pady=6, sticky='ew')
        ctk.CTkButton(action_frame, text='Generate Hashtags', command=self.generate_hashtags).grid(row=0, column=2, padx=6, pady=6, sticky='ew')

        output_frame = ctk.CTkFrame(frame)
        output_frame.grid(row=4, column=0, columnspan=2, padx=16, pady=(0, 16), sticky='nsew')
        output_frame.grid_rowconfigure(0, weight=1)
        output_frame.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(output_frame, text='Studio Output', font=ctk.CTkFont(size=16, weight='bold')).grid(row=0, column=0, sticky='w', padx=12, pady=8)
        content_output = ctk.CTkTextbox(output_frame, width=1040, height=370)
        content_output.grid(row=1, column=0, padx=12, pady=(0, 16), sticky='nsew')
        self.content_studio_output = content_output
        return frame

    def build_script_studio_page(self):
        frame = ctk.CTkFrame(self.page_container)
        frame.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(frame, text='Script Studio', font=ctk.CTkFont(size=22, weight='bold')).grid(row=0, column=0, columnspan=2, sticky='w', padx=16, pady=(16, 8))
        self.script_topic_entry = ctk.CTkEntry(frame, placeholder_text='Enter a topic or keywords for script generation')
        self.script_topic_entry.grid(row=1, column=0, columnspan=2, padx=16, pady=8, sticky='ew')

        self.script_type = ctk.CTkOptionMenu(frame, values=['Long-form Script', 'Shorts Script', 'Hook', 'CTA'], width=220)
        self.script_type.grid(row=2, column=0, padx=16, pady=8, sticky='w')

        self.script_tone = ctk.CTkOptionMenu(frame, values=['Inspirational', 'Direct', 'Educational', 'Conversational'], width=220)
        self.script_tone.grid(row=2, column=1, padx=16, pady=8, sticky='w')

        ctk.CTkButton(frame, text='Generate Script', command=self.generate_script).grid(row=3, column=0, columnspan=2, padx=16, pady=10, sticky='ew')

        output_frame = ctk.CTkFrame(frame)
        output_frame.grid(row=4, column=0, columnspan=2, padx=16, pady=(0, 16), sticky='nsew')
        output_frame.grid_rowconfigure(0, weight=1)
        output_frame.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(output_frame, text='Script Output', font=ctk.CTkFont(size=16, weight='bold')).grid(row=0, column=0, sticky='w', padx=12, pady=8)
        script_output = ctk.CTkTextbox(output_frame, width=1040, height=370)
        script_output.grid(row=1, column=0, padx=12, pady=(0, 16), sticky='nsew')
        self.script_studio_output = script_output
        return frame

    def build_seo_studio_page(self):
        frame = ctk.CTkFrame(self.page_container)
        frame.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(frame, text='SEO Studio', font=ctk.CTkFont(size=22, weight='bold')).grid(row=0, column=0, columnspan=2, sticky='w', padx=16, pady=(16, 8))
        self.seo_topic_entry = ctk.CTkEntry(frame, placeholder_text='Publisher, topic, or keyword cluster')
        self.seo_topic_entry.grid(row=1, column=0, columnspan=2, padx=16, pady=8, sticky='ew')

        ctk.CTkButton(frame, text='Generate SEO Report', command=self.generate_seo_report).grid(row=2, column=0, columnspan=2, padx=16, pady=10, sticky='ew')

        output_frame = ctk.CTkFrame(frame)
        output_frame.grid(row=3, column=0, columnspan=2, padx=16, pady=(0, 16), sticky='nsew')
        output_frame.grid_rowconfigure(0, weight=1)
        output_frame.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(output_frame, text='SEO Output', font=ctk.CTkFont(size=16, weight='bold')).grid(row=0, column=0, sticky='w', padx=12, pady=8)
        seo_output = ctk.CTkTextbox(output_frame, width=1040, height=370)
        seo_output.grid(row=1, column=0, padx=12, pady=(0, 16), sticky='nsew')
        self.seo_studio_output = seo_output
        return frame

    def build_competitor_page(self):
        frame = ctk.CTkFrame(self.page_container)
        frame.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(frame, text='Competitor Studio', font=ctk.CTkFont(size=22, weight='bold')).grid(row=0, column=0, columnspan=2, sticky='w', padx=16, pady=(16, 8))
        self.competitor_entry = ctk.CTkEntry(frame, placeholder_text='Enter a competitor channel or brand')
        self.competitor_entry.grid(row=1, column=0, columnspan=2, padx=16, pady=8, sticky='ew')

        ctk.CTkButton(frame, text='Analyze Competitor', command=self.generate_competitor_analysis).grid(row=2, column=0, columnspan=2, padx=16, pady=10, sticky='ew')

        output_frame = ctk.CTkFrame(frame)
        output_frame.grid(row=3, column=0, columnspan=2, padx=16, pady=(0, 16), sticky='nsew')
        output_frame.grid_rowconfigure(0, weight=1)
        output_frame.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(output_frame, text='Competitor Insights', font=ctk.CTkFont(size=16, weight='bold')).grid(row=0, column=0, sticky='w', padx=12, pady=8)
        competitor_output = ctk.CTkTextbox(output_frame, width=1040, height=370)
        competitor_output.grid(row=1, column=0, padx=12, pady=(0, 16), sticky='nsew')
        self.competitor_studio_output = competitor_output
        return frame

    def build_planner_page(self):
        frame = ctk.CTkFrame(self.page_container)
        frame.grid_columnconfigure((0, 1), weight=1)

        ctk.CTkLabel(frame, text='Planner Studio', font=ctk.CTkFont(size=22, weight='bold')).grid(row=0, column=0, columnspan=2, sticky='w', padx=16, pady=(16, 8))
        self.plan_goal_entry = ctk.CTkEntry(frame, placeholder_text='What is your creator goal for this week?')
        self.plan_goal_entry.grid(row=1, column=0, columnspan=2, padx=16, pady=8, sticky='ew')

        ctk.CTkButton(frame, text='Build Weekly Plan', command=self.generate_weekly_plan).grid(row=2, column=0, columnspan=2, padx=16, pady=10, sticky='ew')

        left_frame = ctk.CTkFrame(frame)
        right_frame = ctk.CTkFrame(frame)
        left_frame.grid(row=3, column=0, padx=16, pady=(0, 16), sticky='nsew')
        right_frame.grid(row=3, column=1, padx=16, pady=(0, 16), sticky='nsew')
        left_frame.grid_rowconfigure(0, weight=1)
        right_frame.grid_rowconfigure(0, weight=1)
        left_frame.grid_columnconfigure(0, weight=1)
        right_frame.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(left_frame, text='Weekly Content Calendar', font=ctk.CTkFont(size=16, weight='bold')).grid(row=0, column=0, padx=12, pady=12, sticky='w')
        weekly_output = ctk.CTkTextbox(left_frame, width=500, height=320)
        weekly_output.grid(row=1, column=0, padx=12, pady=(0, 12), sticky='nsew')

        ctk.CTkLabel(right_frame, text='Content Pipeline Board', font=ctk.CTkFont(size=16, weight='bold')).grid(row=0, column=0, padx=12, pady=12, sticky='w')
        pipeline_output = ctk.CTkTextbox(right_frame, width=500, height=320)
        pipeline_output.grid(row=1, column=0, padx=12, pady=(0, 12), sticky='nsew')

        self.planner_output = weekly_output
        self.pipeline_output = pipeline_output
        return frame

    def build_trend_page(self):
        frame = ctk.CTkFrame(self.page_container)
        frame.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(frame, text='Trend Discovery', font=ctk.CTkFont(size=22, weight='bold')).grid(row=0, column=0, sticky='w', padx=16, pady=(16, 8))
        self.trend_topic_entry = ctk.CTkEntry(frame, placeholder_text='Enter a niche or creator category')
        self.trend_topic_entry.grid(row=1, column=0, padx=16, pady=8, sticky='ew')

        ctk.CTkButton(frame, text='Discover Trends', command=self.generate_trends).grid(row=2, column=0, padx=16, pady=10, sticky='ew')

        trend_output = ctk.CTkTextbox(frame, width=1040, height=440)
        trend_output.grid(row=3, column=0, padx=16, pady=(0, 16), sticky='nsew')
        self.trend_output = trend_output
        return frame

    def build_reply_studio_page(self):
        frame = ctk.CTkFrame(self.page_container)
        frame.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(frame, text='Reply Studio', font=ctk.CTkFont(size=22, weight='bold')).grid(row=0, column=0, columnspan=2, sticky='w', padx=16, pady=(16, 8))
        self.reply_comment_entry = ctk.CTkEntry(frame, placeholder_text='Paste a viewer comment to reply to')
        self.reply_comment_entry.grid(row=1, column=0, columnspan=2, padx=16, pady=8, sticky='ew')

        self.reply_video_entry = ctk.CTkEntry(frame, placeholder_text='Optional: what was the video about?')
        self.reply_video_entry.grid(row=2, column=0, columnspan=2, padx=16, pady=8, sticky='ew')

        self.reply_tone = ctk.CTkOptionMenu(frame, values=['Friendly', 'Professional', 'Playful', 'Supportive'], width=180)
        self.reply_tone.grid(row=3, column=0, padx=16, pady=8, sticky='w')

        ctk.CTkButton(frame, text='Generate Replies', command=self.generate_comment_replies).grid(row=4, column=0, columnspan=2, padx=16, pady=10, sticky='ew')

        output_frame = ctk.CTkFrame(frame)
        output_frame.grid(row=5, column=0, columnspan=2, padx=16, pady=(0, 16), sticky='nsew')
        output_frame.grid_rowconfigure(0, weight=1)
        output_frame.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(output_frame, text='Reply Options', font=ctk.CTkFont(size=16, weight='bold')).grid(row=0, column=0, sticky='w', padx=12, pady=8)
        reply_output = ctk.CTkTextbox(output_frame, width=1040, height=340)
        reply_output.grid(row=1, column=0, padx=12, pady=(0, 16), sticky='nsew')
        self.reply_studio_output = reply_output
        return frame

    def build_analytics_page(self):
        frame = ctk.CTkFrame(self.page_container)
        frame.grid_columnconfigure((0, 1), weight=1)

        ctk.CTkLabel(frame, text='Analytics Dashboard', font=ctk.CTkFont(size=22, weight='bold')).grid(row=0, column=0, columnspan=2, sticky='w', padx=16, pady=(16, 8))

        summary = self.db.get_summary_metrics()
        analytics_text = (
            f'Total projects: {summary["project_count"]}\n'
            f'Active projects: {summary["active_projects"]}\n'
            f'Completed projects: {summary["completed_projects"]}\n'
            'Use the Creator Score to benchmark your performance and focus on momentum metrics.'
        )

        analytics_output = ctk.CTkTextbox(frame, width=1040, height=520)
        analytics_output.grid(row=1, column=0, columnspan=2, padx=16, pady=(0, 16), sticky='nsew')
        analytics_output.insert('0.0', analytics_text)
        analytics_output.configure(state='disabled')
        self.analytics_output = analytics_output
        return frame

    def build_projects_page(self):
        frame = ctk.CTkFrame(self.page_container)
        frame.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(frame, text='Project History', font=ctk.CTkFont(size=22, weight='bold')).grid(row=0, column=0, columnspan=2, sticky='w', padx=16, pady=(16, 8))

        list_frame = ctk.CTkFrame(frame)
        list_frame.grid(row=1, column=0, padx=16, pady=16, sticky='ns')
        list_frame.grid_rowconfigure(0, weight=1)
        list_frame.grid_columnconfigure(0, weight=1)

        projects_list = tk.Listbox(list_frame, bg='#1f1f1f', fg='white', selectbackground='#2a9d8f', height=18)
        projects_list.grid(row=0, column=0, sticky='nsew', padx=12, pady=12)
        projects_list.bind('<<ListboxSelect>>', self.handle_project_selection)
        self.project_listbox = projects_list

        detail_frame = ctk.CTkFrame(frame)
        detail_frame.grid(row=1, column=1, padx=16, pady=16, sticky='nsew')
        detail_frame.grid_rowconfigure(1, weight=1)
        detail_frame.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(detail_frame, text='Selected Project Details', font=ctk.CTkFont(size=18, weight='bold')).grid(row=0, column=0, sticky='w', padx=12, pady=12)
        project_detail = ctk.CTkTextbox(detail_frame, width=740, height=520)
        project_detail.grid(row=1, column=0, padx=12, pady=(0, 12), sticky='nsew')
        self.project_detail_output = project_detail
        self.load_recent_projects()
        return frame

    def build_settings_page(self):
        frame = ctk.CTkFrame(self.page_container)
        frame.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(frame, text='Settings', font=ctk.CTkFont(size=22, weight='bold')).grid(row=0, column=0, columnspan=2, sticky='w', padx=16, pady=(16, 8))

        ctk.CTkLabel(frame, text='Default Export Folder').grid(row=1, column=0, sticky='w', padx=16, pady=6)
        self.export_folder_entry = ctk.CTkEntry(frame, placeholder_text=str(Path.cwd()))
        self.export_folder_entry.insert(0, self.settings.data.get('default_export_folder', str(Path.cwd())))
        self.export_folder_entry.grid(row=1, column=1, padx=16, pady=6, sticky='ew')

        self.autosave_switch = ctk.CTkSwitch(frame, text='Enable Auto Save', command=self.toggle_autosave)
        if self.autosave_enabled:
            self.autosave_switch.select()
        else:
            self.autosave_switch.deselect()
        self.autosave_switch.grid(row=3, column=0, padx=16, pady=12, sticky='w')

        ctk.CTkButton(frame, text='Save Settings', command=self.save_settings).grid(row=2, column=0, columnspan=2, padx=16, pady=12, sticky='ew')

        templates = ctk.CTkTextbox(frame, width=1040, height=320)
        templates.grid(row=3, column=0, columnspan=2, padx=16, pady=(0, 16), sticky='nsew')
        templates.insert('0.0', self.format_prompt_templates())
        templates.configure(state='disabled')
        return frame

    def format_prompt_templates(self):
        template_map = self.engine.prompt_templates()
        output = ['Prompt Templates:']
        for name, template in template_map.items():
            output.append(f'- {name}: {template}')
        return '\n'.join(output)

    def toggle_autosave(self):
        self.autosave_enabled = self.autosave_switch.get()
        self.settings.update('autosave_enabled', self.autosave_enabled)
        self.show_notification('Auto-save enabled' if self.autosave_enabled else 'Auto-save disabled')

    def save_settings(self):
        folder = self.export_folder_entry.get().strip()
        if folder:
            Path(folder).mkdir(parents=True, exist_ok=True)
        self.settings.update('default_export_folder', folder or str(Path.cwd()))
        self.autosave_enabled = self.autosave_switch.get()
        self.settings.update('autosave_enabled', self.autosave_enabled)
        self.show_notification('Settings saved successfully')

    def load_recent_projects(self):
        self.project_listbox.delete(0, tk.END)
        recent = self.db.get_recent_projects(12)
        self.project_index_map = {}
        for index, project in enumerate(recent):
            display = f'{project["id"]}: {project["name"]} ({project["studio"]})'
            self.project_listbox.insert(tk.END, display)
            self.project_index_map[index] = project['id']

    def render_project_search(self, results):
        self.project_listbox.delete(0, tk.END)
        self.project_index_map = {}
        for index, project in enumerate(results):
            display = f'{project["id"]}: {project["name"]} ({project["studio"]})'
            self.project_listbox.insert(tk.END, display)
            self.project_index_map[index] = project['id']

    def handle_project_selection(self, event):
        selection = event.widget.curselection()
        if not selection:
            return
        index = selection[0]
        project_id = self.project_index_map.get(index)
        project = self.db.get_project(project_id)
        if project:
            self.current_project_id = project_id
            self.project_name_entry.delete(0, tk.END)
            self.project_name_entry.insert(0, project['name'])
            self.project_studio.set(project['studio'])
            self.project_detail_output.configure(state='normal')
            self.project_detail_output.delete('0.0', 'end')
            self.project_detail_output.insert('0.0', project['content'] or project['details'] or 'No content available.')
            self.project_detail_output.configure(state='disabled')
            self.show_notification(f'Loaded project "{project["name"]}"')

    def generate_video_ideas(self):
        topic = self.content_topic_entry.get().strip()
        if not topic:
            self.show_notification('Provide a topic or campaign brief.')
            return
        output = self.engine.generate_video_ideas(topic, tone=self.content_style.get(), length=self.content_length.get())
        self.update_output(self.content_studio_output, output)

    def generate_titles_descriptions(self):
        topic = self.content_topic_entry.get().strip()
        if not topic:
            self.show_notification('Enter a topic to generate titles.')
            return
        output = self.engine.generate_video_ideas(topic, tone=self.content_style.get(), length='7 ideas')
        self.update_output(self.content_studio_output, output)

    def generate_hashtags(self):
        topic = self.content_topic_entry.get().strip()
        if not topic:
            self.show_notification('Enter a topic to generate hashtags.')
            return
        prompt = f'Create 20 relevant hashtags for the topic "{topic}" that creators can use in video posts.'
        output = self.engine.ai.generate(prompt)
        self.update_output(self.content_studio_output, output)

    def generate_script(self):
        topic = self.script_topic_entry.get().strip()
        if not topic:
            self.show_notification('Enter a topic to generate a script.')
            return
        script_type = self.script_type.get()
        output = self.engine.generate_script(topic, script_type=script_type)
        self.update_output(self.script_studio_output, output)

    def generate_seo_report(self):
        topic = self.seo_topic_entry.get().strip()
        if not topic:
            self.show_notification('Enter a topic for SEO analysis.')
            return
        output = self.engine.generate_seo_report(topic)
        self.update_output(self.seo_studio_output, output)

    def generate_competitor_analysis(self):
        competitor = self.competitor_entry.get().strip()
        if not competitor:
            self.show_notification('Enter a competitor to analyze.')
            return
        output = self.engine.generate_competitor_analysis(competitor)
        self.update_output(self.competitor_studio_output, output)

    def generate_weekly_plan(self):
        goal = self.plan_goal_entry.get().strip() or 'creator productivity and content growth'
        prompt = f'Create a weekly content plan and task list for {goal}. Include goals, publishing cadence, and creator reminders.'
        output = self.engine.ai.generate(prompt)
        self.update_output(self.planner_output, output)
        pipeline = self.engine.build_content_pipeline(goal)
        self.update_output(self.pipeline_output, pipeline)

    def generate_trends(self):
        niche = self.trend_topic_entry.get().strip() or 'creator economy'
        output = self.engine.generate_trend_insights(niche=niche)
        self.update_output(self.trend_output, output)

    def generate_comment_replies(self):
        comment = self.reply_comment_entry.get().strip()
        if not comment:
            self.show_notification('Paste a viewer comment to reply to.')
            return
        output = self.engine.generate_comment_replies(
            comment,
            tone=self.reply_tone.get(),
            video_topic=self.reply_video_entry.get().strip(),
        )
        self.update_output(self.reply_studio_output, output)

    def update_output(self, textbox, text):
        textbox.configure(state='normal')
        textbox.delete('0.0', 'end')
        textbox.insert('0.0', text)
        textbox.configure(state='normal')
        self.current_output_textbox = textbox


