.PHONY: build up down test clean

build:
	docker-compose build

up:
	docker-compose up -d

down:
	docker-compose down

test:
	docker-compose exec rag-api pytest /app/tests

clean:
	docker-compose down -v
	rm -rf __pycache__
	rm -rf .pytest_cache
