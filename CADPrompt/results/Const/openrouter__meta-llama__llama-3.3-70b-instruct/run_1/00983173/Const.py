from cadquery import cq

# Step 1: Create a square base plate with dimensions 1.3125 inches by 1.3125 inches.
result = cq.Workplane("XY").rect(1.3125, 1.3125)

# Step 2: Extrude the square base plate to a height of 0.0625 inches.
result = result.extrude(0.0625)

# Step 3: Create four tiny circular holes, each with a diameter of 0.05 inches.
hole_diameter = 0.05
num_holes = 4
holes = []
for i in range(num_holes):
    x = (i % 2) * (1.3125 - hole_diameter) / 2
    y = (i // 2) * (1.3125 - hole_diameter) / 2
    holes.append(cq.Workplane("XY").circle(hole_diameter/2).extrude(0.0625).translate((x, y, 0)))
result = result.cut(holes[0]).cut(holes[1]).cut(holes[2]).cut(holes[3])

# Step 5: Create a hollow cylinder with an outer diameter of 1 inch and an inner diameter of 0.9375 inches.
outer_diameter = 1.0
inner_diameter = 0.9375
cylinder = cq.Workplane("XY").circle(outer_diameter/2).extrude(0.6875)
inner_cylinder = cq.Workplane("XY").circle(inner_diameter/2).extrude(0.6875)
cylinder = cylinder.cut(inner_cylinder)

# Step 7: Position the cylinder so that it intersects the square base plate in the middle and extends through it.
cylinder = cylinder.translate((0, 0, -0.3125))
result = result.cut(cylinder)

# Step 8: Translate the entire assembly slightly in the Z-axis by approximately 0.03125 inches.
translation_z = 0.03125
result = result.translate((0, 0, translation_z))

result.val().exportStl("Const.stl")