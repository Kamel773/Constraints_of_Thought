import cadquery as cq

# Start a workplane on the XY plane
wp = cq.Workplane('XY')

# Draw a rectangle
wp = wp.center(0, 0).rect(0.75, 0.75)

# The original code attempts to select rectangle edges, then vertices, and then workplane—
# but this chain can result in more than one non-planar object being selected for the next workplane.
# Instead, let's draw the desired profile in a single 2D sketch and then extrude.

# Let's reconstruct the profile as a rectangular plate with one end rounded with a radius arc.
# We'll use the polyline/threePointArc or arc and close methods for that purpose.
# For demonstration, let's assume the intention is to make a rounded tab at one edge.

# Start at the bottom left, go up, over to the right, then arc down to bottom right, then close.
profile = (
    wp.moveTo(-0.75/2, -0.75/2)  # Start at bottom-left
      .lineTo(-0.75/2, 0.75/2)    # Up to top-left
      .lineTo(0.75/2, 0.75/2)     # Top-right
      .radiusArc((0.75/2, -0.75/2), -(0.75/2))  # Arc down to bottom-right
      .close()
)

# Extrude the 2D profile
result = profile.extrude(0.16071)

# On the top face, add a hole at the correct position
result = (
    result.faces('>Z')
          .workplane(centerOption='CenterOfMass')
          .center(0, -0.75/2)
          .hole(0.267857, 0.16071)
)

# Export the result as STL
result.val().exportStl('CTP.stl')