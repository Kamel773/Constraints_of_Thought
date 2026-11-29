from cadquery import cq

# Create a new CadQuery assembly
assembly = cq

# Define the outer diameter and height of the cylinder
outer_diameter = 0.533654
height = 0.75
wall_thickness = 0.017308
inner_diameter = outer_diameter - 2 * wall_thickness

tiny_hole_diameter = 0.090144
tiny_hole_depth = 0.034616

cylinder = (cq.Workplane("XY").circle(outer_diameter / 2).extrude(height) - 
            cq.Workplane("XY").circle(inner_diameter / 2).extrude(height))

bottom_circle = cq.Workplane("XY").circle(outer_diameter /2).extrude(0.01) # extrude the circle to create a solid

tiny_hole = (cq.Workplane("XY").circle(tiny_hole_diameter / 2).extrude(tiny_hole_depth))

result = (cylinder + bottom_circle) - tiny_hole
result.val().exportStl("CoT.stl")