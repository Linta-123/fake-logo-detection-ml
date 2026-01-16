from elaalgoritham1 import s1


import numpy as np
import matplotlib.pyplot as plt

np.random.seed(2) 
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix
from keras.utils.np_utils import to_categorical
from keras.models import Sequential
from keras.layers import Dense, Flatten, Conv2D, MaxPool2D, Dropout
from keras.optimizers import Adam
from keras.preprocessing.image import ImageDataGenerator
from keras.callbacks import EarlyStopping

from PIL import Image, ImageChops, ImageEnhance
import os
import itertools


ee=s1()
    
def convert_to_ela_image(path, quality):
    temp_filename = 'static\\upload_img\\' + 'temp_file_name.jpg'
    ela_filename = 'static\\upload_img\\' +  'temp_ela.png'

    image = Image.open(path).convert('RGB')
    image.save(temp_filename, 'JPEG', quality=quality)
    temp_image = Image.open(temp_filename)

    ela_image = ImageChops.difference(image, temp_image)

    extrema = ela_image.getextrema()
    max_diff = max([ex[1] for ex in extrema])
    if max_diff == 0:
        max_diff = 1
    scale = 255.0 / max_diff

    ela_image = ImageEnhance.Brightness(ela_image).enhance(scale)

    return ela_image

image_size = (128, 128)

def prepare_image(image_path):
    return np.array(convert_to_ela_image(image_path, 90).resize(image_size)).flatten() / 255.0

def predictss(real_image_path):
    from tensorflow import keras
    model = keras.models.load_model('model_casia_run2.h5')

    class_names = ['real', 'fake']
    # real_image_path="dataset/newdataset/Real/Adidas (3).jpg"
    # real_image_path = staticpath + 'upload_img\\' + image.filename
    image = prepare_image(real_image_path)
    image = image.reshape(-1, 128, 128, 3)
    y_pred = model.predict(image)
    y_pred_class = np.argmax(y_pred, axis=1)[0]
    # val='Class: {class_names[y_pred_class]} Confidence: {np.amax(y_pred) * 100:0.2f}'
    print(f'Class: {class_names[y_pred_class]} Confidence: {np.amax(y_pred) * 100:0.2f}')
    return f'Class: {class_names[y_pred_class]}'
