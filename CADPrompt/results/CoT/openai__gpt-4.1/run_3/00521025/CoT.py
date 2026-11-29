import cadquery as cq

# Prism dimensions
length = 1.0
width = 0.1
height = 1.25
extrude_amount = 0.02  # Slight extra extrusion

# Hole dimensions
hole_length = 0.5
hole_width = width  # matches prism width
hole_height = 0.075
hole_bottom_padding = 0.25

# Create the main prism, slightly extruded
prism = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height + extrude_amount)
)

# Create the hole as a box
hole = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(hole_length, hole_width)
    .extrude(hole_height)
)

# Position the hole: center horizontally, vertically at (hole_height/2 + hole_bottom_padding)
hole = hole.translate((0, 0, hole_height/2 + hole_bottom_padding))

# Cut the hole from the main prism
result = prism.cut(hole)

# Translate the final object for better visualization
result = result.translate((0, 0, 0.5))

# Export as STL
result.val().exportStl("CoT.stl")