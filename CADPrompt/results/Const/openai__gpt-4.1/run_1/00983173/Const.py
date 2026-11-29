import cadquery as cq

# Parameters (all in inches)
square_size = 1.3125
square_thickness = 0.0625
hole_diameter = 0.05
hole_offset = 0.125  # distance from each corner
num_holes = 4
cyl_outer_diameter = 1.0
cyl_inner_diameter = 0.9375
cyl_height = 0.6875
z_offset = 0.03125

# Step 1 & 2: Create centered square base plate
base = (
    cq.Workplane("XY")
    .box(square_size, square_size, square_thickness, centered=(True, True, False))
)

# Step 3: Compute corner positions for holes (measured from center)
hole_offset_from_center = (square_size / 2) - hole_offset
hole_positions = [
    ( hole_offset_from_center,  hole_offset_from_center),
    ( hole_offset_from_center, -hole_offset_from_center),
    (-hole_offset_from_center,  hole_offset_from_center),
    (-hole_offset_from_center, -hole_offset_from_center)
]

# Step 4: Cut four through-holes
base_with_holes = (
    base
    .faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .pushPoints(hole_positions)
    .hole(hole_diameter, depth=square_thickness+0.01)  # add margin to ensure through
)

# Step 5 & 6: Hollow cylinder centered on square, extends equally above and below
cyl_base_z = (square_thickness - cyl_height) / 2  # so it extends equally above and below base
cylinder = (
    cq.Workplane("XY")
    .workplane(offset=cyl_base_z)
    .circle(cyl_outer_diameter/2)
    .circle(cyl_inner_diameter/2)
    .extrude(cyl_height)
)

# Step 7: Union base and cylinder
assembly = base_with_holes.union(cylinder)

# Step 8: Translate assembly upward by z_offset
final = assembly.translate((0, 0, z_offset))

# Export
final.val().exportStl("Const.stl")