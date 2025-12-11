# 微信聊天记录导出工具

**没有任何用途，仅用于测试上传!**

**没有任何用途，仅用于测试上传!**

**没有任何用途，仅用于测试上传!**



一个用于导出和备份Windows PC端微信聊天记录的Python工具。

## 重要声明

**此工具仅用于导出和备份您自己的微信聊天记录，请勿用于非法用途。未经授权访问他人聊天记录是违法的。**

使用此工具即表示您同意：
- 仅用于导出您自己的数据
- 遵守相关法律法规
- 不侵犯他人隐私
- 自行承担使用风险

## 功能特性

- 支持导出Windows PC端微信聊天记录
- 支持多种导出格式：
  - TXT（纯文本）
  - HTML（网页格式，带样式）
  - JSON（结构化数据）
  - Excel（表格格式）
- 自动查找微信数据目录
- 支持批量导出
- 支持数据库解密（需要密钥）

## 项目结构

```
wechat_exporter/
├── main.py                 # 主程序入口
├── requirements.txt        # 依赖包列表
├── README.md              # 项目说明文档
├── config/                # 配置文件目录
│   └── config.example.json
├── output/                # 导出结果目录
├── src/                   # 源代码目录
│   ├── __init__.py
│   ├── core/              # 核心模块
│   │   ├── __init__.py
│   │   ├── wechat_db.py   # 数据库读取
│   │   └── decryptor.py   # 数据库解密
│   ├── exporters/         # 导出器模块
│   │   ├── __init__.py
│   │   ├── base_exporter.py
│   │   ├── txt_exporter.py
│   │   ├── html_exporter.py
│   │   ├── json_exporter.py
│   │   └── excel_exporter.py
│   └── utils/             # 工具模块
│       ├── __init__.py
│       └── logger.py
```

## 安装

### 1. 克隆或下载项目

```bash
git clone https://github.com/yourusername/wechat_exporter.git
cd wechat_exporter
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

### 基本用法

1. **列出所有微信账号**

```bash
python main.py --list-accounts
```

2. **导出聊天记录（HTML格式）**

```bash
python main.py -a <账号ID>
```

3. **导出为其他格式**

```bash
# 导出为TXT格式
python main.py -a <账号ID> -f txt

# 导出为JSON格式
python main.py -a <账号ID> -f json

# 导出为Excel格式
python main.py -a <账号ID> -f excel
```

4. **导出特定联系人的聊天记录**

```bash
python main.py -a <账号ID> -c 联系人1 联系人2
```

5. **指定微信目录和输出目录**

```bash
python main.py -d "C:\Users\YourName\Documents\WeChat Files" -a <账号ID> -o my_exports
```

### 命令行参数

```
-d, --dir           微信数据目录路径（可选，程序会自动查找）
-a, --account       微信账号ID（必需）
-f, --format        导出格式：txt, html, json, excel（默认：html）
-c, --contacts      要导出的联系人列表（可选，不指定则导出全部）
-k, --key           数据库解密密钥（如果需要）
-o, --output        输出目录（默认：output）
--list-accounts     列出所有微信账号
```

## 关于数据库解密

### 为什么需要解密？

微信PC端的数据库是加密的，如果无法直接读取数据库，需要先解密。

### 如何获取解密密钥？

推荐使用以下开源工具获取密钥：

1. **PyWxDump**（推荐）
   - 项目地址：https://github.com/xaoyaoo/PyWxDump
   - 功能强大，支持自动获取密钥

2. **SharpWxDump**
   - 项目地址：https://github.com/AdminTest0/SharpWxDump
   - C#实现，可从内存中提取密钥

### 使用解密密钥

```bash
python main.py -a <账号ID> -k <密钥>
```

## 注意事项

### 1. 数据库访问

- 导出前请**先关闭微信**，否则可能无法访问数据库文件
- 确保有足够的磁盘空间用于导出

### 2. 数据安全

- 导出的聊天记录包含隐私信息，请妥善保管
- 不要将导出文件分享给他人
- 建议对导出文件进行加密存储

### 3. 支持的微信版本

- 主要支持Windows PC端微信
- 不同版本的微信数据库结构可能有差异
- 如遇到问题，请检查微信版本

### 4. 消息类型

目前支持的消息类型：
- 文本消息（完整支持）
- 图片消息（标记为[图片]）
- 语音消息（标记为[语音]）
- 视频消息（标记为[视频]）
- 文件消息（标记为[文件]）
- 系统消息（标记为[系统消息]）

## 常见问题

### Q1: 找不到微信目录？

A: 手动指定微信目录：
```bash
python main.py -d "C:\Users\YourName\Documents\WeChat Files" --list-accounts
```

### Q2: 无法读取数据库？

A: 可能的原因：
1. 微信正在运行，请关闭微信后重试
2. 数据库已加密，需要提供解密密钥
3. 没有文件访问权限

### Q3: 导出的文件乱码？

A: 确保使用UTF-8编码打开文件。大多数现代编辑器都支持UTF-8。

### Q4: 能导出图片和文件吗？

A: 当前版本主要导出文本内容，图片和文件会标记类型但不会复制文件本身。

## 开发计划

- [ ] 支持导出图片和文件
- [ ] 支持Mac版微信
- [ ] 支持Android微信（需要root）
- [ ] 添加图形界面
- [ ] 支持增量备份
- [ ] 添加数据统计分析功能

## 参考项目

感谢以下开源项目提供的参考：

- [PyWxDump](https://github.com/xaoyaoo/PyWxDump) - 微信数据库解密
- [SharpWxDump](https://github.com/AdminTest0/SharpWxDump) - 微信密钥提取

## 许可证

本项目仅供学习和个人使用，请勿用于商业用途或非法用途。

## 免责声明

- 本工具仅用于个人数据备份和学习研究
- 使用本工具造成的任何后果由使用者自行承担
- 开发者不对使用本工具导致的任何问题负责
- 请遵守相关法律法规，不要侵犯他人隐私

## 联系方式

如有问题或建议，别提交Issue。

---

**再次提醒：请仅用于导出您自己的数据，尊重他人隐私！**
