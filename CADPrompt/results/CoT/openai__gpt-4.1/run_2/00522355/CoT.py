import cadquery as cq

# Parameters
overall_height = 0.75
outer_diameter = 0.533654
wall_thickness = 0.017308
inner_diameter = outer_diameter - 2 * wall_thickness
bottom_hole_diameter = 0.090144
bottom_hole_depth = 0.034616

# 1. Create hollow cylinder (tube)
hollow_cylinder = (
    cq.Workplane('XY')
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(overall_height)
)

# 2. Create and add bottom disk (close off the cylinder)
bottom_disk = (
    cq.Workplane('XY')
    .circle(inner_diameter / 2)
    .extrude(wall_thickness)
)

# Union the bottom disk to the base of the cylinder
cylinder_with_bottom = hollow_cylinder.union(bottom_disk)

# 3. Create tiny hollow circle (hole) at the bottom center
hole = (
    cq.Workplane('XY')
    .circle(bottom_hole_diameter / 2)
    .extrude(bottom_hole_depth)
)

# Subtract the hole from the bottom
final_result = cylinder_with_bottom.cut(hole)

# Export
final_result.val().exportStl('CoT.stl')
