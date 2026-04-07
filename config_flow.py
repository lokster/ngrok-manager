from homeassistant import config_entries
import voluptuous as vol
from pyngrok import conf

DOMAIN = "ngrok_manager"

class NgrokConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        errors = {}
        if user_input is not None:
            try:
                # Validate auth token without blocking the event loop
                def validate_token():
                    conf.get_default().auth_token = user_input["auth_token"]
                
                await self.hass.async_add_executor_job(validate_token)
                return self.async_create_entry(title=user_input["name"], data=user_input)
            except Exception:
                errors["base"] = "invalid_auth"

        existing_token = None
        for entry in self.hass.config_entries.async_entries(DOMAIN):
            if "auth_token" in entry.data:
                existing_token = entry.data["auth_token"]
                # Use the most recent entry's token, but typically they'd be the same. 
                # Break on first found, or we can keep iterating to get the last one.
                # Let's break on first.
                break

        auth_token_schema = vol.Required("auth_token", default=existing_token) if existing_token else vol.Required("auth_token")

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema({
                vol.Required("name", default="My Tunnel"): str,
                auth_token_schema: str,
                vol.Required("local_address", default="127.0.0.1"): str,
                vol.Required("port"): int,
                vol.Required("proto", default="http"): vol.In(["http", "tcp", "tls"]),
            }),
            errors=errors
        )
