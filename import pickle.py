import pickle

# Path to your pickle file
file_path = r"C:\Users\Dell\Downloads\DEPRESSION-DETECTION-USING-MACHINE-LEARNING-main\DEPRESSION-DETECTION-USING-MACHINE-LEARNING-main\dataA.pickle"

# Open the pickle file in read-binary mode
with open(file_path, 'rb') as f:
    data = pickle.load(f)

# Check what’s inside
print(type(data))  # to see the object type
print(data)        # print the contents
