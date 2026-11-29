import cadquery as cq

# Step 1: Draw the side profile by sketching three connected rectangles representing the steps
# The lengths of the steps are 0.75, 0.5, and 0.25 units, all with a width of 0.5 units, stacked vertically

# Start from the bottom-left corner (0,0)
pts = [
    (0, 0),                   # bottom-left
    (0.75, 0),                # bottom-right of base
    (0.75, 0.5),              # step up to first plateau
    (0.5, 0.5),               # right edge of second step
    (0.5, 1.0),               # step up to second plateau
    (0.25, 1.0),              # right edge of third step
    (0.25, 1.5),              # top-right
    (0, 1.5),                 # top-left
    (0, 0)                    # close the profile
]

profile = cq.Workplane("XY").polyline(pts).close()

# Step 2: Extrude the closed three-step profile by 0.25 units
solid = profile.extrude(0.25)

# Step 3: Translate the extruded three-step pedestal to the position (0.375, -0.25, -0.020659)
solid = solid.translate((0.375, -0.25, -0.020659))

# Export the final solid
solid.val().exportStl("MCTS_with_CoT.stl")