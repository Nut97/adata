# -*- coding: utf-8 -*-
import unittest
from unittest.mock import Mock, patch

import requests

from adata.common.utils.sunrequests import SunRequests


class SunRequestsTestCase(unittest.TestCase):

    @patch('adata.common.utils.sunrequests.time.sleep', return_value=None)
    @patch('adata.common.utils.sunrequests.requests.request')
    def test_request_retries_after_connection_error(self, mock_request, _mock_sleep):
        success_response = Mock(status_code=200)
        mock_request.side_effect = [requests.exceptions.ConnectionError('boom'), success_response]

        res = SunRequests().request(url='http://example.com', times=2, retry_wait_time=1)

        self.assertIs(res, success_response)
        self.assertEqual(mock_request.call_count, 2)


if __name__ == '__main__':
    unittest.main()
