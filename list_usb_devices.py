#!/usr/bin/env python3
"""
USB设备列表工具
列出系统中所有USB设备的Vendor ID和Product ID
"""

try:
    import usb.core
    import usb.util
    import usb.backend.libusb1
    import usb.backend.libusb0
    import usb.backend.openusb
except ImportError:
    print("请先安装pyusb: pip install pyusb")
    exit(1)

def list_usb_devices():
    """列出所有USB设备"""
    print("正在扫描USB设备...")
    print("=" * 80)
    
    # 尝试不同的后端
    backends = [
        ('libusb1', usb.backend.libusb1),
        ('libusb0', usb.backend.libusb0), 
        ('openusb', usb.backend.openusb)
    ]
    
    devices_found = []
    
    for backend_name, backend in backends:
        try:
            print(f"尝试使用 {backend_name} 后端...")
            devices = usb.core.find(find_all=True, backend=backend)
            
            for device in devices:
                try:
                    vendor_id = device.idVendor
                    product_id = device.idProduct
                    
                    # 尝试获取设备描述
                    try:
                        vendor_name = usb.util.get_string(device, device.iManufacturer)
                    except:
                        vendor_name = "Unknown"
                        
                    try:
                        product_name = usb.util.get_string(device, device.iProduct)
                    except:
                        product_name = "Unknown"
                    
                    device_info = {
                        'vendor_id': vendor_id,
                        'product_id': product_id,
                        'vendor_name': vendor_name,
                        'product_name': product_name,
                        'backend': backend_name
                    }
                    
                    if device_info not in devices_found:
                        devices_found.append(device_info)
                        
                except Exception as e:
                    print(f"  读取设备信息时出错: {e}")
                    continue
                    
        except Exception as e:
            print(f"  {backend_name} 后端不可用: {e}")
            continue
    
    # 显示结果
    if devices_found:
        print(f"\n找到 {len(devices_found)} 个USB设备:")
        print("-" * 80)
        print(f"{'Vendor ID':<10} {'Product ID':<12} {'Vendor Name':<20} {'Product Name':<30}")
        print("-" * 80)
        
        for device in devices_found:
            print(f"0x{device['vendor_id']:04X}    0x{device['product_id']:04X}    "
                  f"{device['vendor_name'][:18]:<20} {device['product_name'][:28]:<30}")
        
        print("\n" + "=" * 80)
        print("对于EPSON打印机，通常Vendor ID是0x04b8")
        print("常见的EPSON打印机Product ID:")
        print("  - TM-T88III: 0x0202")
        print("  - TM-T88IV: 0x0202") 
        print("  - TM-T88VI: 0x0202")
        print("  - TM-T70: 0x0202")
        print("  - TM-T20II: 0x0202")
        print("  - TM-T20III: 0x0202")
        
    else:
        print("未找到任何USB设备")
        print("\n可能的原因:")
        print("1. 没有安装USB后端驱动")
        print("2. 设备未正确连接")
        print("3. 需要管理员权限")

if __name__ == "__main__":
    list_usb_devices()

