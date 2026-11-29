import cadquery as cq

# Dimensions
width = 0.333333
height = 0.083333
length = 0.666667
thickness = 0.083333  # Use the bracket height as its thickness

# Start on XY plane
wp = cq.Workplane("XY")

# Draw the L-shaped profile as a polyline
profile = (
    wp.moveTo(0, 0)
      .lineTo(width, 0)
      .lineTo(width, thickness)
      .lineTo(thickness, thickness)
      .lineTo(thickness, length)
      .lineTo(0, length)
      .close()
)

# Extrude to 3D bracket (height direction)
result = profile.extrude(height)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")