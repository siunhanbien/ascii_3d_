import numpy as np
import cProfile
import pstats

from gobal_var import *
import noel_tree as noel_tree 
import ground as ground 
import matrix_trans as mt 
import display_asnci as display 


ob1 = noel_tree.create_pine_tree() 
print(len(ob1))
ob1_transformed = ob1 @ mt.make_transform_matrix(camera, angle)

#ob_transformed = np.vstack((ob1_transformed , plane_z))
ob_transformed=ob1_transformed

def run (time,ob):
    for i in range(time):
        new_2d= display.draw(ob@mt.translation_matrix(i*0.25 ,0,0))
        print("\n".join("".join(row) for row in new_2d))
#performance check 
profiler = cProfile.Profile()
profiler.enable()
run(100,ob_transformed)

profiler.disable()
stats = pstats.Stats(profiler).sort_stats("tottime")
stats.print_stats(15)