import pandas as pd
import pickle
import numpy as np

# Create a small dummy dataset
movies_data = {
    'title': ['avatar', 'spectre', 'the dark knight rises', 'john carter', 'tangled', 'avengers: age of ultron'],
    'overview': ['A paraplegic Marine dispatched to the moon Pandora on a unique mission...', 'A cryptic message from Bonds past sends him on a trail to uncover a sinister organization...', 'Following the death of District Attorney Harvey Dent...', 'John Carter is a war-weary, former military captain...', 'The kingdom’s most wanted—and most charming—bandit...', 'When Tony Stark tries to jumpstart a dormant peacekeeping program...'],
    'genres': ['Action', 'Adventure', 'Fantasy', 'Science Fiction', 'Crime', 'Animation']
}

df = pd.DataFrame(movies_data)

# Create a dummy similarity matrix (identity or random)
similarity = np.eye(len(df))

# Save to pkl files in the root directory
pickle.dump(df, open('movies.pkl', 'wb'))
pickle.dump(similarity, open('similarity.pkl', 'wb'))

print("Dummy movies.pkl and similarity.pkl created successfully.")
