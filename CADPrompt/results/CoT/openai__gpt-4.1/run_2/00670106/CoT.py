import cadquery as cq

# Step 1: Define parameters
cylinder_diameter = 1.5
cylinder_height = 0.440903

# Step 2: Create the cylinder oriented along Z, then rotate to align with X-axis
result = (
    cq.Workplane("XY")
    .cylinder(height=cylinder_height, radius=cylinder_diameter / 2)
    .rotate((0, 0, 0), (0, 1, 0), 90)  # Rotate 90 deg about Y to align axis with X
)

# Step 3: Export as STL
result.val().exportStl("CoT.stl")
