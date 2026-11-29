import cadquery as cq

# Parameters
height = 1.23718
radius = 0.27226

# Step 1: Create a cylinder primitive
# Step 2: Ensure cylinder axis is along Z (default in CadQuery)
# Step 3: Base of cylinder at origin (default for cq.Workplane('XY').circle(r).extrude(h))
result = (
    cq.Workplane("XY")
    .circle(radius)
    .extrude(height)
)

# Export the solid to STL
result.val().exportStl("Const.stl")