import soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
print(sorted(k.get_voices()))
