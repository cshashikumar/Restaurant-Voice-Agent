import requests
import os
import logging
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)

class BlandAIClient:
    """Client for interacting with BlandAI API"""

    def __init__(self):
        # Try both possible environment variable names
        self.api_key = os.getenv('BLAND_API_KEY') or os.getenv('BLANDAI_API_KEY')
        self.base_url = "https://api.bland.ai/v1"

        if not self.api_key:
            raise ValueError("BLAND_API_KEY or BLANDAI_API_KEY environment variable is required")

    def _get_knowledge_bases_for_context(self, restaurant_context: str) -> list[str]:
        """
        Get knowledge base IDs based on restaurant context

        Args:
            restaurant_context: "quartiere", "kaanchipa", or "both"

        Returns:
            List of knowledge base IDs
        """
        kb_ids = []

        if restaurant_context.lower() in ["quartiere", "both"]:
            # Add Quartiere knowledge bases
            quartiere_kbs = [
                'RESTAURANT_KB',  # Main Quartiere KB
                'THE_QUARTIERE_DESSERTS',
                'THE_QUARTIERE_HAPPY_HOUR',
                'THE_QUARTIERE_DINNER'
            ]
            for var_name in quartiere_kbs:
                value = os.getenv(var_name)
                if value and value.startswith('KB-'):
                    kb_ids.append(value)

        if restaurant_context.lower() in ["kaanchipa", "both"]:
            # Add Kaanchipa knowledge base
            kaanchipa_kb = os.getenv('THE_KAANCHIPA_RESTAURANT')
            if kaanchipa_kb and kaanchipa_kb.startswith('KB-'):
                kb_ids.append(kaanchipa_kb)

        # De-duplicate while preserving order
        seen = set()
        kb_ids_unique = []
        for kb in kb_ids:
            if kb not in seen:
                kb_ids_unique.append(kb)
                seen.add(kb)

        return kb_ids_unique

    def make_call(self, phone_number: str, message: str, restaurant_context: str = "both", **kwargs) -> Dict[str, Any]:
        """
        Make a voice call using BlandAI API

        Args:
            phone_number: The phone number to call (with country code)
            message: The message/task for the voice agent
            restaurant_context: Which restaurant to represent ("quartiere", "kaanchipa", or "both")
            **kwargs: Additional parameters for the call

        Returns:
            Dict containing the API response
        """
        try:
            url = f"{self.base_url}/calls"

            headers = {
                'Content-Type': 'application/json',
                'authorization': self.api_key
            }

            # Default call parameters - using minimal required fields first
            call_data = {
                "phone_number": phone_number,
                "task": message,
                "first_sentence": message,  # Agent will speak this immediately
                "wait_for_greeting": False  # Don't wait for caller to speak first
            }

            # Add knowledge bases based on restaurant context
            kb_ids = self._get_knowledge_bases_for_context(restaurant_context)
            if kb_ids:
                call_data["tools"] = kb_ids
                logger.info(f"Added knowledge base tools for {restaurant_context}: {kb_ids}")

            # Add optional parameters only if they have valid values
            if 'voice' in kwargs and kwargs['voice']:
                call_data["voice"] = kwargs['voice']
            if 'language' in kwargs and kwargs['language']:
                call_data["language"] = kwargs['language']
            if 'wait_for_greeting' in kwargs:
                call_data["wait_for_greeting"] = kwargs['wait_for_greeting']
            if 'first_sentence' in kwargs and kwargs['first_sentence']:
                call_data["first_sentence"] = kwargs['first_sentence']
            if 'temperature' in kwargs and kwargs['temperature'] is not None:
                call_data["temperature"] = kwargs['temperature']
            if 'interruption_threshold' in kwargs and kwargs['interruption_threshold'] is not None:
                call_data["interruption_threshold"] = kwargs['interruption_threshold']
            if 'record' in kwargs:
                call_data["record"] = kwargs['record']
            if 'noise_cancellation' in kwargs:
                call_data["noise_cancellation"] = kwargs['noise_cancellation']
            if 'block_interruptions' in kwargs:
                call_data["block_interruptions"] = kwargs['block_interruptions']
            if 'max_duration' in kwargs and kwargs['max_duration']:
                call_data["max_duration"] = kwargs['max_duration']
            if 'webhook' in kwargs and kwargs['webhook']:
                call_data["webhook"] = kwargs['webhook']
            if 'metadata' in kwargs and kwargs['metadata']:
                call_data["metadata"] = kwargs['metadata']

            # Add optional parameters if provided
            if 'from' in kwargs:
                call_data['from'] = kwargs['from']
            if 'timezone' in kwargs:
                call_data['timezone'] = kwargs['timezone']
            if 'start_time' in kwargs:
                call_data['start_time'] = kwargs['start_time']
            if 'transfer_phone_number' in kwargs:
                call_data['transfer_phone_number'] = kwargs['transfer_phone_number']

            logger.info(f"Making BlandAI call to {phone_number}")
            logger.info(f"Call data being sent: {call_data}")
            logger.info(f"Headers: {headers}")

            response = requests.post(url, headers=headers, json=call_data, timeout=30)
            response.raise_for_status()

            result = response.json()
            logger.info(f"BlandAI call successful: {result}")

            return {
                'success': True,
                'data': result,
                'call_id': result.get('call_id'),
                'status': result.get('status', 'queued')
            }

        except requests.exceptions.RequestException as e:
            logger.error(f"BlandAI API request failed: {str(e)}")

            # Get more detailed error information
            error_details = {
                'success': False,
                'error': f"API request failed: {str(e)}",
                'status_code': getattr(e.response, 'status_code', None)
            }

            # Try to get the response body for more details
            if hasattr(e, 'response') and e.response is not None:
                try:
                    error_response = e.response.json()
                    error_details['api_error'] = error_response
                    logger.error(f"BlandAI API error response: {error_response}")
                except:
                    error_details['response_text'] = e.response.text
                    logger.error(f"BlandAI API error text: {e.response.text}")

            return error_details
        except Exception as e:
            logger.error(f"Unexpected error in BlandAI call: {str(e)}")
            return {
                'success': False,
                'error': f"Unexpected error: {str(e)}"
            }

    def get_call_status(self, call_id: str) -> Dict[str, Any]:
        """
        Get the status of a call

        Args:
            call_id: The call ID to check

        Returns:
            Dict containing the call status
        """
        try:
            url = f"{self.base_url}/calls/{call_id}"

            headers = {
                'authorization': self.api_key
            }

            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()

            result = response.json()
            logger.info(f"Call status retrieved for {call_id}: {result}")

            return {
                'success': True,
                'data': result
            }

        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to get call status for {call_id}: {str(e)}")
            return {
                'success': False,
                'error': f"Failed to get call status: {str(e)}",
                'status_code': getattr(e.response, 'status_code', None)
            }
        except Exception as e:
            logger.error(f"Unexpected error getting call status: {str(e)}")
            return {
                'success': False,
                'error': f"Unexpected error: {str(e)}"
            }
