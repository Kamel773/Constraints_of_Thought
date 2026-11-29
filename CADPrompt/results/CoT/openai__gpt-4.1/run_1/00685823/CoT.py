import cadquery as cq

# Parameters
dim_x = 0.668421  # Length (X direction)
dim_y = 0.334211  # Width (Y direction)
dim_z = 0.668421  # Height (extrude)
circle_diameter = 0.2625
circle_radius = circle_diameter / 2

# Create base rectangle
result = (
    cq.Workplane("XY")
    .rect(dim_x, dim_y)
    .extrude(dim_z)
)

# Position for the cutout: top-right corner (positive X, positive Y)
cutout_center_x = dim_x/2
cutout_center_y = dim_y/2

# Create the cutout (quarter of a cylinder)
cutout = (
    cq.Workplane("XY")
    .center(cutout_center_x, cutout_center_y)
    .circle(circle_radius)
    .extrude(dim_z)
)

# Subtract the circular cutout from the block
final = result.cut(cutout)

# Export as STL
final.val().exportStl("CoT.stl")
