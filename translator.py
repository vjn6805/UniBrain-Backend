from collections import Counter
import re

def compress_query(query: str, max_keywords: int = 10) -> str:
    """
    Compress a query by extracting the most important keywords.
    
    Args:
        query (str): The original user query.
        max_keywords (int): Maximum number of keywords to keep.
    
    Returns:
        str: A compressed version of the query.
    """
    
    query = query.lower()
    query = re.sub(r"[^\w\s]", "", query)

    words = query.split()

    stop_words = {
        "the", "is", "are", "a", "an", "to", "in", "on", "for", "of", 
        "and", "or", "with", "what", "which", "who", "where", "when", "how"
    }

    filtered_words = [w for w in words if w not in stop_words]
    
    freq = Counter(filtered_words)

    top_keywords = [word for word, _ in freq.most_common(max_keywords)]

    compressed = " ".join(top_keywords)

    return compressed if compressed else query  # fallback to original if empty