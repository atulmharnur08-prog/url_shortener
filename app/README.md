# URL Shortener Service

## Run Server

uvicorn app.main:app --reload

## API Endpoints

POST /shorten

GET /{short_code}

GET /stats/{short_code}

## Sample Curl

curl -X POST "http://127.0.0.1:8000/shorten" \
-H "Content-Type: application/json" \
-d '{"long_url":"https://google.com"}'