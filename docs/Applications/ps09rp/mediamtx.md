---
title: MediaMTX
description: Low-latency RTSP media streamer with hardware ALSA audio capture on ps09rp
icon: material/multimedia
---

<h1 align="center">MediaMTX</h1>

<figure markdown="span">
  ![MediaMTX](/images/logos/mediamtx.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>MediaMTX live audio streaming daemon on ps09rp.</figcaption>
</figure>

</br>

## Notes

MediaMTX (formerly rtsp-simple-server) is a real-time media server and streamer.

On `ps09rp`, it interfaces with a USB ALSA audio device to encode an RTSP audio stream in real time using FFmpeg, publishing a low-latency microphone feed across the local network.

## Service Configuration

- **Host**: `ps09rp`
- **Compose Location**: `infrastructure/hosts/ps09rp/mediamtx`
- **Container**: `mediamtx`
    - **Image**: `bluenviron/mediamtx:1.22.0-ffmpeg`
    - **Ports**: `8554/tcp`, `8554/udp` (RTSP)
    - **Hardware Devices**: `/dev/snd` mounted with `privileged: true`
    - **Pipeline**: Captures ALSA device `plughw:CARD=A28,DEV=0`, applies RNNoise neural speech denoising and normalization filters (`highpass`, `lowpass`, `equalizer`, `afftdn`, `volume`, `arnndn`, `speechnorm`, `alimiter`), encodes with AAC, and publishes RTSP path `rtsp://127.0.0.1:8554/mic`

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Image**: `bluenviron/mediamtx`
- **Upstream Repository**: [bluenviron/mediamtx](https://github.com/bluenviron/mediamtx)
