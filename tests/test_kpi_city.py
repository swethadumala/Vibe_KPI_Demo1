import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.kpi_city import city_kpi

def test_happy_path():
    result = city_kpi("Mumbai")
    assert result[0] == 3  # 3 customers in Mumbai
    assert result[1] > 0   # avg_spend should be positive
    assert result[3] > 0   # avg_spend_rounded should be positive

def test_injection_attempt():
    result = city_kpi("Mumbai' OR 1=1 --")
    assert result is None  # Should return None (injection blocked by allowlist)

def test_unknown_city():
    result = city_kpi("UnknownCity")
    assert result is None  # Should return None (city not in allowlist)
