# 小雪 IPTV 源

一个自建 IPTV 直播源的架子：频道清单在 `channels.json`，运行脚本生成播放器能导入的 `playlist.m3u`。

## 用法

```bash
python3 build.py           # 逐个检测频道是否能播，只保留活的，生成 playlist.m3u
python3 build.py --serve   # 生成后在本机 8080 端口提供订阅地址
```

局域网订阅地址：`http://<这台机器的IP>:8080/playlist.m3u`
把这个地址填进播放器的「添加 M3U 播放列表 / 直播源」即可（TiviMate、影视仓、Kodi PVR IPTV Simple Client 等都支持）。

## 加频道

往 `channels.json` 的 `channels` 里加条目：`name` 频道名、`group` 分组、`logo` 台标图片地址（可空）、`url` 直播流地址（.m3u8）。
只加你有权观看的公开/授权直播流。`epg_url` 可填节目单（XMLTV）地址。

## 长期托管

- 家里有常开的电脑/路由器/NAS：`python3 build.py --serve`，或把文件夹放进任意静态文件服务器
- 想外网访问：把 `playlist.m3u` 放到 GitHub 仓库，用 raw 链接当订阅地址，改完频道重新生成再推送
