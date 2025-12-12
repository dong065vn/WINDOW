# -*- coding: utf-8 -*-
"""
Windows Performance Optimizer Pro
Modern UI Design - Light Theme with Cards
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import threading
import psutil
import os
import sys
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.languages import LANGUAGES, get_text
from src.optimizations import get_optimizations
from src.commands import OptimizationCommands


class ModernColors:
    """Modern Light Theme Colors"""
    BG_MAIN = '#f0f4f8'
    BG_CARD = '#ffffff'
    BG_SIDEBAR = '#f8fafc'
    BG_HOVER = '#e2e8f0'
    
    PRIMARY = '#2196F3'
    PRIMARY_DARK = '#1976D2'
    SUCCESS = '#4CAF50'
    WARNING = '#FF9800'
    DANGER = '#f44336'
    PURPLE = '#9C27B0'
    CYAN = '#00BCD4'
    
    TEXT_PRIMARY = '#1a202c'
    TEXT_SECONDARY = '#64748b'
    TEXT_MUTED = '#94a3b8'
    
    BORDER = '#e2e8f0'


class PerformanceOptimizer:
    def __init__(self, root, lang='en'):
        self.root = root
        self.lang = lang
        self.texts = LANGUAGES.get(lang, LANGUAGES['en'])
        self.colors = ModernColors()
        
        self.root.title(self.get_text('app_title'))
        self.root.geometry("1100x750")
        self.root.configure(bg=self.colors.BG_MAIN)
        self.root.minsize(900, 600)
        
        self.commands = OptimizationCommands(self)
        self.current_tab = 'safe'
        self.tab_buttons = {}
        self.tab_frames = {}
        
        self.create_ui()
        self.start_monitoring()
    
    def get_text(self, key):
        return self.texts.get(key, key)
    
    def create_ui(self):
        # Header with System Status
        self.create_header()
        
        # Main content (full width - no left panel)
        main = tk.Frame(self.root, bg=self.colors.BG_CARD)
        main.pack(fill='both', expand=True, padx=25, pady=(0, 25))
        
        # Content panel (full width)
        self.create_content_panel(main)
    
    def create_header(self):
        """Header with System Status"""
        header = tk.Frame(self.root, bg=self.colors.BG_CARD, height=70)
        header.pack(fill='x', padx=25, pady=(25, 15))
        header.pack_propagate(False)
        
        # Left - Logo
        left = tk.Frame(header, bg=self.colors.BG_CARD)
        left.pack(side='left', padx=20, pady=15)
        
        logo = tk.Label(left, text="⚡", font=('Segoe UI', 20),
                       bg=self.colors.BG_CARD, fg=self.colors.PRIMARY)
        logo.pack(side='left')
        
        title = tk.Label(left, text="Windows Optimizer Pro",
                        font=('Segoe UI', 14, 'bold'),
                        bg=self.colors.BG_CARD, fg=self.colors.TEXT_PRIMARY)
        title.pack(side='left', padx=(8, 0))
        
        # Right - System Status
        right = tk.Frame(header, bg=self.colors.BG_CARD)
        right.pack(side='right', padx=20, pady=15)
        
        # Language
        lang_text = "🇬🇧 EN" if self.lang == 'en' else "🇻🇳 VI"
        lang_label = tk.Label(right, text=lang_text,
                             font=('Segoe UI', 10, 'bold'),
                             bg=self.colors.BG_SIDEBAR, fg=self.colors.TEXT_PRIMARY,
                             padx=10, pady=5)
        lang_label.pack(side='right', padx=(15, 0))
        
        # Separator
        sep = tk.Frame(right, bg=self.colors.BORDER, width=1, height=30)
        sep.pack(side='right', padx=15)
        
        # Disk
        disk_frame = tk.Frame(right, bg=self.colors.BG_CARD)
        disk_frame.pack(side='right', padx=10)
        tk.Label(disk_frame, text="Disk", font=('Segoe UI', 9),
                bg=self.colors.BG_CARD, fg=self.colors.TEXT_MUTED).pack()
        self.disk_label = tk.Label(disk_frame, text="--%",
                                  font=('Segoe UI', 12, 'bold'),
                                  bg=self.colors.BG_CARD, fg=self.colors.SUCCESS)
        self.disk_label.pack()
        
        # RAM
        ram_frame = tk.Frame(right, bg=self.colors.BG_CARD)
        ram_frame.pack(side='right', padx=10)
        tk.Label(ram_frame, text="RAM", font=('Segoe UI', 9),
                bg=self.colors.BG_CARD, fg=self.colors.TEXT_MUTED).pack()
        self.ram_label = tk.Label(ram_frame, text="--%",
                                 font=('Segoe UI', 12, 'bold'),
                                 bg=self.colors.BG_CARD, fg=self.colors.SUCCESS)
        self.ram_label.pack()
        
        # CPU
        cpu_frame = tk.Frame(right, bg=self.colors.BG_CARD)
        cpu_frame.pack(side='right', padx=10)
        tk.Label(cpu_frame, text="CPU", font=('Segoe UI', 9),
                bg=self.colors.BG_CARD, fg=self.colors.TEXT_MUTED).pack()
        self.cpu_label = tk.Label(cpu_frame, text="--%",
                                 font=('Segoe UI', 12, 'bold'),
                                 bg=self.colors.BG_CARD, fg=self.colors.SUCCESS)
        self.cpu_label.pack()
        
        # Status icon
        status_icon = tk.Label(right, text="📊", font=('Segoe UI', 16),
                              bg=self.colors.BG_CARD)
        status_icon.pack(side='right', padx=(0, 5))
    
    def create_content_panel(self, parent):
        """Main content panel with tabs (full width)"""
        # Tab navigation
        self.create_tab_nav(parent)
        
        # Content
        self.content_frame = tk.Frame(parent, bg=self.colors.BG_CARD)
        self.content_frame.pack(fill='both', expand=True, padx=20, pady=(0, 20))
        
        self.create_all_tabs()
        self.show_tab('game_boost')
    
    def create_tab_nav(self, parent):
        """Tab navigation bar"""
        nav = tk.Frame(parent, bg=self.colors.BG_CARD)
        nav.pack(fill='x', padx=20, pady=20)
        
        tabs = [
            ('game_boost', '🎮 Game Boost'),
            ('safe', '✅ Safe'),
            ('cpu', '🔥 CPU'),
            ('ram', '💾 RAM'),
            ('disk', '💿 Disk'),
            ('network', '🌐 Network'),
            ('gaming', '🎮 Gaming'),
            ('advanced', '⚙️ Advanced'),
            ('monitor', '📊 Monitor'),
        ]
        
        for tab_id, tab_text in tabs:
            is_active = tab_id == 'safe'
            btn = tk.Button(nav, text=tab_text,
                          font=('Segoe UI', 10),
                          bg=self.colors.PRIMARY if is_active else self.colors.BG_SIDEBAR,
                          fg='white' if is_active else self.colors.TEXT_PRIMARY,
                          padx=12, pady=8, relief='flat', cursor='hand2',
                          command=lambda t=tab_id: self.show_tab(t))
            btn.pack(side='left', padx=(0, 8))
            self.tab_buttons[tab_id] = btn
    
    def create_all_tabs(self):
        """Create all tab contents"""
        opts = get_optimizations(self.lang)
        
        self.tab_frames['game_boost'] = self.create_opt_tab(opts['game_boost'], 'title_game_boost')
        self.tab_frames['safe'] = self.create_opt_tab(opts['safe'], 'title_safe')
        self.tab_frames['cpu'] = self.create_opt_tab(opts['cpu'], 'title_cpu')
        self.tab_frames['ram'] = self.create_opt_tab(opts['ram'], 'title_ram')
        self.tab_frames['disk'] = self.create_opt_tab(opts['disk'], 'title_disk')
        self.tab_frames['network'] = self.create_opt_tab(opts['network'], 'title_network')
        self.tab_frames['gaming'] = self.create_opt_tab(opts['gaming'], 'title_gaming')
        self.tab_frames['advanced'] = self.create_opt_tab(opts['advanced'], 'title_advanced')
        self.tab_frames['monitor'] = self.create_monitor_tab()
    
    def create_opt_tab(self, options, title_key):
        """Create optimization tab with scrollable cards"""
        frame = tk.Frame(self.content_frame, bg=self.colors.BG_CARD)
        
        # Title
        tk.Label(frame, text=self.get_text(title_key),
                font=('Segoe UI', 14, 'bold'),
                bg=self.colors.BG_CARD, fg=self.colors.TEXT_PRIMARY).pack(anchor='w', pady=(0, 15))
        
        # Scrollable area
        container = tk.Frame(frame, bg=self.colors.BG_CARD)
        container.pack(fill='both', expand=True)
        
        canvas = tk.Canvas(container, bg=self.colors.BG_CARD, highlightthickness=0)
        scrollbar = ttk.Scrollbar(container, orient='vertical', command=canvas.yview)
        
        scrollable = tk.Frame(canvas, bg=self.colors.BG_CARD)
        scrollable.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        
        win = canvas.create_window((0, 0), window=scrollable, anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(win, width=e.width))
        
        scrollbar.pack(side='right', fill='y')
        canvas.pack(side='left', fill='both', expand=True)
        
        # Cards
        self.create_cards(scrollable, options)
        
        return frame
    
    def create_cards(self, parent, options):
        """Create option cards"""
        colors = {
            'GAME ON': '#4CAF50', 'GAME OFF': '#f44336',  # Green for ON, Red for OFF
            'SAFE': self.colors.CYAN, 'AN TOÀN': self.colors.CYAN,
            'LOW': self.colors.SUCCESS, 'THẤP': self.colors.SUCCESS,
            'MEDIUM': self.colors.WARNING, 'TRUNG BÌNH': self.colors.WARNING,
            'HIGH': '#f97316', 'CAO': '#f97316',
            'VERY HIGH': self.colors.DANGER, 'RẤT CAO': self.colors.DANGER,
            'EXTREME': self.colors.PURPLE, 'CỰC MẠNH': self.colors.PURPLE
        }
        
        for opt in options:
            card = tk.Frame(parent, bg=self.colors.BG_SIDEBAR)
            card.pack(fill='x', pady=4, padx=2)
            
            inner = tk.Frame(card, bg=self.colors.BG_SIDEBAR)
            inner.pack(fill='x', padx=15, pady=12)
            
            # Badge
            color = colors.get(opt['impact'], self.colors.TEXT_MUTED)
            tk.Label(inner, text=opt['impact'],
                    font=('Segoe UI', 8, 'bold'),
                    bg=color, fg='white',
                    padx=10, pady=4).pack(side='left', padx=(0, 15))
            
            # Info
            info = tk.Frame(inner, bg=self.colors.BG_SIDEBAR)
            info.pack(side='left', fill='x', expand=True)
            
            tk.Label(info, text=opt['name'],
                    font=('Segoe UI', 11, 'bold'),
                    bg=self.colors.BG_SIDEBAR, fg=self.colors.TEXT_PRIMARY,
                    anchor='w').pack(fill='x')
            
            tk.Label(info, text=opt['desc'],
                    font=('Segoe UI', 9),
                    bg=self.colors.BG_SIDEBAR, fg=self.colors.TEXT_SECONDARY,
                    anchor='w').pack(fill='x')
            
            # Button
            func = getattr(self.commands, opt['func'], None)
            tk.Button(inner, text=self.get_text('btn_apply'),
                     font=('Segoe UI', 10, 'bold'),
                     bg=self.colors.PRIMARY, fg='white',
                     padx=20, pady=6, relief='flat', cursor='hand2',
                     activebackground=self.colors.PRIMARY_DARK,
                     command=func if func else lambda: None).pack(side='right')
    
    def create_monitor_tab(self):
        """Monitor tab"""
        frame = tk.Frame(self.content_frame, bg=self.colors.BG_CARD)
        
        tk.Label(frame, text=self.get_text('title_monitoring'),
                font=('Segoe UI', 14, 'bold'),
                bg=self.colors.BG_CARD, fg=self.colors.TEXT_PRIMARY).pack(anchor='w', pady=(0, 15))
        
        # Log
        log_frame = tk.Frame(frame, bg=self.colors.BG_SIDEBAR)
        log_frame.pack(fill='both', expand=True)
        
        self.log_text = scrolledtext.ScrolledText(log_frame,
                                                  bg='#1e293b', fg='#22c55e',
                                                  font=('Consolas', 10),
                                                  relief='flat')
        self.log_text.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Buttons
        btns = tk.Frame(frame, bg=self.colors.BG_CARD)
        btns.pack(fill='x', pady=(15, 0))
        
        for text, cmd in [(self.get_text('btn_clear_log'), self.clear_log),
                         (self.get_text('btn_export_log'), self.export_log),
                         (self.get_text('btn_refresh'), self.refresh_stats)]:
            tk.Button(btns, text=text, font=('Segoe UI', 10),
                     bg=self.colors.BG_SIDEBAR, fg=self.colors.TEXT_PRIMARY,
                     padx=15, pady=8, relief='flat', cursor='hand2',
                     command=cmd).pack(side='left', padx=(0, 10))
        
        return frame
    
    def show_tab(self, tab_id):
        """Show selected tab"""
        for f in self.tab_frames.values():
            f.pack_forget()
        
        for tid, btn in self.tab_buttons.items():
            if tid == tab_id:
                btn.configure(bg=self.colors.PRIMARY, fg='white')
            else:
                btn.configure(bg=self.colors.BG_SIDEBAR, fg=self.colors.TEXT_PRIMARY)
        
        if tab_id in self.tab_frames:
            self.tab_frames[tab_id].pack(fill='both', expand=True)
        
        self.current_tab = tab_id
    
    def log(self, message, level='INFO'):
        timestamp = datetime.now().strftime('%H:%M:%S')
        self.log_text.insert(tk.END, f"[{timestamp}] [{level}] {message}\n")
        self.log_text.see(tk.END)
        self.root.update()
    
    def clear_log(self):
        self.log_text.delete(1.0, tk.END)
        self.log(self.get_text('msg_log_cleared'), "INFO")
    
    def export_log(self):
        try:
            filename = 'optimization_log.txt' if self.lang == 'en' else 'nhat_ky_toi_uu.txt'
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(self.log_text.get(1.0, tk.END))
            self.log(f"{self.get_text('msg_log_exported')} {filename}", "SUCCESS")
            messagebox.showinfo(self.get_text('msg_success'), self.get_text('msg_export_success'))
        except Exception as e:
            self.log(f"{self.get_text('msg_export_failed')}: {str(e)}", "ERROR")
    
    def refresh_stats(self):
        self.log(self.get_text('msg_refreshing'), "INFO")
        cpu = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory()
        disk = psutil.disk_usage('C:')
        
        self.log(f"CPU: {cpu}% | RAM: {ram.percent}% | Disk: {disk.percent}%", "INFO")
    
    def start_monitoring(self):
        def update():
            while True:
                try:
                    cpu = psutil.cpu_percent(interval=1)
                    ram = psutil.virtual_memory().percent
                    disk = psutil.disk_usage('C:').percent
                    
                    self.cpu_label.config(text=f"{cpu:.0f}%")
                    self.ram_label.config(text=f"{ram:.0f}%")
                    self.disk_label.config(text=f"{disk:.0f}%")
                    
                    self.cpu_label.config(fg=self.colors.SUCCESS if cpu < 50 else self.colors.WARNING if cpu < 80 else self.colors.DANGER)
                    self.ram_label.config(fg=self.colors.SUCCESS if ram < 50 else self.colors.WARNING if ram < 80 else self.colors.DANGER)
                    self.disk_label.config(fg=self.colors.SUCCESS if disk < 70 else self.colors.WARNING if disk < 90 else self.colors.DANGER)
                except:
                    pass
        
        threading.Thread(target=update, daemon=True).start()


def main():
    lang = 'vi'  # Mặc định tiếng Việt
    if len(sys.argv) > 1:
        if sys.argv[1] in ['--en', '-en', 'en']:
            lang = 'en'
    
    if not os.name == 'nt':
        messagebox.showerror("Error", "This tool is for Windows only!")
        return
    
    root = tk.Tk()
    app = PerformanceOptimizer(root, lang=lang)
    
    messagebox.showwarning(app.get_text('startup_title'), app.get_text('startup_message'))
    root.mainloop()


if __name__ == "__main__":
    main()
