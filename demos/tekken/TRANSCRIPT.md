Every call of the run with its reply, in order: 37 calls. `<volatile>` stands for a value that changes from run to run, and `<host>` for one this host decides.

**1. `start`**: OK start: tekken on MAME 0.289 (unknown), rom_check OK, pc 0xbfc00000

<details><summary>call and reply</summary>

```json
{
  "shared": true,
  "background": true,
  "display": "<host>",
  "system": "tekken",
  "reference_rom": "/private/tmp/tekken-deliver2.kgjrDl/tekken.ref",
  "reference_addr": "0x1fc00000",
  "reference_base": "0x1fc00000",
  "inipath": "/private/tmp/tekken-deliver2.kgjrDl/tekken-ini",
  "state_dir": "/private/tmp/tekken-deliver2.kgjrDl/tekken-states",
  "boot_seconds": 60,
  "binary": "~/.local/state/mame-builds/scry/mame",
  "rompath": "<host>"
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "system": "tekken",
  "binary": "<volatile>",
  "binary_origin": "<volatile>",
  "version": "0.289 (unknown)",
  "pid": "<volatile>",
  "stub_port": "<volatile>",
  "scratch_dir": "<volatile>",
  "state_dir": "/private/tmp/tekken-deliver2.kgjrDl/tekken-states",
  "cfg": {"available": false, "why": "no cfg was given, so MAME runs on its defaults"},
  "debugger": {
    "attached": "gdbstub",
    "note": "MAME runs with -debug under this stub. A capture taken at one of this session's stops can land a frame away from an autoboot golden taken by a frame notifier at the same count, in a scene that changes every frame: compare a live capture with a live golden"
  },
  "errorlog_path": "<volatile>",
  "stdout_path": "<volatile>",
  "rom_check": "OK",
  "symbols_total": 0,
  "symbols_format": "none",
  "symbols_by_class": {},
  "symbols_by_cpu": {},
  "registers": ["R0", "R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8", "R9", "R10", "R11", "R12", "R13", "R14", "R15", "R16", "R17", "R18", "R19", "R20", "R21", "R22", "R23", "R24", "R25", "R26", "R27", "R28", "R29", "R30", "R31", "LO", "HI", "PC", "STATUS", "BADVADDR", "CAUSE", "F0", "F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9", "F10", "F11", "F12", "F13", "F14", "F15", "F16", "F17", "F18", "F19", "F20", "F21", "F22", "F23", "F24", "F25", "F26", "F27", "F28", "F29", "F30", "F31", "FCSR", "FIR"],
  "pc": "0xbfc00000",
  "frame": 0,
  "frame_symbol": "frame",
  "view": "native",
  "views": ["Screen 0 Standard (4:3)", "Cocktail"],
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
  "machine": {
    "cpus": 2,
    "spaces": 2,
    "address_map": 137,
    "regions": 5,
    "shares": 1,
    "screens": 1,
    "rom_files": 12
  },
  "declarations": {
    "persistent": false,
    "path": {
      "available": false,
      "why": "no `symbols` file was given, so nothing can be re-resolved by name: declarations are by address and die with this session"
    },
    "key": {
      "available": false,
      "why": "no `symbols` file was given, so nothing can be re-resolved by name: declarations are by address and die with this session"
    },
    "held": 0,
    "fingerprint": "f9f06e08a1f240dc",
    "rearm": {"rearmed": [], "stale": [], "unresolved": [], "unarmable": [], "evaluated": []},
    "comments": {"rearmed": [], "stale": [], "unresolved": [], "unarmable": []}
  },
  "recommended_release": "0.289",
  "window": "<volatile>",
  "kept": "1 saved for `promote`; start/tekken: nothing this session read names its repository: promote(dry_run=true, root=<the repository>) lists what an approval would create",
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

**2. `run_for`**: OK boot: the board is up and counting, 1000 frames

<details><summary>call and reply</summary>

```json
{
  "frames": 1000,
  "seconds": 300
}
```

```json
{
  "summary": "run_for 1000 frames: ELAPSED, frame 0 to 1000",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 0,
  "frame_after": 1000,
  "emulated_before_s": 0.016715,
  "emulated_after_s": 16.731828,
  "cycles": 283060413,
  "polls": 1001,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 2,
  "pc": "0x80000080",
  "cpu": ":maincpu",
  "frame": 1000,
  "regs": {
    "R0": "0x00000000",
    "R1": "0x00000001",
    "R2": "0x00000043",
    "R3": "0x0000027a",
    "R4": "0xd60428ef",
    "R5": "0x1f801814",
    "R6": "0x802289bc",
    "R7": "0x000000ef",
    "R8": "0xdf93ef00",
    "R9": "0x00df93ef",
    "R10": "0x00206c10",
    "R11": "0x8002e58c",
    "R12": "0x02e58c00",
    "R13": "0x0002e58c",
    "R14": "0x0000027a",
    "R15": "0x0000027a",
    "R16": "0x00000001",
    "R17": "0x80206b70",
    "R18": "0x80206be0",
    "R19": "0x00000000",
    "R20": "0x00000000",
    "R21": "0x00000000",
    "R22": "0x00000000",
    "R23": "0x00000000",
    "R24": "0x00206c10",
    "R25": "0x00df93ef",
    "R26": "0x80014944",
    "R27": "0xa0000a8c",
    "R28": "0xa0010ff0",
    "R29": "0x803ffe98",
    "R30": "0x803fff00",
    "R31": "0x800102f0",
    "LO": "0x000000be",
    "HI": "0x00000000",
    "PC": "0x80000080",
    "STATUS": "0x40000404",
    "BADVADDR": "0x00000000",
    "CAUSE": "0x00000400",
    "F0": "0x00000000",
    "F1": "0x00000000",
    "F2": "0x00000000",
    "F3": "0x00000000",
    "F4": "0x00000000",
    "F5": "0x00000000",
    "F6": "0x00000000",
    "F7": "0x00000000",
    "F8": "0x00000000",
    "F9": "0x00000000",
    "F10": "0x00000000",
    "F11": "0x00000000",
    "F12": "0x00000000",
    "F13": "0x00000000",
    "F14": "0x00000000",
    "F15": "0x00000000",
    "F16": "0x00000000",
    "F17": "0x00000000",
    "F18": "0x00000000",
    "F19": "0x00000000",
    "F20": "0x00000000",
    "F21": "0x00000000",
    "F22": "0x00000000",
    "F23": "0x00000000",
    "F24": "0x00000000",
    "F25": "0x00000000",
    "F26": "0x00000000",
    "F27": "0x00000000",
    "F28": "0x00000000",
    "F29": "0x00000000",
    "F30": "0x00000000",
    "F31": "0x00000000",
    "FCSR": "0x00000000",
    "FIR": "0x00000000"
  },
  "instruction": {
    "address": "80000080",
    "bytes": "3C1AA000",
    "text": "lui     k0,0xa000 ; 0xa0000800",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["80000084: 275A0800 addiu   k0,k0,0x800", "80000088: 03400008 jr      k0", "8000008C: 00000000 nop", "80000090: 00000000 nop", "80000094: 00000000 nop", "80000098: 00000000 nop", "8000009C: 00000000 nop"],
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

**3. `input`**: OK coin: Coin 1, held and released at frame 1005

<details><summary>call and reply</summary>

```json
{
  "port": ":SWITCH",
  "field": "Coin 1",
  "frames": 5,
  "seconds": 300
}
```

```json
{
  "summary": "input :SWITCH 'Coin 1': held 5 frames, active True, released at frame 1005",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 1000,
  "frame_after": 1006,
  "emulated_before_s": 16.731828,
  "emulated_after_s": 16.832119,
  "cycles": 1698363,
  "polls": 6,
  "lines_ahead": 0,
  "thread_errors": 0,
  "console_reruns": 0,
  "route": "ioport",
  "port": ":SWITCH",
  "field": "Coin 1",
  "value": "0x00000001",
  "frames": 5,
  "name": "Coin 1",
  "player": 0,
  "mask": "0x00000020",
  "defvalue": "0x00000020",
  "port_before": "0x000000ff",
  "frame_set": 1000,
  "released": true,
  "port_held": "0x000000df",
  "frame_released": 1005,
  "active": true,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 3,
  "pc": "0x80000080",
  "cpu": ":maincpu",
  "frame": 1006,
  "regs": {
    "R0": "0x00000000",
    "R1": "0x80260000",
    "R2": "0x00008e8e",
    "R3": "0x00008e00",
    "R4": "0x0000008e",
    "R5": "0x803e3d13",
    "R6": "0x000003e0",
    "R7": "0x00000000",
    "R8": "0x00020080",
    "R9": "0x803ffe70",
    "R10": "0x80261828",
    "R11": "0x80036218",
    "R12": "0x03621800",
    "R13": "0x00036218",
    "R14": "0x0026181c",
    "R15": "0x257a0400",
    "R16": "0x00000020",
    "R17": "0x00000005",
    "R18": "0x1f160d41",
    "R19": "0x803e3514",
    "R20": "0x803e3d14",
    "R21": "0x00000044",
    "R22": "0x803dfe00",
    "R23": "0x00000000",
    "R24": "0x00257a04",
    "R25": "0x020002b4",
    "R26": "0x8001865c",
    "R27": "0xa0000a8c",
    "R28": "0xa0010ff0",
    "R29": "0x803dfdb8",
    "R30": "0x803fff00",
    "R31": "0x80018674",
    "LO": "0x000000be",
    "HI": "0x00000000",
    "PC": "0x80000080",
    "STATUS": "0x40000404",
    "BADVADDR": "0x00000000",
    "CAUSE": "0x00000400",
    "F0": "0x00000000",
    "F1": "0x00000000",
    "F2": "0x00000000",
    "F3": "0x00000000",
    "F4": "0x00000000",
    "F5": "0x00000000",
    "F6": "0x00000000",
    "F7": "0x00000000",
    "F8": "0x00000000",
    "F9": "0x00000000",
    "F10": "0x00000000",
    "F11": "0x00000000",
    "F12": "0x00000000",
    "F13": "0x00000000",
    "F14": "0x00000000",
    "F15": "0x00000000",
    "F16": "0x00000000",
    "F17": "0x00000000",
    "F18": "0x00000000",
    "F19": "0x00000000",
    "F20": "0x00000000",
    "F21": "0x00000000",
    "F22": "0x00000000",
    "F23": "0x00000000",
    "F24": "0x00000000",
    "F25": "0x00000000",
    "F26": "0x00000000",
    "F27": "0x00000000",
    "F28": "0x00000000",
    "F29": "0x00000000",
    "F30": "0x00000000",
    "F31": "0x00000000",
    "FCSR": "0x00000000",
    "FIR": "0x00000000"
  },
  "instruction": {
    "address": "80000080",
    "bytes": "3C1AA000",
    "text": "lui     k0,0xa000 ; 0xa0000800",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["80000084: 275A0800 addiu   k0,k0,0x800", "80000088: 03400008 jr      k0", "8000008C: 00000000 nop", "80000090: 00000000 nop", "80000094: 00000000 nop", "80000098: 00000000 nop", "8000009C: 00000000 nop"],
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

**4. `run_for`**: OK between coins: the release between the coins, 40 frames

<details><summary>call and reply</summary>

```json
{
  "frames": 40,
  "seconds": 300
}
```

```json
{
  "summary": "run_for 40 frames: ELAPSED, frame 1006 to 1046",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 1006,
  "frame_after": 1046,
  "emulated_before_s": 16.832119,
  "emulated_after_s": 17.500723,
  "cycles": 11322416,
  "polls": 40,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 4,
  "pc": "0x80000080",
  "cpu": ":maincpu",
  "frame": 1046,
  "regs": {
    "R0": "0x00000000",
    "R1": "0x00000001",
    "R2": "0x00000043",
    "R3": "0x000002a8",
    "R4": "0xd60428ef",
    "R5": "0x1f801814",
    "R6": "0x802289bc",
    "R7": "0x00000246",
    "R8": "0xdf93ef00",
    "R9": "0x00df93ef",
    "R10": "0x00206c10",
    "R11": "0x8002e58c",
    "R12": "0x02e58c00",
    "R13": "0x0002e58c",
    "R14": "0x000002a8",
    "R15": "0x000002a8",
    "R16": "0x00000001",
    "R17": "0x80206b70",
    "R18": "0x80206be0",
    "R19": "0x00000000",
    "R20": "0x00000000",
    "R21": "0x00000000",
    "R22": "0x00000000",
    "R23": "0x00000000",
    "R24": "0x00206c10",
    "R25": "0x00df93ef",
    "R26": "0x80014944",
    "R27": "0xa0000a8c",
    "R28": "0xa0010ff0",
    "R29": "0x803ffe98",
    "R30": "0x803fff00",
    "R31": "0x800102f0",
    "LO": "0x000000be",
    "HI": "0x00000000",
    "PC": "0x80000080",
    "STATUS": "0x40000404",
    "BADVADDR": "0x00000000",
    "CAUSE": "0x00000400",
    "F0": "0x00000000",
    "F1": "0x00000000",
    "F2": "0x00000000",
    "F3": "0x00000000",
    "F4": "0x00000000",
    "F5": "0x00000000",
    "F6": "0x00000000",
    "F7": "0x00000000",
    "F8": "0x00000000",
    "F9": "0x00000000",
    "F10": "0x00000000",
    "F11": "0x00000000",
    "F12": "0x00000000",
    "F13": "0x00000000",
    "F14": "0x00000000",
    "F15": "0x00000000",
    "F16": "0x00000000",
    "F17": "0x00000000",
    "F18": "0x00000000",
    "F19": "0x00000000",
    "F20": "0x00000000",
    "F21": "0x00000000",
    "F22": "0x00000000",
    "F23": "0x00000000",
    "F24": "0x00000000",
    "F25": "0x00000000",
    "F26": "0x00000000",
    "F27": "0x00000000",
    "F28": "0x00000000",
    "F29": "0x00000000",
    "F30": "0x00000000",
    "F31": "0x00000000",
    "FCSR": "0x00000000",
    "FIR": "0x00000000"
  },
  "instruction": {
    "address": "80000080",
    "bytes": "3C1AA000",
    "text": "lui     k0,0xa000 ; 0xa0000800",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["80000084: 275A0800 addiu   k0,k0,0x800", "80000088: 03400008 jr      k0", "8000008C: 00000000 nop", "80000090: 00000000 nop", "80000094: 00000000 nop", "80000098: 00000000 nop", "8000009C: 00000000 nop"],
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

**5. `input`**: OK second coin: Coin 1, held and released at frame 1051

<details><summary>call and reply</summary>

```json
{
  "port": ":SWITCH",
  "field": "Coin 1",
  "frames": 5,
  "seconds": 300
}
```

```json
{
  "summary": "input :SWITCH 'Coin 1': held 5 frames, active True, released at frame 1051",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 1046,
  "frame_after": 1052,
  "emulated_before_s": 17.500723,
  "emulated_after_s": 17.601014,
  "cycles": 1698363,
  "polls": 6,
  "lines_ahead": 0,
  "thread_errors": 0,
  "console_reruns": 0,
  "route": "ioport",
  "port": ":SWITCH",
  "field": "Coin 1",
  "value": "0x00000001",
  "frames": 5,
  "name": "Coin 1",
  "player": 0,
  "mask": "0x00000020",
  "defvalue": "0x00000020",
  "port_before": "0x000000ff",
  "frame_set": 1046,
  "released": true,
  "port_held": "0x000000df",
  "frame_released": 1051,
  "active": true,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 5,
  "pc": "0x80000080",
  "cpu": ":maincpu",
  "frame": 1052,
  "regs": {
    "R0": "0x00000000",
    "R1": "0x00000001",
    "R2": "0x00000043",
    "R3": "0x000002ae",
    "R4": "0xd60428ef",
    "R5": "0x1f801814",
    "R6": "0x802289bc",
    "R7": "0x00000246",
    "R8": "0xdf93ef00",
    "R9": "0x00df93ef",
    "R10": "0x00206c10",
    "R11": "0x8002e58c",
    "R12": "0x02e58c00",
    "R13": "0x0002e58c",
    "R14": "0x000002ae",
    "R15": "0x000002ae",
    "R16": "0x00000001",
    "R17": "0x80206b70",
    "R18": "0x80206be0",
    "R19": "0x00000000",
    "R20": "0x00000000",
    "R21": "0x00000000",
    "R22": "0x00000000",
    "R23": "0x00000000",
    "R24": "0x00206c10",
    "R25": "0x00df93ef",
    "R26": "0x80014944",
    "R27": "0xa0000a8c",
    "R28": "0xa0010ff0",
    "R29": "0x803ffe98",
    "R30": "0x803fff00",
    "R31": "0x800102f0",
    "LO": "0x000000be",
    "HI": "0x00000000",
    "PC": "0x80000080",
    "STATUS": "0x40000404",
    "BADVADDR": "0x00000000",
    "CAUSE": "0xc0000400",
    "F0": "0x00000000",
    "F1": "0x00000000",
    "F2": "0x00000000",
    "F3": "0x00000000",
    "F4": "0x00000000",
    "F5": "0x00000000",
    "F6": "0x00000000",
    "F7": "0x00000000",
    "F8": "0x00000000",
    "F9": "0x00000000",
    "F10": "0x00000000",
    "F11": "0x00000000",
    "F12": "0x00000000",
    "F13": "0x00000000",
    "F14": "0x00000000",
    "F15": "0x00000000",
    "F16": "0x00000000",
    "F17": "0x00000000",
    "F18": "0x00000000",
    "F19": "0x00000000",
    "F20": "0x00000000",
    "F21": "0x00000000",
    "F22": "0x00000000",
    "F23": "0x00000000",
    "F24": "0x00000000",
    "F25": "0x00000000",
    "F26": "0x00000000",
    "F27": "0x00000000",
    "F28": "0x00000000",
    "F29": "0x00000000",
    "F30": "0x00000000",
    "F31": "0x00000000",
    "FCSR": "0x00000000",
    "FIR": "0x00000000"
  },
  "instruction": {
    "address": "80000080",
    "bytes": "3C1AA000",
    "text": "lui     k0,0xa000 ; 0xa0000800",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["80000084: 275A0800 addiu   k0,k0,0x800", "80000088: 03400008 jr      k0", "8000008C: 00000000 nop", "80000090: 00000000 nop", "80000094: 00000000 nop", "80000098: 00000000 nop", "8000009C: 00000000 nop"],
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

**6. `screen_map_write`**: OK title map: the map loaded: 2 screens, verified

<details><summary>call and reply</summary>

```json
{
  "method": "load",
  "path": "./demos/tekken/tekken-screen-map.json"
}
```

```json
{
  "summary": "screen_map_write load: 2 screens, 0 controls of tekken",
  "status": "ok",
  "path": "./demos/tekken/tekken-screen-map.json",
  "application": "tekken",
  "mode": "verified",
  "screens": 2,
  "controls": 0,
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

**7. `screen_map_find`**: OK title: the title screen, at frame 1052

<details><summary>call and reply</summary>

```json
{}
```

```json
{
  "summary": "screen_map_find: title (file), 0 controls",
  "status": "ok",
  "matched": true,
  "screen": "title",
  "layer": "file",
  "kind": "pixel",
  "size": [512, 240],
  "controls": [],
  "evaluated_by": "one step",
  "lines_ahead": 0,
  "thread_errors": 0,
  "console_reruns": 0,
  "call": "MAME_MCP_LUA_END#3",
  "pc_before": "0x80000080",
  "cause": "screen_map_find: one step",
  "stop_seq": 6,
  "pc": "0x80000084",
  "cpu": ":maincpu",
  "frame": 1052,
  "regs": {
    "R0": "0x00000000",
    "R1": "0x00000001",
    "R2": "0x00000043",
    "R3": "0x000002ae",
    "R4": "0xd60428ef",
    "R5": "0x1f801814",
    "R6": "0x802289bc",
    "R7": "0x00000246",
    "R8": "0xdf93ef00",
    "R9": "0x00df93ef",
    "R10": "0x00206c10",
    "R11": "0x8002e58c",
    "R12": "0x02e58c00",
    "R13": "0x0002e58c",
    "R14": "0x000002ae",
    "R15": "0x000002ae",
    "R16": "0x00000001",
    "R17": "0x80206b70",
    "R18": "0x80206be0",
    "R19": "0x00000000",
    "R20": "0x00000000",
    "R21": "0x00000000",
    "R22": "0x00000000",
    "R23": "0x00000000",
    "R24": "0x00206c10",
    "R25": "0x00df93ef",
    "R26": "0xa0000000",
    "R27": "0xa0000a8c",
    "R28": "0xa0010ff0",
    "R29": "0x803ffe98",
    "R30": "0x803fff00",
    "R31": "0x800102f0",
    "LO": "0x000000be",
    "HI": "0x00000000",
    "PC": "0x80000084",
    "STATUS": "0x40000404",
    "BADVADDR": "0x00000000",
    "CAUSE": "0xc0000400",
    "F0": "0x00000000",
    "F1": "0x00000000",
    "F2": "0x00000000",
    "F3": "0x00000000",
    "F4": "0x00000000",
    "F5": "0x00000000",
    "F6": "0x00000000",
    "F7": "0x00000000",
    "F8": "0x00000000",
    "F9": "0x00000000",
    "F10": "0x00000000",
    "F11": "0x00000000",
    "F12": "0x00000000",
    "F13": "0x00000000",
    "F14": "0x00000000",
    "F15": "0x00000000",
    "F16": "0x00000000",
    "F17": "0x00000000",
    "F18": "0x00000000",
    "F19": "0x00000000",
    "F20": "0x00000000",
    "F21": "0x00000000",
    "F22": "0x00000000",
    "F23": "0x00000000",
    "F24": "0x00000000",
    "F25": "0x00000000",
    "F26": "0x00000000",
    "F27": "0x00000000",
    "F28": "0x00000000",
    "F29": "0x00000000",
    "F30": "0x00000000",
    "F31": "0x00000000",
    "FCSR": "0x00000000",
    "FIR": "0x00000000"
  },
  "instruction": {
    "address": "80000084",
    "bytes": "275A0800",
    "text": "addiu   k0,k0,0x800",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["80000088: 03400008 jr      k0", "8000008C: 00000000 nop", "80000090: 00000000 nop", "80000094: 00000000 nop", "80000098: 00000000 nop", "8000009C: 00000000 nop", "800000A0: 3C08A000 lui     t0,0xa000 ; 0xa00005c4"],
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

**8. `input`**: OK press start: 1 Player Start, held and released at frame 1058

<details><summary>call and reply</summary>

```json
{
  "port": ":PLAYER1",
  "field": "1 Player Start",
  "frames": 6,
  "seconds": 300
}
```

```json
{
  "summary": "input :PLAYER1 '1 Player Start': held 6 frames, active True, released at frame 1058",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 1052,
  "frame_after": 1059,
  "emulated_before_s": 17.601014,
  "emulated_after_s": 17.71802,
  "cycles": 1981422,
  "polls": 7,
  "lines_ahead": 0,
  "thread_errors": 0,
  "console_reruns": 0,
  "route": "ioport",
  "port": ":PLAYER1",
  "field": "1 Player Start",
  "value": "0x00000001",
  "frames": 6,
  "name": "1 Player Start",
  "player": 0,
  "mask": "0x00000080",
  "defvalue": "0x00000080",
  "port_before": "0x000000ff",
  "frame_set": 1052,
  "released": true,
  "port_held": "0x0000007f",
  "frame_released": 1058,
  "active": true,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 7,
  "pc": "0x80000080",
  "cpu": ":maincpu",
  "frame": 1059,
  "regs": {
    "R0": "0x00000000",
    "R1": "0x80260000",
    "R2": "0x00000001",
    "R3": "0x00001100",
    "R4": "0x803dfe09",
    "R5": "0x803dfe61",
    "R6": "0x000001fe",
    "R7": "0x000003d9",
    "R8": "0x00020080",
    "R9": "0x803ffe20",
    "R10": "0xd6042000",
    "R11": "0x40000000",
    "R12": "0x00000380",
    "R13": "0x0000000e",
    "R14": "0x00000201",
    "R15": "0x00000000",
    "R16": "0x00000009",
    "R17": "0x00000001",
    "R18": "0x1f186eae",
    "R19": "0x803dfe0a",
    "R20": "0x803dfe62",
    "R21": "0x0000000a",
    "R22": "0x803dfdb0",
    "R23": "0x00000000",
    "R24": "0x94042000",
    "R25": "0x04000000",
    "R26": "0x8004d228",
    "R27": "0xa0000a8c",
    "R28": "0xa0010ff0",
    "R29": "0x803dfd68",
    "R30": "0x803fff00",
    "R31": "0x80018664",
    "LO": "0x00002800",
    "HI": "0x00000000",
    "PC": "0x80000080",
    "STATUS": "0x40000404",
    "BADVADDR": "0x00000000",
    "CAUSE": "0xd0000400",
    "F0": "0x00000000",
    "F1": "0x00000000",
    "F2": "0x00000000",
    "F3": "0x00000000",
    "F4": "0x00000000",
    "F5": "0x00000000",
    "F6": "0x00000000",
    "F7": "0x00000000",
    "F8": "0x00000000",
    "F9": "0x00000000",
    "F10": "0x00000000",
    "F11": "0x00000000",
    "F12": "0x00000000",
    "F13": "0x00000000",
    "F14": "0x00000000",
    "F15": "0x00000000",
    "F16": "0x00000000",
    "F17": "0x00000000",
    "F18": "0x00000000",
    "F19": "0x00000000",
    "F20": "0x00000000",
    "F21": "0x00000000",
    "F22": "0x00000000",
    "F23": "0x00000000",
    "F24": "0x00000000",
    "F25": "0x00000000",
    "F26": "0x00000000",
    "F27": "0x00000000",
    "F28": "0x00000000",
    "F29": "0x00000000",
    "F30": "0x00000000",
    "F31": "0x00000000",
    "FCSR": "0x00000000",
    "FIR": "0x00000000"
  },
  "instruction": {
    "address": "80000080",
    "bytes": "3C1AA000",
    "text": "lui     k0,0xa000 ; 0xa0000800",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["80000084: 275A0800 addiu   k0,k0,0x800", "80000088: 03400008 jr      k0", "8000008C: 00000000 nop", "80000090: 00000000 nop", "80000094: 00000000 nop", "80000098: 00000000 nop", "8000009C: 00000000 nop"],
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

**9. `screen_wait`**: OK select: the select screen, at frame 1109

<details><summary>call and reply</summary>

```json
{
  "screen": "select",
  "every": 10,
  "seconds": 300
}
```

```json
{
  "summary": "screen_wait screen 'select': found after 50 frames",
  "status": "ok",
  "verdict": "TARGET",
  "frame_before": 1099,
  "frame_after": 1109,
  "emulated_before_s": 18.386625,
  "emulated_after_s": 18.553776,
  "cycles": 2830604,
  "polls": 50,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 17,
  "pc": "0x80000080",
  "cpu": ":maincpu",
  "frame": 1109,
  "regs": {
    "R0": "0x00000000",
    "R1": "0x00000001",
    "R2": "0x00000043",
    "R3": "0x000002e7",
    "R4": "0xd60428ef",
    "R5": "0x1f801814",
    "R6": "0x8025780c",
    "R7": "0x000000ef",
    "R8": "0xdca59f00",
    "R9": "0x00dca59f",
    "R10": "0x00235a60",
    "R11": "0x80062d8c",
    "R12": "0x062d8c00",
    "R13": "0x00062d8c",
    "R14": "0x000002e7",
    "R15": "0x000002e7",
    "R16": "0x00000001",
    "R17": "0x80206b70",
    "R18": "0x80206be0",
    "R19": "0x00000000",
    "R20": "0x00000000",
    "R21": "0x00000000",
    "R22": "0x00000000",
    "R23": "0x00000000",
    "R24": "0x00235a60",
    "R25": "0x00dca59f",
    "R26": "0x80014944",
    "R27": "0xa0000a8c",
    "R28": "0xa0010ff0",
    "R29": "0x803ffe98",
    "R30": "0x803fff00",
    "R31": "0x800102f0",
    "LO": "0x9999999a",
    "HI": "0x00000001",
    "PC": "0x80000080",
    "STATUS": "0x40000404",
    "BADVADDR": "0x00000000",
    "CAUSE": "0xc0000400",
    "F0": "0x00000000",
    "F1": "0x00000000",
    "F2": "0x00000000",
    "F3": "0x00000000",
    "F4": "0x00000000",
    "F5": "0x00000000",
    "F6": "0x00000000",
    "F7": "0x00000000",
    "F8": "0x00000000",
    "F9": "0x00000000",
    "F10": "0x00000000",
    "F11": "0x00000000",
    "F12": "0x00000000",
    "F13": "0x00000000",
    "F14": "0x00000000",
    "F15": "0x00000000",
    "F16": "0x00000000",
    "F17": "0x00000000",
    "F18": "0x00000000",
    "F19": "0x00000000",
    "F20": "0x00000000",
    "F21": "0x00000000",
    "F22": "0x00000000",
    "F23": "0x00000000",
    "F24": "0x00000000",
    "F25": "0x00000000",
    "F26": "0x00000000",
    "F27": "0x00000000",
    "F28": "0x00000000",
    "F29": "0x00000000",
    "F30": "0x00000000",
    "F31": "0x00000000",
    "FCSR": "0x00000000",
    "FIR": "0x00000000"
  },
  "instruction": {
    "address": "80000080",
    "bytes": "3C1AA000",
    "text": "lui     k0,0xa000 ; 0xa0000800",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["80000084: 275A0800 addiu   k0,k0,0x800", "80000088: 03400008 jr      k0", "8000008C: 00000000 nop", "80000090: 00000000 nop", "80000094: 00000000 nop", "80000098: 00000000 nop", "8000009C: 00000000 nop"],
  "errorlog": "<volatile>",
  "predicate": "screen",
  "already": false,
  "sampled_every": 10,
  "frames": 50,
  "waited_s": "<volatile>",
  "screen": {"name": "select", "layer": "file"},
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

**10. `input`**: OK choose: P1 Button 1, held and released at frame 1115

<details><summary>call and reply</summary>

```json
{
  "port": ":PLAYER1",
  "field": "P1 Button 1",
  "frames": 6,
  "seconds": 300
}
```

```json
{
  "summary": "input :PLAYER1 'P1 Button 1': held 6 frames, active True, released at frame 1115",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 1109,
  "frame_after": 1116,
  "emulated_before_s": 18.553776,
  "emulated_after_s": 18.670781,
  "cycles": 1981421,
  "polls": 7,
  "lines_ahead": 0,
  "thread_errors": 0,
  "console_reruns": 0,
  "route": "ioport",
  "port": ":PLAYER1",
  "field": "P1 Button 1",
  "value": "0x00000001",
  "frames": 6,
  "name": "P1 Button 1",
  "player": 0,
  "mask": "0x00000010",
  "defvalue": "0x00000010",
  "port_before": "0x000000ff",
  "frame_set": 1109,
  "released": true,
  "port_held": "0x000000ef",
  "frame_released": 1115,
  "active": true,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 19,
  "pc": "0x80000080",
  "cpu": ":maincpu",
  "frame": 1116,
  "regs": {
    "R0": "0x00000000",
    "R1": "0x00000001",
    "R2": "0x00000043",
    "R3": "0x000002ee",
    "R4": "0x560428ef",
    "R5": "0x1f801814",
    "R6": "0x802289bc",
    "R7": "0x000000ef",
    "R8": "0xdf93ef00",
    "R9": "0x00df93ef",
    "R10": "0x00206c10",
    "R11": "0x8002e58c",
    "R12": "0x02e58c00",
    "R13": "0x0002e58c",
    "R14": "0x000002ee",
    "R15": "0x000002ee",
    "R16": "0x00000001",
    "R17": "0x80206b70",
    "R18": "0x80206be0",
    "R19": "0x00000000",
    "R20": "0x00000000",
    "R21": "0x00000000",
    "R22": "0x00000000",
    "R23": "0x00000000",
    "R24": "0x00206c10",
    "R25": "0x00df93ef",
    "R26": "0x80014944",
    "R27": "0xa0000a8c",
    "R28": "0xa0010ff0",
    "R29": "0x803ffe98",
    "R30": "0x803fff00",
    "R31": "0x800102f0",
    "LO": "0x9999999a",
    "HI": "0x00000001",
    "PC": "0x80000080",
    "STATUS": "0x40000404",
    "BADVADDR": "0x00000000",
    "CAUSE": "0x00000400",
    "F0": "0x00000000",
    "F1": "0x00000000",
    "F2": "0x00000000",
    "F3": "0x00000000",
    "F4": "0x00000000",
    "F5": "0x00000000",
    "F6": "0x00000000",
    "F7": "0x00000000",
    "F8": "0x00000000",
    "F9": "0x00000000",
    "F10": "0x00000000",
    "F11": "0x00000000",
    "F12": "0x00000000",
    "F13": "0x00000000",
    "F14": "0x00000000",
    "F15": "0x00000000",
    "F16": "0x00000000",
    "F17": "0x00000000",
    "F18": "0x00000000",
    "F19": "0x00000000",
    "F20": "0x00000000",
    "F21": "0x00000000",
    "F22": "0x00000000",
    "F23": "0x00000000",
    "F24": "0x00000000",
    "F25": "0x00000000",
    "F26": "0x00000000",
    "F27": "0x00000000",
    "F28": "0x00000000",
    "F29": "0x00000000",
    "F30": "0x00000000",
    "F31": "0x00000000",
    "FCSR": "0x00000000",
    "FIR": "0x00000000"
  },
  "instruction": {
    "address": "80000080",
    "bytes": "3C1AA000",
    "text": "lui     k0,0xa000 ; 0xa0000800",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["80000084: 275A0800 addiu   k0,k0,0x800", "80000088: 03400008 jr      k0", "8000008C: 00000000 nop", "80000090: 00000000 nop", "80000094: 00000000 nop", "80000098: 00000000 nop", "8000009C: 00000000 nop"],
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

**11. `watch_add`**: OK match watch: a change watch armed at 0x80264af4, 4 bytes

<details><summary>call and reply</summary>

```json
{
  "ref": "0x80264AF4",
  "mode": "change",
  "length": 4,
  "fmt": "u32"
}
```

```json
{
  "summary": "watch_add 0x80264AF4: change watch armed at 0x80264af4, 4 bytes",
  "status": "ok",
  "ref": "0x80264AF4",
  "by": "address",
  "mode": "change",
  "length": 4,
  "fmt": "u32",
  "cpu": ":maincpu",
  "while_running": false,
  "addr": "0x80264af4",
  "reading": "<volatile>",
  "stored": true,
  "armed": true,
  "state": "armed",
  "index": 1,
  "entry": "1 @ 80264AF4-80264AF7 write",
  "write_maps_to": "memory@80000000",
  "read_maps_to": "memory@80000000",
  "values_from": "memory",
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

**12. `run_for`**: OK round: the round's init wrote both healths full at 0x80010fbc: Stopped at watchpoint 1 writing 007D0000 to 80264AF4 (PC=80010FBC)

<details><summary>call and reply</summary>

```json
{
  "frames": 600,
  "seconds": 300
}
```

```json
{
  "summary": "run_for 600 frames: OTHER_STOP, frame 1116 to 1360",
  "status": "ok",
  "verdict": "OTHER_STOP",
  "frame_before": 1116,
  "frame_after": 1360,
  "emulated_before_s": 18.670781,
  "emulated_after_s": 22.735829,
  "cycles": 68839136,
  "polls": 244,
  "cause": "watch 0x80264AF4: 0x80264af4 written by pc 0x80010fbc",
  "stop_seq": 20,
  "pc": "0x80010fc0",
  "cpu": ":maincpu",
  "frame": 1360,
  "regs": {
    "R0": "0x00000000",
    "R1": "0x800e0000",
    "R2": "0xfffffa42",
    "R3": "0x007d0000",
    "R4": "0x00004000",
    "R5": "0x00000001",
    "R6": "0x00000005",
    "R7": "0x803ffdf0",
    "R8": "0x801bf6f0",
    "R9": "0x00000001",
    "R10": "0x00000000",
    "R11": "0x01000000",
    "R12": "0x00000000",
    "R13": "0x14043000",
    "R14": "0x08000000",
    "R15": "0x00000000",
    "R16": "0x80264920",
    "R17": "0x80265958",
    "R18": "0x00000000",
    "R19": "0xffffffff",
    "R20": "0x00000000",
    "R21": "0x00000000",
    "R22": "0x00000000",
    "R23": "0x00000000",
    "R24": "0x08000000",
    "R25": "0x00000038",
    "R26": "0x80014944",
    "R27": "0xa0000a8c",
    "R28": "0xa0010ff0",
    "R29": "0x803ffe48",
    "R30": "0x803fff00",
    "R31": "0x80010ef0",
    "LO": "0x00000001",
    "HI": "0x00000000",
    "PC": "0x80010fc0",
    "STATUS": "0x40000401",
    "BADVADDR": "0x00000000",
    "CAUSE": "0x00000000",
    "F0": "0x00000000",
    "F1": "0x00000000",
    "F2": "0x00000000",
    "F3": "0x00000000",
    "F4": "0x00000000",
    "F5": "0x00000000",
    "F6": "0x00000000",
    "F7": "0x00000000",
    "F8": "0x00000000",
    "F9": "0x00000000",
    "F10": "0x00000000",
    "F11": "0x00000000",
    "F12": "0x00000000",
    "F13": "0x00000000",
    "F14": "0x00000000",
    "F15": "0x00000000",
    "F16": "0x00000000",
    "F17": "0x00000000",
    "F18": "0x00000000",
    "F19": "0x00000000",
    "F20": "0x00000000",
    "F21": "0x00000000",
    "F22": "0x00000000",
    "F23": "0x00000000",
    "F24": "0x00000000",
    "F25": "0x00000000",
    "F26": "0x00000000",
    "F27": "0x00000000",
    "F28": "0x00000000",
    "F29": "0x00000000",
    "F30": "0x00000000",
    "F31": "0x00000000",
    "FCSR": "0x00000000",
    "FIR": "0x00000000"
  },
  "instruction": {
    "address": "80010FC0",
    "bytes": "A60400C0",
    "text": "sh      a0,0xc0(s0) ; 0x802649e0",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["80010FC4: 3C108026 lui     s0,0x8026", "80010FC8: 26520001 addiu   s2,s2,1", "80010FCC: 2A420002 slti    v0,s2,2", "80010FD0: 26105958 addiu   s0,s0,0x5958", "80010FD4: 1440FFBF bnez    v0,0x80010ed4", "80010FD8: 2611EFC8 addiu   s1,s0,-0x1038", "80010FDC: 0C00E5B9 jal     0x800396e4"],
  "errorlog": "<volatile>",
  "watches": [
    {
      "ref": "0x80264AF4",
      "cpu": ":maincpu",
      "state": "armed",
      "reading": {"available": true, "value": 8192000, "raw_hex": "00007d00"}
    }
  ],
  "omitted": ["addr", "by", "entry", "fmt", "length", "mode"],
  "how": "<volatile>",
  "watch_hit": {
    "ref": "0x80264AF4",
    "addr": "0x80264af4",
    "cpu": ":maincpu",
    "index": 1,
    "writes_total": 1,
    "truncated": false,
    "writer_pc": "0x80010fbc",
    "writes": [
      {"wrote": "0x007d0000", "to": "0x80264af4", "pc": "0x80010fbc"}
    ],
    "values_from": "memory",
    "before": 0,
    "after": 8192000,
    "lines": ["Stopped at watchpoint 1 writing 007D0000 to 80264AF4 (PC=80010FBC)"]
  },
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

**13. `run_for`**: OK settle: the round fills both healths, 10 frames

<details><summary>call and reply</summary>

```json
{
  "frames": 10,
  "seconds": 300
}
```

```json
{
  "summary": "run_for 10 frames: ELAPSED, frame 1360 to 1370",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 1360,
  "frame_after": 1370,
  "emulated_before_s": 22.749269,
  "emulated_after_s": 22.91642,
  "cycles": 2830604,
  "polls": 11,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 21,
  "pc": "0x80000080",
  "cpu": ":maincpu",
  "frame": 1370,
  "regs": {
    "R0": "0x00000000",
    "R1": "0x00000001",
    "R2": "0x00000043",
    "R3": "0x000003ec",
    "R4": "0x560428ef",
    "R5": "0x1f801814",
    "R6": "0x802289bc",
    "R7": "0x00000000",
    "R8": "0xdf93ef00",
    "R9": "0x00df93ef",
    "R10": "0x00206c10",
    "R11": "0x8002e58c",
    "R12": "0x02e58c00",
    "R13": "0x0002e58c",
    "R14": "0x000003ec",
    "R15": "0x000003ec",
    "R16": "0x00000001",
    "R17": "0x80206b70",
    "R18": "0x80206be0",
    "R19": "0x00000000",
    "R20": "0x00000000",
    "R21": "0x00000000",
    "R22": "0x00000000",
    "R23": "0x00000000",
    "R24": "0x00206c10",
    "R25": "0x00df93ef",
    "R26": "0x80014944",
    "R27": "0xa0000a8c",
    "R28": "0xa0010ff0",
    "R29": "0x803ffe98",
    "R30": "0x803fff00",
    "R31": "0x800102f0",
    "LO": "0xfffffffe",
    "HI": "0xffffffff",
    "PC": "0x80000080",
    "STATUS": "0x40000404",
    "BADVADDR": "0x00000000",
    "CAUSE": "0x00000400",
    "F0": "0x00000000",
    "F1": "0x00000000",
    "F2": "0x00000000",
    "F3": "0x00000000",
    "F4": "0x00000000",
    "F5": "0x00000000",
    "F6": "0x00000000",
    "F7": "0x00000000",
    "F8": "0x00000000",
    "F9": "0x00000000",
    "F10": "0x00000000",
    "F11": "0x00000000",
    "F12": "0x00000000",
    "F13": "0x00000000",
    "F14": "0x00000000",
    "F15": "0x00000000",
    "F16": "0x00000000",
    "F17": "0x00000000",
    "F18": "0x00000000",
    "F19": "0x00000000",
    "F20": "0x00000000",
    "F21": "0x00000000",
    "F22": "0x00000000",
    "F23": "0x00000000",
    "F24": "0x00000000",
    "F25": "0x00000000",
    "F26": "0x00000000",
    "F27": "0x00000000",
    "F28": "0x00000000",
    "F29": "0x00000000",
    "F30": "0x00000000",
    "F31": "0x00000000",
    "FCSR": "0x00000000",
    "FIR": "0x00000000"
  },
  "instruction": {
    "address": "80000080",
    "bytes": "3C1AA000",
    "text": "lui     k0,0xa000 ; 0xa0000800",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["80000084: 275A0800 addiu   k0,k0,0x800", "80000088: 03400008 jr      k0", "8000008C: 00000000 nop", "80000090: 00000000 nop", "80000094: 00000000 nop", "80000098: 00000000 nop", "8000009C: 00000000 nop"],
  "errorlog": "<volatile>",
  "watches": [
    {
      "ref": "0x80264AF4",
      "cpu": ":maincpu",
      "state": "armed",
      "reading": {"available": true, "value": 8192000, "raw_hex": "00007d00"}
    }
  ],
  "omitted": ["addr", "by", "entry", "fmt", "length", "mode"],
  "how": "<volatile>",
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

**14. `read_memory`**: OK p1 health: player 1 starts full: 125.0 of 125.0 at 0x80264af4

<details><summary>call and reply</summary>

```json
{
  "ref": "0x80264AF4",
  "length": 4
}
```

```json
{
  "summary": "read_memory 0x80264AF4: 4 bytes at 0x80264af4: 00007d00",
  "status": "ok",
  "ref": "0x80264AF4",
  "addr": "0x80264af4",
  "length": 4,
  "hex": "00007d00",
  "cpu": ":maincpu",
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

**15. `read_memory`**: OK p2 health: player 2 starts full: 125.0 of 125.0 at 0x80265b2c

<details><summary>call and reply</summary>

```json
{
  "ref": "0x80265B2C",
  "length": 4
}
```

```json
{
  "summary": "read_memory 0x80265B2C: 4 bytes at 0x80265b2c: 00007d00",
  "status": "ok",
  "ref": "0x80265B2C",
  "addr": "0x80265b2c",
  "length": 4,
  "hex": "00007d00",
  "cpu": ":maincpu",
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

**16. `declaration_clear`**: OK unwatch: the touch watch cleared

<details><summary>call and reply</summary>

```json
{
  "kind": "watch",
  "ref": "0x80264AF4"
}
```

```json
{
  "summary": "declaration_clear watch 0x80264AF4: 1 cleared, 1 disarmed",
  "status": "ok",
  "declarations_cleared": 1,
  "disarmed": ["1 @ 80264AF4-80264AF7 write"],
  "while_running": false,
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

**17. `state_write`**: OK match save: state match saved at frame 1370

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
  "name": "match",
  "path": "/private/tmp/tekken-deliver2.kgjrDl/tekken-states/sta/tekken/match.sta",
  "bytes": "<volatile>",
  "frame": 1370,
  "pc": "0x80000080",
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

**18. `perform`**: OK barrage arm: the controller armed, holding player 1's health full, its first jab at frame 480

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {
      "op": "lua",
      "script": "if _G._mame_mcp_tekken_tap~=nil then _G._mame_mcp_tekken_tap:remove() _G._mame_mcp_tekken_tap=nil end if _G._mame_mcp_tekken~=nil then _G._mame_mcp_tekken:remove() _G._mame_mcp_tekken=nil end local sp=manager.machine.devices[\":maincpu\"].spaces[\"program\"] local punch=manager.machine.ioport.ports[\":PLAYER1\"].fields[\"P1 Button 1\"] local P1=2149993204 local P2=2149997356 local FULL=8192000 local s=nil for _,x in pairs(manager.machine.screens) do s=x break end local start=nil local nextpunch=480 local held=nil local done=false _G._mame_mcp_tekken=emu.register_frame_done(function() sp:write_u32(P1,FULL) local fr=s and s:frame_number() or -1 if start==nil then start=fr end local t=fr-start if not done and t>=480 then if t>=nextpunch then punch:set_value(1) held=t+4 nextpunch=t+16 end if held~=nil and t>=held then punch:clear_value() held=nil end end end) print(\"the fight armed: player 1 holds its health\")",
      "seconds": 300
    }
  ],
  "settle_seconds": 300,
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
        "summary": "lua: 43 chars back, pc 0x80000084 after one step",
        "status": "ok",
        "script_chars": 911,
        "evaluated_by": "one step",
        "lines_ahead": 0,
        "call": "MAME_MCP_LUA_END#12",
        "pc_before": "0x80000080",
        "thread_errors": 0,
        "console_reruns": 0,
        "output": "the fight armed: player 1 holds its health\n",
        "clipped": false,
        "cause": "lua: one step",
        "stop_seq": 22,
        "pc": "0x80000084",
        "cpu": ":maincpu",
        "frame": 1370,
        "regs": {
          "R0": "0x00000000",
          "R1": "0x00000001",
          "R2": "0x00000043",
          "R3": "0x000003ec",
          "R4": "0x560428ef",
          "R5": "0x1f801814",
          "R6": "0x802289bc",
          "R7": "0x00000000",
          "R8": "0xdf93ef00",
          "R9": "0x00df93ef",
          "R10": "0x00206c10",
          "R11": "0x8002e58c",
          "R12": "0x02e58c00",
          "R13": "0x0002e58c",
          "R14": "0x000003ec",
          "R15": "0x000003ec",
          "R16": "0x00000001",
          "R17": "0x80206b70",
          "R18": "0x80206be0",
          "R19": "0x00000000",
          "R20": "0x00000000",
          "R21": "0x00000000",
          "R22": "0x00000000",
          "R23": "0x00000000",
          "R24": "0x00206c10",
          "R25": "0x00df93ef",
          "R26": "0xa0000000",
          "R27": "0xa0000a8c",
          "R28": "0xa0010ff0",
          "R29": "0x803ffe98",
          "R30": "0x803fff00",
          "R31": "0x800102f0",
          "LO": "0xfffffffe",
          "HI": "0xffffffff",
          "PC": "0x80000084",
          "STATUS": "0x40000404",
          "BADVADDR": "0x00000000",
          "CAUSE": "0x00000400",
          "F0": "0x00000000",
          "F1": "0x00000000",
          "F2": "0x00000000",
          "F3": "0x00000000",
          "F4": "0x00000000",
          "F5": "0x00000000",
          "F6": "0x00000000",
          "F7": "0x00000000",
          "F8": "0x00000000",
          "F9": "0x00000000",
          "F10": "0x00000000",
          "F11": "0x00000000",
          "F12": "0x00000000",
          "F13": "0x00000000",
          "F14": "0x00000000",
          "F15": "0x00000000",
          "F16": "0x00000000",
          "F17": "0x00000000",
          "F18": "0x00000000",
          "F19": "0x00000000",
          "F20": "0x00000000",
          "F21": "0x00000000",
          "F22": "0x00000000",
          "F23": "0x00000000",
          "F24": "0x00000000",
          "F25": "0x00000000",
          "F26": "0x00000000",
          "F27": "0x00000000",
          "F28": "0x00000000",
          "F29": "0x00000000",
          "F30": "0x00000000",
          "F31": "0x00000000",
          "FCSR": "0x00000000",
          "FIR": "0x00000000"
        },
        "instruction": {
          "address": "80000084",
          "bytes": "275A0800",
          "text": "addiu   k0,k0,0x800",
          "symbol": {"available": false, "why": "no symbol table places this address"},
          "delta": {"available": false, "why": "no symbol table places this address"}
        },
        "following": ["80000088: 03400008 jr      k0", "8000008C: 00000000 nop", "80000090: 00000000 nop", "80000094: 00000000 nop", "80000098: 00000000 nop", "8000009C: 00000000 nop", "800000A0: 3C08A000 lui     t0,0xa000 ; 0xa00005c4"],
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
      "frame_before": 1370,
      "frame_after": 1370
    }
  ],
  "steps_total": 1,
  "truncated": false,
  "ran_path": "<volatile>",
  "replies_path": "<volatile>",
  "stops": {
    "stop_seq_first": 22,
    "stop_seq_last": 22,
    "surveyed": 1,
    "by_cause": {"lua: one step": 1},
    "unaccounted": 0
  },
  "steps_completed": 1,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "visible_cpu": ":maincpu",
  "visible_cpu_kept": {"before": ":maincpu", "after": ":maincpu", "restored": false},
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

**19. `watch_add`**: OK jab watch: a change watch armed at 0x80265b2c, 4 bytes

<details><summary>call and reply</summary>

```json
{
  "ref": "0x80265B2C",
  "mode": "change",
  "length": 4,
  "fmt": "u32",
  "condition": "wpdata!=0x7D0000"
}
```

```json
{
  "summary": "watch_add 0x80265B2C: change watch armed at 0x80265b2c, 4 bytes",
  "status": "ok",
  "ref": "0x80265B2C",
  "by": "address",
  "mode": "change",
  "length": 4,
  "fmt": "u32",
  "cpu": ":maincpu",
  "while_running": false,
  "condition": "wpdata!=0x7D0000",
  "addr": "0x80265b2c",
  "reading": {"available": true, "value": 8192000, "raw_hex": "00007d00"},
  "stored": true,
  "armed": true,
  "state": "armed",
  "index": 2,
  "entry": "2 @ 80265B2C-80265B2F write if wpdata!=0x7D0000",
  "write_maps_to": "memory@80000000",
  "read_maps_to": "memory@80000000",
  "values_from": "memory",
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

**20. `run_for`**: OK barrage: the CPU attacked for 480 frames, 8.0 emulated seconds

<details><summary>call and reply</summary>

```json
{
  "frames": 480,
  "seconds": 300
}
```

```json
{
  "summary": "run_for 480 frames: ELAPSED, frame 1370 to 1850",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 1370,
  "frame_after": 1850,
  "emulated_before_s": 22.91642,
  "emulated_after_s": 30.939675,
  "cycles": 135868998,
  "polls": 480,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 23,
  "pc": "0x80000080",
  "cpu": ":maincpu",
  "frame": 1850,
  "regs": {
    "R0": "0x00000000",
    "R1": "0x00000001",
    "R2": "0x00000043",
    "R3": "0x000005cc",
    "R4": "0xd604206b",
    "R5": "0x1f801814",
    "R6": "0x802289bc",
    "R7": "0x00000000",
    "R8": "0xdf93ef00",
    "R9": "0x00df93ef",
    "R10": "0x00206c10",
    "R11": "0x8002e58c",
    "R12": "0x02e58c00",
    "R13": "0x0002e58c",
    "R14": "0x000005cc",
    "R15": "0x80130000",
    "R16": "0x00000001",
    "R17": "0x80206b70",
    "R18": "0x80206be0",
    "R19": "0x00000000",
    "R20": "0x00000000",
    "R21": "0x00000000",
    "R22": "0x00000000",
    "R23": "0x00000000",
    "R24": "0x00206c10",
    "R25": "0x00df93ef",
    "R26": "0x80014944",
    "R27": "0xa0000a8c",
    "R28": "0xa0010ff0",
    "R29": "0x803ffe98",
    "R30": "0x803fff00",
    "R31": "0x800102f0",
    "LO": "0x0000003c",
    "HI": "0x00001a68",
    "PC": "0x80000080",
    "STATUS": "0x40000404",
    "BADVADDR": "0x00000000",
    "CAUSE": "0x30000400",
    "F0": "0x00000000",
    "F1": "0x00000000",
    "F2": "0x00000000",
    "F3": "0x00000000",
    "F4": "0x00000000",
    "F5": "0x00000000",
    "F6": "0x00000000",
    "F7": "0x00000000",
    "F8": "0x00000000",
    "F9": "0x00000000",
    "F10": "0x00000000",
    "F11": "0x00000000",
    "F12": "0x00000000",
    "F13": "0x00000000",
    "F14": "0x00000000",
    "F15": "0x00000000",
    "F16": "0x00000000",
    "F17": "0x00000000",
    "F18": "0x00000000",
    "F19": "0x00000000",
    "F20": "0x00000000",
    "F21": "0x00000000",
    "F22": "0x00000000",
    "F23": "0x00000000",
    "F24": "0x00000000",
    "F25": "0x00000000",
    "F26": "0x00000000",
    "F27": "0x00000000",
    "F28": "0x00000000",
    "F29": "0x00000000",
    "F30": "0x00000000",
    "F31": "0x00000000",
    "FCSR": "0x00000000",
    "FIR": "0x00000000"
  },
  "instruction": {
    "address": "80000080",
    "bytes": "3C1AA000",
    "text": "lui     k0,0xa000 ; 0xa0000800",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["80000084: 275A0800 addiu   k0,k0,0x800", "80000088: 03400008 jr      k0", "8000008C: 00000000 nop", "80000090: 00000000 nop", "80000094: 00000000 nop", "80000098: 00000000 nop", "8000009C: 00000000 nop"],
  "errorlog": "<volatile>",
  "watches": [
    {
      "ref": "0x80265B2C",
      "cpu": ":maincpu",
      "state": "armed",
      "reading": {"available": true, "value": 8192000, "raw_hex": "00007d00"}
    }
  ],
  "omitted": ["addr", "by", "condition", "entry", "fmt", "length", "mode"],
  "how": "<volatile>",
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

**21. `read_memory`**: OK barrage read: the barrage left player 1 full: 125.0 of 125.0 at 0x80264af4

<details><summary>call and reply</summary>

```json
{
  "ref": "0x80264AF4",
  "length": 4
}
```

```json
{
  "summary": "read_memory 0x80264AF4: 4 bytes at 0x80264af4: 00007d00",
  "status": "ok",
  "ref": "0x80264AF4",
  "addr": "0x80264af4",
  "length": 4,
  "hex": "00007d00",
  "cpu": ":maincpu",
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

**22. `run_for`**: OK jab: the jab landed: 125.0 to 107.0, 18 points, written by 0x800141f8

<details><summary>call and reply</summary>

```json
{
  "frames": 1500,
  "seconds": 300
}
```

```json
{
  "summary": "run_for 1500 frames: OTHER_STOP, frame 1850 to 2039",
  "status": "ok",
  "verdict": "OTHER_STOP",
  "frame_before": 1850,
  "frame_after": 2039,
  "emulated_before_s": 30.939675,
  "emulated_after_s": 34.094549,
  "cycles": 53425902,
  "polls": 189,
  "cause": "watch 0x80265B2C: 0x80265b2c written by pc 0x800141f8",
  "stop_seq": 24,
  "pc": "0x800284d8",
  "cpu": ":maincpu",
  "frame": 2039,
  "regs": {
    "R0": "0x00000000",
    "R1": "0x00000020",
    "R2": "0x00120000",
    "R3": "0x006b0000",
    "R4": "0x00000012",
    "R5": "0x80265958",
    "R6": "0x00000000",
    "R7": "0x80140140",
    "R8": "0x00000001",
    "R9": "0x00000004",
    "R10": "0x00000002",
    "R11": "0x00000016",
    "R12": "0x00000020",
    "R13": "0x0478c000",
    "R14": "0x00000037",
    "R15": "0x00000394",
    "R16": "0x80265958",
    "R17": "0x00000012",
    "R18": "0x80140140",
    "R19": "0x80264920",
    "R20": "0x00000001",
    "R21": "0x80264920",
    "R22": "0x80265958",
    "R23": "0x00000001",
    "R24": "0x00000001",
    "R25": "0xfffffe7f",
    "R26": "0x80014944",
    "R27": "0xa0000a8c",
    "R28": "0xa0010ff0",
    "R29": "0x803ffe08",
    "R30": "0x803fff00",
    "R31": "0x800141fc",
    "LO": "0xc62da128",
    "HI": "0x00000002",
    "PC": "0x800284d8",
    "STATUS": "0x40000401",
    "BADVADDR": "0x00000000",
    "CAUSE": "0x00000000",
    "F0": "0x00000000",
    "F1": "0x00000000",
    "F2": "0x00000000",
    "F3": "0x00000000",
    "F4": "0x00000000",
    "F5": "0x00000000",
    "F6": "0x00000000",
    "F7": "0x00000000",
    "F8": "0x00000000",
    "F9": "0x00000000",
    "F10": "0x00000000",
    "F11": "0x00000000",
    "F12": "0x00000000",
    "F13": "0x00000000",
    "F14": "0x00000000",
    "F15": "0x00000000",
    "F16": "0x00000000",
    "F17": "0x00000000",
    "F18": "0x00000000",
    "F19": "0x00000000",
    "F20": "0x00000000",
    "F21": "0x00000000",
    "F22": "0x00000000",
    "F23": "0x00000000",
    "F24": "0x00000000",
    "F25": "0x00000000",
    "F26": "0x00000000",
    "F27": "0x00000000",
    "F28": "0x00000000",
    "F29": "0x00000000",
    "F30": "0x00000000",
    "F31": "0x00000000",
    "FCSR": "0x00000000",
    "FIR": "0x00000000"
  },
  "instruction": {
    "address": "800284D8",
    "bytes": "27BDFFE0",
    "text": "addiu   sp,sp,-0x20",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["800284DC: AFB00010 sw      s0,0x10(sp)", "800284E0: 00808025 or      s0,a0,zero", "800284E4: AFB20018 sw      s2,0x18(sp)", "800284E8: AFB10014 sw      s1,0x14(sp)", "800284EC: 00E08825 or      s1,a3,zero", "800284F0: 00C09025 or      s2,a2,zero", "800284F4: 24040002 li      a0,2"],
  "errorlog": "<volatile>",
  "watches": [
    {
      "ref": "0x80265B2C",
      "cpu": ":maincpu",
      "state": "armed",
      "reading": {"available": true, "value": 7012352, "raw_hex": "00006b00"}
    }
  ],
  "omitted": ["addr", "by", "condition", "entry", "fmt", "length", "mode"],
  "how": "<volatile>",
  "watch_hit": {
    "ref": "0x80265B2C",
    "addr": "0x80265b2c",
    "cpu": ":maincpu",
    "index": 2,
    "condition": "wpdata!=0x7D0000",
    "writes_total": 1,
    "truncated": false,
    "writer_pc": "0x800141f8",
    "writes": [
      {"wrote": "0x006b0000", "to": "0x80265b2c", "pc": "0x800141f8"}
    ],
    "values_from": "memory",
    "before": 8192000,
    "after": 7012352,
    "lines": ["Stopped at watchpoint 2 writing 006B0000 to 80265B2C (PC=800141F8)"]
  },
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

**23. `declaration_clear`**: OK unwatch jab: the touch watch cleared

<details><summary>call and reply</summary>

```json
{
  "kind": "watch",
  "ref": "0x80265B2C"
}
```

```json
{
  "summary": "declaration_clear watch 0x80265B2C: 1 cleared, 1 disarmed",
  "status": "ok",
  "declarations_cleared": 1,
  "disarmed": ["2 @ 80265B2C-80265B2F write if wpdata!=0x7D0000"],
  "while_running": false,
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

**24. `write`**: OK ko write: player 2's health set to zero at 0x80265b2c, read back through the program

<details><summary>call and reply</summary>

```json
{
  "ref": "0x80265B2C",
  "data_hex": "00000000"
}
```

```json
{
  "summary": "write 0x80265B2C: 4 bytes, verified True",
  "status": "ok",
  "ref": "0x80265B2C",
  "addr": "0x80265b2c",
  "bytes_written": 4,
  "readback": "00000000",
  "verified": true,
  "cpu": ":maincpu",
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

**25. `run_for`**: OK ko: the game's clamp ends the round, 90 frames

<details><summary>call and reply</summary>

```json
{
  "frames": 90,
  "seconds": 300
}
```

```json
{
  "summary": "run_for 90 frames: ELAPSED, frame 2039 to 2129",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 2039,
  "frame_after": 2129,
  "emulated_before_s": 34.098831,
  "emulated_after_s": 35.603191,
  "cycles": 25475437,
  "polls": 91,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 25,
  "pc": "0x80000080",
  "cpu": ":maincpu",
  "frame": 2129,
  "regs": {
    "R0": "0x00000000",
    "R1": "0x00000001",
    "R2": "0x00000043",
    "R3": "0x000006e3",
    "R4": "0x560428ef",
    "R5": "0x1f801814",
    "R6": "0x8025780c",
    "R7": "0x00000056",
    "R8": "0xdca59f00",
    "R9": "0x00dca59f",
    "R10": "0x00235a60",
    "R11": "0x80062d8c",
    "R12": "0x062d8c00",
    "R13": "0x00062d8c",
    "R14": "0x000006e3",
    "R15": "0x000006e3",
    "R16": "0x00000001",
    "R17": "0x80206b70",
    "R18": "0x80206be0",
    "R19": "0x00000000",
    "R20": "0x00000000",
    "R21": "0x00000000",
    "R22": "0x00000000",
    "R23": "0x00000000",
    "R24": "0x00235a60",
    "R25": "0x00dca59f",
    "R26": "0x80014944",
    "R27": "0xa0000a8c",
    "R28": "0xa0010ff0",
    "R29": "0x803ffe98",
    "R30": "0x803fff00",
    "R31": "0x800102f0",
    "LO": "0x0000004d",
    "HI": "0x000005f4",
    "PC": "0x80000080",
    "STATUS": "0x40000404",
    "BADVADDR": "0x00000000",
    "CAUSE": "0x00000400",
    "F0": "0x00000000",
    "F1": "0x00000000",
    "F2": "0x00000000",
    "F3": "0x00000000",
    "F4": "0x00000000",
    "F5": "0x00000000",
    "F6": "0x00000000",
    "F7": "0x00000000",
    "F8": "0x00000000",
    "F9": "0x00000000",
    "F10": "0x00000000",
    "F11": "0x00000000",
    "F12": "0x00000000",
    "F13": "0x00000000",
    "F14": "0x00000000",
    "F15": "0x00000000",
    "F16": "0x00000000",
    "F17": "0x00000000",
    "F18": "0x00000000",
    "F19": "0x00000000",
    "F20": "0x00000000",
    "F21": "0x00000000",
    "F22": "0x00000000",
    "F23": "0x00000000",
    "F24": "0x00000000",
    "F25": "0x00000000",
    "F26": "0x00000000",
    "F27": "0x00000000",
    "F28": "0x00000000",
    "F29": "0x00000000",
    "F30": "0x00000000",
    "F31": "0x00000000",
    "FCSR": "0x00000000",
    "FIR": "0x00000000"
  },
  "instruction": {
    "address": "80000080",
    "bytes": "3C1AA000",
    "text": "lui     k0,0xa000 ; 0xa0000800",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["80000084: 275A0800 addiu   k0,k0,0x800", "80000088: 03400008 jr      k0", "8000008C: 00000000 nop", "80000090: 00000000 nop", "80000094: 00000000 nop", "80000098: 00000000 nop", "8000009C: 00000000 nop"],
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

**26. `read_memory`**: OK ko read: the round ends with player 2 at zero: 0.0 of 125.0 at 0x80265b2c

<details><summary>call and reply</summary>

```json
{
  "ref": "0x80265B2C",
  "length": 4
}
```

```json
{
  "summary": "read_memory 0x80265B2C: 4 bytes at 0x80265b2c: 00000000",
  "status": "ok",
  "ref": "0x80265B2C",
  "addr": "0x80265b2c",
  "length": 4,
  "hex": "00000000",
  "cpu": ":maincpu",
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

**27. `screen_view`**: OK screen: PERFECT, 512x240

<details><summary>call and reply</summary>

```json
{
  "mode": "render",
  "dest": "/private/tmp/tekken-deliver2.kgjrDl/screen.png",
  "scale": 2,
  "attach": false
}
```

```json
{
  "summary": "screen_view render :screen frame 2129 from colours; 1024x480 PNG x2, not inlined",
  "status": "ok",
  "mode": "render",
  "screen": ":screen",
  "width": 512,
  "height": 240,
  "frame_screen": 2129,
  "palette": {"available": false, "why": "the screen is direct colour: no palette device draws it"},
  "entries": 0,
  "screen_indexed": false,
  "crop": [0, 0, 512, 240],
  "image": {
    "path": "/private/tmp/tekken-deliver2.kgjrDl/screen.png",
    "bytes": "<volatile>",
    "sha256": "<volatile>",
    "width": 1024,
    "height": 480,
    "scale": 2,
    "indexed": false,
    "inline": false,
    "not_inlined": "attach=false"
  },
  "evaluated_by": "one step",
  "lines_ahead": 0,
  "thread_errors": 0,
  "console_reruns": 0,
  "call": "MAME_MCP_LUA_END#13",
  "pc_before": "0x80000080",
  "cause": "screen_view: one step",
  "stop_seq": 26,
  "pc": "0x80000084",
  "cpu": ":maincpu",
  "frame": 2129,
  "regs": {
    "R0": "0x00000000",
    "R1": "0x00000001",
    "R2": "0x00000043",
    "R3": "0x000006e3",
    "R4": "0x560428ef",
    "R5": "0x1f801814",
    "R6": "0x8025780c",
    "R7": "0x00000056",
    "R8": "0xdca59f00",
    "R9": "0x00dca59f",
    "R10": "0x00235a60",
    "R11": "0x80062d8c",
    "R12": "0x062d8c00",
    "R13": "0x00062d8c",
    "R14": "0x000006e3",
    "R15": "0x000006e3",
    "R16": "0x00000001",
    "R17": "0x80206b70",
    "R18": "0x80206be0",
    "R19": "0x00000000",
    "R20": "0x00000000",
    "R21": "0x00000000",
    "R22": "0x00000000",
    "R23": "0x00000000",
    "R24": "0x00235a60",
    "R25": "0x00dca59f",
    "R26": "0xa0000000",
    "R27": "0xa0000a8c",
    "R28": "0xa0010ff0",
    "R29": "0x803ffe98",
    "R30": "0x803fff00",
    "R31": "0x800102f0",
    "LO": "0x0000004d",
    "HI": "0x000005f4",
    "PC": "0x80000084",
    "STATUS": "0x40000404",
    "BADVADDR": "0x00000000",
    "CAUSE": "0x00000400",
    "F0": "0x00000000",
    "F1": "0x00000000",
    "F2": "0x00000000",
    "F3": "0x00000000",
    "F4": "0x00000000",
    "F5": "0x00000000",
    "F6": "0x00000000",
    "F7": "0x00000000",
    "F8": "0x00000000",
    "F9": "0x00000000",
    "F10": "0x00000000",
    "F11": "0x00000000",
    "F12": "0x00000000",
    "F13": "0x00000000",
    "F14": "0x00000000",
    "F15": "0x00000000",
    "F16": "0x00000000",
    "F17": "0x00000000",
    "F18": "0x00000000",
    "F19": "0x00000000",
    "F20": "0x00000000",
    "F21": "0x00000000",
    "F22": "0x00000000",
    "F23": "0x00000000",
    "F24": "0x00000000",
    "F25": "0x00000000",
    "F26": "0x00000000",
    "F27": "0x00000000",
    "F28": "0x00000000",
    "F29": "0x00000000",
    "F30": "0x00000000",
    "F31": "0x00000000",
    "FCSR": "0x00000000",
    "FIR": "0x00000000"
  },
  "instruction": {
    "address": "80000084",
    "bytes": "275A0800",
    "text": "addiu   k0,k0,0x800",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["80000088: 03400008 jr      k0", "8000008C: 00000000 nop", "80000090: 00000000 nop", "80000094: 00000000 nop", "80000098: 00000000 nop", "8000009C: 00000000 nop", "800000A0: 3C08A000 lui     t0,0xa000 ; 0xa00005c4"],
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

**28. `state_write`**: OK match load: the match loaded back at frame 1370, before the barrage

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
  "name": "match",
  "path": "/private/tmp/tekken-deliver2.kgjrDl/tekken-states/sta/tekken/match.sta",
  "rom_check": "OK",
  "verified": true,
  "saved": {"frame": 1370, "pc": "0x80000080"},
  "output": "State load attempted.  Please refer to window message popup for results.",
  "mark": "<volatile>",
  "cause": "stateload match",
  "stop_seq": 27,
  "pc": "0x80000080",
  "cpu": ":maincpu",
  "frame": 1370,
  "regs": {
    "R0": "0x00000000",
    "R1": "0x00000001",
    "R2": "0x00000043",
    "R3": "0x000003ec",
    "R4": "0x560428ef",
    "R5": "0x1f801814",
    "R6": "0x802289bc",
    "R7": "0x00000000",
    "R8": "0xdf93ef00",
    "R9": "0x00df93ef",
    "R10": "0x00206c10",
    "R11": "0x8002e58c",
    "R12": "0x02e58c00",
    "R13": "0x0002e58c",
    "R14": "0x000003ec",
    "R15": "0x000003ec",
    "R16": "0x00000001",
    "R17": "0x80206b70",
    "R18": "0x80206be0",
    "R19": "0x00000000",
    "R20": "0x00000000",
    "R21": "0x00000000",
    "R22": "0x00000000",
    "R23": "0x00000000",
    "R24": "0x00206c10",
    "R25": "0x00df93ef",
    "R26": "0x80014944",
    "R27": "0xa0000a8c",
    "R28": "0xa0010ff0",
    "R29": "0x803ffe98",
    "R30": "0x803fff00",
    "R31": "0x800102f0",
    "LO": "0xfffffffe",
    "HI": "0xffffffff",
    "PC": "0x80000080",
    "STATUS": "0x40000404",
    "BADVADDR": "0x00000000",
    "CAUSE": "0x00000400",
    "F0": "0x00000000",
    "F1": "0x00000000",
    "F2": "0x00000000",
    "F3": "0x00000000",
    "F4": "0x00000000",
    "F5": "0x00000000",
    "F6": "0x00000000",
    "F7": "0x00000000",
    "F8": "0x00000000",
    "F9": "0x00000000",
    "F10": "0x00000000",
    "F11": "0x00000000",
    "F12": "0x00000000",
    "F13": "0x00000000",
    "F14": "0x00000000",
    "F15": "0x00000000",
    "F16": "0x00000000",
    "F17": "0x00000000",
    "F18": "0x00000000",
    "F19": "0x00000000",
    "F20": "0x00000000",
    "F21": "0x00000000",
    "F22": "0x00000000",
    "F23": "0x00000000",
    "F24": "0x00000000",
    "F25": "0x00000000",
    "F26": "0x00000000",
    "F27": "0x00000000",
    "F28": "0x00000000",
    "F29": "0x00000000",
    "F30": "0x00000000",
    "F31": "0x00000000",
    "FCSR": "0x00000000",
    "FIR": "0x00000000"
  },
  "instruction": {
    "address": "80000080",
    "bytes": "<volatile>",
    "text": "lui     k0,0xa000 ; 0xa0000800",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["80000084: 275A0800 addiu   k0,k0,0x800", "80000088: 03400008 jr      k0", "8000008C: 00000000 nop", "80000090: 00000000 nop", "80000094: 00000000 nop", "80000098: 00000000 nop", "8000009C: 00000000 nop"],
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

**29. `perform`**: OK film arm: the controller armed, with the write tap that turns the jab's damage into zero, its first jab at frame 480

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {
      "op": "lua",
      "script": "if _G._mame_mcp_tekken_tap~=nil then _G._mame_mcp_tekken_tap:remove() _G._mame_mcp_tekken_tap=nil end if _G._mame_mcp_tekken~=nil then _G._mame_mcp_tekken:remove() _G._mame_mcp_tekken=nil end local sp=manager.machine.devices[\":maincpu\"].spaces[\"program\"] local punch=manager.machine.ioport.ports[\":PLAYER1\"].fields[\"P1 Button 1\"] local P1=2149993204 local P2=2149997356 local FULL=8192000 local s=nil for _,x in pairs(manager.machine.screens) do s=x break end local start=nil local nextpunch=480 local held=nil local done=false _G._mame_mcp_tekken=emu.register_frame_done(function() sp:write_u32(P1,FULL) local fr=s and s:frame_number() or -1 if start==nil then start=fr end local t=fr-start if not done and t>=480 then if t>=nextpunch then punch:set_value(1) held=t+4 nextpunch=t+16 end if held~=nil and t>=held then punch:clear_value() held=nil end end end) _G._mame_mcp_tekken_tap=sp:install_write_tap(P2,P2+3,\"p2health\",function(offset,data,mask) if data~=FULL and data~=0 then done=true return 0 end return data end) print(\"the fight armed: player 1 holds its health and the jab is the knockout\")",
      "seconds": 300
    }
  ],
  "settle_seconds": 300,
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
        "summary": "lua: 71 chars back, pc 0x80000084 after one step",
        "status": "ok",
        "script_chars": 1101,
        "evaluated_by": "one step",
        "lines_ahead": 0,
        "call": "MAME_MCP_LUA_END#14",
        "pc_before": "0x80000080",
        "thread_errors": 0,
        "console_reruns": 0,
        "output": "the fight armed: player 1 holds its health and the jab is the knockout\n",
        "clipped": false,
        "cause": "lua: one step",
        "stop_seq": 28,
        "pc": "0x80000084",
        "cpu": ":maincpu",
        "frame": 1370,
        "regs": {
          "R0": "0x00000000",
          "R1": "0x00000001",
          "R2": "0x00000043",
          "R3": "0x000003ec",
          "R4": "0x560428ef",
          "R5": "0x1f801814",
          "R6": "0x802289bc",
          "R7": "0x00000000",
          "R8": "0xdf93ef00",
          "R9": "0x00df93ef",
          "R10": "0x00206c10",
          "R11": "0x8002e58c",
          "R12": "0x02e58c00",
          "R13": "0x0002e58c",
          "R14": "0x000003ec",
          "R15": "0x000003ec",
          "R16": "0x00000001",
          "R17": "0x80206b70",
          "R18": "0x80206be0",
          "R19": "0x00000000",
          "R20": "0x00000000",
          "R21": "0x00000000",
          "R22": "0x00000000",
          "R23": "0x00000000",
          "R24": "0x00206c10",
          "R25": "0x00df93ef",
          "R26": "0xa0000000",
          "R27": "0xa0000a8c",
          "R28": "0xa0010ff0",
          "R29": "0x803ffe98",
          "R30": "0x803fff00",
          "R31": "0x800102f0",
          "LO": "0xfffffffe",
          "HI": "0xffffffff",
          "PC": "0x80000084",
          "STATUS": "0x40000404",
          "BADVADDR": "0x00000000",
          "CAUSE": "0x00000400",
          "F0": "0x00000000",
          "F1": "0x00000000",
          "F2": "0x00000000",
          "F3": "0x00000000",
          "F4": "0x00000000",
          "F5": "0x00000000",
          "F6": "0x00000000",
          "F7": "0x00000000",
          "F8": "0x00000000",
          "F9": "0x00000000",
          "F10": "0x00000000",
          "F11": "0x00000000",
          "F12": "0x00000000",
          "F13": "0x00000000",
          "F14": "0x00000000",
          "F15": "0x00000000",
          "F16": "0x00000000",
          "F17": "0x00000000",
          "F18": "0x00000000",
          "F19": "0x00000000",
          "F20": "0x00000000",
          "F21": "0x00000000",
          "F22": "0x00000000",
          "F23": "0x00000000",
          "F24": "0x00000000",
          "F25": "0x00000000",
          "F26": "0x00000000",
          "F27": "0x00000000",
          "F28": "0x00000000",
          "F29": "0x00000000",
          "F30": "0x00000000",
          "F31": "0x00000000",
          "FCSR": "0x00000000",
          "FIR": "0x00000000"
        },
        "instruction": {
          "address": "80000084",
          "bytes": "275A0800",
          "text": "addiu   k0,k0,0x800",
          "symbol": {"available": false, "why": "no symbol table places this address"},
          "delta": {"available": false, "why": "no symbol table places this address"}
        },
        "following": ["80000088: 03400008 jr      k0", "8000008C: 00000000 nop", "80000090: 00000000 nop", "80000094: 00000000 nop", "80000098: 00000000 nop", "8000009C: 00000000 nop", "800000A0: 3C08A000 lui     t0,0xa000 ; 0xa00005c4"],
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
      "frame_before": 1370,
      "frame_after": 1370
    }
  ],
  "steps_total": 1,
  "truncated": false,
  "ran_path": "<volatile>",
  "replies_path": "<volatile>",
  "stops": {
    "stop_seq_first": 28,
    "stop_seq_last": 28,
    "surveyed": 1,
    "by_cause": {"lua: one step": 1},
    "unaccounted": 0
  },
  "steps_completed": 1,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "visible_cpu": ":maincpu",
  "visible_cpu_kept": {"before": ":maincpu", "after": ":maincpu", "restored": false},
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

**30. `watch_add`**: OK bar tally: a count watch at 0x80264af4, 4 bytes

<details><summary>call and reply</summary>

```json
{
  "ref": "0x80264AF4",
  "mode": "count",
  "length": 4,
  "fmt": "u32"
}
```

```json
{
  "summary": "watch_add 0x80264AF4: count watch pending at 0x80264af4, 4 bytes",
  "status": "ok",
  "ref": "0x80264AF4",
  "by": "address",
  "mode": "count",
  "length": 4,
  "fmt": "u32",
  "cpu": ":maincpu",
  "while_running": false,
  "addr": "0x80264af4",
  "stored": true,
  "armed": false,
  "state": "pending",
  "write_maps_to": "memory@80000000",
  "read_maps_to": "memory@80000000",
  "tally_id": "80264af4_4",
  "installed": false,
  "pending": true,
  "lines_ahead": 0,
  "call": "MAME_MCP_LUA_END#15",
  "note": "the tap is installed when the console next reads a line (a step, the next frame emulated, or a debugger command on a stub that refreshes after one) and counts from there; the survey of the stop after that reads it back",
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

**31. `record`**: OK film: recorded 780 frames in /private/tmp/tekken-deliver2.kgjrDl/film.avi

<details><summary>call and reply</summary>

```json
{
  "frames": 780,
  "dest": "/private/tmp/tekken-deliver2.kgjrDl/film.avi",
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
  "lines_ahead": 1,
  "drain_steps": 1,
  "thread_errors": 0,
  "console_reruns": 0,
  "path": "/private/tmp/tekken-deliver2.kgjrDl/film.avi",
  "frames": 780,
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
  "watches": "<volatile>",
  "omitted": ["addr", "by", "fmt", "frame_as_of", "install_resent", "installed", "length", "mode", "overflow_pcs", "overflow_values", "pending", "superseded", "tally_id", "values", "values_total", "writers", "writers_total"],
  "how": "<volatile>",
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

**32. `read_memory`**: OK after: the film ends with player 2 knocked out: 0.0 of 125.0 at 0x80265b2c

<details><summary>call and reply</summary>

```json
{
  "ref": "0x80265B2C",
  "length": 4
}
```

```json
{
  "summary": "read_memory 0x80265B2C: 4 bytes at 0x80265b2c: 00000000",
  "status": "ok",
  "ref": "0x80265B2C",
  "addr": "0x80265b2c",
  "length": 4,
  "hex": "00000000",
  "cpu": ":maincpu",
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

**33. `declaration_list`**: OK barrage tally: the game wrote player 1 2 damaged values (100.0 x1, 105.0 x3), each restored to 125.0 by the controller

<details><summary>call and reply</summary>

```json
{
  "kind": "watch"
}
```

```json
{
  "summary": "declaration_list watch: 1 watch (1 armed)",
  "status": "ok",
  "watches": [
    {
      "ref": "0x80264AF4",
      "by": "address",
      "cpu": ":maincpu",
      "created_at": "<volatile>",
      "origin": "<volatile>",
      "inherited": false,
      "age_s": "<volatile>",
      "mode": "count",
      "length": 4,
      "fmt": "u32",
      "tally_id": "80264af4_4",
      "addr": "0x80264af4",
      "installed": true,
      "pending": false,
      "install_resent": 0,
      "state": "tallied",
      "frame_as_of": 2153,
      "superseded": false,
      "total": 9430,
      "callback_errors": {
        "count": 0,
        "first": {"available": false, "why": "no callback raised"}
      },
      "values": [
        {"at": "0x80264af4", "raw_hex": "00007d00", "count": 9426, "value": 8192000},
        {"at": "0x80264af4", "raw_hex": "00006900", "count": 3, "value": 6881280},
        {"at": "0x80264af4", "raw_hex": "00006400", "count": 1, "value": 6553600}
      ],
      "values_total": 3,
      "overflow_values": 0,
      "writers": [
        {"pc": "0x80000080", "count": 6284},
        {"pc": "0x8004b5d4", "count": 692},
        {"pc": "0x8004b5c8", "count": 660},
        {"pc": "0x8004b5c4", "count": 620},
        {"pc": "0x8004b5d0", "count": 596},
        {"pc": "0x8004b5cc", "count": 564},
        {"pc": "0x80000088", "count": 10},
        {"pc": "0x800141f8", "count": 4}
      ],
      "writers_total": 8,
      "overflow_pcs": 0
    }
  ],
  "cpu": {"available": false, "why": "no cpu was named, so the rows are every cpu's"},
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

**34. `state_write`**: OK match reload: the match loaded back at frame 1370, before the barrage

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
  "name": "match",
  "path": "/private/tmp/tekken-deliver2.kgjrDl/tekken-states/sta/tekken/match.sta",
  "rom_check": "OK",
  "verified": true,
  "saved": {"frame": 1370, "pc": "0x80000080"},
  "output": "State load attempted.  Please refer to window message popup for results.",
  "mark": "<volatile>",
  "taps_across": [
    {"ref": "0x80264AF4", "cpu": ":maincpu"}
  ],
  "cause": "stateload match",
  "stop_seq": 30,
  "pc": "0x80000080",
  "cpu": ":maincpu",
  "frame": 1370,
  "regs": {
    "R0": "0x00000000",
    "R1": "0x00000001",
    "R2": "0x00000043",
    "R3": "0x000003ec",
    "R4": "0x560428ef",
    "R5": "0x1f801814",
    "R6": "0x802289bc",
    "R7": "0x00000000",
    "R8": "0xdf93ef00",
    "R9": "0x00df93ef",
    "R10": "0x00206c10",
    "R11": "0x8002e58c",
    "R12": "0x02e58c00",
    "R13": "0x0002e58c",
    "R14": "0x000003ec",
    "R15": "0x000003ec",
    "R16": "0x00000001",
    "R17": "0x80206b70",
    "R18": "0x80206be0",
    "R19": "0x00000000",
    "R20": "0x00000000",
    "R21": "0x00000000",
    "R22": "0x00000000",
    "R23": "0x00000000",
    "R24": "0x00206c10",
    "R25": "0x00df93ef",
    "R26": "0x80014944",
    "R27": "0xa0000a8c",
    "R28": "0xa0010ff0",
    "R29": "0x803ffe98",
    "R30": "0x803fff00",
    "R31": "0x800102f0",
    "LO": "0xfffffffe",
    "HI": "0xffffffff",
    "PC": "0x80000080",
    "STATUS": "0x40000404",
    "BADVADDR": "0x00000000",
    "CAUSE": "0x00000400",
    "F0": "0x00000000",
    "F1": "0x00000000",
    "F2": "0x00000000",
    "F3": "0x00000000",
    "F4": "0x00000000",
    "F5": "0x00000000",
    "F6": "0x00000000",
    "F7": "0x00000000",
    "F8": "0x00000000",
    "F9": "0x00000000",
    "F10": "0x00000000",
    "F11": "0x00000000",
    "F12": "0x00000000",
    "F13": "0x00000000",
    "F14": "0x00000000",
    "F15": "0x00000000",
    "F16": "0x00000000",
    "F17": "0x00000000",
    "F18": "0x00000000",
    "F19": "0x00000000",
    "F20": "0x00000000",
    "F21": "0x00000000",
    "F22": "0x00000000",
    "F23": "0x00000000",
    "F24": "0x00000000",
    "F25": "0x00000000",
    "F26": "0x00000000",
    "F27": "0x00000000",
    "F28": "0x00000000",
    "F29": "0x00000000",
    "F30": "0x00000000",
    "F31": "0x00000000",
    "FCSR": "0x00000000",
    "FIR": "0x00000000"
  },
  "instruction": {
    "address": "80000080",
    "bytes": "<volatile>",
    "text": "lui     k0,0xa000 ; 0xa0000800",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["80000084: 275A0800 addiu   k0,k0,0x800", "80000088: 03400008 jr      k0", "8000008C: 00000000 nop", "80000090: 00000000 nop", "80000094: 00000000 nop", "80000098: 00000000 nop", "8000009C: 00000000 nop"],
  "errorlog": "<volatile>",
  "watches": [
    {
      "ref": "0x80264AF4",
      "cpu": ":maincpu",
      "across": [
        {"event": "stateload match", "frame_from": 2153}
      ],
      "state": "tallied",
      "total": 9434,
      "callback_errors": {
        "count": 0,
        "first": {"available": false, "why": "no callback raised"}
      },
      "since_last_stop": 14
    }
  ],
  "omitted": ["addr", "by", "fmt", "frame_as_of", "install_resent", "installed", "length", "mode", "overflow_pcs", "overflow_values", "pending", "superseded", "tally_id", "values", "values_total", "writers", "writers_total"],
  "how": "<volatile>",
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

**35. `perform`**: OK sound arm: the controller armed, with the write tap that turns the jab's damage into zero, its first jab at frame 480

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {
      "op": "lua",
      "script": "if _G._mame_mcp_tekken_tap~=nil then _G._mame_mcp_tekken_tap:remove() _G._mame_mcp_tekken_tap=nil end if _G._mame_mcp_tekken~=nil then _G._mame_mcp_tekken:remove() _G._mame_mcp_tekken=nil end local sp=manager.machine.devices[\":maincpu\"].spaces[\"program\"] local punch=manager.machine.ioport.ports[\":PLAYER1\"].fields[\"P1 Button 1\"] local P1=2149993204 local P2=2149997356 local FULL=8192000 local s=nil for _,x in pairs(manager.machine.screens) do s=x break end local start=nil local nextpunch=480 local held=nil local done=false _G._mame_mcp_tekken=emu.register_frame_done(function() sp:write_u32(P1,FULL) local fr=s and s:frame_number() or -1 if start==nil then start=fr end local t=fr-start if not done and t>=480 then if t>=nextpunch then punch:set_value(1) held=t+4 nextpunch=t+16 end if held~=nil and t>=held then punch:clear_value() held=nil end end end) _G._mame_mcp_tekken_tap=sp:install_write_tap(P2,P2+3,\"p2health\",function(offset,data,mask) if data~=FULL and data~=0 then done=true return 0 end return data end) print(\"the fight armed: player 1 holds its health and the jab is the knockout\")",
      "seconds": 300
    }
  ],
  "settle_seconds": 300,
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
        "summary": "lua: 71 chars back, pc 0x80000084 after one step",
        "status": "ok",
        "script_chars": 1101,
        "evaluated_by": "one step",
        "lines_ahead": 0,
        "call": "MAME_MCP_LUA_END#17",
        "pc_before": "0x80000080",
        "thread_errors": 0,
        "console_reruns": 0,
        "output": "the fight armed: player 1 holds its health and the jab is the knockout\n",
        "clipped": false,
        "cause": "lua: one step",
        "stop_seq": 31,
        "pc": "0x80000084",
        "cpu": ":maincpu",
        "frame": 1370,
        "regs": {
          "R0": "0x00000000",
          "R1": "0x00000001",
          "R2": "0x00000043",
          "R3": "0x000003ec",
          "R4": "0x560428ef",
          "R5": "0x1f801814",
          "R6": "0x802289bc",
          "R7": "0x00000000",
          "R8": "0xdf93ef00",
          "R9": "0x00df93ef",
          "R10": "0x00206c10",
          "R11": "0x8002e58c",
          "R12": "0x02e58c00",
          "R13": "0x0002e58c",
          "R14": "0x000003ec",
          "R15": "0x000003ec",
          "R16": "0x00000001",
          "R17": "0x80206b70",
          "R18": "0x80206be0",
          "R19": "0x00000000",
          "R20": "0x00000000",
          "R21": "0x00000000",
          "R22": "0x00000000",
          "R23": "0x00000000",
          "R24": "0x00206c10",
          "R25": "0x00df93ef",
          "R26": "0xa0000000",
          "R27": "0xa0000a8c",
          "R28": "0xa0010ff0",
          "R29": "0x803ffe98",
          "R30": "0x803fff00",
          "R31": "0x800102f0",
          "LO": "0xfffffffe",
          "HI": "0xffffffff",
          "PC": "0x80000084",
          "STATUS": "0x40000404",
          "BADVADDR": "0x00000000",
          "CAUSE": "0x00000400",
          "F0": "0x00000000",
          "F1": "0x00000000",
          "F2": "0x00000000",
          "F3": "0x00000000",
          "F4": "0x00000000",
          "F5": "0x00000000",
          "F6": "0x00000000",
          "F7": "0x00000000",
          "F8": "0x00000000",
          "F9": "0x00000000",
          "F10": "0x00000000",
          "F11": "0x00000000",
          "F12": "0x00000000",
          "F13": "0x00000000",
          "F14": "0x00000000",
          "F15": "0x00000000",
          "F16": "0x00000000",
          "F17": "0x00000000",
          "F18": "0x00000000",
          "F19": "0x00000000",
          "F20": "0x00000000",
          "F21": "0x00000000",
          "F22": "0x00000000",
          "F23": "0x00000000",
          "F24": "0x00000000",
          "F25": "0x00000000",
          "F26": "0x00000000",
          "F27": "0x00000000",
          "F28": "0x00000000",
          "F29": "0x00000000",
          "F30": "0x00000000",
          "F31": "0x00000000",
          "FCSR": "0x00000000",
          "FIR": "0x00000000"
        },
        "instruction": {
          "address": "80000084",
          "bytes": "275A0800",
          "text": "addiu   k0,k0,0x800",
          "symbol": {"available": false, "why": "no symbol table places this address"},
          "delta": {"available": false, "why": "no symbol table places this address"}
        },
        "following": ["80000088: 03400008 jr      k0", "8000008C: 00000000 nop", "80000090: 00000000 nop", "80000094: 00000000 nop", "80000098: 00000000 nop", "8000009C: 00000000 nop", "800000A0: 3C08A000 lui     t0,0xa000 ; 0xa00005c4"],
        "errorlog": "<volatile>",
        "watches": [
          {
            "ref": "0x80264AF4",
            "cpu": ":maincpu",
            "across": [
              {"event": "stateload match", "frame_from": 2153}
            ],
            "state": "tallied",
            "total": 9434,
            "callback_errors": {
              "count": 0,
              "first": {"available": false, "why": "no callback raised"}
            },
            "since_last_stop": 0
          }
        ],
        "omitted": ["addr", "by", "fmt", "frame_as_of", "install_resent", "installed", "length", "mode", "overflow_pcs", "overflow_values", "pending", "superseded", "tally_id", "values", "values_total", "writers", "writers_total"],
        "how": "<volatile>",
        "session": {
          "alive": true,
          "running": false,
          "altered": true,
          "note": "this session has been MODIFIED: what is measured here does not describe a normal run of the game",
          "omitted": ["altering_writes", "console"],
          "how": "<volatile>"
        }
      },
      "frame_before": 1370,
      "frame_after": 1370
    }
  ],
  "steps_total": 1,
  "truncated": false,
  "ran_path": "<volatile>",
  "replies_path": "<volatile>",
  "stops": {
    "stop_seq_first": 31,
    "stop_seq_last": 31,
    "surveyed": 1,
    "by_cause": {"lua: one step": 1},
    "unaccounted": 0
  },
  "steps_completed": 1,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "visible_cpu": ":maincpu",
  "visible_cpu_kept": {"before": ":maincpu", "after": ":maincpu", "restored": false},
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

**36. `audio_record`**: OK film sound: the match's sound, 625920 samples at 48000 Hz, frames 1371 to 2150, the film's own stretch

<details><summary>call and reply</summary>

```json
{
  "frames": 780,
  "dest": "/private/tmp/tekken-deliver2.kgjrDl/match-sound.wav",
  "seconds": 300
}
```

```json
{
  "summary": "audio_record: 625920 samples at 48000 Hz x 2 at /private/tmp/tekken-deliver2.kgjrDl/match-sound.wav",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 1370,
  "frame_after": 2154,
  "emulated_before_s": 22.91642,
  "emulated_after_s": 36.021069,
  "cycles": 221919364,
  "polls": 784,
  "lines_ahead": 0,
  "thread_errors": 0,
  "console_reruns": 0,
  "path": "<volatile>",
  "frames": 780,
  "began": true,
  "frame_begin": 1371,
  "recording_after": true,
  "ended": true,
  "bytes": 2503724,
  "channels": 2,
  "sample_rate_hz": 48000,
  "samples": 625920,
  "emulated_s": 13.037788,
  "sample_min": -7564,
  "sample_max": 7922,
  "frame_end": 2150,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 32,
  "pc": "0x80000080",
  "cpu": ":maincpu",
  "frame": 2154,
  "regs": {
    "R0": "0x00000000",
    "R1": "0x00000001",
    "R2": "0x00000043",
    "R3": "0x000006fc",
    "R4": "0x560428ef",
    "R5": "0x1f801814",
    "R6": "0x802289bc",
    "R7": "0x00000146",
    "R8": "0xdf93ef00",
    "R9": "0x00df93ef",
    "R10": "0x00206c10",
    "R11": "0x8002e58c",
    "R12": "0x02e58c00",
    "R13": "0x0002e58c",
    "R14": "0x000006fc",
    "R15": "0x000006fc",
    "R16": "0x00000001",
    "R17": "0x80206b70",
    "R18": "0x80206be0",
    "R19": "0x00000000",
    "R20": "0x00000000",
    "R21": "0x00000000",
    "R22": "0x00000000",
    "R23": "0x00000000",
    "R24": "0x00206c10",
    "R25": "0x00df93ef",
    "R26": "0x80014944",
    "R27": "0xa0000a8c",
    "R28": "0xa0010ff0",
    "R29": "0x803ffe98",
    "R30": "0x803fff00",
    "R31": "0x800102f0",
    "LO": "0x0000004d",
    "HI": "0x00000728",
    "PC": "0x80000080",
    "STATUS": "0x40000404",
    "BADVADDR": "0x00000000",
    "CAUSE": "0x00000400",
    "F0": "0x00000000",
    "F1": "0x00000000",
    "F2": "0x00000000",
    "F3": "0x00000000",
    "F4": "0x00000000",
    "F5": "0x00000000",
    "F6": "0x00000000",
    "F7": "0x00000000",
    "F8": "0x00000000",
    "F9": "0x00000000",
    "F10": "0x00000000",
    "F11": "0x00000000",
    "F12": "0x00000000",
    "F13": "0x00000000",
    "F14": "0x00000000",
    "F15": "0x00000000",
    "F16": "0x00000000",
    "F17": "0x00000000",
    "F18": "0x00000000",
    "F19": "0x00000000",
    "F20": "0x00000000",
    "F21": "0x00000000",
    "F22": "0x00000000",
    "F23": "0x00000000",
    "F24": "0x00000000",
    "F25": "0x00000000",
    "F26": "0x00000000",
    "F27": "0x00000000",
    "F28": "0x00000000",
    "F29": "0x00000000",
    "F30": "0x00000000",
    "F31": "0x00000000",
    "FCSR": "0x00000000",
    "FIR": "0x00000000"
  },
  "instruction": {
    "address": "80000080",
    "bytes": "3C1AA000",
    "text": "lui     k0,0xa000 ; 0xa0000800",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["80000084: 275A0800 addiu   k0,k0,0x800", "80000088: 03400008 jr      k0", "8000008C: 00000000 nop", "80000090: 00000000 nop", "80000094: 00000000 nop", "80000098: 00000000 nop", "8000009C: 00000000 nop"],
  "errorlog": "<volatile>",
  "watches": [
    {
      "ref": "0x80264AF4",
      "cpu": ":maincpu",
      "across": [
        {"event": "stateload match", "frame_from": 2153}
      ],
      "state": "tallied",
      "total": 9434,
      "callback_errors": {
        "count": 0,
        "first": {"available": false, "why": "no callback raised"}
      },
      "since_last_stop": 0
    }
  ],
  "omitted": ["addr", "by", "fmt", "frame_as_of", "install_resent", "installed", "length", "mode", "overflow_pcs", "overflow_values", "pending", "superseded", "tally_id", "values", "values_total", "writers", "writers_total"],
  "how": "<volatile>",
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
  "console_pending_before": 0,
  "console_drained": 0,
  "draft": ["start/tekken"],
  "session": {"alive": false, "running": false, "altered": false}
}
```

</details>
