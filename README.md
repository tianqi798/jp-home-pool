# jp-home-pool

日本家庭宽带节点池（Mihomo / Clash proxy-provider 格式），节点来自
[VPN Gate](https://www.vpngate.net/) 公开志愿者清单，只保留 TCP、
非公共中继、非机房段的日本居民宽带节点。

- `jp.yaml` 由 GitHub Actions 每 6 小时自动刷新；刷新失败时保留上一版。
- 生成脚本 `scripts/build_clash.py` 来自
  [erick-hj010/vpngate-auto-sub](https://github.com/erick-hj010/vpngate-auto-sub)
  （MIT License），`scripts/make_pool.py` 做住宅池过滤。
- 本仓库只含公开节点数据，不含任何私人订阅或凭据。

用法：把 `jp.yaml` 的 raw 链接作为 proxy-provider 引入自己的 Mihomo
配置，并用 `override.dialer-proxy` 把整池挂到前置节点组后面。
客户端内核需支持 OpenVPN 出站（Mihomo ≥ 1.19.25，建议 ≥ 1.19.34）。
