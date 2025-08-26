#!/usr/bin/env python3
"""
Discover all methods and features in jajula-chunking package
"""

from jajula_chunking import (
    FixedSizeChunker, SentenceBasedChunker, ParagraphBasedChunker,
    TokenBasedChunker, RecursiveChunker, StructureBasedChunker,
    HierarchicalChunker, AdaptiveChunker
)

def discover_chunkers():
    """Discover all available chunkers and their methods."""
    print("🔍 DISCOVERING JAJULA CHUNKING PACKAGE")
    print("=" * 50)
    
    # List all chunker classes
    chunker_classes = [
        FixedSizeChunker,
        SentenceBasedChunker,
        ParagraphBasedChunker,
        TokenBasedChunker,
        RecursiveChunker,
        StructureBasedChunker,
        HierarchicalChunker,
        AdaptiveChunker
    ]
    
    print(f"📦 Found {len(chunker_classes)} chunker classes:")
    for i, chunker_class in enumerate(chunker_classes, 1):
        print(f"   {i}. {chunker_class.__name__}")
    
    # Test a simple chunker
    print("\n🧪 Testing FixedSizeChunker...")
    chunker = FixedSizeChunker(chunk_size=100, overlap=20)
    
    # Show available methods
    methods = [method for method in dir(chunker) if not method.startswith('_')]
    print(f"✅ Available methods: {methods}")
    
    # Show configuration
    config = chunker.get_config()
    print(f"⚙️  Configuration: {config}")
    
    # Test chunking
    text = "This is a sample text for testing. It has multiple sentences. We can see how chunking works."
    chunks = chunker.chunk(text)
    print(f"📝 Created {len(chunks)} chunks from text")
    
    # Show first chunk details
    if chunks:
        first_chunk = chunks[0]
        print(f"🔍 First chunk:")
        print(f"   ID: {first_chunk.chunk_id}")
        print(f"   Content: {first_chunk.content[:50]}...")
        print(f"   Start: {first_chunk.start_index}")
        print(f"   End: {first_chunk.end_index}")
        print(f"   Metadata: {first_chunk.metadata}")

if __name__ == "__main__":
    discover_chunkers()


