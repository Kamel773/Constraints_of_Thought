import cadquery as cq
from cadquery import selectors
# Define the dimensions of the trapezoid
length = 0.75
width = 0.340821
height = 0.031444
right_margin = 0.16366
left_margin = 0.117823
offset = 0.047166
# Create a new sketch on the XY plane and draw a trapezoid with the specified dimensions
t = cq.Workplane('XY').rect(length, width)
# Extrude the trapezoidal sketch to a height to form the solid trapezoid
trap = t.extrude(height)
# Create a smaller trapezoidal hole within the first trapezoid by offsetting the edges of the original trapezoid
hole = cq.Workplane('XY').rect(length - 2 * offset, width - 2 * offset).extrude(height)
# Cut the trapezoidal hole through the solid trapezoid
t_with_hole = trap.cut(hole)
# Assign the final model to result and export it as an STL file
result = t_with_hole
result.val().exportStl("MCTS_with_Const.stl")