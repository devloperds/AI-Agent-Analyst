"""
Test script to verify the simplified Play Store review scraping flow
"""
import sys
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent))

from backend.scraper import PlayStoreScraper
from backend.utils.progress_tracker import ProgressTracker

def test_simplified_scraping():
    """Test the simplified scraping flow"""
    print("="*60)
    print("TESTING SIMPLIFIED PLAY STORE SCRAPING FLOW")
    print("="*60)

    # Initialize scraper
    scraper = PlayStoreScraper(data_dir="data")

    # Test app - Swiggy
    app_id = "com.application.zomato"  # Using Zomato for test

    print("\n1. Finding app...")
    app_info = scraper.find_app(app_id)

    if not app_info:
        print("❌ Failed to find app")
        return False

    app_name = "zomato"  # Simplified name

    # Check for existing reviews
    print("\n2. Checking for existing reviews...")
    tracker = ProgressTracker(app_name)
    existing = tracker.get_existing_data_summary()

    if existing:
        print(f"✅ Found existing reviews: {existing.get('total_reviews', 0)} reviews")
        print(f"   File: {existing.get('reviews_file')}")
        print("\n   In real flow, user would be prompted here:")
        print("   - Use existing reviews")
        print("   - Re-scrape fresh reviews")
    else:
        print("ℹ️  No existing reviews found")

        print("\n3. Scraping fresh reviews (simplified)...")
        reviews_file = scraper.scrape_reviews(
            app_id=app_id,
            start_date="2024-06-01",
            end_date="2026-01-10",
            app_name=app_name,
            max_reviews=200  # Just fetch 200 for test
        )

        if reviews_file:
            print(f"\n✅ Successfully scraped reviews!")
            print(f"   File: {reviews_file}")

            # Verify we can load them
            reviews = scraper.load_reviews(reviews_file)
            print(f"   Loaded {len(reviews)} reviews")

            # Check the summary again
            print("\n4. Verifying ProgressTracker...")
            summary = tracker.get_existing_data_summary()
            if summary:
                print(f"✅ ProgressTracker working correctly")
                print(f"   Total reviews: {summary.get('total_reviews')}")
            else:
                print("❌ ProgressTracker not detecting the file")
                return False
        else:
            print("❌ Failed to scrape reviews")
            return False

    print("\n" + "="*60)
    print("✅ ALL TESTS PASSED!")
    print("="*60)
    return True

if __name__ == "__main__":
    success = test_simplified_scraping()
    sys.exit(0 if success else 1)
