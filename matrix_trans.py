import numpy as np
import math
def rotation_matrix_x(angle_x):
  rad = math.radians(angle_x)
  return np.array([
      [1, 0, 0, 0],
      [0, math.cos(rad), -math.sin(rad), 0],
      [0, math.sin(rad), math.cos(rad), 0],
      [0, 0, 0, 1],
  ])


def rotation_matrix_y(angle_y):
  rad = math.radians(angle_y)
  return np.array([
      [math.cos(rad), 0, math.sin(rad), 0],
      [0, 1, 0, 0],
      [-math.sin(rad), 0, math.cos(rad), 0],
      [0, 0, 0, 1],
  ])


def rotation_matrix_z(angle_z):
  rad = math.radians(angle_z)
  return np.array([
      [math.cos(rad), -math.sin(rad), 0, 0],
      [math.sin(rad), math.cos(rad), 0, 0],
      [0, 0, 1, 0],
      [0, 0, 0, 1],
  ])


def translation_matrix(dx, dy, dz):
  return np.array([
      [1, 0, 0, 0],
      [0, 1, 0, 0],
      [0, 0, 1, 0],
      [dx, dy, dz, 1],
  ])


def make_transform_matrix(cam_pos, ang):
  rot = (
      rotation_matrix_x(ang[0])
      @ rotation_matrix_y(ang[1])
      @ rotation_matrix_z(ang[2])
  )
  trans = translation_matrix(cam_pos[0], cam_pos[1], cam_pos[2])
  return rot @ trans