from cadquery import Assembly, Plane, Vector
import cadquery as cq

# Step 1: Create the main cylinder
main_cylinder = cq.Workplane("XY").circle(0.75).extrude(0.1)

# Step 2 & 3: Calculate the radius and offset for the smaller holes
main_radius = 0.75
hole_diameter = 0.1124
offset = (main_radius) - (hole_diameter / 2) - 0.041187

# Step 4: Create four smaller cylindrical holes
hole1 = cq.Workplane("XY").circle(hole_diameter/2).extrude(0.1).translate(Vector(offset, offset, 0))
hole2 = cq.Workplane("XY").circle(hole_diameter/2).extrude(0.1).translate(Vector(-offset, offset, 0))
hole3 = cq.Workplane("XY").circle(hole_diameter/2).extrude(0.1).translate(Vector(-offset, -offset, 0))
hole4 = cq.Workplane("XY").circle(hole_diameter/2).extrude(0.1).translate(Vector(offset, -offset, 0))

# Step 5: Position the holes symmetrically around the center in a square layout
holes = [hole1, hole2, hole3, hole4]

# Step 6: Rotate the configuration by 45 degrees to align the square of holes diagonally
main_cylinder = main_cylinder.rotate(Vector(0, 0, 0), Vector(0, 0, 1), 45)
hole1 = hole1.rotate(Vector(0, 0, 0), Vector(0, 0, 1), 45)
hole2 = hole2.rotate(Vector(0, 0, 0), Vector(0, 0, 1), 45)
hole3 = hole3.rotate(Vector(0, 0, 0), Vector(0, 0, 1), 45)
hole4 = hole4.rotate(Vector(0, 0, 0), Vector(0, 0, 1), 45)

# Step 7: Rotate the part 90 degrees around the Y-axis
main_cylinder = main_cylinder.rotate(Vector(0, 0, 0), Vector(0, 1, 0), 90)
hole1 = hole1.rotate(Vector(0, 0, 0), Vector(0, 1, 0), 90)
hole2 = hole2.rotate(Vector(0, 0, 0), Vector(0, 1, 0), 90)
hole3 = hole3.rotate(Vector(0, 0, 0), Vector(0, 1, 0), 90)
hole4 = hole4.rotate(Vector(0, 0, 0), Vector(0, 1, 0), 90)

# Step 8: Adjust the position to center the part properly in 3D space
main_cylinder = main_cylinder.translate(Vector(0, 0, -0.05))
hole1 = hole1.translate(Vector(0, 0, -0.05))
hole2 = hole2.translate(Vector(0, 0, -0.05))
hole3 = hole3.translate(Vector(0, 0, -0.05))
hole4 = hole4.translate(Vector(0, 0, -0.05))

# Combine the main cylinder and the holes
result = main_cylinder.cut(hole1).cut(hole2).cut(hole3).cut(hole4)
result.val().exportStl("Const.stl")