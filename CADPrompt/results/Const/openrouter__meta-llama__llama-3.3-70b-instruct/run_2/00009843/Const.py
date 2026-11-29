from cadquery import cq

# Step 1: Create the first rectangular part
first_rectangle = (cq.Workplane("XY").rect(1.40217, 0.062517).extrude(0.75))

# Step 2: Create the second rectangular part on top of the first one with slightly smaller widths
second_rectangle = (cq.Workplane("XY").rect(1.27174, 0.103421).extrude(0.75)).translate((0, 0, 0.75))

# Step 3: Define the dimensions and position of the isosceles trapezoid
trapezoid = (cq.Workplane("XY").rect(1.33696, 0.1).extrude(0.75).translate((0, 0, 1.5)))

# Step 4: Fillet the top face of the trapezoid
trapezoid = trapezoid.faces("<Z").fillet(0.01)

# Step 5: Combine all parts into a single 3D object using Boolean operations
object_3d = first_rectangle.union(second_rectangle).union(trapezoid)

# Export the 3D object as an STL file
object_3d.val().exportStl("Const.stl")