import torch
import matplotlib.pyplot as plt
import numpy as np
from torchvision import datasets, transforms
from model import CNN

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
MODEL_PATH = "cnn_cats_dogs.pth"
DATA_DIR = "data/test"
NUM_IMAGES = 6  # ile obrazów pokazać

def visualize():
    transform = transforms.Compose([
        transforms.Resize((128, 128)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.5]*3, std=[0.5]*3)
    ])

    dataset = datasets.ImageFolder(DATA_DIR, transform=transform)
    class_names = dataset.classes

    model = CNN().to(DEVICE)
    model.load_state_dict(torch.load(MODEL_PATH, map_location=DEVICE))
    model.eval()

    indices = np.random.choice(len(dataset), NUM_IMAGES, replace=False)

    plt.figure(figsize=(12, 6))

    for i, idx in enumerate(indices):
        image, label = dataset[idx]
        input_tensor = image.unsqueeze(0).to(DEVICE)

        with torch.no_grad():
            output = model(input_tensor)
            pred = int(output.item() > 0.5)

        image = image.permute(1, 2, 0).cpu().numpy()
        image = (image * 0.5) + 0.5  # denormalizacja

        plt.subplot(2, NUM_IMAGES // 2, i + 1)
        plt.imshow(image)
        plt.axis("off")

        title_color = "green" if pred == label else "red"
        plt.title(
            f"Predykcja: {"kotek" if class_names[pred] == "cat" else "piesek"}?\nNa zdjęciu: {"kotek" if class_names[label] == "cat" else "piesek"}",
            color=title_color
        )

    plt.suptitle("Wizualizacja predykcji modelu CNN", fontsize=14)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    visualize()
