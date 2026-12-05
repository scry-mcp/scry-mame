Every call of the run with its reply, in order: 21 calls. `<volatile>` stands for a value that changes from run to run, and `<host>` for one this host decides.

**1. `start`**: OK boot: gridlee on MAME 0.289 (unknown), rom_check OK, pc 0x0000f000

<details><summary>call and reply</summary>

```json
{
  "shared": true,
  "background": true,
  "display": "<host>",
  "system": "gridlee",
  "reference_rom": "./tmp/demos/gridlee/gridlee.ref",
  "reference_addr": "0xa000",
  "reference_base": "0xa000",
  "inipath": "./tmp/demos/gridlee/gridlee-ini",
  "state_dir": "./tmp/demos/gridlee/gridlee-states",
  "boot_seconds": 60,
  "rompath": "<host>"
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "system": "gridlee",
  "binary": "<volatile>",
  "binary_origin": "<volatile>",
  "version": "0.289 (unknown)",
  "pid": "<volatile>",
  "stub_port": "<volatile>",
  "scratch_dir": "<volatile>",
  "state_dir": "./tmp/demos/gridlee/gridlee-states",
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
  "registers": ["A", "B", "D", "X", "Y", "U", "PC", "S", "CC", "DP"],
  "pc": "0x0000f000",
  "frame": 0,
  "frame_symbol": "frame",
  "view": "native",
  "views": ["Screen 0 Standard (4:3)", "Screen 0 Pixel Aspect (16:15)", "Cocktail"],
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
    "cpus": 1,
    "spaces": 1,
    "address_map": 14,
    "regions": 3,
    "shares": 3,
    "screens": 1,
    "rom_files": 13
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
    "fingerprint": "97ce0328334c18e9",
    "rearm": {"rearmed": [], "stale": [], "unresolved": [], "unarmable": [], "evaluated": []},
    "comments": {"rearmed": [], "stale": [], "unresolved": [], "unarmable": []}
  },
  "recommended_release": "0.289",
  "window": "<volatile>",
  "kept": "1 saved for `promote`; start/gridlee: nothing this session read names its repository: promote(dry_run=true, root=<the repository>) lists what an approval would create",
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

**2. `run_for`**: OK attract: attract mode ran to frame 295, 6250000 cycles

<details><summary>call and reply</summary>

```json
{
  "milliseconds": 5000,
  "seconds": 300
}
```

```json
{
  "summary": "run_for 5000 ms: ELAPSED, frame 0 to 295",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 0,
  "frame_after": 295,
  "emulated_before_s": 3e-06,
  "emulated_after_s": 5.000003,
  "cycles": 6250000,
  "reads": "<volatile>",
  "cause": "the console's `gtime` stop",
  "stop_seq": 2,
  "pc": "0x0000a631",
  "cpu": ":maincpu",
  "frame": 295,
  "regs": {
    "A": "0x0a",
    "B": "0x4b",
    "D": "0x0a4b",
    "X": "0xc901",
    "Y": "0xf2e6",
    "U": "0xbef1",
    "PC": "0xa631",
    "S": "0x0800",
    "CC": "0xc4",
    "DP": "0x00"
  },
  "instruction": {
    "address": "A631",
    "bytes": "04B4",
    "text": "LSR    <$B4",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["A633: 24 FC    BCC    $A631", "A635: B7 93 80 STA    $9380", "A638: B6 97 00 LDA    $9700", "A63B: 43       COMA", "A63C: 85 20    BITA   #$20", "A63E: 27 03    BEQ    $A643", "A640: 7E F0 00 JMP    $F000", "A643: BD B5 2B JSR    $B52B", "A646: BD C5 67 JSR    $C567", "A649: B6 04 28 LDA    $0428", "A64C: 81 0C    CMPA   #$0C", "A64E: 24 51    BCC    $A6A1", "A650: B6 96 00 LDA    $9600"],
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

**3. `input`**: OK coin: a coin in

<details><summary>call and reply</summary>

```json
{
  "port": ":IN1",
  "field": "Coin 1",
  "frames": 4
}
```

```json
{
  "summary": "input :IN1 'Coin 1': held 4 frames, active True, released at frame 299",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 295,
  "frame_after": 300,
  "emulated_before_s": 5.001233,
  "emulated_after_s": 5.085713,
  "cycles": 105600,
  "polls": 6,
  "lines_ahead": 0,
  "thread_errors": 0,
  "console_reruns": 0,
  "route": "ioport",
  "port": ":IN1",
  "field": "Coin 1",
  "value": "0x00000001",
  "frames": 4,
  "name": "Coin 1",
  "player": 0,
  "mask": "0x00000001",
  "defvalue": "0x00000001",
  "port_before": "0x000000cf",
  "frame_set": 295,
  "released": true,
  "port_held": "0x000000ce",
  "frame_released": 299,
  "active": true,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 3,
  "pc": "0x0000fd80",
  "cpu": ":maincpu",
  "frame": 300,
  "regs": {
    "A": "0x00",
    "B": "0xfe",
    "D": "0x00fe",
    "X": "0x02db",
    "Y": "0xf2e6",
    "U": "0xbef1",
    "PC": "0xfd80",
    "S": "0x07f4",
    "CC": "0xd4",
    "DP": "0x00"
  },
  "instruction": {
    "address": "FD80",
    "bytes": "0CB2",
    "text": "INC    <$B2",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["FD82: 96 B2    LDA    <$B2", "FD84: 84 03    ANDA   #$03", "FD86: 26 04    BNE    $FD8C", "FD88: 0C B3    INC    <$B3", "FD8A: 0C B4    INC    <$B4", "FD8C: B6 03 BE LDA    $03BE", "FD8F: 26 28    BNE    $FDB9", "FD91: F6 95 01 LDB    $9501", "FD94: 1F 98    TFR    B,A", "FD96: D0 BD    SUBB   <$BD", "FD98: C4 0F    ANDB   #$0F", "FD9A: 85 10    BITA   #$10", "FD9C: 26 01    BNE    $FD9F", "FD9E: 50       NEGB", "FD9F: DB BF    ADDB   <$BF"],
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

**4. `run_for`**: OK after coin: ran to frame 419, 2500000 cycles

<details><summary>call and reply</summary>

```json
{
  "milliseconds": 2000,
  "seconds": 300
}
```

```json
{
  "summary": "run_for 2000 ms: ELAPSED, frame 300 to 419",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 300,
  "frame_after": 419,
  "emulated_before_s": 5.085713,
  "emulated_after_s": 7.085713,
  "cycles": 2500000,
  "reads": "<volatile>",
  "cause": "the console's `gtime` stop",
  "stop_seq": 4,
  "pc": "0x0000a7d5",
  "cpu": ":maincpu",
  "frame": 419,
  "regs": {
    "A": "0x00",
    "B": "0x00",
    "D": "0x0000",
    "X": "0x0150",
    "Y": "0x00e1",
    "U": "0x00e3",
    "PC": "0xa7d5",
    "S": "0x07fe",
    "CC": "0x84",
    "DP": "0x00"
  },
  "instruction": {
    "address": "A7D5",
    "bytes": "2406",
    "text": "BCC    $A7DD",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["A7D7: EC A4    LDD    ,Y", "A7D9: AF A4    STX    ,Y", "A7DB: ED C4    STD    ,U", "A7DD: 33 A4    LEAU   ,Y", "A7DF: 31 3E    LEAY   -$2,Y", "A7E1: 11 93 80 CMPU   <$80", "A7E4: 26 E6    BNE    $A7CC", "A7E6: DE 84    LDU    <$84", "A7E8: 31 5E    LEAY   -$2,U", "A7EA: DC 80    LDD    <$80", "A7EC: C3 00 02 ADDD   #$0002", "A7EF: DD 80    STD    <$80", "A7F1: 11 93 80 CMPU   <$80", "A7F4: 26 D6    BNE    $A7CC"],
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

**5. `input`**: OK player start: START pressed

<details><summary>call and reply</summary>

```json
{
  "port": ":IN1",
  "field": "1 Player Start",
  "frames": 4
}
```

```json
{
  "summary": "input :IN1 '1 Player Start': held 4 frames, active True, released at frame 423",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 419,
  "frame_after": 424,
  "emulated_before_s": 7.096336,
  "emulated_after_s": 7.180815,
  "cycles": 105599,
  "polls": 6,
  "lines_ahead": 0,
  "thread_errors": 0,
  "console_reruns": 0,
  "route": "ioport",
  "port": ":IN1",
  "field": "1 Player Start",
  "value": "0x00000001",
  "frames": 4,
  "name": "1 Player Start",
  "player": 0,
  "mask": "0x00000004",
  "defvalue": "0x00000004",
  "port_before": "0x000000cf",
  "frame_set": 419,
  "released": true,
  "port_held": "0x000000cb",
  "frame_released": 423,
  "active": true,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 5,
  "pc": "0x0000fd80",
  "cpu": ":maincpu",
  "frame": 424,
  "regs": {
    "A": "0xdd",
    "B": "0xdd",
    "D": "0xdddd",
    "X": "0x4748",
    "Y": "0x03ff",
    "U": "0x0433",
    "PC": "0xfd80",
    "S": "0x07f0",
    "CC": "0xd9",
    "DP": "0x00"
  },
  "instruction": {
    "address": "FD80",
    "bytes": "0CB2",
    "text": "INC    <$B2",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["FD82: 96 B2    LDA    <$B2", "FD84: 84 03    ANDA   #$03", "FD86: 26 04    BNE    $FD8C", "FD88: 0C B3    INC    <$B3", "FD8A: 0C B4    INC    <$B4", "FD8C: B6 03 BE LDA    $03BE", "FD8F: 26 28    BNE    $FDB9", "FD91: F6 95 01 LDB    $9501", "FD94: 1F 98    TFR    B,A", "FD96: D0 BD    SUBB   <$BD", "FD98: C4 0F    ANDB   #$0F", "FD9A: 85 10    BITA   #$10", "FD9C: 26 01    BNE    $FD9F", "FD9E: 50       NEGB", "FD9F: DB BF    ADDB   <$BF"],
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

**6. `run_for`**: OK ready: ran to frame 604, 3801602 cycles

<details><summary>call and reply</summary>

```json
{
  "frames": 180,
  "seconds": 300
}
```

```json
{
  "summary": "run_for 180 frames: ELAPSED, frame 424 to 604",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 424,
  "frame_after": 604,
  "emulated_before_s": 7.180815,
  "emulated_after_s": 10.222097,
  "cycles": 3801602,
  "polls": 180,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 6,
  "pc": "0x0000fd80",
  "cpu": ":maincpu",
  "frame": 604,
  "regs": {
    "A": "0x00",
    "B": "0x76",
    "D": "0x0076",
    "X": "0x0014",
    "Y": "0xf2e6",
    "U": "0x4071",
    "PC": "0xfd80",
    "S": "0x07f4",
    "CC": "0xd4",
    "DP": "0x00"
  },
  "instruction": {
    "address": "FD80",
    "bytes": "0CB2",
    "text": "INC    <$B2",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["FD82: 96 B2    LDA    <$B2", "FD84: 84 03    ANDA   #$03", "FD86: 26 04    BNE    $FD8C", "FD88: 0C B3    INC    <$B3", "FD8A: 0C B4    INC    <$B4", "FD8C: B6 03 BE LDA    $03BE", "FD8F: 26 28    BNE    $FDB9", "FD91: F6 95 01 LDB    $9501", "FD94: 1F 98    TFR    B,A", "FD96: D0 BD    SUBB   <$BD", "FD98: C4 0F    ANDB   #$0F", "FD9A: 85 10    BITA   #$10", "FD9C: 26 01    BNE    $FD9F", "FD9E: 50       NEGB", "FD9F: DB BF    ADDB   <$BF"],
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

**7. `input`**: OK fire: the fire button opens the round

<details><summary>call and reply</summary>

```json
{
  "port": ":IN0",
  "field": "P1 Button 1",
  "frames": 2
}
```

```json
{
  "summary": "input :IN0 'P1 Button 1': held 2 frames, active True, released at frame 606",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 604,
  "frame_after": 607,
  "emulated_before_s": 10.222097,
  "emulated_after_s": 10.272784,
  "cycles": 63359,
  "polls": 3,
  "lines_ahead": 0,
  "thread_errors": 0,
  "console_reruns": 0,
  "route": "ioport",
  "port": ":IN0",
  "field": "P1 Button 1",
  "value": "0x00000001",
  "frames": 2,
  "name": "P1 Button 1",
  "player": 0,
  "mask": "0x00000001",
  "defvalue": "0x00000001",
  "port_before": "0x000000ff",
  "frame_set": 604,
  "released": true,
  "port_held": "0x000000fe",
  "frame_released": 606,
  "active": true,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 7,
  "pc": "0x0000fd80",
  "cpu": ":maincpu",
  "frame": 607,
  "regs": {
    "A": "0x00",
    "B": "0x73",
    "D": "0x0073",
    "X": "0x0014",
    "Y": "0xf2e6",
    "U": "0x4071",
    "PC": "0xfd80",
    "S": "0x07f4",
    "CC": "0xd4",
    "DP": "0x00"
  },
  "instruction": {
    "address": "FD80",
    "bytes": "0CB2",
    "text": "INC    <$B2",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["FD82: 96 B2    LDA    <$B2", "FD84: 84 03    ANDA   #$03", "FD86: 26 04    BNE    $FD8C", "FD88: 0C B3    INC    <$B3", "FD8A: 0C B4    INC    <$B4", "FD8C: B6 03 BE LDA    $03BE", "FD8F: 26 28    BNE    $FDB9", "FD91: F6 95 01 LDB    $9501", "FD94: 1F 98    TFR    B,A", "FD96: D0 BD    SUBB   <$BD", "FD98: C4 0F    ANDB   #$0F", "FD9A: 85 10    BITA   #$10", "FD9C: 26 01    BNE    $FD9F", "FD9E: 50       NEGB", "FD9F: DB BF    ADDB   <$BF"],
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

**8. `run_for`**: OK level: ran to frame 757, 3168001 cycles

<details><summary>call and reply</summary>

```json
{
  "frames": 150,
  "seconds": 300
}
```

```json
{
  "summary": "run_for 150 frames: ELAPSED, frame 607 to 757",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 607,
  "frame_after": 757,
  "emulated_before_s": 10.272784,
  "emulated_after_s": 12.807185,
  "cycles": 3168001,
  "polls": 150,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 8,
  "pc": "0x0000fd80",
  "cpu": ":maincpu",
  "frame": 757,
  "regs": {
    "A": "0x00",
    "B": "0x00",
    "D": "0x0000",
    "X": "0x0204",
    "Y": "0x00f1",
    "U": "0x0080",
    "PC": "0xfd80",
    "S": "0x07f4",
    "CC": "0xf4",
    "DP": "0x00"
  },
  "instruction": {
    "address": "FD80",
    "bytes": "0CB2",
    "text": "INC    <$B2",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["FD82: 96 B2    LDA    <$B2", "FD84: 84 03    ANDA   #$03", "FD86: 26 04    BNE    $FD8C", "FD88: 0C B3    INC    <$B3", "FD8A: 0C B4    INC    <$B4", "FD8C: B6 03 BE LDA    $03BE", "FD8F: 26 28    BNE    $FDB9", "FD91: F6 95 01 LDB    $9501", "FD94: 1F 98    TFR    B,A", "FD96: D0 BD    SUBB   <$BD", "FD98: C4 0F    ANDB   #$0F", "FD9A: 85 10    BITA   #$10", "FD9C: 26 01    BNE    $FD9F", "FD9E: 50       NEGB", "FD9F: DB BF    ADDB   <$BF"],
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

**9. `read_memory`**: OK character: the character's three sprites at 0x1c1, its feet on column 0x7e

<details><summary>call and reply</summary>

```json
{
  "ref": "0x1c1",
  "length": 9
}
```

```json
{
  "summary": "read_memory 0x1c1 (spriteram): 9 bytes at 0x000001c1 (spriteram): 53be8251be7a54ae7e",
  "status": "ok",
  "ref": "0x1c1",
  "addr": "0x000001c1",
  "length": 9,
  "hex": "53be8251be7a54ae7e",
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0x1c1", "kind": "memory", "name": "spriteram"},
    {"field": "addr", "number": "0x000001c1", "kind": "memory", "name": "spriteram"}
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

**10. `read_memory`**: OK ball: the ball (picture 0xbd) over its shadow (picture 0x3e), both on column 0x7d

<details><summary>call and reply</summary>

```json
{
  "ref": "0x173",
  "length": 6
}
```

```json
{
  "summary": "read_memory 0x173 (spriteram): 6 bytes at 0x00000173 (spriteram): 3e9e7dbd8d7d",
  "status": "ok",
  "ref": "0x173",
  "addr": "0x00000173",
  "length": 6,
  "hex": "3e9e7dbd8d7d",
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0x173", "kind": "memory", "name": "spriteram"},
    {"field": "addr", "number": "0x00000173", "kind": "memory", "name": "spriteram"}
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

**11. `lua`**: OK walk out: the trackball armed to walk the character right

<details><summary>call and reply</summary>

```json
{
  "script": "local f=manager.machine.ioport.ports[\":TRACK0_X\"].fields[\"Trackball X\"] local n=0 _G._walk=emu.add_machine_frame_notifier(function() n=n+1 if n<=140 then f:set_value((250-n*4)%256) end end) print(\"trackball right\")",
  "seconds": 300
}
```

```json
{
  "summary": "lua: 16 chars back, pc 0x0000fd82 after one step",
  "status": "ok",
  "script_chars": 214,
  "evaluated_by": "one step",
  "lines_ahead": 0,
  "call": "MAME_MCP_LUA_END#4",
  "pc_before": "0x0000fd80",
  "thread_errors": 0,
  "console_reruns": 0,
  "output": "trackball right\n",
  "clipped": false,
  "cause": "lua: one step",
  "stop_seq": 9,
  "pc": "0x0000fd82",
  "cpu": ":maincpu",
  "frame": 757,
  "regs": {
    "A": "0x00",
    "B": "0x00",
    "D": "0x0000",
    "X": "0x0204",
    "Y": "0x00f1",
    "U": "0x0080",
    "PC": "0xfd82",
    "S": "0x07f4",
    "CC": "0xf8",
    "DP": "0x00"
  },
  "instruction": {
    "address": "FD82",
    "bytes": "96B2",
    "text": "LDA    <$B2",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["FD84: 84 03    ANDA   #$03", "FD86: 26 04    BNE    $FD8C", "FD88: 0C B3    INC    <$B3", "FD8A: 0C B4    INC    <$B4", "FD8C: B6 03 BE LDA    $03BE", "FD8F: 26 28    BNE    $FDB9", "FD91: F6 95 01 LDB    $9501", "FD94: 1F 98    TFR    B,A", "FD96: D0 BD    SUBB   <$BD", "FD98: C4 0F    ANDB   #$0F", "FD9A: 85 10    BITA   #$10", "FD9C: 26 01    BNE    $FD9F", "FD9E: 50       NEGB", "FD9F: DB BF    ADDB   <$BF", "FDA1: D7 BF    STB    <$BF"],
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

**12. `run_for`**: OK walk: the character walked right, ran to frame 877, 2534393 cycles

<details><summary>call and reply</summary>

```json
{
  "frames": 120,
  "seconds": 300
}
```

```json
{
  "summary": "run_for 120 frames: ELAPSED, frame 757 to 877",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 757,
  "frame_after": 877,
  "emulated_before_s": 12.80719,
  "emulated_after_s": 14.834704,
  "cycles": 2534393,
  "polls": 120,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 10,
  "pc": "0x0000fd80",
  "cpu": ":maincpu",
  "frame": 877,
  "regs": {
    "A": "0x00",
    "B": "0x00",
    "D": "0x0000",
    "X": "0x0204",
    "Y": "0x00f1",
    "U": "0x0238",
    "PC": "0xfd80",
    "S": "0x07f4",
    "CC": "0xf4",
    "DP": "0x00"
  },
  "instruction": {
    "address": "FD80",
    "bytes": "0CB2",
    "text": "INC    <$B2",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["FD82: 96 B2    LDA    <$B2", "FD84: 84 03    ANDA   #$03", "FD86: 26 04    BNE    $FD8C", "FD88: 0C B3    INC    <$B3", "FD8A: 0C B4    INC    <$B4", "FD8C: B6 03 BE LDA    $03BE", "FD8F: 26 28    BNE    $FDB9", "FD91: F6 95 01 LDB    $9501", "FD94: 1F 98    TFR    B,A", "FD96: D0 BD    SUBB   <$BD", "FD98: C4 0F    ANDB   #$0F", "FD9A: 85 10    BITA   #$10", "FD9C: 26 01    BNE    $FD9F", "FD9E: 50       NEGB", "FD9F: DB BF    ADDB   <$BF"],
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

**13. `read_memory`**: OK moved: the trackball walked the character right, from column 0x7e to 0xf3

<details><summary>call and reply</summary>

```json
{
  "ref": "0x1c1",
  "length": 9
}
```

```json
{
  "summary": "read_memory 0x1c1 (spriteram): 9 bytes at 0x000001c1 (spriteram): 5bbef759beef54aef3",
  "status": "ok",
  "ref": "0x1c1",
  "addr": "0x000001c1",
  "length": 9,
  "hex": "5bbef759beef54aef3",
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0x1c1", "kind": "memory", "name": "spriteram"},
    {"field": "addr", "number": "0x000001c1", "kind": "memory", "name": "spriteram"}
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

**14. `lua`**: OK follow arm: the trackball armed to follow the shadow

<details><summary>call and reply</summary>

```json
{
  "script": "local px=manager.machine.ioport.ports[\":TRACK0_X\"].fields[\"Trackball X\"] local py=manager.machine.ioport.ports[\":TRACK0_Y\"].fields[\"Trackball Y\"] local mem=manager.machine.devices[\":maincpu\"].spaces[\"program\"] local vx=0 local vy=0 local n=0 _G._follow=emu.add_machine_frame_notifier(function() n=n+1 if n>760 then return end local meX=mem:read_u8(0x1c3) local meY=mem:read_u8(0x1c8) local shPic=mem:read_u8(0x173) local shY=mem:read_u8(0x174) local shX=mem:read_u8(0x175) if shPic==0x3E then local dx=shX-meX if dx>2 then vx=(vx-4)%256 elseif dx<-2 then vx=(vx+4)%256 end local dy=shY-meY if dy>6 then vy=(vy+4)%256 elseif dy<-6 then vy=(vy-4)%256 end end px:set_value(vx%256) py:set_value(vy%256) end) print(\"trackball following the ball\")",
  "seconds": 300
}
```

```json
{
  "summary": "lua: 29 chars back, pc 0x0000fd82 after one step",
  "status": "ok",
  "script_chars": 741,
  "evaluated_by": "one step",
  "lines_ahead": 0,
  "call": "MAME_MCP_LUA_END#5",
  "pc_before": "0x0000fd80",
  "thread_errors": 0,
  "console_reruns": 0,
  "output": "trackball following the ball\n",
  "clipped": false,
  "cause": "lua: one step",
  "stop_seq": 11,
  "pc": "0x0000fd82",
  "cpu": ":maincpu",
  "frame": 877,
  "regs": {
    "A": "0x00",
    "B": "0x00",
    "D": "0x0000",
    "X": "0x0204",
    "Y": "0x00f1",
    "U": "0x0238",
    "PC": "0xfd82",
    "S": "0x07f4",
    "CC": "0xf0",
    "DP": "0x00"
  },
  "instruction": {
    "address": "FD82",
    "bytes": "96B2",
    "text": "LDA    <$B2",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["FD84: 84 03    ANDA   #$03", "FD86: 26 04    BNE    $FD8C", "FD88: 0C B3    INC    <$B3", "FD8A: 0C B4    INC    <$B4", "FD8C: B6 03 BE LDA    $03BE", "FD8F: 26 28    BNE    $FDB9", "FD91: F6 95 01 LDB    $9501", "FD94: 1F 98    TFR    B,A", "FD96: D0 BD    SUBB   <$BD", "FD98: C4 0F    ANDB   #$0F", "FD9A: 85 10    BITA   #$10", "FD9C: 26 01    BNE    $FD9F", "FD9E: 50       NEGB", "FD9F: DB BF    ADDB   <$BF", "FDA1: D7 BF    STB    <$BF"],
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

**15. `record`**: OK film: recorded 700 frames in ./tmp/demos/gridlee/film.avi

<details><summary>call and reply</summary>

```json
{
  "frames": 700,
  "dest": "./tmp/demos/gridlee/film.avi",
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
  "path": "./tmp/demos/gridlee/film.avi",
  "frames": 700,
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

**16. `read_memory`**: OK arrived: the character's three sprites at 0x1c1, its feet on column 0x87

<details><summary>call and reply</summary>

```json
{
  "ref": "0x1c1",
  "length": 9
}
```

```json
{
  "summary": "read_memory 0x1c1 (spriteram): 9 bytes at 0x000001c1 (spriteram): 53988b519883548887",
  "status": "ok",
  "ref": "0x1c1",
  "addr": "0x000001c1",
  "length": 9,
  "hex": "53988b519883548887",
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0x1c1", "kind": "memory", "name": "spriteram"},
    {"field": "addr", "number": "0x000001c1", "kind": "memory", "name": "spriteram"}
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

**17. `read_memory`**: OK shadow: the character walked back to the shadow's column: feet 0x87, shadow 0x88

<details><summary>call and reply</summary>

```json
{
  "ref": "0x173",
  "length": 6
}
```

```json
{
  "summary": "read_memory 0x173 (spriteram): 6 bytes at 0x00000173 (spriteram): 3e8588bd4188",
  "status": "ok",
  "ref": "0x173",
  "addr": "0x00000173",
  "length": 6,
  "hex": "3e8588bd4188",
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0x173", "kind": "memory", "name": "spriteram"},
    {"field": "addr", "number": "0x00000173", "kind": "memory", "name": "spriteram"}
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

**18. `input`**: OK shot: the game's fire button pressed and released

<details><summary>call and reply</summary>

```json
{
  "port": ":IN0",
  "field": "P1 Button 1",
  "frames": 2
}
```

```json
{
  "summary": "input :IN0 'P1 Button 1': held 2 frames, active True, released at frame 1582",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 1580,
  "frame_after": 1583,
  "emulated_before_s": 26.712591,
  "emulated_after_s": 26.763283,
  "cycles": 63365,
  "polls": 3,
  "lines_ahead": 0,
  "thread_errors": 0,
  "console_reruns": 0,
  "route": "ioport",
  "port": ":IN0",
  "field": "P1 Button 1",
  "value": "0x00000001",
  "frames": 2,
  "name": "P1 Button 1",
  "player": 0,
  "mask": "0x00000001",
  "defvalue": "0x00000001",
  "port_before": "0x000000ff",
  "frame_set": 1580,
  "released": true,
  "port_held": "0x000000fe",
  "frame_released": 1582,
  "active": true,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 13,
  "pc": "0x0000fd80",
  "cpu": ":maincpu",
  "frame": 1583,
  "regs": {
    "A": "0x00",
    "B": "0x60",
    "D": "0x0060",
    "X": "0x0204",
    "Y": "0x00f1",
    "U": "0x0238",
    "PC": "0xfd80",
    "S": "0x07f4",
    "CC": "0xf4",
    "DP": "0x00"
  },
  "instruction": {
    "address": "FD80",
    "bytes": "0CB2",
    "text": "INC    <$B2",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["FD82: 96 B2    LDA    <$B2", "FD84: 84 03    ANDA   #$03", "FD86: 26 04    BNE    $FD8C", "FD88: 0C B3    INC    <$B3", "FD8A: 0C B4    INC    <$B4", "FD8C: B6 03 BE LDA    $03BE", "FD8F: 26 28    BNE    $FDB9", "FD91: F6 95 01 LDB    $9501", "FD94: 1F 98    TFR    B,A", "FD96: D0 BD    SUBB   <$BD", "FD98: C4 0F    ANDB   #$0F", "FD9A: 85 10    BITA   #$10", "FD9C: 26 01    BNE    $FD9F", "FD9E: 50       NEGB", "FD9F: DB BF    ADDB   <$BF"],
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

**19. `run_for`**: OK after shot: ran to frame 1643, 1267199 cycles

<details><summary>call and reply</summary>

```json
{
  "frames": 60,
  "seconds": 300
}
```

```json
{
  "summary": "run_for 60 frames: ELAPSED, frame 1583 to 1643",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 1583,
  "frame_after": 1643,
  "emulated_before_s": 26.763283,
  "emulated_after_s": 27.777042,
  "cycles": 1267199,
  "polls": 60,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 14,
  "pc": "0x0000fd80",
  "cpu": ":maincpu",
  "frame": 1643,
  "regs": {
    "A": "0x00",
    "B": "0x00",
    "D": "0x0000",
    "X": "0x0204",
    "Y": "0x00f1",
    "U": "0x0238",
    "PC": "0xfd80",
    "S": "0x07f4",
    "CC": "0xf4",
    "DP": "0x00"
  },
  "instruction": {
    "address": "FD80",
    "bytes": "0CB2",
    "text": "INC    <$B2",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["FD82: 96 B2    LDA    <$B2", "FD84: 84 03    ANDA   #$03", "FD86: 26 04    BNE    $FD8C", "FD88: 0C B3    INC    <$B3", "FD8A: 0C B4    INC    <$B4", "FD8C: B6 03 BE LDA    $03BE", "FD8F: 26 28    BNE    $FDB9", "FD91: F6 95 01 LDB    $9501", "FD94: 1F 98    TFR    B,A", "FD96: D0 BD    SUBB   <$BD", "FD98: C4 0F    ANDB   #$0F", "FD9A: 85 10    BITA   #$10", "FD9C: 26 01    BNE    $FD9F", "FD9E: 50       NEGB", "FD9F: DB BF    ADDB   <$BF"],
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

**20. `screen_view`**: OK screen: the character on the ball's shadow, 256x240

<details><summary>call and reply</summary>

```json
{
  "mode": "render",
  "dest": "./tmp/demos/gridlee/screen.png",
  "scale": 2
}
```

```json
{
  "summary": "screen_view render :screen frame 1643 from indices; 512x480 PNG x2, inline",
  "status": "ok",
  "mode": "render",
  "screen": ":screen",
  "width": 256,
  "height": 240,
  "frame_screen": 1643,
  "palette": ":palette",
  "entries": 2048,
  "screen_indexed": true,
  "crop": [0, 0, 256, 240],
  "image": {
    "path": "./tmp/demos/gridlee/screen.png",
    "bytes": "<volatile>",
    "sha256": "<volatile>",
    "width": 512,
    "height": 480,
    "scale": 2,
    "indexed": false,
    "inline": true
  },
  "evaluated_by": "one step",
  "lines_ahead": 0,
  "thread_errors": 0,
  "console_reruns": 0,
  "call": "MAME_MCP_LUA_END#8",
  "pc_before": "0x0000fd80",
  "cause": "screen_view: one step",
  "stop_seq": 15,
  "pc": "0x0000fd82",
  "cpu": ":maincpu",
  "frame": 1643,
  "regs": {
    "A": "0x00",
    "B": "0x00",
    "D": "0x0000",
    "X": "0x0204",
    "Y": "0x00f1",
    "U": "0x0238",
    "PC": "0xfd82",
    "S": "0x07f4",
    "CC": "0xf0",
    "DP": "0x00"
  },
  "instruction": {
    "address": "FD82",
    "bytes": "96B2",
    "text": "LDA    <$B2",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["FD84: 84 03    ANDA   #$03", "FD86: 26 04    BNE    $FD8C", "FD88: 0C B3    INC    <$B3", "FD8A: 0C B4    INC    <$B4", "FD8C: B6 03 BE LDA    $03BE", "FD8F: 26 28    BNE    $FDB9", "FD91: F6 95 01 LDB    $9501", "FD94: 1F 98    TFR    B,A", "FD96: D0 BD    SUBB   <$BD", "FD98: C4 0F    ANDB   #$0F", "FD9A: 85 10    BITA   #$10", "FD9C: 26 01    BNE    $FD9F", "FD9E: 50       NEGB", "FD9F: DB BF    ADDB   <$BF", "FDA1: D7 BF    STB    <$BF"],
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

Also attached: image/png.

</details>

**21. `close`**: OK close: closed: MAME quit on its own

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
  "draft": ["start/gridlee"],
  "session": {"alive": false, "running": false, "altered": false}
}
```

</details>
