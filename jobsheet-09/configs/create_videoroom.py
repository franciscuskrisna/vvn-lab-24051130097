#!/usr/bin/env python3
"""
create_videoroom.py - Skrip Pembuat Room Janus VideoRoom via REST API
Praktikum Voice and Video Network 2026 - PTI & TI UNY
Jobsheet 09: Komunikasi Multiparty dengan SFU-Janus VideoRoom
"""

import urllib.request
import json
import sys
import random

JANUS_URL = "http://localhost:8088/janus"

def main():
    room_id = int(sys.argv[1]) if len(sys.argv) > 1 else 1234
    print(f"[*] Menghubungi Janus Gateway di {JANUS_URL}...")
    
    # 1. Buat sesi
    session_payload = {"janus": "create", "apisecret": "CHANGE_ME", "transaction": f"trn_{random.randint(1000, 9999)}"}
    try:
        req = urllib.request.Request(JANUS_URL, data=json.dumps(session_payload).encode(), headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=5) as res:
            resp_data = json.loads(res.read().decode())
            session_id = resp_data.get("data", {}).get("id")
            print(f"[V] Sesi Janus Terbentuk (ID: {session_id})")
    except Exception as e:
        print(f"[X] Gagal menghubungi Janus: {e}")
        print("    Pastikan Janus telah berjalan via: docker compose up -d")
        sys.exit(1)
        
    # 2. Attach plugin videoroom
    attach_url = f"{JANUS_URL}/{session_id}"
    attach_payload = {
        "janus": "attach",
        "apisecret": "CHANGE_ME",
        "plugin": "janus.plugin.videoroom",
        "transaction": f"trn_{random.randint(1000, 9999)}"
    }
    req = urllib.request.Request(attach_url, data=json.dumps(attach_payload).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=5) as res:
        resp_data = json.loads(res.read().decode())
        handle_id = resp_data.get("data", {}).get("id")
        print(f"[V] Handle Plugin VideoRoom Terbentuk (ID: {handle_id})")
        
    # 3. Create room
    create_url = f"{JANUS_URL}/{session_id}/{handle_id}"
    create_payload = {
        "janus": "message",
        "apisecret": "CHANGE_ME",
        "body": {
            "request": "create",
            "room": room_id,
            "description": f"VVN Lab Multi-Party Room {room_id}",
            "publishers": 6,
            "bitrate": 512000,
            "videocodec": "vp8,h264",
            "audiocodec": "opus"
        },
        "transaction": f"trn_{random.randint(1000, 9999)}"
    }
    req = urllib.request.Request(create_url, data=json.dumps(create_payload).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=5) as res:
        resp_data = json.loads(res.read().decode())
        print(f"[V] VideoRoom Berhasil Dibuat!")
        print(f"    Room ID     : {room_id}")
        print(f"    Deskripsi   : VVN Lab Multi-Party Room {room_id}")
        print(f"    Max Peserta : 6 publisher")
        print(f"    Bitrate Max : 512 kbps per stream")

if __name__ == "__main__":
    main()
