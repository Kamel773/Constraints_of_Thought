from cadquery import cq

# Define the inner circle diameter and height for the pipe
inner_diameter = 0.70248
inner_height = 0.75

# Define the outer circle diameter and height for the flange
outer_diameter = 0.825
outer_height = 0.01125

# Create a positive extrusion for the inner circle of the pipe
inner_circle = cq.Workplane("XY").circle(inner_diameter / 2).extrude(inner_height)

# Create a negative extrusion for the outer circle to form the flange
outer_circle = cq.Workplane("XY").circle(outer_diameter / 2).extrude(outer_height)

# Position the outer extrusion at the base of the inner extrusion to form the flange
outer_extrusion = outer_circle.translate((0, 0, 0))
inner_extrusion = inner_circle.translate((0, 0, 0))

# Combine the inner and outer extrusions to form the hollow pipe with a flange
pipe = inner_extrusion - outer_extrusion

# Save the output as an STL file
pipe.val().exportStl("Const.stl")