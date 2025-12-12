# -*- coding: utf-8 -*-
"""
Optimizations Module - Định nghĩa tất cả các tối ưu hóa
"""

def get_optimizations(lang='en'):
    """Get all optimization definitions with language support"""
    
    if lang == 'vi':
        return {
            'game_boost': [
                {
                    'name': '🎮 BẬT CHẾ ĐỘ GAME',
                    'desc': '⚡ Bật tất cả tối ưu gaming - Tăng FPS, giảm lag (có thể TẮT)',
                    'func': 'game_mode_on',
                    'impact': 'GAME ON',
                    'toggle': True
                },
                {
                    'name': '🔴 TẮT CHẾ ĐỘ GAME',
                    'desc': '↩️ Khôi phục cài đặt bình thường sau khi chơi game',
                    'func': 'game_mode_off',
                    'impact': 'GAME OFF',
                    'toggle': True
                },
                {
                    'name': '🚀 Tối Ưu Ưu Tiên Game',
                    'desc': 'Đặt ưu tiên cao cho game đang chạy - BẬT/TẮT được',
                    'func': 'toggle_game_priority',
                    'impact': 'AN TOÀN'
                },
                {
                    'name': '🖥️ Tắt Desktop Composition',
                    'desc': 'Tắt hiệu ứng Aero/DWM khi chơi game - BẬT/TẮT được',
                    'func': 'toggle_dwm',
                    'impact': 'AN TOÀN'
                },
                {
                    'name': '🔇 Tắt Âm Thanh Hệ Thống',
                    'desc': 'Tắt âm thanh Windows khi gaming - BẬT/TẮT được',
                    'func': 'toggle_system_sounds',
                    'impact': 'AN TOÀN'
                },
                {
                    'name': '📵 Tắt Thông Báo',
                    'desc': 'Tắt tất cả thông báo Windows - BẬT/TẮT được',
                    'func': 'toggle_notifications',
                    'impact': 'AN TOÀN'
                },
                {
                    'name': '⏸️ Tạm Dừng Windows Update',
                    'desc': 'Tạm dừng update khi gaming - BẬT/TẮT được',
                    'func': 'toggle_windows_update',
                    'impact': 'AN TOÀN'
                },
                {
                    'name': '🧹 Dọn RAM Trước Khi Chơi',
                    'desc': 'Giải phóng RAM tối đa cho game - AN TOÀN',
                    'func': 'clean_ram_for_gaming',
                    'impact': 'AN TOÀN'
                },
                {
                    'name': '⚡ Đặt Power Plan Ultimate',
                    'desc': 'Đặt chế độ nguồn cao nhất - BẬT/TẮT được',
                    'func': 'toggle_ultimate_power',
                    'impact': 'AN TOÀN'
                },
                {
                    'name': '🎯 Tắt Fullscreen Optimization',
                    'desc': 'Giảm input lag trong game fullscreen - BẬT/TẮT được',
                    'func': 'toggle_fso',
                    'impact': 'AN TOÀN'
                }
            ],
            'safe': [
                {
                    'name': '🧹 Dọn Dẹp File Tạm',
                    'desc': 'Xóa file tạm, cache trình duyệt, thùng rác - AN TOÀN 100%',
                    'func': 'safe_clean_temp',
                    'impact': 'AN TOÀN'
                },
                {
                    'name': '🔄 Làm Mới DNS',
                    'desc': 'Xóa DNS cache để tăng tốc truy cập web - AN TOÀN 100%',
                    'func': 'safe_flush_dns',
                    'impact': 'AN TOÀN'
                },
                {
                    'name': '💾 Giải Phóng RAM',
                    'desc': 'Giải phóng RAM không sử dụng - AN TOÀN 100%',
                    'func': 'safe_free_ram',
                    'impact': 'AN TOÀN'
                },
                {
                    'name': '🖥️ Tối Ưu Hiệu Ứng Hình Ảnh',
                    'desc': 'Giảm hiệu ứng để tăng tốc (có thể hoàn tác) - AN TOÀN',
                    'func': 'safe_visual_effects',
                    'impact': 'AN TOÀN'
                },
                {
                    'name': '⚡ Tối Ưu Power Plan',
                    'desc': 'Đặt chế độ Balanced hoặc High Performance - AN TOÀN',
                    'func': 'safe_power_plan',
                    'impact': 'AN TOÀN'
                },
                {
                    'name': '🌐 Tối Ưu Cài Đặt Mạng',
                    'desc': 'Tối ưu TCP/IP cơ bản - AN TOÀN 100%',
                    'func': 'safe_network_optimize',
                    'impact': 'AN TOÀN'
                },
                {
                    'name': '📁 Dọn Dẹp Ổ Đĩa',
                    'desc': 'Chạy Windows Disk Cleanup - AN TOÀN 100%',
                    'func': 'safe_disk_cleanup',
                    'impact': 'AN TOÀN'
                },
                {
                    'name': '🔧 Sửa Lỗi Hệ Thống',
                    'desc': 'Chạy SFC và DISM để sửa file hệ thống - AN TOÀN',
                    'func': 'safe_repair_system',
                    'impact': 'AN TOÀN'
                },
                {
                    'name': '🎯 Tối Ưu Khởi Động',
                    'desc': 'Hiển thị danh sách startup để tắt thủ công - AN TOÀN',
                    'func': 'safe_startup_list',
                    'impact': 'AN TOÀN'
                },
                {
                    'name': '🔋 Tối Ưu Dịch Vụ Nền',
                    'desc': 'Tối ưu các dịch vụ Windows không cần thiết - AN TOÀN 100%',
                    'func': 'safe_optimize_services',
                    'impact': 'AN TOÀN'
                },
                {
                    'name': '✨ Áp Dụng Tất Cả Tối Ưu An Toàn',
                    'desc': '⚡ Áp dụng TẤT CẢ tối ưu an toàn - KHÔNG RỦI RO',
                    'func': 'apply_all_safe',
                    'impact': 'AN TOÀN'
                }
            ],
            'cpu': [
                {
                    'name': 'Tắt CPU Parking',
                    'desc': 'Ngăn Windows tắt CPU cores để tăng hiệu suất',
                    'func': 'disable_cpu_parking',
                    'impact': 'CAO'
                },
                {
                    'name': 'Đặt Chế Độ Hiệu Suất Cao',
                    'desc': 'CPU luôn chạy full speed, không tiết kiệm điện',
                    'func': 'set_high_performance',
                    'impact': 'CAO'
                },
                {
                    'name': 'Tắt Giới Hạn CPU',
                    'desc': 'Tắt giới hạn tốc độ CPU do nhiệt độ',
                    'func': 'disable_cpu_throttling',
                    'impact': 'TRUNG BÌNH'
                },
                {
                    'name': 'Tối Ưu Lập Lịch CPU',
                    'desc': 'Ưu tiên ứng dụng đang chạy',
                    'func': 'optimize_cpu_scheduling',
                    'impact': 'TRUNG BÌNH'
                },
                {
                    'name': 'Tắt Bảo Vệ Spectre/Meltdown',
                    'desc': 'Tắt bảo vệ lỗ hổng để tăng 10-30% hiệu suất',
                    'func': 'disable_spectre_meltdown',
                    'impact': 'RẤT CAO'
                }
            ],
            'ram': [
                {
                    'name': 'Xóa Bộ Nhớ Cache',
                    'desc': 'Xóa RAM cache và giải phóng bộ nhớ ngay lập tức',
                    'func': 'clear_memory_cache',
                    'impact': 'TRUNG BÌNH'
                },
                {
                    'name': 'Tắt Paging Executive',
                    'desc': 'Giữ kernel trong RAM, không swap ra ổ đĩa',
                    'func': 'disable_paging_executive',
                    'impact': 'CAO'
                },
                {
                    'name': 'Tối Ưu Bộ Nhớ Ảo',
                    'desc': 'Tối ưu page file cho hiệu suất tốt nhất',
                    'func': 'optimize_virtual_memory',
                    'impact': 'TRUNG BÌNH'
                },
                {
                    'name': 'Tắt Nén Bộ Nhớ',
                    'desc': 'Tắt nén RAM (tốt nếu có RAM nhiều)',
                    'func': 'disable_memory_compression',
                    'impact': 'TRUNG BÌNH'
                },
                {
                    'name': 'Tắt Superfetch/Prefetch',
                    'desc': 'Tắt dự đoán ứng dụng (tốt cho SSD)',
                    'func': 'disable_superfetch',
                    'impact': 'TRUNG BÌNH'
                },
                {
                    'name': 'Đóng Tiến Trình Ngốn RAM',
                    'desc': 'Tự động đóng các tiến trình sử dụng nhiều RAM',
                    'func': 'kill_heavy_processes',
                    'impact': 'CAO'
                }
            ],
            'disk': [
                {
                    'name': 'Tối Ưu SSD',
                    'desc': 'TRIM, tắt indexing, tối ưu cho SSD',
                    'func': 'optimize_ssd',
                    'impact': 'CAO'
                },
                {
                    'name': 'Tắt Windows Search',
                    'desc': 'Tắt indexing để giảm sử dụng ổ đĩa',
                    'func': 'disable_search_indexing',
                    'impact': 'CAO'
                },
                {
                    'name': 'Tắt Defragmentation',
                    'desc': 'Tắt defrag tự động (cho SSD)',
                    'func': 'disable_defrag',
                    'impact': 'TRUNG BÌNH'
                },
                {
                    'name': 'Bật Write Caching',
                    'desc': 'Bật write cache để tăng tốc ghi',
                    'func': 'enable_write_caching',
                    'impact': 'TRUNG BÌNH'
                },
                {
                    'name': 'Tắt System Restore',
                    'desc': 'Tắt System Restore để tiết kiệm ổ đĩa',
                    'func': 'disable_system_restore',
                    'impact': 'TRUNG BÌNH'
                },
                {
                    'name': 'Dọn Dẹp File Tạm',
                    'desc': 'Xóa tất cả file tạm thời, cache',
                    'func': 'clean_temp_files',
                    'impact': 'THẤP'
                }
            ],
            'network': [
                {
                    'name': 'Tối Ưu TCP/IP',
                    'desc': 'Tối ưu TCP window, autotuning, RSS',
                    'func': 'optimize_tcp_stack',
                    'impact': 'CAO'
                },
                {
                    'name': 'Tắt Giới Hạn Mạng',
                    'desc': 'Tắt giới hạn băng thông của Windows',
                    'func': 'disable_network_throttling',
                    'impact': 'CAO'
                },
                {
                    'name': 'Tối Ưu DNS',
                    'desc': 'Đặt DNS nhanh (Cloudflare, Google)',
                    'func': 'optimize_dns',
                    'impact': 'TRUNG BÌNH'
                },
                {
                    'name': 'Tắt QoS Packet Scheduler',
                    'desc': 'Tắt dự trữ 20% băng thông của Windows',
                    'func': 'disable_qos',
                    'impact': 'TRUNG BÌNH'
                },
                {
                    'name': 'Bật Large Send Offload',
                    'desc': 'Giảm sử dụng CPU khi truyền dữ liệu',
                    'func': 'enable_lso',
                    'impact': 'TRUNG BÌNH'
                },
                {
                    'name': 'Làm Mới DNS & Reset Mạng',
                    'desc': 'Reset toàn bộ network stack',
                    'func': 'reset_network',
                    'impact': 'THẤP'
                }
            ],
            'gaming': [
                {
                    'name': 'Bật Game Mode',
                    'desc': 'Bật chế độ Game Mode của Windows',
                    'func': 'enable_game_mode',
                    'impact': 'TRUNG BÌNH'
                },
                {
                    'name': 'Tắt Tối Ưu Fullscreen',
                    'desc': 'Tắt tối ưu fullscreen để giảm input lag',
                    'func': 'disable_fullscreen_optimization',
                    'impact': 'CAO'
                },
                {
                    'name': 'Tắt HPET',
                    'desc': 'Tắt High Precision Timer để giảm độ trễ',
                    'func': 'disable_hpet',
                    'impact': 'CAO'
                },
                {
                    'name': 'Đặt GPU Hiệu Suất Cao',
                    'desc': 'Đặt GPU ở chế độ hiệu suất cao nhất',
                    'func': 'set_gpu_performance',
                    'impact': 'CAO'
                },
                {
                    'name': 'Tắt Game DVR',
                    'desc': 'Tắt Xbox Game Bar recording',
                    'func': 'disable_game_dvr',
                    'impact': 'TRUNG BÌNH'
                },
                {
                    'name': 'Tối Ưu Chuột/Bàn Phím',
                    'desc': 'Giảm input lag cho gaming',
                    'func': 'optimize_input_devices',
                    'impact': 'TRUNG BÌNH'
                },
                {
                    'name': 'Đóng Tiến Trình Nền',
                    'desc': 'Đóng tất cả tiến trình không cần thiết',
                    'func': 'kill_background_processes',
                    'impact': 'CAO'
                }
            ],
            'advanced': [
                {
                    'name': 'Tắt Thu Thập Dữ Liệu',
                    'desc': 'Tắt hoàn toàn telemetry của Windows',
                    'func': 'disable_telemetry',
                    'impact': 'TRUNG BÌNH'
                },
                {
                    'name': 'Tắt Windows Defender',
                    'desc': 'Tắt Windows Defender (cẩn thận!)',
                    'func': 'disable_defender',
                    'impact': 'CAO'
                },
                {
                    'name': 'Tắt Windows Update',
                    'desc': 'Tắt tự động cập nhật',
                    'func': 'disable_windows_update',
                    'impact': 'TRUNG BÌNH'
                },
                {
                    'name': 'Tắt Hiệu Ứng Hình Ảnh',
                    'desc': 'Tắt tất cả hiệu ứng đồ họa',
                    'func': 'disable_visual_effects',
                    'impact': 'TRUNG BÌNH'
                },
                {
                    'name': 'Tối Ưu Registry',
                    'desc': 'Tối ưu registry cho hiệu suất',
                    'func': 'optimize_registry',
                    'impact': 'TRUNG BÌNH'
                },
                {
                    'name': 'Tắt Chương Trình Khởi Động',
                    'desc': 'Tắt tất cả startup không cần thiết',
                    'func': 'disable_startup_programs',
                    'impact': 'CAO'
                },
                {
                    'name': 'Áp Dụng Tất Cả Tối Ưu',
                    'desc': '⚡ Áp dụng TẤT CẢ tối ưu một lần (khuyến nghị)',
                    'func': 'apply_all_optimizations',
                    'impact': 'CỰC MẠNH'
                }
            ]
        }
    else:  # English
        return {
            'game_boost': [
                {
                    'name': '🎮 GAME MODE ON',
                    'desc': '⚡ Enable all gaming optimizations - Boost FPS, reduce lag (can be turned OFF)',
                    'func': 'game_mode_on',
                    'impact': 'GAME ON',
                    'toggle': True
                },
                {
                    'name': '🔴 GAME MODE OFF',
                    'desc': '↩️ Restore normal settings after gaming',
                    'func': 'game_mode_off',
                    'impact': 'GAME OFF',
                    'toggle': True
                },
                {
                    'name': '🚀 Game Priority Boost',
                    'desc': 'Set high priority for running games - Toggle ON/OFF',
                    'func': 'toggle_game_priority',
                    'impact': 'SAFE'
                },
                {
                    'name': '🖥️ Disable Desktop Composition',
                    'desc': 'Disable Aero/DWM effects while gaming - Toggle ON/OFF',
                    'func': 'toggle_dwm',
                    'impact': 'SAFE'
                },
                {
                    'name': '🔇 Disable System Sounds',
                    'desc': 'Mute Windows sounds while gaming - Toggle ON/OFF',
                    'func': 'toggle_system_sounds',
                    'impact': 'SAFE'
                },
                {
                    'name': '📵 Disable Notifications',
                    'desc': 'Disable all Windows notifications - Toggle ON/OFF',
                    'func': 'toggle_notifications',
                    'impact': 'SAFE'
                },
                {
                    'name': '⏸️ Pause Windows Update',
                    'desc': 'Temporarily pause updates while gaming - Toggle ON/OFF',
                    'func': 'toggle_windows_update',
                    'impact': 'SAFE'
                },
                {
                    'name': '🧹 Clean RAM Before Gaming',
                    'desc': 'Free up maximum RAM for games - SAFE',
                    'func': 'clean_ram_for_gaming',
                    'impact': 'SAFE'
                },
                {
                    'name': '⚡ Ultimate Power Plan',
                    'desc': 'Set maximum power mode - Toggle ON/OFF',
                    'func': 'toggle_ultimate_power',
                    'impact': 'SAFE'
                },
                {
                    'name': '🎯 Disable Fullscreen Optimization',
                    'desc': 'Reduce input lag in fullscreen games - Toggle ON/OFF',
                    'func': 'toggle_fso',
                    'impact': 'SAFE'
                }
            ],
            'safe': [
                {
                    'name': '🧹 Clean Temporary Files',
                    'desc': 'Delete temp files, browser cache, recycle bin - 100% SAFE',
                    'func': 'safe_clean_temp',
                    'impact': 'SAFE'
                },
                {
                    'name': '🔄 Flush DNS Cache',
                    'desc': 'Clear DNS cache to speed up web access - 100% SAFE',
                    'func': 'safe_flush_dns',
                    'impact': 'SAFE'
                },
                {
                    'name': '💾 Free Up RAM',
                    'desc': 'Release unused RAM memory - 100% SAFE',
                    'func': 'safe_free_ram',
                    'impact': 'SAFE'
                },
                {
                    'name': '🖥️ Optimize Visual Effects',
                    'desc': 'Reduce effects for better speed (reversible) - SAFE',
                    'func': 'safe_visual_effects',
                    'impact': 'SAFE'
                },
                {
                    'name': '⚡ Optimize Power Plan',
                    'desc': 'Set Balanced or High Performance mode - SAFE',
                    'func': 'safe_power_plan',
                    'impact': 'SAFE'
                },
                {
                    'name': '🌐 Optimize Network Settings',
                    'desc': 'Basic TCP/IP optimization - 100% SAFE',
                    'func': 'safe_network_optimize',
                    'impact': 'SAFE'
                },
                {
                    'name': '📁 Disk Cleanup',
                    'desc': 'Run Windows Disk Cleanup utility - 100% SAFE',
                    'func': 'safe_disk_cleanup',
                    'impact': 'SAFE'
                },
                {
                    'name': '🔧 Repair System Files',
                    'desc': 'Run SFC and DISM to repair system files - SAFE',
                    'func': 'safe_repair_system',
                    'impact': 'SAFE'
                },
                {
                    'name': '🎯 Optimize Startup',
                    'desc': 'Show startup list for manual disable - SAFE',
                    'func': 'safe_startup_list',
                    'impact': 'SAFE'
                },
                {
                    'name': '🔋 Optimize Background Services',
                    'desc': 'Optimize unnecessary Windows services - 100% SAFE',
                    'func': 'safe_optimize_services',
                    'impact': 'SAFE'
                },
                {
                    'name': '✨ Apply All Safe Optimizations',
                    'desc': '⚡ Apply ALL safe optimizations - NO RISK',
                    'func': 'apply_all_safe',
                    'impact': 'SAFE'
                }
            ],
            'cpu': [
                {
                    'name': 'Disable CPU Parking',
                    'desc': 'Prevent Windows from disabling CPU cores',
                    'func': 'disable_cpu_parking',
                    'impact': 'HIGH'
                },
                {
                    'name': 'Set High Performance Power Plan',
                    'desc': 'CPU always runs at full speed',
                    'func': 'set_high_performance',
                    'impact': 'HIGH'
                },
                {
                    'name': 'Disable CPU Throttling',
                    'desc': 'Disable thermal throttling',
                    'func': 'disable_cpu_throttling',
                    'impact': 'MEDIUM'
                },
                {
                    'name': 'Optimize CPU Scheduling',
                    'desc': 'Prioritize foreground applications',
                    'func': 'optimize_cpu_scheduling',
                    'impact': 'MEDIUM'
                },
                {
                    'name': 'Disable Spectre/Meltdown Mitigation',
                    'desc': 'Disable security patches for 10-30% performance boost',
                    'func': 'disable_spectre_meltdown',
                    'impact': 'VERY HIGH'
                }
            ],
            'ram': [
                {
                    'name': 'Clear Memory Cache',
                    'desc': 'Clear RAM cache and free memory immediately',
                    'func': 'clear_memory_cache',
                    'impact': 'MEDIUM'
                },
                {
                    'name': 'Disable Paging Executive',
                    'desc': 'Keep kernel in RAM, no swap to disk',
                    'func': 'disable_paging_executive',
                    'impact': 'HIGH'
                },
                {
                    'name': 'Optimize Virtual Memory',
                    'desc': 'Optimize page file for best performance',
                    'func': 'optimize_virtual_memory',
                    'impact': 'MEDIUM'
                },
                {
                    'name': 'Disable Memory Compression',
                    'desc': 'Disable RAM compression (good if you have lots of RAM)',
                    'func': 'disable_memory_compression',
                    'impact': 'MEDIUM'
                },
                {
                    'name': 'Disable Superfetch/Prefetch',
                    'desc': 'Disable app prediction (good for SSD)',
                    'func': 'disable_superfetch',
                    'impact': 'MEDIUM'
                },
                {
                    'name': 'Kill Memory-Heavy Processes',
                    'desc': 'Auto-kill processes using too much RAM',
                    'func': 'kill_heavy_processes',
                    'impact': 'HIGH'
                }
            ],
            'disk': [
                {
                    'name': 'Optimize SSD Performance',
                    'desc': 'TRIM, disable indexing, optimize for SSD',
                    'func': 'optimize_ssd',
                    'impact': 'HIGH'
                },
                {
                    'name': 'Disable Windows Search Indexing',
                    'desc': 'Disable indexing to reduce disk usage',
                    'func': 'disable_search_indexing',
                    'impact': 'HIGH'
                },
                {
                    'name': 'Disable Disk Defragmentation',
                    'desc': 'Disable auto defrag (for SSD)',
                    'func': 'disable_defrag',
                    'impact': 'MEDIUM'
                },
                {
                    'name': 'Enable Write Caching',
                    'desc': 'Enable write cache for faster writes',
                    'func': 'enable_write_caching',
                    'impact': 'MEDIUM'
                },
                {
                    'name': 'Disable System Restore',
                    'desc': 'Disable System Restore to save disk space',
                    'func': 'disable_system_restore',
                    'impact': 'MEDIUM'
                },
                {
                    'name': 'Clean Temporary Files',
                    'desc': 'Delete all temp files and cache',
                    'func': 'clean_temp_files',
                    'impact': 'LOW'
                }
            ],
            'network': [
                {
                    'name': 'Optimize TCP/IP Stack',
                    'desc': 'Optimize TCP window, autotuning, RSS',
                    'func': 'optimize_tcp_stack',
                    'impact': 'HIGH'
                },
                {
                    'name': 'Disable Network Throttling',
                    'desc': 'Disable Windows bandwidth throttling',
                    'func': 'disable_network_throttling',
                    'impact': 'HIGH'
                },
                {
                    'name': 'Optimize DNS Settings',
                    'desc': 'Set fast DNS (Cloudflare, Google)',
                    'func': 'optimize_dns',
                    'impact': 'MEDIUM'
                },
                {
                    'name': 'Disable QoS Packet Scheduler',
                    'desc': 'Disable 20% bandwidth reservation',
                    'func': 'disable_qos',
                    'impact': 'MEDIUM'
                },
                {
                    'name': 'Enable Large Send Offload',
                    'desc': 'Reduce CPU usage when transferring data',
                    'func': 'enable_lso',
                    'impact': 'MEDIUM'
                },
                {
                    'name': 'Flush DNS & Reset Network',
                    'desc': 'Reset entire network stack',
                    'func': 'reset_network',
                    'impact': 'LOW'
                }
            ],
            'gaming': [
                {
                    'name': 'Enable Game Mode',
                    'desc': 'Enable Windows Game Mode',
                    'func': 'enable_game_mode',
                    'impact': 'MEDIUM'
                },
                {
                    'name': 'Disable Fullscreen Optimization',
                    'desc': 'Disable fullscreen optimization to reduce input lag',
                    'func': 'disable_fullscreen_optimization',
                    'impact': 'HIGH'
                },
                {
                    'name': 'Disable HPET',
                    'desc': 'Disable High Precision Timer to reduce latency',
                    'func': 'disable_hpet',
                    'impact': 'HIGH'
                },
                {
                    'name': 'Set GPU Performance Mode',
                    'desc': 'Set GPU to maximum performance mode',
                    'func': 'set_gpu_performance',
                    'impact': 'HIGH'
                },
                {
                    'name': 'Disable Game DVR',
                    'desc': 'Disable Xbox Game Bar recording',
                    'func': 'disable_game_dvr',
                    'impact': 'MEDIUM'
                },
                {
                    'name': 'Optimize Mouse/Keyboard',
                    'desc': 'Reduce input lag for gaming',
                    'func': 'optimize_input_devices',
                    'impact': 'MEDIUM'
                },
                {
                    'name': 'Kill Background Processes',
                    'desc': 'Kill all non-essential background processes',
                    'func': 'kill_background_processes',
                    'impact': 'HIGH'
                }
            ],
            'advanced': [
                {
                    'name': 'Disable Windows Telemetry',
                    'desc': 'Completely disable data collection',
                    'func': 'disable_telemetry',
                    'impact': 'MEDIUM'
                },
                {
                    'name': 'Disable Windows Defender',
                    'desc': 'Disable Windows Defender (be careful!)',
                    'func': 'disable_defender',
                    'impact': 'HIGH'
                },
                {
                    'name': 'Disable Windows Update',
                    'desc': 'Disable automatic updates',
                    'func': 'disable_windows_update',
                    'impact': 'MEDIUM'
                },
                {
                    'name': 'Disable Visual Effects',
                    'desc': 'Disable all visual effects',
                    'func': 'disable_visual_effects',
                    'impact': 'MEDIUM'
                },
                {
                    'name': 'Optimize Registry',
                    'desc': 'Optimize registry for performance',
                    'func': 'optimize_registry',
                    'impact': 'MEDIUM'
                },
                {
                    'name': 'Disable Startup Programs',
                    'desc': 'Disable all unnecessary startup programs',
                    'func': 'disable_startup_programs',
                    'impact': 'HIGH'
                },
                {
                    'name': 'Apply All Optimizations',
                    'desc': '⚡ Apply ALL optimizations at once (recommended)',
                    'func': 'apply_all_optimizations',
                    'impact': 'EXTREME'
                }
            ]
        }
