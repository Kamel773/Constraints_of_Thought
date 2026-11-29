import cadquery as cq

# Parameters
dx = 0.668421     # Length of the square block
dy = 0.334211     # Width of the square block
height = 0.668421 # Extrusion height
cutout_diameter = 0.2625  # Diameter of the circular cutout
cutout_radius = cutout_diameter / 2

# Start a workplane at the origin
result = (
    cq.Workplane("XY")
    # Draw the main rectangle
    .rect(dx, dy)
    # Extrude the rectangle first
    .extrude(height)
    # Select the top face to place the circle for the cutout
    .faces('>Z')
    .workplane()
    # Draw the circle at the top-right corner (relative to center)
    .center(dx/2, dy/2)
    .circle(cutout_radius)
    # Cut the circle through all
    .cutThruAll()
)

# Export to STL
result.val().exportStl("CoT_RS.stl")
