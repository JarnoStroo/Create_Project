from app import app

# Test de werking van de health check.
def test_health():
    # App aanroepen zonder server.
    client = app.test_client()
    # Health pagina opvragen en antwoord bewaren.
    response = client.get("/health") 
    # Statuscode 200 betekent: verzoek gelukt.
    assert response.status_code == 200
    # De inhoud moet precies deze JSON zijn.
    assert response.get_json() == {"status": "ok"}

# Test de werking van de about pagina.
def test_about():
    client = app.test_client()
    response = client.get("/about")
    assert response.status_code == 200
    assert response.get_json() == {"naam": "Create_Project", "versie": "1.0"}