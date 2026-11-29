import cadquery as cq
# Define the dimensions of the original trapezoid
length = 0.75
width = 0.340821
height = 0.031444
right_margin = 0.16366
left_margin = 0.117823
offset = 0.047166

# Create the original trapezoid sketch
trap = (cq.Workplane("XY")
       .moveTo(-length/2 + left_margin, -width/2)
       .lineTo(length/2 - right_margin, -width/2)
       .lineTo(length/2 - right_margin, width/2)
       .lineTo(-length/2 + left_margin, width/2)
       .close()
       .extrude(height)
      )

# Define the dimensions of the trapezoidal hole
hole_length = length - 2 * offset
hole_width = width - 2 * offset
hole_right_margin = right_margin - offset
hole_left_margin = left_margin - offset

# Create the trapezoidal hole sketch
hole = (cq.Workplane("XY")
        .moveTo(-hole_length/2 + hole_left_margin, -hole_width/2)
        .lineTo(hole_length/2 - hole_right_margin, -hole_width/2)
        .lineTo(hole_length/2 - hole_right_margin, hole_width/2)
        .lineTo(-hole_length/2 + hole_left_margin, hole_width/2)
        .close()
        .extrude(height)
       )

# Subtract the hole from the original trapezoid to create the final object
result = trap.cut(hole)

# Export the final object as an STL file
result.val().exportStl("MCTS_with_CoT.stl")