#!/home/amartin/bean-config/venv/bin/pytest 
import pytest
import requests

def test_i_can_access_pi_hole():
    response = requests.get("http://bean:50080/admin/")
    assert response.ok

def test_i_can_access_the_web():
    response = requests.get("https://www.aomartin.co.uk")
    assert response.ok

def test_i_can_bean_site():
    response = requests.get("https://bean.aomartin.co.uk")
    assert response.ok

def test_i_cannot_access_server_site():
    with pytest.raises(requests.ConnectionError):
        response = requests.get("https://server.aomartin.co.uk")
