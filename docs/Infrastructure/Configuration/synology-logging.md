---
title: Synology Logging Suppression
description: Hardware buzzer button interrupt log suppression on Synology ps02sn
icon: material/server-network-outline
---

<h1 align="center">Synology Logging Suppression</h1>

<figure markdown="span">
  ![Synology RS2418RP+](../../images/devices/synology-RS2418RP.png){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Logging configuration and hardware interrupt suppression on ps02sn (Synology RS2418RP+).</figcaption>
</figure>

</br>

### Background & Issue

On the Synology RackStation RS2418RP+ (`ps02sn`), the front-panel "Clear Buzzer" (mute) tactile switch developed an electrical short / stuck contact. This causes the hardware BIOS kernel driver (`synobios.ko`) to trigger continuous GPIO hardware interrupts (~5 times per second).

As a result, the system event daemon (`scemd`) constantly logged:

```text
scemd[32318]: event_synobios.c:2046 CLEAR BUZZER BUTTON PRESS
kernel: synobios: buzzer stop button pressed
```

This caused two problems:

1. **Storage wear & log churn**: Continuous writes to `/var/log/messages`.
2. **Log Center database inflation**: Flooding the DSM internal Log Center database (`/var/log/synolog/.SYNOSYSDB`).

---

### Logging Architecture in Synology DSM

Synology DSM 7 utilizes two distinct `syslog-ng` pipelines:

1. **System Syslog Daemon**: Standard system logger processing kernel and OS events into `/var/log/messages`. Its primary source is named `src`.
2. **Log Center Package (`pkg-LogCenter-syslog`)**: Manages the Web UI Log Center and writes structured events to SQLite (`.SYNOSYSDB`). Its source is named `s_syno_syslog`, defined as a Unix stream socket at `/var/run/syslog` inside `/etc/syslog-ng/syno.d/common.conf`.

Because the streams are handled separately, suppressing messages requires configuration at both layers.

---

### Implementation

#### 1. System Syslog (`/var/log/messages`)

To drop the repeating kernel and `scemd` messages before they hit `/var/log/messages`, create `/etc/syslog-ng/patterndb.d/00-drop-buzzer.conf`:

```syslog-ng
filter f_drop_buzzer {
  message("buzzer" flags(ignore-case)) and message("button" flags(ignore-case));
};

destination d_null {
  file("/dev/null");
};

log {
  source(src);
  filter(f_drop_buzzer);
  destination(d_null);
  flags(final);
};
```

#### 2. Log Center Database (`.SYNOSYSDB`)

Log Center loads all fragments in `/etc/syslog-ng/syno.d/` in alphabetical order:

1. `common.conf` &mdash; defines `s_syno_syslog`.
2. `drop-buzzer.conf` &mdash; drops the buzzer button events before database insertion.
3. `synolog.conf` &mdash; writes events to destination `d_synosys` (`.SYNOSYSDB`).

Create `/etc/syslog-ng/syno.d/drop-buzzer.conf`:

```syslog-ng
filter f_drop_buzzer_syno {
  message("buzzer" flags(ignore-case)) and message("button" flags(ignore-case));
};

destination d_null_syno {
  file("/dev/null");
};

log {
  source(s_syno_syslog);
  filter(f_drop_buzzer_syno);
  destination(d_null_syno);
  flags(final);
};
```

Set the proper ownership and permissions:

```bash
chown system:log /etc/syslog-ng/syno.d/drop-buzzer.conf
chmod 0644 /etc/syslog-ng/syno.d/drop-buzzer.conf
```

---

### Verification and Reloading

1. **Verify configuration syntax**:

    ```bash
    /var/packages/LogCenter/target/usr/bin/syslog-ng -s --cfgfile=/var/packages/LogCenter/target/etc/syslog-ng/syslog-ng.conf
    ```

    _Should exit cleanly with return code `0`._

2. **Reload system syslog and restart Log Center**:

    ```bash
    synopkg restart LogCenter
    killall -HUP syslog-ng
    ```

3. **Confirm log suppression**:
    ```bash
    tail -f /var/log/messages
    ```
    No `CLEAR BUZZER BUTTON PRESS` or `synobios: buzzer stop button pressed` entries should appear in `/var/log/messages` or in the DSM Log Center Web UI.

---

### Important Gotchas

- **Do NOT place filters referencing `source(src)` in `/var/packages/LogCenter/target/etc/syslog-ng/patterndb.d/`**:
  Log Center's `syslog-ng` does not define `src`. Adding a configuration that references `src` causes `pkg-LogCenter-syslog.service` to crash on startup with `status=2/INVALIDARGUMENT`. Log Center rules must use `source(s_syno_syslog)` and reside in `/etc/syslog-ng/syno.d/`.
- **Permanent Hardware Fix**:
  These software filters prevent disk thrashing and database bloat. During scheduled offline physical maintenance, the shorted front-panel tactile microswitch should be desoldered or have one pin snipped to stop the hardware GPIO interrupts entirely.
