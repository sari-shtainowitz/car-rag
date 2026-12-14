from rag.chunking import Chunk
from rag.answer import Answer, Citation, verify_citations

chunks = [
    Chunk("warranty-2025#1", "warranty-2025",
          "מדיניות אחריות › תקופת האחריות\nכל רכב חדש של החברה מקבל אחריות יצרן ל־7 שנים\nאו ל־150,000 ק״מ.",
          {}),
]

answer = Answer(
    answer="האחריות היא ל-7 שנים.",
    insufficient_context=False,
    citations=[
        Citation(chunk_id="warranty-2025#1", quote="מקבל אחריות יצרן ל־7 שנים"),                 # 1. good
        Citation(chunk_id="warranty-2025#1", quote="ל־7 שנים או ל־150,000 ק״מ"),               # 2. good, crosses a newline
        Citation(chunk_id="warranty-2025#1", quote="מקבל אחריות יצרן ל־10 שנים"),                # 3. bad: invented number
        Citation(chunk_id="warranty-2023#1", quote="מקבל אחריות יצרן ל־7 שנים"),                 # 4. bad: chunk not sent
    ],
)

bad = verify_citations(answer, chunks)
print(f"{len(bad)} bad citations:")
for c in bad:
    print(" -", c.chunk_id, "|", c.quote)