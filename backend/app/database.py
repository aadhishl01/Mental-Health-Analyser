import os
import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore

# Initialize Firebase
# Check for serviceAccountKey.json in the backend root or parent
cred_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "serviceAccountKey.json")

# Fallback: Check standard location if not found
if not os.path.exists(cred_path):
    cred_path = "backend/serviceAccountKey.json"

db = None

if os.path.exists(cred_path):
    try:
        if not firebase_admin._apps:
            cred = credentials.Certificate(cred_path)
            firebase_admin.initialize_app(cred)
        db = firestore.client()
        print(f"Firebase initialized with credentials from {cred_path}")
    except Exception as e:
        print(f"Failed to initialize Firebase: {e}")
        db = None
else:
    print(f"Warning: serviceAccountKey.json not found at {cred_path}. Firebase features will run in MOCK MODE (not saving data).")

async def save_analysis_result(data):
    """
    Saves the analysis result to Firestore.
    """
    if not db:
        print("Firebase not initialized (Mock Mode). Data not saved.")
        return

    try:
        # Firestore add() is synchronous but fast enough for this prototype.
        # Ideally valid data types are dicts with standard types.
        # timestamp is datetime, which is supported.
        # _id is mongo specific, we don't need to save it.
        if "_id" in data:
            del data["_id"]
            
        db.collection("analysis_results").add(data)
        print("Data saved to Firestore.")
    except Exception as e:
        print(f"Error saving to Firestore: {e}")

async def save_chat_log(data):
    """
    Saves a single chat interaction to the 'chat_logs' collection.
    """
    if not db:
        print("Firebase not initialized (Mock Mode). Chat log not saved.")
        return

    try:
        if "_id" in data:
            del data["_id"]
        
        # Add server timestamp if not present
        if "timestamp" not in data:
            data["timestamp"] = firestore.SERVER_TIMESTAMP

        db.collection("chat_logs").add(data)
        print("Chat log saved to Firestore.")
    except Exception as e:
        print(f"Error saving chat log to Firestore: {e}")

async def get_analysis_history(limit=10):
    """
    Fetches the last N analysis results from Firestore.
    """
    if not db:
        return []

    try:
        # Query: collection 'analysis_results', order by timestamp desc, limit
        docs_stream = db.collection("analysis_results").order_by("timestamp", direction=firestore.Query.DESCENDING).limit(limit).stream()
        
        history = []
        for doc in docs_stream:
            item = doc.to_dict()
            # Add ID
            item["_id"] = doc.id
            history.append(item)
            
        return history[::-1] # Return in chronological order
    except Exception as e:
        print(f"Error fetching from Firestore: {e}")
        return []
