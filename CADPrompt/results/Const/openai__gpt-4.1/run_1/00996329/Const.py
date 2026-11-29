import cadquery as cq

# Step 1: Define key dimensions for the L-bracket
width = 0.333333
height = 0.083333
length = 0.666667  # Calculated as 0.75 - height

# Step 2: Create the vertical leg of the 'L'
# Vertical leg: height x length, origin at (0,0)
vertical_leg = (
    cq.Workplane("XY")
    .rect(height, length, centered=False)
    .extrude(width)
)

# Step 3: Create the horizontal leg of the 'L', sharing base with vertical leg
# Horizontal leg: width x height, origin at (0,0)
horizontal_leg = (
    cq.Workplane("XY")
    .rect(width, height, centered=False)
    .extrude(width)
)

# Step 4: Combine the two solids to form the final bracket
bracket = vertical_leg.union(horizontal_leg)

# Export the result as STL
bracket.val().exportStl("Const.stl")