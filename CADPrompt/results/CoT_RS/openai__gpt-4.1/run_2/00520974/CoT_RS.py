import cadquery as cq

# Step 1: Define the square profile on the XY plane
square = (
    cq.Workplane("XY")
    .rect(0.25, 0.25)
)

# Step 2: Extrude the square to a length of 0.5 units
extruded_square = square.extrude(0.5)

# Step 3: Export as STL
extruded_square.val().exportStl("CoT_RS.stl")