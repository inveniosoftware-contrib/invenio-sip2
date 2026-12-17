#
# INVENIO-SIP2
# Copyright (C) 2020 UCLouvain
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as published by
# the Free Software Foundation, version 3 of the License.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU Affero General Public License for more details.
#
# You should have received a copy of the GNU Affero General Public License
# along with this program. If not, see <http://www.gnu.org/licenses/>.

"""Server test."""

import os
import signal
import socket
import threading
import time
from unittest.mock import MagicMock

import pytest

from invenio_sip2.datastore import Sip2RedisDatastore
from invenio_sip2.records.record import Server
from invenio_sip2.server import SocketEventListener, SocketServer


def test_set_selector_events_mask_invalid_mode():
    """Test _set_selector_events_mask raises ValueError for invalid mode."""
    listener = object.__new__(SocketEventListener)
    listener.selector = MagicMock()
    listener.sock = MagicMock()
    with pytest.raises(ValueError, match="Invalid events mask mode"):
        listener._set_selector_events_mask("invalid")  # noqa: SLF001


def request_stop(app):
    """Request the stop from another process, here a thread."""
    with app.app_context():
        Server.find_server(server_name="requested").request_stop()


def test_socket_server_stops_on_request(app):
    """A stop requested through the datastore shuts the server down."""
    handlers = signal.getsignal(signal.SIGINT), signal.getsignal(signal.SIGTERM)
    try:
        with app.app_context():
            Sip2RedisDatastore(app).flush()
            server = SocketServer(
                "requested",
                host="127.0.0.1",
                port=0,
                remote="test",
                process_id=os.getpid(),
            )
            requester = threading.Timer(0.5, request_stop, args=(app,))
            requester.start()
            start = time.monotonic()
            server.run()
            requester.join()
            assert time.monotonic() - start < 5
            assert not Server.find_server(server_name="requested").is_running
    finally:
        signal.signal(signal.SIGINT, handlers[0])
        signal.signal(signal.SIGTERM, handlers[1])


@pytest.mark.skip(reason="Remove this when github actions problem is fixed")
def test_socket_server(app, dummy_socket_server, selfckeck_login_message):
    """Test socket server"""
    with app.app_context():
        # test client connection
        client = socket.socket()
        client.connect(("127.0.0.1", 3006))
        client.settimeout(1)
        client.sendall(selfckeck_login_message)
        client.close()
