import cadquery as cq

# Parameters
length = 1.5
width = 1.02857
height = 0.17143
hole_dia = 0.095635
inset_x = 0.263507  # inset from length edges (X direction)
inset_y = 0.219429  # inset from width edges (Y direction)

# Create the main rectangular prism
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate hole positions (relative to the center)
hole_positions = [
    (( length/2 - inset_x),  ( width/2 - inset_y)),  # +X, +Y corner
    ((-length/2 + inset_x),  ( width/2 - inset_y)),  # -X, +Y corner
    ((-length/2 + inset_x), (-width/2 + inset_y)),  # -X, -Y corner
    (( length/2 - inset_x), (-width/2 + inset_y)),  # +X, -Y corner
]

# Drill the four holes from the top face
top_face_z = height  # top face is at Z = height
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .pushPoints(hole_positions)
    .hole(hole_dia)
)

# Export the result as STL
result.val().exportStl("MCTS.stl")