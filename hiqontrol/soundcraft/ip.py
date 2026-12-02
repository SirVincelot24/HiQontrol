# -*- coding: utf-8 -*-
"""Soundcraft extensions to the HiQnet protocol.

In order to build ViSi Remote, sending VU meters data was required.
Soundcraft added these network messages to the standard HiQnet.
"""

__author__ = 'Raphaël Doursenaud'

import binascii
import logging

from twisted.internet import protocol

VUMETER_IP_PORT = 3333

logger = logging.getLogger(__name__)

class VuMeterUDPPRotocol(protocol.DatagramProtocol):
    """Soundcraft VU Meter Twisted UDP protocol."""

    name = "SoundcraftUDP"

    def __init__(self, app):
        self.app = app

    def datagramReceived(self, data, addr):
        """Called when data is received.

        :param data: Received binary data
        :type data: bytearray
        :param addr: IPv4 address and port of the sender
        :type addr: tuple
        """
        (host, port) = addr

        logger.debug("<=")
        logger.debug(self.name + " data:")
        logger.debug(binascii.hexlify(data))
        logger.debug("from ", end="")
        logger.debug(host, end="")
        logger.debug(":", end="")
        logger.debug(port)

        # TODO: Process some more :)
        self.app.handle_message(data, host, self.name)
