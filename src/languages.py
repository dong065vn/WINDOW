# -*- coding: utf-8 -*-
"""
Language Module - Hỗ trợ đa ngôn ngữ (Tiếng Anh & Tiếng Việt)
"""

LANGUAGES = {
    'en': {
        'app_title': 'Windows Performance Optimizer Pro',
        'app_subtitle': 'Professional Performance Optimization',
        
        # Tabs
        'tab_game_boost': '🎮 Game Boost',
        'tab_safe': '✅ Safe Optimizations',
        'tab_cpu': '🔥 CPU Optimization',
        'tab_ram': '💾 RAM Optimization',
        'tab_disk': '💿 Disk Optimization',
        'tab_network': '🌐 Network Optimization',
        'tab_gaming': '🎮 Gaming Mode',
        'tab_advanced': '⚙️ Advanced',
        'tab_monitoring': '📊 Monitoring',
        
        # Tab Titles
        'title_game_boost': 'Game Boost (Toggle ON/OFF)',
        'title_safe': 'Safe Optimizations (No Risk)',
        'title_cpu': 'CPU Performance Optimization',
        'title_ram': 'Memory Performance Optimization',
        'title_disk': 'Storage Performance Optimization',
        'title_network': 'Network Performance Optimization',
        'title_gaming': 'Gaming Performance Optimization',
        'title_advanced': 'Advanced System Optimization',
        'title_monitoring': 'System Performance Monitor',
        
        # Labels
        'disk_label': 'Disk',
        'log_label': 'Execution Log:',
        'status_ready': 'Ready',
        
        # Buttons
        'btn_apply': 'Apply',
        'btn_clear_log': 'Clear Log',
        'btn_export_log': 'Export Log',
        'btn_refresh': 'Refresh Stats',
        
        # Impact Levels
        'impact_low': 'LOW',
        'impact_medium': 'MEDIUM',
        'impact_high': 'HIGH',
        'impact_very_high': 'VERY HIGH',
        'impact_extreme': 'EXTREME',
        
        # Messages
        'msg_confirm': 'Confirm',
        'msg_warning': 'Warning',
        'msg_success': 'Success',
        'msg_error': 'Error',
        'msg_continue': 'Continue?',
        'msg_cancelled': 'Cancelled',
        'msg_executing': 'Executing',
        'msg_completed': 'Completed',
        'msg_failed': 'Failed',
        'msg_timeout': 'Timeout',
        'msg_exception': 'Exception',
        'msg_restart_required': 'Restart required for changes to take effect',
        'msg_log_cleared': 'Log cleared',
        'msg_log_exported': 'Log exported to',
        'msg_export_success': 'Log exported successfully!',
        'msg_export_failed': 'Failed to export log',
        'msg_refreshing': 'Refreshing system statistics...',
        
        # Startup Warning
        'startup_title': '⚠️ Important Notice',
        'startup_message': (
            'Windows Performance Optimizer Pro\n\n'
            'Requirements:\n'
            '✓ Run as Administrator\n'
            '✓ Create System Restore Point\n'
            '✓ Backup important data\n\n'
            'This tool modifies system settings for maximum performance.\n'
            'Use at your own risk!'
        ),
        
        # System Stats
        'stats_title': 'System Statistics',
        'stats_cpu': 'CPU Usage',
        'stats_ram': 'RAM',
        'stats_disk': 'Disk C',
        'stats_cores': 'CPU Cores',
        'stats_physical': 'Physical',
        'stats_logical': 'Logical',
        
        # Apply All
        'apply_all_title': 'Confirm All',
        'apply_all_message': (
            '⚡ This will apply ALL optimizations!\n\n'
            'This is recommended for maximum performance but:\n'
            '- Create a system restore point first\n'
            '- Some changes require restart\n'
            '- Some security features will be disabled\n\n'
            'Continue?'
        ),
        'apply_all_complete_title': 'Complete',
        'apply_all_complete_message': (
            'All optimizations applied!\n\n'
            'Please restart your computer for changes to take effect.'
        ),
        'apply_all_log_start': 'APPLYING ALL OPTIMIZATIONS',
        'apply_all_log_done': '✓ ALL OPTIMIZATIONS APPLIED!',
        'apply_all_log_restart': '⚠️ RESTART YOUR COMPUTER FOR FULL EFFECT',
        
        # Error Messages
        'error_windows_only': 'This tool is for Windows only!',
        'error_kill_processes': 'Kill processes using more than 500MB RAM?',
        'error_kill_background': 'Kill all non-essential background processes?',
        
        # Spectre/Meltdown Warning
        'spectre_warning': (
            'Disabling Spectre/Meltdown protection increases performance by 10-30% '
            'but reduces security. Only do this on personal gaming PCs.\n\nContinue?'
        ),
        
        # Defender Warning
        'defender_warning': (
            '⚠️ Disabling Windows Defender will leave your system vulnerable!\n'
            'Only do this if you have another antivirus.\n\nContinue?'
        ),
    },
    
    'vi': {
        'app_title': 'Tối Ưu Hiệu Suất Windows Pro',
        'app_subtitle': 'Tăng tốc máy tính chuyên nghiệp',
        
        # Tabs
        'tab_game_boost': '🎮 Game Boost',
        'tab_safe': '✅ Tối Ưu An Toàn',
        'tab_cpu': '🔥 Tối Ưu CPU',
        'tab_ram': '💾 Tối Ưu RAM',
        'tab_disk': '💿 Tối Ưu Ổ Đĩa',
        'tab_network': '🌐 Tối Ưu Mạng',
        'tab_gaming': '🎮 Chế Độ Game',
        'tab_advanced': '⚙️ Nâng Cao',
        'tab_monitoring': '📊 Giám Sát',
        
        # Tab Titles
        'title_game_boost': 'Game Boost (Bật/Tắt Được)',
        'title_safe': 'Tối Ưu An Toàn (Không Rủi Ro)',
        'title_cpu': 'Tối Ưu Hiệu Suất CPU',
        'title_ram': 'Tối Ưu Bộ Nhớ RAM',
        'title_disk': 'Tối Ưu Hiệu Suất Ổ Cứng',
        'title_network': 'Tối Ưu Hiệu Suất Mạng',
        'title_gaming': 'Tối Ưu Cho Chơi Game',
        'title_advanced': 'Tối Ưu Hệ Thống Nâng Cao',
        'title_monitoring': 'Giám Sát Hiệu Suất Hệ Thống',
        
        # Labels
        'disk_label': 'Ổ đĩa',
        'log_label': 'Nhật Ký Thực Thi:',
        'status_ready': 'Sẵn sàng',
        
        # Buttons
        'btn_apply': 'Áp Dụng',
        'btn_clear_log': 'Xóa Nhật Ký',
        'btn_export_log': 'Xuất Nhật Ký',
        'btn_refresh': 'Làm Mới Thống Kê',
        
        # Impact Levels
        'impact_low': 'THẤP',
        'impact_medium': 'TRUNG BÌNH',
        'impact_high': 'CAO',
        'impact_very_high': 'RẤT CAO',
        'impact_extreme': 'CỰC MẠNH',
        
        # Messages
        'msg_confirm': 'Xác nhận',
        'msg_warning': 'Cảnh báo',
        'msg_success': 'Thành công',
        'msg_error': 'Lỗi',
        'msg_continue': 'Tiếp tục?',
        'msg_cancelled': 'Đã hủy',
        'msg_executing': 'Đang thực thi',
        'msg_completed': 'Hoàn thành',
        'msg_failed': 'Thất bại',
        'msg_timeout': 'Hết thời gian',
        'msg_exception': 'Ngoại lệ',
        'msg_restart_required': 'Cần khởi động lại để áp dụng thay đổi',
        'msg_log_cleared': 'Đã xóa nhật ký',
        'msg_log_exported': 'Đã xuất nhật ký ra file',
        'msg_export_success': 'Đã xuất nhật ký thành công!',
        'msg_export_failed': 'Lỗi khi xuất nhật ký',
        'msg_refreshing': 'Đang làm mới thống kê hệ thống...',
        
        # Startup Warning
        'startup_title': '⚠️ Thông Báo Quan Trọng',
        'startup_message': (
            'Tối Ưu Hiệu Suất Windows Pro\n\n'
            'Yêu cầu:\n'
            '✓ Chạy với quyền Administrator\n'
            '✓ Tạo điểm khôi phục hệ thống\n'
            '✓ Backup dữ liệu quan trọng\n\n'
            'Công cụ này thay đổi cài đặt hệ thống để tăng hiệu suất tối đa.\n'
            'Sử dụng với trách nhiệm của bạn!'
        ),
        
        # System Stats
        'stats_title': 'Thống Kê Hệ Thống',
        'stats_cpu': 'Sử dụng CPU',
        'stats_ram': 'RAM',
        'stats_disk': 'Ổ đĩa C',
        'stats_cores': 'CPU Cores',
        'stats_physical': 'Vật lý',
        'stats_logical': 'Logic',
        
        # Apply All
        'apply_all_title': 'Xác Nhận Tất Cả',
        'apply_all_message': (
            '⚡ Điều này sẽ áp dụng TẤT CẢ tối ưu!\n\n'
            'Khuyến nghị cho hiệu suất tối đa nhưng:\n'
            '- Tạo điểm khôi phục hệ thống trước\n'
            '- Một số thay đổi cần khởi động lại\n'
            '- Một số tính năng bảo mật sẽ bị tắt\n\n'
            'Tiếp tục?'
        ),
        'apply_all_complete_title': 'Hoàn Thành',
        'apply_all_complete_message': (
            'Đã áp dụng tất cả tối ưu!\n\n'
            'Vui lòng khởi động lại máy để thay đổi có hiệu lực.'
        ),
        'apply_all_log_start': 'ÁP DỤNG TẤT CẢ TỐI ƯU',
        'apply_all_log_done': '✓ ĐÃ ÁP DỤNG TẤT CẢ TỐI ƯU!',
        'apply_all_log_restart': '⚠️ KHỞI ĐỘNG LẠI MÁY ĐỂ ÁP DỤNG ĐẦY ĐỦ',
        
        # Error Messages
        'error_windows_only': 'Công cụ này chỉ dành cho Windows!',
        'error_kill_processes': 'Đóng các tiến trình sử dụng hơn 500MB RAM?',
        'error_kill_background': 'Đóng tất cả tiến trình nền không cần thiết?',
        
        # Spectre/Meltdown Warning
        'spectre_warning': (
            'Tắt bảo vệ Spectre/Meltdown tăng hiệu suất 10-30% '
            'nhưng giảm bảo mật. Chỉ nên làm trên PC cá nhân.\n\nTiếp tục?'
        ),
        
        # Defender Warning
        'defender_warning': (
            '⚠️ Tắt Windows Defender sẽ làm hệ thống dễ bị tấn công!\n'
            'Chỉ làm nếu bạn có antivirus khác.\n\nTiếp tục?'
        ),
    }
}

def get_text(lang, key):
    """Get text by language and key"""
    return LANGUAGES.get(lang, LANGUAGES['en']).get(key, key)
