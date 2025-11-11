"""
MarketCheckClient: Integration with MarketCheck vehicle inventory API.

MarketCheck provides real-time vehicle listing data from thousands of dealerships.
This client abstracts API interactions and makes it easy to extend with new endpoints.

Setup: Sign up for free trial at https://www.marketcheck.com (500 requests/month)
"""

import logging

import requests

from Config.Constants import PARAM_INPUT, PARAM_FIELD, TAXONOMY_ENDPOINT, PARAM_MODEL, PARAM_API_KEY, PARAM_YEAR, \
    PARAM_MAKE

logger = logging.getLogger(__name__)
class MarketCheckClient:
    """
    Client for querying MarketCheck vehicle inventory APIS
    """
    def __init__(self, api_key):
        self.api_key = api_key
        # TODO This should be user driven, but for right now we're hardcoding

    def retrieve_vehicle_make_registry(self):
        model_params = {
            PARAM_INPUT: "",
            PARAM_FIELD: "make",
        }
        result = self._call_api(TAXONOMY_ENDPOINT, model_params)
        return result


    def retrieve_vehicle_model_information(self, make: str):
        model_params = {
            PARAM_INPUT: "",
            PARAM_FIELD: "model",
            PARAM_MAKE: make
        }
        result = self._call_api(TAXONOMY_ENDPOINT, model_params)
        return result

    def _call_api(self, endpoint: str, params: dict) -> dict:
        """
        Central wrapper for all MarketCheck API requests.

        This design pattern makes it easy to extend with new endpoints.
        Just pass the endpoint URL and params; the wrapper handles auth,
        error handling, and response parsing.

        Future Endpoints:
            - /search/count (inventory size estimates)
            - /build/specs (detailed build info)
            - /compare (vehicle comparison)

        Args:
            endpoint: Full MarketCheck API endpoint URL
            params: Query parameters (merged with base params).

        Returns:
            dict: Parsed JSON response
        """
        final_params = {**self._base_params(), **params}
        response = requests.get(endpoint, params=final_params)
        response.raise_for_status()
        return response.json()


    def _base_params(self) -> dict:
        return {
            # TODO: API Key should be passed at client init, not per API runtime Call.
            PARAM_API_KEY: self.api_key,
            PARAM_YEAR: "2025",
        }