from ob import ob1
import numpy as np
import math
angle = [90,180,0]
camera = [0,-10,0,0]
def rotation_matrix_x( angle_x ):
    rad = math.radians(angle_x)
    return np.array([
        [1, 0, 0, 0],
        [0, math.cos(rad), -math.sin(rad), 0],
        [0, math.sin(rad), math.cos(rad), 0],
        [0, 0, 0, 1]])
def rotation_matrix_y( angle_y ):
    rad = math.radians(angle_y)
    return np.array([
        [math.cos(rad), 0, math.sin(rad), 0],
        [0, 1, 0, 0],
        [-math.sin(rad), 0, math.cos(rad), 0],
        [0, 0, 0, 1]
    ])

def rotation_matrix_z(angle_z):
    rad = math.radians(angle_z)
    return np.array([
        [math.cos(rad), -math.sin(rad), 0, 0],
        [math.sin(rad), math.cos(rad), 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1]
    ])
def translation_matrix(dx, dy, dz):
    return np.array([
        [1,  0,  0,  0],
        [0,  1,  0,  0],
        [0,  0,  1,  0],
        [dx, dy, dz, 1]
])
def make_camera_matrix(camera_pos):
  camera_matrix = np.array([
    [1 ,0 ,0, 0],
    [0 ,1 ,0, 0],
    [0 ,0 ,1, 0],
    [camera_pos[0],camera_pos[1],camera_pos[2],1]
    ])

  return camera_matrix@rotation_matrix_y(angle[1])@rotation_matrix_x(angle[0])

ob1 = ob1@make_camera_matrix([0,0,0,0])