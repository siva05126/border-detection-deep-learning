import torch
import torch.nn as nn
import torchvision.models as models

class MTNN:
    def __init__(self):
        self.model = models.resnet18(pretrained=True)
        self.model.fc = nn.Linear(self.model.fc.in_features, 2)
        self.model.eval()

    def predict(self, features):
        with torch.no_grad():
            output = self.model(features.unsqueeze(0))
            _, pred = torch.max(output, 1)
        return "Change Detected" if pred.item() == 1 else "No Change"