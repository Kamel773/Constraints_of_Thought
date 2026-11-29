import cadquery as cq

# Define dimensions
height = 1.5              # Length of the cylinder
outer_diameter = 0.75     # Outer diameter
inner_diameter = 0.3125   # Inner diameter

# Create the outer cylinder
outer_cyl = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Hollow out the cylinder by subtracting the inner cylinder
hollow = outer_cyl.cut(
    cq.Workplane("XY").circle(inner_diameter / 2).extrude(height)
)

# Re-orient the cylinder horizontally (along X axis)
horizontal = hollow.rotate((0, 0, 0), (0, 1, 0), 90)

# Export the result as an STL file
horizontal.val().exportStl("CoT_RS.stl")
