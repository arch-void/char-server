cd ~/group-chat-backend && uv run python -c "from sentence_transformers import SentenceTransformer; model = SentenceTransformer('sentence-transformers/all-MiniLM-L12-v2'); model.save('static/all-MiniLM-L12-v2')"


docker run --name postgres -e POSTGRES_USER=postgres -e POSTGRES_PASSWORD=1234 -p 5432:5432 ankane/pgvector


uv pip install django
uv pip install django-cors-headers
uv pip install django_extensions
uv pip install django_rest_framework
uv pip install django-model-utils
uv pip install django_debug_toolbar

uv pip install requests
uv pip install psycopg2-binary



=======================
uv pip install pgvector

uv pip install sentence_transformers