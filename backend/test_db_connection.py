
import asyncio
import os
import sys

# Add project root to path
sys.path.append(os.getcwd())

from backend.app.database import save_chat_log

async def test_save():
    print("Testing direct Firestore save...")
    try:
        await save_chat_log({
            "test": "direct_connection_check",
            "timestamp": "now"
        })
        print("Save successful!")
    except Exception as e:
        print(f"Save failed: {e}")

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.run_until_complete(test_save())
