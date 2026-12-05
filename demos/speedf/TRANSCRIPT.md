Every call of the run with its reply, in order: 37 calls. `<volatile>` stands for a value that changes from run to run, and `<host>` for one this host decides.

**1. `start`**: OK start: speedf on MAME from the game's own start profile (9 keys), rom_check OK, 225 symbols

<details><summary>call and reply</summary>

```json
{
  "shared": true,
  "background": true,
  "display": "<host>",
  "profile": "<host>",
  "inipath": "<host>",
  "state_dir": "<host>"
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "system": "speedf",
  "binary": "<volatile>",
  "binary_origin": "<volatile>",
  "version": "0.289 (unknown)",
  "pid": "<volatile>",
  "stub_port": "<volatile>",
  "scratch_dir": "<volatile>",
  "state_dir": "./tmp/demos/speedf/speedf-states",
  "cfg": {"available": false, "why": "no cfg was given, so MAME runs on its defaults"},
  "debugger": {
    "attached": "gdbstub",
    "note": "MAME runs with -debug under this stub. A capture taken at one of this session's stops can land a frame away from an autoboot golden taken by a frame notifier at the same count, in a scene that changes every frame: compare a live capture with a live golden"
  },
  "errorlog_path": "<volatile>",
  "stdout_path": "<volatile>",
  "rom_check": "OK",
  "symbols_total": 225,
  "symbols_format": "tsv",
  "symbols_by_class": {"CODE": 167, "DATA": 58},
  "symbols_by_cpu": {":maincpu": 225},
  "registers": ["EAX", "ECX", "EDX", "EBX", "ESP", "EBP", "ESI", "EDI", "EIP", "EFLAGS", "CS", "SS", "DS", "ES", "FS", "GS", "ST0", "ST1", "ST2", "ST3", "ST4", "ST5", "ST6", "ST7", "FCTRL", "FSTAT", "FTAG", "FISEG", "FIOFF", "FOSEG", "FOOFF", "FOP"],
  "pc": "0x000ffff0",
  "frame": 0,
  "frame_symbol": "frame",
  "view": "native",
  "views": ["Screen 0 Standard (4:3)", "Screen 0 Pixel Aspect (8:5)", "Cocktail"],
  "background": true,
  "flags": "<volatile>",
  "boot_lua_path": "<volatile>",
  "presence": true,
  "overlay": {
    "layers": ["edge", "record"],
    "lacking": {"pointer": "MAME has no pointer to draw: its inputs are port fields, not a mouse"},
    "notes": {
      "record": "a stopped machine is not repainted to animate, so the mark stays lit and does not blink"
    }
  },
  "machine": {"cpus": 1, "spaces": 2, "address_map": 16, "regions": 2, "shares": 0, "screens": 1, "rom_files": 3},
  "declarations": {
    "persistent": true,
    "path": "./tmp/demos/speedf/speedf-states/declarations.json",
    "key": "<volatile>",
    "held": 0,
    "fingerprint": "e08811564190b354",
    "rearm": {"rearmed": [], "stale": [], "unresolved": [], "unarmable": [], "evaluated": []},
    "comments": {"rearmed": [], "stale": [], "unresolved": [], "unarmable": []}
  },
  "recommended_release": "0.289",
  "window": "<volatile>",
  "kept": "1 saved for `promote`",
  "profile": {
    "name": "<volatile>",
    "file": "<volatile>",
    "supplied": ["bases", "binary", "boot_seconds", "reference_addr", "reference_base", "reference_rom", "rompath", "symbols", "system"]
  },
  "names": [
    {"field": "pc", "number": "0x000ffff0", "kind": "symbol", "name": "<volatile>", "delta": 9887}
  ],
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "altering_writes": 0,
    "console": {"thread_errors": 0, "reruns": 0, "lost": 0}
  }
}
```

</details>

**2. `run_to`**: OK to the demo: stopped at startdemo

<details><summary>call and reply</summary>

```json
{
  "ref": "startdemo",
  "control": "new_irq_video",
  "seconds": 300
}
```

```json
{
  "summary": "run_to startdemo: TARGET, control counted 920",
  "status": "ok",
  "verdict": "TARGET",
  "control_hits": 920,
  "controls": [
    {"ref": "new_irq_video", "cpu": ":maincpu", "hits_in_run": 920}
  ],
  "cause": "target startdemo",
  "stop_seq": 2,
  "pc": "0x000f5e2f",
  "cpu": ":maincpu",
  "frame": 923,
  "regs": {
    "EAX": "0x0000",
    "ECX": "0x0000",
    "EDX": "0x0000",
    "EBX": "0x0421",
    "ESP": "0xbfce",
    "EBP": "0x0037",
    "ESI": "0x300f",
    "EDI": "0xb00f",
    "EIP": "0x000f5e2f",
    "EFLAGS": "0xf047",
    "CS": "0xed00",
    "SS": "0x0040",
    "DS": "0x0040",
    "ES": "0x1000",
    "FS": "0x00000000",
    "GS": "0x00000000",
    "ST0": "0x00000000000000000000",
    "ST1": "0x00000000000000000000",
    "ST2": "0x00000000000000000000",
    "ST3": "0x00000000000000000000",
    "ST4": "0x00000000000000000000",
    "ST5": "0x00000000000000000000",
    "ST6": "0x00000000000000000000",
    "ST7": "0x00000000000000000000",
    "FCTRL": "0x00000000",
    "FSTAT": "0x00000000",
    "FTAG": "0x00000000",
    "FISEG": "0x00000000",
    "FIOFF": "0x00000000",
    "FOSEG": "0x00000000",
    "FOOFF": "0x00000000",
    "FOP": "0x00000000"
  },
  "instruction": {"address": "F5E2F", "bytes": "06", "text": "push    ds1", "symbol": "startdemo", "delta": 0},
  "following": ["F5E30: 1E             push    ds0", "F5E31: 1E             push    ds0", "F5E32: 07             pop     ds1", "F5E33: 0E             push    ps", "F5E34: 1F             pop     ds0", "F5E35: 8B D8          mov     bw,aw", "F5E37: D1 E3          shl     bw,1", "F5E39: D1 E3          shl     bw,1", "F5E3B: 26 8B B7 45 CE mov     ix,ds1:[bw-31BBh]", "F5E40: BF 35 CA       mov     iy,0CA35h", "F5E43: 2E 8B 0C       mov     cw,ps:[ix]", "F5E46: 83 C1 04       add     cw,4h", "F5E49: F3 A4          rep     movbkb  ", "F5E4B: 26 8B B7 47 CE mov     ix,ds1:[bw-31B9h]"],
  "errorlog": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**3. `read_memory`**: OK scene: _sceneId 2: the attract dispatcher's current scene

<details><summary>call and reply</summary>

```json
{
  "ref": "_sceneId",
  "length": 1
}
```

```json
{
  "summary": "read_memory _sceneId: 1 byte at 0x0000fd16: 02",
  "status": "ok",
  "ref": "_sceneId",
  "addr": "0x0000fd16",
  "length": 1,
  "hex": "02",
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0xFD16", "kind": "symbol", "name": "<volatile>"}
  ],
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**4. `read_memory`**: OK no credits: creditos holds 0

<details><summary>call and reply</summary>

```json
{
  "ref": "creditos",
  "length": 2
}
```

```json
{
  "summary": "read_memory creditos: 2 bytes at 0x0000c41c: 0000",
  "status": "ok",
  "ref": "creditos",
  "addr": "0x0000c41c",
  "length": 2,
  "hex": "0000",
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0xC41C", "kind": "symbol", "name": "<volatile>"}
  ],
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**5. `input`**: OK coin: Coin 1, held and released at frame 927

<details><summary>call and reply</summary>

```json
{
  "port": ":SYSTEM",
  "field": "Coin 1",
  "frames": 4,
  "seconds": 300
}
```

```json
{
  "summary": "input :SYSTEM 'Coin 1': held 4 frames, active True, released at frame 927",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 923,
  "frame_after": 928,
  "emulated_before_s": 15.390295,
  "emulated_after_s": 15.466669,
  "cycles": 610993,
  "polls": 5,
  "lines_ahead": 0,
  "thread_errors": 0,
  "console_reruns": 0,
  "route": "ioport",
  "port": ":SYSTEM",
  "field": "Coin 1",
  "value": "0x00000001",
  "frames": 4,
  "name": "<volatile>",
  "player": 0,
  "mask": "0x00000001",
  "defvalue": "0x00000001",
  "port_before": "0x0000ffff",
  "frame_set": 923,
  "released": true,
  "port_held": "0x0000fffe",
  "frame_released": 927,
  "active": true,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 3,
  "pc": "0x000f5bc0",
  "cpu": ":maincpu",
  "frame": 928,
  "regs": {
    "EAX": "0x002a",
    "ECX": "0x0002",
    "EDX": "0x005e",
    "EBX": "0x0089",
    "ESP": "0xbfb2",
    "EBP": "0x76da",
    "ESI": "0x7d41",
    "EDI": "0x6f57",
    "EIP": "0x000f5bc0",
    "EFLAGS": "0xf002",
    "CS": "0xed00",
    "SS": "0x0040",
    "DS": "0x5000",
    "ES": "0x1000",
    "FS": "0x00000000",
    "GS": "0x00000000",
    "ST0": "0x00000000000000000000",
    "ST1": "0x00000000000000000000",
    "ST2": "0x00000000000000000000",
    "ST3": "0x00000000000000000000",
    "ST4": "0x00000000000000000000",
    "ST5": "0x00000000000000000000",
    "ST6": "0x00000000000000000000",
    "ST7": "0x00000000000000000000",
    "FCTRL": "0x00000000",
    "FSTAT": "0x00000000",
    "FTAG": "0x00000000",
    "FISEG": "0x00000000",
    "FIOFF": "0x00000000",
    "FOSEG": "0x00000000",
    "FOOFF": "0x00000000",
    "FOP": "0x00000000"
  },
  "instruction": {"address": "F5BC0", "bytes": "50", "text": "push    aw", "symbol": "new_irq_video", "delta": 0},
  "following": ["F5BC1: 1E                push    ds0", "F5BC2: B8 40 00          mov     aw,40h", "F5BC5: 8E D8             mov     ds0,aw", "F5BC7: 83 3E 14 C0 01    cmp     word ptr [0C014h],1h", "F5BCC: 75 03             bne     0F5BD1h", "F5BCE: 1F                pop     ds0", "F5BCF: 58                pop     aw", "F5BD0: CF                reti    ", "F5BD1: 53                push    bw", "F5BD2: 51                push    cw", "F5BD3: 52                push    dw", "F5BD4: 56                push    ix", "F5BD5: 57                push    iy", "F5BD6: 55                push    bp", "F5BD7: 06                push    ds1", "F5BD8: C7 06 14 C0 01 00 mov     word ptr [0C014h],1h", "F5BDE: E8 27 75          call    0FD108h"],
  "errorlog": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**6. `run_for`**: OK settle: the coin counted, 90 frames

<details><summary>call and reply</summary>

```json
{
  "frames": 90,
  "seconds": 300
}
```

```json
{
  "summary": "run_for 90 frames: ELAPSED, frame 928 to 1018",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 928,
  "frame_after": 1018,
  "emulated_before_s": 15.466669,
  "emulated_after_s": 16.966669,
  "cycles": 12000000,
  "polls": 90,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 4,
  "pc": "0x000f5bc0",
  "cpu": ":maincpu",
  "frame": 1018,
  "regs": {
    "EAX": "0x0001",
    "ECX": "0x00a0",
    "EDX": "0x00b1",
    "EBX": "0x0093",
    "ESP": "0xbfca",
    "EBP": "0x0037",
    "ESI": "0x5110",
    "EDI": "0xe6e6",
    "EIP": "0x000f5bc0",
    "EFLAGS": "0xf046",
    "CS": "0xed00",
    "SS": "0x0040",
    "DS": "0x0040",
    "ES": "0x1000",
    "FS": "0x00000000",
    "GS": "0x00000000",
    "ST0": "0x00000000000000000000",
    "ST1": "0x00000000000000000000",
    "ST2": "0x00000000000000000000",
    "ST3": "0x00000000000000000000",
    "ST4": "0x00000000000000000000",
    "ST5": "0x00000000000000000000",
    "ST6": "0x00000000000000000000",
    "ST7": "0x00000000000000000000",
    "FCTRL": "0x00000000",
    "FSTAT": "0x00000000",
    "FTAG": "0x00000000",
    "FISEG": "0x00000000",
    "FIOFF": "0x00000000",
    "FOSEG": "0x00000000",
    "FOOFF": "0x00000000",
    "FOP": "0x00000000"
  },
  "instruction": {"address": "F5BC0", "bytes": "50", "text": "push    aw", "symbol": "new_irq_video", "delta": 0},
  "following": ["F5BC1: 1E                push    ds0", "F5BC2: B8 40 00          mov     aw,40h", "F5BC5: 8E D8             mov     ds0,aw", "F5BC7: 83 3E 14 C0 01    cmp     word ptr [0C014h],1h", "F5BCC: 75 03             bne     0F5BD1h", "F5BCE: 1F                pop     ds0", "F5BCF: 58                pop     aw", "F5BD0: CF                reti    ", "F5BD1: 53                push    bw", "F5BD2: 51                push    cw", "F5BD3: 52                push    dw", "F5BD4: 56                push    ix", "F5BD5: 57                push    iy", "F5BD6: 55                push    bp", "F5BD7: 06                push    ds1", "F5BD8: C7 06 14 C0 01 00 mov     word ptr [0C014h],1h", "F5BDE: E8 27 75          call    0FD108h"],
  "errorlog": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**7. `input`**: OK press start: 1 Player Start, held and released at frame 1048

<details><summary>call and reply</summary>

```json
{
  "port": ":P1_P2",
  "field": "1 Player Start",
  "frames": 30,
  "seconds": 300
}
```

```json
{
  "summary": "input :P1_P2 '1 Player Start': held 30 frames, active True, released at frame 1048",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 1018,
  "frame_after": 1049,
  "emulated_before_s": 16.966669,
  "emulated_after_s": 17.483336,
  "cycles": 4133336,
  "polls": 31,
  "lines_ahead": 0,
  "thread_errors": 0,
  "console_reruns": 0,
  "route": "ioport",
  "port": ":P1_P2",
  "field": "1 Player Start",
  "value": "0x00000001",
  "frames": 30,
  "name": "<volatile>",
  "player": 0,
  "mask": "0x00000080",
  "defvalue": "0x00000080",
  "port_before": "0x0000ffff",
  "frame_set": 1018,
  "released": true,
  "port_held": "0x0000ff7f",
  "frame_released": 1048,
  "active": true,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 5,
  "pc": "0x000f5bc0",
  "cpu": ":maincpu",
  "frame": 1049,
  "regs": {
    "EAX": "0x0421",
    "ECX": "0x0000",
    "EDX": "0x0002",
    "EBX": "0x0c63",
    "ESP": "0xbfc8",
    "EBP": "0x0031",
    "ESI": "0xc910",
    "EDI": "0xb00f",
    "EIP": "0x000f5bc0",
    "EFLAGS": "0xf046",
    "CS": "0xed00",
    "SS": "0x0040",
    "DS": "0x0040",
    "ES": "0x1000",
    "FS": "0x00000000",
    "GS": "0x00000000",
    "ST0": "0x00000000000000000000",
    "ST1": "0x00000000000000000000",
    "ST2": "0x00000000000000000000",
    "ST3": "0x00000000000000000000",
    "ST4": "0x00000000000000000000",
    "ST5": "0x00000000000000000000",
    "ST6": "0x00000000000000000000",
    "ST7": "0x00000000000000000000",
    "FCTRL": "0x00000000",
    "FSTAT": "0x00000000",
    "FTAG": "0x00000000",
    "FISEG": "0x00000000",
    "FIOFF": "0x00000000",
    "FOSEG": "0x00000000",
    "FOOFF": "0x00000000",
    "FOP": "0x00000000"
  },
  "instruction": {"address": "F5BC0", "bytes": "50", "text": "push    aw", "symbol": "new_irq_video", "delta": 0},
  "following": ["F5BC1: 1E                push    ds0", "F5BC2: B8 40 00          mov     aw,40h", "F5BC5: 8E D8             mov     ds0,aw", "F5BC7: 83 3E 14 C0 01    cmp     word ptr [0C014h],1h", "F5BCC: 75 03             bne     0F5BD1h", "F5BCE: 1F                pop     ds0", "F5BCF: 58                pop     aw", "F5BD0: CF                reti    ", "F5BD1: 53                push    bw", "F5BD2: 51                push    cw", "F5BD3: 52                push    dw", "F5BD4: 56                push    ix", "F5BD5: 57                push    iy", "F5BD6: 55                push    bp", "F5BD7: 06                push    ds1", "F5BD8: C7 06 14 C0 01 00 mov     word ptr [0C014h],1h", "F5BDE: E8 27 75          call    0FD108h"],
  "errorlog": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**8. `run_for`**: OK select: the fighter-select screen, 240 frames

<details><summary>call and reply</summary>

```json
{
  "frames": 240,
  "seconds": 300
}
```

```json
{
  "summary": "run_for 240 frames: ELAPSED, frame 1049 to 1289",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 1049,
  "frame_after": 1289,
  "emulated_before_s": 17.483336,
  "emulated_after_s": 21.483335,
  "cycles": 31999990,
  "polls": 240,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 6,
  "pc": "0x000f5bc0",
  "cpu": ":maincpu",
  "frame": 1289,
  "regs": {
    "EAX": "0xffff",
    "ECX": "0x0004",
    "EDX": "0x3c64",
    "EBX": "0xc9cc",
    "ESP": "0xbfca",
    "EBP": "0x002d",
    "ESI": "0xa837",
    "EDI": "0xa04a",
    "EIP": "0x000f5bc0",
    "EFLAGS": "0xf046",
    "CS": "0xed00",
    "SS": "0x0040",
    "DS": "0x0040",
    "ES": "0x1000",
    "FS": "0x00000000",
    "GS": "0x00000000",
    "ST0": "0x00000000000000000000",
    "ST1": "0x00000000000000000000",
    "ST2": "0x00000000000000000000",
    "ST3": "0x00000000000000000000",
    "ST4": "0x00000000000000000000",
    "ST5": "0x00000000000000000000",
    "ST6": "0x00000000000000000000",
    "ST7": "0x00000000000000000000",
    "FCTRL": "0x00000000",
    "FSTAT": "0x00000000",
    "FTAG": "0x00000000",
    "FISEG": "0x00000000",
    "FIOFF": "0x00000000",
    "FOSEG": "0x00000000",
    "FOOFF": "0x00000000",
    "FOP": "0x00000000"
  },
  "instruction": {"address": "F5BC0", "bytes": "50", "text": "push    aw", "symbol": "new_irq_video", "delta": 0},
  "following": ["F5BC1: 1E                push    ds0", "F5BC2: B8 40 00          mov     aw,40h", "F5BC5: 8E D8             mov     ds0,aw", "F5BC7: 83 3E 14 C0 01    cmp     word ptr [0C014h],1h", "F5BCC: 75 03             bne     0F5BD1h", "F5BCE: 1F                pop     ds0", "F5BCF: 58                pop     aw", "F5BD0: CF                reti    ", "F5BD1: 53                push    bw", "F5BD2: 51                push    cw", "F5BD3: 52                push    dw", "F5BD4: 56                push    ix", "F5BD5: 57                push    iy", "F5BD6: 55                push    bp", "F5BD7: 06                push    ds1", "F5BD8: C7 06 14 C0 01 00 mov     word ptr [0C014h],1h", "F5BDE: E8 27 75          call    0FD108h"],
  "errorlog": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**9. `read_memory`**: OK one credit: creditos 0: START took the coin and the fighter select is up

<details><summary>call and reply</summary>

```json
{
  "ref": "creditos",
  "length": 2
}
```

```json
{
  "summary": "read_memory creditos: 2 bytes at 0x0000c41c: 0000",
  "status": "ok",
  "ref": "creditos",
  "addr": "0x0000c41c",
  "length": 2,
  "hex": "0000",
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0xC41C", "kind": "symbol", "name": "<volatile>"}
  ],
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**10. `input`**: OK choose: P1 Button 1, held and released at frame 1293

<details><summary>call and reply</summary>

```json
{
  "port": ":P1_P2",
  "field": "P1 Button 1",
  "frames": 4,
  "seconds": 300
}
```

```json
{
  "summary": "input :P1_P2 'P1 Button 1': held 4 frames, active True, released at frame 1293",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 1289,
  "frame_after": 1294,
  "emulated_before_s": 21.483335,
  "emulated_after_s": 21.566669,
  "cycles": 666676,
  "polls": 5,
  "lines_ahead": 0,
  "thread_errors": 0,
  "console_reruns": 0,
  "route": "ioport",
  "port": ":P1_P2",
  "field": "P1 Button 1",
  "value": "0x00000001",
  "frames": 4,
  "name": "<volatile>",
  "player": 0,
  "mask": "0x00000010",
  "defvalue": "0x00000010",
  "port_before": "0x0000ffff",
  "frame_set": 1289,
  "released": true,
  "port_held": "0x0000ffef",
  "frame_released": 1293,
  "active": true,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 7,
  "pc": "0x000f5bc0",
  "cpu": ":maincpu",
  "frame": 1294,
  "regs": {
    "EAX": "0x0000",
    "ECX": "0x0304",
    "EDX": "0x000f",
    "EBX": "0x0000",
    "ESP": "0xbfc6",
    "EBP": "0x0023",
    "ESI": "0xb22f",
    "EDI": "0xaa07",
    "EIP": "0x000f5bc0",
    "EFLAGS": "0xf082",
    "CS": "0xed00",
    "SS": "0x0040",
    "DS": "0x0040",
    "ES": "0x1000",
    "FS": "0x00000000",
    "GS": "0x00000000",
    "ST0": "0x00000000000000000000",
    "ST1": "0x00000000000000000000",
    "ST2": "0x00000000000000000000",
    "ST3": "0x00000000000000000000",
    "ST4": "0x00000000000000000000",
    "ST5": "0x00000000000000000000",
    "ST6": "0x00000000000000000000",
    "ST7": "0x00000000000000000000",
    "FCTRL": "0x00000000",
    "FSTAT": "0x00000000",
    "FTAG": "0x00000000",
    "FISEG": "0x00000000",
    "FIOFF": "0x00000000",
    "FOSEG": "0x00000000",
    "FOOFF": "0x00000000",
    "FOP": "0x00000000"
  },
  "instruction": {"address": "F5BC0", "bytes": "50", "text": "push    aw", "symbol": "new_irq_video", "delta": 0},
  "following": ["F5BC1: 1E                push    ds0", "F5BC2: B8 40 00          mov     aw,40h", "F5BC5: 8E D8             mov     ds0,aw", "F5BC7: 83 3E 14 C0 01    cmp     word ptr [0C014h],1h", "F5BCC: 75 03             bne     0F5BD1h", "F5BCE: 1F                pop     ds0", "F5BCF: 58                pop     aw", "F5BD0: CF                reti    ", "F5BD1: 53                push    bw", "F5BD2: 51                push    cw", "F5BD3: 52                push    dw", "F5BD4: 56                push    ix", "F5BD5: 57                push    iy", "F5BD6: 55                push    bp", "F5BD7: 06                push    ds1", "F5BD8: C7 06 14 C0 01 00 mov     word ptr [0C014h],1h", "F5BDE: E8 27 75          call    0FD108h"],
  "errorlog": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**11. `run_to`**: OK match on: stopped at init_players

<details><summary>call and reply</summary>

```json
{
  "ref": "init_players",
  "control": "new_irq_video",
  "seconds": 300
}
```

```json
{
  "summary": "run_to init_players: TARGET, control counted 469",
  "status": "ok",
  "verdict": "TARGET",
  "control_hits": 469,
  "controls": [
    {"ref": "new_irq_video", "cpu": ":maincpu", "hits_in_run": 469}
  ],
  "cause": "target init_players",
  "stop_seq": 8,
  "pc": "0x000f8e96",
  "cpu": ":maincpu",
  "frame": 1763,
  "regs": {
    "EAX": "0x0000",
    "ECX": "0x0000",
    "EDX": "0x01e0",
    "EBX": "0xe93b",
    "ESP": "0xbfce",
    "EBP": "0x0026",
    "ESI": "0x64ce",
    "EDI": "0xaa0d",
    "EIP": "0x000f8e96",
    "EFLAGS": "0xf046",
    "CS": "0xed00",
    "SS": "0x0040",
    "DS": "0x0040",
    "ES": "0x1000",
    "FS": "0x00000000",
    "GS": "0x00000000",
    "ST0": "0x00000000000000000000",
    "ST1": "0x00000000000000000000",
    "ST2": "0x00000000000000000000",
    "ST3": "0x00000000000000000000",
    "ST4": "0x00000000000000000000",
    "ST5": "0x00000000000000000000",
    "ST6": "0x00000000000000000000",
    "ST7": "0x00000000000000000000",
    "FCTRL": "0x00000000",
    "FSTAT": "0x00000000",
    "FTAG": "0x00000000",
    "FISEG": "0x00000000",
    "FIOFF": "0x00000000",
    "FOSEG": "0x00000000",
    "FOOFF": "0x00000000",
    "FOP": "0x00000000"
  },
  "instruction": {"address": "F8E96", "bytes": "1E", "text": "push    ds0", "symbol": "init_players", "delta": 0},
  "following": ["F8E97: 06          push    ds1", "F8E98: 8B 1E 34 E8 mov     bw,[0E834h]", "F8E9C: 03 DB       add     bw,bw", "F8E9E: 81 C3 E6 C6 add     bw,0C6E6h", "F8EA2: 2E 8B 37    mov     ix,ps:[bw]", "F8EA5: BF 85 E8    mov     iy,0E885h", "F8EA8: 2E 8B 44 54 mov     aw,ps:[ix+54h]", "F8EAC: 89 45 10    mov     [iy+10h],aw", "F8EAF: 2E 8B 44 56 mov     aw,ps:[ix+56h]", "F8EB3: 89 45 1C    mov     [iy+1Ch],aw"],
  "errorlog": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**12. `run_for`**: OK court: the court and both bats, 270 frames

<details><summary>call and reply</summary>

```json
{
  "frames": 270,
  "seconds": 300
}
```

```json
{
  "summary": "run_for 270 frames: ELAPSED, frame 1763 to 2033",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 1763,
  "frame_after": 2033,
  "emulated_before_s": 29.395651,
  "emulated_after_s": 33.883336,
  "cycles": 35901480,
  "polls": 270,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 9,
  "pc": "0x000f5bc0",
  "cpu": ":maincpu",
  "frame": 2033,
  "regs": {
    "EAX": "0x20ff",
    "ECX": "0x0005",
    "EDX": "0x0018",
    "EBX": "0x01d1",
    "ESP": "0xbfc2",
    "EBP": "0x0033",
    "ESI": "0xe8c7",
    "EDI": "0x2c84",
    "EIP": "0x000f5bc0",
    "EFLAGS": "0xf046",
    "CS": "0xed00",
    "SS": "0x0040",
    "DS": "0x0040",
    "ES": "0x1000",
    "FS": "0x00000000",
    "GS": "0x00000000",
    "ST0": "0x00000000000000000000",
    "ST1": "0x00000000000000000000",
    "ST2": "0x00000000000000000000",
    "ST3": "0x00000000000000000000",
    "ST4": "0x00000000000000000000",
    "ST5": "0x00000000000000000000",
    "ST6": "0x00000000000000000000",
    "ST7": "0x00000000000000000000",
    "FCTRL": "0x00000000",
    "FSTAT": "0x00000000",
    "FTAG": "0x00000000",
    "FISEG": "0x00000000",
    "FIOFF": "0x00000000",
    "FOSEG": "0x00000000",
    "FOOFF": "0x00000000",
    "FOP": "0x00000000"
  },
  "instruction": {"address": "F5BC0", "bytes": "50", "text": "push    aw", "symbol": "new_irq_video", "delta": 0},
  "following": ["F5BC1: 1E                push    ds0", "F5BC2: B8 40 00          mov     aw,40h", "F5BC5: 8E D8             mov     ds0,aw", "F5BC7: 83 3E 14 C0 01    cmp     word ptr [0C014h],1h", "F5BCC: 75 03             bne     0F5BD1h", "F5BCE: 1F                pop     ds0", "F5BCF: 58                pop     aw", "F5BD0: CF                reti    ", "F5BD1: 53                push    bw", "F5BD2: 51                push    cw", "F5BD3: 52                push    dw", "F5BD4: 56                push    ix", "F5BD5: 57                push    iy", "F5BD6: 55                push    bp", "F5BD7: 06                push    ds1", "F5BD8: C7 06 14 C0 01 00 mov     word ptr [0C014h],1h", "F5BDE: E8 27 75          call    0FD108h"],
  "errorlog": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**13. `log`**: OK music: the match's music, the game's own log: [:] [SFSND] play phr=5B ch=0 vol=0A

<details><summary>call and reply</summary>

```json
{
  "pattern": "\\[SFSND\\] play phr=5B ch=0 vol=0A",
  "channel": "emulator",
  "limit": 3
}
```

```json
{
  "summary": "log emulator /\\[SFSND\\] play phr=5B ch=0 vol=0A/: 1 of 1 line",
  "status": "ok",
  "pattern": "\\[SFSND\\] play phr=5B ch=0 vol=0A",
  "channel": "emulator",
  "lines_total": 1,
  "truncated": false,
  "lines": ["[:] [SFSND] play phr=5B ch=0 vol=0A"],
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**14. `read_memory`**: OK before: player 1's bat is sprite 0x26, the alien's, at (0x4000, 0x8a00)

<details><summary>call and reply</summary>

```json
{
  "ref": "ply1vars",
  "length": 12
}
```

```json
{
  "summary": "read_memory ply1vars: 12 bytes at 0x0000ec85: 0040008a0000000000012600",
  "status": "ok",
  "ref": "ply1vars",
  "addr": "0x0000ec85",
  "length": 12,
  "hex": "0040008a0000000000012600",
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0xEC85", "kind": "symbol", "name": "<volatile>"}
  ],
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**15. `read_memory`**: OK palette before: player 1's bat palette before the change, 32 colours, pen 16 0x7fff

<details><summary>call and reply</summary>

```json
{
  "ref": "0xac2f",
  "length": 64
}
```

```json
{
  "summary": "read_memory 0xac2f (v30_pal+0x20): 64 bytes at 0x0000ac2f (v30_pal+0x20): ff7fbb777873346bf162af5a6c562a4e0746c63d843942312129e024c01c8014e003e003e003e003e003e003e003e003e003e003e003e003e003e003e0030000",
  "status": "ok",
  "ref": "0xac2f",
  "addr": "0x0000ac2f",
  "length": 64,
  "hex": "ff7fbb777873346bf162af5a6c562a4e0746c63d843942312129e024c01c8014e003e003e003e003e003e003e003e003e003e003e003e003e003e003e0030000",
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0xac2f", "kind": "symbol", "name": "<volatile>", "delta": 32},
    {"field": "addr", "number": "0x0000ac2f", "kind": "symbol", "name": "<volatile>", "delta": 32}
  ],
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**16. `screen_view`**: OK bat box: the bat's box [130, 138, 192, 163], 1376 pixels of its pens

<details><summary>call and reply</summary>

```json
{
  "mode": "isolate",
  "pens": [16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47],
  "attach": false
}
```

```json
{
  "summary": "screen_view isolate :screen frame 2033 from indices, 1376 pixels of pens [16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47]; 1280x800 PNG x4, not inlined",
  "status": "ok",
  "mode": "isolate",
  "screen": ":screen",
  "width": 320,
  "height": 200,
  "frame_screen": 2033,
  "palette": ":palette",
  "entries": 1024,
  "screen_indexed": true,
  "crop": [0, 0, 320, 200],
  "pixels": 1376,
  "bbox": [130, 138, 192, 163],
  "pens": [16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47],
  "isolate_color": "#ff00ff",
  "image": {
    "path": "/var/folders/9p/smf5trpd0js052m0tvsgwzd00000gn/T/mame-mcp-i4ddtr00/gfx/screen-1.png",
    "bytes": "<volatile>",
    "sha256": "<volatile>",
    "width": 1280,
    "height": 800,
    "scale": 4,
    "indexed": false,
    "inline": false,
    "not_inlined": "attach=false"
  },
  "evaluated_by": "one step",
  "lines_ahead": 0,
  "thread_errors": 0,
  "console_reruns": 0,
  "call": "MAME_MCP_LUA_END#4",
  "pc_before": "0x000f5bc0",
  "cause": "screen_view: one step",
  "stop_seq": 10,
  "pc": "0x000f5bc1",
  "cpu": ":maincpu",
  "frame": 2033,
  "regs": {
    "EAX": "0x20ff",
    "ECX": "0x0005",
    "EDX": "0x0018",
    "EBX": "0x01d1",
    "ESP": "0xbfc0",
    "EBP": "0x0033",
    "ESI": "0xe8c7",
    "EDI": "0x2c84",
    "EIP": "0x000f5bc1",
    "EFLAGS": "0xf046",
    "CS": "0xed00",
    "SS": "0x0040",
    "DS": "0x0040",
    "ES": "0x1000",
    "FS": "0x00000000",
    "GS": "0x00000000",
    "ST0": "0x00000000000000000000",
    "ST1": "0x00000000000000000000",
    "ST2": "0x00000000000000000000",
    "ST3": "0x00000000000000000000",
    "ST4": "0x00000000000000000000",
    "ST5": "0x00000000000000000000",
    "ST6": "0x00000000000000000000",
    "ST7": "0x00000000000000000000",
    "FCTRL": "0x00000000",
    "FSTAT": "0x00000000",
    "FTAG": "0x00000000",
    "FISEG": "0x00000000",
    "FIOFF": "0x00000000",
    "FOSEG": "0x00000000",
    "FOOFF": "0x00000000",
    "FOP": "0x00000000"
  },
  "instruction": {"address": "F5BC1", "bytes": "1E", "text": "push    ds0", "symbol": "new_irq_video", "delta": 1},
  "following": ["F5BC2: B8 40 00          mov     aw,40h", "F5BC5: 8E D8             mov     ds0,aw", "F5BC7: 83 3E 14 C0 01    cmp     word ptr [0C014h],1h", "F5BCC: 75 03             bne     0F5BD1h", "F5BCE: 1F                pop     ds0", "F5BCF: 58                pop     aw", "F5BD0: CF                reti    ", "F5BD1: 53                push    bw", "F5BD2: 51                push    cw", "F5BD3: 52                push    dw", "F5BD4: 56                push    ix", "F5BD5: 57                push    iy", "F5BD6: 55                push    bp", "F5BD7: 06                push    ds1", "F5BD8: C7 06 14 C0 01 00 mov     word ptr [0C014h],1h", "F5BDE: E8 27 75          call    0FD108h"],
  "errorlog": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**17. `screen_view`**: OK bat pixel: (161, 150) pen 20 is #8cbdc6, as palette before says

<details><summary>call and reply</summary>

```json
{
  "mode": "pixel",
  "point": [161, 150],
  "attach": false
}
```

```json
{
  "summary": "screen_view pixel :screen frame 2033: (161, 150) is pen 0x14 #8cbdc6; no logged write to it: no manifest is loaded: `gfx_load` a gfx.yaml whose `palette_ports` names this palette, then `palette_log(palette_port=..., arm=True)` arms the log that answers who set a pen; 388x388 PNG x8, not inlined",
  "status": "ok",
  "mode": "pixel",
  "screen": ":screen",
  "width": 320,
  "height": 200,
  "frame_screen": 2033,
  "palette": ":palette",
  "entries": 1024,
  "screen_indexed": true,
  "x": 161,
  "y": 150,
  "pen": 20,
  "color": "#8cbdc6",
  "set_by": {
    "available": false,
    "why": "no manifest is loaded: `gfx_load` a gfx.yaml whose `palette_ports` names this palette, then `palette_log(palette_port=..., arm=True)` arms the log that answers who set a pen"
  },
  "crop": [137, 126, 48, 48],
  "point_in_crop": [24, 24],
  "image": {
    "path": "/var/folders/9p/smf5trpd0js052m0tvsgwzd00000gn/T/mame-mcp-i4ddtr00/gfx/pixel-1.png",
    "bytes": "<volatile>",
    "sha256": "<volatile>",
    "width": 388,
    "height": 388,
    "scale": 8,
    "indexed": false,
    "inline": false,
    "border": 2,
    "not_inlined": "attach=false"
  },
  "evaluated_by": "one step",
  "lines_ahead": 0,
  "thread_errors": 0,
  "console_reruns": 0,
  "call": "MAME_MCP_LUA_END#5",
  "pc_before": "0x000f5bc1",
  "cause": "screen_view: one step",
  "stop_seq": 11,
  "pc": "0x000f5bc2",
  "cpu": ":maincpu",
  "frame": 2033,
  "regs": {
    "EAX": "0x20ff",
    "ECX": "0x0005",
    "EDX": "0x0018",
    "EBX": "0x01d1",
    "ESP": "0xbfbe",
    "EBP": "0x0033",
    "ESI": "0xe8c7",
    "EDI": "0x2c84",
    "EIP": "0x000f5bc2",
    "EFLAGS": "0xf046",
    "CS": "0xed00",
    "SS": "0x0040",
    "DS": "0x0040",
    "ES": "0x1000",
    "FS": "0x00000000",
    "GS": "0x00000000",
    "ST0": "0x00000000000000000000",
    "ST1": "0x00000000000000000000",
    "ST2": "0x00000000000000000000",
    "ST3": "0x00000000000000000000",
    "ST4": "0x00000000000000000000",
    "ST5": "0x00000000000000000000",
    "ST6": "0x00000000000000000000",
    "ST7": "0x00000000000000000000",
    "FCTRL": "0x00000000",
    "FSTAT": "0x00000000",
    "FTAG": "0x00000000",
    "FISEG": "0x00000000",
    "FIOFF": "0x00000000",
    "FOSEG": "0x00000000",
    "FOOFF": "0x00000000",
    "FOP": "0x00000000"
  },
  "instruction": {
    "address": "F5BC2",
    "bytes": "B84000",
    "text": "mov     aw,40h",
    "symbol": "new_irq_video",
    "delta": 2
  },
  "following": ["F5BC5: 8E D8             mov     ds0,aw", "F5BC7: 83 3E 14 C0 01    cmp     word ptr [0C014h],1h", "F5BCC: 75 03             bne     0F5BD1h", "F5BCE: 1F                pop     ds0", "F5BCF: 58                pop     aw", "F5BD0: CF                reti    ", "F5BD1: 53                push    bw", "F5BD2: 51                push    cw", "F5BD3: 52                push    dw", "F5BD4: 56                push    ix", "F5BD5: 57                push    iy", "F5BD6: 55                push    bp", "F5BD7: 06                push    ds1", "F5BD8: C7 06 14 C0 01 00 mov     word ptr [0C014h],1h", "F5BDE: E8 27 75          call    0FD108h", "F5BE1: E8 D2 01          call    0F5DB6h"],
  "errorlog": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**18. `read_memory`**: OK palette index: the striker's bat palette is palette 19 of the game's master table, its 32 colours at entry 16

<details><summary>call and reply</summary>

```json
{
  "ref": "bates_paleta",
  "length": 16
}
```

```json
{
  "summary": "read_memory bates_paleta: 16 bytes at 0x000faf6c: 030013000e00110004000f0010001200",
  "status": "ok",
  "ref": "bates_paleta",
  "addr": "0x000faf6c",
  "length": 16,
  "hex": "030013000e00110004000f0010001200",
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0xFAF6C", "kind": "symbol", "name": "<volatile>"}
  ],
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**19. `read_memory`**: OK palette source: the striker's 32 bat colours, from palette+0x08f0: pen 16 0x001f, pen 20 0x2529

<details><summary>call and reply</summary>

```json
{
  "ref": "0x0f08f0",
  "length": 64
}
```

```json
{
  "summary": "read_memory 0x0f08f0 (palette+0x2620): 64 bytes at 0x000f08f0 (palette+0x2620): 1f0015004208a51429258c311042734ef75e5a6bfa7fd87bb7777573536b1267f062cf5e8d5a6c562b52094ae845a741863d653944350431e328c224a2200000",
  "status": "ok",
  "ref": "0x0f08f0",
  "addr": "0x000f08f0",
  "length": 64,
  "hex": "1f0015004208a51429258c311042734ef75e5a6bfa7fd87bb7777573536b1267f062cf5e8d5a6c562b52094ae845a741863d653944350431e328c224a2200000",
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0x0f08f0", "kind": "symbol", "name": "<volatile>", "delta": 9760},
    {"field": "addr", "number": "0x000f08f0", "kind": "symbol", "name": "<volatile>", "delta": 9760}
  ],
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**20. `state_write`**: OK match save: the match saved at frame 2033

<details><summary>call and reply</summary>

```json
{
  "method": "save",
  "name": "match"
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "name": "<volatile>",
  "path": "./tmp/demos/speedf/speedf-states/sta/speedf/match.sta",
  "bytes": "<volatile>",
  "frame": 2033,
  "pc": "0x000f5bc2",
  "errorlog": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**21. `run_for`**: OK roll on: the match played on past the saved frame, 30 frames

<details><summary>call and reply</summary>

```json
{
  "frames": 30,
  "seconds": 300
}
```

```json
{
  "summary": "run_for 30 frames: ELAPSED, frame 2033 to 2063",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 2033,
  "frame_after": 2063,
  "emulated_before_s": 33.883338,
  "emulated_after_s": 34.383335,
  "cycles": 3999979,
  "polls": 30,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 12,
  "pc": "0x000f5bc0",
  "cpu": ":maincpu",
  "frame": 2063,
  "regs": {
    "EAX": "0x20ff",
    "ECX": "0x0005",
    "EDX": "0x001e",
    "EBX": "0x01c7",
    "ESP": "0xbfc2",
    "EBP": "0x0033",
    "ESI": "0xe8c7",
    "EDI": "0x3b86",
    "EIP": "0x000f5bc0",
    "EFLAGS": "0xf046",
    "CS": "0xed00",
    "SS": "0x0040",
    "DS": "0x0040",
    "ES": "0x1000",
    "FS": "0x00000000",
    "GS": "0x00000000",
    "ST0": "0x00000000000000000000",
    "ST1": "0x00000000000000000000",
    "ST2": "0x00000000000000000000",
    "ST3": "0x00000000000000000000",
    "ST4": "0x00000000000000000000",
    "ST5": "0x00000000000000000000",
    "ST6": "0x00000000000000000000",
    "ST7": "0x00000000000000000000",
    "FCTRL": "0x00000000",
    "FSTAT": "0x00000000",
    "FTAG": "0x00000000",
    "FISEG": "0x00000000",
    "FIOFF": "0x00000000",
    "FOSEG": "0x00000000",
    "FOOFF": "0x00000000",
    "FOP": "0x00000000"
  },
  "instruction": {"address": "F5BC0", "bytes": "50", "text": "push    aw", "symbol": "new_irq_video", "delta": 0},
  "following": ["F5BC1: 1E                push    ds0", "F5BC2: B8 40 00          mov     aw,40h", "F5BC5: 8E D8             mov     ds0,aw", "F5BC7: 83 3E 14 C0 01    cmp     word ptr [0C014h],1h", "F5BCC: 75 03             bne     0F5BD1h", "F5BCE: 1F                pop     ds0", "F5BCF: 58                pop     aw", "F5BD0: CF                reti    ", "F5BD1: 53                push    bw", "F5BD2: 51                push    cw", "F5BD3: 52                push    dw", "F5BD4: 56                push    ix", "F5BD5: 57                push    iy", "F5BD6: 55                push    bp", "F5BD7: 06                push    ds1", "F5BD8: C7 06 14 C0 01 00 mov     word ptr [0C014h],1h", "F5BDE: E8 27 75          call    0FD108h"],
  "errorlog": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**22. `write`**: OK bat: player 1's bat sprite is 0x4f now, from 0x26: the striker's bat

<details><summary>call and reply</summary>

```json
{
  "ref": "0xec8f",
  "data_hex": "4f00"
}
```

```json
{
  "summary": "write 0xec8f (ply1vars+0xA): 2 bytes, verified True",
  "status": "ok",
  "ref": "0xec8f",
  "addr": "0x0000ec8f",
  "bytes_written": 2,
  "readback": "4f00",
  "verified": true,
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0xec8f", "kind": "symbol", "name": "<volatile>", "delta": 10},
    {"field": "addr", "number": "0x0000ec8f", "kind": "symbol", "name": "<volatile>", "delta": 10}
  ],
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "note": "this session has been MODIFIED: what is measured here does not describe a normal run of the game",
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**23. `write`**: OK palette: player 1's bat palette is the striker's 32 colours, written at 0x0000ac2f

<details><summary>call and reply</summary>

```json
{
  "ref": "0xac2f",
  "data_hex": "1f0015004208a51429258c311042734ef75e5a6bfa7fd87bb7777573536b1267f062cf5e8d5a6c562b52094ae845a741863d653944350431e328c224a2200000"
}
```

```json
{
  "summary": "write 0xac2f (v30_pal+0x20): 64 bytes, verified True",
  "status": "ok",
  "ref": "0xac2f",
  "addr": "0x0000ac2f",
  "bytes_written": 64,
  "readback": "1f0015004208a51429258c311042734ef75e5a6bfa7fd87bb7777573536b1267f062cf5e8d5a6c562b52094ae845a741863d653944350431e328c224a2200000",
  "verified": true,
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0xac2f", "kind": "symbol", "name": "<volatile>", "delta": 32},
    {"field": "addr", "number": "0x0000ac2f", "kind": "symbol", "name": "<volatile>", "delta": 32}
  ],
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "note": "this session has been MODIFIED: what is measured here does not describe a normal run of the game",
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**24. `perform`**: OK upload: slot 0 armed for the interrupt, and the match ran on with the palette in place

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {"op": "write", "ref": "0xec8f", "data_hex": "4f00"},
    {
      "op": "write",
      "ref": "0xac2f",
      "data_hex": "1f0015004208a51429258c311042734ef75e5a6bfa7fd87bb7777573536b1267f062cf5e8d5a6c562b52094ae845a741863d653944350431e328c224a2200000"
    },
    {"op": "write", "ref": "0xb40f", "data_hex": "0000"},
    {"op": "write", "ref": "0xa40e", "data_hex": "01"},
    {"op": "run_for", "frames": 4, "seconds": 300}
  ],
  "settle_seconds": 5,
  "summaries": true
}
```

```json
{
  "summary": "perform: 5 steps completed",
  "status": "ok",
  "ran": [
    {
      "step": 0,
      "op": "write",
      "cpu": ":maincpu",
      "frame_before": 2063,
      "frame_after": 2063,
      "reply": {"summary": "write 0xec8f (ply1vars+0xA): 2 bytes, verified True", "status": "ok"}
    },
    {
      "step": 1,
      "op": "write",
      "cpu": ":maincpu",
      "frame_before": 2063,
      "frame_after": 2063,
      "reply": {"summary": "write 0xac2f (v30_pal+0x20): 64 bytes, verified True", "status": "ok"}
    },
    {
      "step": 2,
      "op": "write",
      "cpu": ":maincpu",
      "frame_before": 2063,
      "frame_after": 2063,
      "reply": {"summary": "write 0xb40f (numero_plano): 2 bytes, verified True", "status": "ok"}
    },
    {
      "step": 3,
      "op": "write",
      "cpu": ":maincpu",
      "frame_before": 2063,
      "frame_after": 2063,
      "reply": {"summary": "write 0xa40e (pal_flag): 1 byte, verified True", "status": "ok"}
    },
    {
      "step": 4,
      "op": "run_for",
      "cpu": ":maincpu",
      "reply": {
        "summary": "run_for 4 frames: ELAPSED, frame 2063 to 2067",
        "status": "ok",
        "verdict": "ELAPSED",
        "frame_before": 2063,
        "frame_after": 2067,
        "emulated_before_s": 34.383335,
        "emulated_after_s": 34.450002,
        "cycles": 533336,
        "polls": 4,
        "cause": "the `gvblank` stop of the last frame asked",
        "stop_seq": 13,
        "pc": "0x000f5bc0",
        "cpu": ":maincpu",
        "frame": 2067,
        "regs": {
          "EAX": "0x20ff",
          "ECX": "0x0005",
          "EDX": "0x001e",
          "EBX": "0x01c7",
          "ESP": "0xbfc2",
          "EBP": "0x0033",
          "ESI": "0xe8c7",
          "EDI": "0x3b86",
          "EIP": "0x000f5bc0",
          "EFLAGS": "0xf093",
          "CS": "0xed00",
          "SS": "0x0040",
          "DS": "0x0040",
          "ES": "0x1000",
          "FS": "0x00000000",
          "GS": "0x00000000",
          "ST0": "0x00000000000000000000",
          "ST1": "0x00000000000000000000",
          "ST2": "0x00000000000000000000",
          "ST3": "0x00000000000000000000",
          "ST4": "0x00000000000000000000",
          "ST5": "0x00000000000000000000",
          "ST6": "0x00000000000000000000",
          "ST7": "0x00000000000000000000",
          "FCTRL": "0x00000000",
          "FSTAT": "0x00000000",
          "FTAG": "0x00000000",
          "FISEG": "0x00000000",
          "FIOFF": "0x00000000",
          "FOSEG": "0x00000000",
          "FOOFF": "0x00000000",
          "FOP": "0x00000000"
        },
        "instruction": {"address": "F5BC0", "bytes": "50", "text": "push    aw", "symbol": "new_irq_video", "delta": 0},
        "following": ["F5BC1: 1E                push    ds0", "F5BC2: B8 40 00          mov     aw,40h", "F5BC5: 8E D8             mov     ds0,aw", "F5BC7: 83 3E 14 C0 01    cmp     word ptr [0C014h],1h", "F5BCC: 75 03             bne     0F5BD1h", "F5BCE: 1F                pop     ds0", "F5BCF: 58                pop     aw", "F5BD0: CF                reti    ", "F5BD1: 53                push    bw", "F5BD2: 51                push    cw", "F5BD3: 52                push    dw", "F5BD4: 56                push    ix", "F5BD5: 57                push    iy", "F5BD6: 55                push    bp", "F5BD7: 06                push    ds1", "F5BD8: C7 06 14 C0 01 00 mov     word ptr [0C014h],1h", "F5BDE: E8 27 75          call    0FD108h"],
        "errorlog": "<volatile>",
        "session": {
          "alive": true,
          "running": false,
          "altered": true,
          "note": "this session has been MODIFIED: what is measured here does not describe a normal run of the game",
          "omitted": ["altering_writes", "console"],
          "how": "<volatile>"
        }
      },
      "frame_before": 2063,
      "frame_after": 2067
    }
  ],
  "steps_total": 5,
  "truncated": false,
  "ran_path": "<volatile>",
  "replies_path": "<volatile>",
  "stops": {
    "stop_seq_first": 13,
    "stop_seq_last": 13,
    "surveyed": 1,
    "by_cause": {"the `gvblank` stop of the last frame asked": 1},
    "unaccounted": 0
  },
  "steps_completed": 5,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "note": "this session has been MODIFIED: what is measured here does not describe a normal run of the game",
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**25. `state_write`**: OK match load: the match loaded back at frame 2033

<details><summary>call and reply</summary>

```json
{
  "method": "load",
  "name": "match"
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "name": "<volatile>",
  "path": "./tmp/demos/speedf/speedf-states/sta/speedf/match.sta",
  "rom_check": "OK",
  "verified": true,
  "saved": {"frame": 2033, "pc": "0x000f5bc2"},
  "output": "State load attempted.  Please refer to window message popup for results.",
  "mark": "<volatile>",
  "cause": "stateload match",
  "stop_seq": 14,
  "pc": "0x000f5bc2",
  "cpu": ":maincpu",
  "frame": 2033,
  "regs": {
    "EAX": "0x20ff",
    "ECX": "0x0005",
    "EDX": "0x0018",
    "EBX": "0x01d1",
    "ESP": "0xbfbe",
    "EBP": "0x0033",
    "ESI": "0xe8c7",
    "EDI": "0x2c84",
    "EIP": "0x000f5bc2",
    "EFLAGS": "0xf046",
    "CS": "0xed00",
    "SS": "0x0040",
    "DS": "0x0040",
    "ES": "0x1000",
    "FS": "0x00000000",
    "GS": "0x00000000",
    "ST0": "0x00000000000000000000",
    "ST1": "0x00000000000000000000",
    "ST2": "0x00000000000000000000",
    "ST3": "0x00000000000000000000",
    "ST4": "0x00000000000000000000",
    "ST5": "0x00000000000000000000",
    "ST6": "0x00000000000000000000",
    "ST7": "0x00000000000000000000",
    "FCTRL": "0x00000000",
    "FSTAT": "0x00000000",
    "FTAG": "0x00000000",
    "FISEG": "0x00000000",
    "FIOFF": "0x00000000",
    "FOSEG": "0x00000000",
    "FOOFF": "0x00000000",
    "FOP": "0x00000000"
  },
  "instruction": {
    "address": "F5BC2",
    "bytes": "<volatile>",
    "text": "mov     aw,40h",
    "symbol": "new_irq_video",
    "delta": 2
  },
  "following": ["F5BC5: 8E D8             mov     ds0,aw", "F5BC7: 83 3E 14 C0 01    cmp     word ptr [0C014h],1h", "F5BCC: 75 03             bne     0F5BD1h", "F5BCE: 1F                pop     ds0", "F5BCF: 58                pop     aw", "F5BD0: CF                reti    ", "F5BD1: 53                push    bw", "F5BD2: 51                push    cw", "F5BD3: 52                push    dw", "F5BD4: 56                push    ix", "F5BD5: 57                push    iy", "F5BD6: 55                push    bp", "F5BD7: 06                push    ds1", "F5BD8: C7 06 14 C0 01 00 mov     word ptr [0C014h],1h", "F5BDE: E8 27 75          call    0FD108h", "F5BE1: E8 D2 01          call    0F5DB6h"],
  "errorlog": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "note": "this session has been MODIFIED: what is measured here does not describe a normal run of the game",
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**26. `read_memory`**: OK restored: player 1's bat is sprite 0x26, the alien's again, at (0x4000, 0x8a00)

<details><summary>call and reply</summary>

```json
{
  "ref": "ply1vars",
  "length": 12
}
```

```json
{
  "summary": "read_memory ply1vars: 12 bytes at 0x0000ec85: 0040008a0000000000012600",
  "status": "ok",
  "ref": "ply1vars",
  "addr": "0x0000ec85",
  "length": 12,
  "hex": "0040008a0000000000012600",
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0xEC85", "kind": "symbol", "name": "<volatile>"}
  ],
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "note": "this session has been MODIFIED: what is measured here does not describe a normal run of the game",
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**27. `perform`**: OK bat arm: the change armed: sprite 0x4f and the striker's palette at frame 180 of the film

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {
      "op": "lua",
      "script": "local ports=manager.machine.ioport.ports for _,x in ipairs({{\":P1_P2\",\"P1 Left\"},{\":P1_P2\",\"P1 Right\"}}) do local p=ports[x[1]] if p==nil or p.fields[x[2]]==nil then error('no field '..x[1]..' '..x[2]) end end local sp=manager.machine.devices[\":maincpu\"].spaces[\"program\"] local held={{20,\":P1_P2\",\"P1 Right\",1},{40,\":P1_P2\",\"P1 Right\",0},{80,\":P1_P2\",\"P1 Left\",1},{100,\":P1_P2\",\"P1 Left\",0},{140,\":P1_P2\",\"P1 Right\",1},{160,\":P1_P2\",\"P1 Right\",0},{200,\":P1_P2\",\"P1 Left\",1},{220,\":P1_P2\",\"P1 Left\",0},{260,\":P1_P2\",\"P1 Right\",1},{280,\":P1_P2\",\"P1 Right\",0},{320,\":P1_P2\",\"P1 Left\",1},{340,\":P1_P2\",\"P1 Left\",0},{380,\":P1_P2\",\"P1 Right\",1},{400,\":P1_P2\",\"P1 Right\",0}} local pal={31,21,2114,5285,9513,12684,16912,20083,24311,27482,32762,31704,30647,29557,27475,26386,25328,24271,23181,22124,21035,18953,17896,16807,15750,14693,13636,12548,10467,9410,8354,0} local start=nil local i=1 local changed=false _G._mame_mcp_bat = emu.add_machine_frame_notifier(function() local s=nil for _,x in pairs(manager.machine.screens) do s=x break end local fr=s and s:frame_number() or -1 if start==nil then start=fr end local t=fr-start while i<=#held and held[i][1]<=t do local e=held[i] local f=ports[e[2]].fields[e[3]] if f~=nil then if e[4]==1 then f:set_value(1) else f:clear_value() end end i=i+1 end if t>=180 then sp:write_u16(60559, 79) for k=1,32 do sp:write_u16(44079+2*(k-1),pal[k]) sp:write_u16(63343+2*(k-1),pal[k]) end if not changed then changed=true sp:write_u16(46095, 0) sp:write_u8(41998, 1) end end end)",
      "seconds": 5
    }
  ],
  "settle_seconds": 5,
  "summaries": true
}
```

```json
{
  "summary": "perform: 1 step completed",
  "status": "ok",
  "ran": [
    {
      "step": 0,
      "op": "lua",
      "cpu": ":maincpu",
      "reply": {
        "summary": "lua: 0 chars back, pc 0x000f5bc5 after one step",
        "status": "ok",
        "script_chars": 1510,
        "evaluated_by": "one step",
        "lines_ahead": 0,
        "call": "MAME_MCP_LUA_END#6",
        "pc_before": "0x000f5bc2",
        "thread_errors": 0,
        "console_reruns": 0,
        "output": "",
        "clipped": false,
        "note": "no output: the console captures what the script `print`s, and a `return` value never reaches it; print what you want back",
        "cause": "lua: one step",
        "stop_seq": 15,
        "pc": "0x000f5bc5",
        "cpu": ":maincpu",
        "frame": 2033,
        "regs": {
          "EAX": "0x0040",
          "ECX": "0x0005",
          "EDX": "0x0018",
          "EBX": "0x01d1",
          "ESP": "0xbfbe",
          "EBP": "0x0033",
          "ESI": "0xe8c7",
          "EDI": "0x2c84",
          "EIP": "0x000f5bc5",
          "EFLAGS": "0xf046",
          "CS": "0xed00",
          "SS": "0x0040",
          "DS": "0x0040",
          "ES": "0x1000",
          "FS": "0x00000000",
          "GS": "0x00000000",
          "ST0": "0x00000000000000000000",
          "ST1": "0x00000000000000000000",
          "ST2": "0x00000000000000000000",
          "ST3": "0x00000000000000000000",
          "ST4": "0x00000000000000000000",
          "ST5": "0x00000000000000000000",
          "ST6": "0x00000000000000000000",
          "ST7": "0x00000000000000000000",
          "FCTRL": "0x00000000",
          "FSTAT": "0x00000000",
          "FTAG": "0x00000000",
          "FISEG": "0x00000000",
          "FIOFF": "0x00000000",
          "FOSEG": "0x00000000",
          "FOOFF": "0x00000000",
          "FOP": "0x00000000"
        },
        "instruction": {
          "address": "F5BC5",
          "bytes": "8ED8",
          "text": "mov     ds0,aw",
          "symbol": "new_irq_video",
          "delta": 5
        },
        "following": ["F5BC7: 83 3E 14 C0 01    cmp     word ptr [0C014h],1h", "F5BCC: 75 03             bne     0F5BD1h", "F5BCE: 1F                pop     ds0", "F5BCF: 58                pop     aw", "F5BD0: CF                reti    ", "F5BD1: 53                push    bw", "F5BD2: 51                push    cw", "F5BD3: 52                push    dw", "F5BD4: 56                push    ix", "F5BD5: 57                push    iy", "F5BD6: 55                push    bp", "F5BD7: 06                push    ds1", "F5BD8: C7 06 14 C0 01 00 mov     word ptr [0C014h],1h", "F5BDE: E8 27 75          call    0FD108h", "F5BE1: E8 D2 01          call    0F5DB6h", "F5BE4: E8 20 00          call    0F5C07h"],
        "errorlog": "<volatile>",
        "session": {
          "alive": true,
          "running": false,
          "altered": true,
          "note": "this session has been MODIFIED: what is measured here does not describe a normal run of the game",
          "omitted": ["altering_writes", "console"],
          "how": "<volatile>"
        }
      },
      "frame_before": 2033,
      "frame_after": 2033
    }
  ],
  "steps_total": 1,
  "truncated": false,
  "ran_path": "<volatile>",
  "replies_path": "<volatile>",
  "stops": {
    "stop_seq_first": 15,
    "stop_seq_last": 15,
    "surveyed": 1,
    "by_cause": {"lua: one step": 1},
    "unaccounted": 0
  },
  "steps_completed": 1,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "note": "this session has been MODIFIED: what is measured here does not describe a normal run of the game",
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**28. `record`**: OK film: recorded 480 frames in ./tmp/demos/speedf/film.avi

<details><summary>call and reply</summary>

```json
{
  "frames": 480,
  "dest": "./tmp/demos/speedf/film.avi",
  "seconds": 300
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": "<volatile>",
  "frame_after": "<volatile>",
  "emulated_before_s": "<volatile>",
  "emulated_after_s": "<volatile>",
  "cycles": "<volatile>",
  "polls": "<volatile>",
  "lines_ahead": 0,
  "thread_errors": 0,
  "console_reruns": 0,
  "path": "./tmp/demos/speedf/film.avi",
  "frames": 480,
  "began": true,
  "frame_begin": "<volatile>",
  "recording_after": true,
  "ended": true,
  "bytes": "<volatile>",
  "avi_frames": "<volatile>",
  "frame_end": "<volatile>",
  "cause": "<volatile>",
  "stop_seq": "<volatile>",
  "pc": "<volatile>",
  "cpu": ":maincpu",
  "frame": "<volatile>",
  "regs": "<volatile>",
  "instruction": "<volatile>",
  "following": "<volatile>",
  "errorlog": "<volatile>",
  "view": "native",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "note": "<volatile>",
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**29. `read_memory`**: OK after: the bat is the striker's 0x4f and has moved from (0x4000, 0x8a00) to (0x415b, 0x8a00): the match was playing

<details><summary>call and reply</summary>

```json
{
  "ref": "ply1vars",
  "length": 12
}
```

```json
{
  "summary": "read_memory ply1vars: 12 bytes at 0x0000ec85: 5b41008a0000000000014f00",
  "status": "ok",
  "ref": "ply1vars",
  "addr": "0x0000ec85",
  "length": 12,
  "hex": "5b41008a0000000000014f00",
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0xEC85", "kind": "symbol", "name": "<volatile>"}
  ],
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "note": "this session has been MODIFIED: what is measured here does not describe a normal run of the game",
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**30. `read_memory`**: OK bat changed: player 1's bat is drawing sprite 0x4f, the striker's

<details><summary>call and reply</summary>

```json
{
  "ref": "0xec8f",
  "length": 2
}
```

```json
{
  "summary": "read_memory 0xec8f (ply1vars+0xA): 2 bytes at 0x0000ec8f (ply1vars+0xA): 4f00",
  "status": "ok",
  "ref": "0xec8f",
  "addr": "0x0000ec8f",
  "length": 2,
  "hex": "4f00",
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0xec8f", "kind": "symbol", "name": "<volatile>", "delta": 10},
    {"field": "addr", "number": "0x0000ec8f", "kind": "symbol", "name": "<volatile>", "delta": 10}
  ],
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "note": "this session has been MODIFIED: what is measured here does not describe a normal run of the game",
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**31. `read_memory`**: OK palette after: player 1's bat palette is the striker's 32 colours, where the match reads them

<details><summary>call and reply</summary>

```json
{
  "ref": "0xac2f",
  "length": 64
}
```

```json
{
  "summary": "read_memory 0xac2f (v30_pal+0x20): 64 bytes at 0x0000ac2f (v30_pal+0x20): 1f0015004208a51429258c311042734ef75e5a6bfa7fd87bb7777573536b1267f062cf5e8d5a6c562b52094ae845a741863d653944350431e328c224a2200000",
  "status": "ok",
  "ref": "0xac2f",
  "addr": "0x0000ac2f",
  "length": 64,
  "hex": "1f0015004208a51429258c311042734ef75e5a6bfa7fd87bb7777573536b1267f062cf5e8d5a6c562b52094ae845a741863d653944350431e328c224a2200000",
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0xac2f", "kind": "symbol", "name": "<volatile>", "delta": 32},
    {"field": "addr", "number": "0x0000ac2f", "kind": "symbol", "name": "<volatile>", "delta": 32}
  ],
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "note": "this session has been MODIFIED: what is measured here does not describe a normal run of the game",
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**32. `state_write`**: OK match reload: the match loaded back at frame 2033

<details><summary>call and reply</summary>

```json
{
  "method": "load",
  "name": "match"
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "name": "<volatile>",
  "path": "./tmp/demos/speedf/speedf-states/sta/speedf/match.sta",
  "rom_check": "OK",
  "verified": true,
  "saved": {"frame": 2033, "pc": "0x000f5bc2"},
  "output": "State load attempted.  Please refer to window message popup for results.",
  "mark": "<volatile>",
  "cause": "stateload match",
  "stop_seq": 17,
  "pc": "0x000f5bc2",
  "cpu": ":maincpu",
  "frame": 2033,
  "regs": {
    "EAX": "0x20ff",
    "ECX": "0x0005",
    "EDX": "0x0018",
    "EBX": "0x01d1",
    "ESP": "0xbfbe",
    "EBP": "0x0033",
    "ESI": "0xe8c7",
    "EDI": "0x2c84",
    "EIP": "0x000f5bc2",
    "EFLAGS": "0xf046",
    "CS": "0xed00",
    "SS": "0x0040",
    "DS": "0x0040",
    "ES": "0x1000",
    "FS": "0x00000000",
    "GS": "0x00000000",
    "ST0": "0x00000000000000000000",
    "ST1": "0x00000000000000000000",
    "ST2": "0x00000000000000000000",
    "ST3": "0x00000000000000000000",
    "ST4": "0x00000000000000000000",
    "ST5": "0x00000000000000000000",
    "ST6": "0x00000000000000000000",
    "ST7": "0x00000000000000000000",
    "FCTRL": "0x00000000",
    "FSTAT": "0x00000000",
    "FTAG": "0x00000000",
    "FISEG": "0x00000000",
    "FIOFF": "0x00000000",
    "FOSEG": "0x00000000",
    "FOOFF": "0x00000000",
    "FOP": "0x00000000"
  },
  "instruction": {
    "address": "F5BC2",
    "bytes": "<volatile>",
    "text": "mov     aw,40h",
    "symbol": "new_irq_video",
    "delta": 2
  },
  "following": ["F5BC5: 8E D8             mov     ds0,aw", "F5BC7: 83 3E 14 C0 01    cmp     word ptr [0C014h],1h", "F5BCC: 75 03             bne     0F5BD1h", "F5BCE: 1F                pop     ds0", "F5BCF: 58                pop     aw", "F5BD0: CF                reti    ", "F5BD1: 53                push    bw", "F5BD2: 51                push    cw", "F5BD3: 52                push    dw", "F5BD4: 56                push    ix", "F5BD5: 57                push    iy", "F5BD6: 55                push    bp", "F5BD7: 06                push    ds1", "F5BD8: C7 06 14 C0 01 00 mov     word ptr [0C014h],1h", "F5BDE: E8 27 75          call    0FD108h", "F5BE1: E8 D2 01          call    0F5DB6h"],
  "errorlog": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "note": "this session has been MODIFIED: what is measured here does not describe a normal run of the game",
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**33. `perform`**: OK sound arm: the change armed: sprite 0x4f and the striker's palette at frame 180 of the film

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {
      "op": "lua",
      "script": "local ports=manager.machine.ioport.ports for _,x in ipairs({{\":P1_P2\",\"P1 Left\"},{\":P1_P2\",\"P1 Right\"}}) do local p=ports[x[1]] if p==nil or p.fields[x[2]]==nil then error('no field '..x[1]..' '..x[2]) end end local sp=manager.machine.devices[\":maincpu\"].spaces[\"program\"] local held={{20,\":P1_P2\",\"P1 Right\",1},{40,\":P1_P2\",\"P1 Right\",0},{80,\":P1_P2\",\"P1 Left\",1},{100,\":P1_P2\",\"P1 Left\",0},{140,\":P1_P2\",\"P1 Right\",1},{160,\":P1_P2\",\"P1 Right\",0},{200,\":P1_P2\",\"P1 Left\",1},{220,\":P1_P2\",\"P1 Left\",0},{260,\":P1_P2\",\"P1 Right\",1},{280,\":P1_P2\",\"P1 Right\",0},{320,\":P1_P2\",\"P1 Left\",1},{340,\":P1_P2\",\"P1 Left\",0},{380,\":P1_P2\",\"P1 Right\",1},{400,\":P1_P2\",\"P1 Right\",0}} local pal={31,21,2114,5285,9513,12684,16912,20083,24311,27482,32762,31704,30647,29557,27475,26386,25328,24271,23181,22124,21035,18953,17896,16807,15750,14693,13636,12548,10467,9410,8354,0} local start=nil local i=1 local changed=false _G._mame_mcp_bat = emu.add_machine_frame_notifier(function() local s=nil for _,x in pairs(manager.machine.screens) do s=x break end local fr=s and s:frame_number() or -1 if start==nil then start=fr end local t=fr-start while i<=#held and held[i][1]<=t do local e=held[i] local f=ports[e[2]].fields[e[3]] if f~=nil then if e[4]==1 then f:set_value(1) else f:clear_value() end end i=i+1 end if t>=180 then sp:write_u16(60559, 79) for k=1,32 do sp:write_u16(44079+2*(k-1),pal[k]) sp:write_u16(63343+2*(k-1),pal[k]) end if not changed then changed=true sp:write_u16(46095, 0) sp:write_u8(41998, 1) end end end)",
      "seconds": 5
    }
  ],
  "settle_seconds": 5,
  "summaries": true
}
```

```json
{
  "summary": "perform: 1 step completed",
  "status": "ok",
  "ran": [
    {
      "step": 0,
      "op": "lua",
      "cpu": ":maincpu",
      "reply": {
        "summary": "lua: 0 chars back, pc 0x000f5bc5 after one step",
        "status": "ok",
        "script_chars": 1510,
        "evaluated_by": "one step",
        "lines_ahead": 0,
        "call": "MAME_MCP_LUA_END#8",
        "pc_before": "0x000f5bc2",
        "thread_errors": 0,
        "console_reruns": 0,
        "output": "",
        "clipped": false,
        "note": "no output: the console captures what the script `print`s, and a `return` value never reaches it; print what you want back",
        "cause": "lua: one step",
        "stop_seq": 18,
        "pc": "0x000f5bc5",
        "cpu": ":maincpu",
        "frame": 2033,
        "regs": {
          "EAX": "0x0040",
          "ECX": "0x0005",
          "EDX": "0x0018",
          "EBX": "0x01d1",
          "ESP": "0xbfbe",
          "EBP": "0x0033",
          "ESI": "0xe8c7",
          "EDI": "0x2c84",
          "EIP": "0x000f5bc5",
          "EFLAGS": "0xf046",
          "CS": "0xed00",
          "SS": "0x0040",
          "DS": "0x0040",
          "ES": "0x1000",
          "FS": "0x00000000",
          "GS": "0x00000000",
          "ST0": "0x00000000000000000000",
          "ST1": "0x00000000000000000000",
          "ST2": "0x00000000000000000000",
          "ST3": "0x00000000000000000000",
          "ST4": "0x00000000000000000000",
          "ST5": "0x00000000000000000000",
          "ST6": "0x00000000000000000000",
          "ST7": "0x00000000000000000000",
          "FCTRL": "0x00000000",
          "FSTAT": "0x00000000",
          "FTAG": "0x00000000",
          "FISEG": "0x00000000",
          "FIOFF": "0x00000000",
          "FOSEG": "0x00000000",
          "FOOFF": "0x00000000",
          "FOP": "0x00000000"
        },
        "instruction": {
          "address": "F5BC5",
          "bytes": "8ED8",
          "text": "mov     ds0,aw",
          "symbol": "new_irq_video",
          "delta": 5
        },
        "following": ["F5BC7: 83 3E 14 C0 01    cmp     word ptr [0C014h],1h", "F5BCC: 75 03             bne     0F5BD1h", "F5BCE: 1F                pop     ds0", "F5BCF: 58                pop     aw", "F5BD0: CF                reti    ", "F5BD1: 53                push    bw", "F5BD2: 51                push    cw", "F5BD3: 52                push    dw", "F5BD4: 56                push    ix", "F5BD5: 57                push    iy", "F5BD6: 55                push    bp", "F5BD7: 06                push    ds1", "F5BD8: C7 06 14 C0 01 00 mov     word ptr [0C014h],1h", "F5BDE: E8 27 75          call    0FD108h", "F5BE1: E8 D2 01          call    0F5DB6h", "F5BE4: E8 20 00          call    0F5C07h"],
        "errorlog": "<volatile>",
        "session": {
          "alive": true,
          "running": false,
          "altered": true,
          "note": "this session has been MODIFIED: what is measured here does not describe a normal run of the game",
          "omitted": ["altering_writes", "console"],
          "how": "<volatile>"
        }
      },
      "frame_before": 2033,
      "frame_after": 2033
    }
  ],
  "steps_total": 1,
  "truncated": false,
  "ran_path": "<volatile>",
  "replies_path": "<volatile>",
  "stops": {
    "stop_seq_first": 18,
    "stop_seq_last": 18,
    "surveyed": 1,
    "by_cause": {"lua: one step": 1},
    "unaccounted": 0
  },
  "steps_completed": 1,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "note": "this session has been MODIFIED: what is measured here does not describe a normal run of the game",
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**34. `audio_record`**: OK film sound: the match's sound, 384000 samples at 48000 Hz, frames 2033 to 2512, the film's own stretch

<details><summary>call and reply</summary>

```json
{
  "frames": 480,
  "dest": "./tmp/demos/speedf/match-sound.wav",
  "seconds": 300
}
```

```json
{
  "summary": "audio_record: 384000 samples at 48000 Hz x 1 at ./tmp/demos/speedf/match-sound.wav",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 2033,
  "frame_after": 2517,
  "emulated_before_s": 33.883339,
  "emulated_after_s": 41.950002,
  "cycles": 64533300,
  "polls": 484,
  "lines_ahead": 0,
  "thread_errors": 0,
  "console_reruns": 0,
  "path": "<volatile>",
  "frames": 480,
  "began": true,
  "frame_begin": 2033,
  "recording_after": true,
  "ended": true,
  "bytes": 768044,
  "channels": 1,
  "sample_rate_hz": 48000,
  "samples": 384000,
  "emulated_s": 8.0,
  "sample_min": -30351,
  "sample_max": 30319,
  "frame_end": 2512,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 19,
  "pc": "0x000f5bc0",
  "cpu": ":maincpu",
  "frame": 2517,
  "regs": {
    "EAX": "0x0000",
    "ECX": "0x0000",
    "EDX": "0x0000",
    "EBX": "0xcfe5",
    "ESP": "0xbfca",
    "EBP": "0x0024",
    "ESI": "0xe8c7",
    "EDI": "0xe93b",
    "EIP": "0x000f5bc0",
    "EFLAGS": "0xf002",
    "CS": "0xed00",
    "SS": "0x0040",
    "DS": "0x0040",
    "ES": "0x1000",
    "FS": "0x00000000",
    "GS": "0x00000000",
    "ST0": "0x00000000000000000000",
    "ST1": "0x00000000000000000000",
    "ST2": "0x00000000000000000000",
    "ST3": "0x00000000000000000000",
    "ST4": "0x00000000000000000000",
    "ST5": "0x00000000000000000000",
    "ST6": "0x00000000000000000000",
    "ST7": "0x00000000000000000000",
    "FCTRL": "0x00000000",
    "FSTAT": "0x00000000",
    "FTAG": "0x00000000",
    "FISEG": "0x00000000",
    "FIOFF": "0x00000000",
    "FOSEG": "0x00000000",
    "FOOFF": "0x00000000",
    "FOP": "0x00000000"
  },
  "instruction": {"address": "F5BC0", "bytes": "50", "text": "push    aw", "symbol": "new_irq_video", "delta": 0},
  "following": ["F5BC1: 1E                push    ds0", "F5BC2: B8 40 00          mov     aw,40h", "F5BC5: 8E D8             mov     ds0,aw", "F5BC7: 83 3E 14 C0 01    cmp     word ptr [0C014h],1h", "F5BCC: 75 03             bne     0F5BD1h", "F5BCE: 1F                pop     ds0", "F5BCF: 58                pop     aw", "F5BD0: CF                reti    ", "F5BD1: 53                push    bw", "F5BD2: 51                push    cw", "F5BD3: 52                push    dw", "F5BD4: 56                push    ix", "F5BD5: 57                push    iy", "F5BD6: 55                push    bp", "F5BD7: 06                push    ds1", "F5BD8: C7 06 14 C0 01 00 mov     word ptr [0C014h],1h", "F5BDE: E8 27 75          call    0FD108h"],
  "errorlog": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "note": "this session has been MODIFIED: what is measured here does not describe a normal run of the game",
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**35. `resume`**: OK resume: the match runs on, for the picture

<details><summary>call and reply</summary>

```json
{}
```

```json
{
  "summary": "resume: running, no wait asked",
  "status": "ok",
  "session": {
    "alive": true,
    "running": true,
    "altered": true,
    "note": "this session has been MODIFIED: what is measured here does not describe a normal run of the game",
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**36. `snapshot`**: OK screen: the match, 320x200

<details><summary>call and reply</summary>

```json
{
  "dest": "./tmp/demos/speedf/screen.png"
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "path": "<volatile>",
  "bytes": "<volatile>",
  "sha256": "<volatile>",
  "view": "native",
  "session": {
    "alive": true,
    "running": true,
    "altered": true,
    "note": "this session has been MODIFIED: what is measured here does not describe a normal run of the game",
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

**37. `close`**: OK close: closed: MAME quit on its own

<details><summary>call and reply</summary>

```json
{}
```

```json
{
  "summary": "close: quit, exit code 0, last words left out (see `omitted`)",
  "status": "ok",
  "closed": true,
  "omitted": ["stdout_tail", "errorlog_tail"],
  "how": "<volatile>",
  "ended_by": "quit",
  "exit_code": 0,
  "cfg_written": true,
  "cfg": {"available": false, "why": "no cfg was given, so MAME runs on its defaults"},
  "average_speed": {"percent": 122.19, "emulated_s": 0.066665, "wall_s": 0.054559},
  "console_pending_before": 0,
  "console_drained": 0,
  "draft": ["start/speedf"],
  "session": {"alive": false, "running": false, "altered": false}
}
```

</details>
