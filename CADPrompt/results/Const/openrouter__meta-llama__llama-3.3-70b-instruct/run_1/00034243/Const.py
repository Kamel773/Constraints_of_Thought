from cadquery import cq

# Step 1: Create a cylinder with specified diameter and extrusion height.
diameter = 1.5
height = 0.1
main_cylinder = cq.Workplane('XY').circle(diameter / 2).extrude(height)

# Step 2: Calculate the radius of the main cylinder.
main_radius = diameter / 2

# Step 3: Calculate the offset distance for the holes from the center.
offset_distance = (main_radius / 2) - (0.1124 /2) -0.041187

# Step 4: Create four smaller cylindrical holes with specified diameter.
hole_diameter = 0.1124
hole_height = height

# Step 5: Position the holes symmetrically around the center in a square layout.
holes = (
    cq.Workplane('XY').circle(hole_diameter / 2).extrude(hole_height).translate([offset_distance, offset_distance, 0]) +
    cq.Workplane('XY').circle(hole_diameter / 2).extrude(hole_height).translate([-offset_distance, offset_distance, 0]) +
    cq.Workplane('XY').circle(hole_diameter / 2).extrude(hole_height).translate([offset_distance, -offset_distance, 0]) +
    cq.Workplane('XY').circle(hole_diameter / 2).extrude(hole_height).translate([-offset_distance, -offset_distance, 0])
)

# Step 6: Rotate the entire configuration by 45 degrees around the main cylinder's axis.
main_cylinder = main_cylinder.rotate((0, 0, 1), (0, 0, 0), 45)
holes = holes.rotate((0, 0, 1), (0, 0, 0), 45)

# Step 7: Rotate the part 90 degrees around the Y-axis.
main_cylinder = main_cylinder.rotate((0, 1, 0), (0, 0, 0), 90)
holes = holes.rotate((0, 1, 0), (0, 0, 0), 90)

# Step 8: Adjust the part's position to center it properly in the 3D space.
result = main_cylinder.cut(holes)
result.val().exportStl('Const.stl')