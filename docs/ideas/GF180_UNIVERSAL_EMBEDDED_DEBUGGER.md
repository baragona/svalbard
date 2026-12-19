# GF180 Universal Embedded Debugger and Protocol Converter

## Summary

A wafer.space 1x1 GF180MCU tile should be able to contain the hardware for
roughly **30 genuinely different debugging and protocol-conversion modes**.
Because the modes need not operate simultaneously, they can share a USB PHY,
processor, buffers, timers, pin matrix, and programmable serial engines.

A realistic product target is:

- 15–20 highly polished personalities with excellent Linux support.
- 25–35 useful personalities with moderate firmware effort.
- 40–50 recognizable personalities if compatible implementations of existing
  proprietary devices are included.

Beyond approximately 30 modes, verification, host-tool compatibility,
documentation, and maintenance are more limiting than die area.

## Proposed shared hardware

Use one USB Full-Speed PHY and device controller, a compact RV32 processor,
approximately 16–32 KiB of SRAM, and 24–32 target-facing pins connected to a
programmable I/O matrix. The matrix should connect to:

- Four UART engines.
- Four SPI engines, including dual- and quad-SPI operation.
- Two I2C/SMBus engines.
- Two JTAG/SWD engines.
- Two CAN/CAN-FD controllers.
- One 16- or 24-channel capture and logic-analyzer engine.
- One parallel, LPC, FWH, and NAND interface engine.
- Timers, PWM, quadrature decoding, frequency measurement, and waveform
  generation.
- A programmable-I/O sequencer for unusual synchronous and asynchronous
  protocols.
- An ADC and comparators for voltage measurement and basic analog diagnostics.

Most device personalities would then be firmware and USB descriptors layered
over these shared engines. Dedicated hardware should be reserved for operations
that are timing-sensitive or continuously sampled.

All target protocols should support very low clock rates and deliberate
single-stepping for debugging. Pin direction, idle level, pull configuration,
drive enable, and output value must be initialized safely before a target pin
is driven.

## Native Linux personalities

The primary modes should use standardized USB classes or established open
protocols so that no new Linux kernel module is required.

| Personality | Linux interface | Purpose |
|---|---|---|
| CDC ACM serial adapter | `cdc_acm` | One or more UART channels |
| USB HID control channel | `hidraw` | Configuration and custom commands |
| HID keyboard/mouse/consumer control | `usbhid` | Automated input and product testing |
| USB Ethernet ECM | `cdc_ether` | Network-based debugging and control |
| USB Ethernet NCM | `cdc_ncm` | More efficient network framing |
| USB MIDI | ALSA USB MIDI | Musical and general event control |
| USB audio | ALSA USB audio | Modest-bandwidth audio and test signals |
| USB mass storage | `usb-storage` | Configuration, logs, and virtual media |
| USBTMC instrument | `usbtmc` | Oscilloscope and meter-style interfaces |
| USB printer/parallel bridge | `usblp` | Printer or raw parallel transport |
| USB CAN using a `gs_usb`-style protocol | SocketCAN | Native CAN networking |
| USB CAN using UCAN | `ucan` | Open multi-channel CAN protocol |
| CMSIS-DAP v1 | HID and OpenOCD | Driverless JTAG/SWD debugging |
| CMSIS-DAP v2-style bulk transport | libusb and OpenOCD | Higher debug throughput |
| `serprog` flash programmer | CDC ACM and flashrom | SPI, LPC, FWH, and parallel flashing |
| Generic HID sensor | Linux HID sensor support | Voltage, temperature, and frequency data |
| DFU bootloader | `dfu-util`/libusb | Recovery and firmware updates |

A raw HID management interface is especially valuable: Linux exposes it
through `hidraw`, allowing custom control software without a custom kernel
driver. The device should always retain a recovery personality that cannot be
disabled by ordinary configuration.

## Debugger and programmer modes

The following modes can share the JTAG, SWD, SPI, UART, parallel-bus, and
programmable-I/O hardware:

1. CMSIS-DAP debugger.
2. Generic OpenOCD-compatible adapter.
3. RISC-V Debug Module adapter.
4. ARM SWD adapter.
5. Boundary-scan/JTAG adapter.
6. SPI NOR programmer.
7. Dual- and quad-SPI programmer.
8. I2C EEPROM programmer.
9. Microwire EEPROM programmer.
10. SWIM programmer.
11. AVR ISP/PDI/UPDI programmer.
12. PIC ICSP programmer.
13. ESP ROM-boot adapter.
14. LPC/FWH firmware-flash programmer.
15. NAND/eMMC service adapter.
16. Raw GPIO and scripted bitbang adapter.

CMSIS-DAP, OpenOCD, and flashrom `serprog` should be the preferred public
interfaces. They offer broad target coverage without binding the design to one
commercial vendor's software.

## Compatible proprietary-device personalities

The shared hardware could also implement protocols compatible with established
adapter families, where doing so provides access to useful existing Linux
software:

- FT232R-style UART.
- FT2232/FT4232-style multi-UART and MPSSE operation.
- CP210x-style UART.
- CH340/CH341-style UART, SPI, and I2C operation.
- PL2303-style UART.
- FTDI-style JTAG adapters.
- USB-Blaster-style operation.
- ST-Link-style operation.
- J-Link-style operation.
- TI ICDI/XDS110-style operation.
- PICkit-style programming.
- Atmel-ICE-style debugging.
- Bus Pirate-compatible commands.
- Dediprog-style SPI programming.
- Saleae-like logic-analyzer capture.
- ELM327-style serial CAN/OBD commands.

These are optional compatibility modes, not the architectural foundation. They
carry several qualifications:

- This plan assumes the project has no USB-IF membership or certification
  agreement, does not claim certification, does not display USB-IF logos, and
  does not label or market the device as having been made or endorsed by the
  emulated vendor.
- Under those assumptions, an existing device's VID/PID may be offered as a
  selectable compatibility profile when exact identity matching is necessary
  for an unmodified driver. USB-IF describes unauthorized VID/PID use as
  prohibited by its allocation policy, but that policy should not be presented
  here as a freestanding statutory ban binding a project with no relevant
  agreement. The practical concerns are identity collisions, driver behavior,
  certification eligibility, and the facts surrounding how a device is
  represented.
- Prefer generic or project-specific manufacturer and product strings. Do not
  copy vendor firmware, source code, keys, certificates, or graphical branding.
  Independently reimplementing a functional protocol is distinct from copying
  those materials.
- Some vendor applications check firmware revisions, serial numbers,
  cryptographic responses, or undocumented behavior. Protocol compatibility
  does not guarantee compatibility with every proprietary application. Any
  profile intended to bypass authentication, licensing, or an access-control
  mechanism needs separate review; ordinary driver matching does not imply such
  a bypass.
- FT2232H, modern high-speed logic analyzers, and similar devices rely on USB
  High-Speed. A USB Full-Speed implementation can reproduce much of their
  functionality but not their throughput.
- Each claimed mode requires tests against the actual Linux driver or user-space
  tool and representative targets. Descriptor-level enumeration alone is not a
  sufficient compatibility test.

## Recommended initial product definition

The first silicon should target **24 first-class modes**:

- Eight standardized USB-class modes.
- Six debugger modes.
- Five memory-programmer modes.
- Three CAN or industrial modes.
- Two measurement and logic-analyzer modes.

Approximately ten compatibility aliases can be added where they provide
meaningful access to mature Linux software. Less common modes can follow in
firmware after the underlying programmable-I/O engine is proven.

A useful everyday composite configuration would expose:

- Four CDC serial ports.
- One CMSIS-DAP interface.
- Two SocketCAN channels.
- One HID management interface.
- One USBTMC instrumentation interface.
- One small configuration or log disk.

USB Full-Speed bandwidth would be shared among these functions. A
high-throughput operation such as logic capture, flash programming, or bulk
debugging should re-enumerate as a dedicated personality and receive nearly the
entire endpoint and bandwidth budget.

## Practical limits and risk controls

- **USB bandwidth:** The total theoretical Full-Speed rate is 12 Mbit/s and
  usable payload will be lower. This is adequate for control and debugging but
  not a replacement for a high-speed logic analyzer.
- **Pin electrical standards:** CAN, RS-485, LIN, automotive interfaces, and
  arbitrary target voltages generally need external transceivers or protection.
  The ASIC supplies controllers, measurement, and safe logic-level I/O.
- **Voltage adaptation:** Target-facing banks should support explicit high-Z,
  open-drain, and conservative drive-strength modes. External level translation
  remains necessary outside the characterized pad voltage range.
- **Contention protection:** Firmware errors must not be able to turn opposing
  drivers on simultaneously. Direction changes, reset behavior, and stopped
  clocks need hardware interlocks.
- **Capture memory:** Continuous capture depth is limited by on-chip SRAM and USB
  bandwidth. Support streaming, triggering, compression, and optional external
  memory rather than spending the die on a large trace buffer.
- **Identity and recovery:** Keep a permanent generic recovery identity so a
  broken compatibility profile cannot make the device inaccessible. VID/PID,
  descriptor strings, and the selected compatibility profile should be
  changeable in recoverable firmware rather than fixed in mask ROM.
- **Scope discipline:** Treat 20–30 thoroughly verified modes as a better product
  than 50 modes that only enumerate.

## Bottom line

The die can comfortably contain the reusable machinery for approximately 30
different adapters. Twenty-four well-tested modes make a sensible first-silicon
goal. Forty or more names are possible through aliases and proprietary-protocol
compatibility, but the chip should lead with open protocols, native Linux
support, safe target I/O, and a permanent recovery path.

## References

- [Linux USB gadget configuration](https://cdn.kernel.org/doc/html/latest/usb/gadget_configfs.html)
- [Linux multifunction composite gadget](https://docs.kernel.org/usb/gadget_multi.html)
- [Linux USB gadget ABI functions](https://www.kernel.org/doc/Documentation/ABI/testing/)
- [Linux HID raw interface](https://docs.kernel.org/6.10/hid/hidraw.html)
- [Linux USB serial documentation](https://docs.kernel.org/6.2/usb/usb-serial.html)
- [Linux UCAN protocol](https://docs.kernel.org/5.16/networking/can_ucan_protocol.html)
- [OpenOCD adapter configuration](https://openocd.org/doc-release/html/Debug-Adapter-Configuration.html)
- [flashrom serprog protocol](https://flashrom.org/supported_hw/supported_prog/serprog/serprog-protocol.html)
- [flashrom programmer list](https://flashrom.org/classic_cli_manpage.html)
- [USB-IF developer and VID policy](https://www.usb.org/developers)
- [USB-IF member agreement](https://www.usb.org/sites/default/files/USB-IF_Member_Agreement_080618.pdf)
