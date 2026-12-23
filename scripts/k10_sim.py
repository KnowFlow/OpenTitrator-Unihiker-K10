"""Boot K10 simulator firmware in esp32sim. Never flash or open a serial port."""
import argparse
import os
from pathlib import Path
import re
import struct
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
ENV = "unihiker-sim"
BUILD = ROOT / ".pio" / "build" / ENV
OUT = ROOT / "build" / "sim"
HOME = Path.home()
START = [(1.8, 780), (3.4, 740), (5.1, 710)]
SETUP = ["MODE", "TARGET", "READY", "SAMPLE"]
# Each action drives both expander bits, including on older coupled-button models.
CASES = {
    "idle": (3, [], ["MODE"]),
    "pause": (9, START + [(6.6, 730)], SETUP + ["PAUSE"]),
    "panic": (10, START + [(6.6, 2100)], SETUP + ["DONE"]),
    "endpoint": (65, START, SETUP + ["WARMUP", "RUN", "DOSE", "WAIT", "RUN", "DONE"]),
}
TRACE = re.compile(
    r"\[sim\] (\d+) (\w+)/(.*?) pH=([\d.-]+) sample=([\d.-]+) "
    r"titrant=([\d.-]+) pumps=(\d\d) result=([\d.-]+)"
)


def check(ok, message):
    if not ok:
        raise RuntimeError(message)


def validate(case, log, png):
    check(not re.search(r"Guru Meditation|Backtrace:|panic'ed|assert failed|abort\(\)", log, re.I),
          "firmware crash")
    check(re.search(r"\[emu\] k10 tft: [1-9]\d* RAMWR", log), "no K10 display updates")
    check(png[:8] == b"\x89PNG\r\n\x1a\n" and png[16:24] == struct.pack(">II", 240, 320),
          "missing or invalid 240 x 320 frame")
    trace = TRACE.findall(log)
    states = []
    for _, state, _, _, _, _, pumps, _ in trace:
        if not states or state != states[-1]:
            states.append(state)
        check(pumps == {"SAMPLE": "10", "DOSE": "01"}.get(state, "00"),
              f"unexpected sample/titrant outputs {pumps} in {state}")
    check(states == CASES[case][2], f"{case}: unexpected sequence {states}")
    _, _, status, ph, sample, titrant, _, result = trace[-1]
    if case == "endpoint":
        check(status == "Target reached" and abs(float(ph) - 7) < 0.01, "wrong endpoint")
        check(20 <= float(sample) < 21 and float(titrant) > 0 and float(result) > 0,
              "unexpected sample, dose or result")
        held = [int(t[0]) for t in trace if t[2] == "Holding endpoint"]
        check(held and int(trace[-1][0]) - held[0] >= 5000, "endpoint hold was skipped")
    elif case in ("panic", "pause"):
        check(status == ("Emergency stop" if case == "panic" else "Paused"), "wrong stop reason")
        check(0 < float(sample) < 20 and float(titrant) == 0 and float(result) == 0,
              "interrupted fill should not produce a dose or result")
    else:
        check(float(sample) == float(titrant) == 0, "unexpected delivery at startup")
    print(f"PASS {case}: {' -> '.join(states)} | {status}, pH={ph}, sample={sample} g, "
          f"titrant={titrant} g, result={result}", flush=True)


def run(case, sim, rom):
    duration, presses, _ = CASES[case]
    prefix = OUT / case
    actions = prefix.with_suffix(".txt")
    actions.write_text("".join(f"{time} press btn{key} {ms}\n"
                               for time, ms in presses for key in "AB"), encoding="ascii")
    png = prefix.with_suffix(".png")
    png.unlink(missing_ok=True)
    command = [sim, "--board", "unihiker-k10", "--boot", "rom", "--rom", rom,
               "--bootloader", BUILD / "bootloader.bin", "--ptable", BUILD / "partitions.bin",
               "--app", BUILD / "firmware.bin", "--flash-mb", "16", "--psram-mb", "8",
               "--console", "uart0", "--no-dump", "--max-seconds", str(duration),
               "--tft-png", png]
    if presses:
        command.extend(["--script", actions])
    log = prefix.with_suffix(".log")
    with log.open("wb") as stream:
        proc = subprocess.run(command, cwd=ROOT, stdout=stream, stderr=subprocess.STDOUT,
                              timeout=max(120, duration * 15))
    check(proc.returncode == 0 and png.exists(), f"esp32sim failed, see {log}")
    validate(case, log.read_text(encoding="utf-8", errors="replace"), png.read_bytes())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-build", action="store_true", help="reuse a current simulator build")
    parser.add_argument("--case", choices=CASES, help="run just one scenario")
    args = parser.parse_args()
    sim = Path(os.environ.get("ESP32SIM", HOME / ".k10-esp32sim/target/release" /
                              ("esp32sim.exe" if os.name == "nt" else "esp32sim"))).expanduser().resolve()
    rom = Path(os.environ.get("ESP32SIM_ROM", HOME /
                              ".platformio/packages/tool-esp-rom-elfs/esp32s3_rev0_rom.elf")).expanduser().resolve()
    check(sim.is_file(), f"set ESP32SIM to a K10-enabled esp32sim binary (missing {sim})")
    check(rom.is_file(), f"set ESP32SIM_ROM to esp32s3_rev0_rom.elf (missing {rom})")
    if not args.no_build:
        subprocess.run(["pio", "run", "-e", ENV], cwd=ROOT, check=True)
    image = BUILD / "firmware.bin"
    check(image.is_file(), f"build with pio run -e {ENV} first")
    inputs = [ROOT / "platformio.ini", *(ROOT / "ph_titrator").glob("*")]
    check(not any(p.is_file() and p.stat().st_mtime > image.stat().st_mtime
                  for p in inputs if not p.name.endswith(".generated.h")), "stale simulator build")
    OUT.mkdir(parents=True, exist_ok=True)
    for case in ([args.case] if args.case else CASES):
        run(case, sim, rom)
    print(f"Frames, button scripts and logs: {OUT}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError, subprocess.SubprocessError) as exc:
        sys.exit(f"FAIL: {exc}")
