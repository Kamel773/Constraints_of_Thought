import cadquery as cq

# Step 1: Create a workplane on the XY plane
result = (
    cq.Workplane("XY")
    # Step 2: Draw a circle with radius 0.75 units
    .circle(0.75)
    # Step 3: Extrude the circle by 0.20923 units
    .extrude(0.20923)
)

# Step 4: Export the result as an STL file
result.val().exportStl("CoT_RS.stl")
