"""Config flow for Swegon Casa integration."""

import logging
from typing import Any

import voluptuous as vol
from homeassistant import config_entries
from homeassistant.const import CONF_HOST, CONF_PASSWORD, CONF_USERNAME
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .client import SwegonCasaClient
from .const import DOMAIN

_LOGGER = logging.getLogger(__name__)

STEP_USER_DATA_SCHEMA = vol.Schema(
    {
        vol.Required(CONF_HOST): str,
        vol.Required(CONF_USERNAME): str,
        vol.Required(CONF_PASSWORD): str,
    }
)

CONFIG_SCHEMA = vol.Schema({DOMAIN: vol.Schema({})}, extra=vol.ALLOW_EXTRA)


class SwegonCasaConfigFlow(confió_9¶‰ËkºwµçAMÕµµ•É9¥¡Ñ½½±¥¹5½‘•Ì¹!% è€Ì°4(€€€€€€€€€€€MÕµµ•É9¥¡Ñ½½±¥¹5½‘•Ì¹U10è€Ğ°4(€€€€€€€€€€€MÕµµ•É9¥¡Ñ½½±¥¹5½‘•Ì¹UMHè€Ô°4(€€€€€€€ô4(4(€€€€€€€Ù…±Õ”€ô½½±¥¹}µ½‘•}É•Ù•ÉÍ•}µ…À¹•Ğ¡½ÁÑ¥½¸°€À¤4(€€€€€€€…İ…¥ĞÍ•±˜¹±¥•¹Ğ¹Í•Ñ}Ù…±Õ” 4(€€€€€€€€€€€ÍÑÈ¡Mİ•½¹=‰©•Ñ%¹MU55I}9%!Q}==1%9}5=¤°Ù…±Õ”4(€€€€€€€€¤4(