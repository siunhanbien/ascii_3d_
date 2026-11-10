from matrix_trans import *

import numpy as np
import math, os, time
width ,height = 50,25
light_source = np.array([[10,15,0]])
def transform_3d_2d(ob,scale=150,fov=30):
    list_2d={}
    for point in ob :
        key = f"{int(point[0]*scale/(point[2]+fov)+width/2)},{int(point[1]*scale/(point[2]+fov)+height/2)}"
        if list_2d.get(key) is None or point[2] > list_2d[key][2]:list_2d[key] = point
    return list_2d    
def dot_product_squere(pos):
    val_arr = np.array(pos, dtype=float)
    raw_vector_l = val_arr[:3]-light_source
    norm_l = np.linalg.norm(raw_vector_l)
    vector_l = raw_vector_l / norm_l
    raw_vector_tang = val_arr[:3]
    norm_tang = np.linalg.norm(raw_vector_tang)
    vector_tang = raw_vector_tang / norm_tang
    dot = np.dot(vector_l, vector_tang)
    return dot
def translate_ascni(list_2d):
    new_2d_list = {}
    for key, value in list_2d.items():
        dot = dot_product_squere(value)
        chose =".:-=+*#%@@"[int(dot[0]*10)]
        new_2d_list[key] = chose
    return new_2d_list
def draw(ob1):
    list_2d =transform_3d_2d(ob1)
    new_2d = translate_ascni(list_2d)
    for y in range(height):
        for x in range(width):
            print(new_2d.get(f"{x},{y}"," "),end= "")
        print("")
for i in range(100):
        draw(ob1@rotation_matrix_x(i*15)@translation_matrix(0,0,13))
print(angle)