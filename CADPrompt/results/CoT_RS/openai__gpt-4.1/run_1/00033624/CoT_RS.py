import cadquery as cq

# Rectangle dimensions
length = 0.21429
width = 0.75
height = 0.21429

# Hole parameters
hole_dia = 0.05371
hole_rad = hole_dia / 2
padding = 0.048699

# Calculate hole positions (centered in width, offset from ends along length)
hole_y = 0  # centered along Y (width)
hole_x1 = -(length / 2) + padding  # left end
hole_x2 = (length / 2) - padding   # right end

# Step 1: Create the base rectangle and extrude
result = (
    cq.Workplane("XY")
      .box(length, width, height, centered=(True, True, False))
)

# Step 2: Create two holes near each end
result = (
    result.faces('>Z')
      .workplane(centerOption='CenterOfMass')
      .pushPoints([(hole_x1, hole_y), (hole_x2, hole_y)])
      .hole(hole_dia, height)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
