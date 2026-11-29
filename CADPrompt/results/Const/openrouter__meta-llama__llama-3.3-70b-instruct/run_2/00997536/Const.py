from cadquery import cq

# Step 1: Create a sketch of a circle for the cylindrical object's base
_circle_diameter = 0.988192
_cylinder = cq.Workplane("XY").circle(_circle_diameter / 2).extrude(0.75)

# Step 2: Extrude the circular sketch to form the cylindrical object
_cylinder_height = 0.75

# Step 3: Create a sketch of a regular octagon for the hole
_octagon_diameter = 0.79436
_num_sides = 8
_octagon = cq.Workplane("XY").polygon(_num_sides, _octagon_diameter / 2)

# Step 4: Center and align the octagonal sketch within the cylindrical object
_octagon = _octagon.center(0, 0)

# Step 5: Negatively extrude the octagonal sketch to create the hole within the cylindrical object
_hole_height = _cylinder_height
_boolean_op = "subtract"
_result = _cylinder.faces("<Z").workplane().split(_octagon).faces("~<Z").fillet(0.01).val().exportStl("Const.stl")