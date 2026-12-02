import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from teleborsa_fetcher import fetcher


class FetcherTests(unittest.TestCase):
    def test_exports_historical_prices_before_other_chart_arrays(self):
        page = (
            '<script>const chart = {area1:[{data:{'
            'historical:[[1704067200000,.5],[1704153600000,-.25]]'
            '}}],area2:{series:[[9,8]]}};</script>'
        )

        with tempfile.TemporaryDirectory() as directory:
            filename = Path(directory) / 'prices'
            with patch('teleborsa_fetcher.requests.get') as get:
                get.return_value.status_code = 200
                get.return_value.text = page
                fetcher('https://www.teleborsa.it/example/grafico', str(filename))

            prices = json.loads(filename.with_suffix('.json').read_text())

        self.assertEqual(prices, [
            {'Date': '2024-01-01', 'Price': 0.5},
            {'Date': '2024-01-02', 'Price': -0.25},
        ])
