import numpy as np
import math, os, time
from gobal_var import *

def transform_3d_2d(ob,label, scale=200, fov=30):
  x,y,z,w = ob.T
  temp_z = z.copy()
  temp_z +=fov
  ix =(x*(scale/temp_z)*2+width/2).astype(np.int32)
  iy =(y*(scale/temp_z)*2+height/2).astype(np.int32)
  pos_2d_z = np.column_stack((ix,iy,x,y,z,w))
  #mask
  z_down = np.argsort(pos_2d_z[:, 4])[::-1]
  #sort
  label_sorted_z = label[z_down]
  sorted_z_down = pos_2d_z[z_down]
  _, first_idx = np.unique(sorted_z_down[:, :2], axis=0, return_index=True)
  label_sorted = label_sorted_z[first_idx]
  unique_xy_2d = sorted_z_down[first_idx]
  return unique_xy_2d , label_sorted 


def dot_product_squere(pos):
    # vector from light to point mutiple to vector from 
    val_arr = np.array(pos, dtype=float)
    raw_vector_l = val_arr[:3]-light_source
    norm_l = np.linalg.norm(raw_vector_l)
    vector_l = raw_vector_l / norm_l

    raw_vector_tang = val_arr[:3]
    norm_tang = np.linalg.norm(raw_vector_tang)
    vector_tang = raw_vector_tang / norm_tang
    dot = np.dot(vector_l, vector_tang)
    return dot
def color_asnci(id,character):
    return f"\033[32m{character}\033[0m"
def translate_ascii(list_2d_pos,list_2d_label):
    new_2d_list = board = [[" " for _ in range(width)] for _ in range(height)]
    for index, value in enumerate (list_2d):
      x,y = int(value[0]),int(value[1])
      if x < 0 or x >= width or y < 0 or y >= height:
        continue
      else:
        dot = dot_product_squere(value[2:6])
        character =".:-=+*#%&@"[int(dot[0]*10)]
        new_2d_list[y][x] = color_asnci(index,,character)
    return new_2d_list
def draw(ob, label):
    list_2d_pos , list_2d_label =transform_3d_2d(ob,label)
    new_2d = translate_ascii(list_2d_pos ,list_2d_label)
    return new_2d

