import cadquery as cq

# Parameters
outer_diameter = 0.078575
inner_diameter = 0.058318
height = 0.75
cut_diameter = 0.078654  # Slightly larger than outer_diameter for clean cut
cut_thickness = outer_diameter  # At least as thick as the outer diameter

# Step 1: Create the outer cylinder
outer_cylinder = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(height)
)

# Step 2: Hollow out the cylinder by subtracting a concentric inner cylinder
# Fix: Select only the top or bottom face for the workplane; for example, use 'top'
hollow_cylinder = (
    outer_cylinder.faces(" >Z").workplane(centerOption="CenterOfBoundBox")
    .circle(inner_diameter / 2)
    .cutThruAll()
)

# Step 3: Create a semi-circular cutting tool
# Fix: Use a 2-point arc to construct a semicircle, starting at one end and arcing to the other end
semi_radius = cut_diameter / 2
semi_circle = (
    cq.Workplane("XY")
    .moveTo(-semi_radius, 0)
    .threePointArc((0, semi_radius), (semi_radius, 0))
    .lineTo(-semi_radius, 0)
    .close()
    .extrude(cut_thickness)
)

# Step 4: Position the semi-circular cut
# Move the semi-circular cut so its flat face aligns with the cylinder's axis and is centered at mid-height
# The extrude goes along Z, so rotate it to cut through the cylinder along the Y axis.
# Center the cut in X (left/right), and translate so it covers the cylinder
semi_circle_positioned = (
    semi_circle
    .rotate((0,0,0), (1,0,0), 90)  # Lay it down so the semi-circle plane is vertical
    .translate((0, 0, height/2))    # Center along Z (height)
)

# Step 5: Subtract the semi-circular cut from the hollow cylinder
final_shape = hollow_cylinder.cut(semi_circle_positioned)

# Export the result
final_shape.val().exportStl("Const.stl")