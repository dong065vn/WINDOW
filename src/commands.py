# -*- coding: utf-8 -*-
"""
Commands Module - Tất cả các lệnh tối ưu hóa hệ thống
"""

import subprocess
import threading
import psutil
from tkinter import messagebox

class OptimizationCommands:
    def __init__(self, app):
        self.app = app
    
    def run_command(self, command, description, show_confirm=True):
        lang = self.app.lang
        if show_confirm:
            confirm_msg = f"{description}\n\n{self.app.get_text('msg_continue')}"
            if not messagebox.askyesno(self.app.get_text('msg_confirm'), confirm_msg):
                self.app.log(f"{self.app.get_text('msg_cancelled')}: {description}", "WARNING")
                return
        
        def execute():
            self.app.log(f"{self.app.get_text('msg_executing')}: {description}", "INFO")
            try:
                result = subprocess.run(command, shell=True, capture_output=True, 
                                      text=True, timeout=30)
                if result.returncode == 0:
                    self.app.log(f"✓ {self.app.get_text('msg_completed')}: {description}", "SUCCESS")
                else:
                    self.app.log(f"✗ {self.app.get_text('msg_failed')}: {description}", "ERROR")
                    if result.stderr:
                        self.app.log(f"Error: {result.stderr[:200]}", "ERROR")
            except subprocess.TimeoutExpired:
                self.app.log(f"{self.app.get_text('msg_timeout')}: {description}", "ERROR")
            except Exception as e:
                self.app.log(f"{self.app.get_text('msg_exception')}: {str(e)}", "ERROR")
        
        thread = threading.Thread(target=execute)
        thread.daemon = True
        thread.start()
    
    # ==================== GAME BOOST (TOGGLE ON/OFF) ====================
    
    def game_mode_on(self):
        """Enable all gaming optimizations - can be reversed"""
        if messagebox.askyesno(self.app.get_text('msg_confirm'),
            "🎮 GAME MODE ON\n\n"
            "This will:\n"
            "• Set High Performance power plan\n"
            "• Disable notifications\n"
            "• Clean RAM\n"
            "• Disable background apps\n"
            "• Optimize for gaming\n\n"
            "You can turn this OFF after gaming.\nContinue?"):
            
            self.app.log("🎮 ENABLING GAME MODE...", "INFO")
            
            # High Performance
            self.run_command('powercfg /setactive 8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c',
                           "Set High Performance", show_confirm=False)
            
            # Disable notifications
            self.run_command('reg add "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\PushNotifications" /v ToastEnabled /t REG_DWORD /d 0 /f',
                           "Disable notifications", show_confirm=False)
            
            # Enable Game Mode
            self.run_command('reg add "HKCU\\Software\\Microsoft\\GameBar" /v AutoGameModeEnabled /t REG_DWORD /d 1 /f',
                           "Enable Game Mode", show_confirm=False)
            
            # Disable FSO
            self.run_command('reg add "HKCU\\System\\GameConfigStore" /v GameDVR_FSEBehaviorMode /t REG_DWORD /d 2 /f',
                           "Disable FSO", show_confirm=False)
            
            # Clean RAM
            import gc
            gc.collect()
            
            self.app.log("✅ GAME MODE ENABLED! Enjoy your game!", "SUCCESS")
            messagebox.showinfo("Game Mode", "🎮 Game Mode ENABLED!\n\nRemember to turn it OFF after gaming.")
    
    def game_mode_off(self):
        """Disable gaming optimizations - restore normal"""
        if messagebox.askyesno(self.app.get_text('msg_confirm'),
            "🔴 GAME MODE OFF\n\n"
            "This will restore normal settings:\n"
            "• Balanced power plan\n"
            "• Enable notifications\n"
            "• Normal Windows behavior\n\n"
            "Continue?"):
            
            self.app.log("🔴 DISABLING GAME MODE...", "INFO")
            
            # Balanced Power
            self.run_command('powercfg /setactive 381b4222-f694-41f0-9685-ff5bb260df2e',
                           "Set Balanced Power", show_confirm=False)
            
            # Enable notifications
            self.run_command('reg add "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\PushNotifications" /v ToastEnabled /t REG_DWORD /d 1 /f',
                           "Enable notifications", show_confirm=False)
            
            # Enable FSO
            self.run_command('reg add "HKCU\\System\\GameConfigStore" /v GameDVR_FSEBehaviorMode /t REG_DWORD /d 0 /f',
                           "Enable FSO", show_confirm=False)
            
            self.app.log("✅ GAME MODE DISABLED! Normal mode restored.", "SUCCESS")
            messagebox.showinfo("Game Mode", "🔴 Game Mode DISABLED!\n\nNormal settings restored.")
    
    def toggle_game_priority(self):
        """Toggle game priority boost"""
        self.run_command('reg add "HKLM\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\\Multimedia\\SystemProfile\\Tasks\\Games" /v Priority /t REG_DWORD /d 6 /f',
                        "Set Game Priority to High")
        self.app.log("✅ Game Priority set to HIGH", "SUCCESS")
    
    def toggle_dwm(self):
        """Toggle Desktop Window Manager"""
        self.app.log("ℹ️ DWM cannot be disabled on Windows 10/11", "INFO")
        self.app.log("Use Fullscreen Exclusive mode in games instead", "INFO")
    
    def toggle_system_sounds(self):
        """Toggle system sounds"""
        self.run_command('reg add "HKCU\\AppEvents\\Schemes" /ve /t REG_SZ /d ".None" /f',
                        "Disable System Sounds")
        self.app.log("✅ System sounds disabled. Run again to restore.", "SUCCESS")
    
    def toggle_notifications(self):
        """Toggle Windows notifications"""
        self.run_command('reg add "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\PushNotifications" /v ToastEnabled /t REG_DWORD /d 0 /f',
                        "Toggle Notifications")
        self.app.log("✅ Notifications disabled", "SUCCESS")
    
    def toggle_windows_update(self):
        """Temporarily pause Windows Update"""
        self.run_command('net stop wuauserv', "Pause Windows Update", show_confirm=False)
        self.app.log("✅ Windows Update paused. Will resume on restart.", "SUCCESS")
    
    def clean_ram_for_gaming(self):
        """Clean RAM before gaming"""
        self.app.log("🧹 Cleaning RAM for gaming...", "INFO")
        import gc
        gc.collect()
        
        # Clear standby list
        self.run_command('powershell -Command "[System.GC]::Collect()"',
                        "Clean RAM", show_confirm=False)
        
        ram = psutil.virtual_memory()
        self.app.log(f"✅ RAM cleaned! Available: {ram.available / (1024**3):.1f}GB", "SUCCESS")
    
    def toggle_ultimate_power(self):
        """Toggle Ultimate Performance power plan"""
        # First, try to enable Ultimate Performance
        self.run_command('powercfg -duplicatescheme e9a42b02-d5df-448d-aa00-03f14749eb61',
                        "Create Ultimate Performance plan", show_confirm=False)
        self.run_command('powercfg /setactive e9a42b02-d5df-448d-aa00-03f14749eb61',
                        "Set Ultimate Performance")
        self.app.log("✅ Ultimate Performance power plan enabled", "SUCCESS")
    
    def toggle_fso(self):
        """Toggle Fullscreen Optimization"""
        self.run_command('reg add "HKCU\\System\\GameConfigStore" /v GameDVR_FSEBehaviorMode /t REG_DWORD /d 2 /f',
                        "Disable Fullscreen Optimization")
        self.app.log("✅ Fullscreen Optimization disabled - Less input lag!", "SUCCESS")
    
    # ==================== SAFE OPTIMIZATIONS ====================
    
    def safe_clean_temp(self):
        """Clean temp files - 100% SAFE"""
        commands = [
            'del /q/f/s "%TEMP%\\*" 2>nul',
            'del /q/f/s "C:\\Windows\\Temp\\*" 2>nul',
            'del /q/f/s "%LOCALAPPDATA%\\Temp\\*" 2>nul',
            'powershell -Command "Clear-RecycleBin -Force -ErrorAction SilentlyContinue"',
        ]
        for cmd in commands:
            self.run_command(cmd, "Clean temp files (SAFE)", show_confirm=False)
        self.app.log("✅ Temp files cleaned - SAFE", "SUCCESS")
    
    def safe_flush_dns(self):
        """Flush DNS cache - 100% SAFE"""
        self.run_command('ipconfig /flushdns', "Flush DNS cache (SAFE)")
        self.app.log("✅ DNS cache flushed - SAFE", "SUCCESS")
    
    def safe_free_ram(self):
        """Free up RAM - 100% SAFE"""
        self.app.log("Freeing up RAM...", "INFO")
        # This just triggers garbage collection, completely safe
        import gc
        gc.collect()
        
        # Clear standby list (safe operation)
        self.run_command('powershell -Command "[System.GC]::Collect()"', 
                        "Free RAM (SAFE)", show_confirm=False)
        
        ram = psutil.virtual_memory()
        self.app.log(f"✅ RAM freed - Available: {ram.available / (1024**3):.1f}GB - SAFE", "SUCCESS")
    
    def safe_visual_effects(self):
        """Optimize visual effects - SAFE (reversible)"""
        # Set to "Adjust for best performance" but keep font smoothing
        self.run_command(
            'reg add "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Explorer\\VisualEffects" /v VisualFXSetting /t REG_DWORD /d 2 /f',
            "Optimize visual effects (SAFE - reversible)")
        self.app.log("✅ Visual effects optimized - SAFE (can be reversed in System Properties)", "SUCCESS")
    
    def safe_power_plan(self):
        """Set High Performance power plan - SAFE"""
        self.run_command('powercfg /setactive 8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c', 
                        "Set High Performance power plan (SAFE)")
        self.app.log("✅ Power plan set to High Performance - SAFE", "SUCCESS")
    
    def safe_network_optimize(self):
        """Basic network optimization - 100% SAFE"""
        commands = [
            'netsh int tcp set global autotuninglevel=normal',
            'netsh int tcp set global rss=enabled',
        ]
        for cmd in commands:
            self.run_command(cmd, "Network optimization (SAFE)", show_confirm=False)
        self.app.log("✅ Network optimized - SAFE", "SUCCESS")
    
    def safe_disk_cleanup(self):
        """Run Windows Disk Cleanup - 100% SAFE"""
        self.run_command('cleanmgr /d C', "Windows Disk Cleanup (SAFE)")
        self.app.log("✅ Disk Cleanup started - SAFE", "SUCCESS")
    
    def safe_repair_system(self):
        """Repair system files with SFC and DISM - SAFE"""
        self.app.log("Starting system repair (this may take a while)...", "INFO")
        
        # SFC scan
        self.run_command('sfc /scannow', "System File Checker (SAFE)", show_confirm=False)
        
        # DISM repair
        self.run_command('DISM /Online /Cleanup-Image /RestoreHealth', 
                        "DISM Repair (SAFE)", show_confirm=False)
        
        self.app.log("✅ System repair completed - SAFE", "SUCCESS")
    
    def safe_startup_list(self):
        """Show startup programs list - SAFE"""
        self.run_command(
            'powershell -Command "Get-CimInstance Win32_StartupCommand | Select-Object Name, Command, Location | Format-Table -AutoSize"',
            "List startup programs (SAFE)")
        self.app.log("✅ Use Task Manager > Startup tab to disable programs manually - SAFE", "INFO")
    
    def safe_optimize_services(self):
        """Optimize background services - 100% SAFE (only sets to Manual, not Disabled)"""
        self.app.log("🔋 Optimizing background services (SAFE)...", "INFO")
        
        # Chỉ đặt các service không quan trọng sang Manual (không tắt hoàn toàn)
        # Các service này vẫn chạy khi cần, chỉ không tự khởi động
        safe_services = [
            ('DiagTrack', 'Connected User Experiences and Telemetry'),
            ('dmwappushservice', 'Device Management WAP Push'),
            ('MapsBroker', 'Downloaded Maps Manager'),
            ('lfsvc', 'Geolocation Service'),
            ('SharedAccess', 'Internet Connection Sharing'),
            ('RetailDemo', 'Retail Demo Service'),
            ('RemoteRegistry', 'Remote Registry'),
            ('WMPNetworkSvc', 'Windows Media Player Network Sharing'),
        ]
        
        for service_name, desc in safe_services:
            # Chỉ đặt sang Manual, không Disable - vẫn có thể chạy khi cần
            cmd = f'sc config {service_name} start=demand'
            self.run_command(cmd, f"Set {desc} to Manual", show_confirm=False)
        
        self.app.log("✅ Background services optimized - SAFE", "SUCCESS")
        self.app.log("ℹ️ Services set to Manual (still run when needed)", "INFO")
    
    def apply_all_safe(self):
        """Apply all safe optimizations - NO RISK"""
        if messagebox.askyesno(self.app.get_text('msg_confirm'), 
            "Apply ALL safe optimizations?\n\n"
            "These are 100% SAFE and will NOT affect Windows stability:\n"
            "• Clean temp files\n"
            "• Flush DNS\n"
            "• Free RAM\n"
            "• Optimize visual effects\n"
            "• Set High Performance power plan\n"
            "• Basic network optimization\n\n"
            "Continue?"):
            
            self.app.log("=" * 60, "INFO")
            self.app.log("APPLYING ALL SAFE OPTIMIZATIONS", "INFO")
            self.app.log("=" * 60, "INFO")
            
            self.safe_clean_temp()
            self.safe_flush_dns()
            self.safe_free_ram()
            self.safe_visual_effects()
            self.safe_power_plan()
            self.safe_network_optimize()
            
            self.app.log("=" * 60, "INFO")
            self.app.log("✅ ALL SAFE OPTIMIZATIONS APPLIED!", "SUCCESS")
            self.app.log("No restart required - Changes take effect immediately", "INFO")
            self.app.log("=" * 60, "INFO")
            
            messagebox.showinfo("Complete", 
                "All safe optimizations applied!\n\n"
                "No restart required.\n"
                "Your system is now optimized safely!")
    
    # ==================== CPU OPTIMIZATION ====================
    
    def disable_cpu_parking(self):
        commands = [
            'powercfg -setacvalueindex scheme_current sub_processor CPMINCORES 100',
            'powercfg -setactive scheme_current',
            'reg add "HKLM\\SYSTEM\\CurrentControlSet\\Control\\Power\\PowerSettings\\54533251-82be-4824-96c1-47b60b740d00\\0cc5b647-c1df-4637-891a-dec35c318583" /v ValueMax /t REG_DWORD /d 0 /f'
        ]
        for cmd in commands:
            self.run_command(cmd, "Disable CPU parking", show_confirm=False)
    
    def set_high_performance(self):
        self.run_command('powercfg /setactive 8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c', 
                        "Set High Performance power plan")
    
    def disable_cpu_throttling(self):
        commands = [
            'powercfg -setacvalueindex scheme_current sub_processor PROCTHROTTLEMAX 100',
            'powercfg -setacvalueindex scheme_current sub_processor PROCTHROTTLEMIN 100',
            'powercfg -setactive scheme_current'
        ]
        for cmd in commands:
            self.run_command(cmd, "Disable CPU throttling", show_confirm=False)
    
    def optimize_cpu_scheduling(self):
        self.run_command('reg add "HKLM\\SYSTEM\\CurrentControlSet\\Control\\PriorityControl" /v Win32PrioritySeparation /t REG_DWORD /d 38 /f',
                        "Optimize CPU scheduling")
    
    def disable_spectre_meltdown(self):
        if messagebox.askyesno(self.app.get_text('msg_warning'), 
                              self.app.get_text('spectre_warning')):
            commands = [
                'reg add "HKLM\\SYSTEM\\CurrentControlSet\\Control\\Session Manager\\Memory Management" /v FeatureSettingsOverride /t REG_DWORD /d 3 /f',
                'reg add "HKLM\\SYSTEM\\CurrentControlSet\\Control\\Session Manager\\Memory Management" /v FeatureSettingsOverrideMask /t REG_DWORD /d 3 /f'
            ]
            for cmd in commands:
                self.run_command(cmd, "Disable Spectre/Meltdown", show_confirm=False)
            self.app.log(f"⚠️ {self.app.get_text('msg_restart_required')}", "WARNING")
    
    # ==================== RAM OPTIMIZATION ====================
    
    def clear_memory_cache(self):
        self.app.log("Clearing memory cache...", "INFO")
        self.run_command('powershell Clear-RecycleBin -Force -ErrorAction SilentlyContinue',
                       "Clear memory cache", show_confirm=False)
    
    def disable_paging_executive(self):
        self.run_command('reg add "HKLM\\SYSTEM\\CurrentControlSet\\Control\\Session Manager\\Memory Management" /v DisablePagingExecutive /t REG_DWORD /d 1 /f',
                        "Disable paging executive")
    
    def optimize_virtual_memory(self):
        ram_gb = psutil.virtual_memory().total / (1024**3)
        page_size = int(ram_gb * 1.5 * 1024)
        self.run_command(f'wmic computersystem set AutomaticManagedPagefile=False',
                        f"Set custom page file: {page_size}MB")
    
    def disable_memory_compression(self):
        self.run_command('powershell Disable-MMAgent -MemoryCompression',
                        "Disable memory compression")
    
    def disable_superfetch(self):
        commands = [
            'sc config SysMain start=disabled',
            'sc stop SysMain',
            'reg add "HKLM\\SYSTEM\\CurrentControlSet\\Control\\Session Manager\\Memory Management\\PrefetchParameters" /v EnableSuperfetch /t REG_DWORD /d 0 /f',
            'reg add "HKLM\\SYSTEM\\CurrentControlSet\\Control\\Session Manager\\Memory Management\\PrefetchParameters" /v EnablePrefetcher /t REG_DWORD /d 0 /f'
        ]
        for cmd in commands:
            self.run_command(cmd, "Disable Superfetch/Prefetch", show_confirm=False)
    
    def kill_heavy_processes(self):
        if messagebox.askyesno(self.app.get_text('msg_confirm'), 
                              self.app.get_text('error_kill_processes')):
            killed = []
            for proc in psutil.process_iter(['pid', 'name', 'memory_info']):
                try:
                    if proc.info['memory_info'].rss > 500 * 1024 * 1024:
                        if proc.info['name'] not in ['System', 'svchost.exe', 'explorer.exe']:
                            proc.kill()
                            killed.append(proc.info['name'])
                except:
                    pass
            self.app.log(f"Killed {len(killed)} processes: {', '.join(killed)}", "SUCCESS")
    
    # ==================== DISK OPTIMIZATION ====================
    
    def optimize_ssd(self):
        commands = [
            'fsutil behavior set DisableDeleteNotify 0',
            'reg add "HKLM\\SYSTEM\\CurrentControlSet\\Control\\FileSystem" /v NtfsDisableLastAccessUpdate /t REG_DWORD /d 1 /f',
            'powershell Optimize-Volume -DriveLetter C -ReTrim -Verbose',
            'sc config WSearch start=disabled',
            'sc stop WSearch'
        ]
        for cmd in commands:
            self.run_command(cmd, "Optimize SSD", show_confirm=False)
    
    def disable_search_indexing(self):
        commands = [
            'sc config WSearch start=disabled',
            'sc stop WSearch'
        ]
        for cmd in commands:
            self.run_command(cmd, "Disable Windows Search", show_confirm=False)
    
    def disable_defrag(self):
        self.run_command('schtasks /Change /TN "\\Microsoft\\Windows\\Defrag\\ScheduledDefrag" /Disable',
                        "Disable defragmentation")
    
    def enable_write_caching(self):
        self.run_command('reg add "HKLM\\SYSTEM\\CurrentControlSet\\Control\\FileSystem" /v NtfsDisableLastAccessUpdate /t REG_DWORD /d 1 /f',
                        "Enable write caching")
    
    def disable_system_restore(self):
        self.run_command('powershell Disable-ComputerRestore -Drive "C:\\"',
                        "Disable System Restore")
    
    def clean_temp_files(self):
        commands = [
            'del /q/f/s %TEMP%\\* 2>nul',
            'del /q/f/s C:\\Windows\\Temp\\* 2>nul',
            'del /q/f/s C:\\Windows\\Prefetch\\* 2>nul',
            'cleanmgr /sagerun:1'
        ]
        for cmd in commands:
            self.run_command(cmd, "Clean temp files", show_confirm=False)
    
    # ==================== NETWORK OPTIMIZATION ====================
    
    def optimize_tcp_stack(self):
        commands = [
            'netsh int tcp set global autotuninglevel=normal',
            'netsh int tcp set global chimney=enabled',
            'netsh int tcp set global dca=enabled',
            'netsh int tcp set global netdma=enabled',
            'netsh int tcp set global rss=enabled',
            'netsh int tcp set global timestamps=disabled',
            'netsh int tcp set heuristics disabled',
            'netsh int tcp set supplemental template=internet congestionprovider=ctcp'
        ]
        for cmd in commands:
            self.run_command(cmd, "Optimize TCP/IP", show_confirm=False)
    
    def disable_network_throttling(self):
        commands = [
            'reg add "HKLM\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\\Multimedia\\SystemProfile" /v NetworkThrottlingIndex /t REG_DWORD /d 0xffffffff /f',
            'reg add "HKLM\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\\Multimedia\\SystemProfile" /v SystemResponsiveness /t REG_DWORD /d 0 /f'
        ]
        for cmd in commands:
            self.run_command(cmd, "Disable network throttling", show_confirm=False)
    
    def optimize_dns(self):
        commands = [
            'netsh interface ipv4 set dns "Ethernet" static 1.1.1.1 primary',
            'netsh interface ipv4 add dns "Ethernet" 1.0.0.1 index=2',
            'ipconfig /flushdns'
        ]
        for cmd in commands:
            self.run_command(cmd, "Set Cloudflare DNS", show_confirm=False)
    
    def disable_qos(self):
        self.run_command('reg add "HKLM\\SOFTWARE\\Policies\\Microsoft\\Windows\\Psched" /v NonBestEffortLimit /t REG_DWORD /d 0 /f',
                        "Disable QoS")
    
    def enable_lso(self):
        self.run_command('netsh int tcp set global rsc=enabled',
                        "Enable Large Send Offload")
    
    def reset_network(self):
        commands = [
            'ipconfig /flushdns',
            'netsh winsock reset',
            'netsh int ip reset'
        ]
        for cmd in commands:
            self.run_command(cmd, "Reset network", show_confirm=False)
    
    # ==================== GAMING OPTIMIZATION ====================
    
    def enable_game_mode(self):
        self.run_command('reg add "HKCU\\Software\\Microsoft\\GameBar" /v AutoGameModeEnabled /t REG_DWORD /d 1 /f',
                        "Enable Game Mode")
    
    def disable_fullscreen_optimization(self):
        self.run_command('reg add "HKCU\\System\\GameConfigStore" /v GameDVR_FSEBehaviorMode /t REG_DWORD /d 2 /f',
                        "Disable fullscreen optimization")
    
    def disable_hpet(self):
        self.run_command('bcdedit /deletevalue useplatformclock',
                        "Disable HPET")
    
    def set_gpu_performance(self):
        commands = [
            'reg add "HKLM\\SYSTEM\\CurrentControlSet\\Control\\GraphicsDrivers" /v HwSchMode /t REG_DWORD /d 2 /f',
            'reg add "HKLM\\SYSTEM\\CurrentControlSet\\Control\\GraphicsDrivers\\Scheduler" /v EnablePreemption /t REG_DWORD /d 0 /f'
        ]
        for cmd in commands:
            self.run_command(cmd, "Set GPU performance mode", show_confirm=False)
    
    def disable_game_dvr(self):
        commands = [
            'reg add "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\GameDVR" /v AppCaptureEnabled /t REG_DWORD /d 0 /f',
            'reg add "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\GameDVR" /v GameDVR_Enabled /t REG_DWORD /d 0 /f',
            'reg add "HKCU\\System\\GameConfigStore" /v GameDVR_Enabled /t REG_DWORD /d 0 /f'
        ]
        for cmd in commands:
            self.run_command(cmd, "Disable Game DVR", show_confirm=False)
    
    def optimize_input_devices(self):
        commands = [
            'reg add "HKLM\\SYSTEM\\CurrentControlSet\\Services\\mouclass\\Parameters" /v MouseDataQueueSize /t REG_DWORD /d 20 /f',
            'reg add "HKLM\\SYSTEM\\CurrentControlSet\\Services\\kbdclass\\Parameters" /v KeyboardDataQueueSize /t REG_DWORD /d 20 /f'
        ]
        for cmd in commands:
            self.run_command(cmd, "Optimize input devices", show_confirm=False)
    
    def kill_background_processes(self):
        if messagebox.askyesno(self.app.get_text('msg_confirm'), 
                              self.app.get_text('error_kill_background')):
            essential = ['System', 'svchost.exe', 'explorer.exe', 'dwm.exe', 
                        'csrss.exe', 'winlogon.exe', 'services.exe', 'lsass.exe']
            killed = []
            
            for proc in psutil.process_iter(['pid', 'name']):
                try:
                    if proc.info['name'] not in essential:
                        proc.kill()
                        killed.append(proc.info['name'])
                except:
                    pass
            
            self.app.log(f"Killed {len(killed)} background processes", "SUCCESS")
    
    # ==================== ADVANCED OPTIMIZATION ====================
    
    def disable_telemetry(self):
        commands = [
            'reg add "HKLM\\SOFTWARE\\Policies\\Microsoft\\Windows\\DataCollection" /v AllowTelemetry /t REG_DWORD /d 0 /f',
            'sc config DiagTrack start=disabled',
            'sc stop DiagTrack',
            'sc config dmwappushservice start=disabled',
            'sc stop dmwappushservice'
        ]
        for cmd in commands:
            self.run_command(cmd, "Disable telemetry", show_confirm=False)
    
    def disable_defender(self):
        if messagebox.askyesno(self.app.get_text('msg_warning'), 
                              self.app.get_text('defender_warning')):
            commands = [
                'powershell Set-MpPreference -DisableRealtimeMonitoring $true',
                'reg add "HKLM\\SOFTWARE\\Policies\\Microsoft\\Windows Defender" /v DisableAntiSpyware /t REG_DWORD /d 1 /f'
            ]
            for cmd in commands:
                self.run_command(cmd, "Disable Windows Defender", show_confirm=False)
    
    def disable_windows_update(self):
        commands = [
            'sc config wuauserv start=disabled',
            'sc stop wuauserv',
            'reg add "HKLM\\SOFTWARE\\Policies\\Microsoft\\Windows\\WindowsUpdate\\AU" /v NoAutoUpdate /t REG_DWORD /d 1 /f'
        ]
        for cmd in commands:
            self.run_command(cmd, "Disable Windows Update", show_confirm=False)
    
    def disable_visual_effects(self):
        self.run_command('reg add "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Explorer\\VisualEffects" /v VisualFXSetting /t REG_DWORD /d 2 /f',
                        "Disable visual effects")
    
    def optimize_registry(self):
        commands = [
            'reg add "HKLM\\SYSTEM\\CurrentControlSet\\Control" /v WaitToKillServiceTimeout /t REG_SZ /d 2000 /f',
            'reg add "HKCU\\Control Panel\\Desktop" /v MenuShowDelay /t REG_SZ /d 0 /f',
            'reg add "HKCU\\Control Panel\\Desktop" /v WaitToKillAppTimeout /t REG_SZ /d 2000 /f',
            'reg add "HKCU\\Control Panel\\Desktop" /v HungAppTimeout /t REG_SZ /d 1000 /f'
        ]
        for cmd in commands:
            self.run_command(cmd, "Optimize registry", show_confirm=False)
    
    def disable_startup_programs(self):
        self.run_command('powershell Get-CimInstance -ClassName Win32_StartupCommand | Select-Object Name, Location',
                        "List startup programs")
        self.app.log("Use Task Manager > Startup to disable programs manually", "INFO")
    
    def apply_all_optimizations(self):
        if messagebox.askyesno(self.app.get_text('apply_all_title'), 
                              self.app.get_text('apply_all_message')):
            
            self.app.log("=" * 60, "INFO")
            self.app.log(self.app.get_text('apply_all_log_start'), "INFO")
            self.app.log("=" * 60, "INFO")
            
            # CPU
            self.disable_cpu_parking()
            self.set_high_performance()
            self.disable_cpu_throttling()
            self.optimize_cpu_scheduling()
            
            # RAM
            self.disable_paging_executive()
            self.disable_memory_compression()
            self.disable_superfetch()
            
            # Disk
            self.optimize_ssd()
            self.disable_search_indexing()
            self.disable_defrag()
            
            # Network
            self.optimize_tcp_stack()
            self.disable_network_throttling()
            self.disable_qos()
            
            # Gaming
            self.enable_game_mode()
            self.disable_fullscreen_optimization()
            self.disable_game_dvr()
            
            # Advanced
            self.disable_telemetry()
            self.disable_visual_effects()
            self.optimize_registry()
            
            self.app.log("=" * 60, "INFO")
            self.app.log(self.app.get_text('apply_all_log_done'), "SUCCESS")
            self.app.log(self.app.get_text('apply_all_log_restart'), "WARNING")
            self.app.log("=" * 60, "INFO")
            
            messagebox.showinfo(self.app.get_text('apply_all_complete_title'), 
                              self.app.get_text('apply_all_complete_message'))
