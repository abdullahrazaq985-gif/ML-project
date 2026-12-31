
import joblib
from urllib.parse import urlparse

# Load trained model and vectorizer
model, vectorizer = joblib.load("url_model.joblib")

def is_valid_url(url):
    try:
        parsed = urlparse(url)

        return (
            parsed.scheme in ["http", "https"] and
            bool(parsed.netloc) and
            "." in parsed.hostname and
            " " not in url
        )
    except:
        return False


print("===================================")
print(" URL CLASSIFICATION SYSTEM")
print("===================================")

while True:

    url = input("\nEnter a URL (or type exit): ").strip()

    if url.lower() == "exit":
        print("Program closed.")
        break

    if not url:
        print("Error: Please enter a URL.")
        continue

    # Validate URL
    if not is_valid_url(url):
        print("Invalid URL! Please enter a proper URL.")
        continue

    # Extract URL features
    url_vector = vectorizer.transform([url])

    # Predict category
    prediction = model.predict(url_vector)[0]

    # Calculate confidence
    probabilities = model.predict_proba(url_vector)[0]
    confidence = max(probabilities) * 100

    print("\n----- Prediction Result -----")
    print("URL:", url)
    print("Predicted Category:", prediction)
    print("Confidence:", round(confidence, 2), "%")
