import pex
from pex.models import QueryInput

CLIENT_ID = "1sWHU9dGMOWnp1bFGgWic8gFjwUIzjds"
CLIENT_SECRET = "HiqqbshFzSTlt17s0m4eEemrRQX2oj2q"

def test_audio():
    client = pex.PexSearchClient(CLIENT_ID, CLIENT_SECRET)
    with open("test.mp3", "rb") as f:
        query_input = QueryInput(file=f.read())

    response = client.search(query_input)

    if response.matches:
        print("✅ Matches found:")
        for match in response.matches:
            print(f" - {match.metadata.title} by {match.metadata.artist} (Confidence: {match.confidence})")
    else:
        print("❌ No matches found.")

if __name__ == "__main__":
    test_audio()
