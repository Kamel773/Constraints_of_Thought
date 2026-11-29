import cadquery as cq

# Parameters
length = 0.66788  # X direction
width = 0.75      # Y direction
height = 0.32847  # Z extrusion

# Step 1: Create a centered rectangle in the XY plane
rect_profile = (
    cq.Workplane("XY")
    .center(0, 0)  # Explicitly center at origin (default)
    .rect(length, width, centered=True)
)

# Step 2: Extrude the rectangle along Z to create the solid
result = rect_profile.extrude(height)

# Export to STL
result.val().exportStl("Const.stl")