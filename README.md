# Ngrok Tunnel Manager (Home Assistant Custom Component)

This is a custom component for Home Assistant that allows you to configure, manage, and toggle [ngrok](https://ngrok.com/) tunnels directly from within Home Assistant as Switch entities.

When the switch is turned on, it establishes a tunnel to a specified local address and port, exposing it to the internet. When turned off, it disconnects the tunnel.

## Installation

1. Create a `custom_components` directory in your Home Assistant configuration directory if it doesn't already exist.
2. Copy the `ngrok_manager` directory into your `custom_components` directory.
   The path should look like this: `<config_dir>/custom_components/ngrok_manager/`
3. Restart Home Assistant.

## Configuration

This integration is configured via the Home Assistant User Interface.

1. Go to **Settings** -> **Devices & Services**.
2. Click **+ Add Integration** in the bottom right corner.
3. Search for **Ngrok Tunnel Manager** and select it.
4. Fill in the required details:
   * **Name**: The name for your tunnel switch (e.g., "My Tunnel").
   * **Auth Token**: Your ngrok authentication token (get this from your ngrok dashboard).
   * **Local Address**: The local IP address you want to expose (default is `127.0.0.1`).
   * **Port**: The local port you want to expose.
   * **Proto**: The protocol to use (`http`, `tcp`, or `tls`).

## Dashboard Setup

To easily control the tunnel and see its public URL, you can add a custom card to your Home Assistant dashboard. Standard Switch cards don't show attributes like the URL natively, so using a Vertical Stack with an Entities card and a Markdown card is recommended.

Here is an example YAML configuration for your dashboard. **Make sure to replace `switch.ngrok_tunnel_1` with the actual entity ID of your ngrok switch.**

```yaml
type: vertical-stack
title: ngrok тунел 1
cards:
  - type: entities
    entities:
      - entity: switch.ngrok_tunnel_1
    state_color: false
    show_header_toggle: false
  - type: markdown
    content: >-
      {% if is_state('switch.ngrok_tunnel_1', 'on') %}
      ### 🟢 Tunnel is Online
      **Address:** {{ state_attr('switch.ngrok_tunnel_1', 'public_url') }}
      **Local Address**: {{ state_attr('switch.ngrok_tunnel_1', 'local_target') }}
      {% else %}
      ### 🔴 Tunnel is Offline

      {% endif %}
```

### Steps to add this card:
1. Go to your Home Assistant dashboard.
2. Click the **pencil icon** (Edit Dashboard) in the top right corner.
3. Click **+ Add Card** at the bottom right.
4. Scroll down and choose **Manual** (at the very bottom).
5. Paste the YAML code above (remembering to update the entity ID).
6. Click **Save**.
