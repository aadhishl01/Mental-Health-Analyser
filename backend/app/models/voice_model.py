import torch
import torch.nn as nn

class VoiceEmotionModel(nn.Module):
    def __init__(self, input_size, num_classes=8):
        super(VoiceEmotionModel, self).__init__()
        # Simple MLP for feature vector input
        self.layer1 = nn.Linear(input_size, 256)
        self.bn1 = nn.BatchNorm1d(256)
        self.relu = nn.ReLU()
        self.dropout1 = nn.Dropout(0.3)
        
        self.layer2 = nn.Linear(256, 128)
        self.bn2 = nn.BatchNorm1d(128)
        self.dropout2 = nn.Dropout(0.3)
        
        self.layer3 = nn.Linear(128, 64)
        self.bn3 = nn.BatchNorm1d(64)
        
        self.output = nn.Linear(64, num_classes)
        
    def forward(self, x):
        x = self.layer1(x)
        x = self.bn1(x)
        x = self.relu(x)
        x = self.dropout1(x)
        
        x = self.layer2(x)
        x = self.bn2(x)
        x = self.relu(x)
        x = self.dropout2(x)
        
        x = self.layer3(x)
        x = self.bn3(x)
        x = self.relu(x)
        
        x = self.output(x)
        return x

def load_voice_model(model_path, input_size=193, num_classes=8): # 193 is exact size of features
    model = VoiceEmotionModel(input_size, num_classes)
    try:
        model.load_state_dict(torch.load(model_path, map_location=torch.device('cpu')))
        model.eval()
    except Exception as e:
        print(f"Warning: Could not load model from {model_path}. Using random weights. Error: {e}")
    return model
