# Import the necessary library
from cadquery import cq

# Define the dimensions of the outer trapezoid
length = 0.75
width = 0.340821
height = 0.031444
right_margin = 0.16366
left_margin = 0.117823
offset = 0.047166

# Sketch the outer trapezoid shape
outer_trapezoid = (cq.Sketch()
                   .segment((0, 0), (length, 0))
                   .segment((length, 0), (length - right_margin, width))
                   .segment((length - right_margin, width), (left_margin, width))
                   .segment((left_margin, width), (0, 0)))

# Extrude the outer trapezoid sketch to form the solid trapezoid
trapezoid = (cq.Workplane("XY")
             .add(outer_trapezoid)
             .extrude(height).val())

# Sketch the inner trapezoid shape with an offset
inner_trapezoid = (cq.Sketch()
                 .segment((offset, offset), (length - offset, offset))
                 .segment((length - offset, offset), (length - right_margin - offset, width - offset))
                 .segment((length - right_margin - offset, width - offset), (left_margin + offset, width - offset))
                 .segment((left_margin + offset, width - offset), (offset, offset)))

# Extrude the inner trapezoid sketch to form the trapezoidal hole
hole = (cq.Workplane("XY")
       .add(inner_trapezoid)
       .extrude(height).val())

# Cut the hole from the solid trapezoid to create the final 3D object
result = trapezoid.cut(hole)

# Export the result as an STL file
result.exportStl("MCTS.stl")