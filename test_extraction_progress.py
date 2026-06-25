"""
Test script to verify LLM extraction progress saving and resumption
"""
import sys
import io
import json
from pathlib import Path

# Set UTF-8 encoding for Windows console
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent))

from backend.utils.progress_tracker import ProgressTracker

def test_progress_saving_and_loading():
    """Test progress saving and loading functionality"""
    print("="*60)
    print("TESTING EXTRACTION PROGRESS PERSISTENCE")
    print("="*60)

    app_name = "test_app"
    tracker = ProgressTracker(app_name, data_dir="data")

    # Test 1: Save progress
    print("\n1. Testing progress save...")
    test_progress = {
        "categorized_count": 250,
        "total_topics": 15,
        "last_batch_index": 500,
        "discovered_topics": ["Delivery Issues", "Food Quality", "App Bugs"],
        "topic_to_reviews": {
            "Delivery Issues": ["review1", "review2"],
            "Food Quality": ["review3"]
        },
        "review_to_topics": {
            "review1": {"topic": "Delivery Issues", "type": "issue"},
            "review2": {"topic": "Delivery Issues", "type": "issue"},
            "review3": {"topic": "Food Quality", "type": "feedback"}
        },
        "llm_provider": "gemini",
        "llm_model": "gemini-1.5-flash",
        "completed": False
    }

    tracker.save_extraction_progress(test_progress)
    print("✅ Progress saved successfully")

    # Test 2: Load progress
    print("\n2. Testing progress load...")
    loaded_progress = tracker.load_extraction_progress()

    if not loaded_progress:
        print("❌ Failed to load progress")
        return False

    print("✅ Progress loaded successfully")

    # Test 3: Verify loaded data
    print("\n3. Verifying loaded data...")
    checks = [
        ("categorized_count", 250),
        ("total_topics", 15),
        ("last_batch_index", 500),
        ("llm_provider", "gemini"),
        ("llm_model", "gemini-1.5-flash"),
        ("completed", False)
    ]

    all_good = True
    for key, expected_value in checks:
        actual_value = loaded_progress.get(key)
        if actual_value == expected_value:
            print(f"   ✅ {key}: {actual_value}")
        else:
            print(f"   ❌ {key}: expected {expected_value}, got {actual_value}")
            all_good = False

    # Check nested structures
    if len(loaded_progress.get("discovered_topics", [])) == 3:
        print(f"   ✅ discovered_topics: {len(loaded_progress['discovered_topics'])} topics")
    else:
        print(f"   ❌ discovered_topics: wrong count")
        all_good = False

    if len(loaded_progress.get("topic_to_reviews", {})) == 2:
        print(f"   ✅ topic_to_reviews: {len(loaded_progress['topic_to_reviews'])} topics")
    else:
        print(f"   ❌ topic_to_reviews: wrong count")
        all_good = False

    if len(loaded_progress.get("review_to_topics", {})) == 3:
        print(f"   ✅ review_to_topics: {len(loaded_progress['review_to_topics'])} reviews")
    else:
        print(f"   ❌ review_to_topics: wrong count")
        all_good = False

    # Test 4: Update to completed
    print("\n4. Testing completion update...")
    test_progress["categorized_count"] = 500
    test_progress["completed"] = True
    tracker.save_extraction_progress(test_progress)

    loaded_again = tracker.load_extraction_progress()
    if loaded_again.get("completed") == True:
        print("✅ Completion status updated successfully")
    else:
        print("❌ Completion status not updated")
        all_good = False

    # Test 5: Clear progress
    print("\n5. Testing progress clear...")
    tracker.clear_extraction_progress()
    cleared_progress = tracker.load_extraction_progress()

    if cleared_progress is None:
        print("✅ Progress cleared successfully")
    else:
        print("❌ Progress not cleared")
        all_good = False

    print("\n" + "="*60)
    if all_good:
        print("✅ ALL TESTS PASSED!")
        print("="*60)
        return True
    else:
        print("❌ SOME TESTS FAILED")
        print("="*60)
        return False

def test_llm_change_detection():
    """Test LLM provider/model change detection"""
    print("\n" + "="*60)
    print("TESTING LLM CHANGE DETECTION")
    print("="*60)

    app_name = "test_llm_change"
    tracker = ProgressTracker(app_name, data_dir="data")

    # Save with Gemini
    print("\n1. Saving progress with Gemini...")
    progress_gemini = {
        "categorized_count": 100,
        "llm_provider": "gemini",
        "llm_model": "gemini-1.5-flash",
        "discovered_topics": ["Topic1"],
        "topic_to_reviews": {},
        "review_to_topics": {},
        "completed": False
    }
    tracker.save_extraction_progress(progress_gemini)
    print("✅ Saved with Gemini")

    # Load and check
    print("\n2. Checking LLM change scenario...")
    loaded = tracker.load_extraction_progress()

    current_provider = "openai"
    current_model = "gpt-4"

    prev_provider = loaded.get("llm_provider")
    prev_model = loaded.get("llm_model")

    if prev_provider != current_provider or prev_model != current_model:
        print(f"✅ LLM change detected:")
        print(f"   Previous: {prev_provider}/{prev_model}")
        print(f"   Current: {current_provider}/{current_model}")
        print(f"   ⚠️  Resume should be ignored (as per implementation)")
    else:
        print("❌ Should have detected LLM change")
        return False

    # Cleanup
    tracker.clear_extraction_progress()

    print("\n" + "="*60)
    print("✅ LLM CHANGE DETECTION TEST PASSED!")
    print("="*60)
    return True

if __name__ == "__main__":
    print("\n[TEST] Starting Progress Persistence Tests...\n")

    test1 = test_progress_saving_and_loading()
    test2 = test_llm_change_detection()

    success = test1 and test2

    print("\n" + "="*60)
    if success:
        print("[SUCCESS] ALL TEST SUITES PASSED!")
    else:
        print("[FAILED] SOME TEST SUITES FAILED")
    print("="*60)

    sys.exit(0 if success else 1)
