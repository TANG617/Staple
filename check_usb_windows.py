#!/usr/bin/env python3
"""
Windows USB设备检查工具
使用Windows设备管理器信息来查看USB设备
"""

import subprocess
import re
import sys

def get_usb_devices_windows():
    """使用Windows命令获取USB设备信息"""
    print("正在使用Windows设备管理器获取USB设备信息...")
    print("=" * 80)
    
    try:
        # 使用PowerShell获取USB设备信息
        cmd = [
            "powershell", 
            "-Command", 
            "Get-PnpDevice -Class USB | Select-Object FriendlyName, InstanceId, Status | Format-Table -AutoSize"
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
        
        if result.returncode == 0:
            print("USB设备列表:")
            print(result.stdout)
        else:
            print("获取USB设备信息失败")
            print("错误:", result.stderr)
            
    except Exception as e:
        print(f"执行命令时出错: {e}")

def get_printer_devices():
    """获取打印机设备信息"""
    print("\n" + "=" * 80)
    print("正在获取打印机设备信息...")
    print("=" * 80)
    
    try:
        # 获取打印机设备
        cmd = [
            "powershell", 
            "-Command", 
            "Get-PnpDevice -Class Printer | Select-Object FriendlyName, InstanceId, Status | Format-Table -AutoSize"
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
        
        if result.returncode == 0:
            print("打印机设备列表:")
            print(result.stdout)
        else:
            print("获取打印机信息失败")
            print("错误:", result.stderr)
            
    except Exception as e:
        print(f"执行命令时出错: {e}")

def extract_vendor_product_ids():
    """从设备ID中提取Vendor ID和Product ID"""
    print("\n" + "=" * 80)
    print("从设备ID中提取Vendor ID和Product ID...")
    print("=" * 80)
    
    try:
        # 获取所有USB设备并提取ID
        cmd = [
            "powershell", 
            "-Command", 
            "Get-PnpDevice -Class USB | Select-Object FriendlyName, InstanceId"
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
        
        if result.returncode == 0:
            lines = result.stdout.strip().split('\n')
            
            print("设备ID解析:")
            print("-" * 80)
            
            for line in lines[2:]:  # 跳过标题行
                if line.strip():
                    # 查找包含VID和PID的行
                    if 'USB\\VID_' in line or 'USBSTOR\\VID_' in line:
                        parts = line.split()
                        if len(parts) >= 2:
                            device_name = ' '.join(parts[:-1])
                            device_id = parts[-1]
                            
                            # 提取VID和PID
                            vid_match = re.search(r'VID_([0-9A-F]{4})', device_id, re.IGNORECASE)
                            pid_match = re.search(r'PID_([0-9A-F]{4})', device_id, re.IGNORECASE)
                            
                            if vid_match and pid_match:
                                vid = vid_match.group(1)
                                pid = pid_match.group(1)
                                print(f"设备: {device_name}")
                                print(f"  Vendor ID: 0x{vid}")
                                print(f"  Product ID: 0x{pid}")
                                print(f"  完整ID: {device_id}")
                                print("-" * 40)
        else:
            print("获取设备ID失败")
            print("错误:", result.stderr)
            
    except Exception as e:
        print(f"执行命令时出错: {e}")

def main():
    """主函数"""
    print("Windows USB设备检查工具")
    print("=" * 80)
    
    get_usb_devices_windows()
    get_printer_devices()
    extract_vendor_product_ids()
    
    print("\n" + "=" * 80)
    print("解决方案建议:")
    print("1. 如果看到EPSON打印机设备，记下其Vendor ID和Product ID")
    print("2. 安装libusb驱动:")
    print("   - 下载Zadig: https://zadig.akeo.ie/")
    print("   - 运行Zadig，选择你的打印机")
    print("   - 安装libusb驱动")
    print("3. 或者使用网络打印机连接（如果打印机支持）")
    print("4. 确保以管理员权限运行Python脚本")

if __name__ == "__main__":
    main()

