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
trap = cq.Workplane('XY').rect(length, width).extrude(height)
# Create a smaller trapezoidal hole within the first trapezoid by offsetting the edges of the original trapezoid
hole = cq.Workplane('XY').rect(length - 2 * offset, width - 2 * offset).extrude(height)
# Cut the trapezoidal hole through the solid trapezoid
result = trap.cut(hole)
# Export the final model as an STL file
result.val().exportStl("MCTS_with_Const.stl")