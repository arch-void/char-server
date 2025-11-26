from pgvector.django import CosineDistance

from apps.embeddings.models import KnowledgeEntry
from apps.embeddings.utils import get_embedding

THRESHOLD = 0.75


def search(query):
    query_embedding = get_embedding(query)
    return (
        KnowledgeEntry.objects.annotate(
            distance=CosineDistance("embedding", query_embedding)
        )
        .order_by("distance")
        .filter(distance__lt=0.70)[:10]
    )
