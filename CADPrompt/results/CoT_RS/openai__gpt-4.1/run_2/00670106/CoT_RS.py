import cadquery as cq

# Step 1: Define cylinder parameters
diameter = 1.5
height = 0.440903

# Step 2: Create a cylinder along the Z-axis, then rotate to align with X-axis
result = (
    cq.Workplane('XY')
    .cylinder(height, diameter / 2)
    .rotate((0, 0, 0), (0, 1, 0), 90)
)

# Step 3: Export as STL
result.val().exportStl("CoT_RS.stl")
