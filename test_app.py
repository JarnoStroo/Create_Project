from app import app

# Test de werking van de health check.
def test_health():
    # App aanroepen zonder server.
    client = app.test_client()
    # health pagina opvragen en antwoord bewaren.
    response = client.get("/health") 
    # Statuscode 200 betekent: verzoek gelukt.
    assert response.status_code == 200
    # De inhoud moet precies deze JSON zijn.
    assert response.get_json() == {"status": "ok"}