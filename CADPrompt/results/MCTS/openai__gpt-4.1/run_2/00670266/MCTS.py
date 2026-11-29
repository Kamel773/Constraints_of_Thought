import cadquery as cq

# Dimensions
length = 1.08869
width = 0.870954
height = 0.108869
fillet_radius = 0.217746
hole_diameter = 0.195965
hole_radius = hole_diameter / 2
hole_offset_from_left = 0.228625

# Build the base rectangle and extrude first
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Fillet the top edges (not vertices) along the 'Z' direction at maximum Y (top long side)
# Select edges parallel to Z and at Y=max ("|Z and >Y")
result = (
    result.edges('|Z and >Y')
    .fillet(fillet_radius)
)

# Add the hole
hole_center_x = -length/2 + hole_offset_from_left
hole_center_y = width/2 - fillet_radius  # just below the filleted top edge

result = (
    result.faces('>Z')
    .workplane()
    .center(hole_center_x, hole_center_y)
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("MCTS.stl")