import cadquery as cq

# Dimensions
length = 1.5
width = 1.02857
height = 0.17143
hole_diameter = 0.095635
inset_length = 0.263507
inset_width = 0.219429

# Create base rectangular prism
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Define hole center positions (from bottom-left corner, which is (-length/2, -width/2))
hole_centers = [
    # Bottom left corner
    (-length/2 + inset_length, -width/2 + inset_width),
    # Bottom right corner
    (length/2 - inset_length, -width/2 + inset_width),
    # Top left corner
    (-length/2 + inset_length, width/2 - inset_width),
    # Top right corner
    (length/2 - inset_length, width/2 - inset_width)
]

# Make holes on the top face
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .pushPoints(hole_centers)
    .hole(hole_diameter)
)

# Export to STL
result.val().exportStl("MCTS.stl")