import pytest
from django.urls import reverse


@pytest.mark.django_db
def test_about_page_credits_the_authors(client):
    response = client.get(reverse("about"))
    assert response.status_code == 200
    assert "Arash Massoudieh" in response.content.decode()


@pytest.mark.django_db
def test_home_and_footer_link_to_about(client):
    body = client.get("/").content.decode()
    assert reverse("about") in body
    assert "Created by" in body
