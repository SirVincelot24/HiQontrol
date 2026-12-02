#!/usr/bin/python
# *- coding: utf-8 -*
"""Prototype UDP packet sniffer for soundcraft VU meter protocol."""

__author__ = 'Raphaël Doursenaud'

import logging
import socket
import sys
import binascii

IPV4 = ''
PORT = 3333

logger = logging.getLogger(__name__)


def main(argv):
    s = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_UDP)
    s.bind((IPV4, PORT))

    while True:
        packet, address = s.recvfrom(65536)
        parse_packet(packet)


# noinspection PyArgumentList
def parse_packet(packet):
    logger.debug("Packet size: ", end="")
    logger.debug(sys.getsizeof(packet))
    logger.debug("Packet content: ", end="")
    logger.debug(binascii.hexlify(packet))

if __name__ == "__main__":
    main(sys.argv)
