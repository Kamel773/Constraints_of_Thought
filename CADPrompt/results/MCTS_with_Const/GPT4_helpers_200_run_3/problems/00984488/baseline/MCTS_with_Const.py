import cadquery as cq

# Define dimensions
square_side = 0.86802
semi_diameter = 0.86802
semi_radius = semi_diameter / 2.0
extrude_height = 0.152284

# Start a 2D sketch on the XY plane
profile = (
    cq.Workplane("XY")
    # Draw the square
    .rect(square_side, square_side)
    .consolidateWires()
    # Draw the semi-circle attached to the top of the square
    .workplane(offset=0)
    .moveTo(0, square_side/2.0)
    .radiusArc((semi_radius, square_side/2.0), -semi_radius) # move to right end of top edge
    .threePointArc((0, square_side/2.0 + semi_radius), (-semi_radius, square_side/2.0)) # semi-circular arc
    .close()
)

# Extrude the combined sketch
result = profile.extrude(extrude_height)

# Export to STL
result.val().exportStl("MCTS_with_Const.stl")