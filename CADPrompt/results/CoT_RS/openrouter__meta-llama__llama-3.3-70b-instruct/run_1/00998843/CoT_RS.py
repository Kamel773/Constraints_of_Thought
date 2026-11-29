from cadquery import cq

cq = cq
# Create the base rectangle
base_rect = (cq.Workplane("XY")
               .rect(0.5, 0.75)
               .extrude(0.15))
# Create the upper rectangle
upper_rect = (cq.Workplane("XY")
               .rect(0.5, 0.35)
               .translate((0, 0.2, 0.15))  # Position at one end and on top of the base
               .extrude(0.15))
# Create the circular hole
hole = (cq.Workplane("XY")
        .circle(0.1).extrude(0.3)  # Diameter of 0.2 units, passing through both blocks
        .translate((0, 0.2, -0.15)))  # Position at the center of the upper block
# Combine the rectangles and subtract the hole
result = base_rect.union(upper_rect).cut(hole)
# Center the model at the origin
centered_result = result.translate((0, -0.2, -0.075))
# Save the result as an STL file
centered_result.val().exportStl("CoT_RS.stl")