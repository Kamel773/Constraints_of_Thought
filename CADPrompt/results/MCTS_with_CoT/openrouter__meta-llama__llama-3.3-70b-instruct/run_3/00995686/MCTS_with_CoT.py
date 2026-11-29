import cadquery as cq; import numpy as np
# Create a hollow cylinder with an outer diameter of 0.702675 units and a wall thickness of 0.049281 units, and a width of 0.75 units.
outer_diameter = 0.702675
wall_thickness = 0.049281
width = 0.75
inner_diameter = outer_diameter - 2 * wall_thickness
hollow_cylinder = (cq.Workplane("XY").circle(outer_diameter / 2).extrude(width)
                    - cq.Workplane("XY").circle(inner_diameter / 2).extrude(width))
# Create a box-shaped section with dimensions equal to the cylinder's diameter in both height and depth, and the same width as the cylinder, to be used for cutting out the sector.
box_height = outer_diameter
box_depth = outer_diameter
box_width = width
box = cq.Workplane("XY").rect(box_width, box_depth).extrude(box_height)
# Cut out a sector of the hollow cylinder by removing a box-shaped section that intersects with the cylinder.
result = hollow_cylinder.cut(box)
result.val().exportStl("MCTS_with_CoT.stl")