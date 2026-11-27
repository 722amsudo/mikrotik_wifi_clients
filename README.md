# MikroTik WiFi Clients Home Assistant Integration

A Home Assistant custom integration for MikroTik RouterOS using the RouterOS REST API.

This integration monitors WiFi and Ethernet clients connected to MikroTik routers and exposes their information as Home Assistant devices and sensors.

## Installation

### HACS (recommended)

1. Add this repository to HACS under Custom repositories.
2. Select category: Integration.
3. Install MikroTik WiFi Clients from HACS.
4. Restart Home Assistant.

### Manual installation

1. Download this repository.
2. Copy the folder:

custom_components/mikrotik_wifi_clients

into:

/config/custom_components/

3. Restart Home Assistant.

## Configuration

This integration uses Home Assistant UI configuration and does not require YAML.

1. Open:

Settings → Devices & Services → Add Integration

2. Search for:

MikroTik WiFi Clients

3. Enter:

- MikroTik router address
- Username
- Password
- SSL settings
- Certificate verification preference

Multiple MikroTik routers can be added.

The integration options let you configure the polling interval and independently enable or disable Wi-Fi client sensors, Ethernet interface sensors, and Wi-Fi interface sensors. All entities are enabled by default.

## Supported entities

Each WiFi client is created as a separate Home Assistant device.

### WiFi information

- Signal strength
- SSID
- Interface
- Band
- Authentication type
- Connection uptime
- Last activity
- Connected status

### Traffic statistics

- TX rate
- RX rate
- TX throughput
- RX throughput
- TX bytes
- RX bytes
- Total bytes (TX + RX)
- TX packets
- RX packets

### Client information

- MAC address
- IP address (from MikroTik ARP table)
- Hostname (when available)

### Router interfaces

The `ether1`–`ether5` and `wifi1`–`wifi2` interfaces are created as separate Home Assistant devices linked to the router. Interface entities include link status, RX/TX byte and packet counters, and RX/TX rates calculated from counter changes between polls.

The router device also exposes a `Scan Interval` sensor showing the active coordinator polling interval in seconds.

## Features

- Uses MikroTik RouterOS REST API.
- Reads clients from /rest/interface/wifi/registration-table
- Reads interface status and counters from /rest/interface
- Resolves IP addresses using /rest/ip/arp
- Automatically creates devices for discovered WiFi clients.
- Keeps known clients when they disconnect.
- Supports multiple MikroTik routers.
- Uses Home Assistant aiohttp session.
- No YAML configuration required.

## Requirements

- MikroTik RouterOS 7.x
- REST API enabled
- WiFi package with registration table support
- User permissions:
  - /interface/wifi
  - /interface
  - /ip/arp
  - /ip/dhcp-server/lease

## Notes

- Client hostnames depend on information provided by the device.
- Some devices do not send hostname information. In this case MAC address is used.
- IP address detection depends on ARP table availability.
- Updates are performed periodically.

## Roadmap

Planned improvements:

- Better device naming
- Vendor lookup by MAC address
- Network traffic dashboard
- Network topology view

## License

MIT License