#!/bin/bash

# 1. 這次我們只檢查我們建立的模擬服務
CRITICAL_SERVICES=(
    "dbus.service"
)

echo "[Health-Check] 正在驗證 Day 3 模擬服務狀態..."

# 2. 檢查 D-Bus 守護進程是否在跑
for svc in "${CRITICAL_SERVICES[@]}"; do
    STATUS=$(systemctl is-active $svc 2>/dev/null || echo "inactive")
    # 注意：在 Docker 中 systemctl 有時會失效，我們改用 ps 檢查
    if ! ps aux | grep -v grep | grep -q "dbus-daemon"; then
        echo "[Error] D-Bus 守護進程未啟動！"
        exit 1
    fi
done

# 3. 關鍵對帳：檢查我們的 Power 服務是否掛載在總線上
# 這是 PM 最在乎的「功能可用性」檢查
busctl list | grep -q "xyz.openbmc_project.Power.Control"
if [ $? -ne 0 ]; then
    echo "[Error] 找不到 Power Control 服務！更新可能導致功能失效。"
    exit 1
fi

# 4. 檢查具體屬性：確保回傳值是 "On"
STATE=$(busctl call xyz.openbmc_project.Power.Control /xyz/openbmc_project/control/host0 xyz.openbmc_project.Control.Power GetStatus | awk '{print $2}' | tr -d '"')
if [ "$STATE" != "On" ]; then
    echo "[Error] 服務雖在，但狀態異常 (預期: On, 實際: $STATE)"
    exit 1
fi

echo "[Success] Day 3 模擬服務自檢通過！系統健康，取消 Fallback。"
exit 0