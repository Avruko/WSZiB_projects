import torch
from dataset import get_dataloaders
from model import CNN
from utils import compute_metrics

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

def evaluate():
    _, _, test_loader = get_dataloaders("data")

    model = CNN().to(DEVICE)
    model.load_state_dict(torch.load("cnn_cats_dogs.pth"))
    model.eval()

    y_true, y_pred = [], []

    with torch.no_grad():
        for images, labels in test_loader:
            images = images.to(DEVICE)
            outputs = model(images)
            preds = (outputs > 0.5).int().cpu().numpy()

            y_true.extend(labels.numpy())
            y_pred.extend(preds.flatten())

    metrics = compute_metrics(y_true, y_pred)
    for k, v in metrics.items():
        print(f"{k}: {v:.4f}")

if __name__ == "__main__":
    evaluate()
