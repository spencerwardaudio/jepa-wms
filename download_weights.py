import torch
model, preprocessor = torch.hub.load('facebookresearch/jepa-wms', 'jepa_wm_metaworld')
print("Loaded:", type(model))
print("CUDA:", torch.cuda.is_available(), torch.cuda.get_device_name(0))