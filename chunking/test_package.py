#!/usr/bin/env python3
"""
Simple test script to verify the Jajula Chunking package structure.
"""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test basic imports."""
    print("🧪 Testing package imports...")
    
    try:
        # Test main package import
        from jajula_chunking import (
            FixedSizeChunker,
            SentenceBasedChunker,
            ParagraphBasedChunker,
            SemanticChunker,
            HierarchicalChunker,
            StructureBasedChunker,
            TokenBasedChunker,
            RecursiveChunker,
            AdaptiveChunker,
            TextProcessor,
            ChunkValidator,
            ChunkingError,
            InvalidConfigError
        )
        print("✅ All main imports successful")
        
        # Test chunkers import
        from jajula_chunking.chunkers import (
            FixedSizeChunker as FixedSizeChunker2,
            SentenceBasedChunker as SentenceBasedChunker2
        )
        print("✅ Chunkers import successful")
        
        # Test utils import
        from jajula_chunking.utils import (
            TextProcessor as TextProcessor2,
            ChunkValidator as ChunkValidator2
        )
        print("✅ Utils import successful")
        
        # Test exceptions import
        from jajula_chunking.exceptions import (
            ChunkingError as ChunkingError2,
            InvalidConfigError as InvalidConfigError2
        )
        print("✅ Exceptions import successful")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def test_basic_functionality():
    """Test basic chunking functionality."""
    print("\n🧪 Testing basic functionality...")
    
    try:
        from jajula_chunking import FixedSizeChunker, ChunkValidator
        from jajula_chunking.utils import TextProcessor
        
        # Test text processing
        text = "This is a test text for chunking. It has multiple sentences. We will test the chunking functionality."
        cleaned_text = TextProcessor.clean_text(text)
        print(f"✅ Text processing: {len(cleaned_text)} characters")
        
        # Test chunking
        chunker = FixedSizeChunker(chunk_size=50, overlap=10)
        chunks = chunker.chunk(text)
        print(f"✅ Chunking: {len(chunks)} chunks created")
        
        # Test validation
        validation = ChunkValidator.validate_chunks(chunks)
        print(f"✅ Validation: {validation['overall_score']:.1f}/100 score")
        
        return True
        
    except Exception as e:
        print(f"❌ Functionality test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_package_info():
    """Test package information functions."""
    print("\n🧪 Testing package information...")
    
    try:
        from jajula_chunking import get_version, list_chunkers
        
        version = get_version()
        chunkers = list_chunkers()
        
        print(f"✅ Package version: {version}")
        print(f"✅ Available chunkers: {len(chunkers)}")
        
        for chunker in chunkers[:3]:  # Show first 3
            print(f"   - {chunker}")
        
        return True
        
    except Exception as e:
        print(f"❌ Package info test failed: {e}")
        return False

def main():
    """Main test function."""
    print("🚀 Jajula Chunking - Package Test\n")
    
    tests = [
        ("Import Test", test_imports),
        ("Basic Functionality Test", test_basic_functionality),
        ("Package Info Test", test_package_info)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n{'='*50}")
        print(f"Running: {test_name}")
        print('='*50)
        
        try:
            success = test_func()
            results.append((test_name, success))
        except Exception as e:
            print(f"❌ Test {test_name} crashed: {e}")
            results.append((test_name, False))
    
    # Summary
    print(f"\n{'='*50}")
    print("TEST SUMMARY")
    print('='*50)
    
    passed = sum(1 for _, success in results if success)
    total = len(results)
    
    for test_name, success in results:
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{test_name}: {status}")
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Package is ready to use.")
        return 0
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)



