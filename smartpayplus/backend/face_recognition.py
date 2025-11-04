import os

FACES_DIR = "static/faces/"

def register_face(image_file, user_id):
    if not os.path.exists(FACES_DIR):
        os.makedirs(FACES_DIR)
    path = os.path.join(FACES_DIR, f"{user_id}.jpg")
    image_file.save(path)
    return path

def verify_face(user_id):
    # Dummy always-true check for demo
    return os.path.exists(os.path.join(FACES_DIR, f"{user_id}.jpg"))
