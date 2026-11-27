from __future__ import annotations

from homeassistant.components.binary_sensor import BinarySensorDeviceClass, BinarySensorEntityDescription
from homeassistant.components.sensor import SensorDeviceClass, SensorEntityDescription, SensorStateClass
from homeassistant.const import (
    CONF_PASSWORD,
    CONF_SCAN_INTERVAL,
    CONF_USERNAME,
    CONF_VERIFY_SSL,
    UnitOfDataRate,
    UnitOfInformation,
    UnitOfTime,
)

DOMAIN = "mikrotik_wifi_clients"
LOGGER_NAME = "mikrotik_wifi_clients"
PLATFORMS = ["sensor", "binary_sensor"]

CONF_BASE_URL = "base_url"
CONF_USE_SSL = "use_ssl"
DEFAULT_SCAN_INTERVAL = 30
REST_ENDPOINT_REGISTRATION_TABLE = "/rest/interface/wifi/registration-table"
REST_ENDPOINT_ARP = "/rest/ip/arp"
REST_ENDPOINT_DHCP_LEASE = "/rest/ip/dhcp-server/lease"
REST_ENDPOINT_INTERFACES = "/rest/interface"
SENSOR_DESCRIPTION_MAP: dict[str, dict[str, object]] = {
    "signal": {
        "name": "Signal",
        "icon": "mdi:wifi",
        "device_class": SensorDeviceClass.SIGNAL_STRENGTH,
        "native_unit_of_measurement": "dBm",
        "state_class": SensorStateClass.MEASUREMENT,
    },
    "tx_rate": {
        "name": "TX Rate",
        "icon": "mdi:upload",
        "native_unit_of_measurement": UnitOfDataRate.MEGABITS_PER_SECOND,
        "state_class": SensorStateClass.MEASUREMENT,
    },
    "rx_rate": {
        "name": "RX Rate",
        "icon": "mdi:download",
        "native_unit_of_measurement": UnitOfDataRate.MEGABITS_PER_SECOND,
        "state_class": SensorStateClass.MEASUREMENT,
    },
    "tx_throughput": {
        "name": "TX Throughput",
        "icon": "mdi:upload-network",
        "native_unit_of_measurement": UnitOfDataRate.MEGABITS_PER_SECOND,
        "state_class": SensorStateClass.MEASUREMENT,
        "suggested_display_precision": 1,
    },
    "rx_throughput": {
        "name": "RX Throughput",
        "icon": "mdi:download-network",
        "native_unit_of_measurement": UnitOfDataRate.MEGABITS_PER_SECOND,
        "state_class": SensorStateClass.MEASUREMENT,
        "suggested_display_precision": 1,
    },
    "tx_bytes": {
        "name": "TX Bytes",
        "icon": "mdi:upload",
        "native_unit_of_measurement": UnitOfInformation.BYTES,
        "state_class": SensorStateClass.TOTAL_INCREASING,
    },
    "rx_bytes": {
        "name": "RX Bytes",
        "icon": "mdi:download",
        "native_unit_of_measurement": UnitOfInformation.BYTES,
        "state_class": SensorStateClass.TOTAL_INCREASING,
    },
    "total_bytes": {
        "name": "Total Bytes",
        "icon": "mdi:swap-vertical",
        "native_unit_of_measurement": UnitOfInformation.BYTES,
        "state_class": SensorStateClass.TOTAL_INCREASING,
    },
    "tx_packets": {
        "name": "TX Packets",
        "icon": "mdi:swap-vertical",
        "state_class": SensorStateClass.TOTAL_INCREASING,
    },
    "rx_packets": {
        "name": "RX Packets",
        "icon": "mdi:swap-vertical",
        "state_class": SensorStateClass.TOTAL_INCREASING,
    },
    "ssid": {
        "name": "SSID",
        "icon": "mdi:wifi",
    },
        "ip": {
        "name": "IP Address",
        "icon": "mdi:ip",
    },
    "interface": {
        "name": "Interface",
        "icon": "mdi:ethernet",
    },
    "band": {
        "name": "Band",
        "icon": "mdi:signal-variant",
    },
    "auth_type": {
        "name": "Auth Type",
        "icon": "mdi:lock",
    },
    "uptime": {
        "name": "Uptime",
        "icon": "mdi:timer",
        "device_class": SensorDeviceClass.DURATION,
        "native_unit_of_measurement": "s",
        "state_class": SensorStateClass.MEASUREMENT,
    },
    "last_activity": {
        "name": "Last Activity",
        "icon": "mdi:clock-time-four",
    },
}

SENSOR_DESCRIPTIONS: tuple[SensorEntityDescription, ...] = tuple(
    SensorEntityDescription(key=key, **description)
    for key, description in SENSOR_DESCRIPTION_MAP.items()
)

INTERFACE_SENSOR_DESCRIPTIONS: tuple[SensorEntityDescription, ...] = (
    SensorEntityDescription(
        key="rx_bytes",
        name="RX Bytes",
        icon="mdi:download",
        native_unit_of_measurement=UnitOfInformation.BYTES,
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    SensorEntityDescription(
        key="tx_bytes",
        name="TX Bytes",
        icon="mdi:upload",
        native_unit_of_measurement=UnitOfInformation.BYTES,
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    SensorEntityDescription(
        key="rx_packets",
        name="RX Packets",
        icon="mdi:download-network",
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    SensorEntityDescription(
        key="tx_packets",
        name="TX Packets",
        icon="mdi:upload-network",
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    SensorEntityDescription(
        key="rx_rate",
        name="RX Rate",
        icon="mdi:download-network",
        native_unit_of_measurement=UnitOfDataRate.MEGABITS_PER_SECOND,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=2,
    ),
    SensorEntityDescription(
        key="tx_rate",
        name="TX Rate",
        icon="mdi:upload-network",
        native_unit_of_measurement=UnitOfDataRate.MEGABITS_PER_SECOND,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=2,
    ),
)

ENTITY_OPTION_LABELS = {
    **{
        f"enable_wifi_client_sensor_{description.key}": description.name
        for description in SENSOR_DESCRIPTIONS
    },
    "enable_wifi_client_binary_connected": "Wi-Fi client: Connected",
    **{
        f"enable_ethernet_interface_sensor_{description.key}": description.name
        for description in INTERFACE_SENSOR_DESCRIPTIONS
    },
    "enable_ethernet_interface_binary_link": "Ethernet interface: Link",
    **{
        f"enable_wifi_interface_sensor_{description.key}": description.name
        for description in INTERFACE_SENSOR_DESCRIPTIONS
    },
    "enable_wifi_interface_binary_link": "Wi-Fi interface: Link",
}

SCAN_INTERVAL_SENSOR_DESCRIPTION = SensorEntityDescription(
    key="scan_interval",
    name="Scan Interval",
    icon="mdi:timer-sync",
    native_unit_of_measurement=UnitOfTime.SECONDS,
)

BINARY_SENSOR_DESCRIPTIONS = (
    BinarySensorEntityDescription(
        key="connected",
        name="Connected",
        device_class=BinarySensorDeviceClass.CONNECTIVITY,
    ),
)

DEFAULT_ENTRY_DATA = {
    CONF_VERIFY_SSL: True,
    CONF_USE_SSL: True,
}
