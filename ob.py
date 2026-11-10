#giải y,z theo x
#đưa các điểm lên ob
#đưa các điểm
import time
import numpy as np
import random
import math
scale=2	
ob1 = []
def p (pos):
	x, y, z = pos
	return x**2/16+y**2/4 +z**2/9 -1
def t (pos):
    x, y, z = pos
    return x**2 + y**2 + z**2 + math.sin(3*x)*math.sin(3*y)*math.sin(3*z) - 10
def a (pos):
    x, y, z = pos
    return abs(x - math.sin(y)*11 )-1
def squere (pos):
    x, y, z = pos
    return x**2+y**2+z**2
def dervi_squere(pos):
    x, y, z = pos
    return [2*x,2*y,2*z]

def b (pos):
	x,y,z = pos 
	return (y**2/x**2 + x)**2 -100
def bOL_n3Qz(pos):
	x,y,z = pos
	#same equation
	return ((x*0.4)**2+(9/4)*(y*0.8)**2+(z)**2-1)**3-(x*0.4)**2*(z)**3-(9/40)*(y*0.8)**2*(z)**3
def torus(pos):
    x, y, z = pos
    R, r = 30, 10  # Có thể điều chỉnh tùy scale
    return (math.sqrt(x**2 + y**2) - R)**2 + z**2 - r**2
def pillow(pos):
    x, y, z = pos
    # Thử với x, y, z trong khoảng từ -2 đến 2
    return math.sin(x) + math.sin(y) + math.sin(z) - 0.5 
class Solve_equation():
	def __init__(self,pos,width,equation):
		self.pos = pos
		self.equation = equation
		self.width =width
		self.conner = [[-1,-1,-1],[-1,-1,1],[-1,1,-1],[-1,1,1],
					   [1,-1,-1],[1,-1,1],[1,1,-1],[1,1,1],[0,0,0]] 
		self.block =  [[-1,-1,-1],[-1,-1,1],[-1,1,-1],[-1,1,1],
					   [1,-1,-1],[1,-1,1],[1,1,-1],[1,1,1]] 
		self.out_l = False
		self.in_l = False
		self.qt =[]
	def divided(self):
		for i in range(0,8):
			a = Solve_equation((self.pos[0]+self.width*self.block[i][0]/4,
								self.pos[1]+self.width*self.block[i][1]/4,
								self.pos[2]+self.width*self.block[i][2]/4,)
								,self.width/2,self.equation).check_equation()
			if a is not None:
				if isinstance(a, list):
					self.qt.extend(a)
				else:
					self.qt.append(a)
		return self.qt
	def make_conner(self):
		self.conner_pos = []
		for i in range(0,9):
			self.conner_pos.append((self.pos[0]+self.width/2*self.conner[i][0],
									self.pos[1]+self.width/2*self.conner[i][1],
									self.pos[2]+self.width/2*self.conner[i][2]))
	def check_equation(self):
		self.make_conner()
		if self.width <=0.06:
			finalx,finaly,finalz= 0,0,0
			for i in range(0,len(self.conner_pos)):
				finalx += self.conner_pos[i][0]
				finaly += self.conner_pos[i][1]
				finalz += self.conner_pos[i][2]
			return [[finalx/8*scale,finaly/8*scale,finalz/8*scale,1]]
		else:
			for i in range(0,len(self.conner_pos)):
				p = self.equation(self.conner_pos[i])
				if p <=0:self.in_l = True
				if p >0:self.out_l = True
				if self.in_l and self.out_l:
					return self.divided()
solve_bqt = Solve_equation([0,0,0],50,bOL_n3Qz) # nhập (tọa độ , triều rộng , hình )
octree = solve_bqt.check_equation()
ob1 = np.array(octree)
