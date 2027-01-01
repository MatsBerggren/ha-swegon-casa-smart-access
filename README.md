# Swegon Casa Smart Access for Home Assistant

Monitor and control a Swegon Casa ventilation unit locally through its Smart Access module. The integration does not require the Swegon cloud.

This project is based on [TMschar/ha-swegon-casa-smart-access](https://github.com/TMschar/ha-swegon-casa-smart-access) and is distributed under the Apache 2.0 license.

## Features

- Temperature, humidity, fan speed and ventilation level sensors.
- Current operating mode, fireplace and travel status, and boost countdown.
- Controls for operating mode, fireplace, travel, humidity control, summer night cooling and supply temperature setpoint.
- One Home Assistant device grouping the integration entities.
- Configurable polling interval from 15 to 3,600 seconds, with a default of 30 seconds. Change it in the integration's configuration after setup.

The values available depend on the ventilation unit and its configuration.

## Installation

Add `https://github.com/MatsBerggren/ha-swegon-casa-smart-access` to Home Assistant Marketplace using **Add from link** and select **Install**. Restart Home Assistant when prompted. On older Home Assistant versions, add it as a custom integration repository in HACS.

Alternatively, download the source archive of the [latest release](https://github.com/MatsBerggren/ha-swegon-casa-smart-access/releases) and copy its `custom_components/swegon_casa` directory to your Home Assistant configuration's `custom_components` directory, then restart Home Assistant.

## Configuration

In **Settings > Devices & services**, add **Swegon Casa Smart Access** and enter the module's IP address or hostname, username and password. The credentials are provided with the Smart Access module.

## Support

Report problems or request features in [GitHub Issues](https://github.com/MatsBerggren/ha-swegon-casa-smart-access/issues). Include the Home Assistant version and relevant logs, and remove credentials and private network details before sharing them.

This project is not affiliated with Swegon or Home Assistant.
