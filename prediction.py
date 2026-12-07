import json
from pathlib import Path
from functools import lru_cache
from threading import Lock
import io
import numpy as np
from PIL import Image, UnidentifiedImageError
ROOT=Path(__file__).resolve().parent
DATA=ROOT/'experiment'
FILES={'Original_CNN':'rice_leaf_3block_best.keras','Optimized_CNN':'rice_leaf_optimized_best.keras', **{n:n+'_best.keras' for n in ['MobileNetV2','EfficientNetB0','ResNet50','DenseNet121']}}
LOCK=Lock()
def metadata():
    name=json.loads((DATA/'selected_model.json').read_text(encoding='utf-8'))['model']
    labels=json.loads((DATA/'class_names.json').read_text(encoding='utf-8'))
    if name not in FILES or not isinstance(labels,list) or not labels or not all(isinstance(x,str) for x in labels): raise ValueError('Model veya sınıf bilgisi geçersiz.')
    return name,labels
@lru_cache(maxsize=1)
def load_model():
    import tensorflow as tf
    name,labels=metadata()
    model=tf.keras.models.load_model(DATA/FILES[name],compile=False)
    if model.output_shape[-1]!=len(labels): raise ValueError('Sınıf sayısı model ile uyuşmuyor.')
    return model,name,labels

def decode(raw):
    try:
        with Image.open(io.BytesIO(raw)) as im:
            if im.format not in ('JPEG','PNG') or im.width*im.height>20_000_000: raise ValueError('JPG/PNG ve en fazla 20 megapiksel kullanın.')
            return np.asarray(im.convert('RGB'))
    except (UnidentifiedImageError,OSError,Image.DecompressionBombError) as e: raise ValueError('Geçersiz görüntü.') from e

def predict(array):
    import tensorflow as tf
    with LOCK:
        model,name,labels=load_model()
        x=tf.image.resize(array,(224,224))
        p=model(x[None,...],training=False).numpy()[0]
    if not np.isfinite(p).all(): raise ValueError('Model geçersiz çıktı üretti.')
    idx=int(np.argmax(p))
    return {'model':name,'label':labels[idx],'confidence':float(p[idx]),'probabilities':[{'label':label,'score':float(score)} for label,score in zip(labels,p)]}
