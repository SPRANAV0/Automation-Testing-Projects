"""CRUD tests for the /posts resource of JSONPlaceholder, a free fake REST API.

The API accepts write requests but does not save them, so each test checks
the response to its own request.
"""
import pytest
import requests

TIMEOUT = 10
NEW_POSTS = [
    {"userId": 1, "title": "One Piece", "body": "Pirate"},
    {"userId": 2, "title": "Naruto", "body": "Ninja"},
]


@pytest.fixture(scope="session")
def posts_url(request):
    return request.config.getoption("--api-url").rstrip("/") + "/posts"


def test_get_all_posts(posts_url):
    response = requests.get(posts_url, timeout=TIMEOUT)

    assert response.status_code == 200
    assert len(response.json()) == 100


def test_get_single_post(posts_url):
    response = requests.get(f"{posts_url}/1", timeout=TIMEOUT)

    assert response.status_code == 200
    assert response.json()["id"] == 1
    assert {"userId", "title", "body"} <= response.json().keys()


def test_get_missing_post(posts_url):
    response = requests.get(f"{posts_url}/9999", timeout=TIMEOUT)

    assert response.status_code == 404


@pytest.mark.parametrize("post", NEW_POSTS, ids=lambda post: post["title"])
def test_create_post(posts_url, post):
    response = requests.post(posts_url, json=post, timeout=TIMEOUT)

    assert response.status_code == 201
    created = response.json()
    assert created.pop("id")
    assert created == post


def test_replace_post(posts_url):
    post = {"id": 1, "userId": 2, "title": "Updated title", "body": "Updated body"}

    response = requests.put(f"{posts_url}/1", json=post, timeout=TIMEOUT)

    assert response.status_code == 200
    assert response.json() == post


def test_update_post_title(posts_url):
    response = requests.patch(f"{posts_url}/1", json={"title": "New title"}, timeout=TIMEOUT)

    assert response.status_code == 200
    assert response.json()["title"] == "New title"
    assert response.json()["body"]


def test_delete_post(posts_url):
    response = requests.delete(f"{posts_url}/1", timeout=TIMEOUT)

    assert response.status_code == 200
