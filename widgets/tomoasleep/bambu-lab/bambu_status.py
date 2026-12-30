"""Read one local Bambu Lab MQTT status report."""
import getpass
import hashlib
import ipaddress
import json
import os
from pathlib import Path
import re
import ssl
import sys
import tempfile
import time

import paho.mqtt.client as mqtt

CONFIG = Path.home() / ".config/bambu-tile/printer.json"


class Printer(mqtt.Client):
    # Check the local printer's certificate before MQTT sends credentials.
    def _ssl_wrap_socket(self, sock):
        tls = super()._ssl_wrap_socket(sock)
        fingerprint = hashlib.sha256(tls.getpeercert(True)).hexdigest()
        if self.pin and self.pin != fingerprint:
            tls.close()
            raise ssl.CertificateError("printer changed")
        self.pin = fingerprint
        return tls


def query(cfg):
    client = Printer(mqtt.CallbackAPIVersion.VERSION2)
    client.pin = cfg.get("pin")
    client.connect_timeout = 3
    client.tls_set(cert_reqs=ssl.CERT_NONE)
    client.tls_insecure_set(True)
    client.username_pw_set("bblp", cfg["code"])
    topic = "device/" + cfg["serial"]
    report = {}
    errors = []

    def connected(c, userdata, flags, reason, props):
        if reason.is_failure:
            errors.append("アクセスコードを確認")
        else:
            c.subscribe(topic + "/report")

    def subscribed(c, userdata, mid, reasons, props):
        if any(r.is_failure for r in reasons):
            errors.append("購読不可・LAN設定を確認")
            return
        request = {"pushing": {"sequence_id": "0", "command": "pushall"}}
        c.publish(topic + "/request", json.dumps(request))

    def received(c, userdata, msg):
        try:
            data = json.loads(msg.payload).get("print")
            if isinstance(data, dict):
                report.update(data)
        except (ValueError, AttributeError):
            pass

    client.on_connect = connected
    client.on_subscribe = subscribed
    client.on_message = received
    try:
        client.connect(cfg["ip"], 8883)
        deadline = time.monotonic() + 6
        while time.monotonic() < deadline and not errors:
            rc = client.loop(timeout=0.5)
            if report.get("gcode_state") and (
                "mc_percent" in report or report["gcode_state"] == "IDLE"
            ):
                break
            if rc:
                errors.append("切断・LAN設定を確認")
        if errors or not report.get("gcode_state"):
            return {"error": errors[0] if errors else "応答なし・製造番号を確認"}
        cfg["pin"] = client.pin
        return summarize(report)
    except ssl.CertificateError:
        return {"error": "証明書変更・接続先を確認"}
    except OSError:
        return {"error": "接続不可・Wi-Fiと電源を確認"}
    finally:
        client.disconnect()


def summarize(data):
    state = data["gcode_state"]
    label = {"RUNNING": "印刷中", "PAUSE": "一時停止", "FINISH": "完了",
             "FAILED": "失敗", "IDLE": "待機中", "PREPARE": "準備中",
             "SLICING": "スライス中"}.get(state, state)
    mins = data.get("mc_remaining_time")
    eta = ""
    if state == "RUNNING" and mins is not None:
        h, m = divmod(max(0, int(mins)), 60)
        eta = "残り " + (f"{h}時間" if h else "") + f"{m}分"
    name = data.get("subtask_name") or data.get("gcode_file") or "名称未取得"
    temps = "   ".join(f"{title} {float(data[key]):.0f}°" for key, title in
                       [("nozzle_temper", "ノズル"), ("bed_temper", "ベッド")]
                       if data.get(key) is not None)
    return dict(label=label, state=state, pct=data.get("mc_percent"), eta=eta, temps=temps,
                name=name, ts=int(time.time()))


def setup():
    print("信頼できる自宅のLANで、プリンター本体の情報を入力してください。")
    print("初回接続時の証明書を記録します。コードは端末内に平文で保存します。")
    ip = ipaddress.IPv4Address(input("IPアドレス: ").strip())
    if not ip.is_private or ip.is_loopback or ip.is_unspecified:
        raise ValueError
    serial = input("シリアル番号 (SN): ").strip().upper()
    code = getpass.getpass("LANアクセスコード: ").strip()
    if not re.fullmatch("[A-Z0-9]+", serial) or not code:
        raise ValueError
    cfg = dict(ip=str(ip), serial=serial, code=code)
    result = query(cfg)
    if "error" in result:
        print(result["error"], "（保存していません）")
        return
    CONFIG.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=CONFIG.parent, delete=False) as tmp:
        json.dump(cfg, tmp)
    os.replace(tmp.name, CONFIG)
    print("接続成功・設定を保存しました。状態:", result["label"])


if __name__ == "__main__":
    if sys.argv[1:] == ["setup"]:
        try:
            setup()
        except ValueError:
            print("入力内容を確認してください。")
        input("Enter で閉じる")
    elif CONFIG.exists():
        print(json.dumps(query(json.loads(CONFIG.read_text()))))
    else:
        print('{"setup":true}')
