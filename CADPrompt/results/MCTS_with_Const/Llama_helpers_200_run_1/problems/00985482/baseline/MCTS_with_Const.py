import cadquery as cq
from cadquery import selectors
# Define the dimensions of the trapezoid
length = 0.75
width = 0.340821
height = 0.031444
right_margin = 0.16366
left_margin = 0.117823
offset = 0.047166
# Create a trapezoidal sketch with the given dimensions
trap = (cq.Workplane("XY")
       .moveTo(left_margin, 0)
       .lineTo(length - right_margin, 0)
       .lineTo(length - right_margin, width)
       .lineTo(left_margin, width)
       .close()
       .extrude(height))
# Create a smaller trapezoidal hole within the first trapezoid
hole = (cq.Workplane("XY")
        .moveTo(left_margin + offset, offset)
        .lineTo(length - right_margin - offset, offset)
        .lineTo(length - right_margin - offset, width - 2 * offset)
        .lineTo(left_margin + offset, width - 2 * offset)
        .close()
        .extrude(height))
# Cut the smaller trapezoidal hole through the solid trapezoid
result = trap.cut(hole)
# Export the final solid using STL format
result.val().exportStl("MCTS_with_Const.stl")