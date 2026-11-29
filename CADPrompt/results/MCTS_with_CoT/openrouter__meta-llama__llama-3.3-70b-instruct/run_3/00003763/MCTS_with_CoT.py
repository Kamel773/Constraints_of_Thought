import cadquery as cq
# Create the first cylinder as the base of the assembly
first_cylinder = cq.Workplane('XY').circle(0.096048).extrude(0.248985)
# Create the second cylinder connected to the center of the first cylinder's base
second_cylinder = cq.Workplane('XY').circle(0.06651).extrude(0.220645)
# Create the third cylinder connected to the center of the second cylinder's other base
third_cylinder = cq.Workplane('XY').circle(0.1253535).extrude(0.070261)
# Create a small circular cut-out centered through the entire assembly
cut_out = cq.Workplane('XY').circle(0.049333).extrude(0.539891)
# Combine all components and subtract the cut-out
result = first_cylinder.union(second_cylinder).union(third_cylinder).cut(cut_out)
# Export the final solid as an STL file
result.val().exportStl("MCTS_with_CoT.stl")