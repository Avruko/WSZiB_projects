import torch
import torch.nn as nn
import torch.optim as optim
from dataset import get_dataloaders
from model import CNN

DEVICE = "cpu" #pytorch nie obsługuje ROCm tylko CUDA
EPOCHS = 10
LR = 0.001

def train():
    train_loader, val_loader, _ = get_dataloaders("data")

    model = CNN().to(DEVICE)
    criterion = nn.BCELoss()
    optimizer = optim.Adam(model.parameters(), lr=LR)

    for epoch in range(EPOCHS):
        model.train()
        running_loss = 0.0

        for batch_idx, (images, labels) in enumerate(train_loader):
            if batch_idx % 10 == 0:
                print(f"Epoch {epoch + 1}, batch {batch_idx}")
            images = images.to(DEVICE)
            labels = labels.float().unsqueeze(1).to(DEVICE)

            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()

            running_loss += loss.item()

        print(f"Epoch {epoch+1}/{EPOCHS}, Loss: {running_loss:.4f}")

    torch.save(model.state_dict(), "cnn_cats_dogs.pth")
    print("Model zapisany.")

if __name__ == "__main__":
    print("Device:", DEVICE)
    train()
