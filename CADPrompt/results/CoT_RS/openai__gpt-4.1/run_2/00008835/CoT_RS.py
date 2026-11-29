import cadquery as cq

# Step 1: Create a square with given length and width
square = (
    cq.Workplane("XY")
    .rect(0.02812, 0.02812)
)

# Step 2: Extrude the square by 0.75 units
extruded = square.extrude(0.75)

# Save the result as an STL file
extruded.val().exportStl("CoT_RS.stl")