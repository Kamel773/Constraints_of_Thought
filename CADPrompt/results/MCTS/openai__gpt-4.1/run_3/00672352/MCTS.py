import cadquery as cq

# Parameters
total_length = 0.75         # X direction
width = 0.375               # Y direction
height = 0.015611           # Extrusion height
hole_diameter = 0.09375     # Diameter of the hole
padding = 0.015625          # Distance from top/right edges

# Create base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(total_length, width)
    .extrude(height)
)

# Calculate hole center coordinates (relative to rectangle center at (0,0))
hole_x = (total_length / 2) - padding
hole_y = (width / 2) - padding

# Add hole in the top right corner (from top face)
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints([(hole_x, hole_y)])
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("MCTS.stl")