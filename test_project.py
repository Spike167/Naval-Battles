from unittest.mock import patch
import pytest
from project import get_direction, get_attack_position, get_aircraft_carrier_position, get_destroyer_position


def test_get_direction():
    with patch('builtins.input', side_effect=['horizontal', 'vertical', 'z', 't', 'V']):
        assert get_direction() == 'v'


def test_get_attack_position():
    with patch('builtins.input', side_effect=['K10', 'O7', 'T-7', 'A5']):
        assert get_attack_position() == 'A5'


def test_get_aircraft_carrier_position():
    with patch('builtins.input', side_effect=['D7', 'T10', 'D5']):
        assert get_aircraft_carrier_position('h', 5) == 'D5'


def test_get_destroyer_position():
    with patch('builtins.input', side_effect=['I6', 'Z12', 'N1', 'H7']):
        assert get_destroyer_position('v', 3) == 'H7'
