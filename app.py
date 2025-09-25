
import pex
from pex.models import QueryInput
import os
import sys

# ====== CONFIG ======
CLIENT_ID = "1sWHU9dGMOWnp1bFGgWic8gFjwUIzjds"
CLIENT_SECRET = "HiqqbshFzSTlt17s0m4eEemrRQX2oj2q"
AUDIO_FILE = "test.mp3"   # Change this to the file you want to test
# ====================

def check_audio(file_path):
    """Check audio file against PEX copyright database"""
    if not os.path.exists(file_path):
        print(f"❌ File not found: {file_path}")
        return

    print("🎵 PEX Audio Copyright Check")
    print("=" * 40)

    try:
        # Authenticate client
        client = pex.PexSearchClient(CLIENT_ID, CLIENT_SECRET)

        # Load file
        with open(file_path, "rb") as f:
            query_input = QueryInput(file=f.read())

        # Search in PEX
        response = client.search(query_input)

        # Display results
        if response.matches:
            print(f"✅ Matches found for {file_path}:")
            for match in response.matches:
                print(f"- Title: {match.metadata.title}")
                print(f"  Artist: {match.metadata.artist}")
                print(f"  Confidence: {match.confidence}")
        else:
            print(f"❌ No matches found for {file_path}.")

    except Exception as e:
        print("⚠️ Error during PEX search:", e)


if __name__ == "__main__":
    # Allow command line argument: python app.py song.mp3
    if len(sys.argv) > 1:
        AUDIO_FILE = sys.argv[1]

    check_audio(AUDIO_FILE)
