# 局域网 TCP 通信工具使用说明

在一台设备上运行 `server.py`，在另一台设备上运行 `client.py`。客户端发送一条短消息后，服务端会显示内容、字节数和字符数，再将原文发回客户端。也可以在同一台电脑上打开两个终端练习。

> **使用范围**　请在可信局域网内使用。消息以明文传输，程序没有身份验证，任何能连接的客户端都可以请求关闭服务。请勿发送密码等敏感信息，也不要把端口映射到公网。

## 1. 快速启动

以下命令适用于项目目录中已有 `.venv` 的 Mac。首次在其他电脑上使用时，先看第 2 节。

**终端 A · 启动服务端**

```bash
cd "$HOME/Desktop/Cybersecurity/Tool by self/局域网内使用TCP通信"
.venv/bin/python3 server.py
```

如果出现网卡列表，输入与客户端所在局域网对应的编号，按回车。看到 `Server waiting for connections...` 后，记下屏幕上的 **Server IP** 和 **Server Port**，保留这个终端。

**终端 B · 启动客户端**

```bash
cd "$HOME/Desktop/Cybersecurity/Tool by self/局域网内使用TCP通信"
python3 client.py
```

按提示依次输入终端 A 显示的 IP 和端口，每项输入后按回车。输入 `你好`，看到 `Server Received: 你好` 就完成了第一次通信。

**结束练习**　在客户端输入 `quit`。选 `N` 只退出当前客户端，选 `Y` 会同时停止服务端。

## 2. 首次在其他设备上使用

- 两台设备都需要 Python 3，且客户端能访问服务端所选的 IPv4 地址和 TCP 端口 `9000`。运行期间无需连接 Internet。
- 服务端设备需要 `server.py` 和第三方库 `psutil`。客户端设备只需 `client.py` 和 Python 3。
- 以下命令适用于 macOS 和 Ubuntu。先在终端进入对应脚本所在的文件夹。项目换了位置时，请使用实际路径。

### 服务端安装与运行

在新设备上创建自己的虚拟环境。首次从软件源安装 `psutil` 通常需要联网。

```bash
python3 -m venv .venv
.venv/bin/python3 -m pip install psutil
.venv/bin/python3 server.py
```

以后启动只需执行最后一行。直接指定 `.venv/bin/python3` 可以确保安装依赖和启动程序用的是同一个解释器。

### 客户端运行

```bash
python3 client.py
```

## 3. 选择正确的 IP 地址

服务端会查找已启用网卡上的 IPv4 地址，排除 `127.*` 回环地址、`0.0.0.0` 和重复地址。

| 可用地址数 | 服务端行为 | 你需要做什么 |
| --- | --- | --- |
| 0 | 显示 `No available IPv4 address.` 并退出 | 连接 Wi-Fi 或网线，确认已获得 IPv4 地址，再启动服务端 |
| 1 | 自动选中 | 确认显示的 IP 可从客户端访问 |
| 多个 | 列出网卡和地址 | 输入对应的数字编号，输错可以重试 |

例如，假设客户端连接的是家庭 Wi-Fi，服务端的 Wi-Fi 地址是 `192.168.100.39`，列表中还出现了 VPN 地址。

```text
Available Network Interfaces
1 : en0 192.168.100.39
2 : utun3 100.64.10.20
==============================
Please select an IP: 1
```

输入 `1` 后，服务端会显示类似以下内容。

```text
==============================
Hostname: ANdeMacBook-Air.local
Server IP: 192.168.100.39
Server Port: 9000
==============================
Server is listening...
Server waiting for connections...
```

**客户端请填写本次启动实际显示的地址。** 上面的 IP 仅作示例。同机测试也要使用显示的 IP，因为服务端只绑定了选中的地址。切换网络后，请重启服务端并重新确认 IP。

## 4. 发送消息并核对结果

客户端示例会话如下。输入 IP 时不要带端口，下一行再输入端口号。

```text
Please enter the server IP address: 192.168.100.39
Please enter the server port: 9000
Connected to server!
Client:你好
Server Received: 你好
Client:Hello
Server Received: Hello
```

服务端会打印收到的内容，每次新连接都从第 1 条开始计数。

```text
Message 1 : 你好
Bytes: 6
Characters: 2
Message 2 : Hello
Bytes: 5
Characters: 5
```

- 单按回车或只输入空格，客户端会重新提示，不发送消息。
- `Bytes` 是收到的字节数，`Characters` 是 UTF-8 解码后 Python 字符串的长度。
- 客户端等待用户输入时没有 5 秒限制。连接、发送或等待回复时，套接字操作有 5 秒超时限制。

## 5. 退出、重连与停止服务

在**客户端**的 `Client:` 提示后输入 `quit`，按回车。客户端会询问 `Do you want to close server? (Y/N)`。

| 输入 | 当前客户端 | 服务端 |
| --- | --- | --- |
| `N` | 收到 `Goodbye!` 后退出 | 关闭当前连接，继续等待下一位客户端 |
| `Y` | 收到 `Goodbye!` 后退出 | 关闭当前连接，停止监听并退出 |
| 其他内容 | 提示重新输入 Y 或 N | 继续等待 |

`quit` 和选项都忽略大小写及首尾空格。两种有效选项都会结束当前会话。选 `N` 后要再次聊天，重新运行 `python3 client.py` 即可。选 `Y` 后需要先重启服务端。

> `Only close the client` 是客户端选择 N 时自动发送的保留文本。直接把这句话原样作为聊天内容发送也会触发断开。服务端操作者可在服务端终端按 `Ctrl+C` 停止服务。

### 用两次连接验证退出功能

1. 连接后发送 `你好`，确认收到相同内容。输入 `quit`，选择 `N`。
2. 确认服务端再次显示 `Server waiting for connections...`。保持服务端运行，重新启动客户端并连接。
3. 发送 `Hello`，确认服务端从 `Message 1` 重新计数。输入 `quit`，选择 `Y`，确认两个终端都回到命令行。

## 6. 常见问题

| 现象 | 排查方法 |
| --- | --- |
| `ModuleNotFoundError: No module named 'psutil'` | 在项目目录执行 `.venv/bin/python3 -m pip show psutil`。若缺失，按第 2 节安装。启动时用 `.venv/bin/python3 server.py`。即使终端显示 `(.venv)`，手动指定 `/opt/homebrew/bin/python3` 也会绕过虚拟环境。 |
| `externally-managed-environment` | 按第 2 节在项目虚拟环境里安装，无需 `sudo pip3`。 |
| `Address already in use` | 检查是否已有服务端正在运行。刚才选择 N 后，原服务端会继续占用 9000 端口，可直接重连。 |
| `Connection failed` 或 `Connection refused` | 确认服务端已开始监听，核对 IP 和端口。若刚选过 Y，请重新启动服务端。 |
| `Connection timeout!` | 检查两台设备之间的网络是否互通、是否选错 VPN 网卡，以及访客 Wi-Fi 的设备隔离或防火墙是否阻止了 TCP 9000。 |
| `Communication timeout!` | 当前服务端依次处理连接。若另一客户端仍在聊天，先让它用 `quit` 选 N 退出，再重新连接。 |
| `Server disconnected!` | 服务端已关闭当前连接。确认服务端仍在运行，再重新启动客户端。 |

## 7. 当前版本的限制

- 同一时刻只处理一个客户端。其他客户端可能显示已连接，但需要等前一个会话结束后才能收到回复。
- 请用简短文本练习。双方每次调用 `recv(1024)` 最多读取 1024 字节，TCP 可能把一次发送拆成多次接收。程序尚未实现完整消息重组，长文本可能出现回复不完整或 UTF-8 解码错误。
