import cadquery as cq
import math

# Parameters
diameter_cylinder = 0.988192  # Cylinder diameter
height_cylinder = 0.75        # Cylinder height
diameter_octagon = 0.79436    # Distance across flats of octagon (inscribed diameter)
sides_octagon = 8

# Create the main cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(diameter_cylinder / 2)
    .extrude(height_cylinder)
)

# Create the octagonal hole
# The octagon will be centered on the same origin as the cylinder
# Inscribed circle diameter = distance across flats = diameter_octagon
# Radius for the polygon is half this value
radius_octagon = diameter_octagon / 2

cylinder_with_hole = (
    cylinder
    .faces("<Z")  # Select the bottom face
    .workplane(centerOption="CenterOfMass")
    .polygon(sides_octagon, 2 * radius_octagon)
    .cutBlind(height_cylinder)
)

# Export to STL
cylinder_with_hole.val().exportStl("CoT_RS.stl")
