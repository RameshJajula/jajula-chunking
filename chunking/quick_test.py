from jajula_chunking import FixedSizeChunker, SentenceBasedChunker, ParagraphBasedChunker

print("🚀 Testing Fast Chunkers Only...")

# Test 1: FixedSizeChunker (instant)
print("\n1️⃣ Testing FixedSizeChunker...")
chunker = FixedSizeChunker(chunk_size=100, overlap=20)
text = "This is a test text for chunking. It should work properly now. This is another sentence to make it longer."
chunks = chunker.chunk(text)
print(f"✅ FixedSizeChunker: {len(chunks)} chunks created")
print(f"   First chunk: {chunks[0].content[:50]}...")

# Test 2: SentenceBasedChunker (fast)
print("\n2️⃣ Testing SentenceBasedChunker...")
sentence_chunker = SentenceBasedChunker()
sentence_chunks = sentence_chunker.chunk(text)
print(f"✅ SentenceBasedChunker: {len(sentence_chunks)} chunks created")
print(f"   First chunk: {sentence_chunks[0].content[:50]}...")

# Test 3: ParagraphBasedChunker (fast)
print("\n3️⃣ Testing ParagraphBasedChunker...")
paragraph_chunker = ParagraphBasedChunker()
paragraph_chunks = paragraph_chunker.chunk(text)
print(f"✅ ParagraphBasedChunker: {len(paragraph_chunks)} chunks created")
print(f"   First chunk: {paragraph_chunks[0].content[:50]}...")

print("\n🎉 All fast chunkers working! SemanticChunker takes time due to model download.")
