import cadquery as cq

# Parameters
dx = 0.375      # Rhombus length (major axis, tip-to-tip)
dy = 0.11438    # Rhombus width (minor axis, tip-to-tip)
height = 0.75   # Extrusion height

# Calculate the four vertices of the rhombus centered at (0,0)
# The vertices are at (+/-dx/2, 0) and (0, +/-dy/2)
points = [
    ( dx/2,    0),
    (   0,  dy/2),
    (-dx/2,    0),
    (   0, -dy/2)
]

# Create the rhombus profile and extrude
result = (
    cq.Workplane("XY")
      .polyline(points)
      .close()
      .extrude(height)
)

# Export the result
result.val().exportStl("Const.stl")