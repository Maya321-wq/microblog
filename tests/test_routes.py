def test_home_page(client):
    response = client.get('/', follow_redirects=True)
    assert response.status_code == 200
    assert b'Microblog' in response.data