from homeassistant.components.switch import SwitchEntity
from pyngrok import ngrok, conf
import logging

_LOGGER = logging.getLogger(__name__)

async def async_setup_entry(hass, config_entry, async_add_entities):
    """Set up the switch platform."""
    async_add_entities([NgrokTunnelSwitch(config_entry)])

class NgrokTunnelSwitch(SwitchEntity):
    def __init__(self, config_entry):
        self._name = config_entry.data["name"]
        self._addr = config_entry.data["local_address"]
        self._port = config_entry.data["port"]
        self._proto = config_entry.data["proto"]
        self._token = config_entry.data["auth_token"]
        
        self._public_url = None
        self._is_on = False
        self._tunnel = None
        
        # A unique ID is recommended for entities created via config flows
        self._attr_unique_id = f"{config_entry.entry_id}_ngrok_switch"

    @property
    def name(self): 
        return f"Ngrok {self._name}"

    @property
    def is_on(self): 
        return self._is_on

    @property
    def extra_state_attributes(self):
        return {"public_url": self._public_url, "local_target": f"{self._addr}:{self._port}"}

    def turn_on(self, **kwargs):
        """Turn on the switch (start tunnel). This runs in a thread."""
        conf.get_default().auth_token = self._token
        try:
            self._tunnel = ngrok.connect(f"{self._addr}:{self._port}", proto=self._proto)
            self._public_url = self._tunnel.public_url
            self._is_on = True
        except Exception as e:
            _LOGGER.error("Failed to start ngrok tunnel: %s", e)
            self._is_on = False
            self._public_url = None
        self.schedule_update_ha_state()

    def turn_off(self, **kwargs):
        """Turn off the switch (stop tunnel). This runs in a thread."""
        if self._tunnel:
            try:
                ngrok.disconnect(self._tunnel.public_url)
            except Exception as e:
                _LOGGER.error("Failed to disconnect ngrok tunnel: %s", e)
            self._tunnel = None
        self._public_url = None
        self._is_on = False
        self.schedule_update_ha_state()
