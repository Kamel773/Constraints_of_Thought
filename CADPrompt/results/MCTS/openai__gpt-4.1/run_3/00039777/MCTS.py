import cadquery as cq

# Define the pentagon-like shape's 2D profile coordinates
# Given vertices:
# (0, 0), (0.725228, 0), (0.932436, 0.196307), (1.05676, 0.362614), (0.932436, 0.553921), (0.725228, 0.725228), (0, 0.725228)

vertices = [
    (0, 0),
    (0.725228, 0),
    (0.932436, 0.196307),
    (1.05676, 0.362614),
    (0.932436, 0.553921),
    (0.725228, 0.725228),
    (0, 0.725228)
]

# Create the 2D pentagon-like profile
profile = (
    cq.Workplane("XY")
    .polyline(vertices)
    .close()
)

# Extrude the profile to the specified height
height = 0.103604
solid = profile.extrude(height)

# Translate the solid so that its base is at the origin (if needed)
# Since the sketch starts at Z=0, no translation is strictly necessary,
# but to ensure the base is at the origin (and not offset), explicitly move to (0,0,0)
# In this case, the base is already at Z=0, so this is a no-op, but included for clarity
solid = solid.translate((0, 0, 0))

# Optional: rotate for 'proper orientation' if further specification is required
# (No explicit rotation was specified in the description, so skipped)

# Export the result as STL
solid.val().exportStl("MCTS.stl")