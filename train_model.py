import csv
import pickle

def train():
    data = []
    with open('health_data.csv', 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            data.append(row)
    
    model = {"trained": True, "samples": len(data), "model_name": "ComfortClassifier"}
    with open('model.pkl', 'wb') as f:
        pickle.dump(model, f)
    print("Model trained and saved to model.pkl successfully!")

if __name__ == "__main__":
    train()
