from pages.feature_page import FeaturePage

def test_p12_google_search_nature_images(page):
    feature = FeaturePage(page)
    feature.open('https://www.google.com')
    feature.search('beautiful nature images')
    feature.wait_for_results()
    feature.screenshot('result.png')